#!/usr/bin/env python3
"""
Gemini API 共通バッチクライアント（モデル自動選択・フォールバック・時間上限管理）
"""
import json
import re
import sys
import threading
import time

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta"
GEMINI_BACKUP_MODEL = "gemini-3.8-flash"

_thread_local = threading.local()


def _get_session() -> requests.Session:
    session = getattr(_thread_local, "session", None)
    if session is None:
        session = requests.Session()
        retry = Retry(total=2, backoff_factor=1.0, status_forcelist=[500, 502, 504])
        session.mount("https://", HTTPAdapter(max_retries=retry))
        _thread_local.session = session
    return session


def _model_version_key(name: str) -> list[int]:
    return [int(x) for x in re.findall(r"\d+", name)] or [0]


def discover_models(api_key: str, override_model: str = "") -> list[str]:
    """flash-lite の最新安定版を先頭に、混雑・枠切れ時の予備として flash の最新安定版を後ろに並べる"""
    primary = override_model.strip()
    backup = GEMINI_BACKUP_MODEL
    if api_key:
        try:
            resp = _get_session().get(
                f"{GEMINI_API_BASE}/models",
                params={"pageSize": 1000},
                headers={"x-goog-api-key": api_key},
                timeout=30,
            )
            resp.raise_for_status()
            names = [
                m["name"].removeprefix("models/")
                for m in resp.json().get("models", [])
                if "generateContent" in m.get("supportedGenerationMethods", [])
            ]
            if not primary:
                lites = [
                    n for n in names
                    if "flash-lite" in n and not re.search(r"preview|exp|tts|image|live", n)
                ]
                if lites:
                    primary = max(lites, key=_model_version_key)
            flashes = [
                n for n in names
                if "flash" in n and "flash-lite" not in n
                and not re.search(r"preview|exp|tts|image|live|thinking|audio|vision|8b", n)
            ]
            if flashes:
                backup = max(flashes, key=_model_version_key)
        except Exception as e:
            print(f"  [WARN] Gemini モデル一覧の取得に失敗: {e}", file=sys.stderr)
    models = ([primary] if primary and primary != backup else []) + [backup]
    print(f"Gemini モデル: {models}")
    return models


class GeminiBatchClient:
    """構造化 JSON 配列を返す Gemini バッチ呼び出しクライアント"""

    def __init__(self, api_key: str, models: list[str], budget_sec: float = 300) -> None:
        self.api_key = api_key
        self.models = list(models)
        self.deadline = time.monotonic() + budget_sec
        self.no_thinking_models: set[str] = set()
        self.exhausted_models: set[str] = set()

    def is_available(self) -> bool:
        return (
            bool(self.api_key)
            and time.monotonic() <= self.deadline
            and not all(m in self.exhausted_models for m in self.models)
        )

    def sleep_within_budget(self, seconds: float) -> bool:
        if time.monotonic() + seconds > self.deadline:
            print("  [WARN] Gemini の時間上限に達したため中断", file=sys.stderr)
            return False
        time.sleep(seconds)
        return True

    def _request_once(
        self,
        model: str,
        prompt_text: str,
        schema: dict,
        required_keys: list[str],
        expected_len: int,
        list_keys: list[str] | None = None,
    ) -> list[dict] | None:
        config = {
            "temperature": 0.3,
            "responseMimeType": "application/json",
            "responseSchema": schema,
        }
        if model not in self.no_thinking_models:
            config["thinkingConfig"] = {"thinkingLevel": "low"}
        payload = {
            "contents": [{"parts": [{"text": prompt_text}]}],
            "generationConfig": config,
        }
        url = f"{GEMINI_API_BASE}/models/{model}:generateContent"
        try:
            resp = _get_session().post(
                url,
                json=payload,
                headers={"x-goog-api-key": self.api_key},
                timeout=90,
            )
            if resp.status_code == 400 and "thinkingConfig" in config and "thinking" in resp.text.lower():
                print(f"  [WARN] {model}: thinkingConfig 非対応のため外して再試行", file=sys.stderr)
                self.no_thinking_models.add(model)
                return self._request_once(
                    model, prompt_text, schema, required_keys, expected_len, list_keys=list_keys
                )
            if resp.status_code == 200:
                text = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
                result = json.loads(text)
                lkeys = list_keys or []
                if (
                    isinstance(result, list)
                    and len(result) == expected_len
                    and all(
                        isinstance(r, dict)
                        and all(str(r.get(k, "")).strip() for k in required_keys)
                        and all(isinstance(r.get(k), list) for k in lkeys)
                        for r in result
                    )
                ):
                    normalized: list[dict] = []
                    for r in result:
                        item: dict = {k: " ".join(str(r[k]).split()) for k in required_keys}
                        for k in lkeys:
                            item[k] = [s for x in r[k] if (s := " ".join(str(x).split()))]
                        normalized.append(item)
                    return normalized
                print(f"  [WARN] {model}: 応答の形式不一致: {text[:200]}", file=sys.stderr)
            elif resp.status_code == 429 and "PerDay" in resp.text:
                quota_ids = sorted(set(re.findall(r'"quotaId":\s*"([^"]+)"', resp.text)))
                print(f"  [WARN] {model}: 1日の無料枠を使い切ったので今回は使わない {quota_ids}", file=sys.stderr)
                self.exhausted_models.add(model)
            else:
                quota_ids = sorted(set(re.findall(r'"quotaId":\s*"([^"]+)"', resp.text)))
                print(f"  [WARN] {model}: HTTP {resp.status_code} {quota_ids or resp.text[:150]}", file=sys.stderr)
        except Exception as e:
            print(f"  [WARN] {model}: {e}", file=sys.stderr)
        return None

    def request_batch(
        self,
        prompt_text: str,
        schema: dict,
        required_keys: list[str],
        expected_len: int,
        list_keys: list[str] | None = None,
    ) -> list[dict] | None:
        if not self.api_key or expected_len <= 0:
            return None
        for round_ in range(2):
            if round_ and not self.sleep_within_budget(15):
                return None
            for model in list(self.models):
                if model in self.exhausted_models:
                    continue
                if time.monotonic() > self.deadline:
                    print("  [WARN] Gemini の時間上限に達したため中断", file=sys.stderr)
                    return None
                result = self._request_once(
                    model, prompt_text, schema, required_keys, expected_len, list_keys=list_keys
                )
                if result:
                    return result
                self.models.remove(model)
                self.models.append(model)
        return None

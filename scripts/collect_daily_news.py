#!/usr/bin/env python3
"""
デイリーニュース収集スクリプト
Claude Code 不要 - RSS/API から直接データ取得してJekyll Markdownを生成

ソース:
  - Zenn   : API (liked_count付き)
  - Qiita  : API v2 (likes_count付き)
  - はてな  : RSS/RDF (bookmarkcount付き)
  - HN     : Algolia API + DeepL（タイトル日本語訳）

※ 商用メディア（ITmedia・東洋経済等）はSlack配信の利用規約リスクのため除外
"""
import html
import json
import math
import os
import re
import sys
import threading
import time
import urllib.parse
from defusedxml import ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from gemini_client import GeminiBatchClient, discover_models

JST = timezone(timedelta(hours=9))
REPO_ROOT = Path(__file__).parent.parent
OUTPUT_DIR = REPO_ROOT / "_posts" / "daily_news"
PREVIEW_DIR = REPO_ROOT / "preview"
HN_CACHE_PATH = REPO_ROOT / "cache" / "hn_cache.json"
HN_CACHE_RETENTION_DAYS = 30
HN_SUMMARY_VERSION = 2
HN_SUMMARY_CHUNK = 6
HN_GEMINI_BUDGET_SEC = 180
HN_SUMMARY_KEYS = ["title_ja", "overview", "discussion"]
HN_SUMMARY_LIST_KEYS = ["voices"]
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

HN_SUMMARY_PROMPT = """あなたは海外の技術ニュースコミュニティ Hacker News（HN）の話題を、日本のエンジニアがリンクを開かなくても中身と議論の勘所をつかめるように紹介する解説者です。
下のJSON配列の各要素（title, url_host, comments）について、次の4項目を日本語で書いてください。

- title_ja: 英語タイトルを必ず自然な日本語に訳すこと（英語のままコピーするのは禁止）。技術用語・製品名などの固有名詞は英語のまま残してよいが、文全体は日本語にする。固有名詞だけの短いタイトル（例: Shellvetica）の場合は、コメント内容から分かる短い日本語補足を括弧で添える（例: Shellvetica（TrueTypeフォント上で動くシェル））
- overview: どんな内容か。タイトルの単なる言い換えにせず、コメントから読み取れる背景・仕組み・具体的なポイントを含めて2〜3文（120〜180字）で書く。「〜の話題だ。」「〜の記事だ。」「〜のニュースだ。」「〜の紹介だ。」のような不自然な結びやメタ表現は禁止。自然な日本語の解説文（「〜した。」「〜している。」「〜を公開。」や体言止めなど）で書く
- discussion: HNでの主な反応。「〜について議論されている」「〜という意見がある」のような抽象的なまとめで終わらせず、具体的にどんな評価・批判・技術的指摘・代替案が出ているかを2〜3文（150〜220字）で書く。コメントが少ない・空の場合のみ「コメントが少なく、議論はまだ始まったばかり。」のように簡潔に書く
- voices: 提供されたHNコメントの中から、具体的で面白い・参考になる意見や技術的ツッコミを2〜3件選び、自然な日本語で要点を抜粋・意訳した文字列配列（各1〜2文、60〜110字。かぎ括弧は付けない。コメントが少ない場合は0〜1件でもよい）

ルール:
- タイトルと提供されたコメントに書かれていない事実は推測で補わない
- 入力と同じ順番・同じ件数で返すこと

"""

HN_SUMMARY_SCHEMA = {
    "type": "ARRAY",
    "items": {
        "type": "OBJECT",
        "properties": {
            "title_ja": {"type": "STRING"},
            "overview": {"type": "STRING"},
            "discussion": {"type": "STRING"},
            "voices": {"type": "ARRAY", "items": {"type": "STRING"}},
        },
        "required": HN_SUMMARY_KEYS + HN_SUMMARY_LIST_KEYS,
    },
}

KINDLE_DAILY_URL = (
    "https://www.amazon.co.jp/kindle-dbs/browse/"
    "?_encoding=UTF8"
    "&metadata=storeType%3Debooks"
    "&widgetId=ebooks-deals-storefront_KindleDailyDealsStrategy"
    "&title=Kindle%E6%97%A5%E6%9B%BF%E3%82%8F%E3%82%8A%E3%82%BB%E3%83%BC%E3%83%AB"
    "&sourceType=recs"
)

# RSS 名前空間
RSS1   = "http://purl.org/rss/1.0/"
DC     = "http://purl.org/dc/elements/1.1/"
ATOM   = "http://www.w3.org/2005/Atom"
RDF    = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
HATENA = "http://www.hatena.ne.jp/info/xmlns#"

# --- 分野判定（1記事1分野。タイトルのキーワード一致数が最多の分野、同点は GENRES の順）---
def _load_genre_config() -> tuple[list[tuple[str, str, list[str]]], set[str]]:
    cfg_path = REPO_ROOT / "config" / "daily_genres.json"
    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    genres = [(g["key"], g["label"], list(g["keywords"])) for g in data["genres"]]
    weak = set(data.get("weak_keywords", []))
    return genres, weak


GENRES, WEAK_KEYWORDS = _load_genre_config()
GENRE_LABELS = {key: label for key, label, _ in GENRES} | {"other": "その他"}
_GENRE_ORDER = {key: i for i, (key, _, _) in enumerate(GENRES)}


def _kw_pattern(kw: str) -> re.Pattern:
    # 英数字のキーワードは単語の途中に反応しないよう前後を区切る（evaluation の lua など）。
    # 後ろは英字の連続だけ弾く（qwen3 は拾う）。5文字以上は agents / fine-tuning のような語形変化も拾う
    if re.fullmatch(r"[a-z0-9 .+#/\-]+", kw):
        tail = r"(?![a-z])" if len(kw) <= 4 or not kw[-1].isalnum() else ""
        return re.compile(r"(?<![a-z0-9])" + re.escape(kw) + tail)
    return re.compile(re.escape(kw))


# 長いキーワードから順に照合して一致部分を消す。"claude code" が先に当たれば "claude" は数えない
# どの分野の話にも出てくる語。単独なら LLM・生成AI にするが、他の分野の語があればそちらを優先する

_KEYWORDS = [
    (_kw_pattern(kw), key, 1 if kw in WEAK_KEYWORDS else 3)
    for kw, key in sorted(((kw, key) for key, _, kws in GENRES for kw in kws), key=lambda x: -len(x[0]))
]


def _score(text: str) -> dict[str, int]:
    scores: dict[str, int] = {}
    for pattern, key, weight in _KEYWORDS:
        text, n = pattern.subn(" ", text)
        if n:
            scores[key] = scores.get(key, 0) + weight
    return scores


def classify_tags(title: str, desc: str = "") -> list[str]:
    """タイトルから分野を1つ決めて [分野] で返す。タイトルで決まらないときだけ説明文を見る"""
    scores = _score(title.lower()) or _score(desc.lower())
    if not scores:
        return ["other"]
    return [max(scores, key=lambda k: (scores[k], -_GENRE_ORDER[k]))]


def tag_spans(tag_keys: list[str]) -> str:
    return " ".join(f'<span class="tag tag-{k}">{GENRE_LABELS.get(k, "その他")}</span>' for k in tag_keys)


# --- HTTP セッション ---
QIITA_TOKEN = os.environ.get("QIITA_TOKEN", "")

ALLOWED_DOMAINS = {
    "qiita.com", "zenn.dev", "b.hatena.ne.jp",
    "hn.algolia.com", "news.ycombinator.com",
    "api-free.deepl.com", "api.deepl.com",
    "yuji.software",
}


def is_allowed_url(url: str) -> bool:
    """URLのドメインがホワイトリストに含まれるか検証"""
    try:
        hostname = urlparse(url).hostname or ""
        return any(hostname == d or hostname.endswith("." + d) for d in ALLOWED_DOMAINS)
    except Exception:
        return False


_thread_local = threading.local()


def _get_session() -> requests.Session:
    """スレッドローカルな HTTP セッション（認証ヘッダは絶対にデフォルト設定しない）"""
    s = getattr(_thread_local, "session", None)
    if s is None:
        s = requests.Session()
        retry = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
        s.mount("https://", HTTPAdapter(max_retries=retry))
        repo_url = os.environ.get("REPO_URL", "https://github.com/news-claw")
        s.headers.update({"User-Agent": f"news-claw/1.0 (+{repo_url})"})
        _thread_local.session = s
    return s


def get(url: str, timeout: int = 20, **kwargs) -> Optional[requests.Response]:
    try:
        r = _get_session().get(url, timeout=timeout, **kwargs)
        r.raise_for_status()
        return r
    except Exception as e:
        print(f"  fetch error [{url[:70]}]: {e}", file=sys.stderr)
        return None


def get_qiita_api(url: str, timeout: int = 20) -> Optional[requests.Response]:
    """Qiita API 専用 GET。qiita.com (https) 宛の場合のみ QIITA_TOKEN を付与する"""
    parsed = urlparse(url)
    if parsed.scheme != "https" or (parsed.hostname or "") != "qiita.com":
        print(f"  blocked non-qiita URL for token request: {url[:70]}", file=sys.stderr)
        return None
    headers = {"Authorization": f"Bearer {QIITA_TOKEN}"} if QIITA_TOKEN else None
    return get(url, timeout=timeout, headers=headers)


# --- RSS パーサー ---
def _text(el) -> str:
    return (el.text or "").strip() if el is not None else ""


def _parse_date(raw: str) -> str:
    """RSS 2.0 の pubDate (RFC 2822) や ISO 日付を YYYY-MM-DD に正規化"""
    if not raw:
        return ""
    if re.match(r'\d{4}-\d{2}-\d{2}', raw):
        return raw[:10]
    try:
        from email.utils import parsedate_to_datetime
        return parsedate_to_datetime(raw).strftime("%Y-%m-%d")
    except Exception:
        return raw[:10]


def parse_rss(data: bytes) -> list[dict]:
    """RSS 1.0(RDF) / RSS 2.0 / Atom を解析。
    はてブRDFの場合は hatena:bookmarkcount も返す。"""
    items = []
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        try:
            text = data.decode("utf-8", errors="replace")
            if "?>" in text:
                text = text[text.index("?>") + 2:]
            root = ET.fromstring(text)
        except Exception:
            return items

    ns = root.tag

    # --- Atom ---
    if root.tag == f"{{{ATOM}}}feed":
        for entry in root.findall(f"{{{ATOM}}}entry"):
            title_el = entry.find(f"{{{ATOM}}}title")
            link_el  = entry.find(f"{{{ATOM}}}link")
            _pub     = entry.find(f"{{{ATOM}}}published")
            pub_el   = _pub if _pub is not None else entry.find(f"{{{ATOM}}}updated")
            _sum     = entry.find(f"{{{ATOM}}}summary")
            sum_el   = _sum if _sum is not None else entry.find(f"{{{ATOM}}}content")
            title = _text(title_el)
            url   = link_el.get("href") or _text(link_el) if link_el is not None else ""
            pub   = _text(pub_el)[:10]
            desc  = _text(sum_el)
            if title and url:
                items.append({"title": title, "url": url, "date": pub, "desc": desc, "meta": {}})
        return items

    # --- RSS 1.0 (RDF) ---
    if root.tag == f"{{{RDF}}}RDF":
        for item in root.findall(f"{{{RSS1}}}item"):
            title  = _text(item.find(f"{{{RSS1}}}title"))
            url    = _text(item.find(f"{{{RSS1}}}link"))
            pub    = _text(item.find(f"{{{DC}}}date"))[:10]
            desc   = _text(item.find(f"{{{RSS1}}}description"))
            bmarks = _text(item.find(f"{{{HATENA}}}bookmarkcount"))
            if title and url:
                items.append({
                    "title": title, "url": url, "date": pub, "desc": desc,
                    "meta": {"bookmarks": int(bmarks) if bmarks.isdigit() else 0},
                })
        return items

    # --- RSS 2.0 ---
    _ch = root.find("channel")
    channel = _ch if _ch is not None else root
    for item in channel.findall("item"):
        title  = _text(item.find("title"))
        url    = _text(item.find("link"))
        _pd    = item.find("pubDate")
        pub_el = _pd if _pd is not None else item.find(f"{{{DC}}}date")
        pub    = _parse_date(_text(pub_el))
        desc   = _text(item.find("description"))
        if title and url:
            items.append({"title": title, "url": url, "date": pub, "desc": desc, "meta": {}})
    return items


# --- 翻訳 ---
DEEPL_AUTH_KEY = os.environ.get("DEEPL_AUTH_KEY", "")
DEEPL_ENABLED = os.environ.get("DEEPL_ENABLED", "false").lower() == "true"
DEEPL_API_BASE = (
    "https://api-free.deepl.com"
    if DEEPL_AUTH_KEY.endswith(":fx")
    else "https://api.deepl.com"
)
deepl_chars_used = 0


def translate_deepl(text: str) -> str:
    """DeepL API で英語→日本語翻訳"""
    global deepl_chars_used
    if not DEEPL_AUTH_KEY or not DEEPL_ENABLED or not text:
        return ""
    truncated = text[:500]
    try:
        resp = _get_session().post(
            f"{DEEPL_API_BASE}/v2/translate",
            headers={"Authorization": f"DeepL-Auth-Key {DEEPL_AUTH_KEY}"},
            data={"text": truncated, "target_lang": "JA"},
            timeout=15,
        )
        if resp.status_code == 200:
            deepl_chars_used += len(truncated)
            return resp.json()["translations"][0]["text"]
        print(f"  DeepL HTTP {resp.status_code}: {resp.text[:200]}", file=sys.stderr)
    except Exception as e:
        print(f"  DeepL error: {e}", file=sys.stderr)
    return ""


def translate_ja(text: str) -> str:
    """DeepL で翻訳（無効時・失敗時は空文字）"""
    return translate_deepl(text)


# --- 各ソース収集 ---
ZENN_TOPICS = [
    "claudecode", "llm", "machinelearning", "deeplearning",
    "computervision", "kaggle", "audio", "nlp", "statistics", "pytorch", "agent",
]

QIITA_TAGS = [
    "MachineLearning", "DeepLearning", "ComputerVision", "Python",
    "kaggle", "NLP", "PyTorch", "音声認識", "統計", "LLM",
]


def collect_zenn() -> list[dict]:
    """Zenn API: ウィークリートレンドで取得してからいいね数でソート"""
    seen: set[str] = set()
    articles: list[dict] = []

    def _parse(a: dict) -> Optional[dict]:
        slug = a.get("slug", "")
        title = a.get("title", "")
        if not title or not slug:
            return None
        return {
            "title": title,
            "url": f"https://zenn.dev{a.get('path', f'/articles/{slug}')}",
            "date": (a.get("published_at") or "")[:10],
            "desc": "",
            "meta": {
                "likes": a.get("liked_count", 0) or 0,
                "author": (a.get("user") or {}).get("name", ""),
            },
        }

    def fetch_topic(topic: str) -> list[dict]:
        url = f"https://zenn.dev/api/articles?topicname={topic}&order=weekly&count=20"
        r = get(url)
        if not r:
            return []
        return [p for a in r.json().get("articles", []) if (p := _parse(a))]

    def fetch_type(atype: str) -> list[dict]:
        r = get(f"https://zenn.dev/api/articles?order=weekly&count=50&article_type={atype}")
        if not r:
            return []
        return [p for a in r.json().get("articles", []) if (p := _parse(a))]

    # Techs + Ideas + トピック別を並列取得（重複排除はメインスレッドで順序維持）
    with ThreadPoolExecutor(max_workers=6) as ex:
        type_futures = [ex.submit(fetch_type, atype) for atype in ("tech", "idea")]
        topic_futures = [ex.submit(fetch_topic, topic) for topic in ZENN_TOPICS]
        for fut in type_futures + topic_futures:
            for item in fut.result():
                if item["url"] not in seen:
                    seen.add(item["url"])
                    articles.append(item)

    # いいね数降順でソート・タグ付け
    articles.sort(key=lambda a: a["meta"].get("likes", 0), reverse=True)
    for a in articles:
        a["tags"] = classify_tags(a["title"])
    return articles[:50]


def collect_qiita() -> list[dict]:
    """Qiita: popular-items/feed (Atom=トレンド順) + タグ別API補完"""
    seen: set[str] = set()
    trend_articles: list[dict] = []
    tag_articles: list[dict] = []

    # トレンドフィード（https://qiita.com/trend 相当、順序がトレンド順）
    r = get("https://qiita.com/popular-items/feed")
    if r:
        for item in parse_rss(r.content):
            item["url"] = _strip_utm(item["url"])
            if item["url"] and item["url"] not in seen:
                seen.add(item["url"])
                item["tags"] = classify_tags(item["title"], item["desc"])
                item["meta"].setdefault("likes", 0)
                item["meta"].setdefault("author", "")
                trend_articles.append(item)

    # トレンド記事のlikes_countをAPI経由で並列補完
    def enrich_trend(a: dict) -> None:
        if (urlparse(a["url"]).hostname or "") != "qiita.com":
            return
        # URLからitem_idを抽出: https://qiita.com/user/items/XXXXX → XXXXX
        parts = a["url"].rstrip("/").split("/")
        if len(parts) >= 2 and parts[-2] == "items":
            item_id = parts[-1]
            if not re.fullmatch(r'[a-zA-Z0-9_-]+', item_id):
                return
            r2 = get_qiita_api(f"https://qiita.com/api/v2/items/{item_id}")
            if r2:
                data = r2.json()
                a["meta"]["likes"] = data.get("likes_count", 0) or 0
                a["meta"]["author"] = (data.get("user") or {}).get("id", "")
                a["date"] = (data.get("created_at") or "")[:10]

    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(enrich_trend, trend_articles))

    # タグ別でトレンドに載らない専門記事も補完
    since = (datetime.now(JST) - timedelta(days=7)).strftime("%Y-%m-%d")

    def fetch_tag(tag: str) -> list[dict]:
        encoded = urllib.parse.quote(tag)
        url = f"https://qiita.com/api/v2/items?per_page=15&query=tag:{encoded}+created:>={since}+stocks:>3"
        r = get_qiita_api(url)
        if not r:
            return []
        result = []
        for it in r.json():
            art_url = it.get("url", "")
            title = it.get("title", "")
            if title and art_url:
                result.append({
                    "title": title, "url": art_url,
                    "date": (it.get("created_at") or "")[:10], "desc": "",
                    "tags": classify_tags(title),
                    "meta": {
                        "likes": it.get("likes_count", 0) or 0,
                        "author": (it.get("user") or {}).get("id", ""),
                    },
                })
        return result

    with ThreadPoolExecutor(max_workers=5) as ex:
        for items in ex.map(fetch_tag, QIITA_TAGS):
            for item in items:
                if item["url"] not in seen:
                    seen.add(item["url"])
                    tag_articles.append(item)

    # 全記事をいいね数順でソート
    all_articles = trend_articles + tag_articles
    all_articles.sort(key=lambda a: a["meta"].get("likes", 0), reverse=True)
    return all_articles[:40]


def collect_hatena() -> list[dict]:
    """はてなブックマーク: IT人気エントリー + キーワード検索RSS"""
    urls = [
        "https://b.hatena.ne.jp/hotentry/it.rss",
        # サブカテゴリRSSは廃止済みのためキーワード検索RSSで代替
        "https://b.hatena.ne.jp/q/AI?date_range=1w&sort=hot&mode=rss&safe=on&target=entry&users=3",
        "https://b.hatena.ne.jp/q/%E6%A9%9F%E6%A2%B0%E5%AD%A6%E7%BF%92?date_range=1w&sort=hot&mode=rss&safe=on&target=entry&users=3",
        "https://b.hatena.ne.jp/q/%E3%83%97%E3%83%AD%E3%82%B0%E3%83%A9%E3%83%9F%E3%83%B3%E3%82%B0?date_range=1w&sort=hot&mode=rss&safe=on&target=entry&users=3",
    ]
    seen: set[str] = set()
    articles: list[dict] = []

    def fetch_one(url: str) -> list[dict]:
        r = get(url)
        return parse_rss(r.content) if r else []

    with ThreadPoolExecutor(max_workers=4) as ex:
        for items in ex.map(fetch_one, urls):
            for item in items:
                if item["url"] not in seen:
                    seen.add(item["url"])
                    item["tags"] = classify_tags(item["title"], item["desc"])
                    articles.append(item)

    articles.sort(key=lambda a: a["meta"].get("bookmarks", 0), reverse=True)
    return articles[:30]


def collect_hatena_blog() -> list[dict]:
    """はてなブログ注目記事: はてブ検索RSSでエンジニア系ブログ記事を収集"""
    keywords = [
        "エンジニア",
        "プログラマ",
        "技術ブログ",
    ]
    seen: set[str] = set()
    articles: list[dict] = []

    def fetch_keyword(kw: str) -> list[dict]:
        encoded = urllib.parse.quote(kw)
        url = f"https://b.hatena.ne.jp/q/{encoded}?date_range=1m&sort=hot&mode=rss&safe=on&target=entry&users=5"
        r = get(url)
        return parse_rss(r.content) if r else []

    with ThreadPoolExecutor(max_workers=3) as ex:
        for items in ex.map(fetch_keyword, keywords):
            for item in items:
                if item["url"] not in seen:
                    seen.add(item["url"])
                    item["tags"] = classify_tags(item["title"], item["desc"])
                    articles.append(item)

    articles.sort(key=lambda a: a["meta"].get("bookmarks", 0), reverse=True)
    return articles[:20]


def collect_hn() -> list[dict]:
    """Algolia API でHacker Newsの記事を収集（当日のみ）"""
    since_ts = int((datetime.now(timezone.utc) - timedelta(days=1)).timestamp())
    # points は numericAttributesForFiltering から除外されたため、
    # created_at_i のみでフィルタし、Python側で points>=100 を適用
    url = (
        "https://hn.algolia.com/api/v1/search"
        f"?tags=story&numericFilters=created_at_i%3E{since_ts}&hitsPerPage=50"
        "&attributesToRetrieve=title,url,points,num_comments,created_at,objectID"
    )
    r = get(url)
    if not r:
        return []
    articles = []
    for h in r.json().get("hits", []):
        if (h.get("points") or 0) < 100:
            continue
        title = h.get("title", "")
        story_url = h.get("url", "")
        if not title or not story_url:
            continue
        hn_id = str(h.get("objectID", ""))
        hn_url = f"https://news.ycombinator.com/item?id={hn_id}"
        articles.append({
            "title": title,
            "url": story_url,
            "date": (h.get("created_at") or "")[:10],
            "desc": "",
            "tags": classify_tags(title),
            "meta": {
                "object_id": hn_id,
                "points": h.get("points", 0),
                "comments": h.get("num_comments", 0),
                "hn_url": hn_url,
                "title_ja": "",
                "hn_summary": None,
            },
        })

    # タイトル翻訳（DEEPL_ENABLED時のみ翻訳、それ以外はスキップ）
    if DEEPL_ENABLED:
        print(f"  HN翻訳中... ({len(articles)}件)")
        for a in articles:
            a["meta"]["title_ja"] = translate_ja(a["title"])
            time.sleep(0.15)
    else:
        print(f"  HN翻訳スキップ（DEEPL_ENABLED=false）")

    return articles


def collect_slides() -> list[dict]:
    """勉強会スライドbot: JSON Feed からスライド情報を収集
    データソース: https://github.com/YujiSoftware/tech_slideshare
    """
    url = "https://yuji.software/tech_slideshare/feed.json"
    r = get(url)
    if not r:
        return []
    articles = []
    seen: set[str] = set()
    for item in r.json().get("items", []):
        title = item.get("title", "")
        link = item.get("link", "")
        if not title or not link or link in seen:
            continue
        seen.add(link)
        author = item.get("author") or ""
        date = _parse_date(item.get("date") or "")
        desc = item.get("description") or ""
        articles.append({
            "title": title,
            "url": link,
            "date": date,
            "desc": desc,
            "tags": classify_tags(title, desc),
            "meta": {
                "author": author,
            },
        })
    return articles


# --- Markdown ---
CSS = """<style>
.tag { font-size: 0.72rem; font-weight: 700; padding: 2px 7px; border-radius: 3px; white-space: nowrap; }
.tag-sec    { color: #fff; background: #ef5350; }
.tag-agent  { color: #fff; background: #66bb6a; }
.tag-llm    { color: #fff; background: #ffa726; }
.tag-ml     { color: #fff; background: #ab47bc; }
.tag-infra  { color: #fff; background: #29b6f6; }
.tag-web    { color: #fff; background: #26c6da; }
.tag-tools  { color: #fff; background: #78909c; }
.tag-career { color: #fff; background: #ec407a; }
.tag-biz    { color: #fff; background: #a1887f; }
.tag-other  { color: #fff; background: #bdbdbd; }
.src { font-size: 0.7rem; font-weight: 700; color: #666; border: 1px solid #ccc; border-radius: 3px; padding: 0 5px; }
.filter-bar { display: none; gap: 5px; flex-wrap: wrap; margin-bottom: 1rem; }
.filter-btn { padding: 3px 10px; border: 1px solid #ccc; border-radius: 20px; cursor: pointer;
  font-size: 0.75rem; font-weight: 700; background: #fff; color: #444; }
.filter-btn.on { background: #333; color: #fff; border-color: #333; }
.filter-btn.empty { opacity: 0.35; }
.sort-btn.new-toggle.on { background: #d32f2f; color: #fff; border-color: #d32f2f; }
.new-divider { font-size: 0.75rem; color: #888; text-align: center; padding: 10px 0 4px; border-bottom: 1px dashed #ccc; }
.tab-nav { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 0.5rem; }
.tab-btn { padding: 6px 14px; border: none; border-radius: 20px; cursor: pointer;
  font-size: 0.85rem; font-weight: 700; background: #e8e8e8; color: #444; transition: background 0.15s; }
.tab-btn.active { background: #333; color: #fff; }
.sort-bar { display: flex; gap: 5px; margin-bottom: 0.5rem; }
.sort-btn { padding: 3px 11px; border: 1px solid #ccc; border-radius: 20px; cursor: pointer;
  font-size: 0.75rem; font-weight: 700; background: #fff; color: #666; transition: all 0.15s; }
.sort-btn.active { background: #333; color: #fff; border-color: #333; }
.mode-single .src-wrap { display: none; }
.item { padding: 8px 0; border-bottom: 1px solid #eee; }
.item-title { font-size: 0.95rem; font-weight: 600; }
.item-title-ja { font-size: 0.82rem; color: #555; margin-top: 2px; line-height: 1.4; }
.item-title a, .item-title a:visited { color: #2a7ae2 !important; text-decoration: none; }
.item-title a:hover { text-decoration: underline; }
.item-meta { font-size: 0.78rem; color: #888; margin-top: 2px; }
details { margin-top: 6px; }
details summary { cursor: pointer; font-size: 0.82rem; color: #888; margin-top: 4px; }
details blockquote { font-size: 0.85rem; line-height: 1.6; margin: 8px 0 0 0; padding: 8px 12px; color: #555; border-left: 3px solid #ddd; background: transparent; }
.kindle-footer { margin-top: 2rem; padding: 1rem 0; border-top: 1px solid #eee; }
.kindle-btn { display: inline-block; padding: 8px 20px; background: #fff !important; color: #ff9900 !important;
  border: 2px solid #ff9900; font-size: 0.85rem; font-weight: 700; border-radius: 4px; text-decoration: none !important; }
.kindle-btn:hover { background: #fff8f0 !important; }
</style>"""

TAB_NAV = """<div class="tab-nav">
  <button class="tab-btn active" onclick="switchTab('zenn',this)">Zenn</button>
  <button class="tab-btn" onclick="switchTab('qiita',this)">Qiita</button>
  <button class="tab-btn" onclick="switchTab('hatena',this)">はてな</button>
  <button class="tab-btn" onclick="switchTab('blog',this)">Blog</button>
  <button class="tab-btn" onclick="switchTab('hn',this)">HN</button>
  <button class="tab-btn" onclick="switchTab('slides',this)">Slides</button>
  <button class="tab-btn" onclick="switchTab('all',this)">ALL</button>
</div>
<div class="sort-bar">
  <button id="sort-latest" class="sort-btn active" data-sort="latest" onclick="setSort('latest',this)">Latest</button>
  <button id="sort-hotness" class="sort-btn" data-sort="hotness" onclick="setSort('hotness',this)">Hotness</button>
  <button id="toggle-new" class="sort-btn new-toggle" onclick="toggleNew(this)">NEW <span class="cnt"></span></button>
</div>"""


def build_filter_bar(articles: list[dict]) -> str:
    """ALLタブ用の分野トグル。件数はJSで更新する"""
    present = {t for a in articles for t in a.get("tags", [])}
    buttons = [
        f'  <button class="filter-btn" data-tag="{key}" onclick="toggleGenre(this)">{label} <span class="cnt"></span></button>'
        for key, label in GENRE_LABELS.items() if key in present
    ]
    return '<div class="filter-bar">\n' + "\n".join(buttons) + "\n</div>"


SWITCH_JS = """<script>
let _tab = 'zenn';
let _sort = 'latest';
let _onlyNew = false;
const _genres = new Set();
const isNew = it => (it.dataset.tags || '').split(' ').includes('new');
const matchesTab = it => _tab === 'all' || it.dataset.source === _tab;

function toggleNew(btn) {
  _onlyNew = !_onlyNew;
  btn.classList.toggle('on', _onlyNew);
  applyFilter();
}

function toggleGenre(btn) {
  const g = btn.dataset.tag;
  if (_genres.has(g)) _genres.delete(g); else _genres.add(g);
  btn.classList.toggle('on', _genres.has(g));
  applyFilter();
}

// NEW と分野は AND、分野同士は OR。分野の絞り込みは ALL タブだけに効かせる
function applyFilter() {
  const list = document.getElementById('item-list');
  const allItems = Array.from(list.querySelectorAll('.item'));
  let newInTab = 0;
  allItems.forEach(it => {
    const tags = (it.dataset.tags || '').split(' ');
    const inTab = matchesTab(it);
    if (inTab && tags.includes('new')) newInTab++;
    const ok = inTab
      && (!_onlyNew || tags.includes('new'))
      && (_tab !== 'all' || _genres.size === 0 || [..._genres].some(g => tags.includes(g)));
    it.style.display = ok ? '' : 'none';
  });
  document.querySelector('#toggle-new .cnt').textContent = newInTab;
  document.querySelectorAll('.filter-btn').forEach(b => {
    const sel = '.item[data-tags~="' + b.dataset.tag + '"]' + (_onlyNew ? '[data-tags~="new"]' : '');
    const n = list.querySelectorAll(sel).length;
    b.querySelector('.cnt').textContent = n;
    b.classList.toggle('empty', n === 0);
  });
  const div = document.getElementById('new-divider');
  if (_tab === 'all' && !_onlyNew) {
    const visible = allItems.filter(it => it.style.display !== 'none');
    const firstOld = visible.find(it => !isNew(it));
    if (firstOld && visible.some(isNew)) {
      list.insertBefore(div, firstOld);
      div.style.display = '';
    } else {
      div.style.display = 'none';
    }
  } else {
    div.style.display = 'none';
  }
}

// ALL は NEW を先頭に並べ、Hotness はソース横断の正規化スコア(data-hotness)で比較する
function sortList() {
  const list = document.getElementById('item-list');
  const all = _tab === 'all';
  const items = Array.from(list.querySelectorAll('.item'));
  items.sort((a, b) => {
    if (all && isNew(a) !== isNew(b)) return isNew(a) ? -1 : 1;
    if (_sort === 'latest') {
      const dc = (b.dataset.date || '').localeCompare(a.dataset.date || '');
      if (dc !== 0) return dc;
      return all
        ? parseInt(b.dataset.hotness || '0') - parseInt(a.dataset.hotness || '0')
        : parseInt(b.dataset.count || '0') - parseInt(a.dataset.count || '0');
    }
    if (all) {
      const hc = parseInt(b.dataset.hotness || '0') - parseInt(a.dataset.hotness || '0');
      if (hc !== 0) return hc;
      const cc = parseInt(b.dataset.count || '0') - parseInt(a.dataset.count || '0');
      if (cc !== 0) return cc;
      return (b.dataset.date || '').localeCompare(a.dataset.date || '');
    }
    const cc = parseInt(b.dataset.count || '0') - parseInt(a.dataset.count || '0');
    if (cc !== 0) return cc;
    return (b.dataset.date || '').localeCompare(a.dataset.date || '');
  });
  items.forEach(item => list.appendChild(item));
}

function setSort(mode, btn) {
  _sort = mode;
  document.querySelectorAll('.sort-btn[data-sort]').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  sortList();
  applyFilter();
}

function switchTab(id, btn) {
  _tab = id;
  document.getElementById('item-list').classList.toggle('mode-single', id !== 'all');
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  const btnL = document.getElementById('sort-latest');
  const btnH = document.getElementById('sort-hotness');
  document.getElementById('credit-slides').style.display = id === 'slides' ? '' : 'none';
  document.querySelector('.filter-bar').style.display = id === 'all' ? 'flex' : 'none';
  if (id === 'slides') {
    btnH.style.display = 'none';
    setSort('latest', btnL);
  } else {
    btnH.style.display = '';
    sortList();
    applyFilter();
  }
}

sortList();
applyFilter();
</script>"""


def _strip_utm(url: str) -> str:
    """URLからUTMパラメータを除去して正規化"""
    if "?" not in url:
        return url
    base, _, qs = url.partition("?")
    params = [p for p in qs.split("&") if not p.startswith("utm_")]
    return f"{base}?{'&'.join(params)}" if params else base


_TRACKING_PARAMS = {"fbclid", "gclid"}


def canonical_url(url: str) -> str:
    """重複排除・NEW判定用のURL正規化（リンク表示URLは書き換えない）"""
    raw = url.strip()
    if not raw:
        return ""
    try:
        parts = urllib.parse.urlsplit(raw)
        orig_scheme = parts.scheme.lower()
        scheme = "https" if orig_scheme == "http" else orig_scheme
        host = (parts.hostname or "").lower()
        if ":" in host:
            host = f"[{host}]"
        port = parts.port
        if port is not None and not (orig_scheme in ("http", "https") and port in (80, 443)):
            netloc = f"{host}:{port}"
        else:
            netloc = host
        path = parts.path.rstrip("/")
        q_pairs = [
            (k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
            if not k.lower().startswith("utm_") and k.lower() not in _TRACKING_PARAMS
        ]
        q_pairs.sort()
        query = urllib.parse.urlencode(q_pairs)
        return urllib.parse.urlunsplit((scheme, netloc, path, query, ""))
    except Exception:
        return _strip_utm(raw).split("#", 1)[0].rstrip("/")


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def safe_href(url: str) -> str:
    """URLスキームを検証し、http/https以外は '#' に置換してXSSを防止"""
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return "#"
    return esc(url)


def data_tags(a: dict) -> str:
    return " ".join(a.get("tags", ["other"]) + (["new"] if a.get("is_new") else []))


def load_previous_urls(today: str) -> set[str]:
    """前日以前の最新記事に載っていたURL（UTM除去済み）。NEW判定用"""
    for f in sorted(OUTPUT_DIR.glob("*-neta-trend.md"), reverse=True):
        if f.name[:10] < today:
            hrefs = re.findall(r'<div class="item-title">(?:<span[^>]*>NEW</span> )?<a href="([^"]+)"',
                               f.read_text(encoding="utf-8"))
            return {canonical_url(html.unescape(h)) for h in hrefs}
    return set()


def assign_hotness(articles: list[dict], count_key: str) -> None:
    """ソース内の順位と対数相対値から 0〜1000 の正規化スコアを付与する"""
    if not count_key:
        for a in articles:
            a["hotness"] = 0
        return
    positive = [a for a in articles if (a["meta"].get(count_key, 0) or 0) > 0]
    for a in articles:
        a["hotness"] = 0
    if not positive:
        return
    positive.sort(key=lambda a: a["meta"].get(count_key, 0) or 0, reverse=True)
    n = len(positive)
    max_c = positive[0]["meta"].get(count_key, 0) or 0
    i = 0
    while i < n:
        c = positive[i]["meta"].get(count_key, 0) or 0
        j = i
        while j < n and (positive[j]["meta"].get(count_key, 0) or 0) == c:
            j += 1
        rank_score = (n - 1 - i) / (n - 1) if n > 1 else 1.0
        rel_score = math.log1p(c) / math.log1p(max_c) if max_c > 0 else 0.0
        score = max(1, round((0.6 * rank_score + 0.4 * rel_score) * 1000))
        for k in range(i, j):
            positive[k]["hotness"] = score
        i = j


def standard_item(a: dict, count_icon: str, count_key: str, source_id: str, source_label: str) -> list[str]:
    title  = esc(a["title"])
    url    = safe_href(a["url"])
    date   = a.get("date", "")[5:10]
    count  = a["meta"].get(count_key, 0)
    author = esc(a["meta"].get("author", ""))
    ts     = tag_spans(a.get("tags", ["other"]))
    count_str  = f"{count_icon} {count}" if (count_icon and count) else ""
    author_str = f"@{author}" if author else ""
    src_wrap   = f'<span class="src-wrap"><span class="src">{source_label}</span> &nbsp; </span>'
    meta_parts = [p for p in [date, count_str, author_str] if p] + [ts]
    return [
        f'<div class="item" data-source="{source_id}" data-date="{a.get("date","")}" data-count="{count}" data-hotness="{a.get("hotness", 0)}" data-tags="{data_tags(a)}">',
        f'  <div class="item-title"><a href="{url}" target="_blank" rel="noopener">{title}</a></div>',
        f'  <div class="item-meta">{src_wrap}{" &nbsp; ".join(meta_parts)}</div>',
        "</div>",
    ]


def _strip_html(raw: str) -> str:
    text = re.sub(r"</?p[^>]*>|<br\s*/?>", " ", raw or "", flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    return " ".join(html.unescape(text).split())


def extract_hn_comments(item_json: dict, max_comments: int = 6, max_chars: int = 600) -> list[str]:
    """Algolia HN item JSON から実質的なトップレベルコメントを抽出する"""
    children = item_json.get("children") or []
    substantial: list[tuple[int, int, str]] = []
    short_fallback: list[tuple[int, str]] = []
    for idx, c in enumerate(children):
        if not isinstance(c, dict):
            continue
        cleaned = _strip_html(c.get("text") or "")
        if not cleaned or cleaned in ("[deleted]", "[dead]"):
            continue
        replies = len(c.get("children") or [])
        if len(cleaned) >= 60:
            substantial.append((replies, idx, cleaned))
        elif len(cleaned) >= 20:
            short_fallback.append((idx, cleaned))
    substantial.sort(key=lambda x: (-x[0], x[1]))
    picked = [t for _, _, t in substantial[:max_comments]]
    if len(picked) < max_comments:
        for _, t in short_fallback:
            picked.append(t)
            if len(picked) >= max_comments:
                break
    return [t[: max_chars - 1] + "…" if len(t) > max_chars else t for t in picked]


def fetch_hn_comments(object_id: str) -> list[str]:
    if not object_id or not re.fullmatch(r"\d+", object_id):
        return []
    r = get(f"https://hn.algolia.com/api/v1/items/{object_id}", timeout=15)
    if not r:
        return []
    try:
        return extract_hn_comments(r.json())
    except Exception as e:
        print(f"  HN comments parse error [{object_id}]: {e}", file=sys.stderr)
        return []


def _has_japanese(text: str) -> bool:
    return bool(re.search(r"[\u3040-\u309f\u30a0-\u30ff\u4e00-\u9fff]", text or ""))


def load_hn_cache() -> tuple[dict[str, dict[str, str]], dict[str, dict]]:
    raw_items: dict[str, dict] = {}
    if HN_CACHE_PATH.exists():
        try:
            data = json.loads(HN_CACHE_PATH.read_text(encoding="utf-8"))
            if data.get("version") == HN_SUMMARY_VERSION and isinstance(data.get("items"), dict):
                raw_items = {
                    oid: entry for oid, entry in data["items"].items()
                    if isinstance(entry, dict) and isinstance(entry.get("summary"), dict)
                }
        except Exception as e:
            print(f"  [WARN] HN キャッシュ読み込み失敗: {e}", file=sys.stderr)
    # title_ja に日本語が含まれない古いキャッシュは再生成対象にする
    cache = {
        oid: entry["summary"] for oid, entry in raw_items.items()
        if _has_japanese(str(entry["summary"].get("title_ja", "")))
    }
    return cache, raw_items


def save_hn_cache(articles: list[dict], raw_items: dict[str, dict], today: str) -> None:
    cutoff = (datetime.strptime(today, "%Y-%m-%d") - timedelta(days=HN_CACHE_RETENTION_DAYS)).strftime("%Y-%m-%d")
    pruned = {
        oid: entry for oid, entry in raw_items.items()
        if str(entry.get("updated_at", "")) >= cutoff
    }
    for a in articles:
        oid = str(a["meta"].get("object_id", ""))
        summary = a["meta"].get("hn_summary")
        if oid and summary:
            pruned[oid] = {"summary": summary, "updated_at": today}
    HN_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    HN_CACHE_PATH.write_text(
        json.dumps({"version": HN_SUMMARY_VERSION, "items": pruned}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def summarize_hn_articles(articles: list[dict], today: str) -> None:
    """キャッシュにないHN記事だけトップコメントを取得してGeminiで要約する"""
    if not articles:
        return
    cache, raw_items = load_hn_cache()
    targets: list[dict] = []
    cached = 0
    for a in articles:
        oid = str(a["meta"].get("object_id", ""))
        if oid and oid in cache:
            a["meta"]["hn_summary"] = cache[oid]
            cached += 1
        elif oid:
            targets.append(a)

    done = 0
    if targets and GEMINI_API_KEY:
        comments_map: dict[str, list[str]] = {}
        with ThreadPoolExecutor(max_workers=6) as ex:
            futures = {
                ex.submit(fetch_hn_comments, str(a["meta"]["object_id"])): str(a["meta"]["object_id"])
                for a in targets
            }
            for fut in as_completed(futures):
                oid = futures[fut]
                comments_map[oid] = fut.result()

        models = discover_models(GEMINI_API_KEY, os.environ.get("GEMINI_MODEL", ""))
        client = GeminiBatchClient(GEMINI_API_KEY, models, budget_sec=HN_GEMINI_BUDGET_SEC)
        for i in range(0, len(targets), HN_SUMMARY_CHUNK):
            if not client.is_available():
                break
            if i and not client.sleep_within_budget(5):
                break
            part = targets[i:i + HN_SUMMARY_CHUNK]
            items = [
                {
                    "title": a["title"],
                    "url_host": urlparse(a["url"]).hostname or "",
                    "comments": comments_map.get(str(a["meta"]["object_id"]), []),
                }
                for a in part
            ]
            prompt_text = HN_SUMMARY_PROMPT + json.dumps(items, ensure_ascii=False)
            result = client.request_batch(
                prompt_text,
                HN_SUMMARY_SCHEMA,
                HN_SUMMARY_KEYS,
                len(part),
                list_keys=HN_SUMMARY_LIST_KEYS,
            )
            for a, r in zip(part, result or []):
                a["meta"]["hn_summary"] = r
                done += 1

        # title_ja が英語のまま返ったものだけ1回だけ再要求
        untranslated = [
            a for a in targets
            if a["meta"].get("hn_summary")
            and not _has_japanese(str(a["meta"]["hn_summary"].get("title_ja", "")))
        ]
        if untranslated and client.is_available() and client.sleep_within_budget(5):
            print(f"  HN title_ja 未翻訳 {len(untranslated)} 件を再翻訳中...")
            retry_items = [
                {
                    "title": a["title"],
                    "url_host": urlparse(a["url"]).hostname or "",
                    "comments": comments_map.get(str(a["meta"]["object_id"]), []),
                }
                for a in untranslated
            ]
            retry_prompt = (
                "【重要】title_ja が英語のまま残っている項目です。"
                "すべての項目の title_ja を必ず日本語に翻訳してください"
                "（固有名詞だけの短いタイトルは短い日本語補足を括弧で添えること）。\n\n"
                + HN_SUMMARY_PROMPT
                + json.dumps(retry_items, ensure_ascii=False)
            )
            retry_result = client.request_batch(
                retry_prompt,
                HN_SUMMARY_SCHEMA,
                HN_SUMMARY_KEYS,
                len(untranslated),
                list_keys=HN_SUMMARY_LIST_KEYS,
            )
            for a, r in zip(untranslated, retry_result or []):
                if _has_japanese(str(r.get("title_ja", ""))):
                    a["meta"]["hn_summary"] = r

    if done or not HN_CACHE_PATH.exists():
        save_hn_cache(articles, raw_items, today)
    print(f"  HN Gemini要約: {done}/{len(targets)} 件（キャッシュ {cached} 件）")


def hn_item(a: dict, source_id: str, source_label: str) -> list[str]:
    title    = esc(a["title"])
    hn_sum   = a["meta"].get("hn_summary")
    deepl_ja = str(a["meta"].get("title_ja", "")).strip()
    url      = safe_href(a["url"])
    pts      = a["meta"].get("points", 0)
    cmts     = a["meta"].get("comments", 0)
    date     = a.get("date", "")[5:10]
    ts       = tag_spans(a.get("tags", ["other"]))
    src_wrap = f'<span class="src-wrap"><span class="src">{source_label}</span> &nbsp; </span>'
    meta_parts = [p for p in [date, f"🔥 {pts}" if pts else "", f"💬 {cmts}" if cmts else ""] if p] + [ts]
    sum_title_raw = str(hn_sum.get("title_ja", "")).strip() if hn_sum else deepl_ja
    title_ja_line = (
        sum_title_raw
        if sum_title_raw and sum_title_raw.lower() != a["title"].strip().lower()
        else ""
    )
    lines = [
        f'<div class="item" data-source="{source_id}" data-date="{a.get("date","")}" data-count="{pts}" data-hotness="{a.get("hotness", 0)}" data-tags="{data_tags(a)}">',
        f'  <div class="item-title"><a href="{url}" target="_blank" rel="noopener">{title}</a></div>',
    ]
    if title_ja_line:
        lines.append(f'  <div class="item-title-ja">{esc(title_ja_line)}</div>')
    lines.append(f'  <div class="item-meta">{src_wrap}{" &nbsp; ".join(meta_parts)}</div>')
    if hn_sum:
        overview = esc(str(hn_sum.get("overview", "")))
        discussion = esc(str(hn_sum.get("discussion", "")))
        voices = [
            esc(s) for v in (hn_sum.get("voices") or [])
            if (s := str(v).strip().strip("「」"))
        ]
        parts = [f"<b>どんな内容？</b> {overview}", f"<b>HNでの反応</b> {discussion}"]
        if voices:
            parts.append("<b>主なコメント</b><br>" + "<br>".join(f"・「{v}」" for v in voices))
        lines += [
            "  <details>",
            '    <summary>要約・HNの反応</summary>',
            f'    <blockquote>{"<br>".join(parts)}</blockquote>',
            "  </details>",
        ]
    lines.append("</div>")
    return lines


def by_latest(articles: list[dict]) -> list[dict]:
    return sorted(articles, key=lambda a: a.get("date", ""), reverse=True)


def main():
    now = datetime.now(JST)
    date_label = now.strftime("%Y-%m-%d")
    time_label = now.strftime("%H:%M")
    build_id   = now.strftime("%Y%m%d%H%M%S")

    print("収集開始...")

    with ThreadPoolExecutor(max_workers=6) as ex:
        f_zenn     = ex.submit(collect_zenn)
        f_qiita    = ex.submit(collect_qiita)
        f_hatena   = ex.submit(collect_hatena)
        f_blog     = ex.submit(collect_hatena_blog)
        f_hn       = ex.submit(collect_hn)
        f_slides   = ex.submit(collect_slides)

    zenn_articles    = f_zenn.result()
    qiita_articles   = f_qiita.result()
    hatena_articles  = f_hatena.result()
    blog_articles    = f_blog.result()
    hn_articles      = f_hn.result()
    slides_articles  = f_slides.result()

    print(f"  Zenn: {len(zenn_articles)}, Qiita: {len(qiita_articles)}, "
          f"はてな: {len(hatena_articles)}, Blog: {len(blog_articles)}, "
          f"HN: {len(hn_articles)}, Slides: {len(slides_articles)}")

    # --- 日付フィルタ（Zennはトレンドなのでフィルタなし、他は14日）---
    cutoff = (now - timedelta(days=14)).strftime("%Y-%m-%d")
    def recent(arts: list[dict]) -> list[dict]:
        """date が cutoff 以降の記事のみ残す。日付なし記事は保持。"""
        return [a for a in arts if not a.get("date") or a["date"][:10] >= cutoff]
    # Zennはorder=weeklyでその日のトレンド取得済みなのでフィルタ不要
    qiita_articles  = recent(qiita_articles)
    hatena_articles = recent(hatena_articles)
    slides_articles = recent(slides_articles)
    # blogは1ヶ月の検索RSSなのでフィルタ不要
    print(f"  日付フィルタ後 → Zenn: {len(zenn_articles)}(フィルタなし), Qiita: {len(qiita_articles)}, "
          f"はてな: {len(hatena_articles)}, Blog: {len(blog_articles)}, "
          f"Slides: {len(slides_articles)}")

    # --- タブ間の重複排除（先のタブを優先、UTMパラメータ除去して比較）---
    global_seen: set[str] = set()
    def dedup(arts: list[dict]) -> list[dict]:
        result = []
        for a in arts:
            canonical = canonical_url(a["url"])
            if canonical not in global_seen:
                global_seen.add(canonical)
                result.append(a)
        return result
    zenn_articles   = dedup(zenn_articles)
    qiita_articles  = dedup(qiita_articles)
    hatena_articles = dedup(hatena_articles)
    blog_articles   = dedup(blog_articles)
    hn_articles     = dedup(hn_articles)
    slides_articles  = dedup(slides_articles)
    print(f"  重複排除後 → Zenn: {len(zenn_articles)}, Qiita: {len(qiita_articles)}, "
          f"はてな: {len(hatena_articles)}, Blog: {len(blog_articles)}, "
          f"HN: {len(hn_articles)}, Slides: {len(slides_articles)}")

    all_articles = (zenn_articles + qiita_articles + hatena_articles
                    + blog_articles + hn_articles + slides_articles)
    if not all_articles:
        print("エラー: 取得できた記事が 0 件のため保存を中止します", file=sys.stderr)
        sys.exit(1)

    assign_hotness(zenn_articles, "likes")
    assign_hotness(qiita_articles, "likes")
    assign_hotness(hatena_articles, "bookmarks")
    assign_hotness(blog_articles, "bookmarks")
    assign_hotness(hn_articles, "points")
    assign_hotness(slides_articles, "")

    prev_urls = load_previous_urls(date_label)
    for a in all_articles:
        a["is_new"] = canonical_url(a["url"]) not in prev_urls
    print(f"  NEW: {sum(a['is_new'] for a in all_articles)} / {len(all_articles)}")

    summarize_hn_articles(hn_articles, date_label)

    preview_mode = os.environ.get("OUTPUT_MODE", "post").strip().lower() == "preview"
    if preview_mode:
        front_matter = [
            "---",
            "layout: post",
            f'title: "[TEST] {date_label} : ニュース"',
            f"date: {date_label} {time_label}:00 +0900",
            "permalink: /preview/daily/",
            "---",
        ]
    else:
        front_matter = [
            "---",
            "layout: post",
            f'title: "{date_label} : ニュース"',
            f"date: {date_label} {time_label}:00 +0900",
            "categories: [daily]",
            "---",
        ]

    lines: list[str] = [
        *front_matter,
        "",
        CSS,
        "",
        TAB_NAV,
        build_filter_bar(all_articles),
        "",
    ]

    sources = [
        ("zenn",   "Zenn",   zenn_articles,   lambda a, sid, sl: standard_item(a, "❤️", "likes", sid, sl)),
        ("qiita",  "Qiita",  qiita_articles,  lambda a, sid, sl: standard_item(a, "👍", "likes", sid, sl)),
        ("hatena", "はてな", hatena_articles, lambda a, sid, sl: standard_item(a, "🔖", "bookmarks", sid, sl)),
        ("blog",   "Blog",   blog_articles,   lambda a, sid, sl: standard_item(a, "🔖", "bookmarks", sid, sl)),
        ("hn",     "HN",     hn_articles,     hn_item),
        ("slides", "Slides", slides_articles, lambda a, sid, sl: standard_item(a, "", "", sid, sl)),
    ]
    lines.append('<div id="item-list" class="mode-single">')
    for tab_id, label, arts, item_fn in sources:
        for a in by_latest(arts):
            lines += item_fn(a, tab_id, label)
    lines.append('<div id="new-divider" class="new-divider" style="display:none;">ここから前回までの記事</div>')
    lines.append("</div>")
    lines += [
        "",
        '<div id="credit-slides" class="item-meta" style="margin-top:12px;display:none;">',
        '引用: <a href="https://yuji.software/tech_slideshare/" target="_blank" rel="noopener">勉強会スライドbot</a>'
        ' by <a href="https://github.com/YujiSoftware" target="_blank" rel="noopener">YujiSoftware</a>',
        '</div>',
        "",
        f'<div class="kindle-footer"><a class="kindle-btn" href="{KINDLE_DAILY_URL}" target="_blank" rel="noopener">Kindle 日替わりセール</a></div>',
        "",
        SWITCH_JS,
        "",
        f"<!-- build-id: {build_id} -->",
        "",
    ]

    if preview_mode:
        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
        out_path = PREVIEW_DIR / "daily.md"
    else:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{date_label}-neta-trend.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"保存: {out_path}")
    if deepl_chars_used:
        print(f"  DeepL消費文字数: {deepl_chars_used:,} 文字")

    # Slack通知用メタ情報をファイルに書き出す
    date_path = now.strftime("%Y/%m/%d")
    site_url = os.environ.get("SITE_URL", "https://canon-so8.github.io/news-claw")
    page_url = f"{site_url}/preview/daily/" if preview_mode else f"{site_url}/daily/{date_path}/neta-trend/"
    try:
        Path("/tmp/daily_meta.json").write_text(
            json.dumps({"url": page_url, "build_id": build_id}),
            encoding="utf-8",
        )
    except Exception:
        pass
    return str(out_path)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
HF Daily Papers 収集スクリプト
Claude Code 不要 - HF API から直接データ取得してJekyll Markdownを生成
"""
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from html import escape, unescape
from pathlib import Path
from urllib.parse import urlparse

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from gemini_client import GeminiBatchClient, discover_models

JST = timezone(timedelta(hours=9))
REPO_ROOT = Path(__file__).parent.parent
OUTPUT_DIR = REPO_ROOT / "_posts" / "arxiv"
PREVIEW_DIR = REPO_ROOT / "preview"
CACHE_PATH = REPO_ROOT / "cache" / "eli5_cache.json"
CACHE_RETENTION_DAYS = 60

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

# --- ジャンル判定（1論文1主分野 MECE。title → ai_keywords → summary の順で判定）---
def _load_genre_config() -> tuple[list[tuple[str, str, list[str]]], set[str]]:
    cfg_path = REPO_ROOT / "config" / "paper_genres.json"
    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    genres = [(g["key"], g["label"], list(g["keywords"])) for g in data["genres"]]
    weak = set(data.get("weak_keywords", []))
    return genres, weak


PAPER_GENRES, WEAK_KEYWORDS = _load_genre_config()
PAPER_GENRE_LABELS = {k: label for k, label, _ in PAPER_GENRES} | {"other": "Other"}
_GENRE_ORDER = {key: i for i, (key, _, _) in enumerate(PAPER_GENRES)}



def _kw_pattern(kw: str) -> re.Pattern:
    tail = r"(?![a-z])" if len(kw) <= 4 or not kw[-1].isalnum() else ""
    return re.compile(r"(?<![a-z0-9])" + re.escape(kw) + tail)


_KEYWORDS = [
    (_kw_pattern(kw), key, 1 if kw in WEAK_KEYWORDS else 3)
    for kw, key in sorted(((kw, key) for key, _, kws in PAPER_GENRES for kw in kws), key=lambda x: -len(x[0]))
]


def _score(text: str) -> dict[str, int]:
    scores: dict[str, int] = {}
    t = text.lower()
    for pattern, key, weight in _KEYWORDS:
        t, n = pattern.subn(" ", t)
        if n:
            scores[key] = scores.get(key, 0) + weight
    return scores


def classify_paper(paper: dict) -> str:
    """title → ai_keywords → summary の順でスコア最多の1分野を返す"""
    scores = (
        _score(paper.get("title", ""))
        or _score(" ".join(paper.get("ai_keywords", [])))
        or _score(paper.get("summary", ""))
    )
    if not scores:
        return "other"
    return max(scores, key=lambda k: (scores[k], -_GENRE_ORDER[k]))


CSS = """<style>
.tag { font-size: 0.72rem; font-weight: 700; padding: 2px 7px; border-radius: 3px; white-space: nowrap; }
.tag-safety   { color: #c62828; background: #ffebee; }
.tag-robotics { color: #283593; background: #e8eaf6; }
.tag-audio    { color: #c2185b; background: #fce4ec; }
.tag-vision   { color: #1a6bbf; background: #e8f0fb; }
.tag-agent    { color: #bf5a00; background: #fff3e0; }
.tag-train    { color: #6a1b9a; background: #f3e5f5; }
.tag-llm      { color: #00695c; background: #e0f2f1; }
.tag-hf       { color: #ff6b35; background: #fff0eb; }
.tag-new      { color: #fff; background: #d32f2f; }
.tag-other    { color: #666; background: #f2f2f2; }
.tab-nav { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 0.5rem; }
.tab-btn { padding: 5px 13px; border: none; border-radius: 20px; cursor: pointer; font-size: 0.82rem; font-weight: 700; background: #e8e8e8; color: #444; }
.tab-btn.active { background: #333; color: #fff; }
.tab-btn.empty { opacity: 0.35; }
.sort-bar { display: flex; gap: 5px; flex-wrap: wrap; margin-bottom: 1.2rem; }
.sort-btn { padding: 3px 11px; border: 1px solid #ccc; border-radius: 20px; cursor: pointer; font-size: 0.75rem; font-weight: 700; background: #fff; color: #666; transition: all 0.15s; }
.sort-btn.active { background: #333; color: #fff; border-color: #333; }
.sort-btn.new-toggle.on { background: #d32f2f; color: #fff; border-color: #d32f2f; }
.sort-btn.gh-toggle.on { background: #2a8a4a; color: #fff; border-color: #2a8a4a; }
.new-divider { font-size: 0.75rem; color: #888; text-align: center; padding: 10px 0 4px; border-bottom: 1px dashed #ccc; margin-top: 0.8rem; }
.paper { margin-bottom: 0; border-top: 1px solid rgba(128,128,128,0.35); padding-top: 1.2rem; margin-top: 0.8rem; }
.paper:first-of-type { border-top: none; padding-top: 0; margin-top: 0; }
.new-divider + .paper { border-top: none; padding-top: 0.6rem; }
details { margin-top: -6px; }
details summary { cursor: pointer; font-size: 0.82rem; color: #111; }
details blockquote { font-size: 0.85rem; line-height: 1.7; margin: 8px 0 0 0; padding: 8px 12px; color: #333; border-left: 3px solid #ddd; background: transparent; }
</style>"""


def build_tab_nav(papers: list[dict]) -> str:
    has_other = any(p.get("genre") == "other" for p in papers)
    genre_buttons = [
        f'  <button class="tab-btn genre-btn" data-tag="{key}" onclick="toggleGenre(this)">{label} <span class="cnt"></span></button>'
        for key, label, _ in PAPER_GENRES
    ]
    if has_other:
        genre_buttons.append(
            f'  <button class="tab-btn genre-btn" data-tag="other" onclick="toggleGenre(this)">{PAPER_GENRE_LABELS["other"]} <span class="cnt"></span></button>'
        )
    nav = [
        '<div class="tab-nav">',
        '  <button id="genre-all" class="tab-btn active" onclick="clearGenres()">ALL <span class="cnt"></span></button>',
        *genre_buttons,
        '</div>',
        '<div class="sort-bar">',
        '  <button class="sort-btn active" data-sort="upvotes" onclick="setSort(\'upvotes\',this)">Upvotes</button>',
        '  <button class="sort-btn" data-sort="stars" onclick="setSort(\'stars\',this)">Stars</button>',
        '  <button class="sort-btn" data-sort="latest" onclick="setSort(\'latest\',this)">Latest</button>',
        '  <button id="toggle-new" class="sort-btn new-toggle" onclick="toggleNew(this)">NEW <span class="cnt"></span></button>',
        '  <button id="toggle-gh" class="sort-btn gh-toggle" onclick="toggleGh(this)">GitHub <span class="cnt"></span></button>',
        '  <button id="toggle-details" class="sort-btn" onclick="toggleAllDetails(this)">要約をすべて開く</button>',
        '</div>',
    ]
    return "\n".join(nav)


FILTER_JS = """<script>
let _sort = 'upvotes';
let _onlyNew = false;
let _onlyGh = false;
let _allOpen = false;
const _genres = new Set();
const isNew = p => (p.dataset.tags || '').split(' ').includes('new');
const hasGh = p => p.dataset.github === '1';
const matchesGenre = p => {
  if (_genres.size === 0) return true;
  const tags = (p.dataset.tags || '').split(' ');
  return [..._genres].some(g => tags.includes(g));
};

function clearGenres() {
  _genres.clear();
  document.querySelectorAll('.genre-btn').forEach(b => b.classList.remove('active'));
  document.getElementById('genre-all').classList.add('active');
  applyFilter();
}

function toggleGenre(btn) {
  const g = btn.dataset.tag;
  if (_genres.has(g)) _genres.delete(g); else _genres.add(g);
  btn.classList.toggle('active', _genres.has(g));
  document.getElementById('genre-all').classList.toggle('active', _genres.size === 0);
  applyFilter();
}

function toggleNew(btn) {
  _onlyNew = !_onlyNew;
  btn.classList.toggle('on', _onlyNew);
  applyFilter();
}

function toggleGh(btn) {
  _onlyGh = !_onlyGh;
  btn.classList.toggle('on', _onlyGh);
  applyFilter();
}

function toggleAllDetails(btn) {
  _allOpen = !_allOpen;
  document.querySelectorAll('#paper-list .paper').forEach(p => {
    if (p.style.display === 'none') return;
    const d = p.querySelector('details');
    if (d) d.open = _allOpen;
  });
  btn.textContent = _allOpen ? '要約をすべて閉じる' : '要約をすべて開く';
}

function setSort(mode, btn) {
  _sort = mode;
  document.querySelectorAll('.sort-btn[data-sort]').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  sortPapers();
  applyFilter();
}

function sortPapers() {
  const list = document.getElementById('paper-list');
  const papers = Array.from(list.querySelectorAll('.paper'));
  papers.sort((a, b) => {
    if (isNew(a) !== isNew(b)) return isNew(a) ? -1 : 1;
    if (_sort === 'stars') {
      const sc = parseInt(b.dataset.stars || '0') - parseInt(a.dataset.stars || '0');
      if (sc !== 0) return sc;
    } else if (_sort === 'latest') {
      const dc = (b.dataset.date || '').localeCompare(a.dataset.date || '');
      if (dc !== 0) return dc;
    }
    return parseInt(b.dataset.upvotes || '0') - parseInt(a.dataset.upvotes || '0');
  });
  papers.forEach(p => list.appendChild(p));
}

function applyFilter() {
  const list = document.getElementById('paper-list');
  const papers = Array.from(list.querySelectorAll('.paper'));
  let baseCount = 0;
  let newCount = 0;
  let ghCount = 0;
  papers.forEach(p => {
    const baseOk = (!_onlyNew || isNew(p)) && (!_onlyGh || hasGh(p));
    const gOk = matchesGenre(p);
    if (baseOk) baseCount++;
    if (gOk && (!_onlyGh || hasGh(p)) && isNew(p)) newCount++;
    if (gOk && (!_onlyNew || isNew(p)) && hasGh(p)) ghCount++;
    p.style.display = (baseOk && gOk) ? '' : 'none';
  });
  document.querySelector('#genre-all .cnt').textContent = baseCount;
  document.querySelector('#toggle-new .cnt').textContent = newCount;
  document.querySelector('#toggle-gh .cnt').textContent = ghCount;
  document.querySelectorAll('.genre-btn').forEach(b => {
    const sel = '.paper[data-tags~="' + b.dataset.tag + '"]'
      + (_onlyNew ? '[data-tags~="new"]' : '')
      + (_onlyGh ? '[data-github="1"]' : '');
    const n = list.querySelectorAll(sel).length;
    b.querySelector('.cnt').textContent = n;
    b.classList.toggle('empty', n === 0);
  });
  const div = document.getElementById('new-divider');
  if (!_onlyNew) {
    const visible = papers.filter(p => p.style.display !== 'none');
    const firstOld = visible.find(p => !isNew(p));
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

sortPapers();
applyFilter();
</script>"""


_thread_local = threading.local()


def _get_session() -> requests.Session:
    session = getattr(_thread_local, "session", None)
    if session is None:
        session = requests.Session()
        retry = Retry(total=3, backoff_factor=1.5, status_forcelist=[429, 500, 502, 503, 504])
        session.mount("https://", HTTPAdapter(max_retries=retry))
        session.headers.update({
            "User-Agent": f"news-claw/1.0 (+{os.environ.get('REPO_URL', 'https://github.com/news-claw')})",
            "Accept": "application/json",
        })
        _thread_local.session = session
    return session


def fetch_papers(date_str: str) -> list[dict]:
    url = f"https://huggingface.co/api/daily_papers?date={date_str}"
    for attempt in range(3):
        try:
            resp = _get_session().get(url, timeout=30)
            resp.raise_for_status()
            data = resp.json()
            print(f"  {date_str}: {len(data)} 件")
            return data
        except Exception as e:
            print(f"  {date_str}: attempt {attempt+1} error ({e})", file=sys.stderr)
            if attempt < 2:
                time.sleep(2 ** attempt)
    return []


ELI5_KEYS = [("problem", "どんな問題？"), ("idea", "どうやった？"), ("impact", "何がうれしい？")]
ELI5_CHUNK = 5
# プロンプトを変えたら上げる。古い版の要約はキャッシュとして使わず作り直す
ELI5_VERSION = 2
# Geminiに使う合計時間の上限。超えた分は英語abstractで出し、次回の実行で要約する
GEMINI_BUDGET_SEC = 300

ELI5_PROMPT = """あなたは機械学習の論文を、専門外のエンジニアにも一読で分かるように紹介する解説者です。
下のJSON配列の各要素（title と abstract）について、ELI5（5歳児にも分かるくらい噛み砕く）の考え方で、次の3項目を日本語で書いてください。

- problem: どんな困りごとを解決したいのか。それがなぜ困るのか、背景も含めて書く
- idea: どうやって解決したのか。仕組みを順を追って書き、できるだけ身近なもののたとえを使う（無理なたとえは不要）
- impact: 結果として何がうれしいのか。それで何ができるようになるかまで書く。abstractに数値があれば1〜2個入れる

書き方のルール:
- 各項目は2〜3文、100〜150字。「〜する」「〜だ」の常体で書く
- 専門用語は必要なときだけ使い、初出で（）に一言の説明を付ける。例: ファインチューニング（学習済みモデルの追加学習）
- モデル名・手法名・データセット名は英語のまま
- abstractに書かれていないことは書かない。誇張しない

入力と同じ順番・同じ件数で返すこと。

"""

ELI5_SCHEMA = {
    "type": "ARRAY",
    "items": {
        "type": "OBJECT",
        "properties": {k: {"type": "STRING"} for k, _ in ELI5_KEYS},
        "required": [k for k, _ in ELI5_KEYS],
    },
}


def load_previous(today: str) -> tuple[set[str], dict[str, dict[str, str]], dict[str, dict]]:
    """前日以前の最新記事の論文ID（NEW判定用）と、外部JSONキャッシュのELI5要約を返す"""
    files = sorted(OUTPUT_DIR.glob("*-neta-trend-hf.md"))
    prev_ids: set[str] = set()
    for f in reversed(files):
        if f.name[:10] < today:
            prev_ids = set(re.findall(r'arxiv\.org/abs/([0-9.]+)"', f.read_text(encoding="utf-8")))
            break

    raw_items: dict[str, dict] = {}
    if CACHE_PATH.exists():
        try:
            data = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
            if data.get("version") == ELI5_VERSION and isinstance(data.get("items"), dict):
                raw_items = {
                    pid: entry for pid, entry in data["items"].items()
                    if isinstance(entry, dict) and isinstance(entry.get("eli5"), dict)
                }
        except Exception as e:
            print(f"  [WARN] ELI5 キャッシュ読み込み失敗: {e}", file=sys.stderr)
    else:
        # 初回移行時のみ、直近の過去記事HTMLの data-eli5 属性からシードする
        for f in files[-5:]:
            f_date = f.name[:10]
            for block in f.read_text(encoding="utf-8").split('<div class="paper"')[1:]:
                m_id = re.search(r'arxiv\.org/abs/([0-9.]+)"', block)
                m_eli5 = re.search(rf'<details data-eli5="([^"]*)" data-v="{ELI5_VERSION}">', block)
                if m_id and m_eli5:
                    try:
                        raw_items[m_id.group(1)] = {
                            "eli5": json.loads(unescape(m_eli5.group(1))),
                            "updated_at": f_date,
                        }
                    except json.JSONDecodeError:
                        pass

    cache = {pid: entry["eli5"] for pid, entry in raw_items.items()}
    return prev_ids, cache, raw_items


def save_eli5_cache(papers: list[dict], raw_items: dict[str, dict], today: str) -> None:
    """ELI5要約を外部JSONキャッシュに保存し、古いエントリを削除する"""
    cutoff = (datetime.strptime(today, "%Y-%m-%d") - timedelta(days=CACHE_RETENTION_DAYS)).strftime("%Y-%m-%d")
    pruned = {
        pid: entry for pid, entry in raw_items.items()
        if str(entry.get("updated_at", "")) >= cutoff
    }
    for p in papers:
        if p.get("eli5"):
            pruned[p["id"]] = {"eli5": p["eli5"], "updated_at": today}
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(
        json.dumps({"version": ELI5_VERSION, "items": pruned}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def summarize_papers(papers: list[dict], cache: dict[str, dict[str, str]]) -> None:
    """キャッシュにない論文だけ Gemini でELI5要約。失敗した論文は英語abstractのまま"""
    targets = []
    for p in papers:
        p["eli5"] = cache.get(p["id"])
        if not p["eli5"] and p["summary"]:
            targets.append(p)
    done = 0
    if targets and GEMINI_API_KEY:
        models = discover_models(GEMINI_API_KEY, os.environ.get("GEMINI_MODEL", ""))
        client = GeminiBatchClient(GEMINI_API_KEY, models, budget_sec=GEMINI_BUDGET_SEC)
        required_keys = [k for k, _ in ELI5_KEYS]
        for i in range(0, len(targets), ELI5_CHUNK):
            if not client.is_available():
                break
            if i and not client.sleep_within_budget(5):  # 無料枠の1分あたり上限対策
                break
            part = targets[i:i + ELI5_CHUNK]
            items = [{"title": p["title"], "abstract": p["summary"]} for p in part]
            prompt_text = ELI5_PROMPT + json.dumps(items, ensure_ascii=False)
            result = client.request_batch(prompt_text, ELI5_SCHEMA, required_keys, len(part))
            for p, r in zip(part, result or []):
                p["eli5"] = r
                done += 1
    print(f"ELI5要約: {done}/{len(targets)} 件（キャッシュ {len(papers) - len(targets)} 件）")


def main():
    now = datetime.now(JST)
    dates = [(now - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)]

    # 7日分を並列取得（max_workers=3でレート制限回避）
    results: dict[str, list] = {}
    with ThreadPoolExecutor(max_workers=3) as ex:
        futures = {ex.submit(fetch_papers, d): d for d in dates}
        for fut in as_completed(futures):
            d = futures[fut]
            results[d] = fut.result()

    # 重複排除しながら統合
    seen_ids: set[str] = set()
    all_papers: list[dict] = []
    for d in dates:
        for entry in results.get(d, []):
            paper = entry.get("paper", {})
            pid = paper.get("id")
            if not pid or pid in seen_ids:
                continue
            seen_ids.add(pid)
            all_papers.append({
                "id": pid,
                "title": paper.get("title", ""),
                "summary": " ".join((paper.get("summary") or "").split()),
                "upvotes": paper.get("upvotes", 0) or 0,
                "github_stars": paper.get("githubStars", 0) or 0,
                "github_repo": paper.get("githubRepo"),
                "hf_date": d,
                "first_author": ((paper.get("authors") or [{}])[0]).get("name", ""),
                "ai_keywords": paper.get("ai_keywords", []),
            })

    print(f"取得: {len(all_papers)} 件（重複排除後）")

    # フィルタリング
    filtered = [p for p in all_papers if p["upvotes"] >= 5 or p["github_stars"] >= 10]
    if len(filtered) < 5:
        filtered = [p for p in all_papers if p["upvotes"] >= 2]
    filtered.sort(key=lambda p: p["upvotes"], reverse=True)
    filtered = filtered[:30]

    print(f"フィルタ後: {len(filtered)} 件")
    if not filtered:
        print("エラー: 取得できた論文が 0 件のため保存を中止します", file=sys.stderr)
        sys.exit(1)

    date_label = now.strftime("%Y-%m-%d")
    time_label = now.strftime("%H:%M")
    build_id = now.strftime("%Y%m%d%H%M%S")

    prev_ids, summary_cache, raw_cache_items = load_previous(date_label)

    # ジャンル分類（1論文1主分野）＋ NEW判定
    for p in filtered:
        p["genre"] = classify_paper(p)
        p["is_new"] = p["id"] not in prev_ids
        p["tags"] = [p["genre"]] + (["new"] if p["is_new"] else [])

    summarize_papers(filtered, summary_cache)
    save_eli5_cache(filtered, raw_cache_items, date_label)

    preview_mode = os.environ.get("OUTPUT_MODE", "post").strip().lower() == "preview"

    # Markdown生成
    if preview_mode:
        front_matter = [
            "---",
            "layout: post",
            f'title: "[TEST] {date_label} : トレンド論文"',
            f"date: {date_label} {time_label}:00 +0900",
            "permalink: /preview/arxiv/",
            "---",
        ]
    else:
        front_matter = [
            "---",
            "layout: post",
            f'title: "{date_label} : トレンド論文"',
            f"date: {date_label} {time_label}:00 +0900",
            "categories: [arxiv]",
            "---",
        ]

    lines: list[str] = [
        *front_matter,
        "",
        CSS,
        "",
        build_tab_nav(filtered),
        "",
        '<div id="paper-list">',
    ]

    for p in filtered:
        genre = p["genre"]
        genre_label = escape(PAPER_GENRE_LABELS.get(genre, "Other"))
        data_tags = " ".join(p["tags"])
        genre_span = f'<span class="tag tag-{genre}">{genre_label}</span>'
        new_span = '<span class="tag tag-new">NEW</span> ' if p["is_new"] else ""
        upvote_span = f'<span class="tag tag-hf">▲ {p["upvotes"]} upvotes</span>'
        star_span = (
            f' <span class="tag tag-hf">★ {p["github_stars"]} stars</span>'
            if p["github_stars"] > 0 else ""
        )
        arxiv_url = f'https://arxiv.org/abs/{escape(p["id"])}'
        hf_date = p.get("hf_date", "")
        title_esc = escape(p["title"])
        author_esc = escape(p["first_author"])
        github_repo_url = p["github_repo"] or ""
        if github_repo_url and urlparse(github_repo_url).scheme in ("http", "https"):
            github_link_html = f' · <a href="{escape(github_repo_url, quote=True)}" target="_blank" rel="noopener">GitHub</a>'
            has_github = "1"
        else:
            github_link_html = ""
            has_github = "0"

        detail_lines = [
            f'<div class="paper" data-tags="{data_tags}" data-upvotes="{p["upvotes"]}" data-stars="{p["github_stars"]}" data-date="{hf_date}" data-github="{has_github}">',
            f'<p>{new_span}<strong><a href="{arxiv_url}" target="_blank" rel="noopener">{title_esc}</a></strong></p>',
            f'<p>{genre_span} {upvote_span}{star_span} · {hf_date[5:]} · {author_esc}{github_link_html}</p>',
        ]
        # 改行が入るとkramdownがHTMLブロックを途中で切るので1行にする
        if p["eli5"]:
            body = "<br>".join(f'<b>{label}</b> {escape(p["eli5"][k])}' for k, label in ELI5_KEYS)
            detail_lines += [
                '<details>',
                '<summary>要約を読む</summary>',
                f'<blockquote>{body}</blockquote>',
                '</details>',
            ]
        elif p["summary"]:
            detail_lines += [
                '<details>',
                '<summary>Abstract（英語）</summary>',
                f'<blockquote>{escape(p["summary"])}</blockquote>',
                '</details>',
            ]
        detail_lines += ["</div>", ""]
        lines += detail_lines

    lines += [
        '<div id="new-divider" class="new-divider" style="display:none;">ここから前回までの論文</div>',
        "</div>",
        "",
        FILTER_JS,
        "",
        f"<!-- build-id: {build_id} -->",
        "",
    ]

    # ファイル保存（本番は同日上書き、テストはプレビュー固定パス）
    if preview_mode:
        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
        out_path = PREVIEW_DIR / "arxiv.md"
    else:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{date_label}-neta-trend-hf.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"保存: {out_path}")

    # Slack通知用メタ情報をファイルに書き出す
    date_path = now.strftime("%Y/%m/%d")
    site_url = os.environ.get("SITE_URL", "https://canon-so8.github.io/news-claw")
    page_url = f"{site_url}/preview/arxiv/" if preview_mode else f"{site_url}/arxiv/{date_path}/neta-trend-hf/"
    try:
        Path("/tmp/hf_meta.json").write_text(
            json.dumps({"url": page_url, "build_id": build_id}),
            encoding="utf-8",
        )
    except Exception:
        pass
    return str(out_path)


if __name__ == "__main__":
    main()

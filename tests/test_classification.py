import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import collect_daily_news as dn  # noqa: E402
import collect_hf_papers as hf  # noqa: E402
import archive_old_posts as arch  # noqa: E402
import gemini_client as gc  # noqa: E402
from datetime import date


@pytest.mark.parametrize("filename", ["daily_genres.json", "paper_genres.json"])
def test_genre_config_integrity(filename):
    data = json.loads((REPO_ROOT / "config" / filename).read_text(encoding="utf-8"))
    keys = [g["key"] for g in data["genres"]]
    assert len(keys) == len(set(keys)), f"Duplicate genre keys in {filename}"
    for kw in data["weak_keywords"]:
        assert kw and kw == kw.lower(), f"Invalid weak keyword: {kw!r}"
    for g in data["genres"]:
        assert g["key"] and g["label"] and g["keywords"]
        for kw in g["keywords"]:
            assert kw and kw == kw.lower(), f"Keyword must be non-empty lowercase: {kw!r}"


@pytest.mark.parametrize(
    "title, expected",
    [
        ("重大な脆弱性 CVE-2026-1234 への緊急パッチ適用", "sec"),
        ("Claude Code で作る自動化ツール", "agent"),
        ("ChatGPT と RAG を使ったチャットボット構築", "llm"),
        ("PyTorch で学ぶ深層学習と時系列予測", "ml"),
        ("Kubernetes 監視と OpenTelemetry 運用入門", "infra"),
        ("React と Next.js で作るフロントエンド", "web"),
        ("Rust のコンパイラと型安全テスト設計", "tools"),
        ("エンジニアのキャリアと 1on1 マネジメント", "career"),
        ("NVIDIA 決算と半導体市場の動向", "biz"),
        ("Today I baked sourdough bread", "other"),
    ],
)
def test_daily_classify_each_genre(title, expected):
    assert dn.classify_tags(title) == [expected]


def test_daily_classify_regressions():
    assert dn.classify_tags("Model evaluation benchmark") != ["tools"]
    assert dn.classify_tags("Organization design tips") != ["ml"]
    assert dn.classify_tags("AIで始めるKubernetes監視入門") == ["infra"]
    # タイトルに一致がある場合、説明文に別分野の語があってもタイトル判定を優先する
    assert dn.classify_tags("React 19 入門", desc="脆弱性セキュリティ対策まとめ") == ["web"]
    # タイトル無一致のときのみ説明文を使う
    assert dn.classify_tags("今週のまとめ", desc="Kubernetes の障害運用") == ["infra"]


def test_canonical_url_normalization():
    base = dn.canonical_url("https://example.com/posts/123?id=42&lang=ja")
    variants = [
        "http://EXAMPLE.COM:80/posts/123/?lang=ja&id=42&utm_source=x&utm_medium=social#top",
        "https://example.com:443/posts/123/?fbclid=abc&gclid=xyz&id=42&lang=ja#section-2",
        "  https://Example.com/posts/123?lang=ja&id=42  ",
    ]
    for url in variants:
        assert dn.canonical_url(url) == base
    assert dn.canonical_url("https://example.com/posts/123?id=99&lang=ja") != base


def test_qiita_token_isolation():
    assert "Authorization" not in dn._get_session().headers
    called = []
    with patch.object(dn, "get", side_effect=lambda url, **kw: called.append((url, kw.get("headers")))):
        with patch.object(dn, "QIITA_TOKEN", "dummy-token"):
            assert dn.get_qiita_api("https://evil.example.com/api/v2/items") is None
            assert dn.get_qiita_api("http://qiita.com/api/v2/items") is None
            assert dn.get_qiita_api("https://qiita.com.evil.com/api/v2/items") is None
            dn.get_qiita_api("https://qiita.com/api/v2/items")
    assert called == [("https://qiita.com/api/v2/items", {"Authorization": "Bearer dummy-token"})]


@pytest.mark.parametrize(
    "title, expected",
    [
        ("Jailbreak Defense and Guardrails for Language Models", "safety"),
        ("Dexterous Manipulation for Humanoid Robotics", "robotics"),
        ("Zero-Shot Text-to-Speech Acoustic Modeling", "audio"),
        ("Streaming 3D Gaussian Splatting for Video Rendering", "vision"),
        ("Self-Managing Agent Teams Achieve Collective Intelligence", "agent"),
        ("Hardware-Efficient Mixture-of-Experts Quantization", "train"),
        ("Hidden Positives: Why Code Retrieval Benchmarks Underestimate Model Quality", "llm"),
        ("Intellect-4", "other"),
    ],
)
def test_paper_classify_each_genre(title, expected):
    assert hf.classify_paper({"title": title, "ai_keywords": [], "summary": ""}) == expected


def test_paper_classify_regressions_and_fallback():
    assert hf.classify_paper({"title": "Reacting to Adversarial Perturbations", "ai_keywords": [], "summary": ""}) == "safety"
    assert hf.classify_paper({"title": "Organization Dynamics in Multi-Agent Systems", "ai_keywords": [], "summary": ""}) == "agent"
    # title 無一致 → ai_keywords → summary の順にフォールバック
    assert hf.classify_paper({"title": "Project Atlas", "ai_keywords": ["humanoid robotics"], "summary": "speech"}) == "robotics"
    assert hf.classify_paper({"title": "Project Atlas", "ai_keywords": [], "summary": "novel speech vocoder"}) == "audio"


def test_archive_old_posts(tmp_path):
    daily_dir = tmp_path / "_posts" / "daily_news"
    arxiv_dir = tmp_path / "_posts" / "arxiv"
    daily_dir.mkdir(parents=True)
    arxiv_dir.mkdir(parents=True)

    # daily: 2 old + 1 recent -> moves 2 old, keeps 1 recent
    (daily_dir / "2026-09-01-neta-trend.md").write_text("old1", encoding="utf-8")
    (daily_dir / "2026-10-24-neta-trend.md").write_text("old2", encoding="utf-8")
    (daily_dir / "2026-10-25-neta-trend.md").write_text("keep", encoding="utf-8")

    # arxiv: all old -> safety guard keeps latest 1 file in _posts
    (arxiv_dir / "2026-08-01-neta-trend-hf.md").write_text("old1", encoding="utf-8")
    (arxiv_dir / "2026-09-01-neta-trend-hf.md").write_text("keep-latest", encoding="utf-8")

    moved = arch.archive_old_posts(repo_root=tmp_path, keep_days=60, today=date(2026, 12, 24))
    assert len(moved) == 3
    assert sorted(p.name for p in daily_dir.glob("*.md")) == ["2026-10-25-neta-trend.md"]
    assert sorted(p.name for p in (tmp_path / "archive" / "daily_news").glob("*.md")) == [
        "2026-09-01-neta-trend.md",
        "2026-10-24-neta-trend.md",
    ]
    assert sorted(p.name for p in arxiv_dir.glob("*.md")) == ["2026-09-01-neta-trend-hf.md"]
    assert sorted(p.name for p in (tmp_path / "archive" / "arxiv").glob("*.md")) == [
        "2026-08-01-neta-trend-hf.md",
    ]


def test_extract_hn_comments():
    item = {
        "children": [
            {"text": "short", "children": []},
            {"text": "[deleted]", "children": []},
            {"text": "<p>First substantial comment discussing performance &amp; safety tradeoffs in production systems.</p>", "children": []},
            {"text": "<p>Replied comment that generated active discussion across many HN readers and engineers.</p>", "children": [{"id": 1}, {"id": 2}]},
            {"text": "Medium length note here.", "children": []},
            {"text": "<p>" + "x" * 500 + "</p>", "children": []},
        ]
    }
    comments = dn.extract_hn_comments(item, max_comments=3, max_chars=120)
    assert len(comments) == 3
    # Comment with 2 replies is prioritized first
    assert comments[0].startswith("Replied comment")
    assert "&amp;" not in comments[1] and "&" in comments[1]
    assert len(comments[2]) == 120 and comments[2].endswith("…")


def test_gemini_discover_models():
    class FakeResp:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "models": [
                    {"name": "models/gemini-2.5-flash-lite", "supportedGenerationMethods": ["generateContent"]},
                    {"name": "models/gemini-3.5-flash-lite", "supportedGenerationMethods": ["generateContent"]},
                    {"name": "models/gemini-4.0-flash-lite-preview", "supportedGenerationMethods": ["generateContent"]},
                    {"name": "models/gemini-3.5-flash", "supportedGenerationMethods": ["generateContent"]},
                    {"name": "models/gemini-3.8-flash", "supportedGenerationMethods": ["generateContent"]},
                    {"name": "models/gemini-3.8-flash-tts", "supportedGenerationMethods": ["generateContent"]},
                ]
            }

    class FakeSess:
        def get(self, *a, **kw):
            return FakeResp()

    with patch.object(gc, "_get_session", return_value=FakeSess()):
        assert gc.discover_models("dummy-key") == ["gemini-3.5-flash-lite", "gemini-3.8-flash"]
        assert gc.discover_models("dummy-key", override_model="custom-model") == ["custom-model", "gemini-3.8-flash"]


def test_gemini_request_batch_list_keys():
    class FakeResp:
        status_code = 200

        def json(self):
            payload = [
                {
                    "title_ja": "テスト",
                    "overview": " 概要の  文章 ",
                    "discussion": "反応の文章",
                    "voices": ["  1つ目の意見 ", "", "2つ目の  意見"],
                }
            ]
            return {"candidates": [{"content": {"parts": [{"text": __import__("json").dumps(payload, ensure_ascii=False)}]}}]}

    class FakeSess:
        def post(self, *a, **kw):
            return FakeResp()

    client = gc.GeminiBatchClient("dummy-key", ["gemini-3.5-flash-lite"], budget_sec=30)
    with patch.object(gc, "_get_session", return_value=FakeSess()):
        res = client.request_batch("prompt", {}, ["title_ja", "overview", "discussion"], 1, list_keys=["voices"])
    assert res == [
        {
            "title_ja": "テスト",
            "overview": "概要の 文章",
            "discussion": "反応の文章",
            "voices": ["1つ目の意見", "2つ目の 意見"],
        }
    ]


def test_daily_preview_mode_and_hn_cache(tmp_path, monkeypatch):
    posts_dir = tmp_path / "_posts" / "daily_news"
    preview_dir = tmp_path / "preview"
    cache_path = tmp_path / "cache" / "hn_cache.json"
    meta_file = tmp_path / "daily_meta.json"
    monkeypatch.setattr(dn, "OUTPUT_DIR", posts_dir)
    monkeypatch.setattr(dn, "PREVIEW_DIR", preview_dir)
    monkeypatch.setattr(dn, "HN_CACHE_PATH", cache_path)
    monkeypatch.setattr(dn, "GEMINI_API_KEY", "dummy-key")
    monkeypatch.setenv("OUTPUT_MODE", "preview")

    hn_article = {
        "title": "Show HN: Fast Local DB",
        "url": "https://example.com/fast-db",
        "date": "2026-12-24",
        "desc": "",
        "tags": ["web"],
        "meta": {"object_id": "12345", "points": 200, "comments": 40, "hn_url": "https://news.ycombinator.com/item?id=12345", "title_ja": "", "hn_summary": None},
    }
    fake_summary = [
        {
            "title_ja": "高速ローカルDB",
            "overview": "SQLite互換を目指した軽量ローカルDBを公開。単一バイナリで組み込みやすい。",
            "discussion": "書き込み性能の高さを評価する声が多い一方、バックアップ手段やクラッシュ復旧の検証不足を指摘するコメントがある。",
            "voices": ["「テスト環境ではSQLiteより2倍速いが、fsync周りを確認したい」", "単一ファイルで配布できるのは便利"],
        }
    ]
    orig_path = dn.Path

    with (
        patch.object(dn, "collect_zenn", return_value=[]),
        patch.object(dn, "collect_qiita", return_value=[]),
        patch.object(dn, "collect_hatena", return_value=[]),
        patch.object(dn, "collect_hatena_blog", return_value=[]),
        patch.object(dn, "collect_hn", return_value=[hn_article]),
        patch.object(dn, "collect_slides", return_value=[]),
        patch.object(dn, "fetch_hn_comments", return_value=["Great project!"]),
        patch.object(dn, "discover_models", return_value=["gemini-3.5-flash-lite"]),
        patch.object(dn.GeminiBatchClient, "request_batch", return_value=fake_summary),
        patch.object(dn, "Path", side_effect=lambda p: meta_file if p == "/tmp/daily_meta.json" else orig_path(p)),
    ):
        out_path = Path(dn.main())

    assert out_path == preview_dir / "daily.md"
    assert not posts_dir.exists()
    content = out_path.read_text(encoding="utf-8")
    assert "permalink: /preview/daily/" in content
    assert "categories:" not in content
    assert "<!-- build-id: " in content
    assert '<div class="item-title-ja">高速ローカルDB</div>' in content
    assert "<summary>要約・HNの反応</summary>" in content
    assert "<b>どんな内容？</b> SQLite互換を目指した軽量ローカルDBを公開。単一バイナリで組み込みやすい。" in content
    assert "<b>主なコメント</b><br>・「テスト環境ではSQLiteより2倍速いが、fsync周りを確認したい」<br>・「単一ファイルで配布できるのは便利」" in content
    assert json.loads(meta_file.read_text(encoding="utf-8"))["url"].endswith("/preview/daily/")

    # Cache saved and reused; old entry pruned; English-only title_ja rejected for regeneration
    cdata = json.loads(cache_path.read_text(encoding="utf-8"))
    assert cdata["version"] == dn.HN_SUMMARY_VERSION
    assert "12345" in cdata["items"]
    en_only = dict(fake_summary[0], title_ja="Fast Local DB")
    dn.save_hn_cache(
        [],
        {
            "old": {"summary": fake_summary[0], "updated_at": "2026-01-01"},
            "new": {"summary": fake_summary[0], "updated_at": "2026-12-20"},
            "en": {"summary": en_only, "updated_at": "2026-12-24"},
        },
        "2026-12-24",
    )
    reloaded, _ = dn.load_hn_cache()
    assert "old" not in reloaded and "new" in reloaded and "en" not in reloaded


def test_hf_preview_mode(tmp_path, monkeypatch):
    posts_dir = tmp_path / "_posts" / "arxiv"
    preview_dir = tmp_path / "preview"
    cache_path = tmp_path / "cache" / "eli5_cache.json"
    meta_file = tmp_path / "hf_meta.json"
    monkeypatch.setattr(hf, "OUTPUT_DIR", posts_dir)
    monkeypatch.setattr(hf, "PREVIEW_DIR", preview_dir)
    monkeypatch.setattr(hf, "CACHE_PATH", cache_path)
    monkeypatch.setattr(hf, "GEMINI_API_KEY", "")
    monkeypatch.setenv("OUTPUT_MODE", "preview")

    paper = {
        "id": "2612.00001",
        "title": "Sample Agent Paper",
        "summary": "Abstract text.",
        "upvotes": 50,
        "githubStars": 10,
        "githubRepo": None,
        "authors": [{"name": "Alice"}],
        "ai_keywords": [],
    }
    orig_path = hf.Path

    with (
        patch.object(hf, "fetch_papers", return_value=[{"paper": paper}]),
        patch.object(hf, "Path", side_effect=lambda p: meta_file if p == "/tmp/hf_meta.json" else orig_path(p)),
    ):
        out_path = Path(hf.main())

    assert out_path == preview_dir / "arxiv.md"
    assert not posts_dir.exists()
    content = out_path.read_text(encoding="utf-8")
    assert "permalink: /preview/arxiv/" in content
    assert "categories:" not in content
    assert "<!-- build-id: " in content
    assert json.loads(meta_file.read_text(encoding="utf-8"))["url"].endswith("/preview/arxiv/")

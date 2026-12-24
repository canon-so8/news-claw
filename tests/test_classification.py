import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import collect_daily_news as dn  # noqa: E402
import collect_hf_papers as hf  # noqa: E402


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

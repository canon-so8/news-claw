# NewsClaw

技術トレンドニュースと注目 AI 論文を平日自動収集し、Jekyll（GitHub Pages）で配信する静的サイトです。

- 公開サイト: https://canon-so8.github.io/news-claw/

## ディレクトリ構成

```text
scripts/
  collect_daily_news.py   # デイリーニュース収集（Zenn / Qiita / はてな / Blog / HN / Slides）
  collect_hf_papers.py    # HF Daily Papers 収集・Gemini ELI5 要約
  gemini_client.py        # Gemini API 共通バッチクライアント（モデル自動選択・フォールバック）
  archive_old_posts.py    # 60日より古い記事を archive/ へ移動（Git保持・ビルド除外）
config/
  daily_genres.json       # ニュース分野分類キーワード辞書
  paper_genres.json       # 論文ジャンル分類キーワード辞書
cache/
  eli5_cache.json         # ELI5 要約キャッシュ（60日保持・公開除外）
  hn_cache.json           # HN コメント要約キャッシュ（30日保持・公開除外）
tests/
  test_classification.py  # 分類・URL正規化・アーカイブ・HN要約・セキュリティテスト
_posts/
  daily_news/             # デイリーニュース記事（直近60日、YYYY-MM-DD-neta-trend.md）
  arxiv/                  # トレンド論文記事（直近60日、YYYY-MM-DD-neta-trend-hf.md）
archive/                  # 60日超の過去記事（Git保管のみ・Jekyllビルド除外）
preview/                  # テスト実行専用プレビュー（/preview/daily/・/preview/arxiv/）
.github/workflows/
  collect-trends.yml      # 収集・アーカイブ・コミット・Slack通知（祝日・年末年始12/30〜1/3スキップ付き）
  retry-deploy.yml        # GitHub Pages デプロイ失敗時の自動リトライ（上限あり）
index.html                # アーカイブ一覧ポータルページ
```

## データソース

| タブ | ソース | 種別 / 形式 |
|------|--------|-------------|
| Zenn | zenn.dev | 非公式公開 Web 内部 API（`liked_count` 取得用） |
| Qiita | qiita.com | 公式フィード + API v2 |
| はてな / Blog | b.hatena.ne.jp | 公式 RSS/RDF |
| HN | Hacker News | 公認 Algolia API（トップコメント + Gemini 要約） |
| Slides | YujiSoftware/tech_slideshare | 個人運営 JSON フィード |
| HF Papers | Hugging Face Daily Papers | 公開 Web API + Gemini ELI5 要約 |
| Kindle | Amazon Kindle 日替わりセール | 固定リンクのみ |

## 運用・テスト実行

### 手動実行（GitHub Actions）
`Collect Trends` を手動実行する際、以下を指定できます。
- `slack_target`: `test`（`SLACK_TEST_CHANNEL_ID` 宛・即時送信・`preview/` へ出力・デフォルト）/ `prod`（本番・cron-job.org から明示指定）/ `none`（通知なし）
- `notify_at`: 本番通知の送信時刻（JST `HH:MM`、デフォルト `12:00`）
- `skip_holiday_check`: `true` で祝日スキップを無効化

### ローカルテスト
```bash
pytest -v
```

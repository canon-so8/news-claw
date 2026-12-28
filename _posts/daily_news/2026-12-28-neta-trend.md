---
layout: post
title: "2026-12-28 : ニュース"
date: 2026-12-28 11:55:00 +0900
categories: [daily]
---

<style>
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
</style>

<div class="tab-nav">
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
</div>
<div class="filter-bar">
  <button class="filter-btn" data-tag="sec" onclick="toggleGenre(this)">セキュリティ <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="agent" onclick="toggleGenre(this)">AIエージェント <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="llm" onclick="toggleGenre(this)">LLM・生成AI <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="ml" onclick="toggleGenre(this)">ML・データ <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="infra" onclick="toggleGenre(this)">インフラ・運用 <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="web" onclick="toggleGenre(this)">Web・アプリ <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="tools" onclick="toggleGenre(this)">言語・開発ツール <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="career" onclick="toggleGenre(this)">キャリア・組織 <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="biz" onclick="toggleGenre(this)">業界・製品 <span class="cnt"></span></button>
  <button class="filter-btn" data-tag="other" onclick="toggleGenre(this)">その他 <span class="cnt"></span></button>
</div>

<div id="item-list" class="mode-single">
<div class="item" data-source="zenn" data-date="2026-12-27" data-count="61" data-hotness="729" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/kariya_mitsuru/articles/7c3e9a51d0b264" target="_blank" rel="noopener">ping はもう setuid されていないし、raw socket も使ってない</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-27 &nbsp; ❤️ 61 &nbsp; @かりやみつる &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-26" data-count="139" data-hotness="965" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/karamage/articles/0ef44d8437e7b7" target="_blank" rel="noopener">さよならローカルCLI、Claude Projectsへようこそ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-26 &nbsp; ❤️ 139 &nbsp; @karamage &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-26" data-count="50" data-hotness="653" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/ito/articles/a1631a5b666a67" target="_blank" rel="noopener">ダークファクトリーを作るためのメンタルモデルと実装例</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-26 &nbsp; ❤️ 50 &nbsp; @ito &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="157" data-hotness="987" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/ubie_dev/articles/42b611fb439c4b" target="_blank" rel="noopener">なぜ「全部E2Eにする」という考えにこれほど心を躍らされているのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 157 &nbsp; @tsuemura &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="79" data-hotness="835" data-tags="career new">
  <div class="item-title"><a href="https://zenn.dev/knowledgework/articles/5ac6eb1e8ad4b2" target="_blank" rel="noopener">AI 時代のソフトウェアエンジニアの生き方と学び方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 79 &nbsp; @mayah &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="70" data-hotness="801" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/gixo/articles/ai-digital-design-system" target="_blank" rel="noopener">デジタル庁デザインシステムを Claude に渡したら、色を名前で話せるようになった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 70 &nbsp; @Kazuya Hirao &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="68" data-hotness="762" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/appleworld/articles/53a1b755ef810c" target="_blank" rel="noopener">デザイナーとエンジニアは筋トレをしなさい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 68 &nbsp; @りん &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="64" data-hotness="745" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/mixi/articles/3f3206091ff47f" target="_blank" rel="noopener">モンスト DB の Aurora 移行奮闘記</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 64 &nbsp; @kash &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="54" data-hotness="695" data-tags="infra new">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/2026-ci-improvement" target="_blank" rel="noopener">CI/CD をコツコツ改善したら、半分の時間になった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 54 &nbsp; @necocoa &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="53" data-hotness="669" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/claude-projects-intro" target="_blank" rel="noopener">Claude Projectがアップデートされたので、改めて入門してみた：概要と使い方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 53 &nbsp; @スナガク &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="45" data-hotness="583" data-tags="career new">
  <div class="item-title"><a href="https://zenn.dev/deepgroove_blog/articles/89eb867105ef99" target="_blank" rel="noopener">AI時代のエンジニアのキャリアを考える: 計算をやめた人間は、何をするようになったか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 45 &nbsp; @DeepGroove山本 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="31" data-hotness="396" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/hacobell_dev/articles/3f6717aeae29e3" target="_blank" rel="noopener">AIで作業量の差がつかなくなった今、エンジニアに何を期待するか - 開発部のグレード定義を作り直した話 -</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 31 &nbsp; @zenpachi &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="26" data-hotness="333" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/mattn/articles/162d0bfd272384" target="_blank" rel="noopener">Go 1.28 で答えが変わる、小さな変更の詰め合わせ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 26 &nbsp; @mattn &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="115" data-hotness="926" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/2a126f37f30b4a" target="_blank" rel="noopener">暗黙知をAIで言語化する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 115 &nbsp; @ukita &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="101" data-hotness="903" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/nuits_jp/articles/2026-12-24-why-avoid-shohon" target="_blank" rel="noopener">なぜ正本という表現は好ましくないか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 101 &nbsp; @Atsushi Nakamura &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="83" data-hotness="851" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/route06/articles/ada3490bde22a4" target="_blank" rel="noopener">2026年末、AI コーディング環境の現在地</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 83 &nbsp; @ザザ &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="50" data-hotness="653" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/genda_jp/articles/fbf3d38427d8cc" target="_blank" rel="noopener">社内でローカルLLMを構築して使ってみた話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 50 &nbsp; @kenshiro &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="38" data-hotness="521" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/sompojapan_dx/articles/c09a4b996cc856" target="_blank" rel="noopener">AI駆動開発でエンジニアは仕様・実装・テストを垂直統合する：品質とスピードを両立させる開発体制</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 38 &nbsp; @yasuo.anahara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="26" data-hotness="333" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/sisiodos/articles/25b075a80f269f" target="_blank" rel="noopener">コーディングエージェントとライブラリの進化</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 26 &nbsp; @sisiodos &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="26" data-hotness="333" data-tags="career new">
  <div class="item-title"><a href="https://zenn.dev/gonsee/articles/28b252377563f5" target="_blank" rel="noopener">チームビルディングとしての雑談のすすめ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 26 &nbsp; @gonsee &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="69" data-hotness="776" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/progate/articles/when-to-use-wasm" target="_blank" rel="noopener">その処理 wasm で書く？ JS で書く？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 69 &nbsp; @Godai Hori &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="58" data-hotness="713" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/yusuga/articles/macos-self-hosted-runner-user" target="_blank" rel="noopener">普段使っている Mac に CI 用のユーザを作り、裏で GitHub Actions の self-hosted runner を動かす</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 58 &nbsp; @yusuga &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="54" data-hotness="695" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/socialplus/articles/a06277d632f76d" target="_blank" rel="noopener">フロントエンドテストを速くしたいならVitestの設定を見直そう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 54 &nbsp; @takubii &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="49" data-hotness="627" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/ddee2b440b5eff" target="_blank" rel="noopener">Google Cloud の FDE について紹介</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 49 &nbsp; @Issei Nakamura &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="44" data-hotness="569" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/ymg_aq/articles/dd26b9afa43de4" target="_blank" rel="noopener">将棋で「双方負け」になる局面があることをLean 4で証明する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 44 &nbsp; @ymg_aq &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="32" data-hotness="423" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/mediba/articles/0bf19a4a4ec843" target="_blank" rel="noopener">AI時代のテスト戦略：Playwright × Claude Code で E2E を厚めに整備する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 32 &nbsp; @ki &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="26" data-hotness="333" data-tags="web new">
  <div class="item-title"><a href="https://zenn.dev/xtm_blog/articles/design-system-2026-retrospective" target="_blank" rel="noopener">AIがルールを守るデザインシステムへ 〜2026年にやってよかったこと〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 26 &nbsp; @mame &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="25" data-hotness="257" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/knowledgework/articles/0cca970794f91c" target="_blank" rel="noopener">git worktree friendly なローカル開発環境を構築した話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 25 &nbsp; @aita &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="124" data-hotness="944" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/iototaku/articles/deb065a8ddb58a" target="_blank" rel="noopener">さようならRails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 124 &nbsp; @iototaku &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="100" data-hotness="890" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop" target="_blank" rel="noopener">本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 100 &nbsp; @mpyw &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="86" data-hotness="866" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/95942e48e245bf" target="_blank" rel="noopener">マネージャー兼エンジニアが、Chief of Staffを置いたら並列作業が楽になった話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 86 &nbsp; @Ryo Katsuma &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="72" data-hotness="816" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/emuni/articles/workflow-improvement-kun-agent-cli" target="_blank" rel="noopener">Claude Code・Codex との壁打ちで業務フローを図にし、改善の打ち手を作る「業務改善くん」を作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 72 &nbsp; @まさぴょん🐱 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="70" data-hotness="801" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/0795f69b112afd" target="_blank" rel="noopener">越境が大事っぽいけどむずい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 70 &nbsp; @kim_lvgs &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="46" data-hotness="610" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/mixi/articles/claude-scheduled-task-board" target="_blank" rel="noopener">Claude Code の定期実行にタスク管理から実行まで任せて、人は判断だけする</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 46 &nbsp; @kotapjp &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="46" data-hotness="610" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/62811e649f3912" target="_blank" rel="noopener">PdMのロールを担いたいエンジニアがやるべきこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 46 &nbsp; @sukechannnn &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="44" data-hotness="569" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/dmmdata/articles/6d5f2751d78780" target="_blank" rel="noopener">データアナリストがAIを使って分析している所感（2026年12月バージョン）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 44 &nbsp; @hanata &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="39" data-hotness="536" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/zozotech/articles/015c191f0ae8b8" target="_blank" rel="noopener">型チェック・Lint・整形をRust製に替えたら、検査時間が6分から1分半になった話（tsrs・Oxlint・Oxfmt）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 39 &nbsp; @さっと &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="38" data-hotness="521" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/0b31c3cfee8d0c" target="_blank" rel="noopener">もはや戸籍以外全部漏れてそうなので、話題の「treg.to」で自分のXとGmailを掘ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 38 &nbsp; @めい &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="35" data-hotness="454" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/sdb_blog/articles/ai-politeness-persona" target="_blank" rel="noopener">AIには「失礼に頼んだほうがいい説」「専門家だと名乗らせた方がいい説」今のClaudeで確かめてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 35 &nbsp; @yazaki0211 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="31" data-hotness="396" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/softbank/articles/8444a998cae1b3" target="_blank" rel="noopener">Gemini agent を使って迷惑メールを分析・レポート化を自動化してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 31 &nbsp; @K.Nakamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="30" data-hotness="369" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/xtm_blog/articles/inhouse-coding-agent-now" target="_blank" rel="noopener">開発パイプラインと内製コーディングエージェントの現在</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 30 &nbsp; @laiso &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="28" data-hotness="351" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/kubell/articles/af4c83ade8dc0a" target="_blank" rel="noopener">Chatworkのタイムラインを全面刷新しました - 6.5万行をノールックマージするための仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 28 &nbsp; @kentaro ishida &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="26" data-hotness="333" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/mossan06/articles/mossann-blog-motivate" target="_blank" rel="noopener">技術ブログを「書いてみようかな」と思うために、私が意識していること</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 26 &nbsp; @もっさん &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="159" data-hotness="1000" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/ubie_dev/articles/38c9bbda6bac75" target="_blank" rel="noopener">脆弱性対応を自律的に行うSecurity Factoryを構築する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 159 &nbsp; @Yuku Kotani &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="38" data-hotness="521" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/tanukiring/articles/80e320929ca19a" target="_blank" rel="noopener">現役ゲームプログラマーが見て「おっ」となるポートフォリオ、ならないポートフォリオ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 38 &nbsp; @たぬきりん堂 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="36" data-hotness="481" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/d3a23f94d49e63" target="_blank" rel="noopener">2026年のLLM系論文私的5選</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 36 &nbsp; @mikio &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="36" data-hotness="481" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/588e00d307a531" target="_blank" rel="noopener">プロダクトエンジニアは、どこまで仕様を決めていいのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 36 &nbsp; @liao &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="35" data-hotness="454" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/dalab/articles/bbe19ede6ee404" target="_blank" rel="noopener">パレート最適化で「通勤しやすく、家賃が安く、買い物や移動に困らない」理想の居住駅を探してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 35 &nbsp; @Haruka Hayakawa &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="32" data-hotness="423" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/kobao/articles/5c52099a7e5fd2" target="_blank" rel="noopener">AIエージェントに酒を飲ませてからbot開発させるとbotの成績が向上する? (アルハラ駆動開発)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 32 &nbsp; @shiokara_botter &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-20" data-count="26" data-hotness="333" data-tags="web new">
  <div class="item-title"><a href="https://zenn.dev/gamella/articles/f10ffdd5f15d70" target="_blank" rel="noopener">AIによる投資戦略量産から1年、次のテーマは「メタゲームを攻略せよ！！！」になる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-20 &nbsp; ❤️ 26 &nbsp; @Tomoya Kitayama | AlpacaTech &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="48" data-hotness="956" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/yangon/items/5dee7bc92749e8f714a1" target="_blank" rel="noopener">みんな何かを作っているけど、誰も何も使っていない【個人開発】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 48 &nbsp; @yangon &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="16" data-hotness="774" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/jnchito/items/edf1fb6f687d9326f448" target="_blank" rel="noopener">「人が書きました」っていいよね</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 16 &nbsp; @jnchito &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="7" data-hotness="548" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/ymrl/items/3e5eb0da55a3dfa0cc89" target="_blank" rel="noopener">装飾画像のaltは空（alt=&quot;&quot;）なんじゃなかったの？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 7 &nbsp; @ymrl &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="5" data-hotness="463" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/teppei19980914/items/77de60fa4e731ca9edf7" target="_blank" rel="noopener">「ありがとう」と「対話」でつくる心理的安全性 ― 受け止めると受け入れるは違う、現場リーダーの実践</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 5 &nbsp; @teppei19980914 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="5" data-hotness="463" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/Bibirina_hiyoko/items/1cd9ad6e4d0ffc6aa703" target="_blank" rel="noopener">新卒2年目・独学のCISA合格体験記（2026年12月）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 5 &nbsp; @Bibirina_hiyoko &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="5" data-hotness="463" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/yshdsnd/items/2af1af6b0430dceff300" target="_blank" rel="noopener">AI駆動でFreeBSD用ツールを作ってみた話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 5 &nbsp; @yshdsnd &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="4" data-hotness="332" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/amarelo_n24/items/a9b025a281c3a01fc322" target="_blank" rel="noopener">私の2026年振り返りと2027年の目標 ～JAWS-UGの活動・re:Invent～</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 4 &nbsp; @amarelo_n24 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="4" data-hotness="332" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/radian-jp/items/36f32b6bfac9ea88745b" target="_blank" rel="noopener">AvaloniaとRustでWindows用爆速画像ビューアーを作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 4 &nbsp; @radian-jp &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="4" data-hotness="332" data-tags="ml new">
  <div class="item-title"><a href="https://qiita.com/nnn112358/items/71e3ecd63e416d475bf3" target="_blank" rel="noopener">エッジ向け日本語TTSが続々登場！M5Stack CoreP4Xでベンチマークしてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 4 &nbsp; @nnn112358 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="3" data-hotness="197" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/keikeigo/items/51aacc434bd92ead7060" target="_blank" rel="noopener">「Error: Argument of type 'unknown' is not assignable to parameter of type 'string | Uint8Array&lt;ArrayBufferLike&gt;'.」の解決方法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 3 &nbsp; @keikeigo &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="3" data-hotness="197" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/ver1000000/items/2002f762786e61932a15" target="_blank" rel="noopener">𝓗𝓪𝓹𝓹𝔂 𝓜𝓮𝓻𝓻𝔂 𝓒𝓱𝓻𝓲𝓼𝓽𝓶𝓪𝓼... 𝟚𝟘𝟚𝟞</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 3 &nbsp; @ver1000000 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="14" data-hotness="705" data-tags="ml new">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/d694dc46dd5c38ec6961" target="_blank" rel="noopener">列名バラバラのExcelをpandasで統合し、重複集計と再処理を防ぐ実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 14 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="14" data-hotness="705" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/twsnmp/items/65af2c578f4828eaedfe" target="_blank" rel="noopener">15分で社内ネットワーク構成図を自動生成する手順（「自動発見」とトポロジー探索を使いこなす）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 14 &nbsp; @twsnmp &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="6" data-hotness="516" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/raptony/items/d93f508c1f208178ba84" target="_blank" rel="noopener">社内FAQの更新基盤に「microCMS × Dify」という組み合わせがハマりそう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 6 &nbsp; @raptony &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="6" data-hotness="516" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/Kimihusa_Abe/items/aeb18bad2b0bfb7ecfb3" target="_blank" rel="noopener">2026年に買ってよかった技術書4選【ネットワークエンジニア編】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 6 &nbsp; @Kimihusa_Abe &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="5" data-hotness="463" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/jnchito/items/360dd0a1e5158eacbf4c" target="_blank" rel="noopener">Ruby 4.1で発生する「プロを目指す人のためのRuby入門 改訂2版」との差異について</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 5 &nbsp; @jnchito &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="4" data-hotness="332" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/raptony/items/167dc2307020e2cdb1cf" target="_blank" rel="noopener">Udemyを185講座買って9割以上積んでる僕が、Geminiに相談して2027年こそはと仕組みで現状を変えようとした話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 4 &nbsp; @raptony &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="3" data-hotness="197" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/NOVITA1116/items/8e2990276236520fad90" target="_blank" rel="noopener">【AIエージェント開発/運用入門 第2章】素の boto3 で Bedrock Converse API を一通り触ってわかった「フレームワークが欲しくなる理由」</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 3 &nbsp; @NOVITA1116 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="3" data-hotness="197" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/s_mitu/items/68984b21010853e49dd4" target="_blank" rel="noopener">BSD予想を FreeBSD で野次馬的に検証する(lean 検証を動かす)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 3 &nbsp; @s_mitu &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-25" data-count="22" data-hotness="861" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/WdknWdkn/items/6a662c824d907dc8120a" target="_blank" rel="noopener">新人ClaudeCodeにサンタを呼んだ話 ～新人AI制御ハーネスの振り返り～</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-25 &nbsp; 👍 22 &nbsp; @WdknWdkn &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-25" data-count="15" data-hotness="731" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/90cc2c20db45c24cacc2" target="_blank" rel="noopener">配送ステータスの二重送信と順序逆転をPostgreSQLで防ぐ冪等な更新API設計</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-25 &nbsp; 👍 15 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-25" data-count="10" data-hotness="618" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/harunatotsuka/items/4c0d83679de91a0114dc" target="_blank" rel="noopener">Google Workspace と Google Cloud で、雑務を年452時間減らせた！25日間のまとめ【Google Cloud で業務効率化】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-25 &nbsp; 👍 10 &nbsp; @harunatotsuka &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-25" data-count="9" data-hotness="589" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/m-ieiri/items/8052a05b1f295d99d4b9" target="_blank" rel="noopener">Gemini Helium の「出力トークン40%以上削減」を読み解く</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-25 &nbsp; 👍 9 &nbsp; @m-ieiri &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-25" data-count="5" data-hotness="463" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/raptony/items/cbfbfc02b933fb7fc912" target="_blank" rel="noopener">RHCSAの勉強を始める前に調べたら、不安がどんどん増えた話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-25 &nbsp; 👍 5 &nbsp; @raptony &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-25" data-count="5" data-hotness="463" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/metappi/items/42e9efbf2ce95d61d430" target="_blank" rel="noopener">初めてのMuse｜実際に作った8つの活用例とおすすめプロンプト</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-25 &nbsp; 👍 5 &nbsp; @metappi &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="16" data-hotness="774" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/daikt/items/eb07d4b0d8764a57b845" target="_blank" rel="noopener">ターミナルでの「探す」を快適にする2つのコマンド</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 16 &nbsp; @daikt &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="4" data-hotness="332" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/admin2026/items/d3cd9a6397527d0dae7b" target="_blank" rel="noopener">Opus5.6で自分の人体モデル作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 4 &nbsp; @admin2026 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="4" data-hotness="332" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/xxyc/items/e06847a8dc5c3b935ced" target="_blank" rel="noopener">FDEの実践を製造業向けにまとめた本を出版しました</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 4 &nbsp; @xxyc &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="51" data-hotness="1000" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/futomaru/items/0c03e518537d512d8212" target="_blank" rel="noopener">新卒2年目、決められない私が「判断」について考えたこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 51 &nbsp; @futomaru &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="19" data-hotness="810" data-tags="other">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/377c074103e6ca2b24d7" target="_blank" rel="noopener">工程ステータスの誤更新を防ぐ：遷移表・ロール・楽観ロックを少ない行数で実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 19 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="49" data-hotness="977" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/2456b6a79bdca11a61b1" target="_blank" rel="noopener">【New Relic】わざと暴走させたBedrockに4分で気づけた！直すとコストは約91%減</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 49 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="14" data-hotness="705" data-tags="agent">
  <div class="item-title"><a href="https://qiita.com/t0hara/items/0aa155c9add2c6bf0a36" target="_blank" rel="noopener">Claude Codeへの訂正をCLAUDE.mdに育てる — transcriptから暗黙知を拾う仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 14 &nbsp; @t0hara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="22" data-hotness="861" data-tags="web">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/8f1d8c557c82f3d95e82" target="_blank" rel="noopener">共有APIキーをやめる第一歩：FastAPIでAIエージェントごとの短命トークンと監査ログを作る</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 22 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="522" data-hotness="1000" data-tags="career new">
  <div class="item-title"><a href="https://note.com/shu_yamaguchi/n/n8af5bcd56855" target="_blank" rel="noopener">僕が「AIを導入しても生産性は上がりませんよ」と断言するわけ｜山口周</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 522 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="345" data-hotness="869" data-tags="llm new">
  <div class="item-title"><a href="https://togetter.com/li/2790548" target="_blank" rel="noopener">「みんなMuseやってる…ジェミニとかチャッピーとなんか違うの？」に対して他のAIと使い比べたヒトから使用感がいろいろ集まる…「とにかく可愛い」の声も</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 345 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="211" data-hotness="681" data-tags="other new">
  <div class="item-title"><a href="https://future-architect.github.io/arch-guidelines/documents/forDiagrams/dfd_guidelines.html" target="_blank" rel="noopener">DFDガイドライン</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 211 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="138" data-hotness="472" data-tags="other new">
  <div class="item-title"><a href="https://togetter.com/li/2790670" target="_blank" rel="noopener">LUUPがひき逃げ・当て逃げ事案に「アカウント無期限停止」と声明を出すも批判が殺到→「対応が甘い」「窓口に繋がらない」「外国人観光客は逃げ得では」といった声も</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 138 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="115" data-hotness="382" data-tags="sec new">
  <div class="item-title"><a href="https://zenn.dev/datahashi/articles/1bbe3af5961383" target="_blank" rel="noopener">AIツールをSQLに繋ぐとき「Read-Only権限のDBユーザー」だけでは不十分な4つの理由と5つの防御策</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 115 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="103" data-hotness="297" data-tags="career new">
  <div class="item-title"><a href="https://www.itmedia.co.jp/mobile/articles/2612/27/news013.html" target="_blank" rel="noopener">約8年ぶりの新作「INFOBAR ZERO」開封レポート　「使い道は後から考えればいい」と割り切って衝動買い</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 103 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="473" data-hotness="968" data-tags="llm new">
  <div class="item-title"><a href="https://forbesjapan.com/articles/detail/109990" target="_blank" rel="noopener">ビル・ゲイツが警鐘「AIで仕事は永久に失われる」　リスキリングが無意味になる時代の生存戦略 | Forbes JAPAN 公式サイト（フォーブス ジャパン）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 473 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="162" data-hotness="560" data-tags="tools new">
  <div class="item-title"><a href="https://www.talpkeyboard.com/entry/meta-muse-gadgets-open-source-esp32-raspberry-pi-ai" target="_blank" rel="noopener">Meta Muse Gadgets｜ESP32やRaspberry PiでAIエージェント用デバイスを自作できるオープンソースSDK - TALPKEYBOARD BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 162 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="149" data-hotness="529" data-tags="llm new">
  <div class="item-title"><a href="https://note.com/howdy39/n/n993b2da71f36" target="_blank" rel="noopener">新しい Claude Projects を触って、Slack と Notion の役割が変わりそうだなと思った話｜Tatsuya Nakano / howdy39</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 149 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="144" data-hotness="501" data-tags="llm new">
  <div class="item-title"><a href="https://gori.me/macbookair/174212" target="_blank" rel="noopener">16GBのMacBook Air、19.5GBのAIが4.8GBで動く。毎秒102トークン、無料で使える</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 144 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="121" data-hotness="411" data-tags="llm new">
  <div class="item-title"><a href="https://note.com/gaijineers/n/n8812444dfd43" target="_blank" rel="noopener">AI時代、若手エンジニアの未来は思っている以上に明るい｜gaijineers</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 121 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="349" data-hotness="896" data-tags="career new">
  <div class="item-title"><a href="https://note.com/universax/n/n24a54bb0d268" target="_blank" rel="noopener">エンジニアという仕事を緩やかに消滅させ、「暇と退屈」を再獲得していくための個人と組織の覚書｜Yohei Kajiwara</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 349 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="287" data-hotness="831" data-tags="sec new">
  <div class="item-title"><a href="https://migawari-iv.hatenablog.com/entry/2026/12/25/213021" target="_blank" rel="noopener">俺の飯のタネだったマルウェア解析の仕事はもうAIに奪われた気がする - 切られたしっぽ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 287 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="169" data-hotness="589" data-tags="infra new">
  <div class="item-title"><a href="https://forest.watch.impress.co.jp/docs/news/2168153.html" target="_blank" rel="noopener">無料日本語IME「Exner日本語入力」がリリース、AIが直前の入力から文脈に沿った漢字を提案／かな漢字変換専用の自作AIモデルがCPUで高速動作、Windows/macOS/Linuxに対応</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 169 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="135" data-hotness="444" data-tags="biz new">
  <div class="item-title"><a href="https://togetter.com/li/2789654" target="_blank" rel="noopener">客「ソースコードというのは何文字あるんですか？」エンジニア「20万字くらいですかね」客「うちのライター単価は0.5円文字なので、このシステムの適正価格は10万円ですね」</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 135 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="106" data-hotness="325" data-tags="llm new">
  <div class="item-title"><a href="https://gihyo.jp/article/2026/12/human-and-ai-high-speed-coding" target="_blank" rel="noopener">僕もAIも高速なコードを書く | gihyo.jp</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 106 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="271" data-hotness="802" data-tags="llm">
  <div class="item-title"><a href="https://tubone-project24.xyz/2026/12/23/back-from-parental-leave-ai-coding/" target="_blank" rel="noopener">AIによってやる気をなくしてしまったエンジニアの生き残り戦略</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 271 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="225" data-hotness="712" data-tags="agent">
  <div class="item-title"><a href="https://techblog.whitehealthcare.co.jp/entry/2026/12/24/234802" target="_blank" rel="noopener">Claude Code のハーネスは、作り込んでも固執しない：自作から公式の Projects に寄せた話 - ホワイトヘルスケア - テックブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 225 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="433" data-hotness="936" data-tags="llm">
  <div class="item-title"><a href="https://note.com/ikora/n/n690011fc49a1" target="_blank" rel="noopener">さてエンジニアというものが吹っ飛んだわけだが｜だいち | GENSHI AI</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 433 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="227" data-hotness="738" data-tags="infra">
  <div class="item-title"><a href="https://blogs.networld.co.jp/entry/2026/12/22/162514" target="_blank" rel="noopener">インフラエンジニアのためのCloudflare入門 - ネットワールド らぼ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 227 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="196" data-hotness="651" data-tags="tools">
  <div class="item-title"><a href="https://tech-blog.optim.co.jp/entry/2026/12/23/100000" target="_blank" rel="noopener">Playwright の E2E テストの整備を通して気づいた、ハーネスエンジニアリングの大切さ - OPTiM TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 196 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="175" data-hotness="617" data-tags="llm">
  <div class="item-title"><a href="https://www.eisbahn.jp/yoichiro/2026/12/web_and_generative_ai_in_2026.html" target="_blank" rel="noopener">生成AI時代にウェブは本当に終わるのか？ 2026年末の現在地 | 天使やカイザーと呼ばれて</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 175 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="115" data-hotness="382" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/Michinosuke/items/beec25c79b2183e32cb9" target="_blank" rel="noopener">技術者倫理のないバイブコーダー増えすぎじゃないですか？？ - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 115 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="248" data-hotness="770" data-tags="web">
  <div class="item-title"><a href="https://automaton-media.com/articles/newsjp/20261223-486541/" target="_blank" rel="noopener">5年かけたゲームを模倣され「AIなら20分、あなたの5年は無駄」と煽られた開発者が悲しみの引退表明。相次ぐ誹謗中傷、もうゲーム作りを楽しめない - AUTOMATON</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 248 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-24" data-count="166" data-hotness="463" data-tags="llm">
  <div class="item-title"><a href="https://tech.iimon.co.jp/entry/2026/12/24" target="_blank" rel="noopener">約3年ぶりに職場復帰したら、AIがコードを書いていた〜AI時代のエンジニアの価値とは〜 - iimon TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-24 &nbsp; 🔖 166 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-22" data-count="373" data-hotness="813" data-tags="career">
  <div class="item-title"><a href="https://kawasin73.hatenablog.com/entry/2026/12/22/073327" target="_blank" rel="noopener">2 年後自分の仕事はもうないかもしれない - kawasin73のブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-22 &nbsp; 🔖 373 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-21" data-count="263" data-hotness="566" data-tags="sec">
  <div class="item-title"><a href="https://developers.cyberagent.co.jp/blog/archives/68521/" target="_blank" rel="noopener">仕様を知る人がいない、10年以上続くサービスを AI とどう作り直したか | CyberAgent Developers Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-21 &nbsp; 🔖 263 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-19" data-count="338" data-hotness="732" data-tags="llm">
  <div class="item-title"><a href="https://nowokay.hatenablog.com/entry/2026/12/20/003534" target="_blank" rel="noopener">知識差で価値を出す仕事がAIにとって代わられ、経験や人間関係、思考力が重要になった結果、夜型やリモートが不利になってきている - きしだのHatena</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-19 &nbsp; 🔖 338 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-18" data-count="148" data-hotness="381" data-tags="llm">
  <div class="item-title"><a href="https://note.com/suthio/n/n0d5f1fd7ea09" target="_blank" rel="noopener">AI時代でも学び続ける｜すてぃお</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-18 &nbsp; 🔖 148 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-16" data-count="677" data-hotness="924" data-tags="tools">
  <div class="item-title"><a href="https://type.jp/et/feature/32323/" target="_blank" rel="noopener">コードを1行も書かず、レビューもAIに任せる。Rubyの父・まつもとゆきひろが自らを開発ループから外した理由 - エンジニアtype | 転職type</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-16 &nbsp; 🔖 677 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-15" data-count="687" data-hotness="1000" data-tags="biz">
  <div class="item-title"><a href="https://anond.hatelabo.jp/20261215161418" target="_blank" rel="noopener">IT業界、案件が枯れてきた。2008年の前夜みたいな空気が漂っている【追記】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-15 &nbsp; 🔖 687 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-15" data-count="315" data-hotness="652" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/stella44/items/e477bcd2042477273b66" target="_blank" rel="noopener">確信した。「日本人はAIに対する考え方を間違えている」 - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-15 &nbsp; 🔖 315 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-11" data-count="128" data-hotness="298" data-tags="agent">
  <div class="item-title"><a href="https://codezine.jp/article/detail/30600" target="_blank" rel="noopener">細かい手順を捨てたらAIは大胆になった　ISUCON2026優勝エージェントの生ログが見せた設計判断</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-11 &nbsp; 🔖 128 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="147" data-hotness="460" data-tags="infra new">
  <div class="item-title"><a href="https://axxzywastaken.github.io/aurora-feed/" target="_blank" rel="noopener">M4 Max on Linux: up to 2.8× the battery life</a></div>
  <div class="item-title-ja">Linux上のM4 Max：最大2.8倍のバッテリー駆動時間</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 147 &nbsp; 💬 63 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AppleのM4 Maxを搭載したMacBook上でLinuxを動作させたところ、消費電力が大幅に低下しバッテリー持ちが改善したという検証結果。Apple製の優れたハードウェアとLinuxの高いカスタマイズ性を組み合わせることで、パワーユーザーにとって理想的な環境になり得ると注目を集めている。<br><b>HNでの反応</b> MacBookでのLinux稼働における消費電力の低下やアイドリング時の効率について評価されている。一方で、テスト条件の詳細や使用されたディストリビューションに関する疑問のほか、macOSの使い勝手を補うためのユーティリティ導入の手間についても言及されている。<br><b>主なコメント</b><br>・「これが事実なら、MacBookにLinuxを入れるのが最強の開発者向けラップトップになる。」<br>・「Linux環境におけるアイドル時の消費電力がmacOSよりも大幅に低いのは驚きだ。」<br>・「ハードウェアは最高だがmacOSの挙動に不満を持つ人にとって非常に魅力的な話題だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="1114" data-hotness="1000" data-tags="other new">
  <div class="item-title"><a href="https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/" target="_blank" rel="noopener">Pulling up the ladder, locking down the future</a></div>
  <div class="item-title-ja">将来の技術へのアクセス制限と格差の拡大についての懸念</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 1114 &nbsp; 💬 507 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 著名な数学者がオープンモデルに数学の質問をするスクリーンショットを契機に、将来は少数の大手企業に所属する一部の人しか研究ができなくなるのではないかと懸念する話題。AIの恩恵を一般人がどこまで受けられるかという未来の公平性や、エコシステムへの依存について議論されている。<br><b>HNでの反応</b> AIによる労働環境の変化や技術の独占に対して悲観的すぎるという意見がある一方で、オープンソースの重要性や特定の企業に依存しない独立性の確保こそが重要であるという指摘がなされている。また、分散型システムによるLLM構築の可能性など、中央集権化への対抗策についても言及されている。<br><b>主なコメント</b><br>・「将来、少数のアメリカ企業に所属していないと研究ができなくなるのではないかと不安になる。」<br>・「AIラボのルールから独立するためには、別のモデルへ簡単に切り替えられる環境を準備しておくことが重要だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="558" data-hotness="936" data-tags="sec new">
  <div class="item-title"><a href="https://eprint.iacr.org/2026/3595" target="_blank" rel="noopener">New Collision Attacks on SHA-512</a></div>
  <div class="item-title-ja">SHA-512に対する新たなコリジョン攻撃の手法</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 558 &nbsp; 💬 174 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> SHA-512の極端に削減されたラウンド数に対する新しいコリジョン攻撃の成果が発表された。完全な80ステップのうち38ステップまでの攻撃が実用的なコストで実行可能になっており、AIの発展が暗号解析のスピードを加速させている点が注目されている。<br><b>HNでの反応</b> 今回の成果はあくまで大幅に弱体化したバージョンに対するものであり、直ちにSHA-512全体が破られたわけではないという冷静な指摘が多い。しかし、攻撃手法の進展速度が早まっていることから、より安全性のマージンが大きい暗号方式を採用する「暗号マキシマリズム」の重要性が議論されている。<br><b>主なコメント</b><br>・「完全な80ステップのSHA-512が破られたわけではないが、ここ数年の進展のスピードは目覚ましい。」<br>・「攻撃技術は常に向上しており、AIがそれを加速させているため、より大きなセキュリティマージンを持つアルゴリズムを選ぶべきだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="527" data-hotness="907" data-tags="llm new">
  <div class="item-title"><a href="https://www.nippon.com/en/articles/-/58275" target="_blank" rel="noopener">Japan's word of the year is 'gyurareru', a term for losing your job to AI</a></div>
  <div class="item-title-ja">今年の流行語に選ばれたAIによる失職を表す言葉「ギュラレル」</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 527 &nbsp; 💬 260 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 日本においてAIに職を奪われることを意味する「ギュラレル」という言葉が今年の流行語に選ばれたという話題。労働市場におけるAIの影響や、人手不足が深刻な日本独自の背景と他国との違いについて意見が交わされている。<br><b>HNでの反応</b> 実際にこの言葉が日常会話や職場で使われているかについては懐疑的な声があり、実際の流行というよりは選考委員の好みに過ぎないという指摘がある。また、AIによる雇用の代替が本当に進んでいるのか、あるいは単なるレイオフの口実に使われているだけなのかという疑問も呈されている。<br><b>主なコメント</b><br>・「職場や社会的な文脈でこの言葉を聞いたことがないので、実際の流行語というよりは編集部が選んだ言葉のようだ。」<br>・「AIに職を奪われたというよりは、四半期の実績を良くしたい経営者がレイオフの言い訳にAIを使っているだけのように感じる。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="477" data-hotness="877" data-tags="tools new">
  <div class="item-title"><a href="http://chunkofcoal.com/posts/gpu-json/" target="_blank" rel="noopener">JSON Huang: an algorithm for parsing JSON on GPUs</a></div>
  <div class="item-title-ja">GPU上でJSONをパースするためのアルゴリズム「JSON Huang」</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 477 &nbsp; 💬 90 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> GPUを活用してJSONを高速にパースする実験的なアルゴリズムおよびその実装についての紹介。並列スキャン技術を用いてパース処理の効率化を図っているが、データ転送のオーバーヘッドと処理速度のトレードオフが争点となっている。<br><b>HNでの反応</b> 小さなドキュメントの場合、CPUからGPUへデータを転送するオーバーヘッドがメリットを相殺してしまうため実用的ではないという意見が多数を占める。一方で、大規模なファイルやバッチ処理においては、並列処理の特性を活かして高速化や電力効率の向上が期待できるという作者からの開発背景も共有されている。<br><b>主なコメント</b><br>・「小さなドキュメントでは、GPUとの通信レイテンシや転送コストが原因でかえって遅くなってしまう。」<br>・「データ変換によってアムダールの法則の限界をどこまで打破できるかを示す興味深いアプローチだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="468" data-hotness="851" data-tags="infra new">
  <div class="item-title"><a href="https://asahilinux.org/2026/12/progress-report-7-4/" target="_blank" rel="noopener">Asahi Linux Progress Linux 7.4</a></div>
  <div class="item-title-ja">Asahi LinuxがProgress Linux 7.4の進捗を報告</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 468 &nbsp; 💬 189 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Apple Silicon搭載Mac向けLinuxディストリビューションであるAsahi Linuxの最新の進捗報告。Apple製ハードウェアのトラックパッドのTaptic Engineに関する詳細な解析や、仮想化におけるハードウェアの仕様の違いに起因する課題などが解説されている。<br><b>HNでの反応</b> Asahi Linuxが提供する情報の質の高さや、ハードウェアの内部挙動に関する深い分析が絶賛されている。その一方で、デフォルトの設定やmacOSへの依存度に対する不満、ARM系ハードウェアにおけるLinuxのサポート状況や他プラットフォームとの比較についても活発に意見が交わされている。<br><b>主なコメント</b><br>・「アップデート情報の詳細さはいつも宝の山のようで、特にトラックパッドの解説は非常に深い。」<br>・「Asahi Linuxは優れているが、macOSへの依存なしで単体のLinuxラップトップとして使えない点が少し煩わしい。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="363" data-hotness="811" data-tags="biz new">
  <div class="item-title"><a href="https://epoch.ai/data-insights/nvidia-euv-capacity-share" target="_blank" rel="noopener">Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023</a></div>
  <div class="item-title-ja">NvidiaのAIチップが世界のEUV露光装置の稼働容量の6〜9%を占有</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 363 &nbsp; 💬 289 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> NvidiaのAI向けチップの製造が、2023年の1%から増加し、世界全体のEUV露光装置の生産容量の最大9%を消費しているというデータに関する話題。先端半導体のサプライチェーンの集中リスクや、他の用途とのリソース配分について議論されている。<br><b>HNでの反応</b> 想像よりも消費割合が低かったという驚きの声がある一方で、最先端の半導体製造をたった1社のオランダ企業に依存していることの脆弱性が指摘されている。また、残りの91%の容量が具体的にどのようなプロセッサや用途に使われているのかについての疑問や議論も展開されている。<br><b>主なコメント</b><br>・「予想よりも割合が低かったので、まだ余裕があるように思える。」<br>・「たった1社のオランダ企業がこの技術を握っているのは非常に脆弱で、AIの発展を止める急所になり得る。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="341" data-hotness="783" data-tags="tools new">
  <div class="item-title"><a href="https://tinyapps.org/" target="_blank" rel="noopener">Tinyapps.org: catalog of &lt;1.44MB software for Windows and Mac</a></div>
  <div class="item-title-ja">Tinyapps.org（1.44MB未満のWindowsおよびMac向けソフトウェアのカタログ）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 341 &nbsp; 💬 70 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> WindowsやMac向けに1.44MB未満の小型で実用的なソフトウェアを集めた古いカタログサイト。インターネットが普及する前のフロッピーディスク容量やダイヤルアップ回線の時代を懐かしむ声や、現代の軽量アプリの実用性について様々な意見が寄せられている。<br><b>HNでの反応</b> コメントでは3.5インチフロッピーやダイヤルアップ時代を懐かしむ思い出話が多く語られている。一方で、このような超小型ソフトが現代の過剰な依存や古いGUI技術を回避して動くのかという疑問や、実際に使っている人は少ないのではないかといった指摘も出ている。<br><b>主なコメント</b><br>・「1.44MBは3.5インチフロッピーの容量で、メールが普及する前にコンピュータウイルスを共有する手段でもあった。」<br>・「1996年から1997年に28.8Kbpsのモデムを使って2MB未満のシェアウェア紹介ニュースレターを運営していた頃を思い出す。」<br>・「PuTTY以外でこのサイズの本当に役立つソフトを聞いたことがないが、一つのことをうまくこなす小さなソフトというアイデアは好きだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="312" data-hotness="753" data-tags="other new">
  <div class="item-title"><a href="https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country" target="_blank" rel="noopener">He was one of the world’s most wanted men, so he bought a west African country</a></div>
  <div class="item-title-ja">手配中の大物が西アフリカの国家を買収した話題</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 312 &nbsp; 💬 166 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 世界で最も追われている国際指名手配犯の一人が西アフリカの国家に関与し、経済的・社会的な安定をもたらしたとする記事についての議論。欧州の司法制度における刑罰の軽さや、麻薬経済が新興国の都市発展に果たしてきた歴史的背景などが争点となっている。<br><b>HNでの反応</b> 欧州の裁判所による判決がアメリカに比べて異常に軽いことに対して強い批判や困惑の声が多く上がっている。また、マイアミやアムステルダムなどの都市も過去に麻薬の資金で発展してきた歴史があるため、アフリカの事例だけを特殊視すべきではないという歴史的文脈を重視する意見も見られる。<br><b>主なコメント</b><br>・「暴力的な殺人未遂を犯しても数年で出所して麻薬帝国を運営できるような欧州の司法制度が非常に理解に苦しむ。」<br>・「マイアミやアムステルダムもコカインやアヘンの資金で発展した歴史があり、アフリカ系が同じことをすると非難されるのは不当だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="301" data-hotness="726" data-tags="other new">
  <div class="item-title"><a href="https://www.sciencedaily.com/releases/2026/12/261220230524.htm" target="_blank" rel="noopener">New stool test detects 90% of colorectal cancer cases</a></div>
  <div class="item-title-ja">大腸がんの90%を検出する新しい便潜血検査</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 301 &nbsp; 💬 114 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 新しい便検査が大腸がんの90%を検出できると報じたニュースに対し、偽陽性率や特異度についての詳細な検証が行われている。実際の論文データから算出すると特異度が低く、多くの人が偽陽性判定を受ける可能性が指摘されている。<br><b>HNでの反応</b> 記事の感度90%という数字だけが一人歩きしており、特異度や偽陽性率が考慮されていない点に対する強い批判が相次いでいる。大腸内視鏡検査の方がポリープの段階で切除できるため遥かに確実であり、安易なポップサイエンス記事への警戒感を示す意見が多数を占めている。<br><b>主なコメント</b><br>・「論文のデータから特異度を再計算するとわずか33%であり、病気のない3人のうち2人が偽陽性になる恐れがある。」<br>・「内視鏡検査ならがん化する前にポリープを切除できるため、単なる検査よりもはるかに優れている。」<br>・「検出精度の統計は偽陽性率を伴わなければ無意味であり、誰でも90%の確率でがんだと告げれば同じことだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="260" data-hotness="692" data-tags="other new">
  <div class="item-title"><a href="https://jbkempf.com/blog/2026/dav1d-1.6.0/" target="_blank" rel="noopener">Dav1d 1.6.0 Concorde</a></div>
  <div class="item-title-ja">Dav1d 1.6.0 コンコード（高速AV1ビデオデコーダの最新バージョン）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 260 &nbsp; 💬 54 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> VideoLANが開発するAV1デコーダ「Dav1d」のバージョン1.6.0がリリースされた。マルチスレッド処理における不要なスレッド起因のコンテキストスイッチを削減するなど、効率的な並行処理の最適化が行われている。<br><b>HNでの反応</b> ハードウェアデコードが主流の現代においてスレッド数の重要性や限界速度について疑問視する声がある一方、PostgreSQLのLISTEN/NOTIFYにおける最適化問題と類似しているという興味深い指摘もあった。また、将来的にAV2規格のサポートへ拡張されるのかどうかに関心が寄せられている。<br><b>主なコメント</b><br>・「AV1はハードウェアでデコードされるため、スレッド数がどの程度パフォーマンスに関係するのか疑問に思う。」<br>・「PostgreSQLの並行処理で見られた不要なコンテキストスイッチの問題と今回の最適化は非常によく似ている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="227" data-hotness="660" data-tags="other new">
  <div class="item-title"><a href="https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and" target="_blank" rel="noopener">Meta-review identifies what works and what doesn't, to reduce crime and violence</a></div>
  <div class="item-title-ja">犯罪と暴力の削減に向けた有効な対策を特定するメタレビュー</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 227 &nbsp; 💬 456 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 犯罪や暴力の削減に何が効果的で何が効果がないのかを検証したメタレビュー結果を取り上げた話題。個人の再犯防止にとどまらず、青少年の犯罪における社会的伝播や刑事司法制度のあり方について議論されている。<br><b>HNでの反応</b> 個人の再犯率に焦点を当てるだけでは、グループで行われる青少年犯罪の社会的伝播を見落としているという指摘がある。また、アメリカの過剰な収監人口が機能していないという意見や、大規模な犯罪対策には社会の規範に切り込む必要があるという冷徹な指摘がなされている。<br><b>主なコメント</b><br>・「深刻な若者の犯罪は主にグループで行われるため、最も影響力のある犯罪者を隔離しソーシャルネットワークを断つことが重要だ。」<br>・「アメリカの犯罪対策や厳罰化は機能しておらず、世界最大の収監人口を抱えながらも根本的な解決になっていない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="226" data-hotness="634" data-tags="other new">
  <div class="item-title"><a href="https://events.ccc.de/congress/2026/infos/startpage.html" target="_blank" rel="noopener">Model_Citizens: 40th Chaos Communication Congress</a></div>
  <div class="item-title-ja">Model_Citizens: 第40回Chaos Communication Congress</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 226 &nbsp; 💬 105 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 毎年開催されるドイツのハッカー大会「Chaos Communication Congress（CCC）」の話題。ハッカーコミュニティにおける有益な講演の減少に対する懸念や、公式アプリでの動画発見性を向上させるための要望などが語られている。<br><b>HNでの反応</b> 長年にわたりハッカーコミュニティに貢献してきたCCCの姿勢を称賛する声がある一方で、興味深い講演の選択肢が年々減っているという寂しさを吐露する意見もある。また、NewPipeなどの非公式アプリにおけるイベント動画の検索性を改善してほしいという具体的な要望も出ている。<br><b>主なコメント</b><br>・「面白い講演の選択肢が年々減っているように感じられて少し残念だ。」<br>・「NewPipeでCCCの動画をサポートしているのは素晴らしいが、発見をもっと簡単にしてほしい。」<br>・「企業に迎合する風潮がある中で、ハッカーたちが正義のために戦い続けている姿を見るのはいつだって素晴らしい。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="193" data-hotness="600" data-tags="tools new">
  <div class="item-title"><a href="https://dither-lang.netlify.app/" target="_blank" rel="noopener">Dither is a programming language for creative coding</a></div>
  <div class="item-title-ja">Dither（クリエイティブコーディング向けプログラミング言語）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 193 &nbsp; 💬 49 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Processingやp5.jsにインスパイアされたクリエイティブコーディング向けのプログラミング言語。コンパイルモードとインタプリタモードの両方を備えており、構文的にはクリーンなC言語に似せられている。<br><b>HNでの反応</b> 既存の言語やライブラリで十分ではないかという疑問や、変数代入における独自の構文に対する好みが分かれている。また、型宣言があるにもかかわらず内部で異なる型の挙動を示す点や、ブラウザでの表示に関する細かい指摘がなされている。<br><b>主なコメント</b><br>・「Processingやp5.jsと何が違うのか、この言語ならではの強みが知りたい。」<br>・「PythonやC++の良いライブラリを使えば十分ではないかという疑問がある。」<br>・「変数代入の構文に独自の記号を採用している点が好みに合わない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="191" data-hotness="575" data-tags="llm new">
  <div class="item-title"><a href="https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de" target="_blank" rel="noopener">AI debt insurance cost surges to record level</a></div>
  <div class="item-title-ja">AI債務保険のコストが過去最高水準に急騰</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 191 &nbsp; 💬 132 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AI関連のインフラ投資やバブル懸念を背景に、クレジット・デフォルト・スワップ（CDS）のようなリスクヘッジ手法や保険コストが急上昇している。インターネット黎明期の通信バブルに似ているという指摘もある。<br><b>HNでの反応</b> AIブームの過熱と将来的なバブル崩壊のリスクについて活発に議論されている。2008年の金融危機のような世界的な大混乱には至らないという意見や、過度な楽観視に対する警鐘、政府や金融市場への影響について様々な見解が示されている。<br><b>主なコメント</b><br>・「GPUやデータセンターへの過剰投資はまさに過去の通信バブルの再来だ。」<br>・「AIバブルが崩壊しても2008年の金融危機ほどの深刻な打撃にはならないだろう。」<br>・「AI企業に対する過剰な楽観と強欲がどのような結末を迎えるか興味深い。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="171" data-hotness="543" data-tags="llm new">
  <div class="item-title"><a href="https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/" target="_blank" rel="noopener">Dedicated Cryptanalysis Safeguards for Gemini</a></div>
  <div class="item-title-ja">Gemini向けの専用暗号解析セーフガード</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 171 &nbsp; 💬 200 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Google DeepMindが生成AIの禁止利用ポリシーを更新し、広く使われている暗号技術のセキュリティを低下させる目的でのモデル利用を明確に禁止する方針を示した。計算複雑性クラスの壁を縮小するようなアルゴリズム探索の制限が含まれている。<br><b>HNでの反応</b> フロンティアモデルの安全性ガードレールの妥当性や、暗号解読と暗号強度の強化の境界線について議論されている。暗号研究そのものが脆弱性を突く行為であるため、AIの利用制限が正当な研究活動を萎縮させるのではないかと懸念する声が多い。<br><b>主なコメント</b><br>・「暗号の脆弱性を突く研究は結果的に暗号を強くするものであり、一概に悪とは言えない。」<br>・「計算量を減らすアルゴリズムの探索を禁止することは、事実上の汎用的なAI利用禁止につながる。」<br>・「政府によるサイバーセキュリティや暗号技術への懸念が背景にあるのは自然なことだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="162" data-hotness="515" data-tags="other new">
  <div class="item-title"><a href="https://osaidefense.org/" target="_blank" rel="noopener">OSAI Defense</a></div>
  <div class="item-title-ja">OSAI ディフェンス（オープンモデルの権利擁護を掲げるサイト）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 162 &nbsp; 💬 52 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AIモデルのウェイトやコードは表現の自由であり、政府がオープンソースのダウンロードや作成、実行を法的に制限する憲法上の権限はないと主張している。ただし、サイト自体はまだプレースホルダー的で内容が乏しいという指摘もある。<br><b>HNでの反応</b> PGP暗号化のソースコード出版の歴史を引き合いに出し、法的な違憲性を主張する意見が強く支持されている。一方で、サイトのデザインが典型的なAI生成風の安っぽい作りになっており、内容への信頼性に疑問を持つユーザーも多い。<br><b>主なコメント</b><br>・「モデルのウェイトやコードは表現の自由であり、政府にはオープンソースの流通を制限する権限はない。」<br>・「AIによるデザインのスロップを見ると、中身が良くても反射的にタブを閉たくなってしまう。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="157" data-hotness="489" data-tags="other new">
  <div class="item-title"><a href="https://www.osnews.com/story/147188/windows-3-1-source-code-leaked/" target="_blank" rel="noopener">Windows 3.1 source code leaked</a></div>
  <div class="item-title-ja">Windows 3.1のソースコードが流出</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 157 &nbsp; 💬 33 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> レトロなオペレーティングシステムのソースコードがインターネット上に流出したことを受けて、過去のソフトウェア資産のオープンソース化やマイクロソフトの対応について話題になっている。<br><b>HNでの反応</b> マイクロソフトが過去のMS-DOSなどをMITライセンスで公開してきた歴史に触れ、Windows 3.1などの古いOSもFOSSとして公式に公開されることを期待する声が上がっている。また、流出したコードがどの程度オリジナルのものかという技術的な疑問も投げかけられている。<br><b>主なコメント</b><br>・「マイクロソフトが過去のソフトを公開しているように、いつかWindows 3.1も公式にオープンソース化してほしい。」<br>・「今の時代にこうした古いソースコードの話題に触れると何とも言えないノスタルジーを感じる。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="143" data-hotness="433" data-tags="tools new">
  <div class="item-title"><a href="https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html" target="_blank" rel="noopener">Intel GPU D270: Software Ready for Evolving AI Models</a></div>
  <div class="item-title-ja">Intel GPU D270：進化するAIモデルに対応するソフトウェア</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 143 &nbsp; 💬 70 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> インテルがAIモデル向けに発表した推論特化型GPUの話題。最大480GBのLPDDR5Xメモリを搭載し、350Wの電力枠内で大規模モデルやロングコンテキストのワークロードに対応する設計となっている。<br><b>HNでの反応</b> メモリ帯域や容量の大きさが評価されている一方で、量子化モデルでの数値しか公開されていない点に対する不満や、製品名の紛らわしさを指摘する声が上がっている。また、デスクトップ向けにも同様のモジュール形式のボードを求める意見もある。<br><b>主なコメント</b><br>・「480GBのLPDDR5Xメモリの搭載は素晴らしいが、価格や速度がどの程度になるか気になる。」<br>・「フル精度の実行値を示さず量子化モデルの数値ばかり出すAIハードウェア業界のやり方は好ましくない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="116" data-hotness="396" data-tags="other new">
  <div class="item-title"><a href="https://shkspr.mobi/blog/2026/12/goodbye-world-a-funeral-for-coding/" target="_blank" rel="noopener">&quot;Goodbye, World &quot; A funeral for coding</a></div>
  <div class="item-title-ja">「さらば、世界」：コーディングの葬儀</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 116 &nbsp; 💬 131 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 管理職からエージェント開発を強制される現状を受け、プログラミングの終焉を悼むブログ記事についての議論。AIによってコーディングが効率化される一方で、自らのアイデンティティや技術への向き合い方が変化していることが語られている。<br><b>HNでの反応</b> AIエージェントの活用によって開発スピードが圧倒的に向上したという驚きや歓迎の意見がある一方で、かつての職人技的なコーディングの価値が失われることへの複雑な心境や悲しみが共有されている。変化に適応すべきだという冷静な指摘も多い。<br><b>主なコメント</b><br>・「AIを使えば、かつて数日かかった技術デモやテストを数分で再現できるため、デモシーンの時代は終わった。」<br>・「変化への適応は成熟の証であり、AIを活用しつつ自身のスキルを失わないようにすることが重要。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="115" data-hotness="371" data-tags="web new">
  <div class="item-title"><a href="https://www.keyspace.blog/p/the-anime-girl-protecting-websites" target="_blank" rel="noopener">The anime girl blocking bots from websites</a></div>
  <div class="item-title-ja">ウェブサイトからボットをブロックするアニメ少女</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 115 &nbsp; 💬 142 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> ウェブサイトへのボットアクセスを防ぐために導入されたマスコットキャラクター「Anubis」に関する話題。Proof-of-Work（PoW）の仕組みを用いてボットをブロックするアプローチをとっている。<br><b>HNでの反応</b> マスコットの見た目やデザインに対する好みが分かれているほか、ライセンスを巡る開発者の姿勢や、実際のブラウザでの動作が不安定になるという技術的な問題点が指摘されている。また、PoW自体が本当に機能しているのか疑問視する意見もある。<br><b>主なコメント</b><br>・「Anubisが導入されたサイトを開くと、Chromeで再読み込みするまで無限にフリーズすることがよくある。」<br>・「通常のユーザーにストレスを与える割には、ブロックの成功率や統計データがあまり芳しくない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="110" data-hotness="343" data-tags="other new">
  <div class="item-title"><a href="https://tianxingwu.github.io/pages/WorldFlow/" target="_blank" rel="noopener">WorldFlow – Large-scale Text-to-Video Generation in Representation Space</a></div>
  <div class="item-title-ja">WorldFlow：表現空間における大規模テキスト・ビデオ生成</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 110 &nbsp; 💬 10 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> JEPAアーキテクチャを活用し、ピクセル単位ではなく表現空間ベースで大規模なテキスト・ビデオ生成を行う研究の紹介。効率的な学習と推論を目指したアプローチとして注目を集めている。<br><b>HNでの反応</b> 表現空間からレンダリングへの変換において、高速に動く部位の同期がずれるなど、レンダリング結果の課題が指摘されている。一方で、ピクセル単位の完璧な画像生成にこだわらず、人間の脳のように効率的な世界モデルを構築する試みとして高く評価する声もある。<br><b>主なコメント</b><br>・「高速に動く手足がレンダラー間で完全に同期しておらず、直接利用するには課題がある。」<br>・「人間の脳のように効率的に学習・推論するJEPAアーキテクチャを活用している点が非常に印象的。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="104" data-hotness="315" data-tags="other new">
  <div class="item-title"><a href="https://github.com/openai/math/tree/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026" target="_blank" rel="noopener">Full Birch and Swinnerton-Dyer Conjecture</a></div>
  <div class="item-title-ja">バーチ・スウィンナートン＝ダイア予想の完全解決</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 104 &nbsp; 💬 28 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 数学のミレニアム懸賞問題の一つであるバーチ・スウィンナートン＝ダイア予想（BSD予想）に関するGitHubリポジトリの話題。近年のAIモデルによる事前印刷物や数学的予想の解決に関連して注目されている。<br><b>HNでの反応</b> AIがミレニアム懸賞問題を解決していくスピード感に対して驚きの声が上がっているほか、暗号技術や他の数学的未解決問題への影響について議論されている。過去のAIによる予測や関連スレッドへの言及も見られる。<br><b>主なコメント</b><br>・「LLMがミレニアム懸賞問題を解決していく現在の状況には、ただ驚かされるばかりだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="101" data-hotness="289" data-tags="llm new">
  <div class="item-title"><a href="https://arnoldkling.substack.com/p/25-things-ai-wont-do-in-2027" target="_blank" rel="noopener">Things AI won't do in 2027</a></div>
  <div class="item-title-ja">AIが2027年にも達成できないこと</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 101 &nbsp; 💬 97 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> アーノルド・クリング氏による、AIが数年後でも依然として苦手とする領域やタスクについての考察記事。共感を伴うケア業務や、現実世界の複雑な説得、高額なコンサルティングなどにおける限界が議論されている。<br><b>HNでの反応</b> 看護師のような高い共感力やミスが許されない業務の代替は難しいという意見や、低賃金のファストフードのドライブスルーですらAIが完全に機能していない現実が挙げられている。また、AIの画像生成機能の質やコストに関する不満も語られている。<br><b>主なコメント</b><br>・「妻が働く老人ホームの看護師のように、共感や思いやりが求められミスの許されない仕事は代替できない。」<br>・「AIは多くのことができるようになったが、無料枠での生成では画質が低く、何度もプロンプトを打ち直す必要がある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-27" data-count="101" data-hotness="289" data-tags="llm new">
  <div class="item-title"><a href="https://twitter.com/nicodalporto/status/2137242152950452287" target="_blank" rel="noopener">Anthropic engineer: &quot;Claude should be allowed to kill in some circumstances&quot;</a></div>
  <div class="item-title-ja">Anthropicのエンジニア：Claudeはある状況下では人を殺すことが許されるべきだ</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-27 &nbsp; 🔥 101 &nbsp; 💬 64 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Anthropic社のエンジニアの発言を巡り、商業用LLMの倫理観や開発者の姿勢に対する強い失望や批判が巻き起こっている。Twitter上の文脈が不明確な内輪もめやGotchaスレッドを取り上げた投稿であり、Hacker News上でもなぜこれが話題になっているのか疑問視する声があがっている。<br><b>HNでの反応</b> 商業用AIの開発に携わる人物の倫理観の欠如に失望する声が相次ぐ一方で、Twitter上の文脈を欠いた切り抜きや内輪もめであるとして flagging を求める意見や、HNに取り上げられたこと自体に戸惑う反応が見られる。また、軍事分野でのAIの致命的判断の委任は統制された規則のもとで行われるべきであり、ClaudeのようなAIに直接判断が委ねられるわけではないという冷静な指摘もある。<br><b>主なコメント</b><br>・「商業用LLMの開発に関わる人々の倫理観が欠如しているように見えて非常に失望したという批判が出ている。」<br>・「軍事がAIに致死性の判断を委ねるとしても、厳格な交戦規則と明確な指揮系統のもとで行われるべきである。」<br>・「Twitter上の文脈を無視した内輪もめの切り抜きであり、なぜこれがHNに投稿されているのか疑問視されている。」</blockquote>
  </details>
</div>
<div class="item" data-source="slides" data-date="2026-12-26" data-count="0" data-hotness="0" data-tags="career new">
  <div class="item-title"><a href="https://speakerdeck.com/kakumaeda/pmconf2026-ai-evals" target="_blank" rel="noopener">そのAIの出力、 誰がどうやって「良い」 決めるのか〜PM主導のAIプロダクトの評価(Al Evals) の話〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-26 &nbsp; @Kaku Maeda &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-26" data-count="0" data-hotness="0" data-tags="llm new">
  <div class="item-title"><a href="https://speakerdeck.com/rfdnxbro/shigoto-no-susumekata-ga-kawata-shagai-koukaiban" target="_blank" rel="noopener">仕事の進め方が、変わった　〜Claudeありきで、仕事を組み直す〜（社外公開版）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-26 &nbsp; @ふくだ（fukuda ryu） &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-23" data-count="0" data-hotness="0" data-tags="llm">
  <div class="item-title"><a href="https://speakerdeck.com/kenpi13/cdk2026update-local-environment" target="_blank" rel="noopener">IaCツールの今どき事情から考える、AI駆動時代のCDKローカル開発 2026</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-23 &nbsp; @kawahara kenta &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/torumakabe/ghcp-harness-lookback2026" target="_blank" rel="noopener">2026 GitHub Copilot ハーネス ふりかえり会議</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @Toru Makabe &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/kazutaka0116/ai-kudou-kaihatsu-o-seika-ni-tsunageru-botorunekku-no-kousatsu-to-tachimukaikata" target="_blank" rel="noopener">AI駆動開発を成果につなげる、ボトルネックの考察と立ち向かい方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @Kazutaka Saito &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/yuu551/ai-ejento-o-tsukuru-tsumori-ga-mcp-server-o-tsuku-te-ita-ken-5" target="_blank" rel="noopener">AIエージェントを作るつもりがMCP Serverを作っていた件</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @Yudai Jinno &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/lycorptech_jp/20261216a" target="_blank" rel="noopener">個人から組織へ みんなで使うAIエージェント実行基盤</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @LINEヤフーTech (LY Corporation Tech) &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka" target="_blank" rel="noopener">DevelopersIO 2026 知識の地図を描く  ─ オントロジーとは何か？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @Satoru Ishikawa &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="infra">
  <div class="item-title"><a href="https://speakerdeck.com/itk13201/20261217-aws-reinvent-2026-recap" target="_blank" rel="noopener">このケース、どの Lambdaを使う？ ―現地で議論したユースケースで考える使い分け― @ AWS re:Invent 2026 re:Cap with KAG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @ITK (Takumi Ikeda) &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-21" data-count="0" data-hotness="0" data-tags="other">
  <div class="item-title"><a href="https://speakerdeck.com/xerial/2026-12-17-ddia2-in-30min" target="_blank" rel="noopener">30分でわかるデータ指向アプリケーションデザイン 第2版</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-21 &nbsp; @Taro L. Saito &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-21" data-count="0" data-hotness="0" data-tags="sec">
  <div class="item-title"><a href="https://speakerdeck.com/lycorptech_jp/20261217a" target="_blank" rel="noopener">AIが攻める時代にAIで守る脆弱性対応基盤をつくる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-21 &nbsp; @LINEヤフーTech (LY Corporation Tech) &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-20" data-count="0" data-hotness="0" data-tags="llm">
  <div class="item-title"><a href="https://speakerdeck.com/sansantech/261217_3" target="_blank" rel="noopener">顧客はAIを求めていない。それでもAIで事業は伸びた BtoB SaaSの爆速成長の作り方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-20 &nbsp; @SansanTech &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-20" data-count="0" data-hotness="0" data-tags="infra">
  <div class="item-title"><a href="https://speakerdeck.com/minorun365/ai-builders-day" target="_blank" rel="noopener">AWS re:Invent参加者を支える「みのるんエージェント」実装の舞台裏</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-20 &nbsp; @みのるん &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-20" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/sivchari/kubernetes-novice-tokyo-43" target="_blank" rel="noopener">AI エージェント実行基盤「haro」と、 エージェントサンドボックスの未来</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-20 &nbsp; @sivchari &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-20" data-count="0" data-hotness="0" data-tags="llm">
  <div class="item-title"><a href="https://speakerdeck.com/tsubotax/pmconf-2026-tsubotax" target="_blank" rel="noopener">新規開発を3ヶ月止めて、AIに全振りしてCPOの思考をAI化するまで</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-20 &nbsp; @tsubotax &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-20" data-count="0" data-hotness="0" data-tags="other">
  <div class="item-title"><a href="https://speakerdeck.com/goyoki/learn-and-transform-the-team" target="_blank" rel="noopener">「学び」と「実践」をつなげ、現場を改善する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-20 &nbsp; @Hiroki Iseri &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-19" data-count="0" data-hotness="0" data-tags="tools">
  <div class="item-title"><a href="https://speakerdeck.com/caz/koukaiyou-wacate2026-fuyu-o-taikeiteki-ni-katsu-kouritsuteki-ni-okonau-houhou-o-kangaeyou-1" target="_blank" rel="noopener">WACATE 2026冬_リグレッションテストを体系的にかつ効率的に行う方法を考えよう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-19 &nbsp; @caz &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-19" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/kentapapa/jaws-asa-kiro-20261217-r1" target="_blank" rel="noopener">猫でもわかるKiro５兄弟(2026年12月版)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-19 &nbsp; @Hiroo Katoh &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-19" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/watany/ai-kudou-kaihatsu-o-shikou-kara-jissen-he-agentic-coding-no-tsugi-ni-kuru-mono" target="_blank" rel="noopener">What Comes After Agentic Coding</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-19 &nbsp; @watany &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-18" data-count="0" data-hotness="0" data-tags="sec">
  <div class="item-title"><a href="https://speakerdeck.com/hironobuiga/20261219-ai-builders-day-agentcore-gateway-oauth" target="_blank" rel="noopener">AgentCore Gatewayで考えるユーザーの権限でのOAuth連携</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-18 &nbsp; @iganin &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-18" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/icoxfog417/ai-bpr-in-jaws-ug-ai-builder-day" target="_blank" rel="noopener">2027 年の崖を超えよう :  AI エージェントで事業も組み替える  AI BPR (AI-driven Business Process Re-engineering)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-18 &nbsp; @Takahiro Kubo &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-18" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/gawa/ai-builders-day-2026-lambda-vs-agentcore" target="_blank" rel="noopener">AIエージェントなら AgentCore が良いってホント︖ 〜Lambda 派とAgentCore 派が語る実⾏環境の選び⽅〜 AI BUILDERS DAY 2026 / ai-builders-day-2026-lambda-vs-agentcore</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-18 &nbsp; @geeawa &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-17" data-count="0" data-hotness="0" data-tags="tools">
  <div class="item-title"><a href="https://www.docswell.com/s/8895128/ZMQNJ9-2026-11-21-081855" target="_blank" rel="noopener">クソアプリを雑に50個以上作った人間の視点で話す個人開発入門</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-17 &nbsp; @DE TEIU (DE-TEIU) &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-17" data-count="0" data-hotness="0" data-tags="other">
  <div class="item-title"><a href="https://speakerdeck.com/yamanoku/understanding-content-mappers-in-5-min" target="_blank" rel="noopener">5分でContent Mappersを完全に理解する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-17 &nbsp; @yamanoku &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-17" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/oikon48/claude-code-2026-2027" target="_blank" rel="noopener">Claude Codeの2026年の振り返りと、2027年の展望</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-17 &nbsp; @Oikon &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-17" data-count="0" data-hotness="0" data-tags="other">
  <div class="item-title"><a href="https://speakerdeck.com/mosa_siru/building-products-with-soul-now-more-than-ever" target="_blank" rel="noopener">今だからこそ話したい、 プロダクトに魂をこめるということ  Building Products with Soul — Now More Than Ever</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-17 &nbsp; @mosa &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-17" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/yanolab/ai-agent-platform-nova-no-shoukai-remote-agent-battle-2026-12-15" target="_blank" rel="noopener">AI Agent Platform Novaの紹介</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-17 &nbsp; @Kenji Yano &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-16" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/nakaj1_man/the-end-of-design-harness" target="_blank" rel="noopener">あえてハーネスをゆるめる。</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-16 &nbsp; @Kenta Konaka (nakaji) &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://www.docswell.com/s/Hayato/ZGN8MN-2026-12-15-005515" target="_blank" rel="noopener">Claude Code × AVD 〜止めない・残さない・壊していい〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @Hayato &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="tools">
  <div class="item-title"><a href="https://speakerdeck.com/izumin5210/beyond-the-software-factory-toward-an-open-kitchen" target="_blank" rel="noopener">Software Factory のその先 - プロダクト開発を支える &quot;Open Kitchen&quot; へ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @izumin5210 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="web">
  <div class="item-title"><a href="https://speakerdeck.com/nakasho/20261216-v7-maplibre" target="_blank" rel="noopener">MapLibre Native Android の機能が充実してきた 〜 C Plugin API・Globe・Terrain 3D を動かしてみた 〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @なかしょ &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://www.docswell.com/s/nazo/KR8VY4-2026-12-14-130631" target="_blank" rel="noopener">Devinを中心に構築するAI Botによるソフトウェアファクトリー</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @nazo &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="ml">
  <div class="item-title"><a href="https://speakerdeck.com/gappy50/kurashiru-data-ontology" target="_blank" rel="noopener">AI時代のデータ基盤のつくり方 - 経営を動かすデータ基盤とAI時代のデータエンジニアの戦い方 -</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @harry &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="sec">
  <div class="item-title"><a href="https://speakerdeck.com/grimoh/aws-waf-no-bougyo-to-kayousei-o-ryouritsu-suru-niha" target="_blank" rel="noopener">AWS WAFの防御と可用性を両立するには？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @gr1m0h &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="tools">
  <div class="item-title"><a href="https://speakerdeck.com/harukasakihara/261215-aiengineeringsummittokyowinter2026" target="_blank" rel="noopener">『一人スクラム開発』のすゝめ ──要件定義からテストまでAIとソロで完走した実践記</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @Haruka Sakihara &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/itkq/slides-fd5ff67e-959a-4311-9d76-8a72c2c84fb5" target="_blank" rel="noopener">haro の現在地と向かう先  / haro: Where We Are and Where We're Headed</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @itkq &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/110y/sandboxing-for-agentic-software-factory" target="_blank" rel="noopener">Agentic Software Factory のための Sandoboxing</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @Yuki Ito &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/diggymo/claude-projects-ga-benri-sugi-te-claude-code-agent-view-kara-norikaeta-hanashi" target="_blank" rel="noopener">Claude Projects が便利すぎて Claude Code+Agent View から乗り換えた話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @morimorikochan &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-15" data-count="0" data-hotness="0" data-tags="llm">
  <div class="item-title"><a href="https://speakerdeck.com/kintotechdev/sonnet-de-seika-o-dasu-sekkei-to-jissen" target="_blank" rel="noopener">Sonnetで成果を出す設計と実践</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-15 &nbsp; @KintoTech_Dev &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-14" data-count="0" data-hotness="0" data-tags="sec">
  <div class="item-title"><a href="https://docs.google.com/presentation/d/1FXWgCRtQMNeubKHiXv_HnCYHDjrsysr6/preview" target="_blank" rel="noopener">経営戦略とセキュリティを結び付けるには-山西-2026-12-12-r1.pptx</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-14 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-14" data-count="0" data-hotness="0" data-tags="tools">
  <div class="item-title"><a href="https://speakerdeck.com/yukukotani/software-factory-and-ai-native-org" target="_blank" rel="noopener">Software Factoryから考えるAI-Nativeな開発組織のつくり方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-14 &nbsp; @Yuku Kotani &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-14" data-count="0" data-hotness="0" data-tags="career">
  <div class="item-title"><a href="https://speakerdeck.com/visional_engineering_and_design/aie2026-wtr" target="_blank" rel="noopener">AIに開発を任せたら、何をマネジメントするのか 〜HOTL開発の現在地〜 / AIE2026_WTR</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-14 &nbsp; @Visional Engineering ＆ Design &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-14" data-count="0" data-hotness="0" data-tags="llm">
  <div class="item-title"><a href="https://speakerdeck.com/rkaga/ai-engineering-re-introduction" target="_blank" rel="noopener">新しい言葉に振り回されないためのAIエンジニアリング再入門 / AI Engineering Re-introduction</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-14 &nbsp; @r-kagaya &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-14" data-count="0" data-hotness="0" data-tags="other">
  <div class="item-title"><a href="https://speakerdeck.com/shisyu_gaku/ha-doko-kara-tsukuri-hajimeru-no-ka-2" target="_blank" rel="noopener">オントロジーは、 どこから作り始めるのか ―書籍『Ontology Pipeline』と、 その土台となる図書館情報学―</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-14 &nbsp; @KoheiOgawa &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div id="new-divider" class="new-divider" style="display:none;">ここから前回までの記事</div>
</div>

<div id="credit-slides" class="item-meta" style="margin-top:12px;display:none;">
引用: <a href="https://yuji.software/tech_slideshare/" target="_blank" rel="noopener">勉強会スライドbot</a> by <a href="https://github.com/YujiSoftware" target="_blank" rel="noopener">YujiSoftware</a>
</div>

<div class="kindle-footer"><a class="kindle-btn" href="https://www.amazon.co.jp/kindle-dbs/browse/?_encoding=UTF8&metadata=storeType%3Debooks&widgetId=ebooks-deals-storefront_KindleDailyDealsStrategy&title=Kindle%E6%97%A5%E6%9B%BF%E3%82%8F%E3%82%8A%E3%82%BB%E3%83%BC%E3%83%AB&sourceType=recs" target="_blank" rel="noopener">Kindle 日替わりセール</a></div>

<script>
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
</script>

<!-- build-id: 20261228115547 -->

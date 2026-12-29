---
layout: post
title: "2026-12-29 : ニュース"
date: 2026-12-29 11:57:00 +0900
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
<div class="item" data-source="zenn" data-date="2026-12-27" data-count="73" data-hotness="782" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/kariya_mitsuru/articles/7c3e9a51d0b264" target="_blank" rel="noopener">ping はもう setuid されていないし、raw socket も使ってない</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-27 &nbsp; ❤️ 73 &nbsp; @かりやみつる &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-27" data-count="34" data-hotness="455" data-tags="sec new">
  <div class="item-title"><a href="https://zenn.dev/ncdc/articles/ba2ef5c7d6edbf" target="_blank" rel="noopener">パスキーだから安全だとは思うなよ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-27 &nbsp; ❤️ 34 &nbsp; @いばらき &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-26" data-count="188" data-hotness="1000" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/karamage/articles/0ef44d8437e7b7" target="_blank" rel="noopener">さよならローカルCLI、Claude Projectsへようこそ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-26 &nbsp; ❤️ 188 &nbsp; @karamage &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-26" data-count="55" data-hotness="675" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/ito/articles/a1631a5b666a67" target="_blank" rel="noopener">ダークファクトリーを作るためのメンタルモデルと実装例</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-26 &nbsp; ❤️ 55 &nbsp; @ito &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="171" data-hotness="981" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/ubie_dev/articles/42b611fb439c4b" target="_blank" rel="noopener">なぜ「全部E2Eにする」という考えにこれほど心を躍らされているのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 171 &nbsp; @tsuemura &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="105" data-hotness="907" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/appleworld/articles/53a1b755ef810c" target="_blank" rel="noopener">デザイナーとエンジニアは筋トレをしなさい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 105 &nbsp; @りん &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="83" data-hotness="828" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/knowledgework/articles/5ac6eb1e8ad4b2" target="_blank" rel="noopener">AI 時代のソフトウェアエンジニアの生き方と学び方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 83 &nbsp; @mayah &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="82" data-hotness="815" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/gixo/articles/ai-digital-design-system" target="_blank" rel="noopener">デジタル庁デザインシステムを Claude に渡したら、色を名前で話せるようになった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 82 &nbsp; @Kazuya Hirao &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="74" data-hotness="795" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/mixi/articles/3f3206091ff47f" target="_blank" rel="noopener">モンスト DB の Aurora 移行奮闘記</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 74 &nbsp; @kash &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="62" data-hotness="720" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/2026-ci-improvement" target="_blank" rel="noopener">CI/CD をコツコツ改善したら、半分の時間になった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 62 &nbsp; @necocoa &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="57" data-hotness="689" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/claude-projects-intro" target="_blank" rel="noopener">Claude Projectがアップデートされたので、改めて入門してみた：概要と使い方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 57 &nbsp; @スナガク &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="45" data-hotness="586" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/deepgroove_blog/articles/89eb867105ef99" target="_blank" rel="noopener">AI時代のエンジニアのキャリアを考える: 計算をやめた人間は、何をするようになったか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 45 &nbsp; @DeepGroove山本 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="32" data-hotness="426" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/hacobell_dev/articles/3f6717aeae29e3" target="_blank" rel="noopener">AIで作業量の差がつかなくなった今、エンジニアに何を期待するか - 開発部のグレード定義を作り直した話 -</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 32 &nbsp; @zenpachi &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="28" data-hotness="367" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/mattn/articles/162d0bfd272384" target="_blank" rel="noopener">Go 1.28 で答えが変わる、小さな変更の詰め合わせ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 28 &nbsp; @mattn &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="23" data-hotness="243" data-tags="infra new">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/82a7572741c218" target="_blank" rel="noopener">マネージャーからプレイヤーに転生した僕が、2027 年に向けて押さえておきたい Google Cloud の 4 つの技術領域</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 23 &nbsp; @Yasushi Takata &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="124" data-hotness="932" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/2a126f37f30b4a" target="_blank" rel="noopener">暗黙知をAIで言語化する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 124 &nbsp; @ukita &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="103" data-hotness="893" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/nuits_jp/articles/2026-12-24-why-avoid-shohon" target="_blank" rel="noopener">なぜ正本という表現は好ましくないか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 103 &nbsp; @Atsushi Nakamura &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="91" data-hotness="859" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/route06/articles/ada3490bde22a4" target="_blank" rel="noopener">2026年末、AI コーディング環境の現在地</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 91 &nbsp; @ザザ &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="51" data-hotness="644" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/genda_jp/articles/fbf3d38427d8cc" target="_blank" rel="noopener">社内でローカルLLMを構築して使ってみた話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 51 &nbsp; @kenshiro &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="39" data-hotness="539" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/sompojapan_dx/articles/c09a4b996cc856" target="_blank" rel="noopener">AI駆動開発でエンジニアは仕様・実装・テストを垂直統合する：品質とスピードを両立させる開発体制</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 39 &nbsp; @yasuo.anahara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="27" data-hotness="340" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/sisiodos/articles/25b075a80f269f" target="_blank" rel="noopener">コーディングエージェントとライブラリの進化</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 27 &nbsp; @sisiodos &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="26" data-hotness="325" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/gonsee/articles/28b252377563f5" target="_blank" rel="noopener">チームビルディングとしての雑談のすすめ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 26 &nbsp; @gonsee &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="24" data-hotness="258" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/antigravity-rsi-3tier-memory-gc" target="_blank" rel="noopener">AGENTS.md 肥大化を防ぐ: Google Antigravity × Google Cloud で組むチーム向け自己改善設計</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 24 &nbsp; @ファイサル ハディプトラ &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="69" data-hotness="741" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/progate/articles/when-to-use-wasm" target="_blank" rel="noopener">その処理 wasm で書く？ JS で書く？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 69 &nbsp; @Godai Hori &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="59" data-hotness="704" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/yusuga/articles/macos-self-hosted-runner-user" target="_blank" rel="noopener">普段使っている Mac に CI 用のユーザを作り、裏で GitHub Actions の self-hosted runner を動かす</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 59 &nbsp; @yusuga &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="54" data-hotness="661" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/socialplus/articles/a06277d632f76d" target="_blank" rel="noopener">フロントエンドテストを速くしたいならVitestの設定を見直そう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 54 &nbsp; @takubii &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="50" data-hotness="631" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/ddee2b440b5eff" target="_blank" rel="noopener">Google Cloud の FDE について紹介</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 50 &nbsp; @Issei Nakamura &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="44" data-hotness="560" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/ymg_aq/articles/dd26b9afa43de4" target="_blank" rel="noopener">将棋で「双方負け」になる局面があることをLean 4で証明する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 44 &nbsp; @ymg_aq &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="33" data-hotness="441" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/mediba/articles/0bf19a4a4ec843" target="_blank" rel="noopener">AI時代のテスト戦略：Playwright × Claude Code で E2E を厚めに整備する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 33 &nbsp; @ki &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="26" data-hotness="325" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/knowledgework/articles/0cca970794f91c" target="_blank" rel="noopener">git worktree friendly なローカル開発環境を構築した話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 26 &nbsp; @aita &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="26" data-hotness="325" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/xtm_blog/articles/design-system-2026-retrospective" target="_blank" rel="noopener">AIがルールを守るデザインシステムへ 〜2026年にやってよかったこと〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 26 &nbsp; @mame &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="25" data-hotness="273" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/morinokami/articles/hono-as-a-building-block-for-metaframeworks" target="_blank" rel="noopener">メタフレームワークと Hono</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 25 &nbsp; @Shinya Fujino &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="125" data-hotness="945" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/iototaku/articles/deb065a8ddb58a" target="_blank" rel="noopener">さようならRails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 125 &nbsp; @iototaku &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="100" data-hotness="879" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop" target="_blank" rel="noopener">本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 100 &nbsp; @mpyw &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="86" data-hotness="843" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/95942e48e245bf" target="_blank" rel="noopener">マネージャー兼エンジニアが、Chief of Staffを置いたら並列作業が楽になった話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 86 &nbsp; @Ryo Katsuma &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="72" data-hotness="768" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/emuni/articles/workflow-improvement-kun-agent-cli" target="_blank" rel="noopener">Claude Code・Codex との壁打ちで業務フローを図にし、改善の打ち手を作る「業務改善くん」を作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 72 &nbsp; @まさぴょん🐱 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="70" data-hotness="754" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/0795f69b112afd" target="_blank" rel="noopener">越境が大事っぽいけどむずい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 70 &nbsp; @kim_lvgs &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="47" data-hotness="614" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/mixi/articles/claude-scheduled-task-board" target="_blank" rel="noopener">Claude Code の定期実行にタスク管理から実行まで任せて、人は判断だけする</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 47 &nbsp; @kotapjp &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="47" data-hotness="614" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/62811e649f3912" target="_blank" rel="noopener">PdMのロールを担いたいエンジニアがやるべきこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 47 &nbsp; @sukechannnn &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="45" data-hotness="586" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/dmmdata/articles/6d5f2751d78780" target="_blank" rel="noopener">データアナリストがAIを使って分析している所感（2026年12月バージョン）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 45 &nbsp; @hanata &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="39" data-hotness="539" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/zozotech/articles/015c191f0ae8b8" target="_blank" rel="noopener">型チェック・Lint・整形をRust製に替えたら、検査時間が6分から1分半になった話（tsrs・Oxlint・Oxfmt）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 39 &nbsp; @さっと &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="38" data-hotness="512" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/0b31c3cfee8d0c" target="_blank" rel="noopener">もはや戸籍以外全部漏れてそうなので、話題の「treg.to」で自分のXとGmailを掘ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 38 &nbsp; @めい &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="36" data-hotness="484" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/sdb_blog/articles/ai-politeness-persona" target="_blank" rel="noopener">AIには「失礼に頼んだほうがいい説」「専門家だと名乗らせた方がいい説」今のClaudeで確かめてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 36 &nbsp; @yazaki0211 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="31" data-hotness="399" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/softbank/articles/8444a998cae1b3" target="_blank" rel="noopener">Gemini agent を使って迷惑メールを分析・レポート化を自動化してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 31 &nbsp; @K.Nakamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="30" data-hotness="384" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/xtm_blog/articles/inhouse-coding-agent-now" target="_blank" rel="noopener">開発パイプラインと内製コーディングエージェントの現在</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 30 &nbsp; @laiso &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="28" data-hotness="367" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/kubell/articles/af4c83ade8dc0a" target="_blank" rel="noopener">Chatworkのタイムラインを全面刷新しました - 6.5万行をノールックマージするための仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 28 &nbsp; @kentaro ishida &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="26" data-hotness="325" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/mossan06/articles/mossann-blog-motivate" target="_blank" rel="noopener">技術ブログを「書いてみようかな」と思うために、私が意識していること</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 26 &nbsp; @もっさん &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="38" data-hotness="512" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/tanukiring/articles/80e320929ca19a" target="_blank" rel="noopener">現役ゲームプログラマーが見て「おっ」となるポートフォリオ、ならないポートフォリオ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 38 &nbsp; @たぬきりん堂 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="36" data-hotness="484" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/d3a23f94d49e63" target="_blank" rel="noopener">2026年のLLM系論文私的5選</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 36 &nbsp; @mikio &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="32" data-hotness="426" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/kobao/articles/5c52099a7e5fd2" target="_blank" rel="noopener">AIエージェントに酒を飲ませてからbot開発させるとbotの成績が向上する? (アルハラ駆動開発)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 32 &nbsp; @shiokara_botter &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="19" data-hotness="760" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/poruruba/items/8c5c90881d557707a49f" target="_blank" rel="noopener">実在の日本の町を車で走れるブラウザゲームをClaude Codeと会話しながら改造した</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 19 &nbsp; @poruruba &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="7" data-hotness="616" data-tags="sec new">
  <div class="item-title"><a href="https://qiita.com/kakunin_san/items/c71e1745bba7a0e6c52c" target="_blank" rel="noopener">2026年セキュリティ総括：ゼロデイより怖かった「平時の棚卸し不足」6選と、年末を支えた現場への労い</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 7 &nbsp; @kakunin_san &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="6" data-hotness="551" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/itlicense/items/f51a39bc73c9944a57e4" target="_blank" rel="noopener">Claude Codeのバグ修正、「同じ原因の不具合も直して」と足すだけで結果が変わった【288回検証】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 6 &nbsp; @itlicense &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="6" data-hotness="551" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/Takashi_Masumori/items/b77b584b6494fa056356" target="_blank" rel="noopener">SharePoint の Copilot で複数リストをまたいだダッシュボードが作れるか試してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 6 &nbsp; @Takashi_Masumori &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="5" data-hotness="485" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/ckw-1227/items/9befcd50af492e0d0518" target="_blank" rel="noopener">イベント会場で個人開発アプリログをスマホから見たいとき ～ Cloud Firestore × Firebaseでつくるスマホ向けログビューア</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 5 &nbsp; @ckw-1227 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="5" data-hotness="485" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/gataca27/items/7cb830ba736ed18b36c5" target="_blank" rel="noopener">Claude CodeのスキルをAI自身に改善させる仕組み：指摘を記録し、再現ケースで確かめ、採用は人が決める</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 5 &nbsp; @gataca27 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="4" data-hotness="398" data-tags="sec new">
  <div class="item-title"><a href="https://qiita.com/J-T_ky2g/items/0c1fc214acc0d6a15d8d" target="_blank" rel="noopener">Failed to parse source for import analysis because the content contains invalid JS syntax. If you are using JSX, make sure to name the file with the .jsx or .tsx extension.</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 4 &nbsp; @J-T_ky2g &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="4" data-hotness="398" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/_YukiOgawa/items/2aa1a71b62d465315521" target="_blank" rel="noopener">AWS Ops Agent に GitHub を PAT で登録したら git だけ失敗した件</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 4 &nbsp; @_YukiOgawa &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="4" data-hotness="398" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/gataca27/items/026af270ef8d7a194be0" target="_blank" rel="noopener">Claude Codeの作業を新しいチャットに引き継ぐ方法：作業状況をファイルに書き、/handoffと/resume-workで続ける</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 4 &nbsp; @gataca27 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="3" data-hotness="271" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/nagi-0106/items/c0cb891ea9d84fa1851e" target="_blank" rel="noopener">Tailwind CSSのクラス名を動的変更に対応させたいときにやるべきこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 3 &nbsp; @nagi-0106 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="3" data-hotness="271" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/naoyukiyamax/items/e963bed1ed0e4e04b0fc" target="_blank" rel="noopener">レビューしてくれる人がいない現場で、AIが書いたものをどう検収するか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 3 &nbsp; @naoyukiyamax &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="3" data-hotness="271" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/koB4y4sh1/items/898ee8df047ed2466d1b" target="_blank" rel="noopener">AIに自動テストを書かせたら「全部緑」なのに半分アウトだった話と、手抜きを防ぐプロンプト</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 3 &nbsp; @koB4y4sh1 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="3" data-hotness="271" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/keikeigo/items/71dbd0cf21c521103522" target="_blank" rel="noopener">「This Worker does not exist yet, so secrets cannot be set in advance with `cf workers secrets update」の解決方法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 3 &nbsp; @keikeigo &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="2" data-hotness="140" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/kooohei/items/2589c767463ec8570fdb" target="_blank" rel="noopener">LLMベンチマーク入門（後編） ～P50・P95・P99から実運用の性能を読み解く～</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 2 &nbsp; @kooohei &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="2" data-hotness="140" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/hiroshi_buildup/items/a480660fa88928ff5651" target="_blank" rel="noopener">【React Router】useNavigateでボタンを押したときにページ遷移する方法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 2 &nbsp; @hiroshi_buildup &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="2" data-hotness="140" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/Guihakka2/items/02a01047e5f2d1bce116" target="_blank" rel="noopener">CodeRabbitの指摘を「テスト」に翻訳する：OSSの家計簿PRで見つかった日付・集計・キャッシュの落とし穴</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 2 &nbsp; @Guihakka2 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="2" data-hotness="140" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/tukinyanJP/items/ba5f0ce8ade83b7754b0" target="_blank" rel="noopener">小学生が書く、小学生でも分かる【GC】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 2 &nbsp; @tukinyanJP &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="171" data-hotness="1000" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/yangon/items/5dee7bc92749e8f714a1" target="_blank" rel="noopener">みんな何かを作っているけど、誰も何も使っていない【個人開発】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 171 &nbsp; @yangon &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="35" data-hotness="842" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/jnchito/items/edf1fb6f687d9326f448" target="_blank" rel="noopener">「人が書きました」っていいよね</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 35 &nbsp; @jnchito &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="16" data-hotness="729" data-tags="web">
  <div class="item-title"><a href="https://qiita.com/ymrl/items/3e5eb0da55a3dfa0cc89" target="_blank" rel="noopener">装飾画像のaltは空（alt=&quot;&quot;）なんじゃなかったの？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 16 &nbsp; @ymrl &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="7" data-hotness="616" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/radian-jp/items/36f32b6bfac9ea88745b" target="_blank" rel="noopener">AvaloniaとRustでWindows用爆速画像ビューアーを作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 7 &nbsp; @radian-jp &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="7" data-hotness="616" data-tags="ml">
  <div class="item-title"><a href="https://qiita.com/nnn112358/items/71e3ecd63e416d475bf3" target="_blank" rel="noopener">エッジ向け日本語TTSが続々登場！M5Stack CoreP4Xでベンチマークしてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 7 &nbsp; @nnn112358 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="6" data-hotness="551" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/kai_kou/items/8b77521ec9472d44c79d" target="_blank" rel="noopener">GitSpawn入門、悪意ある.gitがAIエージェントに勝手にコマンドを実行させる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 6 &nbsp; @kai_kou &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="5" data-hotness="485" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/bisketoriba/items/732b2203943f3b92fc32" target="_blank" rel="noopener">データ指向アプリケーションデザインを読んでみた！</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 5 &nbsp; @bisketoriba &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="5" data-hotness="485" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/ryu0947/items/8db53695f3cd26b094d8" target="_blank" rel="noopener">【React】レンダリングとmemo・useCallbakで再レンダリングを防ぐ方法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 5 &nbsp; @ryu0947 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="4" data-hotness="398" data-tags="sec new">
  <div class="item-title"><a href="https://qiita.com/kawbow/items/29f373638c8b468c1eae" target="_blank" rel="noopener">脆弱性対応をベンダー任せにしない。これからの発注側に求められるセキュリティ知識とは？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 4 &nbsp; @kawbow &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="15" data-hotness="706" data-tags="ml">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/d694dc46dd5c38ec6961" target="_blank" rel="noopener">列名バラバラのExcelをpandasで統合し、重複集計と再処理を防ぐ実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 15 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="3" data-hotness="271" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/kikuyuta/items/78c3219e75e16bc51088" target="_blank" rel="noopener">はじめてね AtomVM(11) M5Stack の重い計算を Giocci で Mac に飛ばす</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 3 &nbsp; @kikuyuta &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="3" data-hotness="271" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/o68606007/items/3beb41cfddd11b46f084" target="_blank" rel="noopener">凝集度と結合度の観点から、過去に書いたコードを考えてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 3 &nbsp; @o68606007 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="4" data-hotness="398" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/admin2026/items/d3cd9a6397527d0dae7b" target="_blank" rel="noopener">Opus5.6で自分の人体モデル作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 4 &nbsp; @admin2026 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="4" data-hotness="398" data-tags="other">
  <div class="item-title"><a href="https://qiita.com/xxyc/items/e06847a8dc5c3b935ced" target="_blank" rel="noopener">FDEの実践を製造業向けにまとめた本を出版しました</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 4 &nbsp; @xxyc &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="20" data-hotness="782" data-tags="other">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/377c074103e6ca2b24d7" target="_blank" rel="noopener">工程ステータスの誤更新を防ぐ：遷移表・ロール・楽観ロックを少ない行数で実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 20 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="49" data-hotness="886" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/2456b6a79bdca11a61b1" target="_blank" rel="noopener">【New Relic】わざと暴走させたBedrockに4分で気づけた！直すとコストは約91%減</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 49 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="14" data-hotness="683" data-tags="agent">
  <div class="item-title"><a href="https://qiita.com/t0hara/items/0aa155c9add2c6bf0a36" target="_blank" rel="noopener">Claude Codeへの訂正をCLAUDE.mdに育てる — transcriptから暗黙知を拾う仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 14 &nbsp; @t0hara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="630" data-hotness="1000" data-tags="llm new">
  <div class="item-title"><a href="https://note.com/takahiroanno/n/n3e38ba985fbb" target="_blank" rel="noopener">これから10年で人類が全勝しなければならないAI時代の7つの戦い｜安野貴博</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 630 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="328" data-hotness="855" data-tags="other new">
  <div class="item-title"><a href="https://hatenanews.com/articles/hatenabookmark2026" target="_blank" rel="noopener">2026年「はてなブックマーク年間ランキング」トップ100 - はてなニュース</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 328 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="286" data-hotness="795" data-tags="web new">
  <div class="item-title"><a href="https://zenn.dev/15/articles/1899635124a266" target="_blank" rel="noopener">デザインシステム・ガイドライン集 2026</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 286 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="254" data-hotness="709" data-tags="llm new">
  <div class="item-title"><a href="https://www.itmedia.co.jp/aiplus/article/2612/28/2000004409/" target="_blank" rel="noopener">年末年始にAIの勉強はいかが？　無料の資料・教材まとめ【2026年版】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 254 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="202" data-hotness="643" data-tags="web new">
  <div class="item-title"><a href="https://tensho.nokonoko1203.com/" target="_blank" rel="noopener">天翔｜ドラゴンに乗って日本全国を飛べるブラウザゲーム</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 202 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="108" data-hotness="474" data-tags="tools new">
  <div class="item-title"><a href="https://voluntas.ghost.io/jisaku-ime/" target="_blank" rel="noopener">自作 IME に切り替えた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 108 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="102" data-hotness="392" data-tags="tools new">
  <div class="item-title"><a href="https://blog.starley.co.jp/repair-after-merge" target="_blank" rel="noopener">レビューがボトルネックならマージ後に修復すればいいじゃない：自動バグ修正のPRを月2000本作らせてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 102 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="97" data-hotness="337" data-tags="web new">
  <div class="item-title"><a href="https://fabscene.com/new/make/jkcad-junior-high-3d-cad-single-html/" target="_blank" rel="noopener">中学校の教員が授業用3D CAD「JKCAD」を公開、HTMLファイルで動作 - FabScene（ファブシーン）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 97 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="90" data-hotness="280" data-tags="llm new">
  <div class="item-title"><a href="https://forest.watch.impress.co.jp/docs/serial/yajiuma/2168193.html" target="_blank" rel="noopener">あの老舗アプリがAIの力で復活！ 2026年、久しぶりに更新されたアプリを振り返る／15年ぶりの「チューチューマウス」、26年ぶりの「jcode.pl」など18本【やじうまの杜】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 90 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="333" data-hotness="882" data-tags="other new">
  <div class="item-title"><a href="https://www.watch.impress.co.jp/docs/series/nishida/2168417.html" target="_blank" rel="noopener">Museの人気爆発はなぜ起きた? 無料・かわいいだけではない強さ【西田宗千佳のイマトミライ】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 333 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="122" data-hotness="533" data-tags="career new">
  <div class="item-title"><a href="https://huyukiitoichi.hatenadiary.jp/entry/2026/12/28/064736" target="_blank" rel="noopener">「擬人化」はいかにわれわれの心をハックするのか？──『擬人化に惑わされるわけ』 - 基本読書</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 122 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="102" data-hotness="392" data-tags="llm new">
  <div class="item-title"><a href="https://pc.watch.impress.co.jp/docs/topic/feature/2167818.html" target="_blank" rel="noopener">【特集】 ATOKが間違えた文章も正しく変換。AI対応IMEが話題らしいので試してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 102 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="260" data-hotness="737" data-tags="llm">
  <div class="item-title"><a href="https://note.com/gaijineers/n/n8812444dfd43" target="_blank" rel="noopener">AI時代、若手エンジニアの未来は思っている以上に明るい｜gaijineers</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 260 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="92" data-hotness="307" data-tags="web new">
  <div class="item-title"><a href="https://www.techno-edge.net/article/2026/12/26/6177.html" target="_blank" rel="noopener">「もしこのゲームをパクったら？」人気ストリーマーが配信中にAIでインディゲームを複製。開発者の不安広がる | テクノエッジ TechnoEdge</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 92 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="349" data-hotness="911" data-tags="career">
  <div class="item-title"><a href="https://note.com/universax/n/n24a54bb0d268" target="_blank" rel="noopener">エンジニアという仕事を緩やかに消滅させ、「暇と退屈」を再獲得していくための個人と組織の覚書｜Yohei Kajiwara</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 349 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="288" data-hotness="821" data-tags="sec">
  <div class="item-title"><a href="https://migawari-iv.hatenablog.com/entry/2026/12/25/213021" target="_blank" rel="noopener">俺の飯のタネだったマルウェア解析の仕事はもうAIに奪われた気がする - 切られたしっぽ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 288 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="170" data-hotness="606" data-tags="infra">
  <div class="item-title"><a href="https://forest.watch.impress.co.jp/docs/news/2168153.html" target="_blank" rel="noopener">無料日本語IME「Exner日本語入力」がリリース、AIが直前の入力から文脈に沿った漢字を提案／かな漢字変換専用の自作AIモデルがCPUで高速動作、Windows/macOS/Linuxに対応</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 170 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="135" data-hotness="566" data-tags="biz">
  <div class="item-title"><a href="https://togetter.com/li/2789654" target="_blank" rel="noopener">客「ソースコードというのは何文字あるんですか？」エンジニア「20万字くらいですかね」客「うちのライター単価は0.5円文字なので、このシステムの適正価格は10万円ですね」</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 135 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="107" data-hotness="447" data-tags="llm">
  <div class="item-title"><a href="https://gihyo.jp/article/2026/12/human-and-ai-high-speed-coding" target="_blank" rel="noopener">僕もAIも高速なコードを書く | gihyo.jp</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 107 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="270" data-hotness="765" data-tags="llm">
  <div class="item-title"><a href="https://tubone-project24.xyz/2026/12/23/back-from-parental-leave-ai-coding/" target="_blank" rel="noopener">AIによってやる気をなくしてしまったエンジニアの生き残り戦略</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 270 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="225" data-hotness="675" data-tags="agent">
  <div class="item-title"><a href="https://techblog.whitehealthcare.co.jp/entry/2026/12/24/234802" target="_blank" rel="noopener">Claude Code のハーネスは、作り込んでも固執しない：自作から公式の Projects に寄せた話 - ホワイトヘルスケア - テックブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 225 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="103" data-hotness="419" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/IshitaTakeshi/items/a40f5fc35e5761c85942" target="_blank" rel="noopener">設計の重要性、むしろ高まっていませんか？ - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 103 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="438" data-hotness="951" data-tags="llm">
  <div class="item-title"><a href="https://note.com/ikora/n/n690011fc49a1" target="_blank" rel="noopener">さてエンジニアというものが吹っ飛んだわけだが｜だいち | GENSHI AI</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 438 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="115" data-hotness="504" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/Michinosuke/items/beec25c79b2183e32cb9" target="_blank" rel="noopener">技術者倫理のないバイブコーダー増えすぎじゃないですか？？ - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 115 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-26" data-count="159" data-hotness="461" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/twsnmp/items/65af2c578f4828eaedfe" target="_blank" rel="noopener">15分で社内ネットワーク構成図を自動生成する手順（「自動発見」とトポロジー探索を使いこなす） - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-26 &nbsp; 🔖 159 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-24" data-count="168" data-hotness="540" data-tags="llm">
  <div class="item-title"><a href="https://tech.iimon.co.jp/entry/2026/12/24" target="_blank" rel="noopener">約3年ぶりに職場復帰したら、AIがコードを書いていた〜AI時代のエンジニアの価値とは〜 - iimon TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-24 &nbsp; 🔖 168 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-23" data-count="227" data-hotness="633" data-tags="infra">
  <div class="item-title"><a href="https://blogs.networld.co.jp/entry/2026/12/22/162514" target="_blank" rel="noopener">インフラエンジニアのためのCloudflare入門 - ネットワールド らぼ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-23 &nbsp; 🔖 227 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-22" data-count="374" data-hotness="889" data-tags="career">
  <div class="item-title"><a href="https://kawasin73.hatenablog.com/entry/2026/12/22/073327" target="_blank" rel="noopener">2 年後自分の仕事はもうないかもしれない - kawasin73のブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-22 &nbsp; 🔖 374 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-21" data-count="263" data-hotness="717" data-tags="sec">
  <div class="item-title"><a href="https://developers.cyberagent.co.jp/blog/archives/68521/" target="_blank" rel="noopener">仕様を知る人がいない、10年以上続くサービスを AI とどう作り直したか | CyberAgent Developers Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-21 &nbsp; 🔖 263 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-19" data-count="339" data-hotness="808" data-tags="llm">
  <div class="item-title"><a href="https://nowokay.hatenablog.com/entry/2026/12/20/003534" target="_blank" rel="noopener">知識差で価値を出す仕事がAIにとって代わられ、経験や人間関係、思考力が重要になった結果、夜型やリモートが不利になってきている - きしだのHatena</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-19 &nbsp; 🔖 339 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-18" data-count="148" data-hotness="382" data-tags="llm">
  <div class="item-title"><a href="https://note.com/suthio/n/n0d5f1fd7ea09" target="_blank" rel="noopener">AI時代でも学び続ける｜すてぃお</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-18 &nbsp; 🔖 148 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-16" data-count="677" data-hotness="1000" data-tags="tools">
  <div class="item-title"><a href="https://type.jp/et/feature/32323/" target="_blank" rel="noopener">コードを1行も書かず、レビューもAIに任せる。Rubyの父・まつもとゆきひろが自らを開発ループから外した理由 - エンジニアtype | 転職type</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-16 &nbsp; 🔖 677 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-11" data-count="128" data-hotness="298" data-tags="agent">
  <div class="item-title"><a href="https://codezine.jp/article/detail/30600" target="_blank" rel="noopener">細かい手順を捨てたらAIは大胆になった　ISUCON2026優勝エージェントの生ログが見せた設計判断</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-11 &nbsp; 🔖 128 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="1867" data-hotness="1000" data-tags="llm new">
  <div class="item-title"><a href="https://twitter.com/centendwiz/status/2137249654743941211" target="_blank" rel="noopener">Anthropic is stealing researchers' work and banning their accounts?</a></div>
  <div class="item-title-ja">Anthropicが研究者の成果を盗み、アカウントをBANしているという話題</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 1867 &nbsp; 💬 544 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Anthropicが研究者の成果を不正に利用し、アカウントを停止しているという疑惑が持ち上がっている。AI企業に対する不信感が広がる中、ユーザーの間では競合モデルへの移行やオープンソースの活用を勧める動きが出ている。<br><b>HNでの反応</b> AnthropicやOpenAIへの批判的な意見が多く寄せられる一方で、単なる独自研究の重複や選択バイアスによる過剰反応ではないかという指摘もある。また、Claudeに依存しすぎていた開発環境を見直し、オープンソースモデルや他社サービスへ移行する動きが活発化している。<br><b>主なコメント</b><br>・「ClaudeやChatGPTのサブスクリプションを解約し、MistralやOpenRouter、Ollamaなどのオープンモデルを使い始めてエコシステムを支えよう。」<br>・「研究者の成果を盗んだという点は裏付けが乏しく、科学の世界では独立した同一の発想がよく起きるため、過剰な怒りの可能性もある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="1304" data-hotness="962" data-tags="other new">
  <div class="item-title"><a href="https://de-claude.net/" target="_blank" rel="noopener">Time to DeClaude</a></div>
  <div class="item-title-ja">Claudeからの移行を呼びかけるサイト「Time to DeClaude」</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 1304 &nbsp; 💬 288 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Claudeからの脱却を提唱するウェブサイトが公開された。しかし、LLMで一気に生成されたような過剰なテキストや冗長なデザイン、使い勝手の悪さが指摘され、サイト自体の品質について議論の的となっている。<br><b>HNでの反応</b> サイトのメッセージ性には一定の理解を示す声がある一方で、LLM生成特有の稚拙なUIや過剰なコンテンツ配置に対するツッコミが相次いだ。また、今回のAnthropicに対する反発の大きさは、多くの開発者が同社製モデルに過度に依存していた現状を浮き彫りにしているという意見が出ている。<br><b>主なコメント</b><br>・「言いたいことは分かるが、LLMで一気に作られた典型例で、情報量が多くてボタンや装飾が多すぎる。」<br>・「今回の爆発的な反発は、多くの人がAnthropicを唯一の選択肢として頼り切っていたことを示している。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="918" data-hotness="924" data-tags="other new">
  <div class="item-title"><a href="https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1" target="_blank" rel="noopener">US launches airstrikes on Cuba</a></div>
  <div class="item-title-ja">アメリカがキューバに対して空爆を実施</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 918 &nbsp; 💬 2040 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> アメリカ軍がキューバに対して軍事攻撃を行ったとするニュースが報じられている。世界的な平和の安定や国際規範の維持を巡り、各国の政治体制や今回の軍事行動の正当性について議論が巻き起こっている。<br><b>HNでの反応</b> 今回の軍事行動に対する批判的な意見が相次いでおり、国際法違反やこれまでの政権の外交政策に対する厳しい非難が寄せられている。また、キューバ国内の深刻なエネルギー危機や食糧事情に言及し、現地の実情を懸念するコメントも見られる。<br><b>主なコメント</b><br>・「現在の米政権は、世界中の平和を何十年にもわたって不安定にした帝国主義的で破壊的な勢力として歴史に名を残すだろう。」<br>・「キューバは2021年から深刻なエネルギー危機に直面しており、食料を冷蔵保存するだけでも苦労している。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="890" data-hotness="903" data-tags="other new">
  <div class="item-title"><a href="https://www.nytimes.com/live/2026/12/28/world/cuba-us-strikes-attack-military" target="_blank" rel="noopener">U.S. has launched military strike on Cuba</a></div>
  <div class="item-title-ja">アメリカがキューバに対して軍事攻撃を実施</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 890 &nbsp; 💬 36 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> ニューヨーク・タイムズが報じた、アメリカ軍によるキューバへの軍事攻撃に関するニュース。現地の状況や、コミュニティ内ではアーカイブリンクや関連する過去の議論への言及が共有されている。<br><b>HNでの反応</b> コメント欄では、現地のキューバ系移民の間での反応や、共産主義体制に対するそれぞれの視点が語られている。また、直接的な議論というよりも、関連するニュース記事のアーカイブや情報源の共有が中心となっている。<br><b>主なコメント</b><br>・「リトル・ハバナのキューバ系住民たちはこれを祝っている。共産主義がどれほど邪悪かを知りたければ、キューバ難民に話を聞くといい。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="813" data-hotness="878" data-tags="other new">
  <div class="item-title"><a href="https://www.historians.org/perspectives-article/how-writing-leads-to-thinking-february-2010/" target="_blank" rel="noopener">Writing Leads to Thinking</a></div>
  <div class="item-title-ja">書くことは考えることにつながる</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 813 &nbsp; 💬 190 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 文章を書く行為が、いかに自身の思考を深め、物事の理解度を明確にするかについて論じた記事。ファインマン・テクニックと同様に、人に説明しようとすることで自身の理解の浅さに気づくプロセスが解説されている。<br><b>HNでの反応</b> 文章を書くことが思考の整理や設計に不可欠であるという意見に多くの賛同が集まっている。特にプログラミングにおけるTDD（テスト駆動開発）のプロセスや、LLMの普及によって自分の頭で考える力が失われつつあることへの警鐘が鳴らされている。<br><b>主なコメント</b><br>・「書くことはファインマン・テクニックに似ており、人に説明することで自分の理解の浅さに気づかされる。」<br>・「コードを書くことにも同じメカニズムが当てはまる。LLMの登場によって、このデザインについて考えるプロセスが失われつつある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="733" data-hotness="854" data-tags="llm new">
  <div class="item-title"><a href="https://github.com/LayoutXML/Umber-Finch-check" target="_blank" rel="noopener">Check if Claude Desktop's hidden device check ran on your computer</a></div>
  <div class="item-title-ja">Claude Desktopの隠しデバイスチェックが実行されたか確認する方法</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 733 &nbsp; 💬 258 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Claude Desktopアプリがユーザーのパソコン上で隠しデバイスチェックを実行したかどうかを検証するためのスクリプトがGitHubで公開された。プライバシー侵害や予期せぬデータ収集の可能性について議論が行われている。<br><b>HNでの反応</b> プライバシーポリシーに記載のない形でのデータ収集や不正対策機能の動作について、違法性や透明性の欠如を批判する声がある。一方で、これは他のアプリでも一般的に行われている標準的な不正対策やテレメトリーと大差なく、過剰な反発であるという擁護の意見も出ている。<br><b>主なコメント</b><br>・「Claudeがデバイス上でコードを実行したかどうかを調べるために、こちらのスクリプトを実行してくれという構成には少し疑問を感じる。」<br>・「どのような意図であれ、プライバシーポリシーに明記されていない以上、これは違法である可能性が高い。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="646" data-hotness="828" data-tags="other new">
  <div class="item-title"><a href="https://github.com/fournarin/claymation" target="_blank" rel="noopener">Claymation with Three.js</a></div>
  <div class="item-title-ja">Three.jsを使ったクレイアニメーション</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 646 &nbsp; 💬 106 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Three.jsを利用してクレイアニメーション風の映像をプログラムで生成するプロジェクト。完璧で滑らかな動作や素材の質感の不足から独特の不気味さがある一方で、個人が手軽にストップモーション風の表現を楽しめる技術的試みとして注目を集めている。<br><b>HNでの反応</b> AIや自動生成ツールによって制作のハードルが下がり、労力をかけずに作られた作品は魂や人間味が感じられないという批判的な意見の一方で、個人の趣味や昔の自作PCでの試行錯誤を思い出すといった懐古的な声も上がっている。<br><b>主なコメント</b><br>・「AIにクレイアニメを作らせるのはクレイアニメの意味を台無しにしていると思う。」<br>・「きれいで動作もするが、手軽に作られた小さなオモチャのようで魂が欠けている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="644" data-hotness="808" data-tags="infra new">
  <div class="item-title"><a href="https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/" target="_blank" rel="noopener">Linux man-pages are no longer maintained due to lack of funding</a></div>
  <div class="item-title-ja">Linuxのman-pagesプロジェクトが資金不足でメンテナンス停止へ</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 644 &nbsp; 💬 318 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 資金不足を理由にLinuxの公式man-pagesのメンテナンスが継続困難になったという話題。技術ドキュメント作成の現場がAIの台頭やコスト削減の波に直面している現状や、オープンソースプロジェクトにおける持続可能性の課題について議論されている。<br><b>HNでの反応</b> 企業がドキュメントエンジニアの採用を減らす中、オープンソースもAIを活用して自動生成やメンテナンスを行うべきだという現実的な意見がある一方で、簡潔すぎるman-pagesの仕様やコミュニティによる解説の重要性を指摘する声もある。<br><b>主なコメント</b><br>・「ドキュメント作成の役割はAIによって最も深刻な打撃を受けた。」<br>・「コードからmanページを生成するツールを使えば数ドルで数時間以内に作成できるはずだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="525" data-hotness="778" data-tags="other new">
  <div class="item-title"><a href="https://www.openssh.org/releasenotes.html" target="_blank" rel="noopener">OpenSSH 10.7</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 525 &nbsp; 💬 143 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 多数のバグ修正やセキュリティ関連の改善が含まれたOpenSSHの新しいバージョンがリリースされた。古典的な暗号方式に対する懸念が高まる中、ポスト量子暗号への移行を迅速に進めるためのプロジェクトとしての初期対応が盛り込まれている。<br><b>HNでの反応</b> わずか2ヶ月足らずの間に異例の多さの変更やコミットが行われたことに対して、テストが十分に行われているのかという懸念や、古い暗号方式やレガシーな設定を完全に排除したモダンな代替ツールを求める声が寄せられている。<br><b>主なコメント</b><br>・「2.5ヶ月の間に過去の一年分を超える変更が行われており、本当にテストされたのか疑問だ。」<br>・「ポスト量子暗号への移行を迅速に進めるプロジェクトの初期対応となっている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="458" data-hotness="751" data-tags="sec new">
  <div class="item-title"><a href="https://lava.security/blog/ansible-galaxy-compromise" target="_blank" rel="noopener">Major breach of Ansible's official registry</a></div>
  <div class="item-title-ja">Ansible公式レジストリの大規模な侵害</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 458 &nbsp; 💬 103 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Ansibleの公式リポジトリにおいてセキュリティ侵害が発生したというインシデントの報告。AIの普及によって攻撃の手法や規模が次元を変えて進化している中で、オープンソースのパッケージ利用やセルフホスト環境におけるリスクについて議論が交わされている。<br><b>HNでの反応</b> 生成AIの登場によって従来の2次元的な境界防御が通用しなくなり、今後はより根本的なシステムの堅牢性が求められるという意見や、サードパーティ製パッケージへの依存リスクを改めて警告する声が多く挙がっている。<br><b>主なコメント</b><br>・「AIにより、従来の2次元的な防御を簡単に回避して3次元的に攻撃できるようになった。」<br>・「サードパーティ製パッケージに依存するたびに、ハイジャックされていないかのギャンブルをしている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="455" data-hotness="732" data-tags="other new">
  <div class="item-title"><a href="https://ivysly.com/blog/i-give-up-on-games" target="_blank" rel="noopener">I Give Up on Games</a></div>
  <div class="item-title-ja">ゲーム制作をやめることにした</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 455 &nbsp; 💬 433 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AIの普及によってゲーム制作やプログラミングの楽しみが失われてしまったという開発者の心境を綴ったブログ記事。かつては創造的な問題解決や動くものを作ったときの達成感が得られたものの、AIの存在がその喜びを奪ってしまったと語られている。<br><b>HNでの反応</b> AIを使うことで制作効率が上がったとしても人間の努力や試行錯誤の価値が薄れてしまうという共感の意見がある一方で、インディーゲーム開発のコストやプロトタイプ作成の敷居を下げるメリットもあるとして、AIの活用を肯定的に捉える意見も対立している。<br><b>主なコメント</b><br>・「AIによってかつてのクリエイティブな問題解決の喜びや魔法のような感覚が完全に消え去った。」<br>・「過去には小規模なプロトタイプを作るだけでも多額の費用と時間がかかっており、AIは全体としてプラスになり得る。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="424" data-hotness="708" data-tags="sec new">
  <div class="item-title"><a href="https://edison-land.github.io/fraude/?lang=en" target="_blank" rel="noopener">Fraude – Anthropic Wall of Shame</a></div>
  <div class="item-title-ja">不正行為 – Anthropicの恥の壁</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 424 &nbsp; 💬 87 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Anthropic社の姿勢や行動を批判する目的で作られた匿名の告発サイトがHacker Newsのトップに掲載された話題。AI開発企業が持つ倫理観や、人類の安全を守るという名目のもとで正当化される行動に対する強い反発と議論が巻き起こっている。<br><b>HNでの反応</b> 世界を救うという選民思想的な動機がモラルなき行動を正当化させているという厳しい批判がある一方で、なぜこのような個人サイトがHNのトップに掲載されるのかという疑問や、他の大手AIラボに対しても同様の基準で検証を行うべきだという意見が出ている。<br><b>主なコメント</b><br>・「自分たちだけが世界の安全を守れると信じていることが、あらゆる道徳的逸脱を正当化させている。」<br>・「他のAIラボに対しても同様の告発ボードを作り、客観的な評価を行うべきだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="398" data-hotness="686" data-tags="other new">
  <div class="item-title"><a href="https://www.sciencedaily.com/releases/2026/12/261220203223.htm" target="_blank" rel="noopener">Scientists found the missing nutrients bees need, boosting colonies up to 15x</a></div>
  <div class="item-title-ja">科学者たちがミツバチに必要な不足栄養素を発見し、コロニーを最大15倍に増加</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 398 &nbsp; 💬 123 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> ミツバチの生存に不可欠な栄養素を特定し、人工給餌によってコロニーの健康と繁殖力を大幅に高めることに成功したという研究の話題。自然の食源にはこれらの栄養素が含まれているものの、環境悪化などで不足しがちな野生や管理下の蜂群を救う希望として注目を集めている。<br><b>HNでの反応</b> 人工的な化学物質で環境を破壊しておきながら別の化学物質で救おうとする皮肉な現状に対する厳しい批判や、かつての農業研究の基本に立ち返ったような内容に驚く声が上がっている。また、これが野生のミツバチにも効果があるのかどうかを疑問視する意見や、人間の介入の是非について議論されている。<br><b>主なコメント</b><br>・「ネオニコチノイドでミツバチを破壊した後に治療用化学薬品を発明するなど、蜂の生死が人間の技術力に依存しているのは憂鬱だ。」<br>・「自然の食源にはすでにこれらの栄養素が含まれており、人工給餌に関する問題であるという指摘がある。」<br>・「野生のミツバチにもこのような方法が効果的なのか、あるいは管理されたハチミツバチのコロニーだけに限定されるのか気になる。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="384" data-hotness="665" data-tags="llm new">
  <div class="item-title"><a href="https://somebodygpt.com/" target="_blank" rel="noopener">SomebodyGPT – Humans Replace AI</a></div>
  <div class="item-title-ja">SomebodyGPT（人間がAIを置き換えるサービス）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 384 &nbsp; 💬 176 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AIの代わりに人間が質問に答えるという逆転の発想で作られたユー気なウェブサービスの話題。AIの模倣やスロップ（低品質なコンテンツ）に対するアイロニーとして、人間の不完全さや真正さに焦点を当てている。<br><b>HNでの反応</b> これが学習データを収集するための手段ではないかと疑う声や、真面目ではないユーザーからのくだらない回答が多いという指摘がある。一方で、自分の専門分野を登録して質問を受け取れたらさらに便利になるという前向きなアイデアも出ている。<br><b>主なコメント</b><br>・「AIの学習データを収集するための巧妙な手段ではないかと疑ってしまう。」<br>・「真面目ではない人々からの愚にも付かない回答ばかりで役に立たない。」<br>・「人間の不完全さと真正さに焦点を当てた、アイロニーに満ちたユーモアアプリだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="320" data-hotness="636" data-tags="llm new">
  <div class="item-title"><a href="https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer" target="_blank" rel="noopener">The Mind of a DeepSeek Engineer</a></div>
  <div class="item-title-ja">DeepSeekエンジニアの精神世界</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 320 &nbsp; 💬 178 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> DeepSeekのエンジニアが語るAI開発のペースに対する不安や、オープンモデルへの信念について綴られたエッセイの紹介。クローズドソース企業による技術的独占がディストピアを招く懸念や、技術が人々の生活の質を向上させるべきだという開発者の理念が語られている。<br><b>HNでの反応</b> オープンソースモデルがローカル環境で動くようになれば、中小コミュニティを破壊する巨大テック企業に対抗できるという期待の声が強い。また、西側のクローズドなAI企業が語る安全保障の議論よりも、DeepSeekのオープンで共有を重視する姿勢に好感を持つという意見が多く寄せられている。<br><b>主なコメント</b><br>・「オープンモデルが成功し、小規模なローカル環境で動くようになれば、巨大テック企業はやがて衰退するだろう。」<br>・「アンソロピックのエンジニアの傲慢な発言に比べ、このエッセイやDeepSeekのオープンな姿勢は非常に好感が持てる。」<br>・「中国語の原典にある黄金時代は錯覚であるという表現の方が、より現実の暗さを的確に表している。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="318" data-hotness="616" data-tags="other new">
  <div class="item-title"><a href="https://publicdomainreview.org/features/entering-the-public-domain/2027/" target="_blank" rel="noopener">What will enter the public domain in 2027?</a></div>
  <div class="item-title-ja">2027年にパブリックドメイン化するもの</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 318 &nbsp; 💬 98 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 著作権の保護期間が満了し、2027年にパブリックドメインとなる作品や文化財のリストについての話題。アガサ・クリスティの作品や有名なフォントであるFuturaなどが対象となり、各国での著作権保護期間の違いについて関心が集まっている。<br><b>HNでの反応</b> 著作権の保護期間が国によって異なるため、例えばイギリスでパブリックドメインになってもアメリカでは保護が続くといった複雑な問題について議論されている。また、多額の費用を支払うことで著作権を無限に延長できるような、現行の著作権制度に対する抜本的な見直しを求める意見も出ている。<br><b>主なコメント</b><br>・「アガサ・クリスティの作品がパブリックドメインになることで、すでに多くの新しい適応作品が計画されているはずだ。」<br>・「国ごとの保護期間の違いにより、ある国では自由に使えても他の国では著作権が存続するという混乱が生じている。」<br>・「一定期間経過後は指数関数的に高額な更新料を課すことで、著作権の無期限な延長を防ぐ仕組みが良いという提案がある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="287" data-hotness="591" data-tags="tools new">
  <div class="item-title"><a href="https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/" target="_blank" rel="noopener">A SpaceX Odyssey: Hacking the Starlink User Terminal</a></div>
  <div class="item-title-ja">スペースXのオデッセイ：Starlinkユーザー端末のハッキング</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 287 &nbsp; 💬 67 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 研究者たちがStarlinkのユーザー端末をハッキングし、脆弱性を突いた手法についての解説動画の紹介。報告を受けたスペースXが即座に対応し、その日のうちにパッチを適用した素早いセキュリティ対応が注目されている。<br><b>HNでの反応</b> 多くのIoT機器メーカーが脆弱性報告を数ヶ月間放置する中で、スペースXが同日のうちにデーモンを修正した対応の素早さが絶賛されている。一方で、なぜウクライナ側ではなくスペースXに報告したのかという疑問や、セキュリティに多大な労力を注ぎながらもカーネルの更新を怠っていた点に対するツッコミが入っている。<br><b>主なコメント</b><br>・「スペースXはその日のうちに修正し、報奨金を支払い、学生を本社に呼んでスタックを強化した。これは驚異的な対応だ。」<br>・「ほとんどのIoTルーターベンダーが数ヶ月間も対応しない中、同日中に修正を行ったチームの仕事ぶりは素晴らしい。」<br>・「セキュリティにこれほど力を入れている企業が、なぜカーネルをアップデートしていなかったのかは興味深い。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="280" data-hotness="570" data-tags="other new">
  <div class="item-title"><a href="https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban" target="_blank" rel="noopener">Geoffrey Hinton wants open weights banned</a></div>
  <div class="item-title-ja">ジェフリー・ヒントンがオープンウェイトモデルの禁止を要請</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 280 &nbsp; 💬 359 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AIの安全性に関する懸念から、ジェフリー・ヒントンがオープンウェイト（重み公開）モデルの規制や禁止を求めているというニュース。誰でも利用可能な強力なAIモデルがもたらす未知の危険性について議論が交わされている。<br><b>HNでの反応</b> AIの知性が危険であるならば、優秀な人間や本、果ては知性そのものを禁止すべきなのかという根本的な反論が出ている。また、生物兵器や核兵器の脅威と比較して、オープンウェイトの規制が本当にテロリストの暴走を防ぐ有効な手段になるのか、あるいは一部の巨大テック企業による独占を正当化するだけではないかという懐疑的な意見が多い。<br><b>主なコメント</b><br>・「知性が危険だという理由でオープンウェイトを禁止するなら、優秀な人間や書籍の所有までも禁止すべきという話になってしまう。」<br>・「生物兵器の危険性は理解できるが、図書館のカードを持つ決意のある人間なら制限がなくてもすでに作成可能ではないか。」<br>・「技術的災害を防ぐという名目で、ごく一部の米国企業だけにAIを独占させるのは核兵器の歴史から学んでいない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="274" data-hotness="550" data-tags="other new">
  <div class="item-title"><a href="https://www.wargamer.com/magic-the-gathering/dnd-unions-landslide-victory" target="_blank" rel="noopener">Magic the Gathering and D&amp;D staff have unionized</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 274 &nbsp; 💬 113 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="231" data-hotness="521" data-tags="sec new">
  <div class="item-title"><a href="https://it.arizona.edu/incident" target="_blank" rel="noopener">University of Arizona Systems Down After Cybersecurity Incident</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 231 &nbsp; 💬 26 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="222" data-hotness="500" data-tags="other new">
  <div class="item-title"><a href="https://www.qbasically.com/" target="_blank" rel="noopener">QBasically</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 222 &nbsp; 💬 90 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="221" data-hotness="480" data-tags="other new">
  <div class="item-title"><a href="https://www.nethack.org/common/index.html" target="_blank" rel="noopener">NetHack 5.0.1</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 221 &nbsp; 💬 66 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="200" data-hotness="456" data-tags="agent new">
  <div class="item-title"><a href="https://fastapi.tiangolo.com/tutorial/mcp/" target="_blank" rel="noopener">FastAPI now supports MCP (powered by FastMCP)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 200 &nbsp; 💬 45 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="192" data-hotness="434" data-tags="other new">
  <div class="item-title"><a href="https://www.andyrdt.com/posts/joining-thinking-machines" target="_blank" rel="noopener">Joining Thinking Machines</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 192 &nbsp; 💬 76 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="182" data-hotness="412" data-tags="llm new">
  <div class="item-title"><a href="https://alexandershov.github.io/playing-chess-with-astra-and-fable/" target="_blank" rel="noopener">Playing chess with Astra and Fable</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 182 &nbsp; 💬 91 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="175" data-hotness="391" data-tags="other new">
  <div class="item-title"><a href="https://blog.hboeck.de/archives/911-Insecure-RSA-Keys-in-Chinas-Passport-issuing-certificates.html" target="_blank" rel="noopener">Insecure RSA Keys in China's Passport-Issuing Certificates</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 175 &nbsp; 💬 23 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="159" data-hotness="366" data-tags="web new">
  <div class="item-title"><a href="https://epbarger.github.io/electronics/2026/08/25/game-boy-fm-radio-cartridge.html" target="_blank" rel="noopener">FM Radio Cartridge for Game Boy</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 159 &nbsp; 💬 24 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="157" data-hotness="346" data-tags="other new">
  <div class="item-title"><a href="https://www.petervijeh.com/projects/cuba-strike" target="_blank" rel="noopener">New Polymarket accounts tripled to 32.5% of YES buyers before the Cuba strike</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 157 &nbsp; 💬 75 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="150" data-hotness="324" data-tags="sec new">
  <div class="item-title"><a href="https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/" target="_blank" rel="noopener">Mistral AI discloses breach, asks users to rotate credentials</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 150 &nbsp; 💬 24 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="127" data-hotness="296" data-tags="other new">
  <div class="item-title"><a href="https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0014875" target="_blank" rel="noopener">Mosquito biting preferences at a large music festival</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 127 &nbsp; 💬 72 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="121" data-hotness="274" data-tags="other new">
  <div class="item-title"><a href="https://www.stratosphereips.org/blog/2026/12/26/hunting-for-the-worm" target="_blank" rel="noopener">The recovery of the Morris Worm's original source code, after 38 years</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 121 &nbsp; 💬 24 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-28" data-count="116" data-hotness="253" data-tags="other new">
  <div class="item-title"><a href="https://lamaterial.com/p/x2-six-flags-investigation" target="_blank" rel="noopener">Regulators blamed brain injuries related to Six Flags' roller coaster on riders</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-28 &nbsp; 🔥 116 &nbsp; 💬 32 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-28" data-count="0" data-hotness="0" data-tags="career new">
  <div class="item-title"><a href="https://speakerdeck.com/ponponmikankan/20261225-kaigai-toudan-ni-charenji-shi-te-miyou" target="_blank" rel="noopener">20261225_海外登壇にチャレンジしてみよう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-28 &nbsp; @ponponmikan &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-26" data-count="0" data-hotness="0" data-tags="career">
  <div class="item-title"><a href="https://speakerdeck.com/kakumaeda/pmconf2026-ai-evals" target="_blank" rel="noopener">そのAIの出力、 誰がどうやって「良い」 決めるのか〜PM主導のAIプロダクトの評価(Al Evals) の話〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-26 &nbsp; @Kaku Maeda &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-26" data-count="0" data-hotness="0" data-tags="llm">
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

<!-- build-id: 20261229115701 -->

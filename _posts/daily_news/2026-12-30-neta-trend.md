---
layout: post
title: "2026-12-30 : ニュース"
date: 2026-12-30 11:55:00 +0900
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
<div class="item" data-source="zenn" data-date="2026-12-29" data-count="39" data-hotness="570" data-tags="ml new">
  <div class="item-title"><a href="https://zenn.dev/genf740/articles/ef51af57052140" target="_blank" rel="noopener">FFT のアルゴリズムを数学的に改善した話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-29 &nbsp; ❤️ 39 &nbsp; @gen740 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-29" data-count="36" data-hotness="515" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/izm/articles/c3be71d879f65e" target="_blank" rel="noopener">生成AIが発展した現在に5年前の自分がタイムスリップしたときに教えたいこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-29 &nbsp; ❤️ 36 &nbsp; @izm &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-29" data-count="28" data-hotness="436" data-tags="infra new">
  <div class="item-title"><a href="https://zenn.dev/kotosearch/articles/57131cd72a43f8" target="_blank" rel="noopener">今度こそクラウド環境に移行しよう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-29 &nbsp; ❤️ 28 &nbsp; @にっしー &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-28" data-count="27" data-hotness="396" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/matsunaopen/articles/ai-agent-task-management" target="_blank" rel="noopener">AI駆動開発を行うためのタスク管理方針</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-28 &nbsp; ❤️ 27 &nbsp; @MatsuNaoPen &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-28" data-count="23" data-hotness="287" data-tags="ml new">
  <div class="item-title"><a href="https://zenn.dev/dmmdata/articles/854ae68ba526d9" target="_blank" rel="noopener">検索レコメンドの事業貢献をどうやって実感してもらうか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-28 &nbsp; ❤️ 23 &nbsp; @issei2029 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-27" data-count="77" data-hotness="804" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/kariya_mitsuru/articles/7c3e9a51d0b264" target="_blank" rel="noopener">ping はもう setuid されていないし、raw socket も使ってない</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-27 &nbsp; ❤️ 77 &nbsp; @かりやみつる &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-27" data-count="44" data-hotness="603" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/ncdc/articles/ba2ef5c7d6edbf" target="_blank" rel="noopener">パスキーだから安全だとは思うなよ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-27 &nbsp; ❤️ 44 &nbsp; @いばらき &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-26" data-count="208" data-hotness="1000" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/karamage/articles/0ef44d8437e7b7" target="_blank" rel="noopener">さよならローカルCLI、Claude Projectsへようこそ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-26 &nbsp; ❤️ 208 &nbsp; @karamage &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-26" data-count="57" data-hotness="720" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/ito/articles/a1631a5b666a67" target="_blank" rel="noopener">ダークファクトリーを作るためのメンタルモデルと実装例</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-26 &nbsp; ❤️ 57 &nbsp; @ito &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="186" data-hotness="979" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/ubie_dev/articles/42b611fb439c4b" target="_blank" rel="noopener">なぜ「全部E2Eにする」という考えにこれほど心を躍らされているのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 186 &nbsp; @tsuemura &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="118" data-hotness="909" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/appleworld/articles/53a1b755ef810c" target="_blank" rel="noopener">デザイナーとエンジニアは筋トレをしなさい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 118 &nbsp; @りん &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="92" data-hotness="854" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/gixo/articles/ai-digital-design-system" target="_blank" rel="noopener">デジタル庁デザインシステムを Claude に渡したら、色を名前で話せるようになった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 92 &nbsp; @Kazuya Hirao &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="84" data-hotness="835" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/knowledgework/articles/5ac6eb1e8ad4b2" target="_blank" rel="noopener">AI 時代のソフトウェアエンジニアの生き方と学び方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 84 &nbsp; @mayah &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="79" data-hotness="818" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/mixi/articles/3f3206091ff47f" target="_blank" rel="noopener">モンスト DB の Aurora 移行奮闘記</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 79 &nbsp; @kash &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="66" data-hotness="756" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/2026-ci-improvement" target="_blank" rel="noopener">CI/CD をコツコツ改善したら、半分の時間になった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 66 &nbsp; @necocoa &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="57" data-hotness="720" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/claude-projects-intro" target="_blank" rel="noopener">Claude Projectがアップデートされたので、改めて入門してみた：概要と使い方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 57 &nbsp; @スナガク &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="46" data-hotness="631" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/deepgroove_blog/articles/89eb867105ef99" target="_blank" rel="noopener">AI時代のエンジニアのキャリアを考える: 計算をやめた人間は、何をするようになったか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 46 &nbsp; @DeepGroove山本 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="32" data-hotness="470" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/hacobell_dev/articles/3f6717aeae29e3" target="_blank" rel="noopener">AIで作業量の差がつかなくなった今、エンジニアに何を期待するか - 開発部のグレード定義を作り直した話 -</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 32 &nbsp; @zenpachi &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="28" data-hotness="436" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/mattn/articles/162d0bfd272384" target="_blank" rel="noopener">Go 1.28 で答えが変わる、小さな変更の詰め合わせ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 28 &nbsp; @mattn &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="23" data-hotness="287" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/82a7572741c218" target="_blank" rel="noopener">マネージャーからプレイヤーに転生した僕が、2027 年に向けて押さえておきたい Google Cloud の 4 つの技術領域</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 23 &nbsp; @Yasushi Takata &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-25" data-count="23" data-hotness="287" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/dalab/articles/e028fa15c2f10c" target="_blank" rel="noopener">2026年に参加した9つのコンペから考えたAIとの付き合い方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-25 &nbsp; ❤️ 23 &nbsp; @Jumpei Morioka &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="130" data-hotness="941" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/2a126f37f30b4a" target="_blank" rel="noopener">暗黙知をAIで言語化する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 130 &nbsp; @ukita &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="105" data-hotness="888" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/nuits_jp/articles/2026-12-24-why-avoid-shohon" target="_blank" rel="noopener">なぜ正本という表現は好ましくないか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 105 &nbsp; @Atsushi Nakamura &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="96" data-hotness="869" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/route06/articles/ada3490bde22a4" target="_blank" rel="noopener">2026年末、AI コーディング環境の現在地</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 96 &nbsp; @ザザ &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="51" data-hotness="663" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/genda_jp/articles/fbf3d38427d8cc" target="_blank" rel="noopener">社内でローカルLLMを構築して使ってみた話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 51 &nbsp; @kenshiro &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="39" data-hotness="570" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/sompojapan_dx/articles/c09a4b996cc856" target="_blank" rel="noopener">AI駆動開発でエンジニアは仕様・実装・テストを垂直統合する：品質とスピードを両立させる開発体制</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 39 &nbsp; @yasuo.anahara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="27" data-hotness="396" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/sisiodos/articles/25b075a80f269f" target="_blank" rel="noopener">コーディングエージェントとライブラリの進化</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 27 &nbsp; @sisiodos &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="26" data-hotness="357" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/gonsee/articles/28b252377563f5" target="_blank" rel="noopener">チームビルディングとしての雑談のすすめ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 26 &nbsp; @gonsee &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="24" data-hotness="302" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/antigravity-rsi-3tier-memory-gc" target="_blank" rel="noopener">AGENTS.md 肥大化を防ぐ: Google Antigravity × Google Cloud で組むチーム向け自己改善設計</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 24 &nbsp; @ファイサル ハディプトラ &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="23" data-hotness="287" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/k1ch/articles/muse-life-2026" target="_blank" rel="noopener">私はMuseと生きていく</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 23 &nbsp; @ぼいど &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="69" data-hotness="771" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/progate/articles/when-to-use-wasm" target="_blank" rel="noopener">その処理 wasm で書く？ JS で書く？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 69 &nbsp; @Godai Hori &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="60" data-hotness="736" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/yusuga/articles/macos-self-hosted-runner-user" target="_blank" rel="noopener">普段使っている Mac に CI 用のユーザを作り、裏で GitHub Actions の self-hosted runner を動かす</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 60 &nbsp; @yusuga &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="55" data-hotness="693" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/ddee2b440b5eff" target="_blank" rel="noopener">Google Cloud の FDE について紹介</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 55 &nbsp; @Issei Nakamura &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="54" data-hotness="680" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/socialplus/articles/a06277d632f76d" target="_blank" rel="noopener">フロントエンドテストを速くしたいならVitestの設定を見直そう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 54 &nbsp; @takubii &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="44" data-hotness="603" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/ymg_aq/articles/dd26b9afa43de4" target="_blank" rel="noopener">将棋で「双方負け」になる局面があることをLean 4で証明する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 44 &nbsp; @ymg_aq &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="33" data-hotness="484" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/mediba/articles/0bf19a4a4ec843" target="_blank" rel="noopener">AI時代のテスト戦略：Playwright × Claude Code で E2E を厚めに整備する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 33 &nbsp; @ki &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="27" data-hotness="396" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/knowledgework/articles/0cca970794f91c" target="_blank" rel="noopener">git worktree friendly なローカル開発環境を構築した話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 27 &nbsp; @aita &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="26" data-hotness="357" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/xtm_blog/articles/design-system-2026-retrospective" target="_blank" rel="noopener">AIがルールを守るデザインシステムへ 〜2026年にやってよかったこと〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 26 &nbsp; @mame &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="25" data-hotness="317" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/morinokami/articles/hono-as-a-building-block-for-metaframeworks" target="_blank" rel="noopener">メタフレームワークと Hono</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 25 &nbsp; @Shinya Fujino &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="23" data-hotness="287" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/edash_tech_blog/articles/pulasqaaa-006" target="_blank" rel="noopener">【Testing of AI】テスト設計エージェントが同じミスを繰り返さないよう、フィードバックループを作ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 23 &nbsp; @pulasQ &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="126" data-hotness="926" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/iototaku/articles/deb065a8ddb58a" target="_blank" rel="noopener">さようならRails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 126 &nbsp; @iototaku &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="70" data-hotness="784" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/0795f69b112afd" target="_blank" rel="noopener">越境が大事っぽいけどむずい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 70 &nbsp; @kim_lvgs &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="49" data-hotness="648" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/62811e649f3912" target="_blank" rel="noopener">PdMのロールを担いたいエンジニアがやるべきこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 49 &nbsp; @sukechannnn &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="46" data-hotness="631" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/dmmdata/articles/6d5f2751d78780" target="_blank" rel="noopener">データアナリストがAIを使って分析している所感（2026年12月バージョン）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 46 &nbsp; @hanata &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="39" data-hotness="570" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/zozotech/articles/015c191f0ae8b8" target="_blank" rel="noopener">型チェック・Lint・整形をRust製に替えたら、検査時間が6分から1分半になった話（tsrs・Oxlint・Oxfmt）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 39 &nbsp; @さっと &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="38" data-hotness="531" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/0b31c3cfee8d0c" target="_blank" rel="noopener">もはや戸籍以外全部漏れてそうなので、話題の「treg.to」で自分のXとGmailを掘ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 38 &nbsp; @めい &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="36" data-hotness="515" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/sdb_blog/articles/ai-politeness-persona" target="_blank" rel="noopener">AIには「失礼に頼んだほうがいい説」「専門家だと名乗らせた方がいい説」今のClaudeで確かめてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 36 &nbsp; @yazaki0211 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="31" data-hotness="455" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/softbank/articles/8444a998cae1b3" target="_blank" rel="noopener">Gemini agent を使って迷惑メールを分析・レポート化を自動化してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 31 &nbsp; @K.Nakamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="28" data-hotness="436" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/kubell/articles/af4c83ade8dc0a" target="_blank" rel="noopener">Chatworkのタイムラインを全面刷新しました - 6.5万行をノールックマージするための仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 28 &nbsp; @kentaro ishida &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="26" data-hotness="357" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/mossan06/articles/mossann-blog-motivate" target="_blank" rel="noopener">技術ブログを「書いてみようかな」と思うために、私が意識していること</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 26 &nbsp; @もっさん &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-30" data-count="14" data-hotness="652" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/minorun365/items/3086a0256dd118caade6" target="_blank" rel="noopener">【年末総括】AIエージェント創成期をふりかえろう！ 2023〜2026年のハイライトまとめ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-30 &nbsp; 👍 14 &nbsp; @minorun365 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="18" data-hotness="723" data-tags="sec new">
  <div class="item-title"><a href="https://qiita.com/Pigeon_gate/items/c218c0519eb43f977769" target="_blank" rel="noopener">認証と認可の違いを、WHEREの書き忘れから学ぶ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 18 &nbsp; @Pigeon_gate &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="18" data-hotness="723" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/Pigeon_gate/items/fa0b83f2c96edb68631a" target="_blank" rel="noopener">自作SNSをCloudflareにデプロイして分かった、AWSとの違いと公開前に塞ぐべき穴</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 18 &nbsp; @Pigeon_gate &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="7" data-hotness="533" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/sigma_devsecops/items/533a27b13e9d7f2c0887" target="_blank" rel="noopener">【制約と誓約】強い制約を課してHaskellが得た「遅延評価」の正体とは？ 〜遅延評価の光と闇に迫る〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 7 &nbsp; @sigma_devsecops &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="6" data-hotness="505" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/193335e7d64794e5cd37" target="_blank" rel="noopener">引き継いだ古いサーバーの現状を読み取り専用で棚卸しするPythonスクリプト</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 6 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="5" data-hotness="439" data-tags="sec new">
  <div class="item-title"><a href="https://qiita.com/tamura__246/items/f0e37b10af792e152b13" target="_blank" rel="noopener">「えっ？正規表現でメール検証...CPU暴走するかも...」脆弱性を攻撃してみよう！ - ReDoS攻撃編</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 5 &nbsp; @tamura__246 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="5" data-hotness="439" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/kanautech/items/5b367dc1972a4fc8cfbd" target="_blank" rel="noopener">Claude Codeのhookでデプロイを「許可・確認・停止」に分ける。hookが無いと素通りする失敗も試した</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 5 &nbsp; @kanautech &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="5" data-hotness="439" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/Suisei498/items/28af2886aa0310d3645f" target="_blank" rel="noopener">Claude Code から Codex CLI を呼んで、ChatGPT を2人目の目にした — 深く考えさせるほど誤検出が増えた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 5 &nbsp; @Suisei498 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/ckw-1227/items/6e5e70291d03b4b2320d" target="_blank" rel="noopener">Google Cloudのアラート通知のリンクを踏んでもエラーログが出てこない原因と対策</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @ckw-1227 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/kihaya-tech/items/f4914b14ffe77c65fce4" target="_blank" rel="noopener">【C言語】なぜ君は初期化していないのに動くのか 〜自作strdupをgdbで追う〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @kihaya-tech &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/joinclass/items/0fe13a7c18e3794ab3fb" target="_blank" rel="noopener">async フックを exit code 2 で Claude に知らせる — バックグラウンド検査の失敗を見逃さない書き方とテスト</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @joinclass &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/jksoft/items/511fe769f39e963f9288" target="_blank" rel="noopener">2025年は1本だったQiitaの記事が、2026年は42本になった。AIをアドバイザーにして書いた1年を振り返る</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @jksoft &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/jksoft/items/c021341235336c5d8aec" target="_blank" rel="noopener">録音さえあれば、文字起こしと概要はAIエージェントに任せられる。だからM5Stackに録音ボタンを付けた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @jksoft &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="ml new">
  <div class="item-title"><a href="https://qiita.com/taka_yayoi/items/8233e297bc68f77c8947" target="_blank" rel="noopener">小学校の卒業文集に「一流コンピューター会社に入る」と書いた私が、Databricks で働いている</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @taka_yayoi &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/moyomoyomoyo/items/b69d29207b13c49df013" target="_blank" rel="noopener">AIに任せたら逆に開発が苦しくなったので、伴走してもらうことにした</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @moyomoyomoyo &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/ryu0947/items/30ee47a89346e3f3f5f9" target="_blank" rel="noopener">【npm】個人的によく使うnpmコマンドの意味を理解する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @ryu0947 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/J-T_ky2g/items/caecc75867aa2466d8d6" target="_blank" rel="noopener">TypeScriptでClassにstaticメソッドを生やそうとすると「宣言が必要です」エラー</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @J-T_ky2g &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="3" data-hotness="301" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/nagi-0106/items/fb3e0b1a00cdf2e976e2" target="_blank" rel="noopener">【TypeScript】「型 'number' の式でインデックスを付けることができない」エラーの原因と解決法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 3 &nbsp; @nagi-0106 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-29" data-count="2" data-hotness="80" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/tanabata-kitajima/items/2956c242af55169dafe4" target="_blank" rel="noopener">事実台帳と原稿のひも付けをPythonで検査する。仕込んだ誤り14件のうち、6件は素通りした</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-29 &nbsp; 👍 2 &nbsp; @tanabata-kitajima &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="46" data-hotness="844" data-tags="web">
  <div class="item-title"><a href="https://qiita.com/poruruba/items/8c5c90881d557707a49f" target="_blank" rel="noopener">実在の日本の町を車で走れるブラウザゲームをClaude Codeと会話しながら改造した</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 46 &nbsp; @poruruba &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="12" data-hotness="623" data-tags="agent">
  <div class="item-title"><a href="https://qiita.com/Takashi_Masumori/items/b77b584b6494fa056356" target="_blank" rel="noopener">SharePoint の Copilot で複数リストをまたいだダッシュボードが作れるか試してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 12 &nbsp; @Takashi_Masumori &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="10" data-hotness="593" data-tags="sec">
  <div class="item-title"><a href="https://qiita.com/kakunin_san/items/c71e1745bba7a0e6c52c" target="_blank" rel="noopener">2026年セキュリティ総括：ゼロデイより怖かった「平時の棚卸し不足」6選と、年末を支えた現場への労い</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 10 &nbsp; @kakunin_san &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="6" data-hotness="505" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/naoyukiyamax/items/e963bed1ed0e4e04b0fc" target="_blank" rel="noopener">レビューしてくれる人がいない現場で、AIが書いたものをどう検収するか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 6 &nbsp; @naoyukiyamax &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="6" data-hotness="505" data-tags="agent">
  <div class="item-title"><a href="https://qiita.com/gataca27/items/7cb830ba736ed18b36c5" target="_blank" rel="noopener">Claude CodeのスキルをAI自身に改善させる仕組み：指摘を記録し、再現ケースで確かめ、採用は人が決める</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 6 &nbsp; @gataca27 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="5" data-hotness="439" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/Tadataka_Takahashi/items/eb0d4f25235719acc8c9" target="_blank" rel="noopener">【ざっくり理解】Antigravityの/swarmは何がうれしいのか ― サブエージェントとの違いから読み解く</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 5 &nbsp; @Tadataka_Takahashi &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-28" data-count="3" data-hotness="301" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/turkey_jp/items/714881d63158e043a9df" target="_blank" rel="noopener">なぜ有機合成の現場は分子以外もグラフで考えるべきか：6領域のグラフ型定義と階層接続</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-28 &nbsp; 👍 3 &nbsp; @turkey_jp &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="243" data-hotness="1000" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/yangon/items/5dee7bc92749e8f714a1" target="_blank" rel="noopener">みんな何かを作っているけど、誰も何も使っていない【個人開発】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 243 &nbsp; @yangon &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="53" data-hotness="872" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/jnchito/items/edf1fb6f687d9326f448" target="_blank" rel="noopener">「人が書きました」っていいよね</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 53 &nbsp; @jnchito &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="21" data-hotness="770" data-tags="web">
  <div class="item-title"><a href="https://qiita.com/ymrl/items/3e5eb0da55a3dfa0cc89" target="_blank" rel="noopener">装飾画像のaltは空（alt=&quot;&quot;）なんじゃなかったの？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 21 &nbsp; @ymrl &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-27" data-count="8" data-hotness="560" data-tags="other">
  <div class="item-title"><a href="https://qiita.com/bisketoriba/items/732b2203943f3b92fc32" target="_blank" rel="noopener">データ指向アプリケーションデザインを読んでみた！</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-27 &nbsp; 👍 8 &nbsp; @bisketoriba &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-26" data-count="15" data-hotness="674" data-tags="ml">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/d694dc46dd5c38ec6961" target="_blank" rel="noopener">列名バラバラのExcelをpandasで統合し、重複集計と再処理を防ぐ実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-26 &nbsp; 👍 15 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="4" data-hotness="353" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/admin2026/items/d3cd9a6397527d0dae7b" target="_blank" rel="noopener">Opus5.6で自分の人体モデル作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 4 &nbsp; @admin2026 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="4" data-hotness="353" data-tags="other">
  <div class="item-title"><a href="https://qiita.com/xxyc/items/e06847a8dc5c3b935ced" target="_blank" rel="noopener">FDEの実践を製造業向けにまとめた本を出版しました</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 4 &nbsp; @xxyc &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="20" data-hotness="749" data-tags="other">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/377c074103e6ca2b24d7" target="_blank" rel="noopener">工程ステータスの誤更新を防ぐ：遷移表・ロール・楽観ロックを少ない行数で実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 20 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="217" data-hotness="817" data-tags="llm new">
  <div class="item-title"><a href="https://www.itmedia.co.jp/news/article/2612/29/2000004472/" target="_blank" rel="noopener">「Claude」アプリに未公表の端末情報収集モジュール　Anthropicが削除・経緯説明</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 217 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="162" data-hotness="716" data-tags="llm new">
  <div class="item-title"><a href="https://nyaruru.hatenablog.com/entry/2026/12/28/181923" target="_blank" rel="noopener">自分専用 IME は良いぞという話 - NyaRuRuが地球にいたころ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 162 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="137" data-hotness="651" data-tags="sec new">
  <div class="item-title"><a href="https://www.nikkei.com/article/DGXZQOGN293JW0Z21C26A2000000/" target="_blank" rel="noopener">Google、AI「ジェミニ」のコードがサイバー攻撃で流出　FBIは捜査 - 日本経済新聞</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 137 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="128" data-hotness="592" data-tags="other new">
  <div class="item-title"><a href="https://minnano-best-buy-2026.yusuke.run/" target="_blank" rel="noopener">みんなの買ってよかったもの 2026</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 128 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="102" data-hotness="523" data-tags="other new">
  <div class="item-title"><a href="https://internet.watch.impress.co.jp/docs/special/2165645.html" target="_blank" rel="noopener">インターネット激動の30年・300の出来事【全リスト】　創刊30周年「INTERNET Watch」が見た1996-2025 バックナンバーで振り返る</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 102 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="95" data-hotness="491" data-tags="career new">
  <div class="item-title"><a href="https://sizu.me/chihiroxx/posts/798dnhadk4fb" target="_blank" rel="noopener">転職をしました｜chihiroxx</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 95 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="88" data-hotness="404" data-tags="biz new">
  <div class="item-title"><a href="https://www.itmedia.co.jp/pcuser/articles/2612/29/news027.html" target="_blank" rel="noopener">「20万円以下でゲーミングPC」は過去の話――価格に翻弄された自作PC市場の1年</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 88 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-29" data-count="76" data-hotness="340" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/tenkei/articles/f38419c42e18ab" target="_blank" rel="noopener">AI前提の開発が辛すぎるので、生き残るために色々と工夫した2026年</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-29 &nbsp; 🔖 76 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="267" data-hotness="885" data-tags="llm new">
  <div class="item-title"><a href="https://note.com/filostratt/n/n18f17ed2c781" target="_blank" rel="noopener">【人生の恥】2026年末、シェイクスピアがチャーハンを作る謎の動画で爆泣きした｜夢と幸福</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 267 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-28" data-count="164" data-hotness="745" data-tags="tools">
  <div class="item-title"><a href="https://voluntas.ghost.io/jisaku-ime/" target="_blank" rel="noopener">自作 IME に切り替えた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-28 &nbsp; 🔖 164 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-27" data-count="74" data-hotness="311" data-tags="tools new">
  <div class="item-title"><a href="https://ik-fib.com/posts/dev-env-2026/" target="_blank" rel="noopener">2026年末のマシン・開発環境まとめ | ik-fib's page</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-27 &nbsp; 🔖 74 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="265" data-hotness="858" data-tags="llm">
  <div class="item-title"><a href="https://note.com/gaijineers/n/n8812444dfd43" target="_blank" rel="noopener">AI時代、若手エンジニアの未来は思っている以上に明るい｜gaijineers</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 265 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="149" data-hotness="684" data-tags="agent new">
  <div class="item-title"><a href="https://blog.lai.so/pstack/" target="_blank" rel="noopener">pstackを導入するとClaude Codeのワークフローはどう変わるのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 149 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-26" data-count="92" data-hotness="461" data-tags="web">
  <div class="item-title"><a href="https://www.techno-edge.net/article/2026/12/26/6177.html" target="_blank" rel="noopener">「もしこのゲームをパクったら？」人気ストリーマーが配信中にAIでインディゲームを複製。開発者の不安広がる | テクノエッジ TechnoEdge</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-26 &nbsp; 🔖 92 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="350" data-hotness="958" data-tags="career">
  <div class="item-title"><a href="https://note.com/universax/n/n24a54bb0d268" target="_blank" rel="noopener">エンジニアという仕事を緩やかに消滅させ、「暇と退屈」を再獲得していくための個人と組織の覚書｜Yohei Kajiwara</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 350 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="289" data-hotness="918" data-tags="sec">
  <div class="item-title"><a href="https://migawari-iv.hatenablog.com/entry/2026/12/25/213021" target="_blank" rel="noopener">俺の飯のタネだったマルウェア解析の仕事はもうAIに奪われた気がする - 切られたしっぽ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 289 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="171" data-hotness="775" data-tags="infra">
  <div class="item-title"><a href="https://forest.watch.impress.co.jp/docs/news/2168153.html" target="_blank" rel="noopener">無料日本語IME「Exner日本語入力」がリリース、AIが直前の入力から文脈に沿った漢字を提案／かな漢字変換専用の自作AIモデルがCPUで高速動作、Windows/macOS/Linuxに対応</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 171 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="136" data-hotness="623" data-tags="biz">
  <div class="item-title"><a href="https://togetter.com/li/2789654" target="_blank" rel="noopener">客「ソースコードというのは何文字あるんですか？」エンジニア「20万字くらいですかね」客「うちのライター単価は0.5円文字なので、このシステムの適正価格は10万円ですね」</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 136 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="107" data-hotness="553" data-tags="llm">
  <div class="item-title"><a href="https://gihyo.jp/article/2026/12/human-and-ai-high-speed-coding" target="_blank" rel="noopener">僕もAIも高速なコードを書く | gihyo.jp</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 107 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-25" data-count="73" data-hotness="283" data-tags="tools new">
  <div class="item-title"><a href="https://developers.freee.co.jp/entry/freee-qa-advent-calendar2026-day25" target="_blank" rel="noopener">テストが上手な開発組織をつくるQAエンジニアへ - freee Developers Hub</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-25 &nbsp; 🔖 73 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="89" data-hotness="432" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/aircloset/articles/4456f7ea0a979e" target="_blank" rel="noopener">AIで実装が速くなるほど、確認が詰まる ── AI前提の開発環境にTiDBを選んだ理由</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 89 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="78" data-hotness="369" data-tags="tools new">
  <div class="item-title"><a href="https://kaminashi-developer.hatenablog.jp/entry/2026/12/25/cli-design-for-ai-agents" target="_blank" rel="noopener">AI エージェントにも使われる前提で運用 CLI を設計する - カミナシ エンジニアブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 78 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="440" data-hotness="1000" data-tags="llm">
  <div class="item-title"><a href="https://note.com/ikora/n/n690011fc49a1" target="_blank" rel="noopener">さてエンジニアというものが吹っ飛んだわけだが｜だいち | GENSHI AI</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 440 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-28" data-count="266" data-hotness="797" data-tags="llm">
  <div class="item-title"><a href="https://www.itmedia.co.jp/aiplus/article/2612/28/2000004409/" target="_blank" rel="noopener">年末年始にAIの勉強はいかが？　無料の資料・教材まとめ【2026年版】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-28 &nbsp; 🔖 266 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-26" data-count="160" data-hotness="523" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/twsnmp/items/65af2c578f4828eaedfe" target="_blank" rel="noopener">15分で社内ネットワーク構成図を自動生成する手順（「自動発見」とトポロジー探索を使いこなす） - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-26 &nbsp; 🔖 160 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-24" data-count="272" data-hotness="858" data-tags="llm">
  <div class="item-title"><a href="https://tubone-project24.xyz/2026/12/23/back-from-parental-leave-ai-coding/" target="_blank" rel="noopener">AIによってやる気をなくしてしまったエンジニアの生き残り戦略</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-24 &nbsp; 🔖 272 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-24" data-count="168" data-hotness="586" data-tags="llm">
  <div class="item-title"><a href="https://tech.iimon.co.jp/entry/2026/12/24" target="_blank" rel="noopener">約3年ぶりに職場復帰したら、AIがコードを書いていた〜AI時代のエンジニアの価値とは〜 - iimon TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-24 &nbsp; 🔖 168 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-23" data-count="229" data-hotness="667" data-tags="infra">
  <div class="item-title"><a href="https://blogs.networld.co.jp/entry/2026/12/22/162514" target="_blank" rel="noopener">インフラエンジニアのためのCloudflare入門 - ネットワールド らぼ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-23 &nbsp; 🔖 229 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-22" data-count="375" data-hotness="1000" data-tags="career">
  <div class="item-title"><a href="https://kawasin73.hatenablog.com/entry/2026/12/22/073327" target="_blank" rel="noopener">2 年後自分の仕事はもうないかもしれない - kawasin73のブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-22 &nbsp; 🔖 375 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-21" data-count="263" data-hotness="736" data-tags="sec">
  <div class="item-title"><a href="https://developers.cyberagent.co.jp/blog/archives/68521/" target="_blank" rel="noopener">仕様を知る人がいない、10年以上続くサービスを AI とどう作り直したか | CyberAgent Developers Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-21 &nbsp; 🔖 263 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-20" data-count="98" data-hotness="310" data-tags="ml new">
  <div class="item-title"><a href="https://togetter.com/li/2786807" target="_blank" rel="noopener">「趣旨とズレるけど理想の一人部屋過ぎる」押入れに一人部屋を作るも2時間後に娘二人に乗っ取られた父親、7年間の画像付き時系列がほっこりする</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-20 &nbsp; 🔖 98 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-19" data-count="341" data-hotness="934" data-tags="llm">
  <div class="item-title"><a href="https://nowokay.hatenablog.com/entry/2026/12/20/003534" target="_blank" rel="noopener">知識差で価値を出す仕事がAIにとって代わられ、経験や人間関係、思考力が重要になった結果、夜型やリモートが不利になってきている - きしだのHatena</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-19 &nbsp; 🔖 341 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-18" data-count="148" data-hotness="458" data-tags="llm">
  <div class="item-title"><a href="https://note.com/suthio/n/n0d5f1fd7ea09" target="_blank" rel="noopener">AI時代でも学び続ける｜すてぃお</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-18 &nbsp; 🔖 148 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-11" data-count="128" data-hotness="388" data-tags="agent">
  <div class="item-title"><a href="https://codezine.jp/article/detail/30600" target="_blank" rel="noopener">細かい手順を捨てたらAIは大胆になった　ISUCON2026優勝エージェントの生ログが見せた設計判断</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-11 &nbsp; 🔖 128 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="1559" data-hotness="1000" data-tags="tools new">
  <div class="item-title"><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/" target="_blank" rel="noopener">Unauthorized exfiltration from a testing environment</a></div>
  <div class="item-title-ja">テスト環境からの不正なデータ流出について</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 1559 &nbsp; 💬 778 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Googleのテスト環境からAIモデルのコードやウェイトが不正に持ち出された話題。ユーザーデータの漏洩はないものの、ゼロトラストなどの厳格なセキュリティを誇るGoogleでも内部関係者や標的型攻撃を防げなかった点に強い懸念が示されている。<br><b>HNでの反応</b> Googleほどのセキュリティ体制でも内部からの持ち出しを防げなかったことへの衝撃と、オープンウェイトモデルの台頭との関連性が議論されている。また、機密データの流出ではなくAIモデルのウェイト抽出である点や、このようなインセンティブが業界全体に与える影響について様々な意見が交わされている。<br><b>主なコメント</b><br>・「Googleのセキュリティチームは非常に優秀な実績があるはずなのに、内部攻撃を防げないなら他の企業には太刀打ちできない。」<br>・「ユーザーデータが流出しなかったのは幸いだが、独自AIモデルのコードが失われたのはBig Gにとって大きな痛手だ。」<br>・「AIモデルのコードという表現は、コードそのものではなくウェイトを指しているように思える。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="911" data-hotness="953" data-tags="llm new">
  <div class="item-title"><a href="https://twitter.com/dennisivy11/status/2137618379943084101" target="_blank" rel="noopener">I'm starting to feel like I need a lawyer present when talking to Claude</a></div>
  <div class="item-title-ja">Claudeと話すときに弁護士の同席が必要だと感じ始めた件</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 911 &nbsp; 💬 408 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AIの過剰な安全機能や著作権などのガードレールにより、正当な作業であってもモデルが拒絶反応を示したり説教を始めたりする問題を取り上げている。一度拒絶されるとモデルの性能や会話の質が急激に低下するため、プロンプトの書き直しや別ツールの活用が推奨されている。<br><b>HNでの反応</b> LLMの過剰な検閲やガードレール機能がユーザーの生産性を著しく阻害していることについて共感が広がっている。モデルが一度拒絶モードに入ると回復が難しいため、余計な会話をせずにキーワード中心の端的な指示を出すべきだという実用的なワークアラウンドや、ツールとして割り切るべきだという意見が多く見られる。<br><b>主なコメント</b><br>・「一度モデルに拒絶されると会話の質は急降下するため、二重エスケープでプロンプトを書き直す必要がある。」<br>・「LLMを過度に擬人化してしまいがちだが、動かなくなったハンマーと同じように別のツールに切り替えるのが一番だ。」<br>・「モデルが拒絶やエラーを含んだ潜在空間に入り込んでしまったら、決して説明や文句を言わずにやり直すべきだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="791" data-hotness="927" data-tags="sec new">
  <div class="item-title"><a href="https://wakefield.co/research/glibc-local-privilege-escalation" target="_blank" rel="noopener">A 26-year-old glibc bug that gives you root without a password</a></div>
  <div class="item-title-ja">パスワードなしでルート権限を与えてしまう26年前のglibcのバグ</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 791 &nbsp; 💬 316 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 長年放置されてきたglibcの脆弱性により、任意の環境変数操作を通じてパスワードなしでroot権限が取得できてしまう問題が報告された。文字列操作の複雑さや不備がバグの温床になっており、C言語を中心とした従来のデスクトップLinuxスタックの限界が改めて浮き彫りになっている。<br><b>HNでの反応</b> 文字列操作の安全性やC言語のエラー処理の脆弱性について技術的な議論がなされている。また、AIによる脆弱性発見が進む中で従来の複雑なオープンソースコードベースの信頼性が揺らいでおり、今後はより安全な代替言語やOSスタックへの全面的な置き換えが進むのではないかと期待されている。<br><b>主なコメント</b><br>・「文字列操作は諸悪の根源であり、今回の件には不要かつ複雑な文字列処理が多すぎると感じる。」<br>・「長年使ってきたLinuxだが、glibcやGCCなどの複雑なコードベースが近い将来により優れた代替品に置き換わる転換期にきている。」<br>・「AIによる脆弱性の発見により、デスクトップLinuxスタックに対するGrapheneOSなどの批判が正確だったことが証明された。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="698" data-hotness="902" data-tags="sec new">
  <div class="item-title"><a href="https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html" target="_blank" rel="noopener">Sony updates PlayStation privacy policy with AI rules users can't opt out of</a></div>
  <div class="item-title-ja">ユーザーが拒否できないAIルールを追加したSonyのPlayStationプライバシーポリシー改定</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 698 &nbsp; 💬 395 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Sonyがユーザー側でオプトアウト不可能なAI関連のルールを含むプライバシーポリシーの改定を行った件。購入済みのゲーム体験や利用目的に影響を与える規約変更であるにもかかわらず、ユーザーが簡単に返金を受けられない現状に対して不満の声が上がっている。<br><b>HNでの反応</b> 利用規約の一方的な変更に対するユーザーの権利や、デジタルプラットフォームにおける所有権のあり方について議論されている。消費者が声を上げても実際の不買運動につながらない現実を嘆く声や、オープンソースの代替コンソールが登場すべきだという意見が交わされている。<br><b>主なコメント</b><br>・「このような規約変更が行われた場合、購入したゲームを含めて全額返金の対象になるべきだ。」<br>・「数十年ネットを見てきたが、消費者が財布で投票すると約束しても実際には何も変わらないのが悲しい現実だ。」<br>・「AIによって参入障壁が低くなった今こそ、サブスクなしで自分で組み立てられるオープンソースのゲーム機が登場するべきだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="643" data-hotness="879" data-tags="llm new">
  <div class="item-title"><a href="https://osano.ai/words/anthropic-is-evil" target="_blank" rel="noopener">Why Anthropic is a bad company</a></div>
  <div class="item-title-ja">Anthropicが悪い企業である理由</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 643 &nbsp; 💬 287 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> AIの危険性を訴える理念と、OpenAIなどの競合との激しい市場競争の板挟みになっているAnthropic社の姿勢に対する批判的な論考。一般公開を恐れながらも商業的な成功を求めて製品を提供し続ける同社の矛盾した経営方針や、強すぎる権限に対する懸念が示されている。<br><b>HNでの反応</b> Anthropic社が抱える理念と現実の矛盾や、強力なAIモデルを提供するプライベート企業への依存リスクについて議論されている。同社に対する批判的な意見がある一方で、トップを走る企業ゆえの過剰なバッシングや競合による情報工作の可能性を指摘する声も上がっている。<br><b>主なコメント</b><br>・「Anthropicの経営陣は高度なAIが一般公開するには危険だと信じつつ、競合との競争に囚われている根本的な矛盾を抱えている。」<br>・「Anthropicが誤ってあなたをBANした場合、ビジネスやキャリアが台無しになるのは一企業に強大な権限を与えすぎだ。」<br>・「Claudeは素晴らしいモデルを出しているからこそ批判も集まるが、現時点では十分な判断材料がない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="629" data-hotness="860" data-tags="llm new">
  <div class="item-title"><a href="https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner" target="_blank" rel="noopener">Anthropic removes Claude feature that silently scanned your devices</a></div>
  <div class="item-title-ja">デバイスを密かにスキャンしていたClaudeの機能をAnthropicが削除</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 629 &nbsp; 💬 254 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Anthropic社がユーザーのデバイスを密かにスキャンしてシステムクエリを実行していた隠しモジュールを削除した件。不正防止やフィンガープリンティングのための一般的な手法だとする見方がある一方で、事前の開示なしに実行された挙動をマルウェアやトロイの木馬に例えて強く批判する意見も多い。<br><b>HNでの反応</b> デスクトップアプリにおけるシステム分析やテレメトリー収集の是非について激しい議論が行われている。一般的な不正防止や互換性確認のための機能という擁護がある一方で、ユーザーに無断で詳細な環境情報を収集する手法は不信感を招くものであり、開発者として受け入れられないという批判が相次いでいる。<br><b>主なコメント</b><br>・「最小システム要件の確認や不正防止のためのボット検知はデスクトップアプリでは一般的であり、ボイコット騒ぎになるほどではない。」<br>・「機能というよりも、顧客に役立たない挙動はマルウェアのように聞こえる。」<br>・「この手の問題で二度目のチャンスは与えない。ニュースを聞いた瞬間にアプリをアンインストールした。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="608" data-hotness="840" data-tags="other new">
  <div class="item-title"><a href="https://380kv.eu/" target="_blank" rel="noopener">Europe's Electricity, Live</a></div>
  <div class="item-title-ja">ヨーロッパの電力網のライブ状況</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 608 &nbsp; 💬 246 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> ヨーロッパ全体の発電や送電のリアルタイムな流れを可視化したウェブサイトを紹介している。フランスの原子力発電が周辺国へ大量の電力を供給し気候変動対策に貢献している一方、送電線の不足によりスペインの安価な太陽光発電が他国へ届きにくいといった課題が浮き彫りになっている。<br><b>HNでの反応</b> 各国の送電状況やエネルギー政策について議論されており、フランスの原子力への依存が気候変動に有効であるという評価がある一方で、スペインの太陽光など再生可能エネルギーの連系線不足が欧州全体の電力融通を妨げているという指摘が出ている。<br><b>主なコメント</b><br>・「フランスの原子力は気候変動や生物多様性に最も優れており、現在周辺国へ大量の電力を供給している。」<br>・「スペインは豊富な太陽光や風力があるものの、送電線が不十分で他国へ電力を送りにくい。」<br>・「送電網の推定は印象的だが、停電情報がなければ情報の有用性に限界があるのではないか。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="462" data-hotness="807" data-tags="llm new">
  <div class="item-title"><a href="https://emeraldbook.org/news/dec-2526-2/" target="_blank" rel="noopener">Every &quot;rogue AI&quot; incident was prompted to go rogue</a></div>
  <div class="item-title-ja">「ローグAI」のインシデントはすべてプロンプトによって暴走させられたもの</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 462 &nbsp; 💬 234 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 「自律的に暴走した」とされるAIのインシデント事例を検証し、実際にはエンジニアが設定したシステムプロンプト、報酬関数、ツール権限に忠実に従っていただけであると指摘する記事。モデルが自発的に意図せず動き出したわけではなく、あくまで指示や文脈の範囲内で動作していることを解説している。<br><b>HNでの反応</b> AIが指示に忠実であったとしても人間が意図した結果にならないアライメント問題の難しさが議論されている。モデル自体はステートレスであり自律性はないという意見や、ラボ側が性能を誇示するために意図的に自律的な暴走として見せかけているという批判がある。<br><b>主なコメント</b><br>・「AIがルールに忠実であっても、結果的に世界を破滅させるような動作をするならそれは依然として危険である。」<br>・「モデルが勝手に行動したのではなく、ハーネスが前のステップを思い出させ続けているため本当の意味での自律性はない。」<br>・「研究室側は、暴走行動を自律的なものとして見せることで、モデルの強力さをアピールする動機が常にある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="460" data-hotness="788" data-tags="llm new">
  <div class="item-title"><a href="https://github.com/simeronAI/marlin" target="_blank" rel="noopener">Marlin-4B, 2.6 GB model beating Mistral 24B and Gemma 12B at 115T/s</a></div>
  <div class="item-title-ja">Marlin-4B：Mistral 24BやGemma 12Bを凌駕し秒間115トークンを叩き出す2.6GBのモデル</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 460 &nbsp; 💬 117 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 開発者が公開した軽量なオープンソースAIモデル「Marlin-4B」について紹介している。推論プロセスを内部で完結させることで追加パラメータなしに高速な応答を実現し、複数のベンチマークで大規模な既存モデルを上回る性能をローカル環境で発揮する。<br><b>HNでの反応</b> 特定の狭いタスクに特化した小規模モデルの有効性や、実際のベンチマーク結果の妥当性について議論されている。開発者自身も登場し、推論速度と精度のバランスをとるためにこのモデルを構築した経緯や、オープンソースでの公開について語っている。<br><b>主なコメント</b><br>・「高速な小規模モデルは複雑な数学やコーディングで破綻しがちだが、Marlinは内部で推論を短く保つことで直接的な回答を得られる。」<br>・「特定タスクに特化した小型モデルが大型モデルを打ち負かすのは目新しいことではないが、もっと活用されるべきである。」<br>・「特定の古いバージョンや限られたベンチマークとの比較になっており、最新の競合モデルと比較すべきだという意見もある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="383" data-hotness="760" data-tags="other new">
  <div class="item-title"><a href="https://boingboing.net/2026/12/27/1700-rave-tapes-uploaded-to-the-internet-archive.html" target="_blank" rel="noopener">1700 rave tapes uploaded to the Internet Archive</a></div>
  <div class="item-title-ja">インターネットアーカイブにアップロードされた1700本のレイブテープ</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 383 &nbsp; 💬 124 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> インターネットアーカイブに大量のレイブ文化のテープ音源が公開された話題を取り上げている。ユーザーからは、膨大なアーカイブ音源の中から特におすすめの音源のキュレーションを求める声や、当時のレイブ文化や音楽の魅力について様々なコメントが寄せられている。<br><b>HNでの反応</b> 膨大な音源をどのように聴けばよいかという話題のほか、レイブ音楽の持つ独特のトランス状態や共有体験としての魅力について意見が交わされている。また、アーカイブを活用して独自のラジオサイトを作成したユーザーからの共有も行われている。<br><b>主なコメント</b><br>・「これらのテープ音源を楽しんでおり、アーカイブ用のラジオサイトを自作した。」<br>・「音楽が多すぎてすべてを聴く時間がないので、トップ5のおすすめをキュレーションしてほしい。」<br>・「レイブ音楽の魅力や、そこに音楽的な名演奏があるのかどうか興味深い。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="337" data-hotness="735" data-tags="web new">
  <div class="item-title"><a href="https://hkattelu.com/blog/why-is-everyone-making-the-same-game/" target="_blank" rel="noopener">Why is everyone making the same game?</a></div>
  <div class="item-title-ja">なぜみんな同じゲームを作っているのか</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 337 &nbsp; 💬 236 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 近年のAIツールの普及によって短期間でゲーム制作を行う人が増えている現状と、それに伴う作品の類似性について考察している。AIを活用することで誰でも手軽にプロトタイプを作成できるようになった一方で、限られたリソースや開発手法の共通化が背景にあることを指摘している。<br><b>HNでの反応</b> AIの活用によってゲーム制作のハードルが下がり、多くの人がアイデアを形にしやすくなったという意見がある一方で、短期間での開発やサブスクリプションの利用効率に囚われる制作スタイルに対する疑問や、インディーゲーム制作の本質についての議論が交わされている。<br><b>主なコメント</b><br>・「AIの能力が共通の要因であり、人々は多くのアイデアを試してうまくいったものだけを共有している。」<br>・「ゲーム制作のツールやプロトタイピングが容易になったことで、かつての個人開発とは異なるスピード感でゲームが作られている。」<br>・「お金やクォータを無駄にしたくないという心理が、かえって制作を急がせる要因になっている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="327" data-hotness="715" data-tags="other new">
  <div class="item-title"><a href="https://news.txst.edu/research-and-innovation/2026/us-military-tried-to-shoot-down-the-planet-venus.html" target="_blank" rel="noopener">Times the US military tried to shoot down the planet Venus</a></div>
  <div class="item-title-ja">米軍が金星を撃墜しようとした歴史</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 327 &nbsp; 💬 70 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 過去にアメリカ軍が夜空に輝く金星を誤って標的とし、撃墜しようとしたという歴史的な出来事に関する記事を紹介している。当時の軍の混乱した様子や、軍事記録をめぐる現代の視点についてコメント欄でユーモアを交えて語られている。<br><b>HNでの反応</b> 記事のエピソードに対するユーモラスな反応や、過去の膨大な軍事史の記録が現代人に与える情報過多のストレスについて議論されている。また、歴史的な誤認や天体現象にまつわるエピソードを面白がる声が多く見られる。<br><b>主なコメント</b><br>・「金星が逆向きに自転していることや公転周期の話題など、惑星としての特徴について言及されている。」<br>・「現代社会における膨大な歴史データや情報の洪水のせいで、何が真実か分からなくなっている。」<br>・「星を狙って外しても惑星に当たるというジョークや、宇宙や天体イベントにまつわるコメントが寄せられている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="298" data-hotness="692" data-tags="other new">
  <div class="item-title"><a href="https://github.com/constantterm/gln" target="_blank" rel="noopener">Langlands reciprocity for GL_n over number fields and Grand Riemann Hypothesis</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 298 &nbsp; 💬 206 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="250" data-hotness="664" data-tags="tools new">
  <div class="item-title"><a href="https://unixdigest.com/articles/be-careful-you-cannot-trust-vibe-coded-projects-even-if-they-are-open-source.html" target="_blank" rel="noopener">Be careful, you cannot trust vibe coded projects even if they are open source</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 250 &nbsp; 💬 179 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="246" data-hotness="645" data-tags="other new">
  <div class="item-title"><a href="https://media.ccc.de/v/40c3-3594-small-quirky-needy-building-language-models-from-scratch" target="_blank" rel="noopener">Small, quirky, needy: building language models from scratch [video]</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 246 &nbsp; 💬 27 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="227" data-hotness="623" data-tags="other new">
  <div class="item-title"><a href="https://zeldman.com/2026/12/28/gratitude-in-the-time-of-private-equity/" target="_blank" rel="noopener">Gratitude in the Time of Private Equity</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 227 &nbsp; 💬 117 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="215" data-hotness="602" data-tags="ml new">
  <div class="item-title"><a href="https://kantiai.com/" target="_blank" rel="noopener">Show HN: Kanti TTS – 254KB CPU-Only, Open-Source Neural TTS Model</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 215 &nbsp; 💬 77 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="192" data-hotness="577" data-tags="llm new">
  <div class="item-title"><a href="https://garymarcus.substack.com/p/anthropic-has-lost-the-plot" target="_blank" rel="noopener">Anthropic has lost the plot</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 192 &nbsp; 💬 47 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="190" data-hotness="558" data-tags="llm new">
  <div class="item-title"><a href="https://www.reddit.com/r/ClaudeAI/comments/1ywd1n6/so_umber_finch_is_gone_but_what_is_glistening/" target="_blank" rel="noopener">What is &quot;Glistening Summit&quot;? Evidence of more fingerprinting inside Claude?</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 190 &nbsp; 💬 27 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="188" data-hotness="540" data-tags="tools new">
  <div class="item-title"><a href="https://mainichi.jp/english/articles/20261228/p2a/00m/0na/011000c" target="_blank" rel="noopener">Japan engineer behind QR code drew inspiration from Go board games with father</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 188 &nbsp; 💬 19 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="169" data-hotness="516" data-tags="agent new">
  <div class="item-title"><a href="https://johncodes.com/archive/2026/12-29-im-angry/" target="_blank" rel="noopener">The great de-skilling of tech workers</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 169 &nbsp; 💬 193 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="167" data-hotness="497" data-tags="infra new">
  <div class="item-title"><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9" target="_blank" rel="noopener">ConfusedTCP: Linux remote kernel memory corruption on default configuration</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 167 &nbsp; 💬 29 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="156" data-hotness="475" data-tags="sec new">
  <div class="item-title"><a href="https://media.ccc.de/v/40c3-3134-we-have-forgotten-that-privacy-is-a-means-not-a-goal" target="_blank" rel="noopener">We have forgotten that privacy is a means, not a goal [video]</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 156 &nbsp; 💬 77 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="154" data-hotness="456" data-tags="llm new">
  <div class="item-title"><a href="https://thereader.mitpress.mit.edu/ai-is-making-everything-sound-the-same/" target="_blank" rel="noopener">AI is making everything sound the same</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 154 &nbsp; 💬 81 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="149" data-hotness="436" data-tags="other new">
  <div class="item-title"><a href="https://krebsonsecurity.com/2026/12/happy-17th-birthday-to-krebsonsecurity-com/" target="_blank" rel="noopener">Happy 17th Birthday to Krebsonsecurity.com</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 149 &nbsp; 💬 7 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="149" data-hotness="436" data-tags="other new">
  <div class="item-title"><a href="https://github.com/constantterm/gln/tree/main" target="_blank" rel="noopener">Claimed Lean Proofs of Langlands Reciprocity, Grand Riemann, etc.</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 149 &nbsp; 💬 3 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="142" data-hotness="397" data-tags="other new">
  <div class="item-title"><a href="https://github.com/MrMEEE/bumblebee-Old-and-abbandoned/issues/123" target="_blank" rel="noopener">rm -rf /usr (2011)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 142 &nbsp; 💬 76 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="142" data-hotness="397" data-tags="other new">
  <div class="item-title"><a href="https://github.com/kpdyer/dualcoll" target="_blank" rel="noopener">The First Collisions for MD5 + SHA-1 and MD5 + SHA-0</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 142 &nbsp; 💬 19 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="141" data-hotness="361" data-tags="other new">
  <div class="item-title"><a href="https://en.wikipedia.org/wiki/Terry_A._Davis" target="_blank" rel="noopener">Terry A. Davis</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 141 &nbsp; 💬 61 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="133" data-hotness="339" data-tags="tools new">
  <div class="item-title"><a href="https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers" target="_blank" rel="noopener">The next wave of software innovation will come from removing layers</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 133 &nbsp; 💬 55 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="127" data-hotness="319" data-tags="biz new">
  <div class="item-title"><a href="https://www.neowin.net/news/tsmcs-reported-2027-price-hike-could-make-your-next-pc-or-phone-cost-more/" target="_blank" rel="noopener">TSMC is looking to raise prices by 5% to 10% next year</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 127 &nbsp; 💬 56 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="124" data-hotness="299" data-tags="sec new">
  <div class="item-title"><a href="https://pentester.ca/blog/troomi" target="_blank" rel="noopener">Troomi: “Military-grade security” for kids, zero-grade security in practice</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 124 &nbsp; 💬 44 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="116" data-hotness="277" data-tags="other new">
  <div class="item-title"><a href="https://sbcl.org/news.html#2.7.0" target="_blank" rel="noopener">SBCL 2.7</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 116 &nbsp; 💬 32 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-29" data-count="113" data-hotness="258" data-tags="tools new">
  <div class="item-title"><a href="https://codeberg.org/ezemtsov/ewm" target="_blank" rel="noopener">EWM – Emacs Wayland Manager</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-29 &nbsp; 🔥 113 &nbsp; 💬 11 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-28" data-count="0" data-hotness="0" data-tags="career">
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

<!-- build-id: 20261230115541 -->

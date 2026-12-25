---
layout: post
title: "2026-12-25 : ニュース"
date: 2026-12-25 11:55:00 +0900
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
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="94" data-hotness="847" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/nuits_jp/articles/2026-12-24-why-avoid-shohon" target="_blank" rel="noopener">なぜ正本という表現は好ましくないか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 94 &nbsp; @Atsushi Nakamura &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-24" data-count="55" data-hotness="675" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/2a126f37f30b4a" target="_blank" rel="noopener">暗黙知をAIで言語化する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-24 &nbsp; ❤️ 55 &nbsp; @ukita &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="64" data-hotness="734" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/progate/articles/when-to-use-wasm" target="_blank" rel="noopener">その処理 wasm で書く？ JS で書く？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 64 &nbsp; @Godai Hori &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="53" data-hotness="660" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/yusuga/articles/macos-self-hosted-runner-user" target="_blank" rel="noopener">普段使っている Mac に CI 用のユーザを作り、裏で GitHub Actions の self-hosted runner を動かす</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 53 &nbsp; @yusuga &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="44" data-hotness="598" data-tags="web new">
  <div class="item-title"><a href="https://zenn.dev/socialplus/articles/a06277d632f76d" target="_blank" rel="noopener">フロントエンドテストを速くしたいならVitestの設定を見直そう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 44 &nbsp; @takubii &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="42" data-hotness="571" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/ddee2b440b5eff" target="_blank" rel="noopener">Google Cloud の FDE について紹介</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 42 &nbsp; @Issei Nakamura &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="39" data-hotness="529" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/ymg_aq/articles/dd26b9afa43de4" target="_blank" rel="noopener">将棋で「双方負け」になる局面があることをLean 4で証明する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 39 &nbsp; @ymg_aq &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="99" data-hotness="862" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/iototaku/articles/deb065a8ddb58a" target="_blank" rel="noopener">さようならRails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 99 &nbsp; @iototaku &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="89" data-hotness="831" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop" target="_blank" rel="noopener">本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 89 &nbsp; @mpyw &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="76" data-hotness="783" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/95942e48e245bf" target="_blank" rel="noopener">マネージャー兼エンジニアが、Chief of Staffを置いたら並列作業が楽になった話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 76 &nbsp; @Ryo Katsuma &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="67" data-hotness="762" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/emuni/articles/workflow-improvement-kun-agent-cli" target="_blank" rel="noopener">Claude Code・Codex との壁打ちで業務フローを図にし、改善の打ち手を作る「業務改善くん」を作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 67 &nbsp; @まさぴょん🐱 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="65" data-hotness="748" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/0795f69b112afd" target="_blank" rel="noopener">越境が大事っぽいけどむずい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 65 &nbsp; @kim_lvgs &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="43" data-hotness="584" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/62811e649f3912" target="_blank" rel="noopener">PdMのロールを担いたいエンジニアがやるべきこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 43 &nbsp; @sukechannnn &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="38" data-hotness="515" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/dmmdata/articles/6d5f2751d78780" target="_blank" rel="noopener">データアナリストがAIを使って分析している所感（2026年12月バージョン）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 38 &nbsp; @hanata &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="37" data-hotness="488" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/0b31c3cfee8d0c" target="_blank" rel="noopener">もはや戸籍以外全部漏れてそうなので、話題の「treg.to」で自分のXとGmailを掘ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 37 &nbsp; @めい &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="36" data-hotness="474" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/zozotech/articles/015c191f0ae8b8" target="_blank" rel="noopener">型チェック・Lint・整形をRust製に替えたら、検査時間が6分から1分半になった話（tsrs・Oxlint・Oxfmt）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 36 &nbsp; @さっと &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="34" data-hotness="421" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/sdb_blog/articles/ai-politeness-persona" target="_blank" rel="noopener">AIには「失礼に頼んだほうがいい説」「専門家だと名乗らせた方がいい説」今のClaudeで確かめてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 34 &nbsp; @yazaki0211 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="30" data-hotness="327" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/softbank/articles/8444a998cae1b3" target="_blank" rel="noopener">Gemini agent を使って迷惑メールを分析・レポート化を自動化してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 30 &nbsp; @K.Nakamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="29" data-hotness="300" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/xtm_blog/articles/inhouse-coding-agent-now" target="_blank" rel="noopener">開発パイプラインと内製コーディングエージェントの現在</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 29 &nbsp; @laiso &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="26" data-hotness="244" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/kubell/articles/af4c83ade8dc0a" target="_blank" rel="noopener">Chatworkのタイムラインを全面刷新しました - 6.5万行をノールックマージするための仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 26 &nbsp; @kentaro ishida &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="26" data-hotness="244" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/mossan06/articles/mossann-blog-motivate" target="_blank" rel="noopener">技術ブログを「書いてみようかな」と思うために、私が意識していること</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 26 &nbsp; @もっさん &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="147" data-hotness="927" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/ubie_dev/articles/38c9bbda6bac75" target="_blank" rel="noopener">脆弱性対応を自律的に行うSecurity Factoryを構築する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 147 &nbsp; @Yuku Kotani &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="38" data-hotness="515" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/tanukiring/articles/80e320929ca19a" target="_blank" rel="noopener">現役ゲームプログラマーが見て「おっ」となるポートフォリオ、ならないポートフォリオ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 38 &nbsp; @たぬきりん堂 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="35" data-hotness="448" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/d3a23f94d49e63" target="_blank" rel="noopener">2026年のLLM系論文私的5選</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 35 &nbsp; @mikio &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="35" data-hotness="448" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/588e00d307a531" target="_blank" rel="noopener">プロダクトエンジニアは、どこまで仕様を決めていいのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 35 &nbsp; @liao &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="34" data-hotness="421" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/dalab/articles/bbe19ede6ee404" target="_blank" rel="noopener">パレート最適化で「通勤しやすく、家賃が安く、買い物や移動に困らない」理想の居住駅を探してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 34 &nbsp; @Haruka Hayakawa &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="28" data-hotness="286" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/kobao/articles/5c52099a7e5fd2" target="_blank" rel="noopener">AIエージェントに酒を飲ませてからbot開発させるとbotの成績が向上する? (アルハラ駆動開発)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 28 &nbsp; @shiokara_botter &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-20" data-count="292" data-hotness="987" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/indigo_san/articles/dpop-instead-of-bearer" target="_blank" rel="noopener">Authorization: Bearer を書くのをやめて、DPoPを使おう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-20 &nbsp; ❤️ 292 &nbsp; @yutotuy &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-20" data-count="34" data-hotness="421" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/neoai/articles/0f11b8e0eadbb5" target="_blank" rel="noopener">MetaのMuse Glimmer 1.5をRTX PRO 6000で動かしてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-20 &nbsp; ❤️ 34 &nbsp; @Masaki Otsuki &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="100" data-hotness="875" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/suzuki_hoge/articles/2026-12-rattle-789368b8d8c061" target="_blank" rel="noopener">Anthropic が発表した新言語 Rattle が気になったので覗いてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 100 &nbsp; @ほげさん &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="80" data-hotness="799" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/nuits_jp/articles/2026-12-19-echo-show-5-muse" target="_blank" rel="noopener">Amazon Echoの中にMuseを住ませる方法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 80 &nbsp; @Atsushi Nakamura &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="59" data-hotness="716" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/gorugoo/articles/fe963211a08f90" target="_blank" rel="noopener">VPNをプロトコルレベルで理解する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 59 &nbsp; @GoRuGoo &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="36" data-hotness="474" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/edash_tech_blog/articles/5f6726b16ffd0c" target="_blank" rel="noopener">複数プロジェクトを並行で回すときに意識していたこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 36 &nbsp; @imue &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="32" data-hotness="356" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/gekal/articles/digital-agency-ai-driven-development-guidebook" target="_blank" rel="noopener">デジタル庁「AI駆動開発実践ガイドブック」（DS-930）を整理する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 32 &nbsp; @gekal &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="31" data-hotness="342" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/9me/articles/a56f10b524878f" target="_blank" rel="noopener">人に見せるREADMEをもっとリッチにしよう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 31 &nbsp; @kume &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="123" data-hotness="902" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/choimake/articles/ai-dev-cognitive-load-tips" target="_blank" rel="noopener">AI駆動開発の認知負荷を下げるために自分がやっている工夫</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 123 &nbsp; @choimake &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="89" data-hotness="831" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/softbank/articles/8263621ebd895d" target="_blank" rel="noopener">新登場『Gemini agent』を実機検証！自律実行・承認フロー・管理コンソールまで徹底解説</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 89 &nbsp; @Yuto Nagayama &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="59" data-hotness="716" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/atamaplus/articles/04f7cca0ef37b0" target="_blank" rel="noopener">Claude Code Projectsにすべての作業を移して、ターミナルでClaude Codeを起動しなくなった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 59 &nbsp; @yutake27 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="58" data-hotness="691" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/hacobu/articles/a072cd829f43cd" target="_blank" rel="noopener">入社 2 か月、AI 駆動開発の認知負荷とどう付き合ってきたか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 58 &nbsp; @kackey &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="50" data-hotness="644" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/yu_yukk_y/articles/9905be6b8956ef" target="_blank" rel="noopener">「お前のそれは絶対に売れない」個人開発をリリースしたら営業職の友達に2時間説教された話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 50 &nbsp; @ゆっきー。 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="48" data-hotness="629" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/99358abbdbb87f" target="_blank" rel="noopener">ECS Fargate の踏み台に移行した話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 48 &nbsp; @Gardener &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="48" data-hotness="629" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/noetra_techblog/articles/090c0938ed32b7" target="_blank" rel="noopener">大規模言語モデル(Noetra-226B-A20)の開発：事後学習と生成の高速化</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 48 &nbsp; @Noetra開発戦略室 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="34" data-hotness="421" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/mediba/articles/bda41840a0f52f" target="_blank" rel="noopener">ローカルLLMのコーディングエージェントを試してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 34 &nbsp; @mdbr92 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="27" data-hotness="259" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/port_inc/articles/322c17e0690a14" target="_blank" rel="noopener">イラストシステムをClaudeでツール化して、任せたこと、任せなかったこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 27 &nbsp; @kon &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="295" data-hotness="1000" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/pandanoir/articles/payment-token-official-name" target="_blank" rel="noopener">その個人情報、手放せます。住所を持たずに配送できる設計</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 295 &nbsp; @クロパンダ &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="42" data-hotness="571" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/satto_workspace/articles/fb42320d69f5d6" target="_blank" rel="noopener">AI時代、エンジニアは何を勉強すればいいのか？ジュニア目線で語ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 42 &nbsp; @Ryuki Teraji &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="40" data-hotness="543" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/sumasate_tec/articles/learn-rdb-storage-management" target="_blank" rel="noopener">自作RDBで学ぶストレージ管理</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 40 &nbsp; @スマサテ株式会社 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="33" data-hotness="370" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/usuginu/articles/65cf9d5d3133e3" target="_blank" rel="noopener">私の結婚披露宴と脅威分析とリスクマネジメント</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 33 &nbsp; @うすぎぬ &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="30" data-hotness="327" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/nanasess/articles/cloudflare-mcp-claude" target="_blank" rel="noopener">Cloudflare 公式 MCP サーバーを Claude につないで、不正アクセスの調査を一度の質問で済ませる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 30 &nbsp; @Kentaro Ohkouchi &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="28" data-hotness="286" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/aishift/articles/4cca1dab7c3ee6" target="_blank" rel="noopener">HCP Terraform のインシデントを受けて、やっておいて良かったこと、やっておけば良かったこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 28 &nbsp; @KEY60228 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="22" data-hotness="647" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/IshitaTakeshi/items/a40f5fc35e5761c85942" target="_blank" rel="noopener">設計の重要性、むしろ高まっていませんか？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 22 &nbsp; @IshitaTakeshi &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="21" data-hotness="625" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/shahin0809/items/42973bdf4a589a425672" target="_blank" rel="noopener">エージェント Skills の供給網攻撃：入れる前に確認する項目</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 21 &nbsp; @shahin0809 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="20" data-hotness="602" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/shahin0809/items/662f4ddafac261257a78" target="_blank" rel="noopener">GitHub Copilot Evals 入門：自作の Agent Skills を VS Code でテストする</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 20 &nbsp; @shahin0809 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="18" data-hotness="556" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/moroi/items/80ac748dc1f41cb03dbe" target="_blank" rel="noopener">犬図鑑がバズったと思ったら勝手にミームコインにされて謎の勧誘が殺到した話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 18 &nbsp; @moroi &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="16" data-hotness="452" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/na-tamura/items/f5df5b80a3ecc6fce4f4" target="_blank" rel="noopener">ADK？LangGraph？今さら聞けないAIエージェントのフレームワーク11種を比べてみた【Google Cloud】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 16 &nbsp; @na-tamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="15" data-hotness="409" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/akaitigo/items/d622428adecc2fb4e450" target="_blank" rel="noopener">Muse Glimmer 1.5＋DFlashのAIエージェントを自宅のRTX 4090で動かしたら、小さなタスクが1.0の半分以下の時間で終わった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 15 &nbsp; @akaitigo &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-24" data-count="4" data-hotness="114" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/admin2026/items/d3cd9a6397527d0dae7b" target="_blank" rel="noopener">Opus5.6で自分の人体モデル作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-24 &nbsp; 👍 4 &nbsp; @admin2026 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="287" data-hotness="1000" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/Michinosuke/items/beec25c79b2183e32cb9" target="_blank" rel="noopener">技術者倫理のないバイブコーダー増えすぎじゃないですか？？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 287 &nbsp; @Michinosuke &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="107" data-hotness="911" data-tags="ml">
  <div class="item-title"><a href="https://qiita.com/lychee1223_Lab/items/1943231ecbc4fce68268" target="_blank" rel="noopener">誰も教えてくれない論文執筆・学会発表の「暗黙知」リスト</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 107 &nbsp; @lychee1223_Lab &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="37" data-hotness="760" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/8c0198a6c415cf8faa73" target="_blank" rel="noopener">【Terraform】applyしても差分が消えない！CloudWatch Logsの保持期間ポリシーと併用してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 37 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="29" data-hotness="724" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/k-morita412/items/6d884d56d294f862b146" target="_blank" rel="noopener">Amazon Bedrock で、モデルごとに「入出力が AWS 側に保持されるか」を確かめる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 29 &nbsp; @k-morita412 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="23" data-hotness="689" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/Exastro-community/items/1f7ab71e8b69de6ada1b" target="_blank" rel="noopener">ExastroのAIアシスタントに「直前に何が変わった？」と聞き、誰がいつ何を変えたかを実行の記録から追う手順</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 23 &nbsp; @Exastro-community &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="23" data-hotness="689" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/y-miyake/items/1de2507472f6252d3a48" target="_blank" rel="noopener">判定専用のGemini Decision 2はどこまで使えるのか、Gemini Heliumと問い合わせ仕分けで比べてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 23 &nbsp; @y-miyake &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="18" data-hotness="556" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/hiokazak/items/0691a2473ba7e26639d6" target="_blank" rel="noopener">MACアドレスのランダム化時代、デバイスプロファイリングはどこまでできる？ ～ Cisco ISE 3.5 Cloud MFCをiPhoneで検証してみた ～</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 18 &nbsp; @hiokazak &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="18" data-hotness="556" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/k-nakatani/items/806293d454190e72ee92" target="_blank" rel="noopener">Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 18 &nbsp; @k-nakatani &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="18" data-hotness="556" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/k-nakatani/items/94abc7a6207942e75a2f" target="_blank" rel="noopener">Spannerのトランザクションの中と外に何を書くべきか、自動の再実行から考える</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 18 &nbsp; @k-nakatani &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="16" data-hotness="452" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/yumin4141/items/8195e42d9a526d2656c4" target="_blank" rel="noopener">IXIAとCalnex Paragon-Xは何を測っている？Ciscoルーターと学ぶネットワーク測定器入門</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 16 &nbsp; @yumin4141 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="14" data-hotness="365" data-tags="web new">
  <div class="item-title"><a href="https://qiita.com/dahina_cisco/items/33518d951c828d2eb011" target="_blank" rel="noopener">異なるマルチキャストIPなのにMACアドレスが同じ？ CMLでスイッチの転送を確認してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 14 &nbsp; @dahina_cisco &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="14" data-hotness="365" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/dsol_rin/items/58e7d21a5edee33bc8ee" target="_blank" rel="noopener">Kubestronautへの道のり～5つの資格で広がったKubernetesの視野</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 14 &nbsp; @dsol_rin &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="13" data-hotness="322" data-tags="sec new">
  <div class="item-title"><a href="https://qiita.com/nisshii0/items/2808566083365fc78a0d" target="_blank" rel="noopener">[OracleDB セキュリティ対策] 毎月30分のDB停止で買える社会的信頼</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 13 &nbsp; @nisshii0 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="6" data-hotness="157" data-tags="other">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/377c074103e6ca2b24d7" target="_blank" rel="noopener">工程ステータスの誤更新を防ぐ：遷移表・ロール・楽観ロックを少ない行数で実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 6 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="69" data-hotness="861" data-tags="career">
  <div class="item-title"><a href="https://qiita.com/hikarunwwwwwwwwwwwwwwww/items/45b3ebffb97b6cfc0f46" target="_blank" rel="noopener">開発以外でバリューを出す</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 69 &nbsp; @hikarunwwwwwwwwwwwwwwww &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="42" data-hotness="808" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/2456b6a79bdca11a61b1" target="_blank" rel="noopener">【New Relic】わざと暴走させたBedrockに4分で気づけた！直すとコストは約91%減</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 42 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="20" data-hotness="602" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/hotaru_sinrei/items/aac8be1421a1a7bbfdf8" target="_blank" rel="noopener">Claude Codeに設計書を渡すだけでは足りなかった 〜実装・レビュー・テストで気づいたAIへの伝え方〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 20 &nbsp; @hotaru_sinrei &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="18" data-hotness="556" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/masoba/items/bce949c25b20a88a5b2c" target="_blank" rel="noopener">Meraki DashboardのAI アシスタントに自宅ネットワークのトラブルシュートをさせてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 18 &nbsp; @masoba &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="15" data-hotness="409" data-tags="sec new">
  <div class="item-title"><a href="https://qiita.com/kumamon3150/items/eabc705ff74be29bbde8" target="_blank" rel="noopener">CS業務におけるセキュアなAI環境基盤の構築にチャレンジしてみた件</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 15 &nbsp; @kumamon3150 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="13" data-hotness="322" data-tags="agent">
  <div class="item-title"><a href="https://qiita.com/t0hara/items/0aa155c9add2c6bf0a36" target="_blank" rel="noopener">Claude Codeへの訂正をCLAUDE.mdに育てる — transcriptから暗黙知を拾う仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 13 &nbsp; @t0hara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="39" data-hotness="783" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/Kuroyanagi96/items/010a5d7afcba97bd522e" target="_blank" rel="noopener">【AI vs サンタ】1歳の娘へのクリスマスプレゼント対決！サンタ（親）がAIに負けるわけないよね（フラグ）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 39 &nbsp; @Kuroyanagi96 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="11" data-hotness="234" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/k2-irie/items/fced893ab24f75bc3fd3" target="_blank" rel="noopener">【2026年版】もう迷わない！最新動向を踏まえたAWSネットワーク基本接続パターンバイブル</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 11 &nbsp; @k2-irie &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="10" data-hotness="208" data-tags="web">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/8f1d8c557c82f3d95e82" target="_blank" rel="noopener">共有APIキーをやめる第一歩：FastAPIでAIエージェントごとの短命トークンと監査ログを作る</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 10 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-20" data-count="12" data-hotness="278" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/fb03a1bb528ec8771d3d" target="_blank" rel="noopener">OpenAI SDKのリトライ重複で料金が掛け算になる問題を、呼び出し予算で止める</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-20 &nbsp; 👍 12 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-19" data-count="12" data-hotness="278" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/11df1f80ea044f936ae4" target="_blank" rel="noopener">pandasとSQLiteで複数Excelの二重集計を防ぐ取り込み設計と実装例</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-19 &nbsp; 👍 12 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="292" data-hotness="896" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/route06/articles/ada3490bde22a4" target="_blank" rel="noopener">2026年末、AI コーディング環境の現在地</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 292 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="233" data-hotness="831" data-tags="llm new">
  <div class="item-title"><a href="https://tubone-project24.xyz/2026/12/23/back-from-parental-leave-ai-coding/" target="_blank" rel="noopener">AIによってやる気をなくしてしまったエンジニアの生き残り戦略</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 233 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="168" data-hotness="735" data-tags="llm new">
  <div class="item-title"><a href="https://note.com/natto1919/n/n9f153758a223" target="_blank" rel="noopener">コンサルはギュられるのかマッキンゼーとチュアの友人に聞いてみた結果｜納豆🔩@Z世代上京上昇エリサラの憂鬱</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 168 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="167" data-hotness="710" data-tags="other new">
  <div class="item-title"><a href="https://kotokata.makery.co.jp/modeling" target="_blank" rel="noopener">3Dモデリングの用語と手法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 167 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="162" data-hotness="658" data-tags="other new">
  <div class="item-title"><a href="https://www.bekkoame.jp/support/oshirase_20261223.html" target="_blank" rel="noopener">お知らせ 【重要】BEKKOAME/INTERNET サービス提供終了のお知らせ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 162 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="156" data-hotness="630" data-tags="llm">
  <div class="item-title"><a href="https://tech.iimon.co.jp/entry/2026/12/24" target="_blank" rel="noopener">約3年ぶりに職場復帰したら、AIがコードを書いていた〜AI時代のエンジニアの価値とは〜 - iimon TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 156 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="112" data-hotness="484" data-tags="agent new">
  <div class="item-title"><a href="https://techblog.whitehealthcare.co.jp/entry/2026/12/24/234802" target="_blank" rel="noopener">Claude Code のハーネスは、作り込んでも固執しない：自作から公式の Projects に寄せた話 - ホワイトヘルスケア - テックブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 112 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="90" data-hotness="419" data-tags="career new">
  <div class="item-title"><a href="https://tech.speee.jp/entry/keep-understanding-and-judgment" target="_blank" rel="noopener">新卒2年目が失敗から学んだ、AI時代にエンジニアとして手放してはいけないもの - Speee DEVELOPER BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 90 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="82" data-hotness="363" data-tags="agent new">
  <div class="item-title"><a href="https://tech.kickflow.co.jp/entry/2026/12/24/100000" target="_blank" rel="noopener">ソースコードとログまで調べる問い合わせ調査エージェントを3ヶ月運用してみた - kickflow Tech Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 82 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="68" data-hotness="276" data-tags="other new">
  <div class="item-title"><a href="https://bliki-ja.github.io/ExpertGeneralist" target="_blank" rel="noopener">エキスパート・ジェネラリスト - Martin Fowler's Bliki (ja)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 68 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="399" data-hotness="966" data-tags="llm">
  <div class="item-title"><a href="https://note.com/ikora/n/n690011fc49a1" target="_blank" rel="noopener">さてエンジニアというものが吹っ飛んだわけだが｜だいち | GENSHI AI</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 399 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="222" data-hotness="803" data-tags="infra">
  <div class="item-title"><a href="https://blogs.networld.co.jp/entry/2026/12/22/162514" target="_blank" rel="noopener">インフラエンジニアのためのCloudflare入門 - ネットワールド らぼ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 222 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="187" data-hotness="767" data-tags="tools">
  <div class="item-title"><a href="https://tech-blog.optim.co.jp/entry/2026/12/23/100000" target="_blank" rel="noopener">Playwright の E2E テストの整備を通して気づいた、ハーネスエンジニアリングの大切さ - OPTiM TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 187 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="166" data-hotness="684" data-tags="llm">
  <div class="item-title"><a href="https://www.eisbahn.jp/yoichiro/2026/12/web_and_generative_ai_in_2026.html" target="_blank" rel="noopener">生成AI時代にウェブは本当に終わるのか？ 2026年末の現在地 | 天使やカイザーと呼ばれて</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 166 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="368" data-hotness="936" data-tags="career">
  <div class="item-title"><a href="https://kawasin73.hatenablog.com/entry/2026/12/22/073327" target="_blank" rel="noopener">2 年後自分の仕事はもうないかもしれない - kawasin73のブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 368 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="246" data-hotness="860" data-tags="web">
  <div class="item-title"><a href="https://automaton-media.com/articles/newsjp/20261223-486541/" target="_blank" rel="noopener">5年かけたゲームを模倣され「AIなら20分、あなたの5年は無駄」と煽られた開発者が悲しみの引退表明。相次ぐ誹謗中傷、もうゲーム作りを楽しめない - AUTOMATON</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 246 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="139" data-hotness="598" data-tags="agent">
  <div class="item-title"><a href="https://tech-blog.tabelog.com/entry/advent-calendar-20261222" target="_blank" rel="noopener">Claude Code のスキルとエージェントを育てた 9 か月 ― レビューから自動開発まで - Tabelog Tech Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 139 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="119" data-hotness="538" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/mixi/articles/claude-scheduled-task-board" target="_blank" rel="noopener">Claude Code の定期実行にタスク管理から実行まで任せて、人は判断だけする</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 119 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="87" data-hotness="392" data-tags="infra">
  <div class="item-title"><a href="https://techracho.bpsinc.jp/sakahara-shintaro/2026_12_22/163344" target="_blank" rel="noopener">さよなら Dev Containers｜TechRacho by BPS株式会社</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 87 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="70" data-hotness="303" data-tags="career new">
  <div class="item-title"><a href="https://tech.speee.jp/entry/ai-delegate-human-own" target="_blank" rel="noopener">AI に任せる領域・人間が握る領域を見極めて開発生産性を上げていく - Speee DEVELOPER BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 70 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-21" data-count="120" data-hotness="563" data-tags="web">
  <div class="item-title"><a href="https://kouki.hatenadiary.com/entry/2026/12/21/082631" target="_blank" rel="noopener">Apple Developer Programの年会費で、こんなに使える - Lento con forza</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-21 &nbsp; 🔖 120 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-21" data-count="115" data-hotness="510" data-tags="tools">
  <div class="item-title"><a href="https://www.publickey1.jp/blog/26/jetbrainsidejetbrains_focusai.html" target="_blank" rel="noopener">JetBrains、既存IDE製品群の後継となる「JetBrains Focus」発表。基本無料ですべてのプログラミング言語に対応、AIエージェント標準搭載</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-21 &nbsp; 🔖 115 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-21" data-count="81" data-hotness="338" data-tags="web">
  <div class="item-title"><a href="https://www.4gamer.net/games/999/G999905/20261221017/" target="_blank" rel="noopener">「Myst」の生みの親，ランド・ミラー氏が引退へ。設立40周年を迎えるCyan Worldsは新体制で新作開発を継続</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-21 &nbsp; 🔖 81 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-19" data-count="457" data-hotness="1000" data-tags="llm">
  <div class="item-title"><a href="https://note.com/fresh_kiwi2408/n/nb4332c4e27f4" target="_blank" rel="noopener">「いかにもAI漫画」から脱却する。ChatGPT（Codex）と会話するだけで漫画がまるごと作れる制作キットと完全ガイド｜てけてけ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-19 &nbsp; 🔖 457 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-19" data-count="100" data-hotness="451" data-tags="llm">
  <div class="item-title"><a href="https://note.com/shi3zblog/n/nc89b903e0829" target="_blank" rel="noopener">エージェンティックAIは、どうやって他のPCに侵入するか?【クローズアップ現代】｜shi3z</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-19 &nbsp; 🔖 100 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-22" data-count="69" data-hotness="260" data-tags="agent">
  <div class="item-title"><a href="https://kikkakeagent.co.jp/column/report/11892" target="_blank" rel="noopener">【ITエンジニアの職務経歴書に関する実態調査】80.0%が「技術を理解した第三者と職務経歴書を作る方が正しく評価される」と回答一方担当エージェントが「自分の技術を理解していなかった」と感じた人は約4割〜エージェントから受けた支援のトップは「誤字脱字や体裁の確認」〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-22 &nbsp; 🔖 69 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-21" data-count="259" data-hotness="641" data-tags="sec">
  <div class="item-title"><a href="https://developers.cyberagent.co.jp/blog/archives/68521/" target="_blank" rel="noopener">仕様を知る人がいない、10年以上続くサービスを AI とどう作り直したか | CyberAgent Developers Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-21 &nbsp; 🔖 259 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-20" data-count="97" data-hotness="381" data-tags="ml">
  <div class="item-title"><a href="https://togetter.com/li/2786807" target="_blank" rel="noopener">「趣旨とズレるけど理想の一人部屋過ぎる」押入れに一人部屋を作るも2時間後に娘二人に乗っ取られた父親、7年間の画像付き時系列がほっこりする</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-20 &nbsp; 🔖 97 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-19" data-count="333" data-hotness="806" data-tags="llm">
  <div class="item-title"><a href="https://nowokay.hatenablog.com/entry/2026/12/20/003534" target="_blank" rel="noopener">知識差で価値を出す仕事がAIにとって代わられ、経験や人間関係、思考力が重要になった結果、夜型やリモートが不利になってきている - きしだのHatena</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-19 &nbsp; 🔖 333 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-18" data-count="149" data-hotness="557" data-tags="llm">
  <div class="item-title"><a href="https://note.com/suthio/n/n0d5f1fd7ea09" target="_blank" rel="noopener">AI時代でも学び続ける｜すてぃお</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-18 &nbsp; 🔖 149 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-16" data-count="677" data-hotness="949" data-tags="tools">
  <div class="item-title"><a href="https://type.jp/et/feature/32323/" target="_blank" rel="noopener">コードを1行も書かず、レビューもAIに任せる。Rubyの父・まつもとゆきひろが自らを開発ループから外した理由 - エンジニアtype | 転職type</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-16 &nbsp; 🔖 677 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-15" data-count="684" data-hotness="1000" data-tags="biz">
  <div class="item-title"><a href="https://anond.hatelabo.jp/20261215161418" target="_blank" rel="noopener">IT業界、案件が枯れてきた。2008年の前夜みたいな空気が漂っている【追記】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-15 &nbsp; 🔖 684 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-15" data-count="314" data-hotness="752" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/stella44/items/e477bcd2042477273b66" target="_blank" rel="noopener">確信した。「日本人はAIに対する考え方を間違えている」 - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-15 &nbsp; 🔖 314 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-13" data-count="352" data-hotness="859" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/kakunin_san/items/a720865a5255105cf4ca" target="_blank" rel="noopener">ネットワークエンジニア向けの無料ツール集「確認さん」を作った - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-13 &nbsp; 🔖 352 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-13" data-count="96" data-hotness="330" data-tags="career">
  <div class="item-title"><a href="https://comemo.nikkei.com/n/ne8180f317e4a" target="_blank" rel="noopener">28卒から始まる、ホワイトカラーの就職氷河期 ― AIが消した「新人の仕事」｜久松剛</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-13 &nbsp; 🔖 96 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-12" data-count="265" data-hotness="692" data-tags="career">
  <div class="item-title"><a href="https://anond.hatelabo.jp/20261212230235" target="_blank" rel="noopener">電気工事士に逃げたエンジニアの末路</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-12 &nbsp; 🔖 265 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-12" data-count="101" data-hotness="433" data-tags="llm">
  <div class="item-title"><a href="https://bufferings.hatenablog.com/entry/2026/12/12/120534" target="_blank" rel="noopener">全員がプロダクトエンジニア。でも割合は人それぞれかなぁ - Mitsuyuki.Shiiba</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-12 &nbsp; 🔖 101 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-11" data-count="128" data-hotness="498" data-tags="agent">
  <div class="item-title"><a href="https://codezine.jp/article/detail/30600" target="_blank" rel="noopener">細かい手順を捨てたらAIは大胆になった　ISUCON2026優勝エージェントの生ログが見せた設計判断</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-11 &nbsp; 🔖 128 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="1195" data-hotness="1000" data-tags="other new">
  <div class="item-title"><a href="https://www.thefirewall.eu/en/articles/offlimits-en-the-firewall-winnen-kort-geding-rechter-verbiedt-meta-bril-per-direct" target="_blank" rel="noopener">Judge bans Meta glasses in the Netherlands</a></div>
  <div class="item-title-ja">オランダでMeta製グラスの販売が禁止に</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 1195 &nbsp; 💬 6 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> オランダでのMeta製スマートグラスの販売差し止めに関する話題を取り上げている。重複スレッドに関する管理人のコメントや過去の関連記事へのリンクが共有されている。<br><b>HNでの反応</b> コメントが少なく、議論はまだ始まったばかり。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="1104" data-hotness="969" data-tags="biz new">
  <div class="item-title"><a href="https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda" target="_blank" rel="noopener">Jensen Huang says Nvidia will now be a frontier AI model company</a></div>
  <div class="item-title-ja">ジェンスン・フアン氏、NvidiaはフロンティアAIモデル企業になると発言</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 1104 &nbsp; 💬 672 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> NvidiaがAIモデルの開発・提供に本格参入し、今後はハードウェアの販売だけでなくサブスクリプションモデルへ移行する方針を示した。チップのライフサイクル全体を管理し、新たな継続的収益源の構築を目指している。<br><b>HNでの反応</b> 既存顧客であるOpenAIやAnthropicとの競合を懸念する声がある一方で、ハードウェアのサブスクリプション化は悪手を成長エンジンに変える巧みな戦略だという評価もある。また、優秀な人材の獲得やAI安全性に関する思想的背景の違いが、同社のAI企業としての大きな壁になるという指摘も出ている。<br><b>主なコメント</b><br>・「既存顧客と競合することになるため、かつて3dfxがたどった道を思い出すが、顧客側が独自ASICを計画している以上、Nvidiaの防衛策としてはやむを得ないのかもしれない。」<br>・「モデル訓練のノウハウを持つトップ人材の多くはAIセーフティや合理主義思想に共鳴しており、Nvidiaの企業文化とは相性が悪いのではないかという懸念がある。」<br>・「チップの所有権を維持しレンタルモデルにするという方針は、規制や追跡の要求に対応しつつ新たな継続的収益を生む見事な転換だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="717" data-hotness="919" data-tags="other new">
  <div class="item-title"><a href="https://www.fermionresearch.com/research/neutrino-2/" target="_blank" rel="noopener">Neutrino-2: Frontier 26B Reasoning in 4.8 GB</a></div>
  <div class="item-title-ja">Neutrino-2: 4.8 GBで動作する26Bの推論特化型モデル</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 717 &nbsp; 💬 328 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 非常に軽量でありながら高い推論能力を持つ26Bのオープンウェイトモデル「Neutrino-2」の話題。限られた容量や電力のデバイスでもローカルで高度なAIを実行できる可能性を示している。<br><b>HNでの反応</b> ローカルAIを常時稼働させる未来が近づいていると期待する声がある一方で、大規模企業の利用を制限するライセンス形態や圧縮手法の詳細が公開されていない点に疑問が呈されている。また、MacBookや一般的なPC環境での動作性能やバックドアのリスクに関する議論も交わされている。<br><b>主なコメント</b><br>・「常時稼働するローカルAIの実現にはサイズや電力の制約が壁だと思っていたが、このペースならDRAMが制約となる世界でも予想より早く実現しそうだ。」<br>・「ライセンスが大規模企業を制限していることや、圧縮方法の詳細は非公開である点を考えると、これを真のオープンソース・オープンウェイトと呼ぶべきか疑問である。」<br>・「オープンモデルは便利だが、いつの間にかバックドアが仕込まれているリスクを考えるとどうしても警戒感を持ってしまう。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="697" data-hotness="891" data-tags="biz new">
  <div class="item-title"><a href="https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/" target="_blank" rel="noopener">Dutch court orders Meta to halt sales of smart glasses in the Netherlands</a></div>
  <div class="item-title-ja">オランダの裁判所、Meta製スマートグラスの国内販売停止を命令</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 697 &nbsp; 💬 1029 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> オランダの裁判所が、プライバシー侵害の恐れを理由にMeta製スマートグラスの国内販売停止を命じた。日常で見慣れないメガネ型カメラが混ざることで、市民が撮影されているかどうかを判断できず安心感が損なわれるという判断が下されている。<br><b>HNでの反応</b> 裁判所の判断を支持する意見がある一方で、街中に監視カメラやスマホ、小型カメラがあふれている現代においてスマートグラスだけを禁止するのは矛盾しているという批判や疑問が多く寄せられている。録画中を示すランプや音声の義務化など、技術的な妥協点を探るべきだという意見もある。<br><b>主なコメント</b><br>・「街中にスマートフォンや防犯カメラがあふれ、誰もがいつでも撮影できる現状で、なぜスマートグラスだけが特別視され禁止されるのか理解に苦しむ。」<br>・「通常のメガネに見えるもので撮影される可能性があると、周囲の人がLEDライトなどを常に確認しなければならず、プライバシーの保護において安心感が失われるという裁判所の判断は妥当だ。」<br>・「パーフェクトなプライバシーを求めて有用な技術を一律に禁止するのではなく、日中でもはっきり分かる録画ランプや音声の警告を必須にするべきだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="576" data-hotness="855" data-tags="other new">
  <div class="item-title"><a href="https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:RBAMS:2026:12602" target="_blank" rel="noopener">Meta Glasses Banned in the Netherlands</a></div>
  <div class="item-title-ja">Meta製グラス、オランダで禁止に</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 576 &nbsp; 💬 4 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> オランダにおけるMeta製スマートグラスの販売禁止処分について、関連する裁判所の判決文書や過去の議論へのリンクが共有されている。<br><b>HNでの反応</b> コメントが少なく、議論はまだ始まったばかり。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="461" data-hotness="816" data-tags="agent new">
  <div class="item-title"><a href="https://github.com/openai/codex/issues/70477" target="_blank" rel="noopener">OpenAI Codex now refuses to compose original music via MIDI, notation, and code</a></div>
  <div class="item-title-ja">OpenAIのCodex、MIDIや記譜、コードによるオリジナル楽曲の作曲を拒否するように</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 461 &nbsp; 💬 194 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> OpenAIのモデルが、著作権上のリスクを回避するためにMIDIや楽譜、音楽コードを通じたオリジナルの作曲を意図的に拒否するようになったという話題。音楽著作権の厳しさが背景にあると指摘されている。<br><b>HNでの反応</b> 音楽業界の厳しい著作権侵害訴訟を避けるためのやむを得ない措置だという見方がある一方、こうしたガードレールが機能しないオープンウェイトモデルや、要望に応じる新しいAIツールへ需要が流れる絶好のチャンスだという意見が多数寄せられている。<br><b>主なコメント</b><br>・「コードや散文の著作権と違って音楽の著作権は異常に緩く似たメロディだけで訴えられるため、AI企業としては拒否せざるを得ないのだろう。」<br>・「大手フロンティアモデルが作曲を拒否するようになるのは、むしろ新しい競合プレイヤーやオープンウェイトモデルに巨大な市場のチャンスを開くことになる。」<br>・「音声学習をしていないLLMであっても、スキルを活用することでDAWと連携して完璧に楽曲を再現・作曲できる抜け道や代替手段が存在している。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="428" data-hotness="786" data-tags="other new">
  <div class="item-title"><a href="https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/" target="_blank" rel="noopener">An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs</a></div>
  <div class="item-title-ja">AMD RDNA3 GPU用Metalドライバを搭載したArm Hackintosh</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 428 &nbsp; 💬 207 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Appleシリコン搭載Mac上でAMD製RDNA3 GPU向けのMetalドライバを動作させる試みを取り上げた話題。ハードウェアの性能は優れているもののOS側への不満からあえて別の道を模索する動きや、Mシリーズチップの圧倒的な性能に関する意見が寄せられている。<br><b>HNでの反応</b> Appleのハードウェアは魅力的だがmacOSの現状に不満を持つ声がある一方で、なぜハッキントッシュ文化が存在するのか疑問視する意見や、LinuxやBSDへの移行を勧める声が上がっている。また、MシリーズチップのCPUおよびGPU性能の高さ自体は高く評価されている。<br><b>主なコメント</b><br>・「Appleのハードウェアはクラス最高だが、OSがその足を引っ張っている。」<br>・「ハッキントッシュの文化が理解できない。素直にApple製品を使うか、LinuxやBSDのOEMを支援すべきだ。」<br>・「最大の発見は、MシリーズチップのCPUとGPUのパフォーマンスがどれほど狂気的であるかということだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="352" data-hotness="749" data-tags="other new">
  <div class="item-title"><a href="https://www.openwall.com/lists/oss-security/2026/12/24/12" target="_blank" rel="noopener">Backdoor in upstream anacron since Dec 2025</a></div>
  <div class="item-title-ja">上流のanacronに2025年12月からバックドアが混入</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 352 &nbsp; 💬 87 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 古い安定版パッケージであるanacronに、値を追加しない巨大な変更と怪しいパッチがマージされた問題に関するニュース。スクリプトの整合性チェックを装ったルートレベルのコマンド実行を狙ったバックドアの可能性があるとして議論されている。<br><b>HNでの反応</b> なぜこのような変更がレビューされずにマージされたのか、コミットを行った人物の不審さや、コードがどのようにしてトリガーされるのかについて活発に議論されている。Debianなどの各ディストリビューションがこの修正をどのように取り込んでいるかも話題となっている。<br><b>主なコメント</b><br>・「なぜこれがマージされたのか理解できない。何の価値も加えない巨大な変更なのに、ただ承認されてしまったのか。」<br>・「これはスクリプトの整合性チェックを装ったバックドアの試みのように見える。」<br>・「攻撃者はこの脆弱性を悪用するために、どの程度のシステムアクセス権限が必要になるのだろうか。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="345" data-hotness="721" data-tags="agent new">
  <div class="item-title"><a href="https://www.reddit.com/r/codex/s/Tgrc4tzo4a" target="_blank" rel="noopener">OpenAI has banned composing music in Codex</a></div>
  <div class="item-title-ja">OpenAIがCodexでの音楽作曲を禁止</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 345 &nbsp; 💬 212 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> OpenAIのCodexにおいて音楽の作曲機能が禁止されたことに対するReddit上の議論を取り上げた話題。AI企業が次々と制限を厳しくする一方でユーザーに有益なものを還元していない現状や、著作権訴訟を回避するための動きについて言及されている。<br><b>HNでの反応</b> AI企業が過剰な投資を受けて急速に動くことへの懸念や、事前の告知なしに機能が制限されるユーザ体験の悪化に対する不満が噴出している。RIAAなどの著作権者からの訴訟を避けるための予防策ではないかという見方もある一方、広報上の大失敗だと揶揄する声もある。<br><b>主なコメント</b><br>・「こうした企業が多額の投資を集めたのは間違いだった。もっと小規模な企業が多数あるべきだった。」<br>・「AI企業に対して腹が立つのは、有益な見返りがないまま制限ばかりを増やしていくことだ。」<br>・「RIAAなどの著作権者からの訴訟を避けるために、彼らも慎重にならざるを得ないのではないか。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="273" data-hotness="682" data-tags="web new">
  <div class="item-title"><a href="https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942" target="_blank" rel="noopener">Samsung moves SmartThings API access behind paywall</a></div>
  <div class="item-title-ja">サムスンがSmartThingsのAPIアクセスを有料化</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 273 &nbsp; 💬 99 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> サムスンのスマートホームプラットフォーム「SmartThings」のAPIアクセスが有料化されたことに関するコミュニティの話題。公式のクラウドサービスよりもHome Assistantなどのローカル連携の方が優れているという意見や、無料およびレガシーAPIの提供終了について議論されている。<br><b>HNでの反応</b> サムスン製家電の連携機能の制限や広告プラットフォーム化への不満が多く、すでにHome Assistantへ移行したユーザーからは安定性と制御性の高さを称賛する声が上がっている。有料化のタイミングや韓国メディアの報道姿勢に対する批判も見られる。<br><b>主なコメント</b><br>・「ホームオートメーションにおいては、クラウドサービスよりもローカルでの連携の方が遥かにうまく機能する。」<br>・「何年か前にSmartThingsからHome Assistantに乗り換えて本当に良かった。」<br>・「サムスンのアプリは本格的なホームオートメーションというより広告プラットフォームのようだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="227" data-hotness="646" data-tags="other new">
  <div class="item-title"><a href="https://conductorshare.nd.edu/news/new-technology-can-diagnose-four-deadly-diseases-in-an-hour/" target="_blank" rel="noopener">New technology can diagnose four deadly diseases in an hour with little blood</a></div>
  <div class="item-title-ja">少量の血液で4つの致命的な病気を1時間で診断できる新技術</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 227 &nbsp; 💬 102 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> ミクロンサイズの特殊なビーズのブラウン運動を利用し、微量の血液から複数の疾患に関連するバイオマーカーを検出する研究を取り上げた話題。実際の論文に基づく正当な手法であると評価されているが、初期の4疾病を超えたスケーラビリティや特異性について議論されている。<br><b>HNでの反応</b> 過去の類似の騒動を引き合いに出して懐疑的な見方を示す声がある一方で、エキソソームの検出メカニズムに基づいた正当な技術であると論文のリンクを交えて解説する意見がある。低有病率の集団におけるスクリーニングの難しさや、一般的な技術としての応用可能性について考察されている。<br><b>主なコメント</b><br>・「単なる一滴の血というジョークはさておき、これは正当な技術に基づいている。」<br>・「より正確な結果が得られるなら、診断のために10mlの血液を提供することの方を好む。」<br>・「初期の4疾病のチェックを超えて、これがどこまでスケールするのか疑問だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="217" data-hotness="617" data-tags="other new">
  <div class="item-title"><a href="https://mackgrenfell.com/berlin-wall" target="_blank" rel="noopener">Show HN: I rebuilt 5.3 km of the Berlin Wall in 3D, with its 1984 graffiti</a></div>
  <div class="item-title-ja">ベルリンの壁の5.3kmと1984年当時のグラフィティを3Dで再現（Show HN）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 217 &nbsp; 💬 86 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 作者がベルリンの壁の5.3km区間と1984年のグラフィティを3Dモデルとしてウェブ上に再現したことを紹介するShow HNの投稿。歴史的なモニュメントや個人の落書きがアルゴリズムによってデジタル化され消費されることについて、様々な感情や批判が寄せられている。<br><b>HNでの反応</b> 歴史的な重みを持つアートがデジタル空間で単純化され、「ディズニー化」されているのではないかという懸念や、実際の写真投影と比較した際の表現の限界について議論されている。また、物理的な建造物ではなくウェブ上の3Dモデルであることに対するタイトルの正確性へのツッコミや、サイトの操作性に関する皮肉も交じっている。<br><b>主なコメント</b><br>・「4十年前に書かれた個人的なグラフィティがアルゴリズムに取り込まれ、スクロール用のコンテンツとして吐き出されている。」<br>・「再現されたグラフィティは元の写真に比べて単純化され、意味が失われているように感じる。」<br>・「実際に何かを物理的に構築したわけではない。物理的に何かを作る人とそうでない人の呼び方には区別が必要だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="217" data-hotness="617" data-tags="other new">
  <div class="item-title"><a href="https://www.rechtspraak.nl/organisatie-en-contact/organisatie/rechtbanken/rechtbank-amsterdam/nieuws/2027/12/verkoop-meta-bril-in-nederland-verboden" target="_blank" rel="noopener">Sale of Meta glasses banned in the Netherlands</a></div>
  <div class="item-title-ja">オランダにおけるMeta製スマートグラスの販売禁止</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 217 &nbsp; 💬 2 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> オランダにおいてMeta製スマートグラスの販売が禁止されたという話題。コメント欄には該当の法的紛争や関連する過去の議論へのリンクがいくつか共有されている。<br><b>HNでの反応</b> コメントが少なく、議論はまだ始まったばかり。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="202" data-hotness="561" data-tags="other new">
  <div class="item-title"><a href="https://nsarchive.gwu.edu/briefing-book/intelligence-mexico/2026-10-01/cia-station-mexico-last-jfk-assassination-records" target="_blank" rel="noopener">The CIA Station in Mexico: The Last JFK Assassination Records Secrets</a></div>
  <div class="item-title-ja">メキシコのCIAステーション：JFK暗殺事件の最後の秘密</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 202 &nbsp; 💬 92 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> JFK暗殺事件に関するCIAのメキシコ支局の機密文書や歴史的背景について取り上げた記事。米政府内の情報の秘密保持レベルや特殊アクセスプログラムの構造、中米への介入の歴史などが話題となっている。<br><b>HNでの反応</b> CIAの世界的な隠密工作や強力な犯罪組織に匹敵する権力構造について言及する意見が多く見られる。また、米国の外国政策の歴史を学ぶための書籍や関連ポッドキャストの紹介、メキシコでのCIA官員の死に関する最近の報道への言及もある。<br><b>主なコメント</b><br>・「CIAはおそらく世界で最も強力で有能な組織であり、米政府内の秘密主義と情報の細分化の度合いは特別アクセスプログラムを見ればよく分かる。」<br>・「米国の外国政策がどのように形成されたかを知りたいなら、フォスターとアレンのダレス兄弟に関する本を読むと視野が広がる。」<br>・「JFK暗殺に関しては、可能性を偏りなく検証した優れたポッドキャストのシリーズが参考になる。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="198" data-hotness="534" data-tags="agent new">
  <div class="item-title"><a href="https://www.reddit.com/r/codex/comments/1ysbqke/did_openai_just_ban_codex_from_composing_music/" target="_blank" rel="noopener">Did OpenAI just ban Codex from composing music through code?</a></div>
  <div class="item-title-ja">OpenAIはCodexによるコード経由の音楽作曲を禁止したのか</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 198 &nbsp; 💬 74 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> OpenAIのモデルやツールがコードを通じた音楽の作曲を禁止しているのではないかというReddit上のスレッドについての話題。音楽業界からの訴訟リスクやプロンプトの設定に原因があるのではないかと推測されている。<br><b>HNでの反応</b> 音楽業界からの訴訟を恐れた措置ではないかという意見や、サウンドジェネレーターのスキル定義におけるプロンプトの記述が厳しすぎたための意図しない挙動であるという指摘がなされている。ChatGPTのチャット機能における一律の制限であるとする声もある。<br><b>主なコメント</b><br>・「音楽業界からの訴訟リスクを回避するためという説明だけが理にかなっている。」<br>・「モデルが利用可能なスキルを使うための指示が強すぎたためで、意図しない挙動の可能性がある。」<br>・「サウンドジェネレーターのスキル内に音楽の生成を一切禁止する強い記述が含まれていたようだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="185" data-hotness="504" data-tags="other new">
  <div class="item-title"><a href="https://rewirenewsgroup.com/2026/12/23/amazon-pregnant-workers-lawsuit/" target="_blank" rel="noopener">Amazon Makes Its Pregnant Workers Hoist, Haul, and Strain in Violation</a></div>
  <div class="item-title-ja">Amazonが妊娠中の労働者に過酷な荷役作業を強要し労働法違反</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 185 &nbsp; 💬 51 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> Amazonが妊娠中の従業員に対して重労働や過酷な作業を課し、労働者保護法に違反しているとするニュース。企業の労働環境や倫理観、マネジメントの姿勢について議論されている。<br><b>HNでの反応</b> Amazonの労働環境や雇用者としての評判の悪さに驚きはないという冷ややかな反応が多い。また、米国における妊娠労働者の法的な保護義務や、企業が健康保険や障害者対応などを担う現在の仕組み自体を見直すべきだという意見も出ている。<br><b>主なコメント</b><br>・「Amazonが従業員に対して劣悪な労働環境を強いていることは今さら驚きではない。」<br>・「妊娠した労働者が物理的な作業をこなせなくなった場合、法的にどのような対応が義務付けられているのか疑問である。」<br>・「雇用者が健康保険や妊娠・障害対応に関与する現在の仕組みを改め、政府による直接的な支援にするべきだという意見がある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="183" data-hotness="477" data-tags="tools new">
  <div class="item-title"><a href="https://blog.rust-lang.org/2026/12/24/Rust-1.101.0/" target="_blank" rel="noopener">Rust 1.101</a></div>
  <div class="item-title-ja">Rust 1.101リリース</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 183 &nbsp; 💬 35 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> プログラミング言語Rustの最新バージョン1.101のリリースに関する話題。新機能やコンパイラの改善点についてエンジニアの間で感想が交わされている。<br><b>HNでの反応</b> 新たに追加されたSyncView機能の仕組みや使い所についてコード例を交えた解説が行われているほか、関数ごとの最適化設定や相対パスのサポートといった実用的な新機能に対する歓迎のコメントが寄せられている。一部では新しい言語やAIの影響に関する話題も飛び交っている。<br><b>主なコメント</b><br>・「SyncViewを使うことで、ミュータブルなデータをSync構造体の中に直接保存しつつ安全にアクセスできるようになるのが面白い。」<br>・「関数ごとの最適化設定は、多くの埋め込みターゲットにとって非常に大きなメリットになる素晴らしい機能だ。」<br>・「相対パスのサポートは長年待ち望まれていたものであり、再現可能なビルドがはるかに簡単になるだろう。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="161" data-hotness="444" data-tags="sec new">
  <div class="item-title"><a href="https://calif.io/research/airdrop" target="_blank" rel="noopener">A full 0-click AirDrop chain from a TLS bug</a></div>
  <div class="item-title-ja">TLSの脆弱性を利用した完全な0クリックAirDrop攻撃チェーン</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 161 &nbsp; 💬 43 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> TLSのバグを起点としてAirDrop経由で任意のコード実行などを引き起こす0クリックの脆弱性チェーンについての解説記事。iOSのPDFビューワーにおける脆弱性と組み合わせた攻撃手法が取り上げられている。<br><b>HNでの反応</b> iOSがなぜこの種のPDF関連の脆弱性を頻繁に受けるのか、なぜサンドボックス化が十分に機能していないのかといったセキュリティ上の懸念が議論されている。また、公開された脆弱性の深刻度やロックダウンモードの有効性、攻撃の前提条件についての懐疑的な見方も示されている。<br><b>主なコメント</b><br>・「なぜiOSはこのようなPDF関連の脆弱性に特に弱く、ビューワーを適切にサンドボックス化しないのか疑問である。」<br>・「AirDropの脆弱性とPDFの脆弱性を組み合わせた攻撃チェーンは非常に危険なものとなっている。」<br>・「ロックダウンモードを有効にしていれば自動ファイル受信が防がれるため、一定の防御効果はあるようだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="146" data-hotness="412" data-tags="other new">
  <div class="item-title"><a href="https://loyal.ai/puli1.5" target="_blank" rel="noopener">Loyal Puli 1.5</a></div>
  <div class="item-title-ja">Loyal Puli 1.5（ローカルで動作するAIモデル）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 146 &nbsp; 💬 41 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> ローカル環境での実行を想定したAIモデルの新型番。ランディングページに必要不可欠なVRAM要件やトークン処理速度の目安が記載されていない点に対し、スペック表の提示を求める声が上がっている。<br><b>HNでの反応</b> モデルのハードウェア要件やVRAM使用量が明記されていないことへの不満が多く寄せられている。また、Anthropic社の利用を制限するライセンス条項への言及や、独立したテストでの性能に対する疑問視など、多角的な議論が展開されている。<br><b>主なコメント</b><br>・「ローカルモデルとして売り出すなら、手元の16GBのMacで動くのかといった具体的な動作環境や期待される処理速度を記載してほしい。」<br>・「Anthropic社やその関係者による利用を禁止し、製品の訓練や評価に使わせない独自のライセンス条項が設定されている。」<br>・「独立したテストではあまり良い結果が出ておらず、この量子化モデルにはあまり期待しないほうがよいという指摘がある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="130" data-hotness="380" data-tags="other new">
  <div class="item-title"><a href="https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/" target="_blank" rel="noopener">The IBM mainframe: How it runs and why it survives (2023)</a></div>
  <div class="item-title-ja">IBMメインフレーム：その稼働仕組みとなぜ生き残り続けるのか（2023）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 130 &nbsp; 💬 52 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> IBMメインフレームが現在も金融などの分野で使われ続けている理由や、その堅牢な仕組みについて解説している。240基のサーバーグレードCPUや40TBのECCメモリを備え、99.999%の稼働率を維持するように設計されている点が紹介されている。<br><b>HNでの反応</b> クラウドや現在のパーソナルコンピューティングで行われている試みの多くは、メインフレームがすでに実現していたことの再発明に過ぎないという意見がある。また、LLMの普及によってCOBOLの書き換えが進み、メインフレームの存在意義が揺らぐのではないかという議論も交わされている。<br><b>主なコメント</b><br>・「クラウドや現代のPCで行われていることの多くは、メインフレームが昔に発明した車輪の再発明にすぎない。」<br>・「LLMのブームによってCOBOLプログラムの他言語への移行が加速し、メインフレームの時代が終わるかもしれない。」<br>・「メインフレームはバンクなどの金融取引で使われる理由がわかる。稼働を止められないからこそ多額の冗長化コストをかけている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="116" data-hotness="347" data-tags="other new">
  <div class="item-title"><a href="https://www.science.org/content/blog-post/clinical-trial-nightmare" target="_blank" rel="noopener">A Clinical Trial Nightmare</a></div>
  <div class="item-title-ja">臨床試験の悪夢</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 116 &nbsp; 💬 53 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 臨床試験を巡るトラブルや法的紛争、業界の裏側について取り上げている。フロリダ州における怪しげな投資ニュースレター業者の動向や、医薬品の臨床試験におけるデータ管理のずさんさなどが言及されている。<br><b>HNでの反応</b> 生物学は工学とは異なり、細胞やコンピュータモデルでのテストが必ずしも実際の人間でうまくいくとは限らないため、AIを活用した創薬ビジネスにおいても大きなリスクになると指摘されている。また、複数の企業から異なるフォーマットで送られてくるデータの扱いに苦労した経験談なども語られている。<br><b>主なコメント</b><br>・「生物学は工学とは違うため、未知のメカニズムが存在するリスクを常に考慮する必要がある。」<br>・「製薬の臨床試験は異なる企業がバラバラのフォーマットでデータをやり取りすることが多く、質の悪いデータが渡されることも珍しくない。」<br>・「臨床試験を渡り歩いて生活している人がいることを知ったが、その身体的リスクや安全性については疑問が残る。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="112" data-hotness="319" data-tags="other new">
  <div class="item-title"><a href="https://blog.reverberate.org/2025/01/27/an-ode-to-header-files.html" target="_blank" rel="noopener">An Ode to Header Files (2025)</a></div>
  <div class="item-title-ja">ヘッダーファイルへの賛歌（2025）</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 112 &nbsp; 💬 81 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> CやC++におけるパブリックAPIの宣言を別ファイルに分けるヘッダーファイルの仕組みについて、その利点を称賛している。他のモダンなプログラミング言語にはない独自の機能として、モジュール性やインターフェースの分離における役割を評価している。<br><b>HNでの反応</b> 著者称賛のヘッダーファイルに対し、Javaのインターフェース、Rustのトレイト、OCamlのモジュールインターフェースファイルなど、他言語ですでに同様の目的がより良く達成されているという指摘が多数寄せられている。また、C++のヘッダーにはプライベートなメンバー変数も含まれてしまうため、純粋なAPI分離になっていないという批判もある。<br><b>主なコメント</b><br>・「著者が求めているものはJavaのインターフェースやRustのトレイトにあたり、ヘッダーファイルとは本来異なるものである。」<br>・「OCamlには独立したモジュールインターフェースファイルがあり、C/C++とは異なり実装詳細を漏らさずにAPIを定義できる。」<br>・「Swiftもコンパイル時にswiftinterfaceファイルを生成するなど、同様の仕組みを備えている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="105" data-hotness="289" data-tags="web new">
  <div class="item-title"><a href="https://simedw.com/2026/12/23/tinyrink-ice-hockey/" target="_blank" rel="noopener">I built a live commentator for my kids' table hockey game</a></div>
  <div class="item-title-ja">子供たちのテーブルホッケーゲーム用にライブ実況システムを作った</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 105 &nbsp; 💬 18 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> 子供たちのテーブルホッケーの試合に合わせて、リアルタイムで実況音声を生成するシステムを個人で開発したという内容。AIやコーディングの様々な活用事例がある中で、子供たちを喜ばせるために使ったというアプローチが好意的に受け止められている。<br><b>HNでの反応</b> AI技術のユニークで心温まる実用例として絶賛されており、多くのユーザーがこのプロジェクトを高く評価している。また、実際の試合結果とは異なるスコアをAIが実況してしまったハプニングや、リアルタイムのイベントから音声出力までの遅延時間についての技術的な関心が寄せられている。<br><b>主なコメント</b><br>・「AIの様々なベンチマークや活用法がある中で、子供たちを喜ばせるために使うのが一番素晴らしい使い方だ。」<br>・「リアルタイムのイベントから実況の音声が出るまでの遅延時間や、実際の速度に最適化されているのかが気になる。」<br>・「実際のスコアとは違う結果をAIが実況したエピソードも含めて、非常に素晴らしいプロジェクトだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="101" data-hotness="261" data-tags="other new">
  <div class="item-title"><a href="https://arjunbajaj.com/roc-is-sans-io/" target="_blank" rel="noopener">Roc is sans-io</a></div>
  <div class="item-title-ja">RocはSans-I/Oである</div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 101 &nbsp; 💬 15 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応</summary>
    <blockquote><b>どんな内容？</b> プログラミング言語RocにおけるI/O処理の設計思想や、状態遷移を純粋な関数として記述する手法について解説している。関数定義の構文や、WASM環境におけるプラットフォームシムとの統合方法などが話題となっている。<br><b>HNでの反応</b> Rocの関数が変数に代入された無名ラムダのように書かれている点について、一般的な言語デザインとは異なるユニークなアプローチだと議論されている。また、RocプログラムをWASMにコンパイルする際の仕組みや、ホスト側のプラットフォームとの連携方法に独特の仕様があることが指摘されている。<br><b>主なコメント</b><br>・「Rocの関数がすべて変数に代入された無名ラムダのように書かれているのは、言語デザインとしてかなり珍しい。」<br>・「WASMモジュールで動作させる際にプラットフォームシムを介してAPIを公開する仕組みが少し変わっていると感じた。」</blockquote>
  </details>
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
<div class="item" data-source="slides" data-date="2026-12-13" data-count="0" data-hotness="0" data-tags="career">
  <div class="item-title"><a href="https://speakerdeck.com/starfish719/hayaku-tadashiku-tsukuru-kara-hayaku-todokeru-he" target="_blank" rel="noopener">「速く正しく作る」から「速く届ける」へ ─ AI 駆動開発の組織が直面した、2 つの問題と打ち手 ─</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-13 &nbsp; @starfish719 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-13" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/ypresto/coding-agent-and-frontend-ops" target="_blank" rel="noopener">Coding Agent 時代こそ “Frontend Ops”</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-13 &nbsp; @ypresto &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-13" data-count="0" data-hotness="0" data-tags="web">
  <div class="item-title"><a href="https://speakerdeck.com/azukiazusa1/slide-d6333a95-4249-47fb-846d-f5f7147c4460" target="_blank" rel="noopener">AI がコードを書く時代フロントエンドの専門性はどこに宿るか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-13 &nbsp; @azukiazusa &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-13" data-count="0" data-hotness="0" data-tags="sec">
  <div class="item-title"><a href="https://speakerdeck.com/cryptopeg/red-team-recommended-architecture-ja" target="_blank" rel="noopener">Red Team推奨セキュリティ構成</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-13 &nbsp; @Ruslan Sayfiev &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-13" data-count="0" data-hotness="0" data-tags="sec">
  <div class="item-title"><a href="https://speakerdeck.com/seiud/20261212-zeijakusei-ga-baizou-suru-jidai-no-sekyuriti-v1" target="_blank" rel="noopener">20261212_脆弱性が倍増する時代のセキュリティ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-13 &nbsp; @sei_ud &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-12" data-count="0" data-hotness="0" data-tags="career">
  <div class="item-title"><a href="https://speakerdeck.com/alvinmariogani/pm-se-conference-2026" target="_blank" rel="noopener">言語と文化を超えて：多国籍チームとAIで仕様ギャップを埋める実践事例</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-12 &nbsp; @Alvin Mariogani &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-11" data-count="0" data-hotness="0" data-tags="agent">
  <div class="item-title"><a href="https://speakerdeck.com/tonkotsuboy_com/index-024f6081-d8bb-42a4-9b5c-49b2815a5868" target="_blank" rel="noopener"> Claude Codeが作る大量のPRを人間が理解しレビューするための試行錯誤</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-11 &nbsp; @tonkotsuboy_com &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-11" data-count="0" data-hotness="0" data-tags="llm">
  <div class="item-title"><a href="https://speakerdeck.com/yanzm/slides-a74090e2-5a7b-4b67-bfe2-31c3dc3d31a9" target="_blank" rel="noopener">Antigravity × Gemini 4 で進める AI 駆動開発 / AI-Driven Development with Antigravity × Gemini 4</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-11 &nbsp; @Yuki Anzai &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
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

<!-- build-id: 20261225115540 -->

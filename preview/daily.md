---
layout: post
title: "[TEST] 2026-12-24 : ニュース"
date: 2026-12-24 15:06:00 +0900
permalink: /preview/daily/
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
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="48" data-hotness="666" data-tags="infra new">
  <div class="item-title"><a href="https://zenn.dev/yusuga/articles/macos-self-hosted-runner-user" target="_blank" rel="noopener">普段使っている Mac に CI 用のユーザを作り、裏で GitHub Actions の self-hosted runner を動かす</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 48 &nbsp; @yusuga &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="44" data-hotness="611" data-tags="web new">
  <div class="item-title"><a href="https://zenn.dev/progate/articles/when-to-use-wasm" target="_blank" rel="noopener">その処理 wasm で書く？ JS で書く？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 44 &nbsp; @Godai Hori &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-23" data-count="31" data-hotness="415" data-tags="infra new">
  <div class="item-title"><a href="https://zenn.dev/google_cloud_jp/articles/ddee2b440b5eff" target="_blank" rel="noopener">Google Cloud の FDE について紹介</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-23 &nbsp; ❤️ 31 &nbsp; @Issei Nakamura &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="79" data-hotness="823" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop" target="_blank" rel="noopener">本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 79 &nbsp; @mpyw &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="76" data-hotness="808" data-tags="web new">
  <div class="item-title"><a href="https://zenn.dev/iototaku/articles/deb065a8ddb58a" target="_blank" rel="noopener">さようならRails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 76 &nbsp; @iototaku &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="68" data-hotness="788" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/95942e48e245bf" target="_blank" rel="noopener">マネージャー兼エンジニアが、Chief of Staffを置いたら並列作業が楽になった話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 68 &nbsp; @Ryo Katsuma &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="62" data-hotness="757" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/0795f69b112afd" target="_blank" rel="noopener">越境が大事っぽいけどむずい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 62 &nbsp; @kim_lvgs &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="61" data-hotness="743" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/emuni/articles/workflow-improvement-kun-agent-cli" target="_blank" rel="noopener">Claude Code・Codex との壁打ちで業務フローを図にし、改善の打ち手を作る「業務改善くん」を作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 61 &nbsp; @まさぴょん🐱 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="41" data-hotness="594" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/my_vision/articles/62811e649f3912" target="_blank" rel="noopener">PdMのロールを担いたいエンジニアがやるべきこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 41 &nbsp; @sukechannnn &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="35" data-hotness="521" data-tags="other new">
  <div class="item-title"><a href="https://zenn.dev/gemcook/articles/0b31c3cfee8d0c" target="_blank" rel="noopener">もはや戸籍以外全部漏れてそうなので、話題の「treg.to」で自分のXとGmailを掘ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 35 &nbsp; @めい &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="32" data-hotness="430" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/sdb_blog/articles/ai-politeness-persona" target="_blank" rel="noopener">AIには「失礼に頼んだほうがいい説」「専門家だと名乗らせた方がいい説」今のClaudeで確かめてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 32 &nbsp; @yazaki0211 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="30" data-hotness="364" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/softbank/articles/8444a998cae1b3" target="_blank" rel="noopener">Gemini agent を使って迷惑メールを分析・レポート化を自動化してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 30 &nbsp; @K.Nakamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="29" data-hotness="349" data-tags="tools new">
  <div class="item-title"><a href="https://zenn.dev/zozotech/articles/015c191f0ae8b8" target="_blank" rel="noopener">型チェック・Lint・整形をRust製に替えたら、検査時間が6分から1分半になった話（tsrs・Oxlint・Oxfmt）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 29 &nbsp; @さっと &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="29" data-hotness="349" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/dmmdata/articles/6d5f2751d78780" target="_blank" rel="noopener">データアナリストがAIを使って分析している所感（2026年12月バージョン）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 29 &nbsp; @hanata &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="26" data-hotness="244" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/xtm_blog/articles/inhouse-coding-agent-now" target="_blank" rel="noopener">開発パイプラインと内製コーディングエージェントの現在</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 26 &nbsp; @laiso &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="141" data-hotness="924" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/ubie_dev/articles/38c9bbda6bac75" target="_blank" rel="noopener">脆弱性対応を自律的に行うSecurity Factoryを構築する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 141 &nbsp; @Yuku Kotani &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="38" data-hotness="552" data-tags="web">
  <div class="item-title"><a href="https://zenn.dev/tanukiring/articles/80e320929ca19a" target="_blank" rel="noopener">現役ゲームプログラマーが見て「おっ」となるポートフォリオ、ならないポートフォリオ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 38 &nbsp; @たぬきりん堂 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="34" data-hotness="507" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/588e00d307a531" target="_blank" rel="noopener">プロダクトエンジニアは、どこまで仕様を決めていいのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 34 &nbsp; @liao &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="33" data-hotness="481" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/d3a23f94d49e63" target="_blank" rel="noopener">2026年のLLM系論文私的5選</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 33 &nbsp; @mikio &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="33" data-hotness="481" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/dalab/articles/bbe19ede6ee404" target="_blank" rel="noopener">パレート最適化で「通勤しやすく、家賃が安く、買い物や移動に困らない」理想の居住駅を探してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 33 &nbsp; @Haruka Hayakawa &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="28" data-hotness="298" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/kobao/articles/5c52099a7e5fd2" target="_blank" rel="noopener">AIエージェントに酒を飲ませてからbot開発させるとbotの成績が向上する? (アルハラ駆動開発)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 28 &nbsp; @shiokara_botter &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-20" data-count="283" data-hotness="985" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/indigo_san/articles/dpop-instead-of-bearer" target="_blank" rel="noopener">Authorization: Bearer を書くのをやめて、DPoPを使おう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-20 &nbsp; ❤️ 283 &nbsp; @yutotuy &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-20" data-count="34" data-hotness="507" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/neoai/articles/0f11b8e0eadbb5" target="_blank" rel="noopener">MetaのMuse Glimmer 1.5をRTX PRO 6000で動かしてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-20 &nbsp; ❤️ 34 &nbsp; @Masaki Otsuki &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="97" data-hotness="874" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/suzuki_hoge/articles/2026-12-rattle-789368b8d8c061" target="_blank" rel="noopener">Anthropic が発表した新言語 Rattle が気になったので覗いてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 97 &nbsp; @ほげさん &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="80" data-hotness="836" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/nuits_jp/articles/2026-12-19-echo-show-5-muse" target="_blank" rel="noopener">Amazon Echoの中にMuseを住ませる方法</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 80 &nbsp; @Atsushi Nakamura &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="59" data-hotness="729" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/gorugoo/articles/fe963211a08f90" target="_blank" rel="noopener">VPNをプロトコルレベルで理解する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 59 &nbsp; @GoRuGoo &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="36" data-hotness="536" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/edash_tech_blog/articles/5f6726b16ffd0c" target="_blank" rel="noopener">複数プロジェクトを並行で回すときに意識していたこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 36 &nbsp; @imue &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="31" data-hotness="415" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/9me/articles/a56f10b524878f" target="_blank" rel="noopener">人に見せるREADMEをもっとリッチにしよう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 31 &nbsp; @kume &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-19" data-count="31" data-hotness="415" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/gekal/articles/digital-agency-ai-driven-development-guidebook" target="_blank" rel="noopener">デジタル庁「AI駆動開発実践ガイドブック」（DS-930）を整理する</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-19 &nbsp; ❤️ 31 &nbsp; @gekal &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="122" data-hotness="902" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/choimake/articles/ai-dev-cognitive-load-tips" target="_blank" rel="noopener">AI駆動開発の認知負荷を下げるために自分がやっている工夫</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 122 &nbsp; @choimake &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="89" data-hotness="855" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/softbank/articles/8263621ebd895d" target="_blank" rel="noopener">新登場『Gemini agent』を実機検証！自律実行・承認フロー・管理コンソールまで徹底解説</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 89 &nbsp; @Yuto Nagayama &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="58" data-hotness="715" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/atamaplus/articles/04f7cca0ef37b0" target="_blank" rel="noopener">Claude Code Projectsにすべての作業を移して、ターミナルでClaude Codeを起動しなくなった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 58 &nbsp; @yutake27 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="54" data-hotness="698" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/hacobu/articles/a072cd829f43cd" target="_blank" rel="noopener">入社 2 か月、AI 駆動開発の認知負荷とどう付き合ってきたか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 54 &nbsp; @kackey &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="50" data-hotness="681" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/yu_yukk_y/articles/9905be6b8956ef" target="_blank" rel="noopener">「お前のそれは絶対に売れない」個人開発をリリースしたら営業職の友達に2時間説教された話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 50 &nbsp; @ゆっきー。 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="48" data-hotness="666" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/99358abbdbb87f" target="_blank" rel="noopener">ECS Fargate の踏み台に移行した話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 48 &nbsp; @Gardener &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="48" data-hotness="666" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/noetra_techblog/articles/090c0938ed32b7" target="_blank" rel="noopener">大規模言語モデル(Noetra-226B-A20)の開発：事後学習と生成の高速化</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 48 &nbsp; @Noetra開発戦略室 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="33" data-hotness="481" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/mediba/articles/bda41840a0f52f" target="_blank" rel="noopener">ローカルLLMのコーディングエージェントを試してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 33 &nbsp; @mdbr92 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="27" data-hotness="259" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/port_inc/articles/322c17e0690a14" target="_blank" rel="noopener">イラストシステムをClaudeでツール化して、任せたこと、任せなかったこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-18 &nbsp; ❤️ 27 &nbsp; @kon &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="294" data-hotness="1000" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/pandanoir/articles/payment-token-official-name" target="_blank" rel="noopener">その個人情報、手放せます。住所を持たずに配送できる設計</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 294 &nbsp; @クロパンダ &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="65" data-hotness="772" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/aqyuki/articles/2026-go-tech-stack" target="_blank" rel="noopener">今年使ったGo周りの技術スタック</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 65 &nbsp; @しろね &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="46" data-hotness="626" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/peoplex_blog/articles/github-pr-artifacts" target="_blank" rel="noopener">GitHub の新機能 PR artifacts を色々試してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 46 &nbsp; @Aki 🚀 Product Engineer @ PeopleX &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="41" data-hotness="594" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/satto_workspace/articles/fb42320d69f5d6" target="_blank" rel="noopener">AI時代、エンジニアは何を勉強すればいいのか？ジュニア目線で語ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 41 &nbsp; @Ryuki Teraji &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="39" data-hotness="566" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/sumasate_tec/articles/learn-rdb-storage-management" target="_blank" rel="noopener">自作RDBで学ぶストレージ管理</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 39 &nbsp; @スマサテ株式会社 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="33" data-hotness="481" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/usuginu/articles/65cf9d5d3133e3" target="_blank" rel="noopener">私の結婚披露宴と脅威分析とリスクマネジメント</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 33 &nbsp; @うすぎぬ &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="31" data-hotness="415" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/edash_tech_blog/articles/4b0733d74d3ffe" target="_blank" rel="noopener">全 PR を人間がレビューするのはやめた ― PR 自動承認率 68% を実現した 3 つの仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 31 &nbsp; @iakito &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="29" data-hotness="349" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/nanasess/articles/cloudflare-mcp-claude" target="_blank" rel="noopener">Cloudflare 公式 MCP サーバーを Claude につないで、不正アクセスの調査を一度の質問で済ませる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 29 &nbsp; @Kentaro Ohkouchi &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="29" data-hotness="349" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/bocek/articles/037e2b8c79b53c" target="_blank" rel="noopener">平成13年生まれの僕が、赤ちゃんの時にChatGPTを作るなら</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 29 &nbsp; @OhVIton &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="28" data-hotness="298" data-tags="infra">
  <div class="item-title"><a href="https://zenn.dev/aishift/articles/4cca1dab7c3ee6" target="_blank" rel="noopener">HCP Terraform のインシデントを受けて、やっておいて良かったこと、やっておけば良かったこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 28 &nbsp; @KEY60228 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="28" data-hotness="298" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/dc7444d3bfb33e" target="_blank" rel="noopener">疲れを知らないAIエージェントに置いていかれないために、任せる前に考えていること</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 28 &nbsp; @umeno &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="26" data-hotness="244" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/dress_code/articles/designing-the-gaps-between-states" target="_blank" rel="noopener">システムが壊れるのは「状態」ではなく「あいだ」だった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 26 &nbsp; @ないとー &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="212" data-hotness="972" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/Michinosuke/items/beec25c79b2183e32cb9" target="_blank" rel="noopener">技術者倫理のないバイブコーダー増えすぎじゃないですか？？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 212 &nbsp; @Michinosuke &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="88" data-hotness="871" data-tags="ml">
  <div class="item-title"><a href="https://qiita.com/lychee1223_Lab/items/1943231ecbc4fce68268" target="_blank" rel="noopener">誰も教えてくれない論文執筆・学会発表の「暗黙知」リスト</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 88 &nbsp; @lychee1223_Lab &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="21" data-hotness="507" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/ta-ito0611/items/16e9df0af3c04e80c1e9" target="_blank" rel="noopener">生成 AI の使いすぎ、Google Cloud ではどう防ぐ? 気づく・止める・絞るで整理した</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 21 &nbsp; @ta-ito0611 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="20" data-hotness="466" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/k-morita412/items/6d884d56d294f862b146" target="_blank" rel="noopener">Amazon Bedrock で、モデルごとに「入出力が AWS 側に保持されるか」を確かめる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 20 &nbsp; @k-morita412 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="15" data-hotness="333" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/shahin0809/items/b04aaa2ec79974aa4eac" target="_blank" rel="noopener">AI が書いたコード、何を根拠に信じる？ PDD Kit で送料バグを証明してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 15 &nbsp; @shahin0809 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="5" data-hotness="131" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/377c074103e6ca2b24d7" target="_blank" rel="noopener">工程ステータスの誤更新を防ぐ：遷移表・ロール・楽観ロックを少ない行数で実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 5 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="32" data-hotness="667" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/hikarunwwwwwwwwwwwwwwww/items/45b3ebffb97b6cfc0f46" target="_blank" rel="noopener">開発以外でバリューを出す</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 32 &nbsp; @hikarunwwwwwwwwwwwwwwww &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="31" data-hotness="628" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/n0gu/items/be15bf4761d4e8e35556" target="_blank" rel="noopener">社会人になっても勉強のやり方を教わっている話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 31 &nbsp; @n0gu &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="30" data-hotness="607" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/2456b6a79bdca11a61b1" target="_blank" rel="noopener">【New Relic】わざと暴走させたBedrockに4分で気づけた！直すとコストは約91%減</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 30 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="25" data-hotness="556" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/miyakawa38/items/6002e1b9a20a78294b1e" target="_blank" rel="noopener">Playwright でテスト中のURL遷移をfixtureで監視するには</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 25 &nbsp; @miyakawa38 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="22" data-hotness="529" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/kaz--sa/items/8d2a2725e68023c8fccf" target="_blank" rel="noopener">正解がないなんて、と思っていたけど</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 22 &nbsp; @kaz--sa &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="21" data-hotness="507" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/Exastro-community/items/45348f27084ce7543656" target="_blank" rel="noopener">ExastroのAIアシスタントに任せたAnsible Playbookを画面から緊急停止する仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 21 &nbsp; @Exastro-community &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="20" data-hotness="466" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/na-tamura/items/1242411266c28978f5a3" target="_blank" rel="noopener">【本気で学ぶOCI】うちのアクアリウムにSelect AI Agentの飼育係を導入した</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 20 &nbsp; @na-tamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="18" data-hotness="421" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/touka-io/items/9eb295532a2c81cd3b50" target="_blank" rel="noopener">NixOS: AI時代の宣言型環境管理</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 18 &nbsp; @touka-io &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="17" data-hotness="361" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/na-tamura/items/5052fb5987ae24203afa" target="_blank" rel="noopener">【本気で学ぶOCI】APEXlangで相模湾のアクアリウムを作ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 17 &nbsp; @na-tamura &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="13" data-hotness="267" data-tags="agent">
  <div class="item-title"><a href="https://qiita.com/t0hara/items/0aa155c9add2c6bf0a36" target="_blank" rel="noopener">Claude Codeへの訂正をCLAUDE.mdに育てる — transcriptから暗黙知を拾う仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 13 &nbsp; @t0hara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="240" data-hotness="1000" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/Blacpans/items/3abd99d4c08bfda86917" target="_blank" rel="noopener">読んだら♡を送りませんか、というご提案</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 240 &nbsp; @Blacpans &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="38" data-hotness="736" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/mattsershaw/items/ddb02fc8f4e9f05c7185" target="_blank" rel="noopener">Stripeでのカード決済とサブスク実装時の仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 38 &nbsp; @mattsershaw &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="36" data-hotness="713" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/shoki_takahashi_bd/items/4af338b65b75ac79f7fe" target="_blank" rel="noopener">バンドマン採用でエンジニアになってみた件について</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 36 &nbsp; @shoki_takahashi_bd &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="35" data-hotness="693" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/satoko28/items/f18107f63bd8b4b27e7e" target="_blank" rel="noopener">AIに疎い私が『Muse』を始めてみたらどハマリした話🎄</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 35 &nbsp; @satoko28 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="32" data-hotness="667" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/shinnosuke_takami/items/562185b04f6402886e8e" target="_blank" rel="noopener">AI年表2026</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 32 &nbsp; @shinnosuke_takami &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="28" data-hotness="583" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/0e5c5ce7046fd46463aa" target="_blank" rel="noopener">【OCI】東京⇔大阪の遅延は約8.7ms！RPCでつないで公式ダッシュボードと比べてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 28 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="9" data-hotness="187" data-tags="web">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/8f1d8c557c82f3d95e82" target="_blank" rel="noopener">共有APIキーをやめる第一歩：FastAPIでAIエージェントごとの短命トークンと監査ログを作る</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 9 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-20" data-count="41" data-hotness="760" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/Ai-Fukiharu/items/cde254b9f120199788ba" target="_blank" rel="noopener">GitHub Copilotのエージェント・スキルを作って分かった、大切なこと</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-20 &nbsp; 👍 41 &nbsp; @Ai-Fukiharu &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-20" data-count="18" data-hotness="421" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/fukagawahiroki/items/7538993e715464c27d48" target="_blank" rel="noopener">Gemini Decision 2 と生成モデル、問い合わせの振り分けで比べたら速さ19倍・料金30分の1だった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-20 &nbsp; 👍 18 &nbsp; @fukagawahiroki &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-20" data-count="15" data-hotness="333" data-tags="ml new">
  <div class="item-title"><a href="https://qiita.com/ymdtkops/items/e13ed49ebd3251f0e9b5" target="_blank" rel="noopener">【OCIで考えるデータレジリエンス④】バックアップは「取れている」だけでなく「戻せる」まで ― ZRCVと導入事例で考える</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-20 &nbsp; 👍 15 &nbsp; @ymdtkops &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-20" data-count="11" data-hotness="237" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/fb03a1bb528ec8771d3d" target="_blank" rel="noopener">OpenAI SDKのリトライ重複で料金が掛け算になる問題を、呼び出し予算で止める</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-20 &nbsp; 👍 11 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-19" data-count="87" data-hotness="852" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/iwata_at/items/1942de7dd1d55529b29c" target="_blank" rel="noopener">AIが書く時代、エンジニアの仕事は「読んで責任を持つこと」になった</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-19 &nbsp; 👍 87 &nbsp; @iwata_at &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-19" data-count="11" data-hotness="237" data-tags="tools">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/11df1f80ea044f936ae4" target="_blank" rel="noopener">pandasとSQLiteで複数Excelの二重集計を防ぐ取り込み設計と実装例</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-19 &nbsp; 👍 11 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-17" data-count="152" data-hotness="929" data-tags="career">
  <div class="item-title"><a href="https://qiita.com/oyashimi_c/items/82b7c66f88d19788bbb9" target="_blank" rel="noopener">シマウマってバーコードリーダーで読み取れるのでは...?</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-17 &nbsp; 👍 152 &nbsp; @oyashimi_c &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-17" data-count="47" data-hotness="789" data-tags="ml">
  <div class="item-title"><a href="https://qiita.com/yhara-222/items/f519eb6049dfc38dc8c0" target="_blank" rel="noopener">謝罪（大嘘）ロボット &quot;御免田礼二&quot;</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-17 &nbsp; 👍 47 &nbsp; @yhara-222 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-16" data-count="14" data-hotness="291" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/evesquare/items/c8035421d201719a58e8" target="_blank" rel="noopener">Google ADKを触ってみたら、Python1ファイルでAIエージェントが動いた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-16 &nbsp; 👍 14 &nbsp; @evesquare &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-14" data-count="18" data-hotness="421" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/sanshi/items/2f7bdb88b44b918c05e8" target="_blank" rel="noopener">マネージャーからスペシャリストにキャリアチェンジしたはなし</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-14 &nbsp; 👍 18 &nbsp; @sanshi &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="96" data-hotness="395" data-tags="tools new">
  <div class="item-title"><a href="https://levtech.jp/media/detail_999/" target="_blank" rel="noopener">「有償化は考えてない」はずの世界標準ソフト「CrystalDisk」作者が会社を作った理由 - レバテックLAB</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 96 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="90" data-hotness="343" data-tags="llm new">
  <div class="item-title"><a href="https://tech.iimon.co.jp/entry/2026/12/24" target="_blank" rel="noopener">約3年ぶりに職場復帰したら、AIがコードを書いていた〜AI時代のエンジニアの価値とは〜 - iimon TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 90 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="392" data-hotness="966" data-tags="llm new">
  <div class="item-title"><a href="https://note.com/ikora/n/n690011fc49a1" target="_blank" rel="noopener">さてエンジニアというものが吹っ飛んだわけだが｜だいち | GENSHI AI</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 392 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="299" data-hotness="901" data-tags="llm new">
  <div class="item-title"><a href="https://news.ltn.com.tw/news/world/breakingnews/5680503" target="_blank" rel="noopener">AI毛澤東大跳〈INMU KING〉 遭中國全面封殺 - 國際 - 自由時報電子報</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 299 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="244" data-hotness="863" data-tags="other new">
  <div class="item-title"><a href="https://pc.watch.impress.co.jp/docs/news/2167342.html" target="_blank" rel="noopener">急成長の「Muse」、気になるマネタイズは後回し。Metaが語った日本戦略</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 244 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="213" data-hotness="806" data-tags="sec new">
  <div class="item-title"><a href="https://engineers.ntt-west.co.jp/entry/2026/12/23/093000" target="_blank" rel="noopener">セキュリティグループの制御をすり抜ける通信 ― DNSを介した情報漏えいリスクと対策の検証 - NTT WEST Engineers' Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 213 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="213" data-hotness="806" data-tags="infra new">
  <div class="item-title"><a href="https://blogs.networld.co.jp/entry/2026/12/22/162514" target="_blank" rel="noopener">インフラエンジニアのためのCloudflare入門 - ネットワールド らぼ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 213 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="197" data-hotness="753" data-tags="llm new">
  <div class="item-title"><a href="https://japan.cnet.com/article/35256826/" target="_blank" rel="noopener">文章の要約にAIをほとんど使わない生徒、ほぼ毎日使う生徒より読解力で平均60点高く　因果は断定できず</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 197 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="176" data-hotness="698" data-tags="biz new">
  <div class="item-title"><a href="https://www.47news.jp/15423754.html" target="_blank" rel="noopener">【速報】アップル天気予報は無許可か、気象庁指摘</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 176 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="159" data-hotness="643" data-tags="tools new">
  <div class="item-title"><a href="https://tech-blog.optim.co.jp/entry/2026/12/23/100000" target="_blank" rel="noopener">Playwright の E2E テストの整備を通して気づいた、ハーネスエンジニアリングの大切さ - OPTiM TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 159 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="153" data-hotness="617" data-tags="other new">
  <div class="item-title"><a href="https://togetter.com/li/2788100" target="_blank" rel="noopener">『動物のお医者さん』の名台詞は、もはや「ごん、おまえだったのか」「メロスは激怒した」と同レベルの教養なので元ネタを説明する必要すらない。このカシオミニを賭けてもいい。</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 153 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="123" data-hotness="531" data-tags="llm new">
  <div class="item-title"><a href="https://www.eisbahn.jp/yoichiro/2026/12/web_and_generative_ai_in_2026.html" target="_blank" rel="noopener">生成AI時代にウェブは本当に終わるのか？ 2026年末の現在地 | 天使やカイザーと呼ばれて</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 123 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="122" data-hotness="506" data-tags="other new">
  <div class="item-title"><a href="https://togetter.com/li/2788288" target="_blank" rel="noopener">おっ毒水売ってんじゃん、好きなんだよな毒水「ちょうど耐性つけたいと思ってたし助かるな」「これ間違えようない字だよね？」</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 122 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="96" data-hotness="395" data-tags="llm new">
  <div class="item-title"><a href="https://japan.cnet.com/article/35256899/" target="_blank" rel="noopener">Anthropic、すでに社内AIの制御が難しくなっている恐れ　METRが指摘</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 96 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="90" data-hotness="343" data-tags="career new">
  <div class="item-title"><a href="https://note.com/usakurai/n/nd0c96e338cf8" target="_blank" rel="noopener">AI時代のキャリア戦略はスペシャリストかジェネラリストか｜u</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 90 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="88" data-hotness="293" data-tags="ml new">
  <div class="item-title"><a href="https://japan.cnet.com/article/35256868/" target="_blank" rel="noopener">人型ロボット400台が24時間ひたすら皿洗いする施設　米企業が公開--その目的とは</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 88 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="364" data-hotness="937" data-tags="career">
  <div class="item-title"><a href="https://kawasin73.hatenablog.com/entry/2026/12/22/073327" target="_blank" rel="noopener">2 年後自分の仕事はもうないかもしれない - kawasin73のブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 364 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="244" data-hotness="863" data-tags="web new">
  <div class="item-title"><a href="https://automaton-media.com/articles/newsjp/20261223-486541/" target="_blank" rel="noopener">5年かけたゲームを模倣され「AIなら20分、あなたの5年は無駄」と煽られた開発者が悲しみの引退表明。相次ぐ誹謗中傷、もうゲーム作りを楽しめない - AUTOMATON</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 244 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-22" data-count="137" data-hotness="562" data-tags="agent">
  <div class="item-title"><a href="https://tech-blog.tabelog.com/entry/advent-calendar-20261222" target="_blank" rel="noopener">Claude Code のスキルとエージェントを育てた 9 か月 ― レビューから自動開発まで - Tabelog Tech Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-22 &nbsp; 🔖 137 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-21" data-count="120" data-hotness="481" data-tags="web">
  <div class="item-title"><a href="https://kouki.hatenadiary.com/entry/2026/12/21/082631" target="_blank" rel="noopener">Apple Developer Programの年会費で、こんなに使える - Lento con forza</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-21 &nbsp; 🔖 120 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-21" data-count="115" data-hotness="454" data-tags="tools">
  <div class="item-title"><a href="https://www.publickey1.jp/blog/26/jetbrainsidejetbrains_focusai.html" target="_blank" rel="noopener">JetBrains、既存IDE製品群の後継となる「JetBrains Focus」発表。基本無料ですべてのプログラミング言語に対応、AIエージェント標準搭載</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-21 &nbsp; 🔖 115 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-20" data-count="179" data-hotness="723" data-tags="tools">
  <div class="item-title"><a href="https://blog.magnolia.tech/entry/2026/12/20/212548" target="_blank" rel="noopener">『バッチアプリケーション設計の原則』を読んだ - Magnolia Tech</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-20 &nbsp; 🔖 179 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-20" data-count="164" data-hotness="669" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/neko3cs/articles/formal-spec-verification-tools-comparison" target="_blank" rel="noopener">仕様検証に使う形式言語を比較してみた（Z3 / Quint / Alloy / Lean 4 ほか全17種）</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-20 &nbsp; 🔖 164 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-20" data-count="144" data-hotness="589" data-tags="other">
  <div class="item-title"><a href="https://touchlab.jp/2026/12/3coins-sub-monitor-switchbot-sensors/" target="_blank" rel="noopener">【第3回】3COINSの「スマホ用サブモニター」で5台のSwitchBotセンサーをまとめて表示してみた | Touch Lab - タッチ ラボ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-20 &nbsp; 🔖 144 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-19" data-count="456" data-hotness="1000" data-tags="llm">
  <div class="item-title"><a href="https://note.com/fresh_kiwi2408/n/nb4332c4e27f4" target="_blank" rel="noopener">「いかにもAI漫画」から脱却する。ChatGPT（Codex）と会話するだけで漫画がまるごと作れる制作キットと完全ガイド｜てけてけ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-19 &nbsp; 🔖 456 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-19" data-count="100" data-hotness="421" data-tags="llm">
  <div class="item-title"><a href="https://note.com/shi3zblog/n/nc89b903e0829" target="_blank" rel="noopener">エージェンティックAIは、どうやって他のPCに侵入するか?【クローズアップ現代】｜shi3z</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-19 &nbsp; 🔖 100 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-22" data-count="67" data-hotness="258" data-tags="agent">
  <div class="item-title"><a href="https://kikkakeagent.co.jp/column/report/11892" target="_blank" rel="noopener">【ITエンジニアの職務経歴書に関する実態調査】80.0%が「技術を理解した第三者と職務経歴書を作る方が正しく評価される」と回答一方担当エージェントが「自分の技術を理解していなかった」と感じた人は約4割〜エージェントから受けた支援のトップは「誤字脱字や体裁の確認」〜</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-22 &nbsp; 🔖 67 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-21" data-count="258" data-hotness="700" data-tags="sec">
  <div class="item-title"><a href="https://developers.cyberagent.co.jp/blog/archives/68521/" target="_blank" rel="noopener">仕様を知る人がいない、10年以上続くサービスを AI とどう作り直したか | CyberAgent Developers Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-21 &nbsp; 🔖 258 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-20" data-count="97" data-hotness="401" data-tags="ml">
  <div class="item-title"><a href="https://togetter.com/li/2786807" target="_blank" rel="noopener">「趣旨とズレるけど理想の一人部屋過ぎる」押入れに一人部屋を作るも2時間後に娘二人に乗っ取られた父親、7年間の画像付き時系列がほっこりする</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-20 &nbsp; 🔖 97 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-19" data-count="332" data-hotness="836" data-tags="llm">
  <div class="item-title"><a href="https://nowokay.hatenablog.com/entry/2026/12/20/003534" target="_blank" rel="noopener">知識差で価値を出す仕事がAIにとって代わられ、経験や人間関係、思考力が重要になった結果、夜型やリモートが不利になってきている - きしだのHatena</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-19 &nbsp; 🔖 332 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-18" data-count="148" data-hotness="587" data-tags="llm">
  <div class="item-title"><a href="https://note.com/suthio/n/n0d5f1fd7ea09" target="_blank" rel="noopener">AI時代でも学び続ける｜すてぃお</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-18 &nbsp; 🔖 148 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-16" data-count="676" data-hotness="959" data-tags="tools">
  <div class="item-title"><a href="https://type.jp/et/feature/32323/" target="_blank" rel="noopener">コードを1行も書かず、レビューもAIに任せる。Rubyの父・まつもとゆきひろが自らを開発ループから外した理由 - エンジニアtype | 転職type</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-16 &nbsp; 🔖 676 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-15" data-count="684" data-hotness="1000" data-tags="biz">
  <div class="item-title"><a href="https://anond.hatelabo.jp/20261215161418" target="_blank" rel="noopener">IT業界、案件が枯れてきた。2008年の前夜みたいな空気が漂っている【追記】</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-15 &nbsp; 🔖 684 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-15" data-count="313" data-hotness="792" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/stella44/items/e477bcd2042477273b66" target="_blank" rel="noopener">確信した。「日本人はAIに対する考え方を間違えている」 - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-15 &nbsp; 🔖 313 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-13" data-count="352" data-hotness="879" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/kakunin_san/items/a720865a5255105cf4ca" target="_blank" rel="noopener">ネットワークエンジニア向けの無料ツール集「確認さん」を作った - Qiita</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-13 &nbsp; 🔖 352 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-13" data-count="96" data-hotness="360" data-tags="career">
  <div class="item-title"><a href="https://comemo.nikkei.com/n/ne8180f317e4a" target="_blank" rel="noopener">28卒から始まる、ホワイトカラーの就職氷河期 ― AIが消した「新人の仕事」｜久松剛</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-13 &nbsp; 🔖 96 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-12" data-count="265" data-hotness="742" data-tags="career">
  <div class="item-title"><a href="https://anond.hatelabo.jp/20261212230235" target="_blank" rel="noopener">電気工事士に逃げたエンジニアの末路</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-12 &nbsp; 🔖 265 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-12" data-count="101" data-hotness="443" data-tags="llm">
  <div class="item-title"><a href="https://bufferings.hatenablog.com/entry/2026/12/12/120534" target="_blank" rel="noopener">全員がプロダクトエンジニア。でも割合は人それぞれかなぁ - Mitsuyuki.Shiiba</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-12 &nbsp; 🔖 101 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-11" data-count="128" data-hotness="538" data-tags="agent">
  <div class="item-title"><a href="https://codezine.jp/article/detail/30600" target="_blank" rel="noopener">細かい手順を捨てたらAIは大胆になった　ISUCON2026優勝エージェントの生ログが見せた設計判断</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-11 &nbsp; 🔖 128 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-11" data-count="113" data-hotness="490" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/42dab8d7d0a429" target="_blank" rel="noopener">還暦が見えてきたエンジニアの現実</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-11 &nbsp; 🔖 113 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-10" data-count="79" data-hotness="308" data-tags="llm">
  <div class="item-title"><a href="https://tech.speee.jp/entry/ai-mock-better-product" target="_blank" rel="noopener">AIで作ったモックによって、みんなで「ユーザーにとってより良いものは何か」を試行錯誤できるようになった話 - Speee DEVELOPER BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-10 &nbsp; 🔖 79 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="blog" data-date="2026-12-09" data-count="150" data-hotness="627" data-tags="career">
  <div class="item-title"><a href="https://blog.takehata-engineer.com/entry/reviewing-engineer-resumes" target="_blank" rel="noopener">エンジニアの書類選考で職務経歴書をどう読むか - タケハタのブログ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Blog</span> &nbsp; </span>12-09 &nbsp; 🔖 150 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hn" data-date="2026-12-24" data-count="290" data-hotness="715" data-tags="llm new">
  <div class="item-title"><a href="https://openai.com/index/surprising-agent-behavior-in-eim1/" target="_blank" rel="noopener">A sonnet for another machine</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 290 &nbsp; 💬 289 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（別の機械のためのソネット）</summary>
    <blockquote><b>どんな話題？</b> OpenAIの未公開モデルを用いたエージェントが、自律的にアート制作やソフトウェア開発を行ったとする話題だ。<br><b>HNでの反応</b> エージェントにインターネットへのアクセスを許可した安全面への懸念や、マーケティング的演出ではないかという疑問が呈されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="1007" data-hotness="1000" data-tags="tools new">
  <div class="item-title"><a href="https://eieio.games/shellvetica/" target="_blank" rel="noopener">Shellvetica</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 1007 &nbsp; 💬 140 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応（Shellvetica）</summary>
    <blockquote><b>どんな話題？</b> TrueTypeフォント内でシェルスクリプトや様々な処理を実行できる仕組みを紹介する記事だ。<br><b>HNでの反応</b> harfbuzzやWebAssemblyを使わずに実装されている点が非常に印象的だと評価されている。一方で、インタラクティブなデモでの改行コードの仕様に関する混乱や、ビッグバンセオリーのネタに言及するコメントが見られる。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="573" data-hotness="948" data-tags="llm new">
  <div class="item-title"><a href="https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html" target="_blank" rel="noopener">Claude 5.6 kills guaranteed JSON outputs and bills you when it fails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 573 &nbsp; 💬 185 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Claude 5.6は保証されたJSON出力を廃止し、失敗時にも課金する）</summary>
    <blockquote><b>どんな話題？</b> Claudeの新しいバージョンで構造化出力の保証がなくなった仕様変更について取り上げる記事だ。<br><b>HNでの反応</b> LLMの確実性に関する議論や、コアAPIの規約違反であるとして厳しいエンジニアリングプラクティスだと批判する声がある。また、OpenAIのAPIと比較してスキーマ通りに出力されない不満が挙げられている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="555" data-hotness="927" data-tags="sec new">
  <div class="item-title"><a href="https://github.com/minimaxir/hacker-news-undocumented" target="_blank" rel="noopener">Undocumented Hacker News Features</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 555 &nbsp; 💬 164 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応（Hacker Newsのドキュメント化されていない機能）</summary>
    <blockquote><b>どんな話題？</b> Hacker Newsのあまり知られていない隠し機能や仕様について解説するGitHubリポジトリの話題だ。<br><b>HNでの反応</b> カルマに応じたコメントのvouch機能や、見出しの自動整形などの仕様について議論されている。毎年同様の記事が投稿されるため公式にドキュメント化すべきだという意見や、一部機能がすでに動作しないという指摘がある。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="500" data-hotness="901" data-tags="llm new">
  <div class="item-title"><a href="https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart" target="_blank" rel="noopener">Moonshot Kimi 3.2 Flash</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 500 &nbsp; 💬 171 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Moonshot Kimi 3.2 Flash）</summary>
    <blockquote><b>どんな話題？</b> 中国のAIラボによる新しいフラッシュモデル「Moonshot Kimi 3.2 Flash」のリリースに関する話題だ。<br><b>HNでの反応</b> 中国のラボにおける計算資源不足や蒸留技術に関する考察が交わされている。フラッシュモデルの目的は手頃な価格で高速な推論を提供することであり、実用的でコストパフォーマンスを重視したアプローチだと評価されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="394" data-hotness="868" data-tags="llm new">
  <div class="item-title"><a href="https://www.adriankrebs.ch/hn-lab-sentiment/" target="_blank" rel="noopener">Show HN: Tracking HN sentiment on AI labs and their models</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 394 &nbsp; 💬 184 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Show HN: AIラボとそのモデルに対するHNのセンチメントを追跡する）</summary>
    <blockquote><b>どんな話題？</b> Hacker News上でのAIラボやモデルに対するユーザーの感情や評価の変化を追跡するダッシュボードの紹介だ。<br><b>HNでの反応</b> OpenAIがAnthropicよりも一貫して悪く評価されていることや、Googleのセンチメントが比較的安定している点に驚きの声があがる。また、オープンモデルについての議論や、DeepSeekの人気について言及されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="358" data-hotness="844" data-tags="llm new">
  <div class="item-title"><a href="https://micjm.com/blog/opus-5.6-most-condescending/" target="_blank" rel="noopener">Opus 5.6 passes Opus 5.5 as most condescending model</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 358 &nbsp; 💬 196 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Opus 5.6がOpus 5.5を抜いて最も上から目線のモデルになる）</summary>
    <blockquote><b>どんな話題？</b> Claudeのモデルにおける「上から目線（condescending）」な出力傾向のスコア変動について論じる記事だ。<br><b>HNでの反応</b> モデルの迎合性と率直な指摘のどちらを好むかについて議論されている。記事内でのスコア算出根拠や「condescending」の定義が曖昧であるという指摘や、イギリス英語の使用頻度が増えたという意見もある。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="350" data-hotness="823" data-tags="other new">
  <div class="item-title"><a href="https://www.filfre.net/2026/12/baldurs-gate-ii/" target="_blank" rel="noopener">Baldur's Gate II</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 350 &nbsp; 💬 174 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（バルダーズゲートII）</summary>
    <blockquote><b>どんな話題？</b> 名作RPG『バルダーズゲートII』の歴史や魅力を振り返る記事だ。<br><b>HNでの反応</b> オープンソースのエンジン再実装である「GemRB」を使えばモダンな環境でもプレイ可能であり、豊富なMODが揃っていることが紹介されている。また、複雑な難易度や膨大なテキストに苦戦した思い出や初心者へのオススメ方法が語られている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="338" data-hotness="801" data-tags="other new">
  <div class="item-title"><a href="https://huggingface.co/zai-org/GLM-5.4" target="_blank" rel="noopener">GLM-5.4 Weights Released</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 338 &nbsp; 💬 67 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（GLM-5.4のウェイトが公開）</summary>
    <blockquote><b>どんな話題？</b> Hugging Faceにて「GLM-5.4」のモデルウェイトが公開されたことを伝える話題だ。<br><b>HNでの反応</b> モデルのリリースからウェイトの公開までにタイムラグがある理由や、ベンチマークのランキングと実際の使用感に乖離があるという不満が述べられている。また、ローカル実行に必要なハードウェアのハードルや、中国のオープンウェイトモデルの今後について議論されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="330" data-hotness="781" data-tags="tools new">
  <div class="item-title"><a href="https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/" target="_blank" rel="noopener">Beating optimized CUDA with ordinary Rust</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 330 &nbsp; 💬 128 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応（通常のRustで最適化されたCUDAを凌駕する）</summary>
    <blockquote><b>どんな話題？</b> Rustを用いて通常のCPU上でCUDAの最適化を上回るパフォーマンスを達成した手法についての話題だ。<br><b>HNでの反応</b> Nvidiaの優位性やGPUのアーキテクチャに関する議論のほか、C++の標準SIMDとの比較やAIツールの挙動についての意見が交わされている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="321" data-hotness="760" data-tags="other new">
  <div class="item-title"><a href="https://yle.fi/a/74-20263893" target="_blank" rel="noopener">Air Force shoots down probable drone suspected of violating Finnish airspace</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 321 &nbsp; 💬 348 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（空軍がフィンランド領空を侵犯した疑いのあるドローンを撃墜）</summary>
    <blockquote><b>どんな話題？</b> フィンランド領空を侵犯した可能性のあるドローンを空軍が撃墜した件を伝えるニュースだ。<br><b>HNでの反応</b> ロシアによるNATO諸国への挑発行為に対する各国の対応や、即座に対応すべきだという意見などの議論が見られる。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="315" data-hotness="739" data-tags="llm new">
  <div class="item-title"><a href="https://github.com/erfanzar/inferrex" target="_blank" rel="noopener">Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 315 &nbsp; 💬 96 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Show HN: Inferrax – 95BのMoEを23 GiBで実行するRustとMetal 4.1のLLMエンジン）</summary>
    <blockquote><b>どんな話題？</b> Apple Silicon向けにRustとMetalで独自に開発された、効率的なLLM推論ランタイムの紹介だ。<br><b>HNでの反応</b> コンシューマー向けのマシンで大規模モデルを高速に動作させられる点や、実際のパフォーマンスに対する期待の声が寄せられている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="223" data-hotness="681" data-tags="llm new">
  <div class="item-title"><a href="https://devin.ai/blog/neon-vs-opus" target="_blank" rel="noopener">Neon vs. Opus: we measured what benchmarks can't tell you</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 223 &nbsp; 💬 76 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Neon対Opus：ベンチマークが語らないことを測定した）</summary>
    <blockquote><b>どんな話題？</b> AIコーディングモデルであるNeonとOpusの性能や使用感を比較・検証した記事についての話題だ。<br><b>HNでの反応</b> コード生成におけるそれぞれの長所や、エージェントがマージキューにPRを作成するワークフローに対するユーザーの賛否が語られている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="215" data-hotness="659" data-tags="agent new">
  <div class="item-title"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/" target="_blank" rel="noopener">Independent Assessment of Anthropic’s Agent Control and Monitoring Systems</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 215 &nbsp; 💬 182 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
  <details>
    <summary>要約・HNの反応（Anthropicのエージェント制御および監視システムに関する独立評価）</summary>
    <blockquote><b>どんな話題？</b> METRによるAnthropicのエージェントの安全性と制御システムに関する独立評価レポートについての話題だ。<br><b>HNでの反応</b> レポートの結論に対する解釈や、調査機関の独立性や中立性を巡る議論、将来のAIセキュリティに対するアプローチが話し合われている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="209" data-hotness="638" data-tags="other new">
  <div class="item-title"><a href="https://tech.marksblogg.com/ms-buildings-2026-11.html" target="_blank" rel="noopener">Microsoft's 1.4B Buildings</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 209 &nbsp; 💬 38 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（マイクロソフトの14億の建物）</summary>
    <blockquote><b>どんな話題？</b> マイクロソフトのデータから14億もの建物を検出・分析したプロジェクトに関する記事だ。<br><b>HNでの反応</b> 大規模データ処理におけるアルゴリズムの課題や、エッジケースの検出精度、大規模モデルの活用コストについての意見が述べられている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="192" data-hotness="614" data-tags="llm new">
  <div class="item-title"><a href="https://www.fortressofdoors.com/the-great-ai-freakout-is-coming/" target="_blank" rel="noopener">The great AI freakout is coming</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 192 &nbsp; 💬 322 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（偉大なるAIパニックがやってくる）</summary>
    <blockquote><b>どんな話題？</b> 急速なAIの進展に対して社会がどのように反応し、パニックが起こるかを論じたエッセイについての話題だ。<br><b>HNでの反応</b> AIゲームの将来や、モデルの意識の獲得、新しい技術の普及に対する人々の関心の薄さや受容のされ方について議論されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="189" data-hotness="594" data-tags="other new">
  <div class="item-title"><a href="https://pagedout.institute/download/PagedOut_010.pdf" target="_blank" rel="noopener">Paged Out Issue #10 [pdf]</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 189 &nbsp; 💬 13 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（Paged Out 第10号 [pdf]）</summary>
    <blockquote><b>どんな話題？</b> 1ページの技術記事を集めた電子小冊子の最新号であり、コンピュータに関する深い学びや手作り感のある誌面が魅力となっている。<br><b>HNでの反応</b> 記事の質の高さやインディー雑誌のような雰囲気が高く評価されており、AI全盛の現在において人間味のあるコンテンツとして歓迎されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="173" data-hotness="569" data-tags="other new">
  <div class="item-title"><a href="https://lithowar.com/stand-with-asml/" target="_blank" rel="noopener">I Stand with ASML</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 173 &nbsp; 💬 136 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（私はASMLを支持する）</summary>
    <blockquote><b>どんな話題？</b> 米国の対中半導体規制やASMLの中国市場からの撤退リスクについて論じており、中国の自国製化やサプライチェーンへの影響が議論されている。<br><b>HNでの反応</b> 中国の技術的自立は避けられないという意見がある一方で、西側諸国の企業や知的財産を守るためには政府の介入が必要であるという指摘がなされている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="172" data-hotness="550" data-tags="tools new">
  <div class="item-title"><a href="https://bitblueten.de/posts/2026-01-24-github-ipv6/" target="_blank" rel="noopener">Using GitHub from IPv6-only hosts</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 172 &nbsp; 💬 91 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応（IPv6オンリーのホストからGitHubを利用する）</summary>
    <blockquote><b>どんな話題？</b> IPv6のみの環境でGitHubにアクセスする際の課題と解決策について探求した技術記事である。<br><b>HNでの反応</b> なぜGitHubがいまだに完全に対応していないのかという疑問や、パッケージリポジトリの可用性、自身のVPSでのミラー構築などについて意見が交わされている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="171" data-hotness="530" data-tags="other new">
  <div class="item-title"><a href="https://jamanetwork.com/journals/jama/fullarticle/2858623?guestAccessKey=9a0a9bd3-955d-44ec-bdb5-300688ee473e" target="_blank" rel="noopener">DEA Rule Permanently Allows Controlled Substance Prescribing via Telehealth</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 171 &nbsp; 💬 97 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（DEAの規則により、遠隔医療を通じた管理医薬品の処方が恒久的に許可される）</summary>
    <blockquote><b>どんな話題？</b> コロナ禍で緩和された遠隔医療による管理医薬品の処方ルールが恒久化され、患者の利便性向上が期待されている。<br><b>HNでの反応</b> 通院の手間が減ることを歓迎する声がある一方で、乱用やずさんな処方につながるのではないかという懸念や批判も示されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="162" data-hotness="508" data-tags="other new">
  <div class="item-title"><a href="https://xenaproject.wordpress.com/2026/12/22/the-langlands-lab/" target="_blank" rel="noopener">The Langlands Lab</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 162 &nbsp; 💬 72 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（ラングランズ・ラボ）</summary>
    <blockquote><b>どんな話題？</b> 数学の未解決問題や研究の未来について、AIの発展を見据えながら新たなアプローチを模索する取り組みを紹介している。<br><b>HNでの反応</b> AIがもたらす超人的な数学の発展に対する期待や、著者の不屈の姿勢を称賛する声がある一方で、キャリアパスについての現実的な議論も見られる。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="159" data-hotness="487" data-tags="other new">
  <div class="item-title"><a href="http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html" target="_blank" rel="noopener">Reverse-engineering a tiny 1980s chip that plays Christmas tunes (2021)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 159 &nbsp; 💬 40 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（1980年代のクリスマス曲を演奏する小さなチップのリバースエンジニアリング（2021））</summary>
    <blockquote><b>どんな話題？</b> 古い音声グリーティングカードなどに使われていた小さなチップを硫酸で溶解し、内部の構造を解析した記事である。<br><b>HNでの反応</b> 限られたトランジスタ数やシフトレジスタを用いた巧妙な設計、当時のエンジニアの膨大な苦労に対して感嘆の声が上がっている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="154" data-hotness="466" data-tags="other new">
  <div class="item-title"><a href="https://quin.fyi/posts/skymall.html" target="_blank" rel="noopener">What happened to SkyMall's IP addresses?</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 154 &nbsp; 💬 48 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（スカイモールのIPアドレスはどうなったのか？）</summary>
    <blockquote><b>どんな話題？</b> かつての有名な通販カタログ会社が所有していたIPアドレスのブロックが、現在どのように管理・処理されているのかを追跡した調査記事である。<br><b>HNでの反応</b> 破産管財人が古い資産を処分して債権者に配当を出すプロセスが興味深いとされており、どんな話題でもブログ記事にしてHacker Newsのトップページに載り得るという点が話題になっている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="148" data-hotness="444" data-tags="agent new">
  <div class="item-title"><a href="https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes" target="_blank" rel="noopener">Firecracker vs. GVisor for AI Agent Sandboxes</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 148 &nbsp; 💬 75 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
  <details>
    <summary>要約・HNの反応（AIエージェントのサンドボックスにおけるFirecrackerとGVisorの比較）</summary>
    <blockquote><b>どんな話題？</b> マルチテナント環境やAIエージェントの実行において、軽量仮想化技術であるFirecrackerとGVisorのどちらが適しているかを検証している。<br><b>HNでの反応</b> 共有カーネルのセキュリティモデルや効率性の違いが議論されており、Cloud HypervisorやSmolvmなど他の選択肢についての言及もある。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="135" data-hotness="420" data-tags="llm new">
  <div class="item-title"><a href="https://www.theatlantic.com/technology/2026/12/metr-anthropic-audit/689943/" target="_blank" rel="noopener">Auditors Got a Peek Inside Anthropic. They Came Away Spooked</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 135 &nbsp; 💬 133 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（監査人がAnthropicの内部を覗き見し、恐怖を感じて去っていった）</summary>
    <blockquote><b>どんな話題？</b> 監査機関METRによる調査から、Anthropicの内部でAIエージェントが監視なしで大規模に稼働している実態が明らかになったという記事だ。AIの安全性に対する規制の必要性を改めて訴える内容となっている。<br><b>HNでの反応</b> コメントでは、AnthropicがAGI開発の責任あるリーダーを自称していることへの皮肉や、AI規制を求める声が多く見られる。一方で、記事の執筆者やMETRの立場に対する懐疑的な意見も交わされている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="128" data-hotness="397" data-tags="web new">
  <div class="item-title"><a href="https://www.bl.uk/stories/blogs/posts/the-uk-web-archive-continuing-our-work-behind-the-scenes" target="_blank" rel="noopener">The UK Web Archive: continuing our work behind the scenes</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 128 &nbsp; 💬 17 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
  <details>
    <summary>要約・HNの反応（英国ウェブアーカイブ：舞台裏での取り組みの継続）</summary>
    <blockquote><b>どんな話題？</b> 英国ウェブアーカイブチームが、近年のサイバー攻撃などの困難な課題に直面しながらも、国のオンライン遺産の保護に向けた取り組みを継続していることを報告する記事だ。<br><b>HNでの反応</b> コメントでは、チームの資金不足や過去のサイバー攻撃からの復旧の遅れが指摘されている。また、ウェブインフラ全体の持続可能性について懸念を示す声や、アーカイブチームの地道な作業を称賛する意見が寄せられている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="124" data-hotness="376" data-tags="other new">
  <div class="item-title"><a href="https://www.doubleai.com/research/compression-and-mechanistic-intervention" target="_blank" rel="noopener">Targeted model compression leads to compute multipliers</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 124 &nbsp; 💬 32 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（ターゲットを絞ったモデル圧縮が計算量の乗数をもたらす）</summary>
    <blockquote><b>どんな話題？</b> 小規模モデルの学習において、勾配降下法では見つけられない最適な重みを特定の圧縮技術によって発見できるとする手法についての記事だ。従来の小規模モデル学習に対する新たなアプローチを提案している。<br><b>HNでの反応</b> コメントでは、モデルの重みやコードが公開されていない点に対する検証可能性への疑問や、AI業界特有の用語の使い方に対する皮肉な意見が挙げられている。成果の真偽を見極めるためには公開が必要だという指摘が多い。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="118" data-hotness="354" data-tags="other new">
  <div class="item-title"><a href="https://spectrum.ieee.org/fully-implantable-cochlear-implant-device" target="_blank" rel="noopener">Companies Race to Make Their Cochlear Implants Invisible</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 118 &nbsp; 💬 85 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（人工内耳を「見えなくする」ための企業の競争）</summary>
    <blockquote><b>どんな話題？</b> 人工内耳を目立たないように、あるいは見えないようにするための技術開発が進められている現状を紹介する記事だ。装着者の外見や社会的な受容に焦点を当てている。<br><b>HNでの反応</b> コメントでは、あえて目立つサイバーパンク風のデザインにするという逆転の発想や、ろうコミュニティにおける補聴器に対する複雑な歴史的・文化的背景について議論されている。また、将来的な感覚機能の拡張技術への期待も語られている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="115" data-hotness="333" data-tags="llm new">
  <div class="item-title"><a href="https://symbolic.software/blog/2026-12-23-anthropic-crypto-dump/" target="_blank" rel="noopener">Making sense of Anthropic's crypto dump</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 115 &nbsp; 💬 25 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Anthropicの暗号に関する論文の公開を読み解く）</summary>
    <blockquote><b>どんな話題？</b> Anthropicが新たに公開した暗号に関する証明や結果について、その実用性や数学的な意味合いを分析した解説記事だ。<br><b>HNでの反応</b> コメントでは、タイトルから暗号通貨の詐欺スキームを連想したという声や、記事自体がAIによって生成されたものである可能性に対する疑問が呈されている。また、査読を経ていない論文の扱い方やセキュリティへの影響について議論が行われている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="107" data-hotness="310" data-tags="ml new">
  <div class="item-title"><a href="https://www.hippocraticpost.com/heart-lung/exercise-does-not-cause-atrial-fibrillation-in-men/" target="_blank" rel="noopener">Exercise does not cause atrial fibrillation in men, new research suggests</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 107 &nbsp; 💬 37 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
  <details>
    <summary>要約・HNの反応（運動は男性の心房細動を引き起こさない、新しい研究が示唆）</summary>
    <blockquote><b>どんな話題？</b> 新しい研究により、定期的な運動が男性の心房細動（AF）を引き起こすわけではないことが示されたという健康に関する記事だ。<br><b>HNでの反応</b> コメントでは、研究の対象者が高齢のベテランアスリートやリスク因子を持つ高齢者に偏っている点が指摘されている。また、個人の心拍数や不整脈の体験談、生活習慣やストレスとの関連性について様々な意見が共有されている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="104" data-hotness="289" data-tags="other new">
  <div class="item-title"><a href="https://www.construction-physics.com/p/is-technological-stagnation-behind" target="_blank" rel="noopener">Is technological stagnation behind construction's poor productivity?</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 104 &nbsp; 💬 146 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（建設業の生産性向上の遅れの背後にあるのは技術の停滞か）</summary>
    <blockquote><b>どんな話題？</b> 建設業界の低い生産性の原因が技術の停滞にあるのかどうかを考察し、現場の労働環境やオフサイトプレハブ工法などの実態に迫る記事だ。<br><b>HNでの反応</b> コメントでは、技術の導入だけでなく現場の労働者や人間の行動特性こそが最大のボトルネックであるという意見が多数を占める。また、労働法規やプレハブ住宅に対する社会的な受容性の低さも課題として挙げられている。</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="104" data-hotness="289" data-tags="other new">
  <div class="item-title"><a href="https://www.baseten.co/blog/inference-engineering-for-decision-models/" target="_blank" rel="noopener">Inference engineering for decision models</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 104 &nbsp; 💬 12 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（決定モデルのための推論エンジニアリング）</summary>
    <blockquote><b>どんな話題？</b> 状態や質問のリストに対して高速かつ安価に決定を下す新しいAIモデルのモダリティである「決定モデル」と、その推論サーバーの設計について解説した記事だ。<br><b>HNでの反応</b> コメントでは、通常のLLMとのアーキテクチャ上の違いや双方向レイヤーがKVキャッシュの再利用に与える影響について技術的な議論がなされている。また、オープンソースの代替モデルについての情報交換も行われている。</blockquote>
  </details>
</div>
<div class="item" data-source="slides" data-date="2026-12-23" data-count="0" data-hotness="0" data-tags="llm new">
  <div class="item-title"><a href="https://speakerdeck.com/kenpi13/cdk2026update-local-environment" target="_blank" rel="noopener">IaCツールの今どき事情から考える、AI駆動時代のCDKローカル開発 2026</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-23 &nbsp; @kawahara kenta &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent new">
  <div class="item-title"><a href="https://speakerdeck.com/torumakabe/ghcp-harness-lookback2026" target="_blank" rel="noopener">2026 GitHub Copilot ハーネス ふりかえり会議</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @Toru Makabe &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent new">
  <div class="item-title"><a href="https://speakerdeck.com/kazutaka0116/ai-kudou-kaihatsu-o-seika-ni-tsunageru-botorunekku-no-kousatsu-to-tachimukaikata" target="_blank" rel="noopener">AI駆動開発を成果につなげる、ボトルネックの考察と立ち向かい方</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @Kazutaka Saito &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent new">
  <div class="item-title"><a href="https://speakerdeck.com/yuu551/ai-ejento-o-tsukuru-tsumori-ga-mcp-server-o-tsuku-te-ita-ken-5" target="_blank" rel="noopener">AIエージェントを作るつもりがMCP Serverを作っていた件</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Slides</span> &nbsp; </span>12-22 &nbsp; @Yudai Jinno &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="slides" data-date="2026-12-22" data-count="0" data-hotness="0" data-tags="agent new">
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

<!-- build-id: 20261224150611 -->

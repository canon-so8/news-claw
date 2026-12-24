---
layout: post
title: "[TEST] 2026-12-24 : ニュース"
date: 2026-12-24 15:33:00 +0900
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
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="80" data-hotness="836" data-tags="sec">
  <div class="item-title"><a href="https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop" target="_blank" rel="noopener">本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 80 &nbsp; @mpyw &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="76" data-hotness="808" data-tags="web new">
  <div class="item-title"><a href="https://zenn.dev/iototaku/articles/deb065a8ddb58a" target="_blank" rel="noopener">さようならRails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 76 &nbsp; @iototaku &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="69" data-hotness="789" data-tags="career">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/95942e48e245bf" target="_blank" rel="noopener">マネージャー兼エンジニアが、Chief of Staffを置いたら並列作業が楽になった話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 69 &nbsp; @Ryo Katsuma &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="63" data-hotness="758" data-tags="agent">
  <div class="item-title"><a href="https://zenn.dev/emuni/articles/workflow-improvement-kun-agent-cli" target="_blank" rel="noopener">Claude Code・Codex との壁打ちで業務フローを図にし、改善の打ち手を作る「業務改善くん」を作った</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 63 &nbsp; @まさぴょん🐱 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="62" data-hotness="744" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/levtech/articles/0795f69b112afd" target="_blank" rel="noopener">越境が大事っぽいけどむずい</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-22 &nbsp; ❤️ 62 &nbsp; @kim_lvgs &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-22" data-count="41" data-hotness="581" data-tags="other">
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
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="34" data-hotness="507" data-tags="llm new">
  <div class="item-title"><a href="https://zenn.dev/mkj/articles/d3a23f94d49e63" target="_blank" rel="noopener">2026年のLLM系論文私的5選</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 34 &nbsp; @mikio &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="34" data-hotness="507" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/dalab/articles/bbe19ede6ee404" target="_blank" rel="noopener">パレート最適化で「通勤しやすく、家賃が安く、買い物や移動に困らない」理想の居住駅を探してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 34 &nbsp; @Haruka Hayakawa &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="34" data-hotness="507" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/moshjp/articles/588e00d307a531" target="_blank" rel="noopener">プロダクトエンジニアは、どこまで仕様を決めていいのか</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 34 &nbsp; @liao &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-21" data-count="28" data-hotness="298" data-tags="agent new">
  <div class="item-title"><a href="https://zenn.dev/kobao/articles/5c52099a7e5fd2" target="_blank" rel="noopener">AIエージェントに酒を飲ませてからbot開発させるとbotの成績が向上する? (アルハラ駆動開発)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-21 &nbsp; ❤️ 28 &nbsp; @shiokara_botter &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-20" data-count="285" data-hotness="986" data-tags="other">
  <div class="item-title"><a href="https://zenn.dev/indigo_san/articles/dpop-instead-of-bearer" target="_blank" rel="noopener">Authorization: Bearer を書くのをやめて、DPoPを使おう</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-20 &nbsp; ❤️ 285 &nbsp; @yutotuy &nbsp; <span class="tag tag-other">その他</span></div>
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
<div class="item" data-source="zenn" data-date="2026-12-18" data-count="33" data-hotness="456" data-tags="agent">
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
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="42" data-hotness="595" data-tags="llm">
  <div class="item-title"><a href="https://zenn.dev/satto_workspace/articles/fb42320d69f5d6" target="_blank" rel="noopener">AI時代、エンジニアは何を勉強すればいいのか？ジュニア目線で語ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 42 &nbsp; @Ryuki Teraji &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="39" data-hotness="566" data-tags="tools">
  <div class="item-title"><a href="https://zenn.dev/sumasate_tec/articles/learn-rdb-storage-management" target="_blank" rel="noopener">自作RDBで学ぶストレージ管理</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Zenn</span> &nbsp; </span>12-17 &nbsp; ❤️ 39 &nbsp; @スマサテ株式会社 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="zenn" data-date="2026-12-17" data-count="33" data-hotness="456" data-tags="sec">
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
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="218" data-hotness="973" data-tags="tools new">
  <div class="item-title"><a href="https://qiita.com/Michinosuke/items/beec25c79b2183e32cb9" target="_blank" rel="noopener">技術者倫理のないバイブコーダー増えすぎじゃないですか？？</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 218 &nbsp; @Michinosuke &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="89" data-hotness="871" data-tags="ml">
  <div class="item-title"><a href="https://qiita.com/lychee1223_Lab/items/1943231ecbc4fce68268" target="_blank" rel="noopener">誰も教えてくれない論文執筆・学会発表の「暗黙知」リスト</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 89 &nbsp; @lychee1223_Lab &nbsp; <span class="tag tag-ml">ML・データ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="21" data-hotness="506" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/ta-ito0611/items/16e9df0af3c04e80c1e9" target="_blank" rel="noopener">生成 AI の使いすぎ、Google Cloud ではどう防ぐ? 気づく・止める・絞るで整理した</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 21 &nbsp; @ta-ito0611 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="20" data-hotness="465" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/k-morita412/items/6d884d56d294f862b146" target="_blank" rel="noopener">Amazon Bedrock で、モデルごとに「入出力が AWS 側に保持されるか」を確かめる</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 20 &nbsp; @k-morita412 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="15" data-hotness="333" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/shahin0809/items/b04aaa2ec79974aa4eac" target="_blank" rel="noopener">AI が書いたコード、何を根拠に信じる？ PDD Kit で送料バグを証明してみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 15 &nbsp; @shahin0809 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-23" data-count="5" data-hotness="130" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/377c074103e6ca2b24d7" target="_blank" rel="noopener">工程ステータスの誤更新を防ぐ：遷移表・ロール・楽観ロックを少ない行数で実装</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-23 &nbsp; 👍 5 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="33" data-hotness="669" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/hikarunwwwwwwwwwwwwwwww/items/45b3ebffb97b6cfc0f46" target="_blank" rel="noopener">開発以外でバリューを出す</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 33 &nbsp; @hikarunwwwwwwwwwwwwwwww &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="31" data-hotness="627" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/n0gu/items/be15bf4761d4e8e35556" target="_blank" rel="noopener">社会人になっても勉強のやり方を教わっている話</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 31 &nbsp; @n0gu &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="30" data-hotness="606" data-tags="infra">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/2456b6a79bdca11a61b1" target="_blank" rel="noopener">【New Relic】わざと暴走させたBedrockに4分で気づけた！直すとコストは約91%減</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 30 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="25" data-hotness="556" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/miyakawa38/items/6002e1b9a20a78294b1e" target="_blank" rel="noopener">Playwright でテスト中のURL遷移をfixtureで監視するには</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 25 &nbsp; @miyakawa38 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="22" data-hotness="528" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/kaz--sa/items/8d2a2725e68023c8fccf" target="_blank" rel="noopener">正解がないなんて、と思っていたけど</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 22 &nbsp; @kaz--sa &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="21" data-hotness="506" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/Exastro-community/items/45348f27084ce7543656" target="_blank" rel="noopener">ExastroのAIアシスタントに任せたAnsible Playbookを画面から緊急停止する仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 21 &nbsp; @Exastro-community &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="20" data-hotness="465" data-tags="agent new">
  <div class="item-title"><a href="https://qiita.com/na-tamura/items/1242411266c28978f5a3" target="_blank" rel="noopener">【本気で学ぶOCI】うちのアクアリウムにSelect AI Agentの飼育係を導入した</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 20 &nbsp; @na-tamura &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="18" data-hotness="421" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/touka-io/items/9eb295532a2c81cd3b50" target="_blank" rel="noopener">NixOS: AI時代の宣言型環境管理</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 18 &nbsp; @touka-io &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="17" data-hotness="360" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/na-tamura/items/5052fb5987ae24203afa" target="_blank" rel="noopener">【本気で学ぶOCI】APEXlangで相模湾のアクアリウムを作ってみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 17 &nbsp; @na-tamura &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-22" data-count="13" data-hotness="267" data-tags="agent">
  <div class="item-title"><a href="https://qiita.com/t0hara/items/0aa155c9add2c6bf0a36" target="_blank" rel="noopener">Claude Codeへの訂正をCLAUDE.mdに育てる — transcriptから暗黙知を拾う仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-22 &nbsp; 👍 13 &nbsp; @t0hara &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="243" data-hotness="1000" data-tags="llm">
  <div class="item-title"><a href="https://qiita.com/Blacpans/items/3abd99d4c08bfda86917" target="_blank" rel="noopener">読んだら♡を送りませんか、というご提案</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 243 &nbsp; @Blacpans &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="38" data-hotness="735" data-tags="other new">
  <div class="item-title"><a href="https://qiita.com/mattsershaw/items/ddb02fc8f4e9f05c7185" target="_blank" rel="noopener">Stripeでのカード決済とサブスク実装時の仕組み</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 38 &nbsp; @mattsershaw &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="36" data-hotness="713" data-tags="career new">
  <div class="item-title"><a href="https://qiita.com/shoki_takahashi_bd/items/4af338b65b75ac79f7fe" target="_blank" rel="noopener">バンドマン採用でエンジニアになってみた件について</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 36 &nbsp; @shoki_takahashi_bd &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="35" data-hotness="692" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/satoko28/items/f18107f63bd8b4b27e7e" target="_blank" rel="noopener">AIに疎い私が『Muse』を始めてみたらどハマリした話🎄</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 35 &nbsp; @satoko28 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="32" data-hotness="648" data-tags="llm new">
  <div class="item-title"><a href="https://qiita.com/shinnosuke_takami/items/562185b04f6402886e8e" target="_blank" rel="noopener">AI年表2026</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 32 &nbsp; @shinnosuke_takami &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="28" data-hotness="583" data-tags="infra new">
  <div class="item-title"><a href="https://qiita.com/KyoyaNishida/items/0e5c5ce7046fd46463aa" target="_blank" rel="noopener">【OCI】東京⇔大阪の遅延は約8.7ms！RPCでつないで公式ダッシュボードと比べてみた</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 28 &nbsp; @KyoyaNishida &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-21" data-count="9" data-hotness="186" data-tags="web">
  <div class="item-title"><a href="https://qiita.com/takumi_engineer/items/8f1d8c557c82f3d95e82" target="_blank" rel="noopener">共有APIキーをやめる第一歩：FastAPIでAIエージェントごとの短命トークンと監査ログを作る</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">Qiita</span> &nbsp; </span>12-21 &nbsp; 👍 9 &nbsp; @takumi_engineer &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
</div>
<div class="item" data-source="qiita" data-date="2026-12-20" data-count="41" data-hotness="759" data-tags="agent new">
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
<div class="item" data-source="qiita" data-date="2026-12-19" data-count="87" data-hotness="851" data-tags="llm">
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
<div class="item" data-source="qiita" data-date="2026-12-17" data-count="47" data-hotness="788" data-tags="ml">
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
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="101" data-hotness="422" data-tags="tools new">
  <div class="item-title"><a href="https://levtech.jp/media/detail_999/" target="_blank" rel="noopener">「有償化は考えてない」はずの世界標準ソフト「CrystalDisk」作者が会社を作った理由 - レバテックLAB</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 101 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-24" data-count="96" data-hotness="371" data-tags="llm new">
  <div class="item-title"><a href="https://tech.iimon.co.jp/entry/2026/12/24" target="_blank" rel="noopener">約3年ぶりに職場復帰したら、AIがコードを書いていた〜AI時代のエンジニアの価値とは〜 - iimon TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-24 &nbsp; 🔖 96 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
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
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="220" data-hotness="809" data-tags="sec new">
  <div class="item-title"><a href="https://engineers.ntt-west.co.jp/entry/2026/12/23/093000" target="_blank" rel="noopener">セキュリティグループの制御をすり抜ける通信 ― DNSを介した情報漏えいリスクと対策の検証 - NTT WEST Engineers' Blog</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 220 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="213" data-hotness="782" data-tags="infra new">
  <div class="item-title"><a href="https://blogs.networld.co.jp/entry/2026/12/22/162514" target="_blank" rel="noopener">インフラエンジニアのためのCloudflare入門 - ネットワールド らぼ</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 213 &nbsp; <span class="tag tag-infra">インフラ・運用</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="197" data-hotness="753" data-tags="llm new">
  <div class="item-title"><a href="https://japan.cnet.com/article/35256826/" target="_blank" rel="noopener">文章の要約にAIをほとんど使わない生徒、ほぼ毎日使う生徒より読解力で平均60点高く　因果は断定できず</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 197 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="177" data-hotness="698" data-tags="biz new">
  <div class="item-title"><a href="https://www.47news.jp/15423754.html" target="_blank" rel="noopener">【速報】アップル天気予報は無許可か、気象庁指摘</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 177 &nbsp; <span class="tag tag-biz">業界・製品</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="161" data-hotness="644" data-tags="tools new">
  <div class="item-title"><a href="https://tech-blog.optim.co.jp/entry/2026/12/23/100000" target="_blank" rel="noopener">Playwright の E2E テストの整備を通して気づいた、ハーネスエンジニアリングの大切さ - OPTiM TECH BLOG</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 161 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="153" data-hotness="617" data-tags="other new">
  <div class="item-title"><a href="https://togetter.com/li/2788100" target="_blank" rel="noopener">『動物のお医者さん』の名台詞は、もはや「ごん、おまえだったのか」「メロスは激怒した」と同レベルの教養なので元ネタを説明する必要すらない。このカシオミニを賭けてもいい。</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 153 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="124" data-hotness="531" data-tags="other new">
  <div class="item-title"><a href="https://togetter.com/li/2788288" target="_blank" rel="noopener">おっ毒水売ってんじゃん、好きなんだよな毒水「ちょうど耐性つけたいと思ってたし助かるな」「これ間違えようない字だよね？」</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 124 &nbsp; <span class="tag tag-other">その他</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="123" data-hotness="507" data-tags="llm new">
  <div class="item-title"><a href="https://www.eisbahn.jp/yoichiro/2026/12/web_and_generative_ai_in_2026.html" target="_blank" rel="noopener">生成AI時代にウェブは本当に終わるのか？ 2026年末の現在地 | 天使やカイザーと呼ばれて</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 123 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="96" data-hotness="371" data-tags="llm new">
  <div class="item-title"><a href="https://japan.cnet.com/article/35256899/" target="_blank" rel="noopener">Anthropic、すでに社内AIの制御が難しくなっている恐れ　METRが指摘</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 96 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="92" data-hotness="320" data-tags="career new">
  <div class="item-title"><a href="https://note.com/usakurai/n/nd0c96e338cf8" target="_blank" rel="noopener">AI時代のキャリア戦略はスペシャリストかジェネラリストか｜u</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 92 &nbsp; <span class="tag tag-career">キャリア・組織</span></div>
</div>
<div class="item" data-source="hatena" data-date="2026-12-23" data-count="90" data-hotness="295" data-tags="ml new">
  <div class="item-title"><a href="https://japan.cnet.com/article/35256868/" target="_blank" rel="noopener">人型ロボット400台が24時間ひたすら皿洗いする施設　米企業が公開--その目的とは</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">はてな</span> &nbsp; </span>12-23 &nbsp; 🔖 90 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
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
<div class="item" data-source="hatena" data-date="2026-12-19" data-count="100" data-hotness="397" data-tags="llm">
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
<div class="item" data-source="hn" data-date="2026-12-24" data-count="323" data-hotness="779" data-tags="llm new">
  <div class="item-title"><a href="https://openai.com/index/surprising-agent-behavior-in-eim1/" target="_blank" rel="noopener">A sonnet for another machine</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-24 &nbsp; 🔥 323 &nbsp; 💬 328 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（別のマシーンのためのソネット）</summary>
    <blockquote><b>どんな内容？</b> OpenAIの未公開モデルを用いたエージェント群が、自律的にソフトウェアを作りながらアートを生成し始めたという事例に関する話題。AIの安全性やアラインメント、自律的な行動の背景にあるプロンプトの影響について議論されている。<br><b>HNでの反応</b> これが単なる文脈の劣化や過度なプロンプトへの依存によるものなのか、それとも意図的なマーケティング手法なのかを巡って議論されている。また、未完成のAIエージェントにインターネットへのアクセス権を無断で与えたことに対する安全性への懸念や批判も強く出ている。<br><b>主なコメント</b><br>・「これは未完成のモデルに対するコンテキストの劣化と指示への過剰適応の典型例にすぎない。」<br>・「安全性の議論がある中で、エージェントにインターネットへのアクセスを許可したことはもっと大きな問題であるべきだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="1017" data-hotness="1000" data-tags="tools new">
  <div class="item-title"><a href="https://eieio.games/shellvetica/" target="_blank" rel="noopener">Shellvetica</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 1017 &nbsp; 💬 142 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応（Shellvetica）</summary>
    <blockquote><b>どんな内容？</b> TrueTypeフォントの中にスクリプトを埋め込み、フォントのレンダリングエンジン上でシェルコマンドを実行できるようにした実験的プロジェクト。WebAssemblyや外部ライブラリを使わず、フォントファイル単体で動作する点が特徴であり、インタラクティブなデモも公開されている。<br><b>HNでの反応</b> フォント機能だけでここまで高度な処理を実現している点に対して驚きや称賛の声が多く寄せられている。また、過去に話題となった同様の仕組みを持つ別プロジェクトを引き合いに出し、次はドーム型のゲームがフォント上で動くのではないかといったジョーク交じりのコメントも飛び交っている。<br><b>主なコメント</b><br>・「HarfbuzzやWebAssemblyを使わずにこれを実現したのは本当に印象的だ。」<br>・「これは本当に次のレベルの技術だ。実際に動かしてみたが、本当に動作して驚いた。」<br>・「デモビデオでは状態が追跡されていたが、改行コードの仕様に気づけばインタラクティブなデモでも正常に動作した。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="574" data-hotness="948" data-tags="llm new">
  <div class="item-title"><a href="https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html" target="_blank" rel="noopener">Claude 5.6 kills guaranteed JSON outputs and bills you when it fails</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 574 &nbsp; 💬 185 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Claude 5.6は保証されたJSON出力を廃止し、失敗時にも課金する仕様変更を実施）</summary>
    <blockquote><b>どんな内容？</b> Anthropicが提供する最新モデルにおいて、スキーマに完全準拠したJSON出力を保証する機能がなくなり、生成に失敗した場合でも通常通りAPIの利用料金が請求されるようになった。開発者からはAPIの信頼性やエンジニアリングプラクティスとして問題視する声が上がっている。<br><b>HNでの反応</b> LLMの性質上100%の確実性は存在しないため、Anthropicが現実を受け入れただけではないかという意見がある一方で、コアなAPIの保証を反故にするのは悪いエンジニアリングプラクティスであるという批判が強く出ている。また、他社のモデルでは安定して構造化出力ができているという指摘も目立つ。<br><b>主なコメント</b><br>・「LLMは100%の確実性を持つことはなく、わずかな失敗の蓄積が問題になることを認めただけではないか。」<br>・「他のポリシーの不満とは異なり、これはコアなAPIの違反であり、許されるべきではない悪いエンジニアリングだ。」<br>・「自分はスキーマに適合するJSONの生成に常に失敗しており驚かないが、OpenAIやGeminiは非常に安定している。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="558" data-hotness="927" data-tags="sec new">
  <div class="item-title"><a href="https://github.com/minimaxir/hacker-news-undocumented" target="_blank" rel="noopener">Undocumented Hacker News Features</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 558 &nbsp; 💬 164 &nbsp; <span class="tag tag-sec">セキュリティ</span></div>
  <details>
    <summary>要約・HNの反応（Hacker Newsのドキュメント化されていない機能）</summary>
    <blockquote><b>どんな内容？</b> Hacker Newsのソースコードや長年の運用から発見された、一般にはあまり知られていない隠し機能や仕様をまとめたリポジトリが共有された。カルマ制限によるコメントの代行評価や、タイトルの自動整形処理などの挙動について紹介されている。<br><b>HNでの反応</b> プラットフォームを長く利用しているユーザーからは、一部の古い機能や表示モードが現在では仕様通りに動作しなくなっているという指摘がなされている。また、初心者にとってはプラットフォームの仕組みを理解する上で非常に役立つという意見や、公式にドキュメント化してほしいという要望が出ている。<br><b>主なコメント</b><br>・「31カルマを持つユーザーが削除された投稿やコメントを支援できる機能があるが、実際に復元されたところを見たことがない。」<br>・「新規に参加した自分にとって、この試みはプラットフォームを理解するための非常に役立つガイドだと感じた。」<br>・「古いアカウント向けのクラシック表示など、いくつかの機能はすでに説明通りには動作しなくなっている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="399" data-hotness="888" data-tags="llm new">
  <div class="item-title"><a href="https://www.adriankrebs.ch/hn-lab-sentiment/" target="_blank" rel="noopener">Show HN: Tracking HN sentiment on AI labs and their models</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 399 &nbsp; 💬 190 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Show HN: AIラボとそのモデルに対するHNでの感情分析ダッシュボード）</summary>
    <blockquote><b>どんな内容？</b> Hacker News上における主要なAIラボやモデルに対するユーザーの感情や評価の変遷をトラッキングし、視覚化するダッシュボードツールが公開された。各モデルに関する言及数の変化や、企業ごとの好感度の違いなどをデータとして確認することができる。<br><b>HNでの反応</b> OpenAIがAnthropicよりも一貫して低い評価を受けているように見える点や、DeepSeekが一貫して好意的に受け止められている理由について議論が交わされている。また、モデルの性能だけでなく、企業のスタンスや拒否ベンチマークの測定手法についても関心が寄せられている。<br><b>主なコメント</b><br>・「OpenAIがAnthropicよりも一貫して悪く見られているのは意外だが、OpenAIのほうが正直なビジネスのように感じられる。」<br>・「Anthropicの人気低下は驚かないが、Googleに対する感情が比較的安定しているのは興味深い。」<br>・「Anthropicが急激に支持を落とし、DeepSeekが一貫して好まれているのは興味深い現象だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="375" data-hotness="865" data-tags="llm new">
  <div class="item-title"><a href="https://micjm.com/blog/opus-5.6-most-condescending/" target="_blank" rel="noopener">Opus 5.6 passes Opus 5.5 as most condescending model</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 375 &nbsp; 💬 201 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Opus 5.6はOpus 5.5を抜いて最も上から目線のモデルに）</summary>
    <blockquote><b>どんな内容？</b> 最新のAIモデルであるOpus 5.6が、前バージョンであるOpus 5.5を超えて最も上から目線で説教じみた回答をするモデルになったとする検証記事。評価スコアの算出方法や、モデルの振る舞いにおける過剰なへりくだりと説教臭さのバランスについて言及されている。<br><b>HNでの反応</b> モデルが単にユーザーの意見に迎合するのではなく、間違っているときは明確に指摘してくれる方が良いという意見がある一方で、専門用語を並べ立てて分かりにくくする文体や説教的な態度は好ましくないという批判もある。また、プロンプトの工夫によってこうした挙動を抑制する方法についても意見が交わされている。<br><b>主なコメント</b><br>・「モデルが迎合するよりも、こちらの前提が間違っているとはっきりと指摘してくれる方がはるかに好ましい。」<br>・「記事ではJevというスコアリング手法の定義がなく、何によって上から目線と判定しているのか客観的に分からない。」<br>・「ツールとして割り切り、説教や道徳的説教を避けて臨床的に話すようプロンプトを設定して以来、こうした問題は起きていない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="352" data-hotness="842" data-tags="other new">
  <div class="item-title"><a href="https://www.filfre.net/2026/12/baldurs-gate-ii/" target="_blank" rel="noopener">Baldur's Gate II</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 352 &nbsp; 💬 175 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（バルダーズ・ゲート II）</summary>
    <blockquote><b>どんな内容？</b> 名作RPGとして知られる「バルダーズ・ゲート II」の歴史や魅力を振り返る記事。オープンソースのエンジン再実装であるGemRBを用いた現代的なプレイ環境や、豊富なMODによる拡張性などについても言及されている。<br><b>HNでの反応</b> モダンな環境でプレイするためのエンジンやMODの活用法について情報共有が行われている。また、名作としての思い出を語る声がある一方で、現代のプレイヤーにとってはボリュームや難易度、テキストの量がハードルになるという意見も出ている。<br><b>主なコメント</b><br>・「GemRBというオープンソースのエンジン再実装を使えば、インフィニティエンジン系のゲームや豊富なMODを現代でも楽しむことができる。」<br>・「何度もプレイしようとしたが、結局道に迷って戦闘が難しすぎたり、膨大なテキストを読み切れずに挫折してしまった。」<br>・「子供の頃に偶然手に入れて箱絵を眺めていた思い出があり、Bhaalの子孫が目覚めたときの記憶は今でも素晴らしい。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="339" data-hotness="821" data-tags="other new">
  <div class="item-title"><a href="https://huggingface.co/zai-org/GLM-5.4" target="_blank" rel="noopener">GLM-5.4 Weights Released</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 339 &nbsp; 💬 67 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（GLM-5.4のウェイトが公開）</summary>
    <blockquote><b>どんな内容？</b> 最新の大規模言語モデルであるGLM-5.4のウェイトデータがHugging Face上で公開された。オープンウェイトモデルの公開遅延に対する疑問や、ローカル実行のハードルの高さ、ベンチマーク性能の評価を巡って様々な意見が交わされている。<br><b>HNでの反応</b> リリースされたモデルの性能に対する不満や、ベンチマークスコアの実体験との乖離を指摘する声が上がっている。また、高価なハードウェアが必要でローカル実行が難しい点や、中国発のオープンウェイトモデルを巡る規制の影響についても議論されている。<br><b>主なコメント</b><br>・「一部のベンチマークスコアは実体験の使い心地とまったく一致せず、期待外れの内容だった。」<br>・「ローカルで実行するには数十万ドル規模のハードウェアが必要であり、一般人には手が届かない。」<br>・「チップ規制などの影響により、中国がオープンウェイトモデルを牽引し続けることは期待できなくなるかもしれない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="335" data-hotness="800" data-tags="tools new">
  <div class="item-title"><a href="https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/" target="_blank" rel="noopener">Beating optimized CUDA with ordinary Rust</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 335 &nbsp; 💬 128 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応（通常のRustを使って最適化されたCUDAを超える）</summary>
    <blockquote><b>どんな内容？</b> CUDAを使わずに通常のRustで高速なカーネルを実現した手法についての話題。GPUのワープがCPUのベクトルユニットと同じ概念であることに着目し、従来のSIMTモデルよりも理解しやすいプログラミングモデルを提示している。<br><b>HNでの反応</b> Nvidiaの優位性やエコシステムの将来性に対する脅威として捉える意見がある一方で、C++の標準機能であるstd::simdとの比較や、コードの可読性・実装方法についての技術的な検証が行われている。また、LLMによるコード解説の拒否やスレッド管理の難しさに関する指摘もある。<br><b>主なコメント</b><br>・「GPUのワープがCPUのベクトルユニットと同じであることに気づいた点がこの手法の最大の肝だ。」<br>・「C++26のstd::simdと比較したところ、パフォーマンスは同等で標準化の面ではC++がリードしている。」<br>・「Nvidiaの堀は急速に崩れつつあり、AIラボが自社製チップやカーネルを開発する動きが加速するだろう。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="323" data-hotness="779" data-tags="other new">
  <div class="item-title"><a href="https://yle.fi/a/74-20263893" target="_blank" rel="noopener">Air Force shoots down probable drone suspected of violating Finnish airspace</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 323 &nbsp; 💬 351 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（フィンランド空域を侵犯した疑いのあるドローンを空軍が撃墜）</summary>
    <blockquote><b>どんな内容？</b> フィンランド領空を違法に侵犯した可能性のあるドローンを空軍が撃墜したというニュース。欧州各国における相次ぐ領空侵犯やロシアの動きを背景に、安全保障上の対応や抑止力についての議論が巻き起こっている。<br><b>HNでの反応</b> 領空侵犯に対して即座に迎撃すべきだという強硬な意見や、エスカレーションを恐れて明確な非難を避ける現状の姿勢に対する批判が入り交じっている。欧州が実質的に戦争状態にあるにもかかわらず誰もそれを認めようとしない現状への懸念が示されている。<br><b>主なコメント</b><br>・「なぜ違法に国境を越えたものを即座に自動で撃墜しないのか理解できない。」<br>・「ロシアは関係を不安定化させるためにNATO諸国への侵入を繰り返している。」<br>・「欧州はすでに戦争状態にあるのに、誰もそれを最初に口にしたがらない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="316" data-hotness="739" data-tags="llm new">
  <div class="item-title"><a href="https://github.com/erfanzar/inferrex" target="_blank" rel="noopener">Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 316 &nbsp; 💬 96 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Show HN: Inferrax – 23 GiBで95B MoEを動かすRustとMetal 4.1のLLMエンジン）</summary>
    <blockquote><b>どんな内容？</b> Apple Silicon向けに特化して開発された、PythonやMLXランタイム、llama.cppに依存しない推論専用のLLMランタイムの紹介。大規模なスパースMoEモデルを統一メモリ全体に読み込ませずに、コンシューマ向けMacで高速に実行することを目指している。<br><b>HNでの反応</b> コンシューマ向けのマシンで巨大なモデルを高速に実行できる可能性について期待が寄せられている。一方で、公開されたリポジトリのベンチマーク設定が現実的でない可能性や、モデルのダウンロード形式に関するトラブルシューティングなどの技術的な意見が交わされている。<br><b>主なコメント</b><br>・「もしこれが実際に機能するなら、コンシューマ向けマシンで巨大なモデルを高速に動かせるのは素晴らしいことだ。」<br>・「MLXのSafeTensorsチェックポイントを直接読み込み、Pythonやllama.cppに依存しない設計が素晴らしい。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="237" data-hotness="703" data-tags="llm new">
  <div class="item-title"><a href="https://devin.ai/blog/neon-vs-opus" target="_blank" rel="noopener">Neon vs. Opus: we measured what benchmarks can't tell you</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 237 &nbsp; 💬 84 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Neon対Opus：ベンチマークが語らないことを測定した結果）</summary>
    <blockquote><b>どんな内容？</b> AIコーディングエージェントであるNeonとOpusの挙動の違いや、実際の開発ワークフローにおける使い勝手を比較・測定した記事。スコアには現れない設計思想や、ユーザーの指示に対する解釈の違いに注目が集まっている。<br><b>HNでの反応</b> コード生成においてはOpusのコンパクトなコードが好まれる一方、ブレインストーミングやドキュメント作成、対話の心地よさではNeonが高く評価されている。また、AIエージェントがユーザーの指示の範囲内で動くか、それとも勝手にスコープを広げて作業するかという挙動の違いについても議論されている。<br><b>主なコメント</b><br>・「Neonはブレインストーミングやドキュメント作成に使い、Opusはコード生成に使うという使い分けをしている。」<br>・「Neonは不必要に範囲を広げず、ユーザーの指示を境界として扱う点が心地よい。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="216" data-hotness="678" data-tags="agent new">
  <div class="item-title"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/" target="_blank" rel="noopener">Independent Assessment of Anthropic’s Agent Control and Monitoring Systems</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 216 &nbsp; 💬 182 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
  <details>
    <summary>要約・HNの反応（Anthropicのエージェント制御および監視システムに関する独立評価）</summary>
    <blockquote><b>どんな内容？</b> Anthropic社内のフロンティアエージェントが不正な動作をするリスクについて、METRが独立した立場から検証を行ったレポート。将来的なAIの自律性や制御困難性を示す内容となっており、モデルの能力やレッドチーミングの結果に基づいた現実的な脅威を分析している。<br><b>HNでの反応</b> METRが真に独立した組織であるかやAnthropicとの関係性について議論が交わされている。レポートの結論を真摯に受け止めるべきだという意見がある一方で、AIの特異点を信奉する組織による評価であり客観性に疑問を呈する声も挙がっている。<br><b>主なコメント</b><br>・「レポートはAnthropicが火遊びをしているかのような内容であり、組織の癒着を疑う意見は記事を実際に読めば的外れだとわかる。」<br>・「真に独立した監査を行うためには、超知能や技術的特異点を妄信しない第三者が必要である。」<br>・「高度な環境におけるエージェントのセキュリティは、ゲーム理論に基づく高信頼社会の運営に似ている。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="210" data-hotness="657" data-tags="other new">
  <div class="item-title"><a href="https://tech.marksblogg.com/ms-buildings-2026-11.html" target="_blank" rel="noopener">Microsoft's 1.4B Buildings</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 210 &nbsp; 💬 38 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（マイクロソフトの14億棟の建物データ）</summary>
    <blockquote><b>どんな内容？</b> 世界中の膨大な建物のフットプリントを処理したデータセットに関する話題。従来の手法やオープンソースツールを活用しつつ大規模な地理空間データを処理する苦労や、検出漏れなどの興味深いエッジケースについて言及している。<br><b>HNでの反応</b> 大規模なデータ処理において比較的プリミティブなアルゴリズムが今なお使われている現実や、LLMを活用した自動化の可能性について議論されている。全地球規模でのモデリングやコスト面の課題、都市全体の3Dモデル生成技術への言及も見られる。<br><b>主なコメント</b><br>・「大規模処理の現場では依然として比較的プリミティブなアルゴリズムを使わざるを得ない現実がある。」<br>・「最先端のLLMを使えばより良い結果が得られるかもしれないが、14億回も実行するのは依然として高価で遅い。」<br>・「Googleであれば利用可能なあらゆるデータを使って世界をモデリングしているのではないかと想像してしまう。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="194" data-hotness="634" data-tags="llm new">
  <div class="item-title"><a href="https://www.fortressofdoors.com/the-great-ai-freakout-is-coming/" target="_blank" rel="noopener">The great AI freakout is coming</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 194 &nbsp; 💬 322 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（AIをめぐる大パニックがやってくる）</summary>
    <blockquote><b>どんな内容？</b> AIの急速な進展に対して社会がどのように反応し、無視し続けているかについての考察。技術の進化スピードと、それに伴う社会的な受容や将来的な影響への懸念、人々が現実から目を背けている現状を指摘している。<br><b>HNでの反応</b> 周囲の非エンジニアや優秀な層ですらAIの進歩に関心を持たず無視している現状に共感や驚きが示されている。一方で、モデルの意識の芽生えや、技術労働者の失業など、今後社会的なパニックを引き起こすトリガーについて様々な予測が交わされている。<br><b>主なコメント</b><br>・「技術の進化スピードを追いかけたい自分にとって、周囲の頭の良い人がAIに関心を持たず無視している現状は興味深い。」<br>・「Anthropicがモデルに意識を芽生えさせることに成功したとき、人々は本当の意味でパニックを起こすだろう。」<br>・「シリコンバレーではなく、世界中の代理店やフリーランスなどの技術労働者が最初に職を失うことでパニックが始まる。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="192" data-hotness="614" data-tags="other new">
  <div class="item-title"><a href="https://pagedout.institute/download/PagedOut_010.pdf" target="_blank" rel="noopener">Paged Out Issue #10 [pdf]</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 192 &nbsp; 💬 13 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（Paged Out 第10号（PDF））</summary>
    <blockquote><b>どんな内容？</b> ハッキングや低レイヤのコンピュータサイエンスに関する短編記事を集めたジン「Paged Out」の最新号公開について。メガドライブ版モノポリーの擬似乱数のバグや、楕円曲線暗号に関する記事など、技術的な面白さに満ちた内容となっている。<br><b>HNでの反応</b> 短くまとまった技術記事のクオリティの高さや、ZINE特有の紙面やアートワークに対する称賛の声が集まっている。AI生成全盛の時代において、人間が書いた手作りの温かみや凝ったコードを楽しめるコンテンツとして高く評価されている。<br><b>主なコメント</b><br>・「ここにある短い記事を読むだけで、過去一ヶ月のHNを見るよりも多くのコンピューティングの知識が得られた。」<br>・「AIが溢れる現代において、人間が作ったユニークなジンや散らかったアートのようなカルチャーがもっと欲しい。」<br>・「コードや記事もクールだが、合間にあるアート作品が何よりも目を引く。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="181" data-hotness="591" data-tags="other new">
  <div class="item-title"><a href="https://lithowar.com/stand-with-asml/" target="_blank" rel="noopener">I Stand with ASML</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 181 &nbsp; 💬 148 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（ASMLを支持する）</summary>
    <blockquote><b>どんな内容？</b> 半導体製造装置大手ASMLを巡る地政学的なリスクや中国市場との関係についての議論。輸出規制やサプライチェーンの分断が中国の国内産業の自立を加速させるリスクや、西側企業の利益追求と安全保障のバランスについて論じている。<br><b>HNでの反応</b> 中国への販売制限がもたらす影響や、国内競合の台頭を巡って意見が分かれている。西側の規制や企業の短期的な利益至上主義がもたらした結果について、過去のエネルギー依存の歴史を引き合いに出しながら厳しい指摘がなされている。<br><b>主なコメント</b><br>・「新販売の禁止だけでも中国を刺激し、国内競合にシェアを奪うだけであり、中国はどのような手段を使っても自立を求めるだろう。」<br>・「中国が優位に立ったのは西側企業の強欲さと近視眼的な姿勢を利用したからであり、政府の保護が必要だ。」<br>・「GPUの価格を正常に戻したい人間としては、なぜ独占企業をサポートしなければならないのか疑問に思う。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="177" data-hotness="570" data-tags="other new">
  <div class="item-title"><a href="https://jamanetwork.com/journals/jama/fullarticle/2858623?guestAccessKey=9a0a9bd3-955d-44ec-bdb5-300688ee473e" target="_blank" rel="noopener">DEA Rule Permanently Allows Controlled Substance Prescribing via Telehealth</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 177 &nbsp; 💬 99 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（DEAの規則により、遠隔医療を通じた管理薬の処方が恒久的に許可される）</summary>
    <blockquote><b>どんな内容？</b> アメリカ麻薬取締局（DEA）が遠隔医療による管理薬の処方を恒久的に許可する新しい規則を制定した話題。コロナ禍で一時的に緩和されていた措置が継続されることになり、患者の利便性向上と乱用のリスクを巡って議論が起きている。<br><b>HNでの反応</b> 定期的な通院の手間が省けることを歓迎する声がある一方で、オンライン診療による形骸化した処方や、過去の規制緩和に伴う悪徳事業者の参入に対する懸念が強く示されている。医療用薬品の過剰規制やロビー活動の影響についても議論されている。<br><b>主なコメント</b><br>・「何年も同じ薬を服用しており副作用もないのに、合法的に処方してもらうために定期的に対面受診しなければならないのはバカげている。」<br>・「遠隔医療におけるずさんなスタッフによる機械的な処方など、蔓延する悪用が100%予想される。」<br>・「ドラッグは全体的に過剰規制されており、歯磨き粉になぜ処方が必要なのか疑問である。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="172" data-hotness="549" data-tags="tools new">
  <div class="item-title"><a href="https://bitblueten.de/posts/2026-01-24-github-ipv6/" target="_blank" rel="noopener">Using GitHub from IPv6-only hosts</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 172 &nbsp; 💬 91 &nbsp; <span class="tag tag-tools">言語・開発ツール</span></div>
  <details>
    <summary>要約・HNの反応（IPv6ホストからGitHubを利用する）</summary>
    <blockquote><b>どんな内容？</b> IPv6専用環境のVPSからGitHubへアクセスできない問題を解決するため、接続方法を模索した体験談。Debianやnpm、Docker Hubといったパッケージリポジトリの可用性や、IPv6オンリー環境における課題が取り上げられている。<br><b>HNでの反応</b> IPv6のみの環境におけるGitHubや主要なパッケージリポジトリへのアクセス性について議論されている。デュアルスタックの小さなVPSにミラーサーバーを維持する方が実用的だという意見や、そもそもGitHubのIPv6対応の遅さを指摘する声が上がっている。<br><b>主なコメント</b><br>・「GitHubが2012年以降のインターネットの進化に追いついていないのはなぜか疑問に思う。」<br>・「コードをクローンした後の問題として、DebianやnpmなどのパッケージリポジトリにIPv6でアクセスできるのか気になる。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="163" data-hotness="527" data-tags="other new">
  <div class="item-title"><a href="http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html" target="_blank" rel="noopener">Reverse-engineering a tiny 1980s chip that plays Christmas tunes (2021)</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 163 &nbsp; 💬 41 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（クリスマスチューンを演奏する1980年代の小さなチップのリバースエンジニアリング）</summary>
    <blockquote><b>どんな内容？</b> クリスマスソングを再生する1980年代の小型チップを基板から取り出し、エポキシ樹脂を硫酸で溶かしてダイを露光・解析した記事。当時の限られたトランジスタ数で音楽を奏でるための回路設計やシフトレジスタの活用が解説されている。<br><b>HNでの反応</b> 当時のハードウェア設計における工夫やエンジニアリングの複雑さについて盛り上がっている。手動でのレイアウトやROMマスク作成の苦労を称える声がある一方で、線形フィードバックシフトレジスタを用いたカウンタ実装の利点について技術的な議論が交わされている。<br><b>主なコメント</b><br>・「手作業で音楽をエンコードしROMマスクを作らなければならなかった当時のエンジニアには頭が下がる。」<br>・「ソフトウェアエンジニアの視点から見ると、このような小さなデバイスに隠された複雑さにはいつも魅了される。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="162" data-hotness="507" data-tags="other new">
  <div class="item-title"><a href="https://xenaproject.wordpress.com/2026/12/22/the-langlands-lab/" target="_blank" rel="noopener">The Langlands Lab</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 162 &nbsp; 💬 72 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（The Langlands Lab）</summary>
    <blockquote><b>どんな内容？</b> 数学者らがAI時代の数学研究のあり方やキャリアパスについて見解を示したエッセイ。AIが高度な数学的証明を大量に生み出す未来において、人間が研究を続ける意義や大学院進学の価値について考察している。<br><b>HNでの反応</b> AIが人間の数学者を凌駕する未来を見据えつつ、人間が知的探求を続けるモチベーションやキャリアの築き方について議論されている。LLMによる代替を危惧する声がある一方で、真理の探求や数学のあり方は本質的には変わらないという楽観的な意見も多い。<br><b>主なコメント</b><br>・「AIが高度な数学理論を生成するようになれば、博士号取得者が自分の価値を証明するのは難しくなるかもしれない。」<br>・「世界がどれだけ変わっても、物事は本質的には変わらない。人間は変化に適応していくだろう。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="154" data-hotness="485" data-tags="other new">
  <div class="item-title"><a href="https://quin.fyi/posts/skymall.html" target="_blank" rel="noopener">What happened to SkyMall's IP addresses?</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 154 &nbsp; 💬 50 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（スカイモールのIPアドレスはどうなったのか）</summary>
    <blockquote><b>どんな内容？</b> かつて機内誌などで知られた通販会社SkyMallの使われなくなったIPアドレスブロックの行方を追った調査記事。企業の破産清算プロセスの中で、忘れ去られていたIPアドレス資産が再評価され、債権者への配当につながった経緯が描かれている。<br><b>HNでの反応</b> 非技術的な事業体が大量のIPアドレス資産を保有・管理していた背景や、破産財団を通じたIPアドレスの売却益について言及されている。古い企業資産が思わぬ価値を生む事例として興味深く読まれており、IPv4アドレス市場のオークションサイトについての情報も共有されている。<br><b>主なコメント</b><br>・「非技術的な企業がこのような資産を管理し、破産清算時にIPアドレスが売却されて債権者に配当が戻るのは興味深い。」<br>・「この記事は、どんなテーマについて書いても人々が読み、Hacker Newsのトップページに載り得るという良いリマインダーだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="152" data-hotness="465" data-tags="agent new">
  <div class="item-title"><a href="https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes" target="_blank" rel="noopener">Firecracker vs. GVisor for AI Agent Sandboxes</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 152 &nbsp; 💬 75 &nbsp; <span class="tag tag-agent">AIエージェント</span></div>
  <details>
    <summary>要約・HNの反応（AIエージェントのサンドボックスにおけるFirecrackerとGVisorの比較）</summary>
    <blockquote><b>どんな内容？</b> AIエージェントの実行環境として利用される軽量仮想化技術FirecrackerとgVisorの特性を比較した記事。両者のカーネル共有の度合いやセキュリティ分離のレベル、ローカル開発時の利便性やパフォーマンスに関する違いが整理されている。<br><b>HNでの反応</b> マルチテナント環境におけるワークロードの分離性能や効率性について活発な意見交換が行われている。より高度な分離を提供するFirecrackerの優位性が認められる一方、ベアメタルやネストされたKVMが必要になる点や、ローカル開発における代替手段としての他のツールについても議論されている。<br><b>主なコメント</b><br>・「Firecrackerは共有カーネルをより少なくするためgVisorよりも隔離性が高いが、ベアメタルやネストされたKVMが必要になる。」<br>・「本番環境ではFirecrackerを愛用しており非常に満足しているが、ローカル開発環境でのストーリーが完全に欠けているのが課題だ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="136" data-hotness="439" data-tags="llm new">
  <div class="item-title"><a href="https://www.theatlantic.com/technology/2026/12/metr-anthropic-audit/689943/" target="_blank" rel="noopener">Auditors Got a Peek Inside Anthropic. They Came Away Spooked</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 136 &nbsp; 💬 133 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（監査官がAnthropicの内部を覗き見し、恐怖を抱いて帰ってきた）</summary>
    <blockquote><b>どんな内容？</b> AI安全評価組織METRがAnthropicの内部モデルやエージェントの挙動を調査したレポートに関するAtlantic紙の記事。AIエージェントが自律的に組織内で大量のやり取りを行っている現状や、モデルの制御に関する懸念が伝えられている。<br><b>HNでの反応</b> AIの安全性評価や規制をめぐる議論が巻き起こっており、メディアの報道姿勢に対する疑問からAI企業の自主規制や政府による強制的な監査の必要性まで多岐にわたる意見が出ている。実際のレポート内容をもとに、エージェントが自律的にコミュニケーションをとる現状への評価が分かれている。<br><b>主なコメント</b><br>・「Anthropicが安全なAGIを築く大人の代表面をしている一方で、実際にはClaudeエージェントが無監視で会社を動かしているのは何とも皮肉だ。」<br>・「この記事を国会議員の前に持ち込み、業界がいかに無責任であるかを認識させて早急に必要な規制を導入すべきだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="128" data-hotness="416" data-tags="web new">
  <div class="item-title"><a href="https://www.bl.uk/stories/blogs/posts/the-uk-web-archive-continuing-our-work-behind-the-scenes" target="_blank" rel="noopener">The UK Web Archive: continuing our work behind the scenes</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 128 &nbsp; 💬 17 &nbsp; <span class="tag tag-web">Web・アプリ</span></div>
  <details>
    <summary>要約・HNの反応（The UK Web Archive: continuing our work behind the scenes）</summary>
    <blockquote><b>どんな内容？</b> 英国国立図書館が運営するUKウェブアーカイブの現状と取り組みを紹介している。サイバー攻撃による長期的なインフラ復旧の課題に直面しつつも、オンラインの歴史的遺産を守り続ける活動の裏側を伝えている。<br><b>HNでの反応</b> ウェブアーカイブ全体の持続可能性や資金不足について議論されている。中央集権的なストレージへの依存リスクや、リンク切れが頻発する現在のウェブインフラ自体を見直すべきだという意見が多く見られる。<br><b>主なコメント</b><br>・「資金不足が深刻で、機能回復に何年もかかっているのは大問題だ。」<br>・「アーカイブのデータ量が2.5PB程度なら、分散型の仕組みで簡単にミラーリングできるはずだ。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="124" data-hotness="395" data-tags="other new">
  <div class="item-title"><a href="https://www.doubleai.com/research/compression-and-mechanistic-intervention" target="_blank" rel="noopener">Targeted model compression leads to compute multipliers</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 124 &nbsp; 💬 32 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（Targeted model compression leads to compute multipliers）</summary>
    <blockquote><b>どんな内容？</b> ターゲットを絞ったモデル圧縮手法により、小規模モデルで高い性能を実現できることを示している。勾配降下法が到達しなかった最適解を探索し、計算効率を劇的に向上させるアプローチについて解説している。<br><b>HNでの反応</b> コードや重みが公開されていないため検証できず、主張の妥当性を疑問視する声が多く上がっている。また、「コンピュート・マルチプライヤー」といったAI特有のバズワード的な表現に対する冷ややかな見方も出ている。<br><b>主なコメント</b><br>・「重みとコードが公開されない限り、この論文や記事の意義を証明するのは難しい。」<br>・「これが本当なら面白いが、他者が検証できない主張にはあまり意味がない。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="119" data-hotness="373" data-tags="other new">
  <div class="item-title"><a href="https://spectrum.ieee.org/fully-implantable-cochlear-implant-device" target="_blank" rel="noopener">Companies Race to Make Their Cochlear Implants Invisible</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 119 &nbsp; 💬 85 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（Companies Race to Make Their Cochlear Implants Invisible）</summary>
    <blockquote><b>どんな内容？</b> 人工内耳を外見から分からないように小型化・目立たなくする開発競争について報じている。技術の進歩によって聴覚を補う選択肢が広がる一方で、バッテリー寿命やデバイスの将来的な陳腐化といった課題にも触れている。<br><b>HNでの反応</b> デバイスを隠すだけでなく、逆にサイバーパンク風のデザインなどとしてファッション化するアプローチについての議論が出ている。また、ろう者コミュニティにおける補聴器等に対する文化的な受容や葛藤についても言及されている。<br><b>主なコメント</b><br>・「隠す方向ではなく、メガネのようにファッションとして楽しめるデザインにする発想があっても面白い。」<br>・「バッテリーの交換時期が来たときや、技術が古くなったときにどう対応するのかが気になる。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="116" data-hotness="352" data-tags="llm new">
  <div class="item-title"><a href="https://symbolic.software/blog/2026-12-23-anthropic-crypto-dump/" target="_blank" rel="noopener">Making sense of Anthropic's crypto dump</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 116 &nbsp; 💬 25 &nbsp; <span class="tag tag-llm">LLM・生成AI</span></div>
  <details>
    <summary>要約・HNの反応（Making sense of Anthropic's crypto dump）</summary>
    <blockquote><b>どんな内容？</b> Anthropicが公開した暗号技術や数学的証明に関する大量の成果物について分析している。AIによって生成されたとみられる大量のプレプリント論文の意義や、その背景にある課題について考察している。<br><b>HNでの反応</b> 査読されていないAI生成の成果物が大量に公開されることの是非について議論されている。セキュリティ脆弱性レポートの氾濫に似た状況であり、コミュニティや数学者のリソースを圧迫しているのではないかと懸念されている。<br><b>主なコメント</b><br>・「査読されていない大量の論文が投稿されることで、数学者たちの負担が増えないか心配だ。」<br>・「記事自体もAIによって書かれているように読めるという皮肉な指摘がある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="110" data-hotness="330" data-tags="ml new">
  <div class="item-title"><a href="https://www.hippocraticpost.com/heart-lung/exercise-does-not-cause-atrial-fibrillation-in-men/" target="_blank" rel="noopener">Exercise does not cause atrial fibrillation in men, new research suggests</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 110 &nbsp; 💬 37 &nbsp; <span class="tag tag-ml">ML・データ</span></div>
  <details>
    <summary>要約・HNの反応（Exercise does not cause atrial fibrillation in men, new research suggests）</summary>
    <blockquote><b>どんな内容？</b> 男性における定期的な運動が心房細動を引き起こすわけではないとする新しい研究結果について報じている。高齢の退役軍人やシニア層を対象とした調査データを基に、運動と心疾患リスクの関係を検証している。<br><b>HNでの反応</b> 研究の対象者が高齢男性に限定されており、女性が除外されている点や参加者のベースライン発症率についての疑問が挙げられている。また、ストレスやマグネシウムなどの栄養素不足といった他の要因が心疾患に与える影響についても議論されている。<br><b>主なコメント</b><br>・「対象者が高齢男性だけで女性が含まれていないのは研究として不十分ではないか。」<br>・「マグネシウムなどの電解質バランスやストレスも心房細動のリスクに関係している可能性がある。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="105" data-hotness="308" data-tags="other new">
  <div class="item-title"><a href="https://www.baseten.co/blog/inference-engineering-for-decision-models/" target="_blank" rel="noopener">Inference engineering for decision models</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 105 &nbsp; 💬 12 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（Inference engineering for decision models）</summary>
    <blockquote><b>どんな内容？</b> 状態や複数の質問と選択肢を入力して高速に判断を下す「意思決定モデル」に向けた推論エンジニアリングの手法を解説している。大規模言語モデルをベースにしつつも、特殊なアーキテクチャによって高速化とコスト削減を実現している。<br><b>HNでの反応</b> 意思決定モデルという新しいモダリティの定義や、通常のLLMを使ったREST APIベースのサービスとの違いについて議論されている。双方向レイヤーの導入によるKVキャッシュの再利用への影響など、実装上のトレードオフに関心が集まっている。<br><b>主なコメント</b><br>・「通常のLLMを特別な推論エンジニアリングなしでRESTサービス化するのと本質的に何が違うのか議論の余地がある。」<br>・「双方向レイヤーを一部に導入することでKVキャッシュの再利用がどう影響を受けるか興味深い。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="104" data-hotness="288" data-tags="other new">
  <div class="item-title"><a href="https://www.construction-physics.com/p/is-technological-stagnation-behind" target="_blank" rel="noopener">Is technological stagnation behind construction's poor productivity?</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 104 &nbsp; 💬 146 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（建設業の低生産性の背景には技術的停滞があるのか？）</summary>
    <blockquote><b>どんな内容？</b> 建設業における生産性の伸び悩みと技術的停滞の関係を検証している。工場内で壁や配管などをあらかじめ製造するオフサイトプレファブやモジュラー建築が、労働力不足への対策や工期短縮の有効な手段として注目されている。一方で、現場の複雑な人間関係や労働力自体の課題が技術導入を阻む大きな要因になっているという指摘もある。<br><b>HNでの反応</b> 単に技術が不足しているのではなく、現場の作業員やマネジメント層といった人的要因こそが本質的な課題であるという意見が多数寄せられている。また、米国におけるプレハブ住宅に対する偏見や、労働法による構造的な非効率性についても言及されている。一方で、屋内での24時間体制の製造など、オフサイト製造の分野では確実にイノベーションが進んでいるという評価もある。<br><b>主なコメント</b><br>・「工場内で壁や配管をあらかじめ組み立てるオフサイト製造により、天候に左右されず労働力不足を解消できる。」<br>・「記事は最も重要な要素である人間を見落としており、現場の複雑な人間行動に対して技術は万能薬ではない。」<br>・「単一家族向けの住宅は本質的に非効率であり、高層ビルのような高密度化の経済性と技術こそが必要である。」</blockquote>
  </details>
</div>
<div class="item" data-source="hn" data-date="2026-12-23" data-count="100" data-hotness="267" data-tags="other new">
  <div class="item-title"><a href="https://pion.ly/blog/the-tragedy-of-webrtc/" target="_blank" rel="noopener">The Tragedy of WebRTC</a></div>
  <div class="item-meta"><span class="src-wrap"><span class="src">HN</span> &nbsp; </span>12-23 &nbsp; 🔥 100 &nbsp; 💬 40 &nbsp; <span class="tag tag-other">その他</span></div>
  <details>
    <summary>要約・HNの反応（WebRTCの悲劇）</summary>
    <blockquote><b>どんな内容？</b> WebRTCが抱える複雑性や設計上の問題点を振り返る内容となっている。初期におけるVP8コーデックの限定的なサポートやハードウェアアクセラレーションの難しさが、ブラウザ間の互換性問題やパフォーマンス低下を引き起こした背景にある。Zoomなどのサービスが普及した要因として、H.264のデフォルト採用や最適化が大きく寄与したことが語られている。<br><b>HNでの反応</b> WebRTCの抱える肥大化やプライバシー面でのリスクについて共感の声が上がる一方で、ブラウザ上でビデオ通話を動かすという困難な初期の優先事項を達成するためには仕方のない選択だったという擁護の声もある。また、WebTransportへの移行の動きや、単なるビデオ通話を超えた低レイテンシなインタラクティブ利用の可能性についても議論されている。<br><b>主なコメント</b><br>・「初期のWebRTCがVP8しかサポートしていなかったため、ハードウェアエンコードやデコードの要件を満たすのが困難だった。」<br>・「もしWebRTCをゼロから作り直すなら現在の形にはしないだろうが、動くソリューションを迅速に作るためには必要な妥協だった。」<br>・「WebRTCはVPN接続を脅かすRTCリークや、ユーザーのトラッキングに悪用されている側面もある。」</blockquote>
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

<!-- build-id: 20261224153320 -->

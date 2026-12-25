---
layout: post
title: "2026-12-25 : トレンド論文"
date: 2026-12-25 11:55:00 +0900
categories: [arxiv]
---

<style>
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
</style>

<div class="tab-nav">
  <button id="genre-all" class="tab-btn active" onclick="clearGenres()">ALL <span class="cnt"></span></button>
  <button class="tab-btn genre-btn" data-tag="safety" onclick="toggleGenre(this)">Safety <span class="cnt"></span></button>
  <button class="tab-btn genre-btn" data-tag="robotics" onclick="toggleGenre(this)">Robotics <span class="cnt"></span></button>
  <button class="tab-btn genre-btn" data-tag="audio" onclick="toggleGenre(this)">Audio <span class="cnt"></span></button>
  <button class="tab-btn genre-btn" data-tag="vision" onclick="toggleGenre(this)">Vision・3D <span class="cnt"></span></button>
  <button class="tab-btn genre-btn" data-tag="agent" onclick="toggleGenre(this)">Agent <span class="cnt"></span></button>
  <button class="tab-btn genre-btn" data-tag="train" onclick="toggleGenre(this)">Train・Arch <span class="cnt"></span></button>
  <button class="tab-btn genre-btn" data-tag="llm" onclick="toggleGenre(this)">LLM・NLP <span class="cnt"></span></button>
</div>
<div class="sort-bar">
  <button class="sort-btn active" data-sort="upvotes" onclick="setSort('upvotes',this)">Upvotes</button>
  <button class="sort-btn" data-sort="stars" onclick="setSort('stars',this)">Stars</button>
  <button class="sort-btn" data-sort="latest" onclick="setSort('latest',this)">Latest</button>
  <button id="toggle-new" class="sort-btn new-toggle" onclick="toggleNew(this)">NEW <span class="cnt"></span></button>
  <button id="toggle-gh" class="sort-btn gh-toggle" onclick="toggleGh(this)">GitHub <span class="cnt"></span></button>
  <button id="toggle-details" class="sort-btn" onclick="toggleAllDetails(this)">要約をすべて開く</button>
</div>

<div id="paper-list">
<div class="paper" data-tags="agent" data-upvotes="201" data-stars="0" data-date="2026-12-22" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.34628" target="_blank" rel="noopener">Self-Managing Agent Teams Achieve Collective Intelligence</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 201 upvotes</span> · 12-22 · Xinglang Zhang</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 複数のAIエージェント（自律的に動くプログラム）でチームを組むとき、仕事の割り振りを一人の人間や親玉のAIが事前に決める必要があり、長い仕事の途中で状況が変わると対応できないという問題があった。これが原因で、複雑な共同作業をうまく進めるのが難しかった。<br><b>どうやった？</b> チーム全員が対等な立場で、メンバーの加入や離脱、共有する情報の管理を自分たちで行うSelf-Managing Agent Teams（SMAT）という仕組みを作った。まるで全員がリーダーのように、仕事の進み具合に合わせてチームの組み方を自分たちでリアルタイムに変えていく。<br><b>何がうれしい？</b> ProgramBenchというテストで、32匹のAIエージェントを使ったチームを8.9ポイント上回りながら、コストを43%削減できた。さらに、3時間でSmt solver（数式の証明をするプログラム）をゼロから作り上げ、人間のコンテスト優勝者よりも高いスコアを記録した。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="199" data-stars="1202" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.39766" target="_blank" rel="noopener">WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 199 upvotes</span> <span class="tag tag-hf">★ 1202 stars</span> · 12-24 · Yuxuan Zhang · <a href="https://github.com/TIGER-AI-Lab/WebsiteBench" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIエージェントがブラウザの画面を見るだけで、元のソースコードなしにウェブサイトを作り直せるかは分かっていない。既存のAIはウェブサイトの見た目や動きを再現するテストで7.3%から26.1%しか合格できず、特に複雑な作業の再現に苦労している。<br><b>どうやった？</b> 70個のフルスタックなウェブサイトを集めたベンチマークWebsiteBenchを作り、8つの最先端モデルに最大16時間かけてウェブサイトを探索させ、オフラインで複製させました。モデルがどのように失敗するかを分析したり、人間が探索した跡を与えて動きを確認する実験を行いました。<br><b>何がうれしい？</b> AIエージェントがウェブサイトの仕組みを発見して動くコードにする難しさが明らかになり、人間の探索データを渡すとGrok 4.6の平均スコアが2.8%から9.8%に向上しました。これにより、今後のAIエージェントの改良に向けた課題と改善の手がかりが得られます。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="189" data-stars="0" data-date="2026-12-24" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.37536" target="_blank" rel="noopener">Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 189 upvotes</span> · 12-24 · Heng You</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AI（人工知能）が過去の会話を記憶して長期間のやり取りをするとき、普通のAIだけでは情報の整理やコストの調整が難しくうまく記憶を残せないという問題がある。そのため、重要な情報を上手に抜き出して整理する仕組みが必要とされていた。<br><b>どうやった？</b> Qwen3.5-9BというベースのAIを元にして、記憶の書き込み専用のモデルを作った。まずはしっかり記憶を作る学習を行い、次に答えの質を高める段階と、文字数を減らして効率を良くする段階の2つの強化学習を順番に行うことで、賢さと効率を両立させた。<br><b>何がうれしい？</b> 結果として、効率化モデルは従来のものと比べて記憶の文字数を52.1%減らしつつ、性能の低下をわずか3.13ポイントに抑えることに成功した。これにより、AIがより少ないコストで長期間の記憶を上手に管理できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision" data-upvotes="127" data-stars="3" data-date="2026-12-21" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.12272" target="_blank" rel="noopener">Demystifying Thinking With Images</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 127 upvotes</span> <span class="tag tag-hf">★ 3 stars</span> · 12-21 · Bingyang Wang · <a href="https://github.com/Irisicy4/DemystifyingTWI" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIが画像をじっくり見る技術の仕組みは謎だった。なぜなら学習させると性能は上がるが、中身がどう動いているか分からなかったからだ。<br><b>どうやった？</b> 様々な条件でパーツを消したり動かしたりしてテストした。その結果、この技術は賢い推論ではなく、画像の解像度の差を埋めるための賢い拡大テクニックだと分かった。<br><b>何がうれしい？</b> この技術の本質が解像度を補うことだと判明し、AIの無駄な動作を減らして効率的に学習させられるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="llm" data-upvotes="115" data-stars="3" data-date="2026-12-22" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.33656" target="_blank" rel="noopener">Hidden Positives: Why Code Retrieval Benchmarks Underestimate Model Quality</a></strong></p>
<p><span class="tag tag-llm">LLM・NLP</span> <span class="tag tag-hf">▲ 115 upvotes</span> <span class="tag tag-hf">★ 3 stars</span> · 12-22 · Maria Ivanova · <a href="https://github.com/GigaCode-AI/MegaCode-Embeddings" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> テキストとコードを結びつける埋め込みモデルの評価において、コード検索のベンチマーク（性能測定用データセット）が正解の別実装を不正解とみなしてしまうため、モデル同士の正しい比較ができず性能が過小評価されていた。この矛盾が原因で、コード検索技術の進歩が妨げられていた。<br><b>どうやった？</b> 単一のLLM（大規模言語モデル）の判定者を使い、すべてのモデルが検索した候補の上位10個を同じ基準で再評価する統一プロトコルを導入した。さらに、小さめのLLMを使って学習用の巨大なデータセットMegaCodeを作り、これを用いて対照学習という方法で4つの異なるサイズのモデルを新しく訓練した。<br><b>何がうれしい？</b> 統一された評価方法において、新しく学習した0.5B（10億未満のパラメータを持つモデル）サイズのエージェントが、最大8Bサイズの従来のオープンなコード検索モデルの平均MRR@10（検索精度の指標）を上回った。7Bサイズのモデルでは、最強の従来手法を4.6ポイント上回る性能を達成した。</blockquote>
</details>
</div>

<div class="paper" data-tags="safety" data-upvotes="100" data-stars="93" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.36899" target="_blank" rel="noopener">WorkX: A Privacy-first and Cost-efficient AI Assistant</a></strong></p>
<p><span class="tag tag-safety">Safety</span> <span class="tag tag-hf">▲ 100 upvotes</span> <span class="tag tag-hf">★ 93 stars</span> · 12-23 · DreamX Team · <a href="https://github.com/AMAP-ML/WorkX" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> パソコン作業を手伝うAIは、クラウド上の計算に頼るため、データのプライバシー漏洩や高い利用料金が問題になっていた。一方で、端末単体で動く軽量なAIは、複雑で長時間の作業をこなすのが難しいという課題があった。<br><b>どうやった？</b> 端末で動くAIとクラウド上のAIをチームワークのように組み合わせるWorkXを開発した。難易度に応じて適切なAIを自動で切り替え、過去の会話や作業の履歴を上手に共有しながら効率よく処理を行う。<br><b>何がうれしい？</b> クラウドのトークン消費量を42.61%、API料金を38.05%削減しつつ、パソコン作業をスムーズにこなせるようになった。また、専用の最適化により、端末での処理速度も最大3.40倍にスピードアップした。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics new" data-upvotes="92" data-stars="68" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.37079" target="_blank" rel="noopener">Parallelizing Flows for One-Pass Action Generation</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 92 upvotes</span> <span class="tag tag-hf">★ 68 stars</span> · 12-24 · Kangye Ji · <a href="https://github.com/ky-ji/OneFlow" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> ロボットを動かすAIポリシーは高品質な行動を作れるが、何回も計算を繰り返すデノイジング（ノイズ除去による生成手法）が原因で、リアルタイムな応答が遅くなるという問題があった。計算を減らすと汎用性や品質が犠牲になるジレンマがあった。<br><b>どうやった？</b> OneFlowという仕組みを使い、複数ステップのノイズ除去を1回のフォワードパス（順方向の計算）で並行して処理できるようにしました。これは、あらかじめ複数の異なるノイズレベルの行動の塊を用意しておき、それらを同時に進めて最新の観測で更新していくアプローチです。<br><b>何がうれしい？</b> ロボットアームの動作生成において、複数のタスク性能を落とすことなく1回の計算で実行できるようになります。専用の実行エンジンと組み合わせたOneFlow+では、GR00T N1.7の遅延を9.77ミリ秒に短縮するなど、最大30倍の高速化を実現します。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="91" data-stars="1161" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.35593" target="_blank" rel="noopener">MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 91 upvotes</span> <span class="tag tag-hf">★ 1161 stars</span> · 12-23 · Chang Nie · <a href="https://github.com/MiG-NJU/MiniSkydive" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> パソコンを操作するAI（コンピュータ利用エージェント）は、これまでの手順を順番に実行するだけのもので、リアルタイムのやり取りや途中の割り込みに対応できなかった。また、音声対話用のAIは画面操作が苦手という課題があった。<br><b>どうやった？</b> 人間の言葉を耳で聞きながら手でパソコンを操作するように、音声や映像の認識と、実際の操作を切り分けて同時に動かすMiniSkydiveを開発した。これにより、人間が話している最中でも即座に行動を止めて割り込みに対応できる。<br><b>何がうれしい？</b> OSWorld-Verifiedベンチマークにおいて、従来の賢いAIと同等の成績を18.4%少ない手順で達成した。さらに、リアルタイムのタスクでは既存のオープンソースAIを22.6%上回るスコアを記録し、より自然で素早い操作が可能になった。</blockquote>
</details>
</div>

<div class="paper" data-tags="safety" data-upvotes="91" data-stars="102" data-date="2026-12-22" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.18102" target="_blank" rel="noopener">CyberPlayground: A Controllable Benchmark for Repository-Level Agentic Vulnerability Discovery</a></strong></p>
<p><span class="tag tag-safety">Safety</span> <span class="tag tag-hf">▲ 91 upvotes</span> <span class="tag tag-hf">★ 102 stars</span> · 12-22 · Yiyang Chen · <a href="https://github.com/cyberplayground-bench/cyberplayground" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIを使ってソフトウェアの脆弱性（セキュリティの弱点）を探す研究が進んでいるが、既存のテスト方法は過去の既知のバグに頼るため事前学習データの汚染リスクがあり、現実の複雑な問題に対応できていなかった。そのため、AIがなぜ脆弱性を見つけられるのか、なぜ見逃すのかの理由が十分に分からなかった。<br><b>どうやった？</b> 現実的で挑戦的な新しいテスト環境であるCyberPlaygroundを開発した。実際のオープンソースプロジェクトを基に、コード全体に散らばった手がかりをつなげないと見つからないような新しい脆弱性を意図的に178個のタスクの中に501個作り出し、その難しさを体系的に評価できるようにした。<br><b>何がうれしい？</b> 最強のAIモデルであっても検証済みの見つけられた割合が61.7%に留まり、まだ改善の余地があることが分かった。この仕組みにより、AIの探索や脆弱性特定における弱点を多角的に分析できるようになり、今後の性能向上の手がかりが得られる。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision" data-upvotes="84" data-stars="139" data-date="2026-12-21" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.31363" target="_blank" rel="noopener">Delta3R: Delta Memory for Streaming 3D Reconstruction</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 84 upvotes</span> <span class="tag tag-hf">★ 139 stars</span> · 12-21 · Yang Liu · <a href="https://github.com/Wang-pengfei/WorldMirror-3" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 動画から3D空間を復元する技術は、長時間の映像でエラーが蓄積したりメモリを大量に消費したりすることが課題だった。<br><b>どうやった？</b> フレーム単位の差分に注目するアテンション機構を導入した。過去の情報を固定サイズの状態に効率よく記憶させつつ、計算量を減らす仕組みを作った。<br><b>何がうれしい？</b> ピークメモリを約40%削減することに成功した。さらに既存手法を上回る精度で、深度や3Dポイントクラウドを高精度に推定できるようになった。</blockquote>
</details>
</div>

<div class="paper" data-tags="train new" data-upvotes="62" data-stars="67" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.32044" target="_blank" rel="noopener">Concentrated Gradients Amplify Forgetting: Dominant-direction Projection for Continual Multimodal Learning</a></strong></p>
<p><span class="tag tag-train">Train・Arch</span> <span class="tag tag-hf">▲ 62 upvotes</span> <span class="tag tag-hf">★ 67 stars</span> · 12-24 · Chengxiang Huang · <a href="https://github.com/AMAP-ML/DiGPro" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> マルチモーダル大規模言語モデル（複数の情報を扱うAI）を順番に学習させると、過去に覚えたことを忘れてしまうカタストロフィック忘却という問題が起きる。特に特定のパラメータに学習の変更が集中すると、過去のタスクに大きな悪影響を及ぼすことが分かっている。<br><b>どうやった？</b> 直近の勾配（パラメータの調整方向）の履歴から主要な方向を自動で選び出し、学習時の更新が他のタスクの邪魔にならないように調整するDiGProという手法を提案しました。過去のタスクのデータを保存しておく必要がないため、効率よく忘却を防ぎます。<br><b>何がうれしい？</b> マルチモーダルな継続学習のベンチマークにおいて、過去の記憶の忘却を一貫して減らし、最終的な性能を競合手法と同等以上に高めることができるようになります。これにより、新しいことを学びつつ古いことも忘れずに覚えているAIを作れます。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision" data-upvotes="61" data-stars="20" data-date="2026-12-21" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.19990" target="_blank" rel="noopener">Can Video Generation Models Really Learn to Reason?</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 61 upvotes</span> <span class="tag tag-hf">★ 20 stars</span> · 12-21 · Hongji Chen · <a href="https://github.com/VideoGym/VideoGym" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 動画生成モデルが本当に論理的な推論力を身につけているのか、それともパターンを真似しているだけなのか分かっていなかった。<br><b>どうやった？</b> 7段階の一般化レベルを持つ評価用ベンチマークを作り、未知のルールや組み合わせ問題でテストした。その結果、モデルは新しいタスクで正解率がほぼゼロまで低下した。<br><b>何がうれしい？</b> 現在の動画生成モデルは推論ではなく単に映像を描画しているだけだと判明し、真の推論には大規模な事前学習が必要だと示された。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="61" data-stars="3" data-date="2026-12-21" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.10994" target="_blank" rel="noopener">Recursive Task Evolution: Learner-Guided Task Construction for Terminal Agents</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 61 upvotes</span> <span class="tag tag-hf">★ 3 stars</span> · 12-21 · Derek Li · <a href="https://github.com/Recursive-Task-Evolution/recursive-task-evolution.github.io" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> コンピュータ操作を自動で行うエージェントの訓練では、多様なタスクを効率よく用意するのが難しかった。<br><b>どうやった？</b> AIが失敗した場所や足りないスキルを分析し、自動で新しい練習問題を作り出す仕組みを開発した。これにより、AIの苦手な部分を集中的に訓練できる。<br><b>何がうれしい？</b> Qwen3.5-27Bモデルの正解率が42.70%から62.70%へと大幅に向上し、より複雑な操作をこなせるようになった。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics" data-upvotes="60" data-stars="0" data-date="2026-12-23" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.35514" target="_blank" rel="noopener">Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 60 upvotes</span> · 12-23 · Runpei Dong</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 人型のロボットに複雑な全身の動きを学習させるには、大量のデモデータや事前の準備が必要で非常に難しかった。そのため、ロボットが自分で失敗から学び、上手に動くプログラムを作る仕組みが求められていた。<br><b>どうやった？</b> ロボットが自分で動くためのプログラムを書き、実際に体を動かして失敗の原因を自分で診断・修正しながらスキルを磨いていくSIMONという手法を開発した。人間のように言葉で反省点をまとめ、次の行動に活かす。<br><b>何がうれしい？</b> 事前の歩行学習なしで、シミュレーション上のシーンの98.4%を自力でクリアし、従来の学習済み歩行エージェントの性能を大きく上回った。さらに、実機のロボットを使った実験でも高い成功率を記録し、効率的なロボットの学習を実現した。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="59" data-stars="49" data-date="2026-12-23" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.35112" target="_blank" rel="noopener">med-e1: Towards Building Action Infrastructure for Medical Agents by Recursive Self-Improvement</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 59 upvotes</span> <span class="tag tag-hf">★ 49 stars</span> · 12-23 · Huihui Xu · <a href="https://github.com/uni-medical/med-e1" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 医療用AIエージェントを作る際、臨床の参照資料やツール、スキルをまとめた行動インフラを手作業で維持するのは非常に手間がかかる。エージェントが扱う専門分野が増えるほど、この手動でのメンテナンスが現実的ではなくなるという課題がある。<br><b>どうやった？</b> ステップごとの臨床スキルと15のツールを組み合わせたプラグインライブラリmed-e1を作成し、プラグイン単位の再帰的自己改善を行う進化エンジンを構築しました。タスクエージェントのセッションを読み込んでプラグインを自動で編集し、検証タスクで合格したものを残す仕組みです。<br><b>何がうれしい？</b> Qwen3.8-27Bで進化させたmed-e1を使うことで、MedXpertQAやHealthBench Professionalなどの医療系ベンチマークでAIエージェントの性能が一貫して向上します。また、作られたプラグインは他のモデルファミリーにも転用可能です。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="54" data-stars="47" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.39625" target="_blank" rel="noopener">Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 54 upvotes</span> <span class="tag tag-hf">★ 47 stars</span> · 12-24 · Venus Team · <a href="https://github.com/inclusionAI/Agent-Venus" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 実世界で長いタスクをこなすLLMベースのAIエージェントにおいて、高い能力と安全性を両立させることは難しい。安全性を意識しすぎると必要以上に拒否したり性能が下がったりする「セーフティ・タックス」が発生するという問題があった。<br><b>どうやった？</b> Agent-Venusという安全性と能力を両立したMixture-of-Experts（専門家モデルを組み合わせる方式）のエージェントファミリーを開発しました。失敗や成功から学ぶ自己改善ループや、意図・証拠・許可を制御する仕組み、初期の安全性露出などを組み合わせた3段階のポストトレーニングを行いました。<br><b>何がうれしい？</b> 20の能力ベンチマークのうち18で他のモデルを上回りつつ、トークン生成量を最大61.7%削減することに成功しました。また、エージェントの行動安全性に関する10のベンチマークでも優れた成績を収め、高いタスク有用性を維持しながら安全性を確保できます。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="52" data-stars="30" data-date="2026-12-22" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.34550" target="_blank" rel="noopener">Ichnia: From General to Medical Deep Research</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 52 upvotes</span> <span class="tag tag-hf">★ 30 stars</span> · 12-22 · The Ichnia Project Team · <a href="https://github.com/AQ-MedAI/Ichnia" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 深い調査を行うリサーチAIは、事実を答えたり複数の情報源からレポートをまとめる際に、医療分野では情報の信頼性や臨床的根拠の強さを正確に見極める必要があるが、従来のコンパクトなモデルではうまく対応できなかった。情報を圧縮する過程で重要なデータが失われることも課題だった。<br><b>どうやった？</b> 35B-A3Bサイズの汎用および医療用リサーチAIであるIchniaを開発した。情報を圧縮する際にも回答の候補や根拠を記録し続ける構造化されたリサーチ状態を維持し、ツールの出力と照らし合わせて情報の食い違いを防ぎながら、強化学習を用いて多段階の調査を行わせた。<br><b>何がうれしい？</b> Ichnia-baseは6つの汎用ベンチマークで40B未満のコンパクトなモデルのトップに立ち、BrowseCompで88.1%を記録した。Ichnia-medは医療のガイドライン作成などのテストで他のコンパクトモデルをリードし、新しく見つかった医療のエビデンスを実際の臨床につなげる手助けができるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision" data-upvotes="48" data-stars="32" data-date="2026-12-22" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.31362" target="_blank" rel="noopener">Spatial Intelligence: Foundations, Architectures, Methodologies, Applications and Challenges</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 48 upvotes</span> <span class="tag tag-hf">★ 32 stars</span> · 12-22 · Shengqiong Wu · <a href="https://github.com/spatial-agi/awesome-spatial-intelligence" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIが複雑な環境を見て、考えて、実際に行動する「空間知能」は、人間のような汎用人工知能（AGI）を目指す上で重要だが、研究分野が多岐にわたり全体像を把握するのが難しかった。<br><b>どうやった？</b> コンピュータビジョン、自然言語処理、3Dモデリング、ロボット工学など、さまざまな分野にまたがる空間知能の仕組みや応用例を体系的に整理し、基礎から実践までの一連の流れをまとめた。<br><b>何がうれしい？</b> 研究者や開発者が空間知能の全体像をスムーズに理解できるようになり、現実世界で正しく認識して行動できるロボットやAIシステムの開発を加速させるための確かな道しるべとなる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="45" data-stars="0" data-date="2026-12-23" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.30173" target="_blank" rel="noopener">AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 45 upvotes</span> · 12-23 · Wei Wang</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 案内や接客を行うロボットは、人が出入りするような開かれた空間で長時間動き続ける必要がある。しかし、周囲の環境が刻々と変わり、人間から突然話しかけられたり要求を変えられたりすると、従来のAIは処理が追いつかなくなっていた。<br><b>どうやった？</b> 人間の言葉の聞き取りや安全停止を担当する速い仕組み（System 1）と、複雑な役割や判断を担当する非同期の仕組み（System 2）を組み合わせたAstraBrain-Agentを開発した。これにより、周りが変化しても立ち止まらずに行動を続けられる。<br><b>何がうれしい？</b> ロボットが長時間にわたって安定して動作し、人間と会話しながらでも反応速度が遅くなることはなかった。これにより、混雑した場所でも途切れることなく、自然で確実な案内のやり取りができるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision" data-upvotes="45" data-stars="32" data-date="2026-12-22" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.34577" target="_blank" rel="noopener">LLScenes: A Dataset of High-Fidelity 3D Scenes Modeled Agentically from Real-World Scans</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 45 upvotes</span> <span class="tag tag-hf">★ 32 stars</span> · 12-22 · Yuheng Liu · <a href="https://github.com/lllab-org/llscenes" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 実世界の画像を基にして編集可能な3Dシーンを構築する際、従来の技術では物理的なシミュレーションの出発点として使えるような高品質で一貫性のある3Dモデルを手軽に作成するのが難しかった。<br><b>どうやった？</b> 実世界の画像を基にして編集可能な3DシーンのコレクションであるLLScenesを開発した。コーディングエージェントが複数視点からレイアウトを推定し、Pythonコードを書くことで形状や素材、照明を構築し、元のカメラ視点からのレンダリング結果を元画像と比較しながら修正を重ねる仕組みを作った。<br><b>何がうれしい？</b> DL3DVからの1000個の屋外シーンとScanNet++からの1000個の屋内シーンが含まれるデータセットが作成された。ユーザーは個別のオブジェクトを編集したり、物理的な特性を追加したりして、元の視点から変更結果を描画できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="45" data-stars="2" data-date="2026-12-21" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.28863" target="_blank" rel="noopener">TwinEnv-Bench: Beyond Greenhouse Sandboxes via Counterfactual Evaluation of Reactive and Proactive Environment Adaptation in Software Agents</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 45 upvotes</span> <span class="tag tag-hf">★ 2 stars</span> · 12-21 · Hengjie Zhu · <a href="https://github.com/TraceLite-AI/TwinEnv-Bench" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIエージェントの評価環境が実際と異なり、実際のサーバー環境の変化に対応できるかが分からないという問題があった。<br><b>どうやった？</b> 環境条件が異なる93のタスクを用意し、AIが未知の変更に適応できるかを調べるベンチマークを開発した。指示を与えると、AIの正解率は48.3%まで急激に低下した。<br><b>何がうれしい？</b> 環境への適応能力が不足していることが判明し、今後はエージェントに環境探索能力を組み込む必要があるという指針を示した。</blockquote>
</details>
</div>

<div class="paper" data-tags="train" data-upvotes="42" data-stars="53" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.37744" target="_blank" rel="noopener">Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE</a></strong></p>
<p><span class="tag tag-train">Train・Arch</span> <span class="tag tag-hf">▲ 42 upvotes</span> <span class="tag tag-hf">★ 53 stars</span> · 12-23 · Chongjun Tu · <a href="https://github.com/Transl9/Nested-MoE" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> Mixture-of-experts（専門家モデルの組み合わせ）は、メモリ容量が固定されているため、様々なメモリ制限の端末に合わせるのが難しいという問題がある。別々にモデルを用意するとストレージが無駄になり、従来の圧縮手法では精度が大きく下がる。<br><b>どうやった？</b> Nested-MoEという仕組みを使い、1つの学習済みモデルから、部分的に専門家を削って入れ子構造の小さいモデル家族を効率よく作り出す。重要度に応じて専門家を賢く選び、2段階の訓練で賢さを引き継がせる。<br><b>何がうれしい？</b> Qwen3.5-35B-A3Bでは元の性能の97.1%を維持しつつメモリを45.9%削減でき、様々な端末で効率よくAIを動かせるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics" data-upvotes="39" data-stars="48" data-date="2026-12-22" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.35234" target="_blank" rel="noopener">Keep Moving, Robot</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 39 upvotes</span> <span class="tag tag-hf">★ 48 stars</span> · 12-22 · Shihua Zhang · <a href="https://github.com/SuhZhang/AsyncRUA" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> カメラ映像と指示からロボットを動かす視覚言語モデル（VLM）は、動作のたびに計算待ちが発生して動きが途切れるという問題がある。従来の制御方式では中間地点でロボットが一時停止してしまうため、滑らかな動作を維持できないことが困りごとだ。<br><b>どうやった？</b> ロボットが現在の動きを実行している間に、VLMが次の司令を先読みして作成する非同期の仕組みを提案した。予測が外れた場合は新しい観測データを使ってその場で修正し、さらに予測結果を利用して動作の切り替えを滑らかにつなぐ。<br><b>何がうれしい？</b> ロボットが止まらずに素早く滑らかに動けるようになる。LIBEROなどの実験では、成功率を維持したまま実行速度の向上が確認された。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics" data-upvotes="39" data-stars="13" data-date="2026-12-22" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.34071" target="_blank" rel="noopener">CoSiT: Construct, Simulate, and Transfer for Real-to-Sim-to-Real Robot Manipulation</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 39 upvotes</span> <span class="tag tag-hf">★ 13 stars</span> · 12-22 · Yongwei Chen · <a href="https://github.com/cyw-3d/CoSiT" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 現実世界のロボットは試行錯誤にコストがかかるため、十分な経験を積むことが難しいという問題がある。現実の環境をそのまま再現して安全に学習させることができないのが背景にある困りごとだ。<br><b>どうやった？</b> 現実の映像から3Dシーンを構築し、物理エンジンでロボットの動きをシミュレーションする仕組みを作った。さらに、動画生成AIを使ってシミュレーション映像を現実そっくりの見た目に変換することで、効率的な学習を実現した。<br><b>何がうれしい？</b> 現実世界での試行回数を減らして効率よくロボットに経験を積ませることができる。実機タスクの実験では、動作セグメント数が62.0%減り、実行時間が39.7%短縮された。</blockquote>
</details>
</div>

<div class="paper" data-tags="llm" data-upvotes="38" data-stars="11" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.36998" target="_blank" rel="noopener">Looping Can Improve LLM Self-Assessment</a></strong></p>
<p><span class="tag tag-llm">LLM・NLP</span> <span class="tag tag-hf">▲ 38 upvotes</span> <span class="tag tag-hf">★ 11 stars</span> · 12-23 · Shiyu Ni · <a href="https://github.com/ShiyuNee/LoopConf" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 大規模言語モデル（LLM）は自分の答えの正しさを自己評価するのが苦手で、自信過剰になりやすいという問題がある。途中の文章を長く出力して推論を増やす方法もあるが、それがかえって邪魔になることもある。<br><b>どうやった？</b> 文字を多く出力する代わりに、同じ思考回路をぐるぐる回す「ループ構造」を使って計算量を増やす手法を検証した。これにより、余計な文字を増やさずに頭の中での計算だけを深くすることができる。<br><b>何がうれしい？</b> ループによる計算を行うことで、間違った回答に対する自信が減り、正解率が上がって自信の正確さが改善されることが分かった。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics new" data-upvotes="37" data-stars="28" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.34004" target="_blank" rel="noopener">EmbodiGrade: Benchmarking Embodied Generalization from Lab Skills to Real-World Works</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 37 upvotes</span> <span class="tag tag-hf">★ 28 stars</span> · 12-24 · Heqing Yang · <a href="https://github.com/meituan-longcat/EmbodiGrade" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> ロボットの頭脳である基盤モデルを現実の世界でうまく動かしたいが、今のテスト方法は特定の練習に頼りすぎて本当の実力が分からないという課題がある。<br><b>どうやった？</b> 実験室と現実の仕事を模した568の実験室タスクと50の現実タスクからなるテスト環境EmbodiGradeを作り、少数の見本を使う方法などでモデルの汎用性を徹底的に測る。<br><b>何がうれしい？</b> 21個のモデルを評価した結果、新しいモノの位置や行動の予測が難しいことなどが判明し、安全性や実行品質を多角的に測定できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="36" data-stars="51" data-date="2026-12-23" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.35410" target="_blank" rel="noopener">BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 36 upvotes</span> <span class="tag tag-hf">★ 51 stars</span> · 12-23 · Xintian Li · <a href="https://github.com/LiixTT/BeyondDRC" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AI（LLMエージェント）が作ったアナログ回路の設計図は基本検査に合格しても、実際の過酷な環境や経年変化で壊れやすいという問題があるが、従来のテストではそれが検出できない。<br><b>どうやった？</b> 人間の専門家が作った最高峰の設計図を基準にし、物理的なストレス試験を行う新しいテスト環境BeyondDRCを開発してAIの設計を厳しくチェックする。<br><b>何がうれしい？</b> AIの設計図の94.5%がストレス試験で人間に敗北することが判明し、詳細な設計指針を与えることで効率的に品質を改善できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="36" data-stars="0" data-date="2026-12-22" data-github="0">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.35428" target="_blank" rel="noopener">INTELLECT-4: Technical Report</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 36 upvotes</span> · 12-22 · Prime Intellect</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> オープンソースのモデルが長期間の複雑なエージェント作業をうまくこなすには、データや学習環境、強化学習の仕組みをうまく組み合わせる必要があるが、その統合的な検証が求められていた。<br><b>どうやった？</b> 284Bパラメータを持つMixture-of-ExpertsモデルであるINTELLECT-4を、データ生成から強化学習までを統合した単一のスタックで学習させた。Pythonコードを自分で書きながら道具を使ったり、タスクを分割して処理する仕組みを組み込んでいる。<br><b>何がうれしい？</b> 14のエージェント向けベンチマークのうち13でベースモデルを上回り、オープンソースモデルの中で最高性能を達成した。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="36" data-stars="0" data-date="2026-12-21" data-github="0">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.29491" target="_blank" rel="noopener">Web2LongTraj: Scaling Long-Horizon Agent Trajectories from Natural Web Corpora for Mid-Training</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 36 upvotes</span> · 12-21 · Weize Liu</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIの自律エージェント（指示を実行するプログラム）が複雑で長い手順の仕事をこなすためのデータを集めるのが、手作業の環境を作る必要があってとてもお金と時間がかかるという問題がある。<br><b>どうやった？</b> Web2LongTrajという仕組みを使い、インターネット上の膨大なWeb記事から実際のトラブル解決の記録を115万件集めた。さらに短い記録同士をつなぎ合わせたり組み合わせたりして、新しい環境を作ることなく5倍以上の106億トークンという大量の長い学習データを作り出した。<br><b>何がうれしい？</b> このデータでAIモデルのOlmo-3を事前学習させたところ、ツールの利用や複雑なやり取り、長期的記憶などのベンチマークで一貫して性能が向上した。例えばInstruct SFTでは8つのテストで平均4.7ポイント、Think SFTでは9.9ポイント向上した。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics new" data-upvotes="35" data-stars="6" data-date="2026-12-22" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.29342" target="_blank" rel="noopener">SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 35 upvotes</span> <span class="tag tag-hf">★ 6 stars</span> · 12-22 · Hao Chen · <a href="https://github.com/DAGroup-PKU/SwiftWAM" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> ロボットを賢くする既存のモデルは動作が遅く、家庭用パソコンのグラフィックボード（GPU）ではリアルタイムな制御ができないという問題がある。<br><b>どうやった？</b> 軽量な視覚特徴を使い、不要な複雑さを削ぎ落とした新しい軽量モデルSwiftWAMをゼロから作り、素早く未来の動きを予測して制御する。<br><b>何がうれしい？</b> わずか0.63B（10億未満のパラメータ）のモデルで秒間15から30回の滑らかな制御が可能になり、LIBERO-Paraで97.1%の成功率を達成する。</blockquote>
</details>
</div>

<div id="new-divider" class="new-divider" style="display:none;">ここから前回までの論文</div>
</div>

<script>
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
</script>

<!-- build-id: 20261225115528 -->

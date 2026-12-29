---
layout: post
title: "2026-12-29 : トレンド論文"
date: 2026-12-29 11:55:00 +0900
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
<div class="paper" data-tags="agent" data-upvotes="240" data-stars="50" data-date="2026-12-25" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.41291" target="_blank" rel="noopener">3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 240 upvotes</span> <span class="tag tag-hf">★ 50 stars</span> · 12-25 · Yuanhang Xiao · <a href="https://github.com/suyoumo/3DGameAgentBench" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIのプログラミングエージェント（自動で作る仕組み）が3Dゲームを作る際、ユーザーの度重なる要望の変更によって以前動いていた機能が壊れてしまうという問題がある。従来のテスト方法では新機能の確認と過去の機能の維持を同時に正しく評価することが難しかった。<br><b>どうやった？</b> 65個のブラウザベースの3Dゲームと529件のユーザー要望を追跡するベンチマーク「3DGameAgentBench」を開発した。保存されたビルドごとに要望の履歴を使ってテスト内容を自動で決定し、どの時点でエラーが起きたのかや要望が正しく反映され続けたかを検証する。<br><b>何がうれしい？</b> 過去の要件も含めてテストを行うと、最終テストをクリアした53個のビルドのうち25個で過去の機能が壊れていることが判明した。これにより、エージェントの開発において過去の機能が維持されているかを正確に評価できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="237" data-stars="1259" data-date="2026-12-24" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.39766" target="_blank" rel="noopener">WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 237 upvotes</span> <span class="tag tag-hf">★ 1259 stars</span> · 12-24 · Yuxuan Zhang · <a href="https://github.com/TIGER-AI-Lab/WebsiteBench" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIエージェントがブラウザの画面を見るだけで、元のソースコードなしにウェブサイトを作り直せるかは分かっていない。既存のAIはウェブサイトの見た目や動きを再現するテストで7.3%から26.1%しか合格できず、特に複雑な作業の再現に苦労している。<br><b>どうやった？</b> 70個のフルスタックなウェブサイトを集めたベンチマークWebsiteBenchを作り、8つの最先端モデルに最大16時間かけてウェブサイトを探索させ、オフラインで複製させました。モデルがどのように失敗するかを分析したり、人間が探索した跡を与えて動きを確認する実験を行いました。<br><b>何がうれしい？</b> AIエージェントがウェブサイトの仕組みを発見して動くコードにする難しさが明らかになり、人間の探索データを渡すとGrok 4.6の平均スコアが2.8%から9.8%に向上しました。これにより、今後のAIエージェントの改良に向けた課題と改善の手がかりが得られます。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="222" data-stars="0" data-date="2026-12-24" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.37536" target="_blank" rel="noopener">Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 222 upvotes</span> · 12-24 · Heng You</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AI（人工知能）が過去の会話を記憶して長期間のやり取りをするとき、普通のAIだけでは情報の整理やコストの調整が難しくうまく記憶を残せないという問題がある。そのため、重要な情報を上手に抜き出して整理する仕組みが必要とされていた。<br><b>どうやった？</b> Qwen3.5-9BというベースのAIを元にして、記憶の書き込み専用のモデルを作った。まずはしっかり記憶を作る学習を行い、次に答えの質を高める段階と、文字数を減らして効率を良くする段階の2つの強化学習を順番に行うことで、賢さと効率を両立させた。<br><b>何がうれしい？</b> 結果として、効率化モデルは従来のものと比べて記憶の文字数を52.1%減らしつつ、性能の低下をわずか3.13ポイントに抑えることに成功した。これにより、AIがより少ないコストで長期間の記憶を上手に管理できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="193" data-stars="71" data-date="2026-12-25" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.41450" target="_blank" rel="noopener">RSIBench: Can AI Agents Improve Their Own Harnesses?</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 193 upvotes</span> <span class="tag tag-hf">★ 71 stars</span> · 12-25 · Yuxuan Zhang · <a href="https://github.com/AgentExams/RSIBench" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIシステムが自らを繰り返し改良する再帰的自己改善において、AIの道具や文脈の使い方を管理するハーネスをエージェント自身がうまく改良できるか、そしてその改善が未知の課題でも通用するのかが分かっていなかった。<br><b>どうやった？</b> エージェントが自身のオープンソースのハーネスをタスクの履歴に基づいて自ら書き換え、モデルの重みは固定したまま性能向上を狙うベンチマーク「RSIBench」を導入した。改善されたハーネスは訓練タスクでの成績が良い場合のみ採用され、最終的な性能は未知のタスクで評価される。<br><b>何がうれしい？</b> Claude Opus 5は未知のタスク全体で8.33パーセントポイントのスコア向上を達成した。一方でGPT-5.5は特定の訓練タスクで改善したものの未知のタスクではスコアが下がるなど、未知のタスクでの評価の重要性が示された。</blockquote>
</details>
</div>

<div class="paper" data-tags="safety" data-upvotes="101" data-stars="95" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.36899" target="_blank" rel="noopener">WorkX: A Privacy-first and Cost-efficient AI Assistant</a></strong></p>
<p><span class="tag tag-safety">Safety</span> <span class="tag tag-hf">▲ 101 upvotes</span> <span class="tag tag-hf">★ 95 stars</span> · 12-23 · DreamX Team · <a href="https://github.com/AMAP-ML/WorkX" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> パソコン作業を手伝うAIは、クラウド上の計算に頼るため、データのプライバシー漏洩や高い利用料金が問題になっていた。一方で、端末単体で動く軽量なAIは、複雑で長時間の作業をこなすのが難しいという課題があった。<br><b>どうやった？</b> 端末で動くAIとクラウド上のAIをチームワークのように組み合わせるWorkXを開発した。難易度に応じて適切なAIを自動で切り替え、過去の会話や作業の履歴を上手に共有しながら効率よく処理を行う。<br><b>何がうれしい？</b> クラウドのトークン消費量を42.61%、API料金を38.05%削減しつつ、パソコン作業をスムーズにこなせるようになった。また、専用の最適化により、端末での処理速度も最大3.40倍にスピードアップした。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="92" data-stars="1607" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.35593" target="_blank" rel="noopener">MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 92 upvotes</span> <span class="tag tag-hf">★ 1607 stars</span> · 12-23 · Chang Nie · <a href="https://github.com/MiG-NJU/MiniSkydive" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> パソコンを操作するAI（コンピュータ利用エージェント）は、これまでの手順を順番に実行するだけのもので、リアルタイムのやり取りや途中の割り込みに対応できなかった。また、音声対話用のAIは画面操作が苦手という課題があった。<br><b>どうやった？</b> 人間の言葉を耳で聞きながら手でパソコンを操作するように、音声や映像の認識と、実際の操作を切り分けて同時に動かすMiniSkydiveを開発した。これにより、人間が話している最中でも即座に行動を止めて割り込みに対応できる。<br><b>何がうれしい？</b> OSWorld-Verifiedベンチマークにおいて、従来の賢いAIと同等の成績を18.4%少ない手順で達成した。さらに、リアルタイムのタスクでは既存のオープンソースAIを22.6%上回るスコアを記録し、より自然で素早い操作が可能になった。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics" data-upvotes="91" data-stars="95" data-date="2026-12-24" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.37079" target="_blank" rel="noopener">Parallelizing Flows for One-Pass Action Generation</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 91 upvotes</span> <span class="tag tag-hf">★ 95 stars</span> · 12-24 · Kangye Ji · <a href="https://github.com/ky-ji/OneFlow" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> ロボットを動かすAIポリシーは高品質な行動を作れるが、何回も計算を繰り返すデノイジング（ノイズ除去による生成手法）が原因で、リアルタイムな応答が遅くなるという問題があった。計算を減らすと汎用性や品質が犠牲になるジレンマがあった。<br><b>どうやった？</b> OneFlowという仕組みを使い、複数ステップのノイズ除去を1回のフォワードパス（順方向の計算）で並行して処理できるようにしました。これは、あらかじめ複数の異なるノイズレベルの行動の塊を用意しておき、それらを同時に進めて最新の観測で更新していくアプローチです。<br><b>何がうれしい？</b> ロボットアームの動作生成において、複数のタスク性能を落とすことなく1回の計算で実行できるようになります。専用の実行エンジンと組み合わせたOneFlow+では、GR00T N1.7の遅延を9.77ミリ秒に短縮するなど、最大30倍の高速化を実現します。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision new" data-upvotes="86" data-stars="73" data-date="2026-12-28" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.41456" target="_blank" rel="noopener">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 86 upvotes</span> <span class="tag tag-hf">★ 73 stars</span> · 12-28 · Yiran Guan · <a href="https://github.com/H-EmbodVis/Uspace" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 動画の空間的な質問に答えるには幾何学の理解が必要だが、従来の3D復元モデルは推論ができず、大規模マルチモーダル言語モデル（MLLM）は外部の3Dモジュールに頼るという課題があった。<br><b>どうやった？</b> UspaceというMLLMを開発し、モデル内部の隠れ状態から直接ピクセルごとの深度とカメラ姿勢を予測させることで外部モジュールを不要にした。さらにStreamLinkという手法でフレーム間の時間的つながりを初期のビジョンエンコーダーに追加した。<br><b>何がうれしい？</b> Uspace-4Bはストリーミング再構築モデルと同等の性能を持ちながら、VSI-Benchで74.2のスコアを記録し、Stream3D-Benchで96.1%の応答タイミング精度を達成した。これにより、3D復元と空間推論を一つのシンプルなMLLMで同時に処理できるようになった。</blockquote>
</details>
</div>

<div class="paper" data-tags="llm" data-upvotes="81" data-stars="0" data-date="2026-12-25" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.32186" target="_blank" rel="noopener">ReSink: Why Retaining Recurrent State Breaks Attention Sinks in Hybrid LLM</a></strong></p>
<p><span class="tag tag-llm">LLM・NLP</span> <span class="tag tag-hf">▲ 81 upvotes</span> · 12-25 · Mingfei Lu</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 長文を処理するハイブリッド型の言語モデルにおいて、メモリ節約のために古い情報を消すと深刻な繰り返しループに陥るという問題があった。これは従来の対策だけでは状態のズレを防げないことが原因だった。<br><b>どうやった？</b> 過去の状態を引き継ぐ際に特定の境界トークンのみをゼロの状態から評価する「ReSink」という訓練不要のルールを導入した。追加のメモリ領域や特殊なトークンを使わず、わずか0.7%未満の遅延追加でこの問題を解決する。<br><b>何がうれしい？</b> ReSinkを使うことで、追加のメモリを使わずに最大100万トークンまで安定した文章生成が可能になった。vLLMやSGLangなどのシステムに直接組み込むことができ、有効な処理能力を大きく向上させることができる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="70" data-stars="46" data-date="2026-12-25" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.35524" target="_blank" rel="noopener">Omni-Agent: Harnessing Agents for Any Modality</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 70 upvotes</span> <span class="tag tag-hf">★ 46 stars</span> · 12-25 · Hao Fei · <a href="https://github.com/Omni-Verses/Omni-Agent" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 人間や機器が生み出すデータはテキストや画像だけでなく医療データや音声など多様であるにもかかわらず、既存のAIモデルはごく一部のデータしか直接扱えず、コード生成エージェントでもファイルの内容を誤読することが多かった。<br><b>どうやった？</b> LLM（大規模言語モデル）の構造を変更することなく、あらゆるデータを認識・理解・推論できるオープンソースの仕組み「Omni-Agent」を開発した。データが持つ形式に合わせて認識operators（認識演算子）をアタッチし、ファイルの中身を段階的に読み取る。<br><b>何がうれしい？</b> Omni-Agentを導入することで、ツールのみを使う従来のエージェントに比べて難しいタスクでの認識精度が平均10.1ポイント、全体の回答精度が8.8ポイント向上した。GPT-6.2-solを使用した環境では98.1%の認識精度を達成した。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="65" data-stars="111" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.35112" target="_blank" rel="noopener">med-e1: Towards Building Action Infrastructure for Medical Agents by Recursive Self-Improvement</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 65 upvotes</span> <span class="tag tag-hf">★ 111 stars</span> · 12-23 · Huihui Xu · <a href="https://github.com/uni-medical/med-e1" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 医療用AIエージェントを作る際、臨床の参照資料やツール、スキルをまとめた行動インフラを手作業で維持するのは非常に手間がかかる。エージェントが扱う専門分野が増えるほど、この手動でのメンテナンスが現実的ではなくなるという課題がある。<br><b>どうやった？</b> ステップごとの臨床スキルと15のツールを組み合わせたプラグインライブラリmed-e1を作成し、プラグイン単位の再帰的自己改善を行う進化エンジンを構築しました。タスクエージェントのセッションを読み込んでプラグインを自動で編集し、検証タスクで合格したものを残す仕組みです。<br><b>何がうれしい？</b> Qwen3.8-27Bで進化させたmed-e1を使うことで、MedXpertQAやHealthBench Professionalなどの医療系ベンチマークでAIエージェントの性能が一貫して向上します。また、作られたプラグインは他のモデルファミリーにも転用可能です。</blockquote>
</details>
</div>

<div class="paper" data-tags="train" data-upvotes="64" data-stars="67" data-date="2026-12-24" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.32044" target="_blank" rel="noopener">Concentrated Gradients Amplify Forgetting: Dominant-direction Projection for Continual Multimodal Learning</a></strong></p>
<p><span class="tag tag-train">Train・Arch</span> <span class="tag tag-hf">▲ 64 upvotes</span> <span class="tag tag-hf">★ 67 stars</span> · 12-24 · Chengxiang Huang · <a href="https://github.com/AMAP-ML/DiGPro" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> マルチモーダル大規模言語モデル（複数の情報を扱うAI）を順番に学習させると、過去に覚えたことを忘れてしまうカタストロフィック忘却という問題が起きる。特に特定のパラメータに学習の変更が集中すると、過去のタスクに大きな悪影響を及ぼすことが分かっている。<br><b>どうやった？</b> 直近の勾配（パラメータの調整方向）の履歴から主要な方向を自動で選び出し、学習時の更新が他のタスクの邪魔にならないように調整するDiGProという手法を提案しました。過去のタスクのデータを保存しておく必要がないため、効率よく忘却を防ぎます。<br><b>何がうれしい？</b> マルチモーダルな継続学習のベンチマークにおいて、過去の記憶の忘却を一貫して減らし、最終的な性能を競合手法と同等以上に高めることができるようになります。これにより、新しいことを学びつつ古いことも忘れずに覚えているAIを作れます。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="63" data-stars="64" data-date="2026-12-25" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.31967" target="_blank" rel="noopener">Organizational AGI: From Autonomous Agents to Self-Evolving Organizations</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 63 upvotes</span> <span class="tag tag-hf">★ 64 stars</span> · 12-25 · Cheng Yang · <a href="https://github.com/NoetixAI/awesome-org-agi" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 現代のAI研究は単体のモデルや固定された役割のチャット形式に依存しているため、長期的なタスクでは文脈が消えたりファイル修正でエラーが連鎖したりするなど、持続的な協力体制が作れないという課題があった。<br><b>どうやった？</b> 組織を中心としたマルチエージェント設計と基盤モデルを組み合わせ、役割や記憶、運営ルールを自ら進化させる「Organizational AGI」という枠組みを提案した。集団的認知や環境実行などを網羅する4つのモジュール設計を用いている。<br><b>何がうれしい？</b> コミュニケーション構造の適応や過去の実行からのコード更新により、固定された仕組みよりも高い性能を発揮できるようになった。ただし複雑な企業タスクや長期シミュレーションではまだ精度が大きく下がるなどの課題も残されている。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics" data-upvotes="62" data-stars="0" data-date="2026-12-23" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.35514" target="_blank" rel="noopener">Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 62 upvotes</span> · 12-23 · Runpei Dong</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 人型のロボットに複雑な全身の動きを学習させるには、大量のデモデータや事前の準備が必要で非常に難しかった。そのため、ロボットが自分で失敗から学び、上手に動くプログラムを作る仕組みが求められていた。<br><b>どうやった？</b> ロボットが自分で動くためのプログラムを書き、実際に体を動かして失敗の原因を自分で診断・修正しながらスキルを磨いていくSIMONという手法を開発した。人間のように言葉で反省点をまとめ、次の行動に活かす。<br><b>何がうれしい？</b> 事前の歩行学習なしで、シミュレーション上のシーンの98.4%を自力でクリアし、従来の学習済み歩行エージェントの性能を大きく上回った。さらに、実機のロボットを使った実験でも高い成功率を記録し、効率的なロボットの学習を実現した。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="60" data-stars="102" data-date="2026-12-24" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.39625" target="_blank" rel="noopener">Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 60 upvotes</span> <span class="tag tag-hf">★ 102 stars</span> · 12-24 · Venus Team · <a href="https://github.com/inclusionAI/Agent-Venus" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 実世界で長いタスクをこなすLLMベースのAIエージェントにおいて、高い能力と安全性を両立させることは難しい。安全性を意識しすぎると必要以上に拒否したり性能が下がったりする「セーフティ・タックス」が発生するという問題があった。<br><b>どうやった？</b> Agent-Venusという安全性と能力を両立したMixture-of-Experts（専門家モデルを組み合わせる方式）のエージェントファミリーを開発しました。失敗や成功から学ぶ自己改善ループや、意図・証拠・許可を制御する仕組み、初期の安全性露出などを組み合わせた3段階のポストトレーニングを行いました。<br><b>何がうれしい？</b> 20の能力ベンチマークのうち18で他のモデルを上回りつつ、トークン生成量を最大61.7%削減することに成功しました。また、エージェントの行動安全性に関する10のベンチマークでも優れた成績を収め、高いタスク有用性を維持しながら安全性を確保できます。</blockquote>
</details>
</div>

<div class="paper" data-tags="llm" data-upvotes="54" data-stars="146" data-date="2026-12-24" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.36232" target="_blank" rel="noopener">Confucius4-T3PO: simulTaneous Translation via pareTo Policy Optimization</a></strong></p>
<p><span class="tag tag-llm">LLM・NLP</span> <span class="tag tag-hf">▲ 54 upvotes</span> <span class="tag tag-hf">★ 146 stars</span> · 12-24 · Lixin Wu · <a href="https://github.com/netease-youdao/Confucius4-T3PO" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 音声やテキストをリアルタイムで翻訳する同時通訳では、訳す正確さと、待たされないスピードのバランスを取るのが難しい。どちらか一方を優先すると、もう一方が犠牲になるという問題があった。<br><b>どうやった？</b> Qwen2.5-14B-Instructという大規模言語モデルをベースに、翻訳の品質と速度のバランスを段階的に学習させるConfucius4-T3POという仕組みを開発した。良い訳し方と適切な待ち時間を同時に探ることで、効率的な学習を実現した。<br><b>何がうれしい？</b> 英語から中国語への翻訳テストで、COMET（翻訳品質の評価指標）が86.95を記録し、品質とスピードを高いレベルで両立できるようになった。これにより、より自然で遅延の少ない同時通訳が可能になる。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision new" data-upvotes="53" data-stars="60" data-date="2026-12-28" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.34357" target="_blank" rel="noopener">Angle-Scheduled Muon: Replacing Implicit Step Decay with an Explicit Schedule</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 53 upvotes</span> <span class="tag tag-hf">★ 60 stars</span> · 12-28 · Chengxiang Huang · <a href="https://github.com/AMAP-ML/ASM" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> Muon最適化手法では、学習率が一定でも重みが大きくなるにつれて更新の割合が縮小してしまう暗黙的ステップ減衰が発生するという問題があった。<br><b>どうやった？</b> Angle-Scheduled Muon（ASM）を提案し、暗黙的なステップ減衰を明示的なスケジュールに置き換えた。重みの成長ではなく、現在の重みの大きさに比例した一定の割合で更新長を設定するようにした。<br><b>何がうれしい？</b> ASMは追加の直交化や勾配評価を必要とせず、ノルム計算を追加するだけでMuonやその変種を一貫して改善できるようになった。</blockquote>
</details>
</div>

<div class="paper" data-tags="train" data-upvotes="49" data-stars="49" data-date="2026-12-25" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.39353" target="_blank" rel="noopener">Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate</a></strong></p>
<p><span class="tag tag-train">Train・Arch</span> <span class="tag tag-hf">▲ 49 upvotes</span> <span class="tag tag-hf">★ 49 stars</span> · 12-25 · Guanxu Chen · <a href="https://github.com/biuboomc/Multivac-RSI" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIが自分で自分を賢くする再帰的自己改善において、様々な環境や進化アルゴリズムをまとめて安全に実験する共通のプラットフォームがなかった。そのため、異なるタスクやデバイス間で効率よく性能を向上させることが難しかった。<br><b>どうやった？</b> 進化アルゴリズムを自由に組み合わせるUnified Loopと、様々なデバイスや環境で安全に実験を管理するUnified Gateを組み合わせたMultivac-RSIというプラットフォームを開発した。AIが自らの改善方法を何度も繰り返しアップデートできるようにした。<br><b>何がうれしい？</b> テキストや画像などのマルチモーダルデータや、CPUやGPUといった異なるデバイス上で、AIが自律的に自己改善を行えるようになった。これにより、科学の発見やコンピュータ操作など、様々な分野で柔軟な最適化が可能になる。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="46" data-stars="0" data-date="2026-12-23" data-github="0">
<p><strong><a href="https://arxiv.org/abs/2612.30173" target="_blank" rel="noopener">AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 46 upvotes</span> · 12-23 · Wei Wang</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 案内や接客を行うロボットは、人が出入りするような開かれた空間で長時間動き続ける必要がある。しかし、周囲の環境が刻々と変わり、人間から突然話しかけられたり要求を変えられたりすると、従来のAIは処理が追いつかなくなっていた。<br><b>どうやった？</b> 人間の言葉の聞き取りや安全停止を担当する速い仕組み（System 1）と、複雑な役割や判断を担当する非同期の仕組み（System 2）を組み合わせたAstraBrain-Agentを開発した。これにより、周りが変化しても立ち止まらずに行動を続けられる。<br><b>何がうれしい？</b> ロボットが長時間にわたって安定して動作し、人間と会話しながらでも反応速度が遅くなることはなかった。これにより、混雑した場所でも途切れることなく、自然で確実な案内のやり取りができるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="train" data-upvotes="44" data-stars="59" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.37744" target="_blank" rel="noopener">Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE</a></strong></p>
<p><span class="tag tag-train">Train・Arch</span> <span class="tag tag-hf">▲ 44 upvotes</span> <span class="tag tag-hf">★ 59 stars</span> · 12-23 · Chongjun Tu · <a href="https://github.com/Transl9/Nested-MoE" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> Mixture-of-experts（専門家モデルの組み合わせ）は、メモリ容量が固定されているため、様々なメモリ制限の端末に合わせるのが難しいという問題がある。別々にモデルを用意するとストレージが無駄になり、従来の圧縮手法では精度が大きく下がる。<br><b>どうやった？</b> Nested-MoEという仕組みを使い、1つの学習済みモデルから、部分的に専門家を削って入れ子構造の小さいモデル家族を効率よく作り出す。重要度に応じて専門家を賢く選び、2段階の訓練で賢さを引き継がせる。<br><b>何がうれしい？</b> Qwen3.5-35B-A3Bでは元の性能の97.1%を維持しつつメモリを45.9%削減でき、様々な端末で効率よくAIを動かせるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics" data-upvotes="39" data-stars="29" data-date="2026-12-24" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.34004" target="_blank" rel="noopener">EmbodiGrade: Benchmarking Embodied Generalization from Lab Skills to Real-World Works</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 39 upvotes</span> <span class="tag tag-hf">★ 29 stars</span> · 12-24 · Heqing Yang · <a href="https://github.com/meituan-longcat/EmbodiGrade" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> ロボットの頭脳である基盤モデルを現実の世界でうまく動かしたいが、今のテスト方法は特定の練習に頼りすぎて本当の実力が分からないという課題がある。<br><b>どうやった？</b> 実験室と現実の仕事を模した568の実験室タスクと50の現実タスクからなるテスト環境EmbodiGradeを作り、少数の見本を使う方法などでモデルの汎用性を徹底的に測る。<br><b>何がうれしい？</b> 21個のモデルを評価した結果、新しいモノの位置や行動の予測が難しいことなどが判明し、安全性や実行品質を多角的に測定できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="llm" data-upvotes="39" data-stars="12" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.36998" target="_blank" rel="noopener">Looping Can Improve LLM Self-Assessment</a></strong></p>
<p><span class="tag tag-llm">LLM・NLP</span> <span class="tag tag-hf">▲ 39 upvotes</span> <span class="tag tag-hf">★ 12 stars</span> · 12-23 · Shiyu Ni · <a href="https://github.com/ShiyuNee/LoopConf" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 大規模言語モデル（LLM）は自分の答えの正しさを自己評価するのが苦手で、自信過剰になりやすいという問題がある。途中の文章を長く出力して推論を増やす方法もあるが、それがかえって邪魔になることもある。<br><b>どうやった？</b> 文字を多く出力する代わりに、同じ思考回路をぐるぐる回す「ループ構造」を使って計算量を増やす手法を検証した。これにより、余計な文字を増やさずに頭の中での計算だけを深くすることができる。<br><b>何がうれしい？</b> ループによる計算を行うことで、間違った回答に対する自信が減り、正解率が上がって自信の正確さが改善されることが分かった。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision" data-upvotes="37" data-stars="44" data-date="2026-12-25" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.39578" target="_blank" rel="noopener">WorldVerse: Any Views To Compose, One World To Traverse</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 37 upvotes</span> <span class="tag tag-hf">★ 44 stars</span> · 12-25 · Yuxue Yang · <a href="https://github.com/YuxueYang1204/WorldVerse" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 限られた画像から一貫性のある3D世界を作り出す際、バラバラの視点を繋ぐと動きが不自然になり、動画として生成すると無駄な計算が増えて複数のルート間の整合性が崩れるという問題があった。<br><b>どうやった？</b> 視点の管理と動画生成を効率化するWorldVerseというモデルを開発した。フレームごとの情報を双方向の注意機構で結び、カメラの位置情報を工夫して処理することで、滑らかな移動と一貫性のある空間表現を実現した。<br><b>何がうれしい？</b> 1枚の画像からでも正確なカメラ操作と空間の記憶を持った3D世界の探索が可能になった。また、視点の新規作成や3DGS（3Dガウススプラッティング）の画質向上などにおいて優れた性能を発揮する。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent" data-upvotes="37" data-stars="54" data-date="2026-12-23" data-github="1">
<p><strong><a href="https://arxiv.org/abs/2612.35410" target="_blank" rel="noopener">BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 37 upvotes</span> <span class="tag tag-hf">★ 54 stars</span> · 12-23 · Xintian Li · <a href="https://github.com/LiixTT/BeyondDRC" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AI（LLMエージェント）が作ったアナログ回路の設計図は基本検査に合格しても、実際の過酷な環境や経年変化で壊れやすいという問題があるが、従来のテストではそれが検出できない。<br><b>どうやった？</b> 人間の専門家が作った最高峰の設計図を基準にし、物理的なストレス試験を行う新しいテスト環境BeyondDRCを開発してAIの設計を厳しくチェックする。<br><b>何がうれしい？</b> AIの設計図の94.5%がストレス試験で人間に敗北することが判明し、詳細な設計指針を与えることで効率的に品質を改善できるようになる。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision new" data-upvotes="36" data-stars="292" data-date="2026-12-25" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.41443" target="_blank" rel="noopener">PixRenderer: VAE-Free Streaming Generative Reference Rendering</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 36 upvotes</span> <span class="tag tag-hf">★ 292 stars</span> · 12-25 · Guian Fang · <a href="https://github.com/Enderfga/PixRenderer" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> ゲームやシミュレータの出力をリアルタイムで高画質化する従来のレンダラーは、3D VAE（変分オートエンコーダー）を使用しているため処理が遅くなり、遅延や画質の低下を引き起こしていた。<br><b>どうやった？</b> VAEを使用せずに動作するストリーミング生成レンダラーPixRendererを開発した。内部の構造を学習してそのままピクセルに変換し、時間的に融合させることで滑らかな動きを維持する。<br><b>何がうれしい？</b> 従来のモデルと同等の品質を維持しながら、単一のGPU上で2倍の速度で動作し、ピークメモリをほぼ半分に削減し、2.3倍早く応答できるようになった。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="34" data-stars="0" data-date="2026-12-25" data-github="0">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.41368" target="_blank" rel="noopener">RSI-Galaxy: Evolve, Scale and Internalize Harness for General Agents</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 34 upvotes</span> · 12-25 · Yingxin Li</p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 複雑なツールを使う環境で長期的なLLMエージェントを信頼性高く実行することは難しく、プロンプトや計画などを管理する周囲の環境の構築に大きく依存している。<br><b>どうやった？</b> RSI-Galaxyという自己改善フレームワークを提案し、エージェントのモジュールを最適化する進化ステージ、タスクを集約するスケールステージ、優れた実行履歴を教師あり微調整で統合する内部化ステージを組み合わせた。<br><b>何がうれしい？</b> タスクごとの適応により、AutomationBenchなどの複数のベンチマークで静的な手法を上回る性能を達成し、エージェント全体のタスク処理能力と効率が大きく向上した。</blockquote>
</details>
</div>

<div class="paper" data-tags="robotics new" data-upvotes="34" data-stars="20" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.37032" target="_blank" rel="noopener">Touch-AoE: Joint Tactile and Geometric Modeling of Egocentric Hand Manipulation</a></strong></p>
<p><span class="tag tag-robotics">Robotics</span> <span class="tag tag-hf">▲ 34 upvotes</span> <span class="tag tag-hf">★ 20 stars</span> · 12-24 · Yifan Yang · <a href="https://github.com/ant-research/Touch-AoE" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 人間の主観視点ビデオからロボットが学習するためには、手と物体の接触や触覚の変化を正確に捉えて指導する必要があるが、従来手法では統合的なモデリングが難しかった。<br><b>どうやった？</b> Touch-AoEという仕組みで手や接触を共通の手のメッシュ上で表現し、FeelFormerというモデルを用いて4つの連続するRGBフレームから両手の動きや触覚を同時に予測する。<br><b>何がうれしい？</b> 現実のデータを用いた評価でジョイントエラーを2.0 mm削減し、触覚の応答領域の精度を大きく向上させることで、物理的な器用なハンドの触覚予測への転用が可能になった。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision new" data-upvotes="33" data-stars="1355" data-date="2026-12-25" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.38897" target="_blank" rel="noopener">LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 33 upvotes</span> <span class="tag tag-hf">★ 1355 stars</span> · 12-25 · Yin Xie · <a href="https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2.5" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> AIがロボットやPC操作で滑らかな動画を見るには、膨大な画像データを処理する必要がある。しかし、計算量が多すぎて処理が追いつかず、回答を出している最中に新しい映像を見逃してしまう問題があった。<br><b>どうやった？</b> 動画圧縮の仕組みを使って動きが大きい重要な部分だけを抜き出すAPCを開発した。さらに、映像を見続ける親ストリームから枝分かれして返答を作るfork-and-commit方式を取り入れ、回答中も途切れず映像を見られるようにした。<br><b>何がうれしい？</b> 最大30fpsのリアルタイム処理が可能になった。画像トークン（処理の最小単位）数を2.3〜24.1倍減らしつつ高い性能を達成し、返答中の映像の遅れも25.2秒から187ミリ秒へと劇的に縮小した。</blockquote>
</details>
</div>

<div class="paper" data-tags="agent new" data-upvotes="33" data-stars="24" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.34691" target="_blank" rel="noopener">LiveGeneBench: Evaluating Autonomous AI Agents on Prospective Human Genetic Discovery and Mechanistic Translation</a></strong></p>
<p><span class="tag tag-agent">Agent</span> <span class="tag tag-hf">▲ 33 upvotes</span> <span class="tag tag-hf">★ 24 stars</span> · 12-24 · Shuqi Lu · <a href="https://github.com/ShuqiLu/LiveGeneBench" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 遺伝情報のデータから病気の原因遺伝子を見つけ出す作業は創薬などに不可欠だが、AIエージェントが本当に自力で科学的な新発見や仕組みの解明まで行えるのかを厳密に測るベンチマーク（性能評価の基準）がなかった。<br><b>どうやった？</b> 2022〜2026年の研究成果に基づく71の課題と40GBの環境を備えたLiveGeneBenchを作った。2022年以前の情報に限定した安全な隔離環境を用意し、AIにコード実行や病気データの解析を自力で行わせる仕組みにした。<br><b>何がうれしい？</b> 最先端のGPT-6.3-Astraでも、予測と仕組み解明の両方をクリアできた課題は53.8%にとどまることが判明した。最新AIでも生データからの証明や曖昧な状況での判断に課題があることが明確になった。</blockquote>
</details>
</div>

<div class="paper" data-tags="vision new" data-upvotes="31" data-stars="15" data-date="2026-12-24" data-github="1">
<p><span class="tag tag-new">NEW</span> <strong><a href="https://arxiv.org/abs/2612.38306" target="_blank" rel="noopener">WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model</a></strong></p>
<p><span class="tag tag-vision">Vision・3D</span> <span class="tag tag-hf">▲ 31 upvotes</span> <span class="tag tag-hf">★ 15 stars</span> · 12-24 · Guangyang Wu · <a href="https://github.com/WURO-AI/WorldRUA" target="_blank" rel="noopener">GitHub</a></p>
<details>
<summary>要約を読む</summary>
<blockquote><b>どんな問題？</b> 言葉で動くAIにロボットを操作させる際、実世界にはやり直しの「元に戻す」ボタンがない。そのため、実機上で失敗を繰り返しながら手探りで学習せざるを得ず、安全面や効率の悪さが大きな壁となっていた。<br><b>どうやった？</b> AI自身の中に頭の中のシミュレータとなるワールドモデル（環境の予測機構）を持たせた。次の行動に必要な場所だけを細かく再現して事前にリハーサルし、安全だと確認できた手順だけを本物のロボットで実行する仕組みにした。<br><b>何がうれしい？</b> シミュレーション評価で90.6%の成功率を記録し、作業時間を37%削減した。実機の双腕ロボットでも12回中8回の作業を人の手助けなしで成功させ、一度覚えた環境では作業速度が1.7倍に向上した。</blockquote>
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

<!-- build-id: 20261229115545 -->

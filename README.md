<!-- mirror:start — この冒頭部分はミラー独自のものです。mirror:end より後は、cursor/plugins/pstack にある本家の README をそのまま載せています。本家と同期するときは MIRROR.md に従ってください。 -->
<h1 align="center">pstack — 日本語版</h1>

<p align="center">
  <b>sa-kei728/pstack-jp</b> は、<a href="https://github.com/backnotprop/pstack">backnotprop/pstack</a> を日本語話者向けに日本語化した fork です。スキル名とコマンドは本家と同じです。<br>
  本家の更新は毎週自動で取り込みます。仕組みは<a href="./.github/sync/README.md">本家の取り込み</a>にあります。以下の「このミラー」は backnotprop/pstack を指します。<br>
  日本語版は、すぐ下の「インストール」の手順で入ります。ページ後半にある <code>/add-plugin</code> や <code>/plugin install</code> で入るのは、Cursor が公開している英語版です。
</p>

<p align="center">
  <a href="https://github.com/cursor/plugins/tree/main/pstack">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="mirror-assets/header-dark.svg">
      <img src="mirror-assets/header-light.svg" width="100%" alt="cursor/plugins/pstack は、このミラー backnotprop/pstack と常に同期されています。npx skills add backnotprop/pstack で、Claude Code、Codex、Pi、Cursor、OpenCode、Antigravity、Hermes Agent などのエージェントにインストールできます。">
    </picture>
  </a>
</p>

<p align="center">
  Poteto による cursor/plugins/pstack の<b>ミラー</b>です。単体で使えるように、本家と同期し続けています。スポンサーは Plannotator です。
</p>

<p align="center">
  <a href="https://github.com/backnotprop/plannotator"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="mirror-assets/sponsor-plannotator-dark.svg">
    <img src="mirror-assets/sponsor-plannotator-light.svg" width="48%" alt="スポンサー: Plannotator">
  </picture></a>
  <a href="https://plannotator.ai/inbox/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="mirror-assets/sponsor-inbox-dark.svg">
    <img src="mirror-assets/sponsor-inbox-light.svg" width="48%" alt="Plannotator Inbox を今すぐ試す">
  </picture></a>
</p>

<p align="center">
  Poteto の Bro スキルは、backnotprop が作ったものです: <a href="https://github.com/backnotprop/bro">backnotprop/bro</a>
</p>

## インストール

pstack は、標準的な [Agent Skills](https://agentskills.io)(`skills/<name>/SKILL.md`)を集めたフォルダーです。[Cursor](https://github.com/cursor/plugins/tree/main/pstack) は必要ありません。[`skills` CLI](https://skills.sh) を使うと、Claude Code、Codex、Pi、Cursor、OpenCode、Antigravity、Hermes Agent などのエージェントにインストールできます。

```bash
npx skills add sa-kei728/pstack-jp
```

CLI には、すべてのスキルが検索できる一覧で表示されます。使いたいスキルを選び、続けてエージェントを選びます。

Antigravity では、pstack をプラグインとしてインストールすることもできます。その場合、スキルは `/pstack:<name>` と入力して使います。

```bash
agy plugin install https://github.com/sa-kei728/pstack-jp
```

[Antigravity アダプター](./docs/harness/antigravity.md)は、pstack で使われている Cursor の名前を、Antigravity のツール、モデル、パスに対応付けます。

Hermes Agent では、スキルを1つずつインストールすることもできます。

```bash
hermes skills install sa-kei728/pstack-jp/<name>
```

[Hermes アダプター](./docs/harness/hermes.md)は、pstack で使われている Cursor の名前を、Hermes のツール、モデル、パスに対応付けます。

## スキル

Cursor によるオリジナルの README は、[このページの下のほう](#pstack)にあります。

次のスキルはほかの pstack スキルを呼び出さないので、それぞれ単体で動きます。

`unslop`, `bro`, `how`, `why`, `tdd`, `typescript-best-practices`, `arena`, `swarm`, `interrogate`, `reflect`, `show-me-your-work`, `figure-it-out`, `automate-me`, `correct`, `benchmark-checklist`, `in-your-own-words`, `sharpen`, `reframe`, `statechart`

ほかのスキルを呼び出すスキルもあります。次のものは一緒にインストールしてください。

| スキル | 一緒にインストールするもの |
|---|---|
| `teach` | `how`, `why` |
| `technical-writing` | `unslop` |
| `architect` | `arena` |
| `blast-radius` | `arena`, `how`, `why`, `unslop` |
| `create-verification-skill` | `maintain-verification-skill` |
| `create-formal-verification-skill` | `maintain-formal-verification-skill`, `statechart` |
| `no-prose` | `poteto-mode`, `principle-encode-lessons-in-structure` |
| `ketchup` | `bro` |
| `ketchup-video` | `ketchup`, `bro` |
| `poteto-mode` | すべての `principle-*` スキルと、そのほかのスキルの大半 |
| `poteto-help` | 使い方を相談したいスキル |

subagent を起動するスキルは、各 subagent の effort を選ぶために `poteto-mode` の Subagents セクションを参照します。`poteto-mode` がない場合は、デフォルトの effort を使います。

## このミラーでの変更点

多くのスキルは Cursor 専用でした。それらを、どのハーネスでも動くように書き直しています。

ほとんどの pstack スキルには、ユーザーが呼び出さない限り実行されないようにする `disable-model-invocation: true` という印が付いていますが、Codex はこれを無視します。そこで、この印が付いた各スキルには、同じことを Codex に伝える `agents/openai.yaml` も用意しています。スキルは Codex の起動時プロンプトに含まれず、`$skill` での実行は引き続き可能です。([#26](https://github.com/backnotprop/pstack/issues/26))

このミラーには、本家にまだ入っていないコミュニティによる修正も3つ含まれています。

- `no-comments` は、外部のルール(依存ライブラリ、プラットフォーム、プロトコル)についてのコメントで、そのルールを確認できないものは、削除せずに残してレビュー対象の印を付けます。レビューが却下されても、実行全体が止まることはなくなりました。([#14](https://github.com/backnotprop/pstack/issues/14))
- `watch-pr` は、fork からの pull request を監視中のスタックに追加しなくなりました。これにより、fork のレビューコメントがエージェントのコンテキストに入りません。また、レビューのパス、投稿者、コメント本文を表示する前に、制御文字を取り除きます。パッチの出典は [cursor/plugins#1194](https://github.com/cursor/plugins/pull/1194) です。([cursor/plugins#1193](https://github.com/cursor/plugins/issues/1193))
- モデル名がどのハーネスでも機能します。`setup-pstack` は、使用中の subagent ツールが受け付ける形式で各モデルを書き込みます。たとえば Claude Code では `opus high` です。Claude Code は `claude-opus-5-5-high-fast` のような Cursor のスラッグを受け付けません。`poteto-agent` は Cursor のモデルを指定しなくなったので、モデルを指定せずに起動すると親エージェントのモデルで動きます。([#32](https://github.com/backnotprop/pstack/pull/32), [#33](https://github.com/backnotprop/pstack/pull/33))
<!-- mirror:end -->

---

# pstack

[Pstack のブログ記事を読む](https://x.com/poteto/article/2094457600259842065?lang=en)

[poteto](https://x.com/poteto) です。社長でも CEO でもありませんが、Meta、Netflix、Cursor で何百万行ものコードに携わってきました。React のコアチームの一員として、React Compiler の開発と保守にも関わっています。

AI は slop(AIが量産する低品質なコードや文章)を書きすぎる、という感覚が広がっています。私も同感です。slop 職人20人のチームのようなリリースはしたくありません。品質の伴わないスループットは、私が目指すものではありません。速く進みたいなら、まず深く掘り下げることです。

**pstack は、それに対する私の答えです。** ここにあるのは、私が Cursor で高品質なコードをリリースするために毎日使っているスキルそのものです。これを使うと、Cursor が本物のエンジニアリングチームになります。目的はコードの行数を最大化することではなく、むしろその逆です。pstack は、より少なく、より高品質なコードを書く助けになります。

**pstack があれば、恐れずに並列化できます。** 1つのエージェントと深く取り組み、検証可能な良いコードを書くと信頼できるようになれば、自信を持って本当の並列化ができます。`poteto-mode` で複数のエージェントを立ち上げ、厳密なエンジニアリングの原則を作業に適用してくれると信頼してください。

**Cursor なら、すべてのいいとこ取りができます。** どのフロンティアモデルにも、長所と短所があります。pstack はどのモデルとでも使えます。実際、私のスキルの多くは、各モデル固有の強みを生かすために複数モデルのワークフローを使っています。

fork して、改良して、自分のものにしてください。PR を歓迎します!

## インストール方法

```bash
/add-plugin pstack
```

Claude Code の場合:

```bash
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

Claude Code は、サードパーティーのマーケットプレイスの自動更新をオフにしているため、pstack はインストールした時点のバージョンのままになります。オンにするには、`/plugin` を実行して **marketplaces** タブを開き、`cursor-plugins` を選択して **enable auto-update** を選びます。手動で1回だけ更新するには、`claude plugin update pstack@cursor-plugins` を実行します。

Claude Code はプラグインのコマンドとエージェントに接頭辞を付けるので、`/poteto-mode` は `/pstack:poteto-mode` になります。そのほかの Cursor の名前の対応は、すべて [Claude Code アダプター](./docs/harness/claude-code.md)にあります。Claude Code では、`/pstack:setup-pstack` がモデルの選択内容を `~/.claude/rules/pstack-models.md` に書き込みます。また、Bugbot や Automations など Cursor 専用の機能が必要なステップは、1行の注記を残してスキップされます。

Claude Code がインストールするのは、リポジトリルートの [`harness/pstack/`](https://github.com/cursor/plugins/tree/main/harness/pstack) にある、生成された pstack のコピーです。この README とガイドも含まれます。pstack を変更したら、リポジトリルートで `node scripts/generate-pstack-harness-trees.mjs` を実行し、結果をコミットしてください。生成されたコピーが古い間は、CI が失敗します。

## はじめに

手順は2つです。

1. [`/setup-pstack`](./skills/setup-pstack/SKILL.md) を実行し、推論の予算を選んで、使いたいモデルを決めます。
2. 厳密さが必要な作業をするときは、いつでも [`/poteto-mode`](./skills/poteto-mode/SKILL.md) を使います。

初めての方は、[pstack ガイド](./docs/guide/README.md)をご覧ください。セットアップとプロンプトの書き方から、検証、夜通しの実行まで、最初の実タスクを順を追って案内します。行き詰まったときや、どのスキルが合うか分からないときは、[`/poteto-help`](./skills/poteto-help/SKILL.md) に聞いてください。

これだけです。ほかのスキルは状況に応じて使うもので、必要になれば poteto-mode が代わりに使います。初期設定では、コードを任される subagent(feature、refactoring、bug fix、perf、hillclimb)、文章、判断は opus 5.5 の xhigh が担当し、xhigh を超えて動くロールはありません。レビューパネル以外で fable 5.2 が動くのは、ユーザーが名前を挙げて指定したときか、同じ指示書で opus 5.5 が2回失敗した後だけです。デフォルトのパネルは fable 5.2 / opus 5.5 / gemini 4 neon です。どれも [`/setup-pstack`](./skills/setup-pstack/SKILL.md) で変更できます。

## 使い方

タスクの最初に [`/poteto-mode`](./skills/poteto-mode/SKILL.md) を使います。依頼を読み取り、用意された playbook の中から選んで、各ステップの必要に応じてほかのスキルを実行します。

タスクを入力する前に `/` メニューから `/poteto-mode` を選ぶと、Cursor がスキルをメッセージに添付します。

### とにかく [`/poteto-mode`](./skills/poteto-mode/SKILL.md) を使う

このスキルが一番の近道です。エージェントに厳密なエンジニアリング作業をさせたいときは、いつもこれを使っています。22個の playbook が付属しています。

```
/poteto-mode このPRには、アイドル中でも750msごとにスクロール位置がずれる、分かりにくいバグがある。
まず再現して、それから修正して検証して。
```

```
/poteto-mode もう寝るね。CIが不安定で落ちてもスタックをマージまで持っていって。朝までに全部
マージしておいてほしい。
```

<details>
<summary>22個の playbook</summary>

| playbook | 用途 |
|---|---|
| [investigation](./skills/poteto-mode/playbooks/investigation.md) | 読み取りだけで答える質問。X はどう動くのか、Y はなぜこう作られたのか、それは確かなのか。 |
| [bug fix](./skills/poteto-mode/playbooks/bug-fix.md) | 不具合を再現し、根本原因を突き止め、実行時の証拠に基づいて修正します。 |
| [perf](./skills/poteto-mode/playbooks/perf-issue.md) | 計測された遅さをトレースし、ベースラインと比べて改善します。 |
| [hillclimb](./skills/poteto-mode/playbooks/hillclimb.md) | 1つの指標を、目標に向けて継続的かつ科学的に改善します。変更前後の計測を伴う仮説検証を繰り返し、採用した改善ごとに1コミットを作ります。 |
| [runtime forensics](./skills/poteto-mode/playbooks/runtime-forensics.md) | 今起きている症状(リーク、アイドル時の CPU 空回り、表示の乱れなど)を、計測用コードの出力から診断します。 |
| [trace forensics](./skills/poteto-mode/playbooks/trace-forensics.md) | 取得済みのプロファイリング成果物(cpuprofile、trace、spindump、ヒープスナップショット)を診断します。 |
| [feature](./skills/poteto-mode/playbooks/feature.md) | 新しい動作の追加や動作の変更を、名前を付けたデータの形から組み立てます。 |
| [refactoring](./skills/poteto-mode/playbooks/refactoring.md) | 動作を保ったまま、構造や形を変更します。 |
| [prototype](./skills/poteto-mode/playbooks/prototype.md) | 設計や動作についての判断を低コストで下すため、または試せば分かる分岐を実際に観察して決着させるための、使い捨ての試作です。 |
| [visual parity](./skills/poteto-mode/playbooks/visual-parity.md) | 2つの実装の UI を、ピクセル単位で一致させます。 |
| [authoring a skill](./skills/poteto-mode/playbooks/authoring-a-skill.md) | SKILL.md を書く、または編集します。 |
| [eval](./skills/poteto-mode/playbooks/eval.md) | スキルやプロンプトの変更がエージェントの動作にどう影響するかを、ブラインドでテストします。 |
| [babysit](./skills/poteto-mode/playbooks/babysit.md) | PR やスタックを、マージできる状態まで持っていきます。コンフリクト、レビュースレッド、CI に対応します。 |
| [shipping](./skills/poteto-mode/playbooks/shipping.md) | CI が通ったスタックを独立に検証し、検証済みで連続している範囲を下から順にマージします。デフォルトでは GitHub を、利用できる場合は Origin を使います。 |
| [autonomous run](./skills/poteto-mode/playbooks/autonomous-run.md) | 長いタスクを、止まらずに完了まで進めます。 |
| [autopilot-full](./skills/poteto-mode/playbooks/autopilot-full.md) | 独立した複数の PR を、PR ごとに1人の担当を置いてマージまで進めます。コードが完成した各 head を swarm が検証し、その後パッチに変更が入るたびに改めて確認します。 |
| [autopilot-stack](./skills/poteto-mode/playbooks/autopilot-stack.md) | autopilot-full からマージを除いたものです。オペレーターがレビューしてマージできるように、PR を作成して検証します。PR を積み重ねるのは、土台となる PR がある場合だけです。 |
| [session pickup](./skills/poteto-mode/playbooks/session-pickup.md) | 前のエージェントが進めていた作業を再開する、または引き継ぎます。 |
| [pause safely](./skills/poteto-mode/playbooks/pause-safely.md) | 進行中の作業を、後で再開できるようにきれいに中断します。 |
| [multi-phase plan](./skills/poteto-mode/playbooks/multi-phase-plan.md) | 複数のフェーズや、積み重ねた PR にまたがる作業です。 |
| [worktree cleanup](./skills/poteto-mode/playbooks/worktree-cleanup.md) | マージ済みまたは放置された worktree と古い iOS シミュレーターを、安全確認をしたうえで削除し、ディスク容量を取り戻します。 |
| [opening a pr](./skills/poteto-mode/playbooks/opening-a-pr.md) | 順序立てた小さなコミットから、Conventional Commits 形式のタイトルとブリーフィング形式の本文を付けて、レビュー可能な PR を作成します。ほかのすべての playbook の最後に呼び出されます。 |

</details>



呼び出されると、次のように動きます。

1. タスクに合う [playbook](./skills/poteto-mode/playbooks/) を選び、そのステップを原文のままコピーして先頭に並べた todo リストを開きます。
2. ステップの実行に合わせて、ほかのスキルに振り分けます。
3. 利用者とメンテナーに向けて、slop を取り除いた返答を書きます。

すべてのルールと playbook は [`skills/poteto-mode/SKILL.md`](./skills/poteto-mode/SKILL.md) にあります。

ターンをまたいで [`/poteto-mode`](./skills/poteto-mode/SKILL.md) を有効にしておくには、`/` メニューから選び、Enter の代わりに Option+Enter(Mac)または Alt+Enter(Windows)を押します。すると[カスタムモード](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)になります。Cursor では Agents Window と CLI でこの機能を使えます。モードを終了するまで、毎ターンコンテキストに残ります。Enter だけを押した場合は、1つのメッセージにだけ添付されます。

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) は、Cursor の `/loop` コマンドと非常に相性が良いです。厳密さを犠牲にせずに、Cursor を何時間も働かせることができます。

## スキル一覧

これらのほとんどは、ステップで必要になったときに [`/poteto-mode`](./skills/poteto-mode/SKILL.md) が代わりに実行します(`why`、`architect`、`arena`、`swarm`、`interrogate`、`unslop`、`no-comments`、`technical-writing`、`tdd`、および各原則)。下の表は、直接使いたいときのためのものです。

```
/how 実行のキャンセルはどういう仕組み? キャンセル対象の実行を1件ずつ調べるところでN+1になっていない?
```

```
/interrogate このPRをレビューして。
```

<details>
<summary>すべてのスキル</summary>

| スキル | 使う場面 |
|---|---|
| [`/poteto-mode`](./skills/poteto-mode/SKILL.md) | ちょっとした作業を除く、あらゆるタスクの標準の入り口です。 |
| [`/poteto-help`](./skills/poteto-help/SKILL.md) | pstack が初めてのとき、またはどのスキル、playbook、原則が合うか分からないとき。何をしようとしているかを把握し、その部分に答えて、入力するプロンプトを渡します。`/poteto-help` と入力したときだけ実行されます。 |
| [`/in-your-own-words`](./skills/in-your-own-words/SKILL.md) | 作業を始める前に、目標と問題をエージェント自身の言葉で説明し直してほしいとき。`/in-your-own-words` と入力したときだけ実行されます。 |
| [`/sharpen`](./skills/sharpen/SKILL.md) | プロンプトを送る前に、長くするのではなく深くしたいとき。一流のプロなら頼まれなくても行うこと、出発点にする素材、使う手法とツール、結果が正しいことを確かめる外部のチェックを加えます。書き直したプロンプトを返します。そのプロンプトは、実験で決着がつく選択はエージェントに試作させ、プロダクトや好みに関わる選択はユーザーに残します。タスク自体は実行しません。`/sharpen` と入力したときだけ実行されます。 |
| [`/reframe`](./skills/reframe/SKILL.md) | 作っているものの呼び名が分からず、エージェントにはっきり頼めないとき。ユーザーのファイルと言葉から出発します。複数の問題に当てはまりうる場合は、考えられる2〜3個を、それぞれを見分ける手がかりとともに挙げ、最も可能性の高いものを選びます。次に、専門用語を8〜12個、作るものがどれだけ変わるかの順に示します。各用語は、説明のどの部分を指すのかと、リンクを確認済みの実在のプロジェクトに結び付けます。同じ問題を別の名前で解決してきた隣接分野2〜3個からも用語を借り、それぞれのたとえがどこで成り立たなくなるかを述べ、最後に新しい言葉で説明を書き直します。`/reframe` と入力したときだけ実行されます。 |
| [`/how`](./skills/how/SKILL.md) | サブシステムの仕組みを順を追って説明してほしいとき。 |
| [`/why`](./skills/why/SKILL.md) | なぜこのように作られたのかを知りたいとき。コードからではなく、記録から答えます。導入時とその後の各変更のコミットや PR での議論を調べ、その履歴が乏しければほかの情報源も使います。作者が書いたことを引用し、自分の推測にはその旨を明記し、記録からは答えられないことも伝えます。 |
| [`/recall`](./skills/recall/SKILL.md) | 作業を始める、または再開するときに、あるトピックについての最近のコンテキストを、自分のチャット履歴と共有の記録から組み立て直してほしいとき。現状を簡潔にまとめて返します。 |
| [`/ketchup`](./skills/ketchup/SKILL.md) | 自分の最後のメッセージ以降にこのチャットで何が変わったかを、平易な言葉と小さな図で知りたいとき。ユーザーの対応を待っている項目はすべて挙げ、返答が長くなっても、その返答だけで判断できるようにします。 |
| [`/ketchup-video`](./skills/ketchup-video/SKILL.md) | `/ketchup` のまとめを、字幕付きスライドの短い動画で見たいとき。ユーザーの判断を待っている事項は、動画の下にテキストで載せます。 |
| [`/blast-radius`](./skills/blast-radius/SKILL.md) | 小さく見える変更が、ほかに何を壊しうるかを知りたいとき。安全だと言える根拠となる1つの事実を、主張するだけでなく、コードを実行して証明します。 |
| [`/architect`](./skills/architect/SKILL.md) | 関数の境界をまたぐコードを書く前に、呼び出し側の使い方、型、モジュールの形を先に決めておきたいとき。 |
| [`/arena`](./skills/arena/SKILL.md) | 同じことを N 個並列で試し、それぞれの一番良い部分を取り入れたいとき。 |
| [`/swarm`](./skills/swarm/SKILL.md) | N 個のワーカーを並列に動かして、異なる部分を分担させるか競わせ、最後に1つの集約レポートを得たいとき。 |
| [`/interrogate`](./skills/interrogate/SKILL.md) | diff があり、さまざまなモデルにそれを壊そうとさせ、実行して証明された指摘だけを残したいとき。 |
| [`/automate-me`](./skills/automate-me/SKILL.md) | 実際の自分の働き方をもとに下書きした、自分専用の `-mode` スキルが欲しいとき。 |
| [`/make-bot-ui`](./skills/make-bot-ui/SKILL.md) | ボタンを押すと webhook 経由で Grok Bot が起動するページやダッシュボードが欲しいとき。送信者キーの受け渡しと Tailscale にも対応します。 |
| [`/setup-pstack`](./skills/setup-pstack/SKILL.md) | pstack がロールごとに使うモデルを選びたいとき。利用できるモデルを検出し、設定ルールを書き込みます。 |
| [`/reflect`](./skills/reflect/SKILL.md) | 長いタスクが完了し、そのやり方をスキルの編集として残したいとき。 |
| [`/correct`](./skills/correct/SKILL.md) | エージェントの同じ間違いを何度も直しているとき。履歴から間違いの種類を掘り起こし、それぞれを有効な中で最も高いレベルで修正します(アーキテクチャ、次に型・lint・CI、その次にテスト、最後にドキュメント)。各ルールと、それを強制する仕組みを対応させた表も維持します。 |
| [`/no-prose`](./skills/no-prose/SKILL.md) | エージェント向け markdown の肥大化を解消したいとき。ドキュメント、ルール、スキルを棚卸しし、強制できる主張はコード、型、lint、テストに置き換え、役に立っていない文章を削除します。残った文章も、ブラインドのアブレーションで効果を示せなければ取り除きます。 |
| [`/teach`](./skills/teach/SKILL.md) | 変更やサブシステムを、要約してもらうだけでなく本当に理解したいとき。how と why を実行し、図を1つずつ積み重ねながら、1つの平易な説明にまとめます。 |
| [`/tdd`](./skills/tdd/SKILL.md) | バグを修正していて、手軽にローカルでテストできるとき。先に失敗するテストを書き、それから修正します。 |
| [`/benchmark-checklist`](./skills/benchmark-checklist/SKILL.md) | ベンチマークを実行した、または高速化や性能低下を計測したとき。報告したり、それに基づいて行動したりする前に、数値を吟味します(制限要因、チューニング、エラー、繰り返し実行、エンドツーエンドでの意味)。 |
| [`/no-comments`](./skills/no-comments/SKILL.md) | レビュー前にコメントを取り除きたいとき。Comment Sicko を起動し、受け入れた指摘を修正し、制約だと主張するコメントには、それをコードなどに組み込む方法を提案します。 |
| [`/typescript-best-practices`](./skills/typescript-best-practices/SKILL.md) | TypeScript を読む、または編集するとき。type-system-discipline の原則を具体的な構文に落とし込みます。 |
| [`/figure-it-out`](./skills/figure-it-out/SKILL.md) | 付属の playbook がどれも合わないとき。そのタスクのために、厳密で監査可能な playbook を設計します。 |
| [`/show-me-your-work`](./skills/show-me-your-work/SKILL.md) | 後から確認できる判断ログが欲しいとき。コミットできる TSV に判断を記録します。 |
| [`/create-verification-skill`](./skills/create-verification-skill/SKILL.md) | アプリの動作を証明するスクリプト化された手段が、プロジェクトにないとき。言語やプラットフォームを問わず、機能マップ付きのプロジェクト専用検証スキルを生成します。 |
| [`/maintain-verification-skill`](./skills/maintain-verification-skill/SKILL.md) | 検証スキルの機能マップが、アプリの実態とずれてきたとき。ソースの一斉調査と1回の実機確認を行い、証明された修正だけを最大1つの PR にまとめます。 |
| [`/create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md) | 競合状態、リトライ、状態機械、パーサー、unsafe なコードが壊れるケースに、テストでは到達できないとき。適したツールで1つの性質を検証し、変更のたびに再確認するプロジェクト専用スキルを生成します。 |
| [`/maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md) | 形式検証の対象コードが、前回の確認以降に変わったとき。モデル、ハーネス、性質をコードに合わせて更新し、再実行して、それぞれの失敗が検証側のずれなのかコードのバグなのかを示します。 |
| [`/statechart`](./skills/statechart/SKILL.md) | 動作や証明に責任を持つ人が、仕様書を読むのではなく、目で見て確認する必要があるとき。TLA+ のモデルや Lean 4 の証明を検査し、mermaid で図にして、ルール違反や未証明の箇所それぞれに印を付け、そこに至る最短経路を示します。 |
| [`/unslop`](./skills/unslop/SKILL.md) | 文章を整えているとき。AI らしい書き癖を取り除きます。 |
| [`/bro`](./skills/bro/SKILL.md) | 直前のメッセージを、専門用語なしの普通の言葉で言い直してほしいとき。 |
| [`/technical-writing`](./skills/technical-writing/SKILL.md) | ドキュメント、RFC、README、PR の説明、コミットメッセージに、階層化された文書標準(Diátaxis + Google developer style + STE + Global English)を適用したいとき。 |

</details>



### 使用例

たいていは、タスクの最初に [`/poteto-mode`](./skills/poteto-mode/SKILL.md) と入力し、playbook への振り分けを任せています。ほかのスキルは、ステップで必要になったときに動きます。直接使うものもいくつかあります。


<details>
<summary>すべての使用例</summary>

```
bug fix:           /poteto-mode このPRには、アイドル中でも750msごとにスクロール位置がずれる、
                   分かりにくいバグがある。まず再現して、それから修正して検証して。
perf:              /poteto-mode 仮想化しているのに、大きなリストの読み込みに1〜2秒かかる。
                   CPUトレースを取って、理由を教えて。
feature:           /poteto-mode 小さな機能をフィーチャーフラグ付きで作って。本当に動くことを検証して。
prototype:         /poteto-mode 比較できるように、markdownレンダラーのプロトタイプを2つ作って。
                   それぞれにエージェントを1つ起動して。
multi-phase:       /poteto-mode これらのスキルをプラグインとしてオープンソース化して。内部情報は
                   一切漏らさず、一時ディレクトリで作業し、まず依存関係のグラフを見せて。
overnight run:     /poteto-mode もう寝るね。CIが不安定で落ちてもスタックをマージまで持っていって。
                   朝までに全部マージしておいてほしい。
babysit:           /poteto-mode PR 123を確認して。残っている対応はある?
visual parity:     /poteto-mode このフラグがオンのとき、行の間隔が広すぎる。2枚目の画像が正しい。
                   再現して、一致するまで直して。
figure it out:     /poteto-mode しばらく席を外すね。動作を同一に保ったまま、すべての呼び出し元を
                   同期ストアから新しい非同期ストアに移行して。戻ったときに、正しく行われたと
                   信頼できるようにしてほしい。
how:               /how 実行のキャンセルはどういう仕組み? キャンセル対象の実行を1件ずつ調べる
                   ところでN+1になっていない?
why:               /why このフィーチャーフラグがまだオンになっていないのはなぜ?
architect:         この計測を、誤検知がなくシグナルの質が高いものとして設計して。まずこれを
                   /architect して。
arena:             /arena 私のプロンプトをそのままarenaにかけて。各案とあなたの案を比べたい。
swarm:             /swarm packages/ 以下の全パッケージを、それぞれのcheck.shで確認して。
                   パッケージごとにワーカー1つ。レポートは1つ。
interrogate:       /interrogate このPRをレビューして。
tdd:               /tdd 実装して
unslop:            新しい変更をunslopして、引き締めてくれる?
reflect:           /reflect 時間がかかりすぎた。次の実行で繰り返さないように、学んだことを
                   残して。
correct:           /correct
no-prose:          /no-prose
show-me-your-work: /show-me-your-work 戻ったときに確認できるように、判断ログを残して。
automate-me:       /automate-me
help:              /poteto-help このブランチをレビューするには、どのスキルを使えばいい?
```

</details>

## subagent の `poteto-agent` と Comment Sicko

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) は、それを受け取ったチャットの中で動きます。playbook、todo リスト、すべての subagent の起動は、そのチャットが受け持ちます。

pstack には、実行中に起動して作業を任せる subagent のラッパーとして、[`subagent_type: "poteto-agent"`](./agents/poteto-agent.md) も付属しています。これは作業を始める前に、本文中の原則の索引を含めて `poteto-mode` を全文読みます。代わりに `generalPurpose` を使うと、この読み込みが省かれ、方針からずれていきます。playbook そのものを実行するために `poteto-agent` を起動しないでください。

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) と [`subagent_type: "poteto-agent"`](./agents/poteto-agent.md) は、同じラッパーを経由します。

pstack には、読み取り専用のコメントレビュアーである [Comment Sicko](./agents/comment-sicko.md) も付属しており、`subagent_type: "comment-sicko"` として使えます。通常は直接ではなく、[`/no-comments`](./skills/no-comments/SKILL.md) を通じて呼び出してください。

## 原則

1つにつき1つの原則を扱う、24個の短いスキルです。`poteto-mode` は本文中にその索引を持ち、タスクの開始時に読みます。個別のファイルがあるのは、ほかのスキルが原則を名前で参照できるようにするためと、索引から各原則のルール全文を参照できるようにするためです。

<details>
<summary>24個の原則すべて</summary>

| 原則 | 分類 | ルール |
|---|---|---|
| [laziness-protocol](./skills/principle-laziness-protocol/SKILL.md) | コア | 削除と、問題を解決する最小の変更を優先します。 |
| [foundational-thinking](./skills/principle-foundational-thinking/SKILL.md) | コア | ロジックを書く前に適用します。中核となる型とデータ構造を選ぶとき、土台作りと機能開発の順序を決めるとき、並行して動く主体が何を共有するかを問うときが対象です。データ構造を正しく決めれば、その先のコードは自明になります。 |
| [redesign-from-first-principles](./skills/principle-redesign-from-first-principles/SKILL.md) | コア | 要件を後付けするのではなく、初日から基本の前提だったかのように設計し直します。 |
| [attack-the-premise](./skills/principle-attack-the-premise/SKILL.md) | コア | 同じ前提に立つ2つ以上の修正が、同じ関門で失敗したときに適用します。その前提に立つ修正をさらに書く前に、前提を書き出して直接テストします。 |
| [subtract-before-you-add](./skills/principle-subtract-before-you-add/SKILL.md) | コア | まず不要なもの、冗長なバリデーター、スタブへの参照を取り除き、それから単純になった土台の上に作ります。 |
| [minimize-reader-load](./skills/principle-minimize-reader-load/SKILL.md) | コア | 疑問から答えまでの層の数と、読み手が頭の中で抱える隠れた状態を数えます。呼び出し元が1つだけのラッパーはなくし、変更可能な状態のスコープを縮めます。 |
| [outcome-oriented-execution](./skills/principle-outcome-oriented-execution/SKILL.md) | コア | フェーズの境界が明確な、計画的な書き直しや移行で適用します。目標のアーキテクチャに向けて収束させ、使い捨ての互換コードで途中の状態を滑らかに保とうとしません。 |
| [experience-first](./skills/principle-experience-first/SKILL.md) | コア | 実装の都合よりもユーザーの喜びを選びます。粗い機能を多く出すより、磨き上げた機能を少なくリリースします。 |
| [exhaust-the-design-space](./skills/principle-exhaust-the-design-space/SKILL.md) | コア | 1つに決める前に、競合するプロトタイプを2〜3個作り、並べて比較します。 |
| [build-the-lever](./skills/principle-build-the-lever/SKILL.md) | コア | 大量の作業に限らず、ちょっとした作業を除くあらゆる作業(編集、移行、分析、チェック)に適用します。手作業で行う代わりに、それを実行または証明するツール(codemod、スクリプト、ジェネレーター、または subagent が従うスキル)を作ります。そのツールが、レビュアーが再実行できる成果物になります。 |
| [model-the-domain](./skills/principle-model-the-domain/SKILL.md) | アーキテクチャ | ドメインを、散らばった条件分岐ではなく構造で表現します。 |
| [boundary-discipline](./skills/principle-boundary-discipline/SKILL.md) | アーキテクチャ | ガードをシステムの境界(CLI、設定、ネットワーク、外部 API)に集中させます。内部の型は信頼し、ビジネスロジックは純粋関数に置きます。 |
| [type-system-discipline](./skills/principle-type-system-discipline/SKILL.md) | アーキテクチャ | 不正な状態を表現できないようにし、意味を持つプリミティブにはブランド型を付け、外部データは境界でパースし、バリアントを網羅し、信頼できる唯一のスキーマから型を導出します。 |
| [make-operations-idempotent](./skills/principle-make-operations-idempotent/SKILL.md) | アーキテクチャ | 以前の実行が途中で終わっていても、同じ最終状態に収束するようにします。 |
| [migrate-callers-then-delete-legacy-apis](./skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | アーキテクチャ | 互換レイヤーを残すのではなく、呼び出し元の移行と古い API の削除を同じ一連の作業で行います。 |
| [separate-before-serializing-shared-state](./skills/principle-separate-before-serializing-shared-state/SKILL.md) | アーキテクチャ | まず共有そのものをなくします。構造的に直列化するのは、書き込み手を1つに共有することが本当の不変条件である場合だけです。 |
| [prove-it-works](./skills/principle-prove-it-works/SKILL.md) | 検証 | タスクを終えた後、完了を宣言する前に適用します。代わりの指標、自己申告、「コンパイルが通る」ではなく、本物の成果物に対して検証します(機能を実行する、実際の値を読む、diff を調べる)。 |
| [fix-root-causes](./skills/principle-fix-root-causes/SKILL.md) | 検証 | 各症状を、システムが最初におかしくなった場所までさかのぼり、そこで修正します。ガードが修正と言えるのは、それが扱う状態が正当なものである場合だけです。 |
| [sequence-verifiable-units](./skills/principle-sequence-verifiable-units/SKILL.md) | 検証 | 複数ステップの作業(一斉変更、移行、似た編集の繰り返し)と、コミットや PR の積み重ね方に適用します。作業を、それぞれ検証可能な状態で終わる小さな単位に分け、次に進む前に1つずつ確認し、順番に見ていくだけでレビュアーに正しさが伝わるように届ける順序を決めます。 |
| [test-behavior-not-implementation](./skills/principle-test-behavior-not-implementation/SKILL.md) | 検証 | テストを書く、変更する、または残すときに適用します。コードの利用者が観察できることをアサートし、その動作が壊れたらテストが失敗し、内部だけが変わったときは通り続けるようにします。 |
| [explain-the-number](./skills/principle-explain-the-number/SKILL.md) | 検証 | 計測した数値(高速化、性能低下、スループット、レイテンシ、eval の結果)を信頼、報告、または行動の根拠にする前に適用します。何がその数値を制限しているかを突き止め、想定した処理とは別のものを計測していた可能性を排除します。 |
| [guard-the-context-window](./skills/principle-guard-the-context-window/SKILL.md) | 委任 | 大量のデータは subagent に回します。メインスレッドには生のデータではなく要約を残します。 |
| [never-block-on-the-human](./skills/principle-never-block-on-the-human/SKILL.md) | 委任 | 作業を進めて結果を示し、軌道修正は後からユーザーにしてもらいます。確認を求めるのは、取り消せない操作だけにします。 |
| [encode-lessons-in-structure](./skills/principle-encode-lessons-in-structure/SKILL.md) | メタ | 文章を増やす代わりに、ルールを lint、メタデータのフラグ、実行時チェック、またはスクリプトとして組み込みます。 |

</details>

## ここに含まれていないもの

`poteto-mode` が参照しているものの、同梱していないものがいくつかあります。

- `/deslop` と `deslop` スキルは、`cursor-team-kit` プラグインに含まれています。
- `control-cli`(CLI と TUI 用)と `control-ui`(ブラウザー、Electron、Web 用)も、`cursor-team-kit` に含まれています。
- `/create-skill` は Cursor の組み込み機能です。Cursor には、PR を監視する組み込みの `/autopilot` もあります。`poteto-mode` の中では、PR の状況に関する依頼は、代わりに [babysit playbook](./skills/poteto-mode/playbooks/babysit.md) に回されます。

すべてを揃えたい場合は、pstack と一緒に `cursor-team-kit` をインストールしてください。

## 計画用のスキルがないのはなぜ?

Cursor にはすでに優れた Plan Mode があり、pstack とも相性が抜群です。ただ、個人的には計画というものを信じていません。最良の仕様はコードです。計画を立てたい場合は [`/poteto-mode`](./skills/poteto-mode/SKILL.md) で対応できますが、デフォルトではありません。

## 自分のものにする

`poteto-mode` は私のスタイルです。そっくりそのままが合うとは限りません。

[`/automate-me`](./skills/automate-me/SKILL.md) と入力してください。最近の transcript を掘り起こし、実際の働き方をもとに `<your-name>-mode` スキルを下書きします。このスキルは内部で pstack を経由します。pstack を土台として残したまま、`poteto-mode` と並ぶ自分専用の振り分けスキルが手に入ります。

モデルも設定できます。[`/setup-pstack`](./skills/setup-pstack/SKILL.md) と入力してください。利用できるモデルを検出し、各ロール(コード、判断、レビューパネル)をモデルに対応付ける、常に適用される小さなルールを書き込みます。すべてのスキルがこのルールを読み、ルールがなければ妥当なデフォルトを使うので、変えたいところだけを上書きできます。

デフォルトが変わっても、変更前に書き込まれたルールは、`/setup-pstack` をもう一度実行するまで古いデフォルトに固定されたままです。再実行すると、認識できる古いデフォルトは置き換えられ、モデルがデフォルトと異なるそのほかのロールは維持されます。認識されない固定を外すには、先にそのロールの行またはファイルを削除してください。

## オートメーション

pstack には、初期状態では動作しない [benny オートメーションパック](./automations/benny/)も付属しています。benny は Slack に寄せられた不具合報告をトリアージし、確認できたバグを再現して、実際の UI の証拠とともに修正します。このパックのファイルは、スラッシュスキルとしては登録されません。

セットアップするには、Cursor に [`FOR_AGENTS.md`](./automations/benny/FOR_AGENTS.md) を読ませてください。セットアップでは、パックを対象リポジトリの `.cursor/automations/benny/` にコピーし、共有スキルを使えるようにそのリポジトリで pstack を有効にし、ユーザーの設定はコピーしたパックの外に置きます。benny は Cursor Automations 上で動くため、Cursor 専用です。

## ライセンス

MIT

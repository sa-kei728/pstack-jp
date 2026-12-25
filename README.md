<h1 align="center">pstack — 日本語版</h1>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="mirror-assets/header-dark.svg">
    <img src="mirror-assets/header-light.svg" width="100%" alt="pstack のヘッダー画像。画像内のコマンドは英語版のものです。">
  </picture>
</p>

pstack は、AI エージェントに質の高いコードを書かせるためのスキル集です。バグなら再現してから直し、終わったら実際に動かして証明する、といった進め方をエージェントに守らせます。

このリポジトリは、[backnotprop/pstack](https://github.com/backnotprop/pstack) を日本語で使えるようにした fork です。Claude Code、Codex、Cursor などで使えます。

[QuickStart](#quickstart) ・ [日本語化した範囲](#日本語化した範囲) ・ [スキル一覧](#スキル一覧) ・ [もっと詳しく](#もっと詳しく) ・ [ガイド](./docs/guide/README.md)

## QuickStart

### 1. インストールする

**Claude Code** では、次の2つを順に実行します。

```bash
/plugin marketplace add sa-kei728/pstack-jp
/plugin install pstack@pstack-jp
```

**そのほかのエージェント**(Codex、Cursor、Pi、OpenCode など)では、ターミナルで次を実行し、表示された一覧からスキルを選びます。迷ったら、すべて選んでください。

```bash
npx skills add sa-kei728/pstack-jp
```

両方を実行すると同じスキルが二重に入るので、どちらか一方にしてください。

> [!NOTE]
> Claude Code のプラグインとして入れた場合は、以下のコマンドの先頭に `pstack:` を付けてください。たとえば `/poteto-mode` は `/pstack:poteto-mode` になります。

### 2. 使うモデルを選ぶ

```text
/setup-pstack
```

質問に答えると、役割ごとに使うモデルと推論の予算が決まります。終わったら、新しいセッションを始めてください。

### 3. 作業を頼む

タスクの最初に `/poteto-mode` を付けて、やりたいことと、何をもって完了とするかを書きます。

```text
/poteto-mode エクスポートの実行中にリトライが入ると、重複した行が書き込まれる。まず再現して、それから修正と検証をして。
```

内容に合う手順(playbook)が選ばれ、必要なスキルも自動で使われます。どのスキルを使えばよいか迷ったら、`/poteto-help` に質問してください。

## 日本語化した範囲

エージェントが読む指示と、人が読む文書の両方、合わせて120文書を日本語にしています。

| 対象 | 日本語にしたもの |
|---|---|
| スキル([`skills/`](./skills/)、60個) | エージェントへの指示の本文と、スキルの説明文。22個の playbook や参考資料も含みます |
| subagent([`agents/`](./agents/)、2個) | `poteto-agent` と `comment-sicko` への指示と説明文 |
| ガイド([`docs/guide/`](./docs/guide/README.md)) | 全11ページ。コピーして使えるプロンプト例も日本語です |
| エージェント別の補足([`docs/harness/`](./docs/harness/)) | Claude Code、Antigravity、Hermes Agent の3つ |
| オートメーション([`automations/benny/`](./automations/benny/README.md)) | 説明、指示、テンプレートの文書 |
| この README | 日本語版向けに構成も変えています |

次のものは英語のままです。

- **名前と見出し**: スキル名、コマンド、playbook 名、原則名、スキル本文の見出し。スキル同士がこれらの名前で参照し合っているため、訳すと呼び出せなくなるものがあります。
- **プログラムとその出力**: スクリプト、設定ファイル、コード例の中のコメント、[`statechart`](./skills/statechart/SKILL.md) のテスト用データ。
- **画像の中の文字**。
- **本家の運用記録**: [`MIRROR.md`](./MIRROR.md) と [`SYNC-LOG.md`](./SYNC-LOG.md)。

スクリプトなどのプログラムは、本家と同じものです。本家の更新は毎週自動で取り込み、変更された文書は AI が日本語にします。人がすべての訳文を確認しているわけではないので、おかしな訳を見つけたら[本家の原文](https://github.com/backnotprop/pstack)も確認してください。仕組みは[本家の取り込み](./.github/sync/README.md)、訳し方の決まりは[日本語化の手順と方針](./.github/sync/LOCALIZATION.md)にあります。

## スキル一覧

普段は `/poteto-mode` だけで足ります。ほかのスキルは、必要な場面で `/poteto-mode` が使うか、自分で直接呼び出します。

### 入り口と設定

| スキル | できること |
|---|---|
| [`/poteto-mode`](./skills/poteto-mode/SKILL.md) | タスクに合う playbook を選び、検証まで進める。標準の入り口 |
| [`/poteto-help`](./skills/poteto-help/SKILL.md) | どのスキルを使えばよいかを答え、そのまま送れるプロンプトを渡す |
| [`/setup-pstack`](./skills/setup-pstack/SKILL.md) | 役割ごとに使うモデルと推論の予算を設定する |
| [`/automate-me`](./skills/automate-me/SKILL.md) | 自分の働き方をもとに、自分専用の `-mode` スキルを下書きする |

### 頼み方を整える

| スキル | できること |
|---|---|
| [`/in-your-own-words`](./skills/in-your-own-words/SKILL.md) | 作業の前に、目標と問題をエージェント自身の言葉で説明させる |
| [`/sharpen`](./skills/sharpen/SKILL.md) | 送る前のプロンプトを、より深い依頼に書き直す |
| [`/reframe`](./skills/reframe/SKILL.md) | 作りたいものを表す専門用語を教え、説明を書き直す |

### 理解する

| スキル | できること |
|---|---|
| [`/how`](./skills/how/SKILL.md) | 仕組みを順を追って説明する |
| [`/why`](./skills/why/SKILL.md) | なぜそう作られたのかを、コミットや PR の記録から答える |
| [`/teach`](./skills/teach/SKILL.md) | `how` と `why` を使い、図を交えて本当に理解できるように説明する |
| [`/recall`](./skills/recall/SKILL.md) | 過去のチャットや記録から、作業の文脈を思い出す |
| [`/ketchup`](./skills/ketchup/SKILL.md) | 自分の最後のメッセージ以降に、何が変わったかをまとめる |
| [`/ketchup-video`](./skills/ketchup-video/SKILL.md) | `ketchup` のまとめを、字幕付きの短い動画で見せる |
| [`/bro`](./skills/bro/SKILL.md) | 直前の返答を、専門用語なしの言葉で言い直す |

### 設計して作る

| スキル | できること |
|---|---|
| [`/architect`](./skills/architect/SKILL.md) | コードを書く前に、型とモジュールの形を決める |
| [`/arena`](./skills/arena/SKILL.md) | 同じタスクを複数案で競わせ、良い部分を取り入れる |
| [`/swarm`](./skills/swarm/SKILL.md) | 複数のワーカーに分担させ、1つの報告にまとめる |
| [`/figure-it-out`](./skills/figure-it-out/SKILL.md) | 合う playbook がない大きなタスク用に、手順そのものを設計する |
| [`/tdd`](./skills/tdd/SKILL.md) | 失敗するテストを先に書いてから直す |
| [`/typescript-best-practices`](./skills/typescript-best-practices/SKILL.md) | TypeScript の書き方の基準を適用する |
| [`/make-bot-ui`](./skills/make-bot-ui/SKILL.md) | Grok Bot を webhook で起動するページやボタンを作る |

### 確かめる

| スキル | できること |
|---|---|
| [`/interrogate`](./skills/interrogate/SKILL.md) | 複数のモデルに変更を壊させ、実行で証明できた指摘だけを残す |
| [`/blast-radius`](./skills/blast-radius/SKILL.md) | 変更がほかの何を壊しうるかを、コードを動かして確かめる |
| [`/benchmark-checklist`](./skills/benchmark-checklist/SKILL.md) | 計測した数値を、報告する前に吟味する |
| [`/statechart`](./skills/statechart/SKILL.md) | TLA+ のモデルや Lean 4 の証明を検査し、図にする |
| [`/create-verification-skill`](./skills/create-verification-skill/SKILL.md) | アプリを実際に操作して確かめる、プロジェクト専用スキルを作る |
| [`/maintain-verification-skill`](./skills/maintain-verification-skill/SKILL.md) | 上のスキルを、アプリの現状に合わせて更新する |
| [`/create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md) | テストでは届きにくい性質を形式検証する、プロジェクト専用スキルを作る |
| [`/maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md) | コードの変更に合わせて、形式検証を更新する |

### 仕上げと振り返り

| スキル | できること |
|---|---|
| [`/unslop`](./skills/unslop/SKILL.md) | 文章から AI らしい書き癖を取り除く。ルールは主に英語の文章向け |
| [`/technical-writing`](./skills/technical-writing/SKILL.md) | ドキュメントや PR の説明に、技術文書の基準を適用する |
| [`/no-comments`](./skills/no-comments/SKILL.md) | レビュー前に、不要なコードコメントを取り除く |
| [`/no-prose`](./skills/no-prose/SKILL.md) | 増えすぎたエージェント向けの文書を、lint やテストに置き換えて減らす |
| [`/show-me-your-work`](./skills/show-me-your-work/SKILL.md) | 長い作業の判断を、後から確認できるログに残す |
| [`/reflect`](./skills/reflect/SKILL.md) | 作業で学んだことを、スキルの改善として残す |
| [`/correct`](./skills/correct/SKILL.md) | 繰り返される間違いを、型や lint などで起こらないようにする |

<details>
<summary><b>22個の playbook</b>(<code>/poteto-mode</code> が選ぶ作業手順)</summary>

| playbook | 用途 |
|---|---|
| [investigation](./skills/poteto-mode/playbooks/investigation.md) | 読み取りだけで質問に答える |
| [bug fix](./skills/poteto-mode/playbooks/bug-fix.md) | 不具合を再現し、根本原因を直す |
| [perf](./skills/poteto-mode/playbooks/perf-issue.md) | 遅さを計測し、ベースラインと比べて改善する |
| [hillclimb](./skills/poteto-mode/playbooks/hillclimb.md) | 1つの指標を、仮説と計測を繰り返して目標に近づける |
| [runtime forensics](./skills/poteto-mode/playbooks/runtime-forensics.md) | 今起きている症状(リーク、CPU の空回りなど)を診断する |
| [trace forensics](./skills/poteto-mode/playbooks/trace-forensics.md) | 取得済みのトレースやヒープスナップショットを診断する |
| [feature](./skills/poteto-mode/playbooks/feature.md) | 新しい動作を、データの形から組み立てる |
| [refactoring](./skills/poteto-mode/playbooks/refactoring.md) | 動作を保ったまま構造を変える |
| [prototype](./skills/poteto-mode/playbooks/prototype.md) | 使い捨ての試作で、設計の判断を決着させる |
| [visual parity](./skills/poteto-mode/playbooks/visual-parity.md) | 2つの実装の UI をピクセル単位で一致させる |
| [authoring a skill](./skills/poteto-mode/playbooks/authoring-a-skill.md) | スキルを書く、または編集する |
| [eval](./skills/poteto-mode/playbooks/eval.md) | スキルやプロンプトの変更の効果を、ブラインドで比べる |
| [babysit](./skills/poteto-mode/playbooks/babysit.md) | PR をマージできる状態まで持っていく |
| [shipping](./skills/poteto-mode/playbooks/shipping.md) | CI が通った一連の PR を検証し、下から順にマージする |
| [autonomous run](./skills/poteto-mode/playbooks/autonomous-run.md) | 長いタスクを、止まらずに完了まで進める |
| [autopilot-full](./skills/poteto-mode/playbooks/autopilot-full.md) | 独立した複数の PR を、検証してマージまで進める |
| [autopilot-stack](./skills/poteto-mode/playbooks/autopilot-stack.md) | PR の作成と検証までを進め、マージは人に任せる |
| [session pickup](./skills/poteto-mode/playbooks/session-pickup.md) | 前のエージェントの作業を引き継ぐ |
| [pause safely](./skills/poteto-mode/playbooks/pause-safely.md) | 後で再開できるように中断する |
| [multi-phase plan](./skills/poteto-mode/playbooks/multi-phase-plan.md) | 複数のフェーズや PR にまたがる計画を作る |
| [worktree cleanup](./skills/poteto-mode/playbooks/worktree-cleanup.md) | 不要な worktree などを安全に削除し、容量を空ける |
| [opening a pr](./skills/poteto-mode/playbooks/opening-a-pr.md) | レビューしやすい PR を作成する |

</details>

<details>
<summary><b>24個の原則</b>(スキルが判断の基準にするルール)</summary>

| 原則 | 分類 | ルール |
|---|---|---|
| [laziness-protocol](./skills/principle-laziness-protocol/SKILL.md) | コア | 削除と最小の変更を優先する |
| [foundational-thinking](./skills/principle-foundational-thinking/SKILL.md) | コア | ロジックより先に、中核の型とデータ構造を決める |
| [redesign-from-first-principles](./skills/principle-redesign-from-first-principles/SKILL.md) | コア | 新しい要件を、最初からあった前提として設計し直す |
| [attack-the-premise](./skills/principle-attack-the-premise/SKILL.md) | コア | 同じ前提の修正が2回失敗したら、前提そのものを疑う |
| [subtract-before-you-add](./skills/principle-subtract-before-you-add/SKILL.md) | コア | 足す前に、不要なものを取り除く |
| [minimize-reader-load](./skills/principle-minimize-reader-load/SKILL.md) | コア | 読み手が追う層と、隠れた状態を減らす |
| [outcome-oriented-execution](./skills/principle-outcome-oriented-execution/SKILL.md) | コア | 移行の途中を取り繕わず、目標の形に収束させる |
| [experience-first](./skills/principle-experience-first/SKILL.md) | コア | 実装の都合より、ユーザーの体験を選ぶ |
| [exhaust-the-design-space](./skills/principle-exhaust-the-design-space/SKILL.md) | コア | 決める前に、2〜3個の試作を比べる |
| [build-the-lever](./skills/principle-build-the-lever/SKILL.md) | コア | 手作業ではなく、作業を実行または証明する道具を作る |
| [model-the-domain](./skills/principle-model-the-domain/SKILL.md) | アーキテクチャ | 散らばった条件分岐ではなく、構造で表す |
| [boundary-discipline](./skills/principle-boundary-discipline/SKILL.md) | アーキテクチャ | 検証はシステムの境界に集め、内部の型は信頼する |
| [type-system-discipline](./skills/principle-type-system-discipline/SKILL.md) | アーキテクチャ | 不正な状態を、型で表現できないようにする |
| [make-operations-idempotent](./skills/principle-make-operations-idempotent/SKILL.md) | アーキテクチャ | 何度実行しても、同じ最終状態にする |
| [migrate-callers-then-delete-legacy-apis](./skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | アーキテクチャ | 呼び出し元の移行と古い API の削除を、まとめて行う |
| [separate-before-serializing-shared-state](./skills/principle-separate-before-serializing-shared-state/SKILL.md) | アーキテクチャ | 書き込みを順番に並べる前に、共有そのものをなくす |
| [prove-it-works](./skills/principle-prove-it-works/SKILL.md) | 検証 | 完了と言う前に、実物で動くことを証明する |
| [fix-root-causes](./skills/principle-fix-root-causes/SKILL.md) | 検証 | 症状ではなく、最初におかしくなった場所を直す |
| [sequence-verifiable-units](./skills/principle-sequence-verifiable-units/SKILL.md) | 検証 | 検証できる小さな単位に分けて進める |
| [test-behavior-not-implementation](./skills/principle-test-behavior-not-implementation/SKILL.md) | 検証 | 内部の実装ではなく、利用者から見える動作をテストする |
| [explain-the-number](./skills/principle-explain-the-number/SKILL.md) | 検証 | 計測した数値を信じる前に、何が効いているかを突き止める |
| [guard-the-context-window](./skills/principle-guard-the-context-window/SKILL.md) | 委任 | かさばる作業は subagent に回し、要約だけを残す |
| [never-block-on-the-human](./skills/principle-never-block-on-the-human/SKILL.md) | 委任 | 取り消せる作業は、確認を待たずに進めて結果を見せる |
| [encode-lessons-in-structure](./skills/principle-encode-lessons-in-structure/SKILL.md) | メタ | 同じ注意を繰り返さず、lint やスクリプトに組み込む |

</details>

## もっと詳しく

- **はじめて使う**: [pstack ガイド](./docs/guide/README.md)で、セットアップから夜通しの実行までを順に学べます。
- **すぐ使えるプロンプトが欲しい**: [レシピと落とし穴](./docs/guide/10-recipes-and-pitfalls.md)と[プロンプト集](./skills/poteto-help/references/recipes.md)にあります。
- **トークンの消費を抑えたい**: [コストを抑える](./docs/guide/01-setup.md#コストを抑える)を参照してください。
- **自分用に変えたい**: [自分用にカスタマイズする](./docs/guide/09-make-it-yours.md)を参照してください。

<details>
<summary><b>Claude Code での更新と注意点</b></summary>

自動更新は、最初はオフです。オンにするには、`/plugin` の **marketplaces** タブで `pstack-jp` を選び、**enable auto-update** を選択します。1回だけ更新するには、ターミナルで `claude plugin update pstack@pstack-jp` を実行します。

モデルの設定は `~/.claude/rules/pstack-models.md` に保存されます。Bugbot や Automations など、Cursor 専用の機能が必要な手順は、その旨を1行残してスキップされます。Cursor の名前との対応は、[Claude Code アダプター](./docs/harness/claude-code.md)にあります。

</details>

<details>
<summary><b>Cursor、Antigravity、Hermes Agent で使う</b></summary>

**Cursor**: 日本語版は、上の `npx skills add` で入れます。`/add-plugin pstack` で入るのは、Cursor が公開している英語版です。`/poteto-mode` をチャットの間ずっと有効にするには、`/` メニューで選ぶときに Option+Enter(Mac)または Alt+Enter(Windows)を押し、[カスタムモード](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)にします。

**Antigravity**: プラグインとしても入れられます。スキルは `/pstack:<name>` と入力します。名前の対応は [Antigravity アダプター](./docs/harness/antigravity.md)にあります。

```bash
agy plugin install https://github.com/sa-kei728/pstack-jp
```

**Hermes Agent**: スキルを1つずつ入れることもできます。名前の対応は [Hermes アダプター](./docs/harness/hermes.md)にあります。

```bash
hermes skills install sa-kei728/pstack-jp/<name>
```

</details>

<details>
<summary><b>スキルを選んで入れるときの組み合わせ</b></summary>

次のスキルは、それぞれ単体で動きます。

`unslop`, `bro`, `how`, `why`, `tdd`, `typescript-best-practices`, `arena`, `swarm`, `interrogate`, `reflect`, `show-me-your-work`, `figure-it-out`, `automate-me`, `correct`, `benchmark-checklist`, `in-your-own-words`, `sharpen`, `reframe`, `statechart`

次のスキルは、ほかのスキルを呼び出します。一緒に入れてください。

| スキル | 一緒に入れるもの |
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

subagent を起動するスキルは、推論の強さ(effort)を選ぶために `poteto-mode` の Subagents セクションを参照します。`poteto-mode` がなければ、デフォルトの強さを使います。

</details>

<details>
<summary><b>デフォルトのモデル</b></summary>

- **コード、文章、判断**: Opus 5.5 の xhigh。xhigh を超えて動く役割はありません。
- **レビューパネル**: Fable 5.2、Opus 5.5、Gemini 4 Neon の3つ。
- **パネル以外での Fable 5.2**: 名前を挙げて指定したときか、同じ指示で Opus 5.5 が2回失敗した後だけ使います。

どれも [`/setup-pstack`](./skills/setup-pstack/SKILL.md) で変えられます。デフォルトが変わっても、設定済みのルールは、もう一度 `/setup-pstack` を実行するまで古いデフォルトのままです。

</details>

<details>
<summary><b>付属の subagent</b></summary>

- [`poteto-agent`](./agents/poteto-agent.md): `/poteto-mode` の実行中に、コードの作成などを任せる相手です。作業の前に `poteto-mode` を全文読むので、方針からずれません。playbook そのものは、`/poteto-mode` を受け取ったチャットが進めます。
- [`comment-sicko`](./agents/comment-sicko.md): 読み取り専用のコメントレビュアーです。直接ではなく、[`/no-comments`](./skills/no-comments/SKILL.md) から使ってください。

</details>

<details>
<summary><b>同梱していないもの</b></summary>

`poteto-mode` は、次のものも参照します。ない場合の代わりの進め方は、[`poteto-mode`](./skills/poteto-mode/SKILL.md) の Harness セクションにあります。

- `deslop`、`control-cli`、`control-ui`: Cursor の `cursor-team-kit` プラグインに含まれています。
- `/create-skill`: Cursor の組み込み機能です。

計画専用のスキルはありません。原作者が「最良の仕様はコード」と考えているためです。計画が必要なときは、`/poteto-mode` に頼めば作れます。

</details>

<details>
<summary><b>Slack の不具合報告に対応するオートメーション(benny)</b></summary>

[benny](./automations/benny/) は、Slack に届いた不具合報告を整理し、確認できたバグを再現して修正します。Cursor Automations の上で動くため Cursor 専用で、最初は停止しています。セットアップするには、Cursor に [`FOR_AGENTS.md`](./automations/benny/FOR_AGENTS.md) を読ませてください。

</details>

<details>
<summary><b>backnotprop/pstack が原作に加えた変更</b></summary>

fork 元の backnotprop/pstack は、原作の [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack) に次の変更を加えたものです。この日本語版にも入っています。

- Cursor 専用だった多くのスキルを、ほかのエージェントでも動くように書き直しています。
- `disable-model-invocation: true` を無視する Codex のために、同じ指定を `agents/openai.yaml` にも書いています。呼び出さない限りスキルは動きません。([#26](https://github.com/backnotprop/pstack/issues/26))
- `no-comments` は、確認できない外部のルール(依存ライブラリ、プラットフォーム、プロトコル)についてのコメントを、消さずに残してレビュー対象にします。レビューが却下されても、全体は止まりません。([#14](https://github.com/backnotprop/pstack/issues/14))
- `watch-pr` は、fork からの PR を監視中のスタックに加えません。レビューのパス、投稿者、コメントからは、表示する前に制御文字を取り除きます。([cursor/plugins#1193](https://github.com/cursor/plugins/issues/1193)、[cursor/plugins#1194](https://github.com/cursor/plugins/pull/1194))
- モデル名を、使っているエージェントが受け付ける形で書き込みます。モデルを指定せずに `poteto-agent` を起動すると、親エージェントのモデルで動きます。([#32](https://github.com/backnotprop/pstack/pull/32)、[#33](https://github.com/backnotprop/pstack/pull/33))

</details>

## クレジットとライセンス

- **原作**: [poteto](https://x.com/poteto)(Lauren Tan)さんの [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)。考え方は[紹介記事(英語)](https://x.com/poteto/article/2094457600259842065?lang=en)で読めます。
- **fork 元**: [backnotprop/pstack](https://github.com/backnotprop/pstack)。原作を Cursor 以外でも使えるようにしたミラーです。`bro` スキルの原型は [backnotprop/bro](https://github.com/backnotprop/bro) です。
- **fork 元のスポンサー**: [Plannotator](https://github.com/backnotprop/plannotator)、[Plannotator Inbox](https://plannotator.ai/inbox/)

ライセンスは [MIT](./LICENSE) です。

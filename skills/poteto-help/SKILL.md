---
name: poteto-help
description: "pstackのセットアップ、/poteto-mode の使い方、タスクに合うスキル・playbook・原則の選び方を案内する。「どのスキルを使えばいい?」(\"which skill should i use\") のような質問を添えて /poteto-help と入力する。"
disable-model-invocation: true
---

# Poteto help

pstackに関するユーザーの質問に答え、そのまま送れるプロンプトを渡し、答えの出どころのファイルへリンクする。使い方の質問に対しては、作業を始めない。ユーザーが尋ねたのは方法であり、pstackの実行は実際にトークンを消費するので、プロンプトはユーザー自身に送ってもらう。

「pstackを使ってこのバグを直して」(use pstack to fix this bug) のように作業を頼むメッセージは、使い方の質問ではない。[`poteto-mode`](../poteto-mode/SKILL.md) を読み、それに従って作業し、Custom Modeにすれば有効なままになることを一度だけ伝える。

このファイルは、質問と、答えが載っているスキルやガイドのページとを対応づける。詳細はそれらのファイル側にある。案内先のファイルは引用する前に読み、この対応表と食い違うときは案内先のファイルを信頼する。ここのリンクはインストール済みのプラグイン内を指しており、ユーザーが開けないことがある。そのため、ユーザーにはファイルの公開版を示す。URLは `https://github.com/cursor/plugins/blob/main/pstack/` の後ろにファイルのパスを付けたものになる。

## Find out what they need

メッセージと会話から、何が必要なのかを推測する。「PRをレビューするのはどのスキル?」(which skill reviews a PR?) のように状況が具体的なら、該当するセクションへ直行する。それでも分からなければ、次の選択肢で選択式の質問を1つだけし、選ばれたセクションについてだけ答える。

- セットアップする
- `/poteto-mode` でタスクを始める
- 状況に合うスキルを選ぶ
- うまくいかなかった実行を立て直す
- pstackを自分用にする

答えを左右する状態を確認し、実際に答えが変わるときだけ言及する。

- pstackの設定ファイル(Cursorでは `~/.cursor/rules/pstack-models.mdc`、Claude Codeでは `~/.claude/rules/pstack-models.md`、ほかのハーネスでは `~/.agents/pstack-models.md`)がなければ、このユーザーはまだ `/setup-pstack` を実行しておらず、すべての役割がデフォルトのモデルを使う。
- プロジェクトに `verify-*` スキルもほかのアプリ用ハーネスもなければ、エージェントにはスクリプトでアプリを操作する手段がない。変更が動くことの証明に関する質問なら、`/create-verification-skill` を紹介する。
- プロジェクトに形式検証スキルがなければ、テストが届く範囲を超えて検査されている性質はない。競合状態、不変条件など、テストではめったに踏まないケースに関する質問なら、`/create-formal-verification-skill` を紹介する。形式検証スキルがあり、最後に同期したと記録されているコミットより後に対象のコードが変わっている場合は、質問がそのコードに関わるなら `/maintain-formal-verification-skill` を紹介する。

モデルのルールがなく、それが問題になるときは、役割ごとのモデルと推論予算を今選びたいかをユーザーに尋ねる。問題になるのは、ユーザーが初めて使うとき、質問がセットアップや費用に関するとき、または答えがどのモデルで動くかに左右されるときである。尋ねるのは1つのチャットにつき最大1回とする。何が必要なのかも分からない場合は、両方の質問をまとめて尋ねる。選択肢は2つ示す。

- 今選ぶ: 入力するコマンドとして `/setup-pstack` を渡し、質問にも答える。
- 後で選ぶ: 質問に答え、`/setup-pstack` を実行するまではすべての役割がデフォルトのモデルのままであることを1行添える。

## Get set up

1. チャットで `/add-plugin pstack` を実行するか、サイドバーのCustomizeからインストールする。Cursor以外では `npx skills add sa-kei728/pstack-jp` を実行し、スキルを選ぶ。
2. [`/setup-pstack`](../setup-pstack/SKILL.md) を実行する。推論予算を尋ね、各役割にモデルを割り当て、ルールを書き出す。ルールは新しいチャットに適用される。続いて、プロジェクト用の検証スキルと形式検証スキルの生成を、それぞれ一度ずつ提案する。プロジェクトにすでにあるものは提案しない。
3. `/poteto-mode` に、目標と、合否を判定できるチェックを添えて、実際のタスクを始める。

インストールしただけでは、ユーザーがスキルを呼び出すまで何も変わらない。ユーザーの言葉から読み込まれるのは `/setup-pstack` だけである。詳細は[README](../../README.md)と[ガイドの1ページ目](../../docs/guide/01-setup.md)にある。[`references/prompting.md`](references/prompting.md) に従って、最初のプロンプトの文面を一緒に考えることを申し出る。

費用が心配なら、トークンがどこで使われるのか、どうすれば減らせるのかを伝える。pstackは、subagentとレビューパネルに追加のトークンを使う。減らすには、`/setup-pstack` を再実行し、より小さい予算か安いモデルを選ぶ。`auto` または `inherit-parent` に設定した役割はチャットのモデルで動くので、チャットがAutoや安いモデルで動いていればトークンの節約になる。subagentはパネルの項目1つにつき1つ動くので、パネルの一覧を短くすれば、動くsubagentも減る。`/poteto-mode` は、厳密さが必要な作業のために取っておく。

pstackはCursor向けに作られているが、Claude Codeにも `/plugin marketplace add cursor/plugins`、続けて `/plugin install pstack@cursor-plugins` でインストールできる。Claude Codeでは、`/pstack:poteto-mode` のように、各コマンドに `pstack:` という接頭辞が付く。[Claude Codeアダプター](../../docs/harness/claude-code.md)がCursorでの名前を対応づける。BugbotやAutomationsなど、Cursorにしかない機能が必要な手順は、1行の注記を残してスキップされる。

このミラーのスキルは、`npx skills add sa-kei728/pstack-jp` を使えば、ほかのハーネス(Claude Code、Codex、Pi、OpenCodeなど)でも動く。[`poteto-mode`](../poteto-mode/SKILL.md) のHarnessセクションが、Cursorのsubagent、質問、transcript、設定のパスを、そのハーネスのものに対応づける。Custom Modesと `/loop` はCursorの機能である。

## Start a task with `/poteto-mode`

`/poteto-mode` は、タスクに合うplaybookを選び、その手順をtodoリストにコピーし、手順で必要になったときにほかのスキルを実行する。良いプロンプトは、目標と、完了をどう見分けるかを述べる。スキルは列挙しない。手書きの手順は、playbookなら守られるはずの手順を落としたり、順序を入れ替えたりしがちだからである。文面を考える手伝いをする前に、[`references/prompting.md`](references/prompting.md) を読む。例は[ガイドの2ページ目](../../docs/guide/02-poteto-mode.md)にある。

`/poteto-mode` が有効なままになるかどうかは、ユーザーの始め方で決まる。

- `/poteto-mode` でEnterを押すと、スキルは1つのメッセージに添付される。チャットが進むにつれて効果は薄れる。
- MacでOption+Enter、WindowsでAlt+Enterを押すか、スキルの項目からUse as Modeを選ぶと、Custom Modeになる。ユーザーがモードを終了するまで毎ターンコンテキストに残り、気軽なやり取りのターンには介入しない。
- Cursorのドキュメントでは、Custom Modesを使える場所としてAgents WindowとCLIが挙げられている。それ以外の場所では、新しいタスクを毎回 `/poteto-mode` で始める。

この話題が出たら、[Cursorのスキルのドキュメント](https://cursor.com/docs/skills)へリンクする。チャットの途中で「new task」(新しいタスク)と言うと、モードはplaybookを新たに選び直す。`/poteto-mode` は、playbookの手順で起動するsubagentに、すでに `poteto-agent` を使っている。自分で起動するsubagentにも同じスタイルで動いてほしいときは、`subagent_type: "poteto-agent"` を指定して起動する。

## Pick a skill

基本の答えは、手順で必要になったときにほかのスキルのほとんどを実行する `/poteto-mode` である。ユーザーが何かをplaybookの範囲より多く、または少なく求めているときは、スキルを直接挙げる。スキルは勧める前に読み、プロンプトの例を1つ示す。

| ユーザーがしたいこと | スキル |
|---|---|
| 簡単には済まないタスクを厳密に進める | [`/poteto-mode`](../poteto-mode/SKILL.md) |
| エージェントが作業を始める前に、目標と問題を理解しているかを確かめる | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| 送る前のプロンプトを、大きくするのではなく深く書き直してもらう。一流の専門家なら加えること、その人が使う素材と手法、外部の視点によるチェックを盛り込む。返すのはプロンプトで、タスクは実行しない | [`/sharpen`](../sharpen/SKILL.md) |
| 作っているものを表す専門用語を、隣接分野から借りた言葉も含めて知り、その用語で説明を書き直してもらう。引用する出典はすべて確認される | [`/reframe`](../reframe/SKILL.md) |
| コードが今どう動いているか、または新しいコードをどこに置くべきかを知る | [`/how`](../how/SKILL.md) |
| コードがなぜこの形なのか、またはある数値がどこから来たのかを知る | [`/why`](../why/SKILL.md) |
| 変更やサブシステムを、平易な説明で理解する | [`/teach`](../teach/SKILL.md) |
| あるトピックについて、自分の最近の作業を思い出す | [`/recall`](../recall/SKILL.md) |
| 自分の最後のメッセージ以降にこのチャットで変わったことを、平易な言葉と小さな図で把握する。自分の対応を待っている項目がすべて列挙され、返答を読むだけで判断できる | [`/ketchup`](../ketchup/SKILL.md) |
| `/ketchup` と同じ内容を、字幕付きの短いスライド動画で把握する。判断待ちの項目は動画の下にテキストで示される | [`/ketchup-video`](../ketchup-video/SKILL.md) |
| 小さなdiffが、その外側で何を壊しうるかを知る | [`/blast-radius`](../blast-radius/SKILL.md) |
| 関数の境界をまたぐコードを書く前に、型とモジュールの形を決める | [`/architect`](../architect/SKILL.md) |
| 1つの指示書に対して複数の試作を得て、最良の1つにまとめる | [`/arena`](../arena/SKILL.md) |
| 分割した対象ごとの並列チェックや、ワーカーどうしの競争を、クラウドエージェントとして実行する | [`/swarm`](../swarm/SKILL.md) |
| 異なるモデルにdiffをレビューさせ、壊そうと試みさせる | [`/interrogate`](../interrogate/SKILL.md) |
| 手軽なローカルテストがあるときに、テストを先に書いてバグを直す | [`/tdd`](../tdd/SKILL.md) |
| `.ts` や `.tsx` の作業にTypeScriptのルールを適用する | [`/typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| コメントを書いた本人ではないレビュアーを使って、レビュー前にコメントを取り除く | [`/no-comments`](../no-comments/SKILL.md) |
| 文章からAIらしい癖を取り除く | [`/unslop`](../unslop/SKILL.md) |
| ドキュメント、RFC、README、PRの説明、コミットメッセージを、一定の基準に沿って書く | [`/technical-writing`](../technical-writing/SKILL.md) |
| 直前の返答を平易な言葉で聞き直す | [`/bro`](../bro/SKILL.md) |
| スクリプトでアプリを操作して動作を証明する手段を、エージェントに与える | [`/create-verification-skill`](../create-verification-skill/SKILL.md) |
| 検証スキルとその機能マップを、アプリの現状に合わせ直す | [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| 競合状態、不変条件など、テストがめったに届かない性質を形式検証する | [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| 対象のコードが変わった後に形式検証を合わせ直し、失敗がずれによるものかバグなのかを知る | [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| TLA+のモデルやLean 4の証明をMermaidの図で示し、各ルール違反や未証明の穴に至る最短経路を添える | [`/statechart`](../statechart/SKILL.md) |
| 性能の数値を、報告したりそれに基づいて動いたりする前に精査する | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| 大規模な変更や横断的な変更、または席を外した後でレビューする変更を実行する | [`/figure-it-out`](../figure-it-out/SKILL.md) |
| 実行中に判断ログを残し、後で見直す | [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| 役割ごとのモデルと推論予算を選ぶ | [`/setup-pstack`](../setup-pstack/SKILL.md) |
| 自分の仕事の習慣を、個人用のモードスキルにする | [`/automate-me`](../automate-me/SKILL.md) |
| 終わったタスクから学んだことを、スキルの編集に反映する | [`/reflect`](../reflect/SKILL.md) |
| エージェントがこのリポジトリで同じ間違いを繰り返さないようにする | [`/correct`](../correct/SKILL.md) |
| エージェント向けの文章を監査し、強制できるルールはコードとチェックに置き換え、残りはブラインドのアブレーションで削る | [`/no-prose`](../no-prose/SKILL.md) |
| ボタンを押すとwebhook経由でGrok Botが起動するページを作る | [`/make-bot-ui`](../make-bot-ui/SKILL.md) |
| pstackの中で目当てのものを見つける | `/poteto-help` |

このディレクトリと並ぶスキルのディレクトリが表にない場合は、そのfrontmatterを読み、descriptionに従って案内する。`principle-*` ディレクトリについては、後述のprinciplesの箇所で扱う。

紛らわしいもの:

- `/how` はコードが何をするかを説明する。`/why` は理由を説明する。`/teach` はその一方または両方を実行し、結果を平易に説明する。
- `/arena` はすべてのワーカーに同じ指示書を渡し、最良の部分をまとめる。`/swarm` は作業を分割するか競争させ、1つのレポートを返す。
- `/interrogate` はdiffをレビューする。`/blast-radius` はdiffの外側で壊れるものを探し、変更が安全だと言える決め手となる1つの事実を証明する。
- `/recall` は最近の複数のチャットからコンテキストを組み立て直す。`/ketchup` が扱うのは、このチャットの、ユーザーの最後のメッセージ以降だけである。特定の1つのチャットやブランチを再開するのは、Session pickup playbookである。
- `/figure-it-out` は、厳密な1回の実行を設計する。Autonomous run playbookは、1つのタスクを終了条件まで進める。
- `/correct` は、エージェントが繰り返す間違いを出発点に、修正を仕組みとして組み込む。`/no-prose` は、既存のドキュメント、ルール、スキルを上から順に監査し、ブラインドのアブレーションで不要と分かった文章を削除する。

pstackに含まれないもの:

- `/deslop`、`control-cli`、`control-ui` は `cursor-team-kit` プラグインに入っている。
- `/loop` と `/create-skill` はCursorの組み込み機能である。
- pstackに `/orchestrate` スキルはない。スラッシュメニューに `/orchestrate` が表示されるなら、別のプラグインが提供している。

## Playbooks and principles

playbookは `/poteto-mode` の中にある手順のリストで、スキルではないため、スラッシュコマンドはない。`/poteto-mode` の中では、タスクを説明すればplaybookが選ばれる。次の言い回しを使えば直接指定できる。

- 「babysit this pr」(このPRの面倒を見て)や「check on pr 123」(PR 123の様子を見て)は、Babysitを実行する。PRをマージできる状態まで進め、そこで止まる。ユーザーがマージ、land、リリースを頼まない限り、マージしない。
- 「land the stack」(スタックをマージして)は、Shippingを実行する。
- 「take over this branch」(このブランチを引き継いで)は、Session pickupを実行する。
- 「pause safely」(安全に一時停止して)は、Pause safelyを実行する。
- 「full autopilot on this queue」(このキューを完全自動で進めて)は、Autopilot-fullを実行する。「autopilot, don't merge」(自動で進めて、マージはしないで)は、Autopilot-stackを実行する。
- 「run the eval playbook」(eval playbookを実行して)は、Evalを実行する。

`/poteto-mode` がないと、「babysit this pr」のような言い回しでは、同じ仕事をするCursor自身のスキルが代わりに始まることがある。すべてのplaybookは、[`poteto-mode`](../poteto-mode/SKILL.md) のPlaybooksセクションに載っている。PRの作成、見守り、マージについては、[ガイドの6ページ目](../../docs/guide/06-verify-and-ship.md)で扱う。

pstackに計画用のスキルはない。CursorのPlan Modeと併用できる。複数のフェーズや積み重ねたPRにまたがる作業では、`/poteto-mode` に計画を頼むと[Multi-phase plan playbook](../poteto-mode/playbooks/multi-phase-plan.md)が実行される。このplaybookは計画を書くだけで、実装はしない。設計上の疑問は、Prototype playbookか `/architect` が、先にコードで決着をつける。

原則は、1つのルールだけからなるスキルで、`/poteto-mode` が読み、返答の中で引用する。ユーザーが直接呼び出すことはめったにない。代わりに「prove it works を適用して。実際の出力を見せて」(apply prove it works. show me the real output.) のように、名前を使って軌道修正する。`/principle-<name>` と入力すれば、必要なときに読み込むこともできる。一覧は[ガイドの8ページ目](../../docs/guide/08-principles.md)にある。

## Fix a run that went wrong

| 症状 | 対処 |
|---|---|
| 数ターン後にモードが効かなくなった | Enterで始めたためである。Custom Modeとして始めるか、タスクごとに `/poteto-mode` で始める。 |
| 質問が、前のタスクの次の手順として扱われた | 「new task」と言うか、このターンにモードは要らないと伝える。 |
| 新しく選んだモデルが反映されない | `/setup-pstack` のルールは新しいチャットに適用される。新しいチャットを始める。 |
| 実行の費用が予想より高い | Get set upにある費用の段落を参照する。 |
| スキルが自動で読み込まれなかった | ユーザーの言葉から読み込まれるのは `/setup-pstack` だけである。ほかのスキルは、ユーザーが入力したとき、または `/poteto-mode` が実行したときに読み込まれるが、このモードもすべてのスキルを実行するわけではない。 |
| 並列のエージェントが互いの変更を上書きした | エージェントごとに専用のworktreeを与えるか、それぞれが専用のマシンを持つクラウドエージェントとして実行する。 |
| 夜通しの実行が、動いてはいたが何も完了しなかった | `/loop` に必要なのは、時間の長さではなく、合否を判定できるチェックである。[ガイドの7ページ目](../../docs/guide/07-overnight.md)を参照する。 |
| ビルドが通っただけで、返答が成功と主張している | 実際のコマンド、フロー、保存された値、またはプロファイルを求める。これがprove-it-worksの原則である。 |

実行が脇道にそれたときに使える1行の指示は、[`references/prompting.md`](references/prompting.md) にある。そのほかの落とし穴と、真似する価値のあるレシピは、[ガイドの10ページ目](../../docs/guide/10-recipes-and-pitfalls.md)にある。

## Make pstack my own

- [`/automate-me`](../automate-me/SKILL.md) は、ユーザー自身の履歴から、`/poteto-mode` と併用する個人用のモードスキルを下書きする。
- セッションの後に [`/reflect`](../reflect/SKILL.md) を使うと、そこで得た教訓が、ユーザーが承認するスキルの編集になる。
- `/poteto-mode write a skill for <workflow>` は、スキル作成用のplaybookを実行する。eval playbookは、スキルの変更をブラインドでテストする。
- 動作のおかしいスキルは、問題が起きた機能の作業の中ではなく、専用のPRで直す。

それぞれの詳細は、[ガイドの9ページ目](../../docs/guide/09-make-it-yours.md)で扱う。

## Reply

答えから始める。プロンプトの例はコードブロックで最大1つとし、[`references/recipes.md`](references/recipes.md) に合うものがあれば、それを調整して使う。続けて、答えの出どころのファイルへのリンクを示す。ユーザーが全体の対応表を求めた場合を除き、短くまとめる。

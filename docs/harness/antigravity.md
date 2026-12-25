# Antigravityでpstackを使う

pstackのスキルはCursorの名前を使います。このリファレンスは、Antigravity CLI(`agy`)、Antigravity App、Antigravity IDEにまたがるGoogle Antigravityを対象にしています。このファイルをセッションごとに一度読み、スキルに出てくるCursorの名前を、以下の表で1つずつ対応付けてください。`<pstack>` は、`skills/` と `docs/` があるフォルダーを指します。Cursorのフィールドに対応する行がなければ、そのフィールドを省き、省いたことを伝えます。ツールのスキーマが拒否するフィールドや値は、決して渡しません。

pstackは、プラグインまたは単体のスキルとしてインストールします。

- プラグインとしてインストールする場合。`agy plugin install https://github.com/sa-kei728/pstack-jp` を実行するか、リポジトリを `.agents/plugins/`(ワークスペース用)または `~/.gemini/config/plugins/`(グローバル用)に置きます。Antigravityはルートの `plugin.json` を直接読み込み、同梱のスキルと `comment-sicko` エージェントを登録します。`poteto-agent` は、後述の「subagentのフィールド」に従って起動します。プラグインのスキルは `/pstack:<name>` と入力します。
- 単体のスキルとしてインストールする場合。`npx skills add sa-kei728/pstack-jp` を実行し、`.agents/skills/` または `~/.gemini/config/skills/` にスキルをインストールします。単体のスキルは `/<name>` と入力します。Antigravityには組み込みの `/swarm` コマンドがあります。プラグインとしてインストールすれば `/pstack:swarm` になるので、この衝突を避けられます。単体のスキルとしてインストールしていて、組み込みの `/swarm` が優先される場合は、`<pstack>/skills/swarm/SKILL.md` を直接読みます。

## ツール

| Cursor | Antigravity |
| --- | --- |
| `Task` | `invoke_subagent`。`TypeName`、`Role`、`Prompt` と、任意で `Model` と `Workspace` を指定します。動作中または待機中のsubagentにメッセージを送るには `send_message`、subagentの一覧表示や強制終了には `manage_subagents`、一時的なsubagentの作成には `define_subagent` を使います。 |
| `AskQuestion` | `ask_question`。ヘッドレスの `agy -p` モードにはないので、普通のテキストで尋ねるか、自律実行のルールに従います。 |
| todoリストを開く、または手順をtodoリストのツールにコピーする | 命令形の手順が3〜12個のリストには `update_steps` を使います。項目が3個未満または12個を超える場合は、リストを返信の中に置き、フェーズごとに更新します。 |
| ほかのpstackスキルを実行する(`/name` または「**name** スキル」) | `<pstack>/skills/<name>/SKILL.md` を `read_file` で読み、それに従います。ユーザーにスキルの入力を頼むときは、プラグインとしてインストールした場合は `/pstack:<name>`、単体のスキルとしてインストールした場合は `/<name>` と書きます。 |
| `/loop` | `schedule`。1回限りのタイマーには `DurationSeconds`、繰り返しのcronには `CronExpression` を指定します。スラッシュコマンドの `/schedule` も使えます。 |
| `control-ui` | 組み込みの `browser` subagent(`/browser`)。Web UIの確認、スクリーンショット、コンソールやネットワークの調査に使います。必要に応じてPlaywrightまたはCDPを使います。 |
| `control-cli` | `run_command`。対話型のTUIにはtmuxまたはPTYを使います。 |
| `create-skill` | 組み込みの `agy-customizations` スキル(`/agy-customizations`)を使うか、agentskills.ioのAgent Skills形式に従います。 |
| `Grep`、`Glob` | セッションにあれば組み込みの検索ツール、なければ `run_command` で `rg` を使います。 |

## subagentのフィールド

| Cursor | Antigravity |
| --- | --- |
| `subagent_type: generalPurpose` | `TypeName: "self"`。親エージェントのツール一式とシステムプロンプトを引き継ぎます。 |
| `poteto-agent` | `TypeName: "self"` を指定して `invoke_subagent` で起動します。`Prompt` の冒頭に `"Read <pstack>/skills/poteto-mode/worker.md before anything else."` を置き、続けて `"Read <pstack>/skills/poteto-mode/SKILL.md in full, including its Principles section, before any work."` を置きます。 |
| `comment-sicko` | プラグインとしてインストールした場合、`comment-sicko` は同梱のエージェント(`TypeName: "comment-sicko"`)として読み込まれます。それ以外の場合は `TypeName: "self"` で起動し、`<pstack>/skills/no-comments/references/comment-sicko.md` をそのままの文面で渡し、続けて範囲を渡します。 |
| `readonly: true` | `TypeName: "research"`。ネットワークにアクセスできない、読み取り専用のサンドボックスで動きます。ファイルは編集しないもののMCPツールやネットワークアクセスが必要なタスクでは、`TypeName: "self"` を使い、ファイルを編集しないよう伝えたうえで、終了後に `git status` を確認します。 |
| `readonly: false` | `TypeName: "self"`。書き込みツール、シェルへのアクセス、MCPサーバーを保持します。 |
| `environment: "cloud"` | 分離されたクローンには `Workspace: "branch"`、リポジトリのストレージを共有する分離された作業コピーには `Workspace: "share"` を使います。ワーカーがチェックアウトするブランチまたはコミットを明示します。 |
| `environment: "local"` | `Workspace: "inherit"`(デフォルト)。 |
| `cloud_base_branch: <b>` | `Workspace` を `"branch"` または `"share"` に設定し、最初に `<b>` をチェックアウトするようsubagentに伝えます。 |
| `run_in_background: true` | 省略します。`invoke_subagent` は常にバックグラウンドで動き、終了すると通知します。ポーリングはしません。 |
| `resume` | 新しいsubagentを使うという、poteto-modeのデフォルトに従います。動作中または待機中のsubagentを再利用しなければならないタスクでは、`invoke_subagent` を呼び出す代わりに、`send_message` でその `conversationId` にメッセージを送ります。 |
| `file_attachments` | ファイルのパスを `Prompt` に列挙します。 |

## モデル

`invoke_subagent` が受け付ける `Model` のティアは、`"inherit"`、`"flash_lite"`、`"flash"`、`"pro"` の4つだけです。Cursorのslugや `agy models` のslugは、決して `invoke_subagent` に渡しません。

| Cursor | Antigravity |
| --- | --- |
| `auto` または `inherit-parent` | `Model: "inherit"` を指定するか、`Model` を省略します。 |
| 最先端モデルによるコード、判断、文章(`claude-opus-*`、`claude-fable-*`、`gemini-4-neon-xhigh`) | 親エージェントが最先端モデルで動いている場合は `Model: "inherit"`、それ以外は `Model: "pro"`。 |
| transcriptの切り分けなど、高速または軽量な一括処理 | `Model: "flash"` または `Model: "flash_lite"`。 |
| `pstack-models.mdc` ルール、`~/.cursor/rules/pstack-models.mdc` | `~/.agents/pstack-models.md`。存在すれば、タスクの開始時に読みます。書かれている各モデルを、上の行に従ってAntigravityのティアに対応付けます。 |

レビューパネル(`arena` と `interrogate`)では、`invoke_subagent` が選ぶのは特定ベンダーのslugではなくティアです。パネルを実行すると独立した視点は得られますが、モデルのベンダーが別々になることも、判定役が別ベンダーになることも保証されません。この制限を明記し、実際に異なるモデルが動いた場合を除いて、ベンダーの違いを前提とする相互判定は省きます。アカウントで使えるモデルの正確なslugを一覧するには、`agy models` を実行します。ヘッドレスのCLI実行では、`agy -p --model <slug> --effort <level>` でslugを渡します。明示的な `/swarm` セッションでは、`swarm` ツールを通じてワーカーごとに `model` を固定できます。`swarm` を呼び出すのは、ユーザーが `/swarm` を実行した場合か、swarmが動作中の場合だけです。

## setup-pstack

`invoke_subagent` が選ぶのはティア(`inherit`、`flash_lite`、`flash`、`pro`)であり、`agy models` のslugではありません。次の点を変えて `setup-pstack` に従います。

- 検出。`invoke_subagent` 用に検出される値は、4つのティア(`inherit`、`flash_lite`、`flash`、`pro`)と、`inherit-parent` および `auto` です。Cursorのslugや `agy models` のslugは、決して設定ファイルに書き込みません。
- デフォルト。subagentがセッションのモデルを引き継ぐよう、役割は `inherit-parent` のままにします。ユーザーがティアの上書きを望む場合は、役割をティアに対応付けます。`~/.agents/pstack-models.md` によって `invoke_subagent` で特定のベンダーを固定できるとは、決して述べません。
- 書き込み。`~/.agents/pstack-models.md` を、frontmatterなしで書き込みます。続けて、コメント行、`# defaults: 3` の行、`# budget` の行、手順5で決めた役割ごとに1行を書きます。ファイル全体を上書きします。

## パス

| Cursor | Antigravity |
| --- | --- |
| `.cursor/skills/` | ワークスペースのルートと、そこからリポジトリのルートまでの上位ディレクトリにある `.agents/skills/`(`.agent/skills/` は旧形式)。 |
| `~/.cursor/skills/` | `~/.gemini/config/skills/`。Antigravity AppとAntigravity CLIが共有します。Antigravity CLIは `~/.gemini/antigravity-cli/skills/` と `~/.gemini/skills/` も読みます。 |
| `~/.cursor/plugins/`、`.cursor-plugin/plugin.json` | グローバルにインストールする場合は `~/.gemini/config/plugins/`、ワークスペースにインストールする場合は `.agents/plugins/`。プラグインのマニフェストには `plugin.json` または `.antigravity-plugin/plugin.json` を使います。 |
| `.cursor/rules/*.mdc`、常に適用されるルール | 常に有効なルールには、frontmatterなしの `AGENTS.md` または `GEMINI.md` を使います。グローバルには `~/.gemini/AGENTS.md` と `~/.gemini/config/AGENTS.md` を使います。ルールファイルは `.agents/rules/*.md`(ワークスペース)と `~/.gemini/config/rules/*.md`(グローバル)にも置けます。こちらにはYAMLのfrontmatterを付け、`trigger` を `always_on`、`model_decision`、`glob`、`manual` のいずれかに設定します。Antigravityは `.mdc` ファイルを無視します。 |
| カスタムsubagent(`agents/*.md`) | ワークスペースのエージェントは `.agents/agents/<name>.md`、グローバルのエージェントは `~/.gemini/config/agents/<name>.md`、プラグインのエージェントは `<plugin>/agents/<name>.md`。 |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | そのファイルがローカルにあれば `<pstack>/<path>`。ローカルのコピーを読み、決して取得しに行きません。ユーザーがリンクを必要としているときは、URLを伝えます。 |
| `~/.cursor/projects/<slug>/agent-transcripts/` にあるtranscript | `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`(簡略版)と `transcript_full.jsonl`(完全版)。`<appDataDir>` は、Antigravity CLIでは `~/.gemini/antigravity-cli`、Antigravity AppとAntigravity IDEでは `~/.gemini/antigravity` です。保存済みの会話を一覧するには `agy conversations list` を実行します。読むのは、作業中のワークスペースのセッションだけです。 |

## Cursor専用の機能

Antigravityには、Cursor Automations、Bugbot、Cursorのcloud agent、組み込みのPRツールがありません。手順でこれらが必要になったら、返信に `Skipped in Antigravity: <step>. <reason>.` と1行書き、次の手順に進みます。止まったり、尋ねたり、再試行したりしません。省いた手順が作るはずだったもの(URLやキーなど)が後の手順で必要になる場合は、プレースホルダーを残し、その名前をこの行に書きます。

| Cursor | Antigravity |
| --- | --- |
| Cursor Automations: ルーチン、`update_state` のルーチン呼び出し、`api2.cursor.sh/automations` のwebhook、ルーチンによる起動、`SendToUser` によるシークレットの要求 | 上記の1行を書いて省きます。 |
| Bugbot | GitHubのPRに付いたBugbotのコメントは通常のレビュースレッドなので、`gh` でトリアージします。Bugbotを開始する手順、待つ手順、設定する手順は省きます。 |
| Cursorのcloud agent | 「subagentのフィールド」のとおり、`environment: "cloud"` は `Workspace: "branch"` または `"share"` に対応します。Cursorのクラウドのダッシュボードやマシンが必要な手順は省きます。 |
| 組み込みのPRツール | `gh pr create` など、手順に書かれているforgeのコマンドを使います。これは省略には当たらないので、上記の行は書きません。 |

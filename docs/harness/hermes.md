# Hermes Agentでpstackを使う

pstackのスキルはCursorの名前を使います。[Hermes Agent](https://github.com/NousResearch/hermes-agent)では、このファイルをセッションごとに一度読み、スキルに出てくるCursorの名前を、以下の表で1つずつ対応付けてください。`<pstack>` は、`skills/` と `docs/` があるフォルダーを指します。Cursorのフィールドに対応する行がなければ、そのフィールドを省き、省いたことを伝えます。ツールのスキーマが拒否するフィールドや値は、決して渡しません。

このリポジトリのスキルは、`hermes skills install sa-kei728/pstack-jp/<name>` でインストールします。指定する名前は、1回につきスキル1つです。クローンからリポジトリ全体を使う場合は、代わりにその `skills/` フォルダーを `config.yaml` の `skills.external_dirs` に追加します。するとHermesは、すべてのスキルをその場所から読み込みます。

Hermesは `disable-model-invocation: true` を無視します。そのため、インストールしたpstackのスキルはすべて、常に挿入されるスキル索引に載り、Hermesが自分の判断で使うことがあります。すべてではなく必要なスキルだけをインストールし、残りは `hermes skills config` で無効にしてください。pstackのdescriptionが文の途中で切れる場合は、`skills.index_desc_limit`(デフォルトは60)を引き上げます。

## ツール

| Cursor | Hermes |
| --- | --- |
| `Task` | `delegate_task`。ワーカーごとに `tasks` の項目を1つ作り、それぞれに `goal`、`context`、任意で `output_schema` を指定します。`action: "steer"`、`"stop"`、`"continue"` で、実行中または終了した子を操作します。 |
| `AskQuestion` | `clarify`。`questions` をリストで渡します。`hermes chat -q`、cron、そのほかの無人実行にはないので、普通のテキストで尋ねるか、自律実行のルールに従います。 |
| todoリストを開く、または手順をtodoリストのツールにコピーする | `todo_list`。遅延読み込みのツールなので、`tool_search` で見つけ、`tool_describe` でスキーマを読み込んでから、`tool_call` を通じて呼び出します。起動時のツール一覧には載っていないため、`tool_search` を経由しないと、「todoリストを開く」という手順は飛ばされてしまいます。 |
| ほかのpstackスキルを実行する(`/name` または「**name** スキル」) | インストール済みのスキルには `skill_view(name)` を使います。または、`<pstack>/skills/<name>/SKILL.md` を `read_file` で読みます。Hermesにはスキル用のスラッシュコマンドがないので、ユーザーに実行を頼むときは「**name** スキルを使って」と書きます。 |
| `Grep`、`Glob` | `search_files`。`target: "content"` または `target: "files"` を指定します。 |
| `/loop` | `cronjob_manage`(遅延読み込みのツールで、`tool_search` を通じて使います)、またはターミナルで `hermes cron add`。 |
| `control-ui` | Web UIには `browser_exec`、デスクトップには `computer_use`。 |
| ファイルを読む、ファイルを編集する、コマンドを実行する | `read_file`、`write_file`、`patch`、`terminal`。`execute_code` は、これらのツールをループで呼び出すPythonを実行します。 |

## subagentのフィールド

| Cursor | Hermes |
| --- | --- |
| `subagent_type: generalPurpose` | 省略します。`delegate_task` の子は1種類だけです。役割は `goal` と `context` に書きます。 |
| `poteto-agent`、`comment-sicko` | Hermesにはエージェントファイルがありません。エージェントのルールを子の `context` に貼り付け、`<pstack>/skills/poteto-mode/worker.md` を指す冒頭の行は残します。 |
| `readonly: true` | 該当するフィールドはありません。指示書に「do not edit files」(ファイルを編集しない)と書き、終了後に `git status` を確認します。 |
| `readonly: false` | デフォルトです。 |
| `environment: "cloud"` | cloud agentはありません。ワーカーを、専用のworktreeでローカルに動かします。`hermes -w` を使うか、呼び出す前に `git worktree add` を実行して指示書にパスを明記します。 |
| `cloud_base_branch: <b>` | 最初に `<b>` をチェックアウトするようワーカーに伝えます。 |
| `run_in_background: true` | 省略します。結果を待ち受ける側がなければ、子はもともとバックグラウンドで動き、結果は後のメッセージとして返ってきます。 |
| `resume` | 子の `subagent_id` を指定して `action: "continue"` を使います。その子自身の会話が再開します。 |
| `file_attachments` | パスを指示書に列挙します。`images` には、子が見る必要のある画像のパスを渡します。 |

Hermesには、ファンアウトの意味を変える制限が4つあります。`swarm`、`arena`、`interrogate` でN個のワーカーを約束する前に読んでください。

- `delegation.oneshot_max_children` は、単発の実行(`hermes chat -q`)での子の数を、デフォルトで2に制限します。それより多く要求すると、ワーカーが1つも始まらないうちに、呼び出し全体が「Delegation budget for this one-shot run is exhausted」で失敗します。ファンアウトの規模を上限に合わせ、実際に動いたワーカーの数を伝えます。
- `delegation.max_concurrent_children` は、並列数をデフォルトで3に制限します。それより多いタスクも、何回かに分けて実行されます。
- `delegation.subagent_auto_approve` はデフォルトでfalseです。そのため、子の中で実行した危険なコマンドは自動的に拒否され、ワーカーは作業が妨げられたと報告してきます。ワーカーには読み取り専用の観点を割り当てるか、信頼できる一括作業であれば、ユーザーにtrueへ設定してもらいます。
- `approvals.single_query_mode` はdenyなので、`-q` で実行したときのメインループも同じように妨げられます。`python -c` のように警告の対象になるコマンドは、そこで失敗します。調査用のコードをファイルに書き、そのファイルを実行します。

## モデル

| Cursor | Hermes |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`(`claude-opus-5-5-xhigh` など) | `delegate_task` には、呼び出しごとのモデルやeffortのフィールドがありません。`config.yaml` の `delegation.provider` と `delegation.model` で固定しない限り、子は親エージェントのモデルを引き継ぎます。 |
| 役割ごとに異なるモデル(`arena` のランナー、`interrogate` のレビュアー) | `advanced-delegation` プラグインが必要です。このプラグインは、モデルのルート(`delegation.backend: model_map`)とプロファイルのルート(`delegation.backend: profile_routes`)を追加します。プラグインがなければ、すべての役割が親エージェントのモデルで動くので、候補の比較やレビューパネルが単一モデルによるものだと伝えます。 |
| `auto` または `inherit-parent` | デフォルトです。モデルを指定せずに起動します。 |
| `pstack-models.mdc` ルール、`~/.cursor/rules/pstack-models.mdc` | `~/.agents/pstack-models.md`。pstackがほかのハーネスですでに使っているパスです。Hermesはこれをセッションに読み込まないので、スキルが役割のモデルを必要とするときに読みます。 |
| `<model> <effort>` 形式の役割の値 | `claude-opus-5-5[1m]` のようなHermesのモデルID。ルートが設定されていなければ `inherit-parent`。 |

## setup-pstack

次の点を変えて、手順に従います。

- 検出。`hermes config get` で `config.yaml` の `model.default` と `delegation` ブロックを読むか、`hermes model` で選択画面を開きます。`advanced-delegation` がインストールされていなければ、すべての役割でルートは1つなので、各行に `inherit-parent` と書き、その理由をコメントに書きます。
- 書き込み。`~/.agents/pstack-models.md` を書き込みます。コメント行、`# defaults: 3` の行、役割ごとの1行を残します。役割の行は、決して `AGENTS.md`、`CLAUDE.md`、`config.yaml` に書き込みません。
- `config.yaml` は決して手で編集しません。`hermes config set <key> <value>` を使います。

## パス

| Cursor | Hermes |
| --- | --- |
| `.cursor/skills/`、`~/.cursor/skills/` | `$HERMES_HOME/skills/<category>/<name>/`。`$HERMES_HOME` は `~/.hermes` または `~/.hermes/profiles/<name>/` です。`skills.external_dirs` に列挙した共有フォルダーも読み込まれます。 |
| `.cursor/rules/*.mdc`、常に適用されるルール | プロジェクトの `AGENTS.md`、`.hermes.md`、または `CLAUDE.md`。Hermesが `.mdc` ファイルを読むことはありません。 |
| リポジトリ内のスキル | `<root>/.hermes/skills/` と `<root>/.agents/skills/`。`hermes skills trust <root>` を実行した後にだけ読み込まれます。 |
| `~/.cursor/plugins/`、`.cursor-plugin/plugin.json` | `$HERMES_HOME/plugins/`。`hermes plugins install` でインストールします。このリポジトリのルートにある `plugin.json` は、Hermesのプラグインではありません。 |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | そのファイルがあれば `<pstack>/<path>`。ローカルのコピーを読み、決して取得しに行きません。ユーザーがリンクを必要としているときは、URLを伝えます。 |
| `~/.cursor/projects/<slug>/agent-transcripts/` にあるtranscript | `$HERMES_HOME/state.db`。全文検索ができるSQLiteのストアです。遅延読み込みのツール `session_search` で読むか、`hermes sessions list` と `hermes sessions export <id>` で読みます。 |

## Cursor専用の機能

Hermesには、Cursor Automations、Bugbot、Cursorのcloud agent、組み込みのPRツールがありません。手順でこれらが必要になったら、返信に `Skipped in Hermes: <step>. <reason>.` と1行書き、次の手順に進みます。止まったり、尋ねたり、再試行したりしません。省いた手順が作るはずだったもの(URLやキーなど)が後の手順で必要になる場合は、プレースホルダーを残し、その名前をこの行に書きます。

| Cursor | Hermes |
| --- | --- |
| Cursor Automations: ルーチン、`update_state` のルーチン呼び出し、`api2.cursor.sh/automations` のwebhook、ルーチンによる起動、`SendToUser` によるシークレットの要求 | 上記の1行を書いて省きます。繰り返しのジョブは `cronjob_manage`、イベントをきっかけとする実行はHermesのwebhookルートに当たりますが、どちらもルーチンではありません。 |
| Bugbot | GitHubのPRに付いたBugbotのコメントは通常のレビュースレッドなので、手順に書かれているforgeのコマンドでトリアージします。PRにBugbotのチェックもコメントもない場合は、Bugbotを開始する手順、待つ手順、設定する手順を省きます。 |
| Cursorのcloud agent | 「subagentのフィールド」のとおり、`environment: "cloud"` はローカルのworktreeに対応します。ダッシュボードの状態や専用のマシンなど、cloud agentそのものが必要な手順は省きます。 |
| 組み込みのPRツール | `gh pr create` など、手順に書かれているforgeのコマンドを使います。これは省略には当たらないので、上記の行は書きません。 |

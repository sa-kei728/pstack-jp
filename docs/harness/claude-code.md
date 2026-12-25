# Claude Codeでpstackを使う

pstackのスキルはCursorの名前を使います。Claude Codeでは、このファイルをセッションごとに一度読み、スキルに出てくるCursorの名前を、以下の表で1つずつ対応付けてください。`<pstack>` は、`skills/` と `docs/` があるフォルダーを指します。Cursorのフィールドに対応する行がなければ、そのフィールドを省き、省いたことを伝えます。ツールのスキーマが拒否するフィールドや値は、決して渡しません。

## ツール

| Cursor | Claude Code |
| --- | --- |
| `Task` | `Agent` |
| `AskQuestion` | `AskUserQuestion`。`-p` モードにはないので、普通のテキストで尋ねます。 |
| todoリストを開く、または手順をtodoリストのツールにコピーする | セッションに `TodoWrite` があれば使います。なければ、リストを返信の中に置き、フェーズごとに更新します。 |
| ほかのpstackスキルを実行する(`/name` または「**name** スキル」) | `<pstack>/skills/<name>/SKILL.md` を `Read` で読み、それに従います。`Skill` ツールは、pstackのほとんどのスキルを拒否します。ユーザーに入力を頼むときは、`/pstack:<name>` と書きます。 |
| `Grep`、`Glob` | セッションに `Grep` や `Glob` がなければ、`Bash` で `rg` を使います。 |

## subagentのフィールド

| Cursor | Claude Code |
| --- | --- |
| `subagent_type: generalPurpose` | `subagent_type: "general-purpose"` |
| `poteto-agent`、`comment-sicko` | `pstack:poteto-agent`、`pstack:comment-sicko` |
| `poteto-agent` のファイルにある `model:` の行 | Cursorのslugが入っています。`pstack:poteto-agent` を起動するすべての `Agent` 呼び出しで、「モデル」の表に従って対応付けた `model` と `effort` を渡し、このslugがAPIに決して届かないようにします。 |
| `readonly: true` | `subagent_type: "Explore"`。`Bash` は使えるままなので、指示書にも「do not edit files」(ファイルを編集しない)と書き、終了後に `git status` を確認します。 |
| `readonly: false` | `general-purpose`。セッションのMCPサーバーを保持します。 |
| `environment: "cloud"` | `isolation: "worktree"`。ワーカーがチェックアウトするブランチまたはコミットを明示します。 |
| `environment: "local"` | 省略します。 |
| `cloud_base_branch: <b>` | 最初に `<b>` をチェックアウトするようワーカーに伝えます。 |
| `run_in_background: true` | 省略します。subagentはデフォルトでバックグラウンドで動き、終了すると通知します。 |
| `resume` | 新しいエージェントを起動し、前回の結果を指示書に貼り付けます。 |
| `file_attachments` | パスを指示書に列挙します。 |

## モデル

| Cursor | Claude Code |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`(`claude-opus-5-5-xhigh` など) | `model: "opus"` と `effort: "xhigh"`。`model` に指定できるのは `opus`、`sonnet`、`haiku`、`fable` だけです。`-fast` は外します。 |
| `gemini-*` など、Claude以外のslug | エージェントがセッションのモデルで動くよう `model` を省略し、そのことを伝えます。 |
| `auto` または `inherit-parent` | `model` を省略します。 |
| `pstack-models.mdc` ルール、`~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/pstack-models.md`。Claude Codeは新しいセッションのたびにこのファイルを読み込むので、役割の行はすでにコンテキストに入っています。入っていなければ、ファイルを読みます。ファイルまたは役割の行がなければ、スキルのデフォルトのslugを使います。 |
| `<model> <effort>` 形式の役割の値(`opus high` など) | `model: "opus"` と `effort: "high"`。 |

## setup-pstack

Claude Codeは、`~/.claude/rules/` にあるすべての `.md` ファイルを新しいセッションのたびに読み込みます。そのため、`setup-pstack` はルールをここに書き込みます。次の点を変えて、手順に従います。

- 検出。検出されるモデルは、`Agent` ツールのスキーマに載っている `model` の値で、それぞれに `effort` の値から選んだeffortを付けます。実際のモデルは、`opus xhigh` のように `<model> <effort>` の形式で書きます。effortは最後のトークンなので、予算の手順は書かれているとおりに機能します。
- デフォルト。デフォルトの各slugを、上の行に従って対応付けます。`claude-opus-5-5-xhigh-fast` は `opus xhigh`、`claude-opus-5-5-high-fast` は `opus high`、`claude-fable-5-2-high` は `fable high`、`gemini-4-neon-xhigh` は `inherit-parent` です。
- 書き込み。`~/.claude/rules/pstack-models.md` を、frontmatterなしで書き込みます。続けて、コメント行、`# budget` の行、手順5で決めた役割ごとに1行を書きます。ファイル全体を上書きします。役割の行は、決して `CLAUDE.md` や `AGENTS.md` に入れません。

## パス

| Cursor | Claude Code |
| --- | --- |
| `.cursor/skills/`、`~/.cursor/skills/` | `.claude/skills/`、`~/.claude/skills/` |
| `~/.cursor/plugins/`、`.cursor-plugin/plugin.json` | `~/.claude/plugins/`、`.claude-plugin/plugin.json` |
| `.cursor/rules/*.mdc`、常に適用されるルール | `CLAUDE.md`。`CLAUDE.md` がなければ `AGENTS.md`。Claude Codeが `.mdc` ファイルを読むことはありません。モデルのルールは例外です。「モデル」を参照してください。 |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | そのファイルがあれば `<pstack>/<path>`。プラグインには、スキル、`docs/guide/`、`README.md` が同梱されています。ローカルのコピーを読み、決して取得しに行きません。ユーザーがリンクを必要としているときは、URLを伝えます。 |
| `~/.cursor/projects/<slug>/agent-transcripts/` にあるtranscript | `~/.claude/projects/<slug>/<session>.jsonl`。slugは、ワークスペースのパスに含まれる `/` と `.` をそれぞれ `-` に変えたものです。たとえば `/Users/you/proj` は `-Users-you-proj` になります。このフォルダーの直下にある最も新しい `.jsonl` が、現在のセッションです。その `<session>/subagents/` フォルダーに、subagentのtranscriptがあります。読むのは、このワークスペースのフォルダーだけです。 |

## Cursor専用の機能

Claude Codeには、Cursor Automations、Bugbot、Cursorのcloud agent、組み込みのPRツールがありません。手順でこれらが必要になったら、返信に `Skipped in Claude Code: <step>. <reason>.` と1行書き、次の手順に進みます。止まったり、尋ねたり、再試行したりしません。省いた手順が作るはずだったもの(URLやキーなど)が後の手順で必要になる場合は、プレースホルダーを残し、その名前をこの行に書きます。

| Cursor | Claude Code |
| --- | --- |
| Cursor Automations: ルーチン、`update_state` のルーチン呼び出し、`api2.cursor.sh/automations` のwebhook、ルーチンによる起動、`SendToUser` によるシークレットの要求 | 上記の1行を書いて省きます。 |
| Bugbot | GitHubのPRに付いたBugbotのコメントは通常のレビュースレッドなので、手順に書かれているforgeのコマンドでトリアージします。PRにBugbotのチェックもコメントもない場合は、Bugbotを開始する手順、待つ手順、設定する手順を省きます。 |
| Cursorのcloud agent | 「subagentのフィールド」のとおり、`environment: "cloud"` はworktreeに対応します。ダッシュボードの状態や専用のマシンなど、cloud agentそのものが必要な手順は省きます。 |
| 組み込みのPRツール | `gh pr create` など、手順に書かれているforgeのコマンドを使います。これは省略には当たらないので、上記の行は書きません。 |

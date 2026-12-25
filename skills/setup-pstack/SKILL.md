---
name: setup-pstack
description: "pstackがロールごとに使うモデルと推論予算を設定する。利用できるモデルを検出し、スキルのデフォルトを上書きする常時適用のルールを書き込む。/setup-pstack、「pstackのモデルを設定して」(\"configure pstack models\")、「pstackの予算」(\"pstack budget\") といった依頼や、pstackが使うモデルを変えたいときに使う。"
---

# Setup pstack

pstackのモデル設定を、1ロールにつき1モデルで書き込む。

- **Cursor:** `~/.cursor/rules/pstack-models.mdc`。常時適用のルール。
- **Claude Code:** `~/.claude/rules/pstack-models.md`。Claude Codeは `~/.claude/rules/` にあるすべてのファイルを、新しいセッションごとに読み込む。
- **そのほかのすべてのハーネス**(Codex、Pi、OpenCodeなど): `~/.agents/pstack-models.md`。これらのハーネスは自分ではこのファイルを読み込まないので、pstackのスキルがモデルを選ぶときに読む。

以下で「設定ファイル」と書いたときは、使っているハーネスのファイルを指す。Claude Codeでそのファイルがなければ、代わりに `~/.agents/pstack-models.md` を読む。このスキルの古い版はそこに書き込んでいた。

## Model values outside Cursor

pstackのデフォルトは、`claude-opus-5-5-high-fast` のようなCursorのslugである。slugは、モデルのファミリー、バージョン、effort、速度を1つの名前にまとめたものである。ほかのハーネスには、それぞれ独自のモデルの呼び方がある。そのためCursor以外では、実際のモデルを指す値を、subagentツールが受け取る形で書く。手順5のデフォルトも含め、このスキルに出てくるslugはすべて次の規則で対応付ける。

- ファミリーとeffortを保つ。slugは、同じファミリーのうちツールが実行できる最も近いモデルにする。effortのトークンは、ツールのeffort設定に入れる。`-fast` のように、ツールで設定できないものは落とす。
- ツールがモデルとeffortを別々のフィールドで受け取るなら、値を `<model> <effort>` と書く。Claude Codeの `Agent` ツールは、`model` にファミリーのエイリアス(`opus`、`sonnet`、`haiku`、`fable`)を、`effort` にレベルを受け取り、Cursorのslugは拒否する。したがって、`claude-opus-5-5-xhigh-fast` は `opus xhigh`、`claude-opus-5-5-high-fast` は `opus high`、`claude-fable-5-2-high` は `fable high` になる。
- ツールにeffort設定がなければ、モデルだけを書く。手順3の予算はその値を変えない。
- Claude Codeでの `gemini-*` のslugのように、ツールが実行できないファミリーのslugは `inherit-parent` にする。

effortは最後のトークンなので、手順3の予算は書かれているとおりにそれを動かせる。以下の手順で「slug」とある箇所は、使っているツールの形での値と読み替える。値とデフォルトの比較は、両方を対応付けてから行う。`-fast` のslugとGeminiのレベルに関する規則は、Cursorのslugだけに適用する。

## Steps

### 1. Detect available models

このセッションでsubagentに渡せるモデルのslugを列挙する(Cursorの `Task`、Claude Codeの `Agent`、OpenCodeの `task`、Codexの `spawn_agent`)。これが信頼できる情報源である。ユーザーのモデルを一覧表示するコマンドもハーネスにあるなら、漏れを防ぐためにそちらを優先する(たとえば `opencode models` や `pi --list-models`)。1つも検出できなければ、使えるslugを貼り付けてもらうようユーザーに頼む。利用できると確認していない実在モデルのslugは決して書かない。エイリアスの `inherit-parent` と `auto` は、検出されるslugではないが常に有効である。Cursor以外では、検出された値とは、subagentツールが受け付ける各モデルと、そのモデルが受け付ける `xhigh` 以下の各effortレベルとの組み合わせを指す。Claude Codeでは、`Agent` ツールのスキーマにある `model` と `effort` の値がそれに当たる。

### 2. Load current state

デフォルトのロールとモデルの対応は、下の手順5に示すルールの形のとおりである。設定ファイルがすでにあれば読み込み、`# budget` の行とロールの値を現在の選択として扱う。なければ、このデフォルトから始める。`hardest tasks`、`architect runners`、`reflect tooling`、`why investigators` のように、手順5にないロールの行は廃止されたロールのものなので、削除する。

以前のデフォルトは、パネルの枠に別のGeminiモデルを、その後 `gemini-4-neon-high` を置いていた。そのため、どの設定ファイルでも、パネルのロール(`arena runners`、`arena cross-judge pool`、`interrogate reviewers`)にある `gemini-4-neon-high` の項目、または `gemini-4-neon-*` 以外の `gemini-4-*` の項目は、古いデフォルトである。それぞれ `gemini-4-neon-xhigh` に置き換える。それ以外のレベルのGemini 4 Neonの項目はユーザーの選択なので残す。どの項目を置き換えたかをユーザーに伝える。

`# defaults: 3` の行がない設定ファイルは、古いセットアップで作られたものである。そのセットアップはすべてのロールに行を書いていたので、値の一部は選択ではなく古いデフォルトである。手順3の前に、次の値を置き換える。

- `arena cross-judge pool` のリストが、`claude-fable-*` の項目1つ、`claude-opus-*` の項目1つ、`gemini-*` の項目1つだけで構成されているなら(順序は問わない)、手順5にあるこのロールのリストに置き換える。FableとOpusは同じベンダーなので、Fableの項目が判定役になれるのは、Opusの項目もなれる場合だけだった。
- `# budget: unlimited` の行は `large` にする。`xhigh` を超えて動くロールはないためである。
- 設定ファイルに `# defaults: 2` の行もなければ、`grok-*` に一致するslugを古いslugとみなす。`feature, refactoring`、`bug-fix`、`perf-issue`、`hillclimb`、`swarm workers` にある古いslugは、手順5にあるそのロールのデフォルトに置き換える。パネルのロール(`arena runners`、`arena cross-judge pool`、`interrogate reviewers`)で、リストが `claude-opus-*` の項目1つと古いslug 1つだけで構成されているなら(順序は問わない)、手順5にあるそのロールのリストに置き換える。それ以外のリストでは、古いslugをそれぞれ `claude-opus-5-5-high-fast` にする。

ほかの値はすべてユーザーの選択なので残す。ほかのロールにある古いslugや、すべての `inherit-parent` と `auto` の値も含む。どの値を置き換えたかをユーザーに伝える。

Cursor以外でも、設定ファイルに、ツールが実行できないCursorのslugが残っていることがある。上の置き換えを済ませてから、それぞれを Model values outside Cursor に従って対応付ける。どの値を対応付けたかをユーザーに伝える。

### 3. Budget, map, and confirm

**(a) 予算を尋ねる。** 自由記述よりも、構造化された質問ツール(Cursorの `AskQuestion`、Claude Codeの `AskUserQuestion`、OpenCodeの `question`)を優先する。次の3つの選択肢をこのラベルのとおりに提示し、ルールに現在の予算が記録されていればそれも伝える。ルールがなければ、`large` がスキルのデフォルトと一致することを伝える。

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**(b) 予算を適用する。** スキルのデフォルトから作業用の表を作る。再実行の場合は、ファミリー、リスト、エイリアス(`inherit-parent`、`auto`)を変更してあるロールをそのまま保つ。ファミリーは **arena** スキルの Phase A の定義に従うので、Fableは独立したファミリーである。各ロールには目標effortがあり、これはデフォルトのeffortを予算に応じて動かしたものである。`xhigh` > `high` > `medium` > `low` という段階の上で、`large` はそのまま、`medium` は1段下げ、`small` は2段下げる。`xhigh` を超えて動くロールはなく、目標が最下段に達したらそこに留まる。ほとんどのデフォルトは `xhigh` で、各予算のラベルはそれらがどこに落ち着くかを示している。パネルの項目も含め、ロールにある実在モデルのslugすべてについて、effortのトークンをそのロールの目標に設定する。effortのトークンは最後のトークン、または末尾が `fast` ならその1つ前のトークンである。結果が検出済みのslugでなければ、同じファミリーの検出済みslugのうち、目標以下で最もeffortが高いものを使う。それもなければ、そのロールを選択が必要なものとして印を付ける。`inherit-parent` と `auto` は変わらない。したがって、`medium` では `claude-opus-5-5-xhigh-fast` が `claude-opus-5-5-high-fast` に、`claude-opus-5-5-high-fast` が `claude-opus-5-5-medium-fast` になり、`small` ではそれぞれ `claude-opus-5-5-medium-fast` と `claude-opus-5-5-low-fast` になる。Opus 5.5は常に `-fast` のslugで動かすので、Opus 5.5の値はすべて `-fast` で終わる。Fable 5.2とGeminiにはfastのslugがないので、決して書かない。Gemini 4 Neonのslugは `low` から `xhigh` までで、`max` や `fast` のslugはない。そのため、この枠は最上位のslugである `gemini-4-neon-xhigh` で動かす。パネルのロールにあるGemini 4 Neonの項目には独自の目標があり、`xhigh` を予算に応じて動かしたものになる。したがって、`large` は `gemini-4-neon-xhigh` のまま、`medium` は `gemini-4-neon-high`、`small` は `gemini-4-neon-medium` を書く。

**(c) ロールを見せて確認する。** すべてのロールをモデルとともに示し、検出された集合にない実在モデルのslugには、選択が必要だという印を付ける。手順2で削除した行もすべて挙げる。このまま受け入れるか、特定のロールを変えるかを尋ねる。選択肢には、検出済みモデルのうち `xhigh` 以下のものと、`inherit-parent` および `auto`(どちらも、そのロールを親チャットのモデルで動かすという意味。AutoのユーザーはこれでAutoのままにできる)を出す。自由記述よりも構造化された質問ツールを優先する。パネルのロール(arena runners、interrogate reviewers)では値がリストになり、エイリアスも含めて1項目につきsubagentが1つ動くので、リストの長さが個数を決める。`arena cross-judge pool` もリストだが、Arenaが動かす判定役は1つである。親とは別のベンダーの値だけをリストの順に試すので、優先したい順に並べる。FableとほかのClaudeモデルは同じベンダーである。`inherit-parent` や `auto` の値が判定役になることはない。`swarm workers` は、競争や比較でアームごとに別のモデルを割り当てる場合を除き、すべてのワーカーのデフォルトモデルである。

### 4. Validate

書き込む実在モデルのslugは、すべて検出された集合に含まれ、`xhigh` 以下でなければならない。`inherit-parent` と `auto` は常に合格とする。選ばれた実在モデルのslugが利用できなければ、止まってもう一度尋ねる。Cursor以外では、subagentツールがそのモデルとeffortを受け付け、effortが `xhigh` 以下であれば、実際のモデルを指す値は合格とする。Cursorのslugは、ツールが受け付ける場合だけ合格とする。

### 5. Write the rule

設定ファイルに、`# defaults: 3` の行、選ばれたラベルとそのラベルが示すeffortを書いた `# budget` の行、ロールごとの1行を書き込む。ロールのラベルは poteto-mode が使うものと同じにする。Cursorでは、下のfrontmatterを `alwaysApply: true` とともに含める。ほかのハーネスでは、frontmatterなしで設定ファイルを書く(最初の `#` の行から始める)。再実行しても結果が変わらないように、ファイル全体を上書きする。形は次のとおり。

```
---
description: pstack per-role model choices (overrides skill defaults)
alwaysApply: true
---
# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: large (xhigh)
feature, refactoring: claude-opus-5-5-xhigh-fast
bug-fix: claude-opus-5-5-xhigh-fast
perf-issue: claude-opus-5-5-xhigh-fast
hillclimb: claude-opus-5-5-xhigh-fast
judgment and prose: claude-opus-5-5-xhigh-fast
arena runners: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
arena cross-judge pool: claude-opus-5-5-high-fast, gemini-4-neon-xhigh
swarm workers: claude-opus-5-5-high-fast
interrogate reviewers: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
```

Cursor以外では、Model values outside Cursor に従って対応付けた値を書く。subagentを起動するチャットが値の渡し方を分かるように、2行目のコメントの後にコメントを1行加える。Claude Codeで予算が `large` の場合、ファイルは次のようになる。

```
# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# A value `<model> <effort>`, such as `opus high`, is the subagent tool's model and effort. Pass both on every spawn.
# defaults: 3
# budget: large (xhigh)
feature, refactoring: opus xhigh
bug-fix: opus xhigh
perf-issue: opus xhigh
hillclimb: opus xhigh
judgment and prose: opus xhigh
arena runners: fable high, opus high, inherit-parent
arena cross-judge pool: opus high, inherit-parent
swarm workers: opus high
interrogate reviewers: fable high, opus high, inherit-parent
```

### 6. Confirm

どのファイルに書き込んだかをユーザーに伝える。CursorとClaude Codeでは、新しいセッションから適用される。ほかのハーネスでは、pstackのスキルがモデルを選ぶときに `~/.agents/pstack-models.md` を読む。このスキルを再実行すると設定が更新される。

### 7. Offer a verification skill (optional)

証明のために実際のアプリを動かす手段(`verify-*` スキル、または既存のハーネス)がプロジェクトにあるかを調べる。なければ、一度だけ提案する。「プロジェクト専用の検証スキルを作りますか? エージェントがユーザーと同じようにアプリを操作し、変更が動くことを証明できるようになります。/create-verification-skill で生成できます。」承諾されたら `/create-verification-skill` を呼び出す(pstackがワークスペース、ユーザー、プラグインのどこにインストールされていても解決される)。断られたら、無理に勧めず先へ進む。

### 8. Offer a formal verification skill (optional)

プロジェクトに形式検証スキル(モデル検査器、証明、そのほかの検証器をコードに対して実行するプロジェクトのスキル)がすでにあるかを調べる。なければ、一度だけ提案する。「形式検証スキルを作りますか? コードの重要な性質が、テストの届くケースだけでなく、範囲内のすべてのケースで成り立つことをエージェントが証明できるようになります。/create-formal-verification-skill で生成できます。」承諾されたら `/create-formal-verification-skill` を呼び出す(pstackがワークスペース、ユーザー、プラグインのどこにインストールされていても解決される)。断られたら、無理に勧めず先へ進む。

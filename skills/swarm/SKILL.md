---
name: swarm
description: "N個のワーカーを並列に展開し、すべての結果を回収して、1つの報告にまとめて返す。/swarm、「これを swarm して」('swarm this')、「手分けして並列で調べて」といった依頼や、並列での網羅、競争、耐久テスト、探索に使う。"
disable-model-invocation: true
---

# Swarm

## Start

何かを起動する前に、フェーズごとに1項目を入れた todolist を作る。

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. 完了条件と、swarm が返さなければならない成果物または報告を明記する。
2. 形を選ぶ。範囲を分割して分担する、同一のブリーフで N 個のワーカーを競わせる、または両方を組み合わせる。競争型または混合型では、起動する前に `first pass`、`rank all`、`best-of` のどれを使うかを宣言する。
3. ワーカーのモデルを、pstack の設定ファイル(Cursor では `~/.cursor/rules/pstack-models.mdc`、Claude Code では `~/.claude/rules/pstack-models.md`、ほかのハーネスでは `~/.agents/pstack-models.md`)の `swarm workers` の行から選ぶ。ファイルまたはその行がなければ、`claude-opus-5-5-high-fast` を使う。`auto` または `inherit-parent` の場合は `model` を省略し、ワーカーを親エージェントのモデルで動かす。subagent ツールが slug を拒否したら、既定値を使い、そのことを伝える。既定値も拒否されたら、エラーメッセージまたはハーネスのモデル一覧から、同じファミリーで最も近い有効な slug を使う。モデルどうしを競わせるときは、各枠のモデルを最初に明示する。各 subagent の推論レベルは、**poteto-mode** スキルの Subagents セクションに従い、仕事に合わせて選ぶ。
4. ワーカーが書き込みをするときは、それぞれに専用の書き込み先を与える。ワーカーがコミットを検証または測定するときは、各ブリーフに正確な SHA を書く。測定のブリーフには、方法(サンプル数、1サンプルが何を指すか、順序)も書く。ワーカーは、その両方を結果に記録する。

## Phase B: Fan out

N 個のワーカーすべてを、1つのメッセージで起動する。`subagent_type: generalPurpose`、`environment: "cloud"`、`run_in_background: true` と、手順3で選んだモデルを指定する。`auto` または `inherit-parent` の場合、モデルは指定しない。`environment: "local"` は、ワーカーがユーザーのコンピューター上にあるものへのアクセスを必要とするときだけ使う。

ワーカーが、プッシュ済みの既定以外のブランチから始めなければならないときは、`cloud_base_branch` を渡す。

**ほかのハーネス。** これらのパラメーターは Cursor の `Task` ツールのもので、`environment: "cloud"` は Cursor のクラウドエージェントを動かす。別のハーネスでは、そのハーネスの subagent ツールを使う。Claude Code では `Agent`(`subagent_type: general-purpose`)、OpenCode では `task`(`subagent_type: general`)、Codex では `spawn_agent` である。そこではワーカーがローカルで動くので、それぞれに専用の worktree または出力パスを与える。ブリーフとモデルはそのまま使う。ツールにないパラメーターは外す。拡張機能のない Pi のように、ハーネスに subagent ツールがなければ、ワーカーの仕事を自分で1つずつ順に実行する。

どのブリーフも、それだけで完結させる。目標、範囲、担当する正確な区分または競争の枠、検証方法、報告する内容を含める。報告では、`PASS`、`ISSUES`、`BLOCKED` のいずれかを証拠とともに使う。欠陥を証明できるワーカーは `ISSUES` と報告し、最初の1つだけでなく、証明できる問題をすべて挙げる。

ワーカーが脱落したら、N-1 で続行し、そのことを記録する。

## Phase C: Aggregate

最終結果を読む。ブリーフで指定された SHA と方法を記録していない結果は捨て、そのワーカーを1回だけ起動し直す。2回目も記録がなければ、欠落として記録する。欠落は合格とは数えない。網羅が目的なら、必要なすべての区分に結果がなければならない。競争なら、最初に宣言した選択ルールを適用する。first pass、rank all、best-of のいずれかを使う。ワーカーの生の出力をそのまま貼り付けない。

## Phase D: Report

チャット内で、1つにまとめた報告を返す。結果の表、問題ごとの1行の説明、欠落や脱落、競争の場合はそのルールを含める。

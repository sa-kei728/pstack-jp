---
name: show-me-your-work
description: "長時間の作業や無人の作業について、後からレビューできる決定の記録を残す。1行に1つの決定(何を、なぜ、証拠、結果)を書くTSVログである。デフォルトではローカルに置き、レビュアーが結果を信頼するために記録を必要とするときはコミットする。/show-me-your-work、「作業の記録を残して」「判断の経緯を後で確認できるようにして」といった依頼、自律的な実行や複数フェーズの実行、席を外したユーザーが後でレビューする作業で使う。"
disable-model-invocation: true
---

# Show me your work

正となるログを1つだけ持つ。

## The format

TSVファイル1つに、1行につき1つの決定を書く。セルは1行に収める。証拠は文章ではなくポインターで示す。

新しいログを始めるときは、`references/decision-log-template.tsv`(ヘッダー行)をコピーする。列は次のとおり。

- **ts.** ISO8601形式のタイムスタンプ。
- **phase.** フェーズまたは作業の流れ。
- **decision.** 何を選んだか、または何をしたかを1行で書く。
- **why.** 理由を平易な言葉で書く。原則に基づく判断なら、専門用語のタグではなく普通の言葉で述べる。
- **evidence.** それを証明するリンクまたはパス。コミットSHA、PR番号、`file:line`、または成果物、トレース、スクリーンショットのパス。段落は決して書かない。
- **result.** 結果または条件の状態。`tests green`、`reverted`、`pixel-diff 0`、`INCONCLUSIVE`、`open` など。

次の例は、レビュアーが一目で読めるように平易な言葉で書いてある。

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	harness	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	widget	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Logging a row

各項目は、自分がしたことを同僚に話すように書く。平易な言葉で具体的な行動を書き、AIらしい言い回しや抽象的な専門用語は使わない(**unslop** スキルはログの文章にも適用する)。

ヘルパーの `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>` を使う。`ts` を記録し、初回にはヘッダーを書き、紛れ込んだタブや改行を取り除き、`=`、`+`、`-`、`@` で始まるセルの先頭に単一引用符を付ける。素の `printf` で行を追記してもよいが、セルの内容が生成されたテキストやユーザーの入力に由来するなら、同じ文字に注意する。

すべての行動ではなく、決定点とチェックポイントを記録する。選んだ分岐、完了した単位とその検証結果、方針転換やrevertとそのきっかけ、表面化した障害、修正したゲートである。ループの実行では、1回の反復につき1行とする。些細なことや自明なことは省く。

1回の実行とは、1つのエージェントの会話を指し、後続のターンやその会話の要約も含む。引き継ぎ、交代したエージェント、新しいチャットは、新しい実行の始まりとなる。すでに行があるログに実行が追記するとき、その最初の行のphaseは `start` とする。別の実行の `start` 行より後に初めて書く行も同じである。そのため、後のターンでログに戻ってきた実行は、まずログの末尾の行を読み、前回以降に別の実行が書き込んでいないかを確かめる。`start` 行には、それより前の行のうちこの実行が書いていないものの `ts` の範囲を記し、evidenceにはエージェントIDなど、この実行を特定するものを記す。phaseの `start` をほかの用途に使わない。

## Where it lives

デフォルトでは、ログは作業用の成果物であり、コミットしない。作業ディレクトリの `decisions.tsv` に置き、複数の作業が同時に走るときは `.audit/<task-slug>.tsv` に置いて、gitには含めない。

コミットするのは、レビュアーが結果を信頼するために記録を必要とするほど、作業が意欲的な場合だけにする。

## Rules

- 追記のみとする。間違った判断には、それに取って代わる新しい行を加える。履歴は決して編集も削除もしない。
- 手作業による一度きりの証拠よりも、コミット済みのスクリプトが生成した証拠を優先する(原則スキル **encode-lessons-in-structure**)。

## Audit the log against the transcript

実行の終わりに、結果を返す前に、ログが事実を伝えているかを確かめる。この実行のtranscriptを、アクティブなワークスペースのセッションディレクトリから読む。Cursorでは、システムプロンプトが示す `agent-transcripts/` ディレクトリである。Claude Codeでは `~/.claude/projects/<slug>/`(ワークスペースのパスのうち英字と数字以外の文字をすべて「-」に変えたもの)、Piでは `~/.pi/agent/sessions/--<slug>--/`、Codexでは `~/.codex/sessions/` のファイルのうち、最初の行の `payload.cwd` がワークスペースのパスと等しいものである。全プロジェクトのディレクトリをまたいでglobしない。無関係な非公開のチャットまで読むことになる。この実行の行を、実際に起きたことと順に突き合わせる。この実行の行が続く各区間は、この実行の `start` 行のいずれか、またはこの実行がログを作ったなら最初の行から始まり、別の実行の次の `start` 行で終わる。

- すべての行が、実際の決定または行動に対応していることを確かめる。
- 各行の証拠がたどれて、行の主張どおりのものを示していることを確かめる。
- 作業を形づくったのに記録されていない分岐、方針転換、断念したアプローチは欠落である。追加する。

直すのはログであり、話の筋ではない。監査では、でっち上げられた行であっても、行の編集や削除は決してしない。行が実際の決定も実際の行動も記録していないとき、または主張や証拠が間違っているときは、実際に起きたことと、たどれるポインターを書いた、取って代わる行を加える。この監査では、この実行の区間の外にある行は確認しない。この実行自身の作業によって、そうした行の間違いが分かった場合は、ほかの間違った判断と同じように、取って代わる行を加える。

## Cross-model review of the trail

結果を返す前に、作業をしたモデルとは別のベンダーのモデルでsubagentを起動する。自己レビューでは代わりにならない。このsubagentは監査記録と実行のtranscriptを読み、ユーザーが注意を払うべき点を指摘する。作業のやり直しではなく、最善でない点や危険な点を洗い出すためのものである。各subagentの推論レベルは、**poteto-mode** スキルの Subagents セクションに従い、仕事に合わせて選ぶ。

- 証拠が弱い、または証拠がないまま記録された決定。
- 省かれた検証手順、またはtranscriptに証明がないのに実施したと主張している検証手順。
- 振り返ると危険に見える選択(時期尚早、範囲の拡大、症状を覆い隠すだけの対処)。
- ざっと目を通すだけではユーザーが見落とす欠落。

記録を残した実行の返信は、必ず "Attention" セクションで終える。最初にレビュアーのモデルを単独の行で書き(`reviewed by <model>`)、続けて指摘を、それぞれ具体的な行や場面を示しながら列挙する。"No flags" は有効な値である。モデル名の省略は認めない。

## Reviewing the trail

上から下へ読み、証拠のポインターをたどり、抜き取りで確かめる。コミットされたTSVは、GitHubでは表として表示される。ターミナルでは `column -s$'\t' -t decisions.tsv` で表示できる。

## Composing this skill

ほかのスキルは、独自の監査記録を作らず、このスキルに任せる。名前で参照し、フォーマットの管理はこのスキルに委ねる。列の説明を繰り返さない。

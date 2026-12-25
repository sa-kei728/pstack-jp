# 原則名で方向を修正する

pstackには24の原則が、それぞれ独立したスキルとして入っています。`/poteto-mode` は、複数ステップのタスクを始めるたびに原則の索引を読み、そのタスクに当てはまるものを適用します。返信では、適用した原則の名前を、それによって変わった判断とあわせて示します。

原則は自分で呼び出すものではありません。名前を使って方向を修正します。どの名前も、エージェントがすでに読んだ完全なルールを指しています。そのため、長い指示を一段落書くよりも、ひと言のほうが正確に作業の向きを変えられます。

## 実際の使い方

たとえば、エージェントが既存の3つのアダプターの上に、さらに新しいアダプターを継ぎ足そうとしているとします。

```text
subtract before you add を適用して。まず使われなくなったアダプターを削除して、それから残ったものを設計して。
```

ビルドが通ったことを根拠に、成功したと主張しているとします。

```text
prove it works を適用して。実際のインポート処理を動かして、書き込まれたレコードを見せて。
```

並列に進む2つの試行が、同じブランチに書き込もうとしているとします。

```text
separate before serializing shared state を適用して。試行ごとに専用のworktreeを用意して、ロックは使わないで。
```

どのひと言も、背後にあるルールが具体的だからこそ効きます。それでもエージェントは、そのルールでどの判断が変わったのかを返信で述べなければなりません。原則を引用しているのに、それに伴う判断が書かれていなければ、エージェントはルールの名前を挙げただけで、適用していません。

## 24の原則の概要

中核の原則は、どこまで作るか、いつ設計を考え直すかを決めます。

- [Laziness Protocol](../../skills/principle-laziness-protocol/SKILL.md): 削除と、問題を解決できる最小の変更を優先します。
- [Foundational Thinking](../../skills/principle-foundational-thinking/SKILL.md): ロジックを書く前に、中心となるデータ構造を選びます。
- [Redesign from First Principles](../../skills/principle-redesign-from-first-principles/SKILL.md): 新しい要件を、初日からあったものとして組み込みます。
- [Attack the Premise](../../skills/principle-attack-the-premise/SKILL.md): 失敗した2つ以上の修正に共通する前提を書き出し、次の修正の前にその前提を直接確かめます。
- [Subtract Before You Add](../../skills/principle-subtract-before-you-add/SKILL.md): 上に積み重ねる前に、不要なものを取り除きます。
- [Minimize Reader Load](../../skills/principle-minimize-reader-load/SKILL.md): 読み手が頭に入れておかなければならない階層や隠れた状態を減らします。
- [Outcome-Oriented Execution](../../skills/principle-outcome-oriented-execution/SKILL.md): 書き直しでは、使い捨ての互換状態を保つのではなく、目標の設計に収束させます。
- [Experience First](../../skills/principle-experience-first/SKILL.md): 実装の都合よりも、ユーザーが得る結果を選びます。
- [Exhaust the Design Space](../../skills/principle-exhaust-the-design-space/SKILL.md): 前例がないときは、競合するプロトタイプを2つか3つ作ります。
- [Build the Lever](../../skills/principle-build-the-lever/SKILL.md): 作業を実行する、または証明するスクリプトを作り、レビュアーが再実行できるようにします。エージェントが同じことを手作業で繰り返しているなら、あったらよいと思うツールやスキルをエージェント自身に書かせます。毎回同じやり方でこなせるステップはスクリプトに任せ、エージェントは判断が必要な場面に取っておきます。

アーキテクチャの原則は、状態、バリデーション、互換性をどこに置くかを決めます。

- [Model the Domain](../../skills/principle-model-the-domain/SKILL.md): 繰り返し現れるルールを、散らばった条件分岐ではなく1つの構造で表します。
- [Boundary Discipline](../../skills/principle-boundary-discipline/SKILL.md): 境界でバリデーションを行い、内部の型は信頼します。
- [Type System Discipline](../../skills/principle-type-system-discipline/SKILL.md): 不正な状態を型で表現できないようにします。
- [Make Operations Idempotent](../../skills/principle-make-operations-idempotent/SKILL.md): 再試行しても同じ最終状態に収束させます。
- [Migrate Callers Then Delete Legacy APIs](../../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md): 移行と削除を一度にまとめて行います。
- [Separate Before Serializing Shared State](../../skills/principle-separate-before-serializing-shared-state/SKILL.md): 調整の仕組みを加える前に、共有そのものをなくします。

検証の原則は、何をもって証明とするかを定めます。

- [Prove It Works](../../skills/principle-prove-it-works/SKILL.md): 代わりの指標ではなく、実際の成果物を検証します。
- [Fix Root Causes](../../skills/principle-fix-root-causes/SKILL.md): コードを変える前に、問題を再現して原因までたどります。
- [Sequence Work into Verifiable Units](../../skills/principle-sequence-verifiable-units/SKILL.md): 小さな単位ごとに、最後に確認をしてから次を始めます。
- [Test Behavior, Not Implementation](../../skills/principle-test-behavior-not-implementation/SKILL.md): コードの利用者が観察できることをアサートします。そうすればテストは、その振る舞いが壊れたときに失敗し、内部を変えただけでは失敗しません。
- [Explain the Number](../../skills/principle-explain-the-number/SKILL.md): 測定した数値を誰かが信頼したり報告したりする前に、その数値を制限している要因を挙げ、別のものを測っていた可能性を排除します。[`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) は、これを実際の実行結果から答える7つの質問にしたものです。

委任の原則は、並列作業が混乱しないようにします。

- [Guard the Context Window](../../skills/principle-guard-the-context-window/SKILL.md): 大量の読み込みはsubagentに回し、分かったことはメインのチャットに残します。
- [Never Block on the Human](../../skills/principle-never-block-on-the-human/SKILL.md): 元に戻せる作業は先に進め、結果を提示します。

最後に、メタ原則が1つあります。

- [Encode Lessons in Structure](../../skills/principle-encode-lessons-in-structure/SKILL.md): 2回繰り返した助言を、lint、チェック、スクリプトのいずれかに変えます。[`/correct`](../../skills/correct/SKILL.md) は、[自分用にカスタマイズする](./09-make-it-yours.md#fix-the-environment-with-correct) で紹介するように、これをリポジトリ全体に適用します。

この一覧を暗記する必要はありません。今はざっと目を通しておき、ここにある名前で防げたはずのことをエージェントがしているのに気づいたら、戻ってきてください。そうするうちに、この語彙が身につきます。

次: [自分用にカスタマイズする](./09-make-it-yours.md)

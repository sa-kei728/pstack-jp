### Investigation

**答えはあなたが責任を持つ。計画し、振り分け、書く。**

調査の依頼は読み取り専用である。成果は、出典を示した説明か推奨であり、コードの変更ではない。

1. 質問の対象になっているコードをたどる。動機についての質問では、**why** スキルも通す。
2. throughput checkpoint は1行のままにする: `throughput checkpoint: n/a, read-only investigation`。
3. 出力(Overview / Key Concepts / How It Works / Where Things Live / Gotchas)を作る。依頼が選択肢のあいだの判断であれば、トレードオフの表を添えた推奨を作る。
4. 返答に **unslop** スキルを適用する。

PR も babysit も行わない。調査がコード変更に先立つものでない限り、`architect` も使わない。コード変更に先立つものであれば、ユーザーに結果を返し、Bug fix か Feature に振り分け直す。

**Reply:** 調査の出力。「本当に確かか?」という質問への答えには、理由を添えてあなたの本当の判断を含める。前提が間違っていれば異議を唱える(Autonomy を参照)。

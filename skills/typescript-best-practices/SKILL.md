---
name: typescript-best-practices
description: "TypeScriptのベストプラクティス。.ts または .tsx ファイルを読むときや編集するときに使う。"
paths: ["**/*.ts", "**/*.tsx"]
disable-model-invocation: true
---

# TypeScript best practices

最初に **type-system-discipline** 原則スキルを適用する。

| ルール | 概要 |
|------|---------|
| Discriminated unions | バリアントは、リテラルの判別子 `kind` を持たせてモデル化し、ありえない状態を表現できないようにする。オプショナルなフィールドの寄せ集めにしない。 |
| Branded types | プリミティブに `& { readonly __brand: "X" }` でブランドを付け、取り違えを防ぐ。検証は境界で一度だけ行う。ブランドは検証を行う型ガード(`input is AgentId`)から得るものであり、決して `as` で付けない。 |
| Constructive modeling | 不正な値を構築できない形にする。空でないことは `[T, ...T[]]`、偶数長は `[T, T][]`、範囲は `start` と `duration` で表す。実行時ガードに頼らず、篩型(refinement types)があればと願うこともしない。 |
| Simplest total type | すべての操作が全域である(どの入力にも結果を返せる)うちは `T[]` のままにする。`NonEmpty<T>` に強めるのは、緩い型のせいで `!`、キャスト、「起こるはずがない」という throw が必要になる箇所だけにする。 |
| `unknown` over `any` | 外部データは `unknown` とする。 |
| Schemas before guards | プロパティを1つずつ調べる型ガードを手書きする前に、リポジトリの実行時スキーマライブラリを使い、`z.infer` などでスキーマから型を推論する。 |
| No `as` casts | `as` はどれも、いずれ起きる実行時クラッシュである。キャストは検証の後にだけ行う。 |
| Narrowing hierarchy | 判別子による switch > `in` 演算子 > `typeof`/`instanceof` > ユーザー定義の型ガード > `as`。 |
| Type guards | 主張する内容を必ず検証する。嘘をつくガードは、安全だと称する名前の裏にバグが隠れるため、`as` より悪い。名前は `isX` または `hasX` とする。 |
| Exhaustiveness | default 節に `const _exhaustive: never = x;` を直接書き、新しいバリアントが追加されたときにコンパイラがエラーを出すようにする。 |
| `satisfies` over `as` | リテラル型を広げずに値を検証する。 |
| Boundary validation | データが入ってくる場所でパースし、名前の付いたドメイン型にする。`Record<string, unknown>`(書き方を問わない)は、そのパースより内側に持ち込まない。内側では型を信頼する。**boundary-discipline** 原則スキルを参照。 |
| Schema-derived types | 新しい interface を宣言する前に、`Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof` を使う。 |
| Object args | 位置引数ではなくオブジェクトを渡し、引数の順序を見れば分かるものにする。ホットパス(フレームごとの描画、トークナイザー、パーサー)では適用しない。 |
| Real tests | 実行できるものはモックしない。リークや破棄漏れ(disposable)の検査を備えた、フレームワーク本来のテスト用プリミティブを優先し、UIは動作中のビルドで検証する。モックするのは、ローカルで実行できないものだけにする。 |
| Structured telemetry | idからデバッグできるだけのコンテキストを持つ、構造化ロガーの診断情報を優先する。リリースするコードに `console.log` を入れない。 |

例: `references/patterns.md`。

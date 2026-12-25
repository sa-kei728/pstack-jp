# TypeScript patterns

`SKILL.md` の各ルールに対応するコード例。基になる原則は言語を問わない。**type-system-discipline** と **boundary-discipline** の原則スキルを参照。

## Branded types

プリミティブにブランドを付け、取り違えを防ぐ。検証は境界で一度だけ行う。それより下流のコードは型を信頼する。

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* input is trusted */
}
```

`readonly __brand: 'X'` の形に合わせる。新しい規約を作り出さない。

## Discriminated unions

バリアントは、リテラルの判別子を持たせてモデル化する。すべてのバリアントが同じフィールド名を持ち、その値はバリアントごとに異なるため、ありえない組み合わせは表現できない。

```ts
// Don't. Boolean + optionals lets contradictory states exist.
type DiffState = { loading: boolean; diff?: GitDiff; error?: string };

// Do. Only valid states exist.
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

判別子の名前(`kind`、`type`、`tag`)を1つ選び、それで統一する。

## Constructive modeling

緩い型を実行時チェックで制限するのではなく、どれも正当な部品から型を組み立てる。

空でないことを、可変長タプルで表す。

```ts
type NonEmpty<T> = [T, ...T[]];

// Don't: T[] plus a length check every caller must repeat
function pickWinner(entries: string[]): string {
  if (entries.length === 0) throw new Error("no entries");
  return entries[Math.floor(Math.random() * entries.length)];
}

// Do: an empty value of the type can't exist
function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}
```

ただの `T[]` が渡ってくる場所では、ガードで一度だけ絞り込む。以降、その事実は型に載って伝わる。

```ts
const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;
```

偶数長を、ペアの配列で表す。

```ts
type Pairs<T> = [T, T][];
```

時間の範囲を、開始時刻と長さで表す。

```ts
// Don't: a comment holds the invariant
type TimeRange = { start: Date; end: Date }; // start <= end

// Do: a negative range can't be written; derive end when needed
type TimeRange = { start: Date; durationMs: number };
```

`durationMs` はただの number のままにする。ブランドを付ける(Branded types を参照)のは、長さを期待する場所に生の number が渡されうる場合だけとし、反射的に付けない。不正な状態を構築できない表現を選び、必要な読み取り方はその上に用意する(`pairs.flat()` や `rangeEnd()` ヘルパーなど)。

## Simplest total type

何でも強めようとしない。すべての操作が全域である(どの入力にも結果を返せる)なら、`T[]` のままにする。

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0); // [] is 0, fine
```

緩い型のせいで使用箇所に嘘を書かざるをえないときは、型を強める。その兆候は `!`、`arr[0] as T`、「起こるはずがない」という throw である。

```ts
// Don't: partiality smuggled past the compiler
function newestSession(sessions: Session[]): Session {
  return sessions.at(0)!;
}

// Do: strengthen the input; the assertion disappears
function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

結果を `Session | undefined` に弱めるのが、もう1つの全域なシグネチャである。

## `unknown` over `any`

外部データは常に `unknown` とする。使う前に絞り込む。

```ts
// Don't
function handle(input: any) {
  return input.foo.bar;
}

// Do
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // narrowed; compiler verifies access
  }
}
```

外部の入力元には、RPCのペイロード、`JSON.parse`、`postMessage`、IPC、ファイルの内容、環境変数、データベースの結果が含まれる。

## Schemas before hand-rolled guards

外部データに対して、プロパティを1つずつ調べる型ガードを書く前に、リポジトリの実行時スキーマライブラリと既存のスキーマを探す。検証は1つのスキーマに受け持たせ、TypeScriptの型はそこから導出する。スキーマ、重複した interface、ガードを別々に保守し、互いにずれうる状態にしない。

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

失敗が想定内の分岐である場合は `safeParse` を使う。リポジトリが別のスキーマライブラリを使っている場合は、それに相当する推論ヘルパーを使う。ガード1つのために新しいスキーマの依存関係を追加しない。このルールは、コードベースがすでに信頼しているスキーマの仕組みを優先するものである。

## No `as` casts

`as` はどれも、実行時クラッシュを起こす可能性がある。キャストは、型システムが主張を検証した後にだけ行う。

```ts
import { z } from "zod";

// Don't
const user = data as User;

// Don't
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// Do
const userSchema = z.object({ id: z.string(), name: z.string() });
type User = z.infer<typeof userSchema>;

function parseUser(data: unknown): User {
  return userSchema.parse(data);
}
```

型が先にある場合は、バリデーターに、それが証明する型を注釈する。すると、その型に満たない内容しか証明しないバリデーターをコンパイラが拒否する。下のオブジェクトから `name` を取り除くと、代入がコンパイルエラーになる。

```ts
type User = { id: string; name: string };

const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

既存のコードから `as` を取り除くリファクタリングでは、TypeScriptが推論できない理由を特定する。

- 判別子がない: 判別子を追加し、discriminated union に切り替える。
- 元の型が広すぎる(例: `Record<string, unknown>`): 絞り込む。
- 境界に型がない: その形を管轄するスキーマでパースする。スキーマを追加するのは、存在しない場合だけにする。
- 本当に表現できない: branded type か `satisfies` を使う。

## Narrowing hierarchy

最善のものから最後の手段まで、順に並べる。

1. **Discriminated union の switch / if。** コンパイラが自動的に絞り込む。
2. **`in` 演算子。** `"key" in obj` は、そのキーを含むバリアントに絞り込む。
3. **`typeof` / `instanceof`。** プリミティブとクラスのインスタンスに使う。
4. **ユーザー定義の型ガード。** 上のものでは足りないときに使う。
5. **`as` キャスト。** 検証の後にだけ使う。

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2; // narrowed to circle
  return s.width * s.height; // narrowed to rect
}
```

## Type guards

ガードは、主張する内容を実際に検証しなければならない。嘘をつくガードは `as` より悪い。

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

可能なら、判別子による絞り込みを優先する。

## Exhaustiveness

default 節では、判別対象を `never` 型のローカル変数に代入する。

```ts
// Value-returning switch
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}

// Void switch
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle":
      drawCircle(s);
      break;
    case "rect":
      drawRect(s);
      break;
    default: {
      const _exhaustive: never = s;
      void _exhaustive;
    }
  }
}
```

値を返す switch では return する書き方、文としての switch では void を使う書き方にする。

## `satisfies` over `as`

`satisfies` は、リテラル型を広げずに検証する。

```ts
// Don't. Widens, loses literal types.
const config = { theme: "dark", cols: 3 } as Config;

// Do. Validates AND preserves literal types.
const config = { theme: "dark", cols: 3 } satisfies Config;
// config.theme is "dark" (literal), not string
```

## Boundary validation

データが入ってくる場所で一度だけ検証する。内側では型を信頼する。**boundary-discipline** 原則スキルを参照。

- **ワイヤーフォーマット**(proto、JSON-RPC): `ignoreUnknownFields` を付けてパースし、前方互換の変更で古いクライアントが壊れないようにする。
- **永続化したJSON:** バージョン付きのblobにし、パースをtry/catchで囲む。
- 呼び出しの連鎖の奥深くで**再検証しない**。

## Schema-derived types

`.proto`、OpenAPI仕様、GraphQLスキーマ、データベースのマイグレーションがすでに形を定義している場合は、それを重複して書かず、生成された型から導出する。

```ts
// Don't. Duplicate shape, drifts when the schema changes.
type CheckSummary = {
  totalCount: number;
  checks: { name: string; status: string }[];
};
function renderChecks(s: CheckSummary) {
  /* ... */
}

// Do. Derive from the generated schema type.
import type { ChecksMessage } from "<generated module>";
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

新しい interface を書く前に、`Pick`、`Omit`、`Parameters`、`ReturnType`、`Awaited`、`typeof` を使う。

## Object args

```ts
// Don't. Swap two args, still compiles.
openFile(uri, {
  startLineNumber: 10,
  startColumn: 1,
  endLineNumber: 10,
  endColumn: 1,
});

// Do. Order-independent, self-documenting.
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```

ホットパスでは適用しない。フレームごとの描画、トークナイザー、パーサーなど、アロケーションのコストが問題になる密なループ内のものすべてが該当する。

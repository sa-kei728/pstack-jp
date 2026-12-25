# Bugbot triage

Babysit playbook(`../playbooks/babysit.md`)でBugbotやレビュー自動化のコメントを扱うときに、この資料を使う。目的は、Bugbotを最初から無視することではない。すべてのコメントを「必ずコードを変更すべきもの」として扱うのをやめることである。

## Decision rubric

対応する前に、Bugbotの各スレッドを分類する。

- `fix`: コメントが、正しさ、セキュリティ、プライバシー、データ損失、認証、課金、マイグレーション、冪等性、競合状態、リリース済みの挙動について、ありうる問題を指摘している。該当箇所を受け持つPRのうち最も下のもので修正し、コミットSHAを添えて返信してから、スレッドを解決済みにする。
- `dismiss`: コメントが、文書化された低リスクのノイズのパターンに当てはまり、かつ現在のコードや文脈から、その懸念にコード変更が不要だと証明できる。短い理由を返信し、スレッドを解決済みにする。
- `ask`: コメントが、前例のないもの、重大度の高いもの、セキュリティ・プライバシー・データに関わるもの、または曖昧なものである。推測せず、ユーザーに尋ねる。

迷ったら尋ねる。コード品質についてのノイズのコメントを見送っても損は小さいが、本物のデータやセキュリティのバグを見送ると損は大きい。

## Learned pattern format

今後のパターンは、次の形で追加する。

```markdown
### <short pattern name>

- Confidence: candidate | recurring | strong
- Skip when: <必ず満たすべき条件>
- Do not skip when: <リスクの境界>
- Example signal: <パターンを見分ける言い回しやコードの文脈>
- Source: <PRやコメントのURL、または経緯の短いメモ>
```

例が1〜2件なら `candidate` を使う。実際に何度か却下したあとは `recurring` を使う。`strong` は、パターンの範囲が狭く、繰り返し検証済みで、リスクが低い場合にだけ使う。

## Recurring skip candidates

### Intentional UI or design-system visual changes

- Confidence: candidate
- Skip when: PRの説明、スクリーンショット、デザインレビュー、または近くのコードで見た目の変更が明示されており、Bugbotのコメントが、共有の見た目のデフォルトが変わったと言い直しているだけである。
- Do not skip when: コメントが、アクセシビリティ、フォーカスの見えやすさ、キーボード操作、色のコントラスト、またはPRが意図して変えたわけではないコンポーネントAPIの契約を指摘している。
- Example signal: フォーカスのアウトライン、ボタンのサイズ、余白、共有コンポーネントの見た目のデフォルトについてのコメントに、担当者が "intentional" や "intended" と返信している。

### Upstack or stack-local usage Bugbot cannot see

- Confidence: candidate
- Skip when: Bugbotがexport、コンポーネント、ヘルパー、ファイルを未使用と指摘しているが、使用中のforgeのPR一覧とdiff、スタック上位のdiff、またはPRの文脈から、スタック内の後続のPRで使われていると分かる。
- Do not skip when: 現在のPRがスタックの一部でない、そのシンボルが公開APIである、または上位で使われているという想定を検証できない。
- Example signal: "Exported component is never used" に対し、人が "used upstack" のように返信している。

### Temporary duplication during parallel implementation

- Confidence: candidate
- Skip when: 削除、置き換え、または実証の途中にある古い経路と並行して新しい経路を保つために、PRが少量のコードを意図的に重複させている。
- Do not skip when: 重複したコードがセキュリティ、課金、データアクセス、APIの挙動を変えている、または長く使う共有の抽象化にすれば明らかにリスクが下がる。
- Example signal: "Significant duplication" や "duplicated validation logic" に対し、古い経路は削除予定である、または重複したロジックは意図的にその場に閉じている、と担当者が説明している。

### Existing framework or component invariant covers the warning

- Confidence: candidate
- Skip when: 現在のdiffや近くのコードで確認できる共有コンポーネント、フレームワークの契約、型の不変条件、または信頼できる唯一の情報源によって、その懸念がすでに起こらないと保証されている。
- Do not skip when: 不変条件が前提とされているだけで強制されていない、タイミングに依存している、または値が食い違いうる非同期や状態の境界をまたいでいる。
- Example signal: 共有のpopoverがビューポートの境界を強制しているのに、内側のpopoverにmax-heightがないと指摘するコメント。または、ローカルで確認した値と渡した値の出どころが同じなのに、nullになりうると指摘するコメント。

### Owner-declared follow-up or deferred cleanup

- Confidence: candidate
- Skip when: PRの担当者がその問題を既知のフォローアップだと明言しており、現在のPRで挙動が悪化しておらず、コメントが高リスクの領域に関するものではない。
- Do not skip when: エージェントが担当者の意見なしに動いている、問題が重大度中〜高のプロダクトの挙動である、または先送りすると新しいリグレッションがマージされる。
- Example signal: "I'll worry about that later" や "we'll delete this eventually"。

### Self-withdrawn or explicit false-positive rule comments

- Confidence: recurring
- Skip when: コメントの本文、またはその後のBugbotの返信で、指摘が取り下げられた、規則に適合している、または誤検知であると明言されており、エージェントが該当する規則を手元で検証できる。
- Do not skip when: 高リスクの問題について、人が説明なしに "false positive" と言っていることだけが証拠である。
- Example signal: ファイル命名規則についてのコメントで、本文に、そのファイルはすでに規則に適合していると書かれている。

## Ask by default

以前のPRで似たものが却下されていても、次の種類は自動で見送らない。

- セキュリティ、プライバシー、認証、課金、データ保持、学習データ、権限の境界に関する指摘。
- 重大度の高い指摘。
- マイグレーション、スキーマ、冪等性、並行処理、システムをまたぐ挙動に関する指摘。
- 提案された修正が小さく、プロダクトの意図を変えずに明らかにリスクを下げるコメント。

過去のデータでは、セキュリティやデータの流れに関するコメントを人が却下することもあった。それらは担当者の判断として扱い、チーム全体の見送りルールにはしない。

## Candidate learnings from recent babysits

babysitの最中や終了後に、チームの役に立ちそうだがまだ固まっていない学びの候補が見つかったら、ここに追記する。複数のPRでパターンが裏付けられたら、繰り返し現れる候補を上のセクションに昇格させるのが望ましい。

### Manual reimplementations of native browser behavior

- Confidence: candidate
- Skip when: 実質的にない。diffがブラウザー標準の挙動を手製の同等品に置き換えている場合(標準のsticky → JSで位置を決めるクローン、標準のスクロール対象の決定 → 転送したwheel/touchイベント、描画順による遮蔽 → mask/clip-path)、そのコードに対するBugbotのロジックバグの指摘は、一貫して正当だった。
- Do not skip when: 指摘が、そうしたコードにおけるイベント転送の漏れ(wheelのdeltaMode、タッチによるパン、端でのスクロール連鎖、タップの許容誤差)、mask/clipとヒットテストの食い違い、またはobserverとReactの状態のタイミング競合に関するものである。既定では修正する。
- Example signal: "masks do not affect hit-testing"、"overlay blocks wheel scroll"、"ignores deltaMode"、"runs in the IntersectionObserver callback before React applies state"。
- Source: stickyの遮蔽に関する1件のPR。Bugbotの実行が6回、指摘はおよそ18件で、却下したものはなく、すべて修正した。

### Contract-test drift claims are cheaply verifiable — run the test first

- Confidence: candidate
- Skip when: 検証そのものは決して省かない。コマンド1つで済む。プロトコルや
  文書の文章を固定する契約テスト(SKILL.mdに対する正規表現、文書の文言の
  スナップショット)をPRが含んでいて、Bugbotが「テストが文書と一致しなく
  なった」(またはその逆)と主張している場合は、分類する前に、PRの先端で
  そのテストを実行する。失敗すれば、主張が実際に裏付けられる。成功すれば、
  却下の返信に使える具体的な反証になる。
- Do not skip when: 該当なし。これは検証の近道であって、却下のパターンでは
  ない。なお、「繰り返しの実行では却下寄りに判断する」という経験則は、ここ
  では誤作動する。文章を固定するテストがずれるのは、まさにそれまでの修正の
  ラウンドで文章を編集した「から」である。
- Example signal: 以前の修正コミットで、固定された箇所の文言を変えたPRに
  付いた "Contract test omits the pre-fix wait"。先端でテストを実行すると、
  指摘されたアサーションがそのとおり失敗した。
- Source: 文章を固定するテストを含み、Bugbotを8回実行した1件のPR。それまでの
  指摘はすべて修正して解決済みにしていたが、7回目の主張は本物だった。

### Stale security-review finding already fixed later in the same PR

- Confidence: candidate
- Skip when: エージェントによるセキュリティレビュー(または同種のもの)が、認可や検証の呼び出しが抜けていると主張しているが、現在のPRの先端には、まさにそのゲートが(テスト付きで)明らかに含まれている。多くは、レビューの実行後に堅牢化のコミットで追加されたものである。
- Do not skip when: 挙げられたヘルパーが、問題になっているプリンシパルに対しては何もしない、チェックが、守るべき副作用のあとに実行される、または主張の対象のプリンシパルについてのテストが欠けている。
- Example signal: 先端ではまさにそのガードが副作用の前にすでに呼ばれているのに、重大度HIGHの "missing authorization check" という指摘が付いている。
- Source: webhookエンドポイントに関する1件のPR。堅牢化のコミットがレビューの実行よりあとだった。

### Widening a deliberately narrow error condition would mask the real error

- Confidence: candidate
- Skip when: 指摘が、狭いエラー条件(特定の `errno`、エラーコード、ステータスの
  種類)を何でも捕まえる条件に広げるよう求めているが、その狭さが本物の区別を
  表している。典型は、`ENOENT` を条件とする依存先のフォールバックである。
  「バイナリがインストールされていない」と「コマンドは実行されたが失敗した」は
  別の状況である。0以外の終了コードすべてで再試行すると、正当な失敗(見つから
  ない、認証の期限切れ、ネットワーク)をフォールバックで再実行し、
  フォールバック側のエラーを報告して、本当のエラーを隠してしまう。
- Do not skip when: 狭い条件が「同じ」種類のケースを取りこぼしている(`EACCES` の
  ように「バイナリが使えない」ことを示す別のerrno、トランスポート層の別の
  失敗)、処理されない経路でデータが失われるか中途半端な状態が残る、または
  再試行が冪等で、「かつ」元のエラーも表に出る。
- Example signal: "only retries when X fails with ENOENT … never tries the
  fallback even when a working Y exists" という指摘が、操作の失敗ではなく依存先の
  欠如のためにフォールバックを設けたコードに付いている。
- Source: CLIの名前を変更した1件のPR。フォールバックは、コマンドの失敗では
  なく、バイナリがない場合のためのものだった。

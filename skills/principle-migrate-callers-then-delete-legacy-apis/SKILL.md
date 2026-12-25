---
name: principle-migrate-callers-then-delete-legacy-apis
description: "古い呼び出し元が残っている状態で、新しい内部APIを導入するときに適用する。互換レイヤーを残すのではなく、呼び出し元の移行と古いAPIの削除を同じ一連の変更で行う。"
disable-model-invocation: true
---

# Migrate Callers Then Delete Legacy APIs

- テストは新しい契約を確かめるように更新し、リファクタリング前の実装の細部を守っているだけのテストは削除する

**適用する場面:**
- 後方互換性に依存している外部ユーザーがいない
- 足並みを揃えた破壊的変更を、プロジェクトが受け入れられる
- 新しいAPIが、簡素化やリファクタリングの取り組みの一部である

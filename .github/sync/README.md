# 本家の取り込み

[`sync-upstream.yml`](../workflows/sync-upstream.yml) が毎週月曜 3:17(日本時間)に動き、本家 [backnotprop/pstack](https://github.com/backnotprop/pstack) の `main` を取り込みます。Actionsタブの「本家の取り込み」→「Run workflow」で、いつでも手動実行できます。

| ブランチ | 内容 |
|---|---|
| `upstream/main` | 本家 `main` の完全なミラー。ワークフローが上書きするので、直接コミットしない |
| `main` | 本家の内容に日本語化とこのfork独自の変更を加えたもの |

## 処理の流れ

1. **ミラー**: 本家の `main` を `upstream/main` にそのまま反映します。
2. **日本語化**: 本家で変わった文書を、Claude Codeが [LOCALIZATION.md](LOCALIZATION.md) に従って日本語にします。コードなど文書以外の変更は、エージェントを通さず機械的に取り込みます。文書の変更がない週は、エージェントは動きません。
3. **検査と反映**: [sync.py](sync.py) が、対象外のファイルが変わっていないか、見出し・コードブロック・リンク・frontmatterが本家と対応しているかを調べます。通れば `main` に直接pushし、通らなければ `main` を変えずに失敗します。

検査で分かるのは構造の崩れだけで、訳文の質までは保証しません。

対象になるのは、本家で変更があった文書だけです。既存の文書は2026年12月に一括で日本語化してあります。

## 初期設定

1. Actionsタブを開き、ワークフローを有効にします。forkでは、Actionsも定期実行も最初は無効になっています。
2. Settings → Secrets and variables → Actionsに、次のどちらかを登録します。
   - `CLAUDE_CODE_OAUTH_TOKEN`: Claude Pro / Maxのプランを使う場合。手元で `claude setup-token` を実行して取得します。
   - `ANTHROPIC_API_KEY`: APIの従量課金を使う場合。

## 失敗したとき

`main` は変わっていないので、ログのエラーを見て対処します。

- **検査に落ちた、時間切れになった**: 「Re-run failed jobs」で再実行します。同じエラーが続くなら `LOCALIZATION.md` に注意点を書き足します。
- **実行中に `main` が更新され、pushが拒否された**: 「Run workflow」で最初から実行し直します。
- **`main` と本家が、文書以外のファイルの同じ箇所を変更した**: 手元でマージしてpushします。次回からは自動に戻ります。

  ```bash
  git fetch origin
  git switch main
  git merge origin/upstream/main
  ```

- **`upstream/main` へのpushが `workflows` 権限で拒否された**: 本家が `.github/workflows/` を追加すると、標準のトークンではpushできません。`workflows` 権限を持つトークンが必要になります。

## 注意

- 手元でミラーを参照するときは `origin/upstream/main` と書きます。本家を `upstream` という名前のremoteに登録していると、`upstream/main` は本家そのものを指すremote追跡ブランチと紛らわしくなります。
- ルートの `MIRROR.md` と `SYNC-LOG.md` は、本家がさらに上流の `cursor/plugins` を取り込むための文書です。このforkの運用とは関係ありません。
- 公開リポジトリでは、60日間更新がないと定期実行が自動で止まります。止まったらActionsタブで有効に戻します。

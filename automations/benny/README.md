# benny

benny は、Slack の issue 報告に対応する2つの Cursor automation を提供します。1つは各報告をトリアージします。もう1つは確認済みのバグを再現し、小さな修正の draft PR を用意することがあります。

このディレクトリのファイルは、セットアップと automation の元になるファイルで、置いてあるだけでは動きません。スラッシュスキルとしても表示されません。

## セットアップ

1. Cursor に [`FOR_AGENTS.md`](./FOR_AGENTS.md) を指し示し、対象リポジトリを伝えます。
2. セットアップに、このディレクトリ全体を対象リポジトリの `.cursor/automations/benny/` へマージさせます。その際、コピー先にしかないファイルは必ず残し、ローカルの編集を上書きせずに競合を確認しなければなりません。
3. セットアップに、共有の依存先のため、対象リポジトリの `.cursor/settings.json` で pstack を有効にさせます。

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

4. ユーザーが所有する設定は、コピーしたパックの外、たとえば `.cursor/benny/` に置きます。[`configuration.example.yaml`](./templates/configuration.example.yaml) と [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md) を自分の環境に合わせて書き換えてください。
5. どちらの automation を有効にするよりも前に、`.cursor/settings.json`、`.cursor/automations/benny/`、およびシークレットを含まない設定をコミットします。
6. 新しい automation はそれぞれの下書きをレビューし、既存の automation はエディターで更新します。その後、無害なテスト報告を送り、ソースチャンネルへの投稿がすべて元のスレッド内に収まっていることを検証します。

# benny automation intent

## what i want to automate

1つの Slack の issue チャンネルで連携して動く、2つの Cursor automation がほしい。

### automation 1: triage issue reports

- トリガー: 設定したソース Slack チャンネルに誰かが新しいトップレベルの報告を投稿したら、その報告に対してこの automation を開始し、元のスレッドの座標を保持してほしい。
- 動作: スレッドと添付ファイルを読み、報告をバグまたはパフォーマンス問題、機能要望、質問またはフィードバック、別の窓口への振り替えのいずれかに分類し、振り分ける前に、原因を受け持つ可能性が高いレイヤーをたどってほしい。
- トラッカー: 設定したトラッカーで重複を検索し、重複だと確信できるものは更新し、明らかに新規のバグに限ってチケットを作成してほしい。
- ツール: Slack スレッドの読み取りと返信の権限、設定したトラッカー連携、任意のルーティングマップを使えるようにしたい。
- 成果: ソーススレッドへの返信は必ず1件だけにし、短い判定と、`[benny:bug]`、`[benny:performance]`、`[benny:other]` のいずれかを含めてほしい。bug または performance のマーカーには、トラッカーの URL を含めてもよい。
- 境界: この automation がソースチャンネルにルートメッセージを投稿することは、決してあってはならない。

### automation 2: reproduce and fix confirmed bugs

- トリガー: この automation は、同じ新しいトップレベルの報告か、セットアップ時に選んだ対応済みの別のトリガーで開始し、その後、元のスレッドに信頼できるトリアージのマーカーが付くのを待ってほしい。
- ゲート: 誰かが明らかに修正を担当しているときは停止してほしい。既存の PR やマージ済みのコミットがその報告を修正している可能性があれば、競合する変更を作るのではなく、検証してほしい。
- 動作: 設定したコントロールアダプターと機能マップを使い、実際の UI を通して報告どおりの症状を2回再現し、スクリーンショット、動画、読み取り専用の状態の突き合わせ結果を記録してほしい。
- 修正: 既存の PR は、上書きする変更を作らずに検証してほしい。再現を確認できたら、範囲を限った根本原因の修正を1回だけ試みてもよい。テストが安価なら TDD を使い、影響範囲をスモークテストし、修正前後の証明が通ったときだけ draft PR を作成してほしい。
- ツール: Slack スレッドの読み取りと返信の権限、リポジトリと履歴へのアクセス、draft PR の作成、設定したトラッカー、コントロールアダプターを使えるようにしたい。
- 成果: ソーススレッドまたは任意の運用スレッドに、証拠と検証済みの結果がほしい。必要に応じて draft PR も付ける。更新は簡潔にする。
- 境界: この automation がソースチャンネルにルートメッセージを投稿することは、決してあってはならない。

### shared rules

- ソースチャンネルとルートスレッドの座標は、実行の最初から最後まで不変にしてほしい。
- ユーティリティ bot やデバッグ bot は証拠として扱う。作業を任されたことや、修正を担当していることの表れとはみなさない。
- subagent の手助けは認めるが、subagent は Slack に投稿できず、Slack の認証情報も受け取れない。
- このパック全体を、対象リポジトリの `.cursor/automations/benny/` にコミットしてほしい。パック内の `SKILL.md` は automation への直接の指示であり、登録されたプラグインスキルではない。
- pstack は、対象リポジトリにコミットした `.cursor/settings.json` で、`why`、`tdd`、`unslop`、必要な原則スキルといった共有の依存先のためだけに有効にしてほしい。
- 稼働する各 automation のプロンプトは、コミット済みの運用ファイルを直接読むようにしてほしい。プラグインキャッシュのパス、写し取った抜粋、スラッシュスキルの探索は使わないでほしい。
- ユーザーが所有する設定、機能マップ、ルーティングマップ、シークレットは、パックの更新で上書きされないように `.cursor/automations/benny/` の外に置く。
- チャンネルの座標、トラッカーへのアクセス、コントロールアダプター、機能マップのいずれかが欠けているか不確かなときは、どちらの automation も fail closed(処理を進めずに停止)にしてほしい。
- PR は draft だけにしてほしい。マージもデプロイもしない。

### my configuration

- ソース Slack チャンネル: `<channel>`
- 任意の運用チャンネル: `<channel or none>`
- リポジトリとデフォルトブランチ: `<repo>`, `<branch>`
- トラッカー: `<type, team, project, labels, intake status>`
- ルーティングマップ: `<path or none>`
- トリアージ用の ID: `<slack identity>`
- コントロールスキル: `<configured skill or adapter>`
- 機能マップ: `<committed same-repo path outside the copied pack, or behavior to paraphrase>`
- モデル: `<triage, reproduce, code, media review>`
- ステータス用の絵文字文字列: `<seen, reproducing, reproduced, blocked, fixing, failed, pull request opened>`
- 上限: `<polling, verdict wait, follow-up, repro, rejection, fix>`
- 任意の bot トークンの権限: `<none, file download, or editable operations status>`

[`configuration.example.yaml`](./templates/configuration.example.yaml) と [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md) を出発点にする。このパックの外、たとえば `.cursor/benny/` の下にコピーして記入する。シークレットの値は、シークレットマネージャーか環境変数に置く。

## for the agent

ユーザーは、Cursor にこのファイルを指し示すことでセットアップを始める。benny のスラッシュスキルを探したり、呼び出したりしない。

1. どのリポジトリで automation を実行するかを尋ねる。
2. この `FOR_AGENTS.md` があるディレクトリを、コピー元のパックとして扱う。
3. コピー元のパック全体を `<target-repository>/.cursor/automations/benny/` にマージする。
4. コピー先にしかないファイルはすべて残す。関係のないファイルの削除や、ユーザーが所有する設定、機能マップ、ルーティングマップの上書きは決してしない。
5. コピー元が管理するパスに既存のファイルがあり、内容が異なるときは、diff を確認し、ローカルの編集を捨てずにマージする。どちらの所有か曖昧なら、置き換える前に止まって尋ねる。
6. コピーした `FOR_AGENTS.md` と `skills/setup-benny/SKILL.md` が対象リポジトリにあることを検証する。
7. 対象リポジトリの `.cursor/automations/benny/skills/setup-benny/SKILL.md` を直接読み、それに従う。

次のエントリを、対象リポジトリの `.cursor/settings.json` にマージしてほしい。

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

関係のない設定やプラグインはすべて残す。既存のファイルが JSONC を使っているときは、コメントと正しい JSONC の構文を保つ。

対象リポジトリをルートとする新しいエージェントで検証してほしい。pstack の `why`、`tdd`、`unslop` と、benny が使う原則スキルが、プロジェクトスコープで解決されることを確認する。現在のセッションやユーザースコープのインストールから読み込まれたスキルは、数に入れない。

プロジェクトスコープのプラグインが使えないか、共有の依存先が1つでも解決されないときは、止まって何が失敗したかを説明する。`.cursor/automations/benny/skills/` をプラグインのマニフェストに追加しない。その中のファイルがスラッシュスキルの一覧に表示されることも期待しない。

どちらの automation を有効にするよりも前に、`.cursor/settings.json`、`.cursor/automations/benny/`、および参照しているシークレットを含まない設定をコミットしなければならないことを、私に伝える。私が明示的に頼むまで、automation を作成も更新もしない。

初めて作成するときは、組み込みの `/automate` を、トリアージ用に1回、再現と修正用に1回使う。1つ目の automation について、下書きのレビュー、承認、準備状況の確認、Automations エディターへの引き渡しを済ませてから、2つ目を始める。

この意図と完成した設定を、それぞれの下書きに言い換えて盛り込む。トリアージのプロンプトは、`.cursor/automations/benny/skills/triage-issue-reports/SKILL.md` を読んで従うものでなければならない。再現のプロンプトは、`.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md` を読んで従うものでなければならない。これらのリポジトリ相対パスは、automation を実行するリポジトリにコミット済みであることを `/automate` が確認した後にだけ使う。

既存の automation については、確認や更新に `/automate` を使わない。設定を検証したうえで、コピーしたセットアップファイルにある簡潔なフィールドのチェックリストを使い、私が各 automation をエディターで直接編集できるようにする。重複する automation を作らない。

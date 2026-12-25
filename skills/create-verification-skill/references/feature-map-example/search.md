# Search notes

検索は、ユーザーがタイトルや本文のテキストでノートを探し、一致したノートの中身を確かめ、一致なしの状態と検索が使えない状態を見分けられる機能である。

## Sub-features

- `search-open` は、対応しているブラウザの各入り口から検索を開く。
- `search-match` は、ノートのデータを変えずに、タイトルと本文の一致を返す。
- `search-open-result` は、検索結果をノートエディターで開く。
- `search-empty` は、一致のないクエリに対して、完全な空の状態を表示する。
- `search-clear` は、クエリを消して最近のノートの表示に戻す。
- `search-cli` は、ターミナルから同じ一致ノートを返す。

## How to get to it (user POV)

- ブラウザのツールバーで `Search` ボタンを選ぶ。
- ブラウザで、編集可能なフィールドの外にフォーカスがあるときに `/` を押す。
- ターミナルで `notes search <query>` を実行する。

## Driving it with control-notes

Preconditions:

- Notesが `http://127.0.0.1:4173` で正常に動いている。
- 使い捨てのデータディレクトリに、本文が `Draft budget` の `Quarterly plan` がある。
- `control-notes doctor` が、期待どおりのURLとデータディレクトリを報告する。

- **ツールバーから開く。** `Search` ボタンを選ぶ。`control-notes browser click --role button --name "Search"` を実行する。`Search notes` という名前のダイアログが現れ、その検索ボックスにフォーカスが当たる。
- **キーボードから開く。** ダイアログを閉じ、ページにフォーカスを当てて `/` を押す。`control-notes browser press --key "/"` を実行する。同じダイアログが現れ、ページにスラッシュは入力されない。
- **タイトルの一致。** `quarterly` と入力する。`control-notes browser fill --role searchbox --name "Search notes" --value "quarterly"` を実行する。`Search results` の一覧に `Quarterly plan` があり、`Grocery list` はない。
- **本文の一致。** クエリを `budget` に置き換える。`control-notes browser fill --role searchbox --name "Search notes" --value "budget"` を実行する。検索結果の `Quarterly plan` は、本文の一致箇所の抜粋とともに表示されたままである。
- **検索結果を開く。** `Quarterly plan` を選ぶ。`control-notes browser click --role link --name "Quarterly plan"` を実行する。ダイアログが閉じ、エディターの見出しが `Quarterly plan` になる。
- **空の状態。** 検索を開き直し、`volcano` と入力する。`control-notes browser fill --role searchbox --name "Search notes" --value "volcano"` を実行する。検索の完了後に、`No matching notes` という名前のステータスが現れる。
- **クエリを消す。** `Clear search` を選ぶ。`control-notes browser click --role button --name "Clear search"` を実行する。検索ボックスが空になり、結果の一覧が `Recent notes` リージョンに置き換わる。
- **CLIでの一致。** ターミナルから検索する。`control-notes cli -- notes search "quarterly" --format json` を実行する。終了コードは `0` で、stdoutにタイトルが `Quarterly plan` のオブジェクトが1つ含まれる。
- **CLIでの一致なし。** 存在しない値を検索する。`control-notes cli -- notes search "volcano" --format json` を実行する。終了コードは `0` で、stdoutは `[]` である。
- **証明を残す。** 結果が表示されている状態を記録する。`control-notes browser snapshot --aria --path artifacts/search/results.aria.txt` と `control-notes browser screenshot --path artifacts/search/results.png` を実行する。どちらの成果物からも、Notesであること、クエリ、`Quarterly plan` が分かる。

## Gotchas

- エディターや検索ボックスにフォーカスがあるときに `/` を押すと、検索は開かず、テキストが入力される。
- 結果は短いデバウンスの後に更新される。固定時間のsleepではなく、結果の一覧か空のステータスを待つ。
- アーカイブ済みのノートは、ユーザーが `Include archived` を有効にしないかぎり除外される。
- CLIの既定の出力は、人が読むための形式である。安定したアサートには `--format json` を使う。
- 検索結果を開くと、ブラウザの状態が変わる。別のクエリを証明する前に、検索を開き直す。

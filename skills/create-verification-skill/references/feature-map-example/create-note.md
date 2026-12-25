# Create a note

ノートの作成は、ユーザーがブラウザまたはCLIからタイトル付きのノートを保存し、書きかけの下書きを取り消し、保存したノートをユーザー向けの別の画面で確認できる機能である。

## Sub-features

- `create-open` は、ブラウザの各入り口から空のエディターを開く。
- `create-save` は、タイトルと本文を永続化する。
- `create-cancel` は、ブラウザの書きかけの下書きを破棄する。
- `create-cli` は、ターミナルから同じ形のノートを作成する。

## How to get to it (user POV)

- ブラウザのツールバーで `New note` ボタンを選ぶ。
- ブラウザで、編集可能なフィールドの外にフォーカスがあるときに `n` を押す。
- ターミナルで `notes create --title <title> --body <body>` を実行する。

## Driving it with control-notes

Preconditions:

- Notesが `http://127.0.0.1:4173` で正常に動いている。
- `Release checklist` というタイトルのノートがない。
- `control-notes doctor` が、期待どおりのURLと使い捨てのデータディレクトリを報告する。

- **エディターを開く。** `New note` を選ぶ。`control-notes browser click --role button --name "New note"` を実行する。`Note editor` という名前のフォームが現れ、`Title` テキストボックスにフォーカスが当たる。
- **内容を入力する。** タイトルと本文を入力する。`control-notes browser fill --role textbox --name "Title" --value "Release checklist"` と `control-notes browser fill --role textbox --name "Body" --value "Tag and publish"` を実行する。`Save note` ボタンが有効になる。
- **ノートを保存する。** `Save note` を選ぶ。`control-notes browser click --role button --name "Save note"` を実行する。`Note saved` という名前のステータスが現れ、見出しが `Release checklist` になる。
- **永続化を確認する。** ノート一覧に戻り、ノートを開き直す。`control-notes browser click --role link --name "All notes"` と `control-notes browser click --role link --name "Release checklist"` を実行する。エディターに、保存した値が両方とも表示される。
- **下書きを取り消す。** 新しいノートを開き、`Discard me` と入力して `Cancel` を選ぶ。`control-notes browser click --role button --name "New note"`、`control-notes browser fill --role textbox --name "Title" --value "Discard me"`、`control-notes browser click --role button --name "Cancel"` を実行する。ノート一覧に戻り、`Discard me` のリンクはない。
- **CLIから作成する。** 2つ目のノートを作成する。`control-notes cli -- notes create --title "CLI note" --body "Created from terminal" --format json` を実行する。終了コードは `0` で、stdoutに新しいノートのIDとタイトルが含まれる。
- **証明を残す。** 保存した2つのノートを `All notes` から開き直す。`control-notes browser snapshot --aria --path artifacts/create-note/list.aria.txt` と `control-notes browser screenshot --path artifacts/create-note/list.png` を実行する。成果物に `Release checklist` と `CLI note` が写っている。

## Gotchas

- テキストボックスにフォーカスがあるときに `n` を押すと、新しいエディターは開かず、その文字が入力される。
- タイトルは保存時に前後の空白が取り除かれる。下書きの入力値ではなく、表示されたタイトルをアサートする。
- 保存のステータスだけでは証明として不十分である。一覧からノートを開き直す。
- fixtureの後片付けでは `Release checklist` と `CLI note` を削除するが、その証明の成果物は残す。

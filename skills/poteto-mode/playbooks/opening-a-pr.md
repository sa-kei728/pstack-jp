### Opening a PR

ほかのすべての playbook の最後に呼び出される。

trunk から切った git worktree で作業し、無関係な作業を混ぜない。小さく、そのまま取り込めるコミットに rebase する。コミットの前に、`cursor-team-kit` の `/deslop` を diff に対して実行する。

タイトルは `type(scope): subject` とし、変更の中心になる実在のシンボルがあればその名前を入れる。本文は40行未満の、1分で読める概要とする。次の `##` 見出しをこの順に使い、中身のないものは省く: `## Why`、`## What changed`、`## Scope`、`## Tradeoffs`(書かなければレビュアーが尋ねるはずの、却下した選択肢だけ)、`## Blast Radius`、`## Verification`。

後続の作業は、ベースブランチを指定してスタックする。PR は ready の状態で開く。実行環境の PR ツールを `draft: false` で使う。ツールがなければ `--draft` を付けずに `gh pr create` を使うか、Origin の CLI がリポジトリを解決できる場合は `origin pr create --status open` を使う。PR を開いても babysit は始まらない。

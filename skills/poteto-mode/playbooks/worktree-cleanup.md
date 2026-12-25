### Worktree and simulator cleanup

1. 現状を記録して調べる。`df -h /` の結果を記録してから、`scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]` を実行する(principle-build-the-lever)。`-b` がなければ `MERGED` を `origin/HEAD` と比べて判定するので、PRが別のブランチに向いている場合は `-b origin/<branch>` を渡す。パスは `git worktree list` から読み取り、手入力はしない。手入力の `myrepo-worktrees/x` では、`.cursor/worktrees/myrepo/x` にあるものを見落とすためである(principle-encode-lessons-in-structure)。このスクリプトは、サイズ、経過日数、マージの状態、コミットされていない作業、PRの状態、最後に触れたチャットをもとに各worktreeを分類し、振り分け先を提案する。transcriptの走査は遅いので、バックグラウンドで実行する。
2. 振り分け先は助言であって、許可ではない。本当に確認すべき実物は、ピン留めされたチャットとアクティブなチャットである(principle-prove-it-works)。その一覧をユーザーかサイドバーから入手し、すべての候補と突き合わせる。ユーザーがピン留めしていたworktreeを、このスクリプトが `safe` と判定したことがある。したがって、ピン留めの一覧を優先する。
3. 削除する前に、使われているかどうかを検証する。`verify-recent-chat` の行すべてと、少しでも疑わしいものについて、subagentを並列に起動してtranscriptを読ませ、チャットがピン留めされているか、進行中か、どのworktreeに触れているかを報告させる(principle-guard-the-context-window。transcriptは量が多い)。ピン留めされたチャットは、バックグラウンドのsubagentを通じて、arena用や再現用のツリーを隣のworktreeに作る。その名前がサイドバーに一度も出なくても、それらは使用中である。各subagentの推論レベルは、Subagents セクションに従って仕事に合わせて選ぶ。
4. 取り返しのつかない損失の前では止まる。`wip:N` は、追跡対象ファイルのコミットされていない編集がN件あることを示す。先にdiffを見せて判断を仰ぐ。クリーンなworktreeは削除してもブランチから復元できるが、コミットされていない作業は失われるためである。`scratch:N` は追跡対象外の使い捨てファイルで、消しても安全だが、ファイル名は挙げる。Autonomy に従い、クリーンで、マージ済みで、使用中でないものは進める。`wip` と使用中のものは止まる。
5. 確認の取れたものを削除する。パスごとに `git worktree remove --force <path>` を実行する。無視対象のビルド成果物のせいでディレクトリが残った場合は `rm -rf` で消し、続けて `git worktree prune` を実行する。ブランチの参照は残るので、コミットは失われない。`df -h /` と一覧の再取得で確認する。
6. シミュレーターなど、ほかに容量を空けられるもの。次に効果が大きいのは、たいていシミュレーターである。`xcrun simctl --set testing delete all`(XCTestDevicesのクローン)、`xcrun simctl delete unavailable`、古いランタイムには `xcrun simctl runtime list` に続けて `runtime delete <id>` を使う。さらに必要なら、Xcodeの `DerivedData` と `iOS DeviceSupport`、`~/Library/Application Support/Cursor`(`state.vscdb.backup` と `snapshots/roots/<root>`。ワークスペースとして開いたフォルダーの名前が付いた `<root>` は膨れ上がる)、パッケージのキャッシュ(pnpm、uv、brew、yarn)がある。キャッシュは、ユーザーが残すと言っていないものだけを消す。

これは、ミスを拾うコードレビューがないままユーザーの状態を削除する唯一のplaybookである。したがって、上のゲートがレビューの役割を果たす。

**Reply:** 実行前後の `df -h /` と空いた容量、削除したworktree、残したそれぞれについての1行の理由(どのチャットで使用中か、またはコミットされていない作業があるか)。

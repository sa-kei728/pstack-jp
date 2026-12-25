# Feature-map example

Bennyが再現する可能性のあるユーザー向け機能を、すべてこのマップに載せる。アプリを操作する前に、該当するセクションを読む。マップはユーザーの視点で書く。内部構造や現在のコードパスはここに固定せず、実行時に調べる。

このファイルを `.cursor/automations/benny/` の外(例: `.cursor/benny/feature-map.md`)にコピーし、`control.feature_map_path` にコピー先を設定する。パックの更新でコピーを上書きしてはならない。

## Per-feature template

### `<feature name>`

`<one-line user-visible purpose>`

#### How a user gets there

- クリック経路: `<screen> -> <menu, tab, or panel> -> <control>`
- キーボードショートカット: `<shortcut or none>`

#### How the control adapter drives it

- `<adapter action>` を `<inputs>` で実行すると、`<visible result>` になる。
- リセット: `<how the adapter returns to a fresh state>`。

#### Stable selectors

- `<role and accessible name>`
- `<ARIA relationship>`
- `<data-component or purpose-named data attribute>`

生成されたCSSクラスやStyleXクラス、動的なハッシュ、子要素のインデックス、壊れやすいDOM上の位置は決して使わない。

#### States to exercise

- default、hover、focus-visible、active、disabled
- loading、empty、error
- selected、open、expanded
- `<relevant feature-specific variants>`

該当しない状態には、その旨を記す。

#### Preconditions and setup

- 認証: `<account state>`
- データ: `<fixture>`
- 権限: `<role>`
- フラグ: `<flag or none>`
- サービス: `<required availability>`

#### Evidence and cross-check

- スクリーンショット: `<app identity, feature, and discriminating state>`
- 動画: `<entry path, interaction, and final state>`
- 照合: `<read-only state or value that confirms the UI>`

#### Gotchas

- `<known dead end or wrong surface>`
- `<safe environment translation>`

## Fictional example

以下は架空のタスクアプリの機能である。あくまで例であり、Bennyに必須の機能ではない。

### Sign in

ユーザーがタスクアプリに入るための機能。

#### How a user gets there

- アプリを開き、`Sign in` を選ぶ。ショートカットはない。

#### How the control adapter drives it

- `open_app`、`click Sign in`、`fill credentials`、`click Continue` を実行すると、アイテム一覧が開く。
- サインアウトし、使い捨てのセッションを消去してリセットする。

#### Stable selectors

- ボタン `Sign in`、テキストボックス `Email` と `Password`、`data-component="sign-in-form"`

#### States to exercise

- default、focus-visible、submitting、disabled、loading、error

#### Preconditions and setup

- 使い捨てのアカウントと、利用可能な認証サービス

#### Evidence and cross-check

- ランディングページからアイテム一覧までを録画する。セッションの状態を読み取り専用で確認する。

#### Gotchas

- マーケティングページは対象の画面ではない。認証サービスがない場合は、ブロックとして扱う。

### Item list and detail

ユーザーがアイテムを一覧で見て、1つを開くための機能。

#### How a user gets there

- `Items` タブを開き、行を選ぶ。

#### How the control adapter drives it

- `select_tab Items` と `click <fixture item>` を実行すると、そのアイテムの詳細が開く。
- 詳細を閉じ、選択を解除してリセットする。

#### Stable selectors

- `Items` という名前のタブとリスト、fixtureの名前が付いた行、`data-component="item-detail"`

#### States to exercise

- loading、empty、error、selected、open、expanded

#### Preconditions and setup

- 名前の付いたfixtureのアイテム、読み取り権限、利用可能なアイテムサービス

#### Evidence and cross-check

- 選択状態と、それに一致する詳細のタイトルを示す。選択中のアイテムのIDを確認する。

#### Gotchas

- 検索結果は見た目が似ていることがあるが、別の経路を使う。

### Item editor

ユーザーがアイテムを作成または編集するための機能。

#### How a user gets there

- 詳細で `Edit` を選ぶか、一覧で `New item` を選ぶ。

#### How the control adapter drives it

- `click Edit`、`fill <field>`、`click Save` を実行すると、詳細が更新される。
- fixtureを元に戻してリセットする。

#### Stable selectors

- ボタン `Edit`、`New item`、`Save`、フォーム `Item editor`、ラベルに紐付いたフィールド

#### States to exercise

- default、focus-visible、dirty、validating、disabled、saving、error、success

#### Preconditions and setup

- 編集可能なfixture、書き込み権限、利用可能な保存サービス

#### Evidence and cross-check

- フィールドの変更から詳細の更新までを示す。保存されたアイテムの値を読み取り専用で確認する。

#### Gotchas

- フォームの状態を外から注入しない。読み取り専用の詳細フィールドはエディターではない。

### Settings

ユーザーが個人の設定を変更するための機能。

#### How a user gets there

- プロフィールメニューを開き、`Settings` を選ぶ。

#### How the control adapter drives it

- `open_menu Profile`、`click Settings`、`toggle <preference>` を実行すると、コントロールの表示が更新される。
- 設定を開始時の値に戻してリセットする。

#### Stable selectors

- ボタン `Profile`、メニュー項目 `Settings`、リージョン `Settings`、用途に基づく名前の設定属性

#### States to exercise

- closed、open、selected、focus-visible、disabled、loading、error

#### Preconditions and setup

- サインイン済みのテストアカウント、既知の設定値、利用可能な設定サービス

#### Evidence and cross-check

- メニューの経路と、コントロールの最終状態を示す。設定値を読み取り専用で確認する。

#### Gotchas

- OSの設定は別の画面である。

## Completeness checklist

- 再現可能なユーザー向け機能のすべてにセクションがある。
- どのセクションにも、ユーザーの経路、アダプターの操作、リセット方法が書かれている。
- セレクターには、ロール、名前、ARIA、安定したコンポーネントマーカー、用途に基づく名前の属性のいずれかを使っている。
- 生成されたクラスやDOM上の位置を使うセレクターがない。
- 関連する操作中、loading、empty、error、selected、expandedの各状態を網羅している。
- 認証、fixture、権限、フラグ、サービスが明記されている。
- スクリーンショット、動画、内部状態との照合の要件が明記されている。
- 誤った画面、行き止まり、安全な環境の読み替えが列挙されている。
- 実装の詳細は、実行時に調べるものとして残してある。

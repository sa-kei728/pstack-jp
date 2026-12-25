# Routing map example

このファイルを `.cursor/automations/benny/` の外(たとえば `.cursor/benny/routing.md`)にコピーし、プレースホルダーをすべて置き換える。`routing.map_path` にはコピー先を指定する。パックの更新時にコピーを上書きしてはならない。

トリアージのスキルは、このファイルをデータとして扱う。振り分け先を決めるには、報告または原因の追跡から得た証拠が必要である。キーワードが一致しただけでは足りない。

```yaml
routes:
  - name: "billing-example"
    match:
      product_areas:
        - "billing-area-placeholder"
      code_paths:
        - "billing-code-path-placeholder"
      error_signatures:
        - "billing-error-placeholder"
    destination:
      slack_channel: "billing-channel-placeholder"
      tracker_team: "billing-team-placeholder"
    owners:
      - "billing-owner-placeholder"
    allow_feature_owner_ping: false

  - name: "desktop-example"
    match:
      product_areas:
        - "desktop-area-placeholder"
      code_paths:
        - "desktop-code-path-placeholder"
      error_signatures:
        - "desktop-error-placeholder"
    destination:
      slack_channel: "desktop-channel-placeholder"
      tracker_team: "desktop-team-placeholder"
    owners:
      - "desktop-owner-placeholder"
    allow_feature_owner_ping: false

fallback:
  destination: ""
  owners: []
  allow_feature_owner_ping: false

ping_policy:
  default: "off"
  allow:
    - "configured-feature-owner"
    - "confirmed-regression-author"
  deny:
    - "broad-on-call-group"
    - "unverified-owner"
```

## Rules

- どのルートにも一致しない報告をすべて引き受けるチームがある場合を除き、`fallback.destination` は空のままにする。
- プロダクト領域、コードパス、エラーシグネチャには、変わりにくいものを使う。
- 公開するコピーに非公開データを含めない。
- 公開する例に、ユーザーやチャンネルの生のIDを貼り付けない。
- 機能オーナーへのメンションは、対象チームが同意するまで無効にしておく。
- 振り分け先の変更では、報告者にどこへ行けばよいかを伝える。オートメーションがほかのチャンネルへ転載することはない。

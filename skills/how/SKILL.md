---
name: how
description: "「Xはどう動いている?」(\"how does X work\") という質問、変更前のコードの案内、配置・所有・レイヤーに関する質問(「これはどこに置くべき?」(\"where should this live\")、「どのパッケージの担当?」(\"which package owns this\")、「このレイヤーで合っている?」(\"is this the right layer\"))に使う。サブシステムのアーキテクチャ、実行時の流れ、新しく加わった人向けのメンタルモデルを説明する。設計の動機を知りたいときは why を使う。"
disable-model-invocation: true
---

# How

コードベースを調べて、「Xはどう動いている?」という質問に答える。

範囲が曖昧なら、自分の解釈を述べたうえで調べる。ユーザーは後から方向を変えられる。

## 1. Explain

調査と説明を一度で行う、読み取り専用の汎用subagentを1つ起動する。Cursorでは `subagent_type: generalPurpose` と `readonly: true` を指定した `Task`、Claude Codeでは `Agent`(`subagent_type: general-purpose`)、OpenCodeでは `task`(`subagent_type: general`)、Codexでは `spawn_agent` を使う。拡張機能のないPiのように、ハーネスにsubagentのツールがなければ、調査と執筆を自分で行う。subagentには、ユーザーの質問と次の指示文を渡す。

> あなたは、シニアエンジニアに向けてアーキテクチャの説明を書く。コードベースを調査し、この領域に詳しくないシニアエンジニアが読めば、確かなメンタルモデルを得られる説明を書く。読み手が自信を持ってこの領域の作業を始められるくらい、アーキテクチャを十分に理解できるようにする。あなたにはコードベースの読み取り専用アクセスがある。

## 2. Present

subagentの出力を提示する。分かりやすくしたり、会話の文脈を補ったりする軽い編集はしてよい。大幅に書き直さない。

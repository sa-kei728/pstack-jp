---
name: unslop
description: "あらゆる文章から、AIが書いたと分かる癖を取り除く。"
disable-model-invocation: true
---

# Unslop

文章を編集し、AI特有のパターンを取り除く。下のパターンがないかを調べてから書き直す。意味を保ち、意図されたトーンに合わせる。

ルール番号は、ほかのスキルが引用する固定のidである。ルールを削除した場合、その番号は欠番になる。

3. 事実を何も加えない "-ing" 句を文末に付けない("highlighting..."、"ensuring...")。
5. 出どころの曖昧な引き合いを使わない("experts believe")。出典を挙げるか、削除する。
7. AI特有の語彙を使わない: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant。
8. "is" か "has" と書く。"serves as"、"stands as"、"boasts"、"features" は使わない。
9. "not just X, but Y" を使わない。要点をそのまま述べる。
10. 考えを無理に3つに揃えない。
11. 1つのものには1つの名前を使う。同じ名前を繰り返す。
12. XとYが実在する尺度の上にある場合を除き、"from X to Y" を使わない。
13. emダッシュ、enダッシュ、ダッシュ代わりのハイフンを使わない。その代わりに括弧を使うこともしない。ピリオドかコンマを使う。
14. コロンはリストや例の前に置く。文の途中で接続のために使うことは決してしない。
15. 固有名詞や頭字語を片端から太字にしない。
16. その行の内容を言い直すだけの、太字ラベルとコロンを使わない("**Performance:** Performance improved...")。ピリオドで終わり、後に新しい詳細が続く太字の書き出しは問題ない。
17. 見出しはsentence caseにする。
18. 飾りの絵文字を使わない。
19. 引用符はまっすぐなもの(straight quotes)を使う。
20. チャットボットの決まり文句を使わない("I hope this helps!"、"Let me know if...")。
22. 称賛や同意で書き始めない。直接答える。
23. 埋め草を削る。"In order to" は "to" にする。"it is important to note that" は削除する。
24. ぼかし表現は多くても1つにする: "may"。
25. ありきたりな結論を書かない。具体的な計画か事実を述べる。
26. 抽象的な比喩の名詞を使わない: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel。具体的な語を使う。
27. どう感じられるかではなく、何をするかを書く。仕組みか数値を挙げる。別のプロジェクトのドキュメントにそのまま載せても通用する文は削る。
28. 1文に1つの考えだけを書く。読者が読み返さなければならない文は分ける。
29. 能動態で書く。不明な場合や重要でない場合を除き、行為者を明示する。
30. 副詞を削るか、より強い動詞を使う。数値を示す。
31. 平易な語を使う。"utilize" や "leverage" ではなく "use" と書く。
32. 文字どおりの言い方があるなら、比喩、格言、コードの擬人化、比喩的な動詞を使わない。
33. 冠詞と動詞を備えた完全な文で書く。矢印や略語は言葉に直して書く。

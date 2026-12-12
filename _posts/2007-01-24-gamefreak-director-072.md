---
layout: gamefreak-director
title: '[GameFreak部长专栏] 第72回'
date: '2007-01-24'
permalink: /gamefreak-director/entry-072/
categories:
- 官方博客
- Game Freak
- 翻译资料
tags:
- Game Freak
- 增田顺一
- 宝可梦
- 官方博客
archive_type: gamefreak_director_column
gf_entry_no: 72
gf_entry_title: 【开发日记】《钻石·珍珠》战斗界面的设计巧思
gf_archive: 2007-01
gf_categories:
- ものづくりについて
- ポケモン
summary: 增田顺一介绍《宝可梦 钻石·珍珠》战斗界面的按钮布局、配色与触控判定，解释如何让操作更直观顺手。
gf_translation_title: 【开发日记】《钻石·珍珠》战斗界面的设计巧思
gf_translation_summary: 增田顺一介绍《宝可梦 钻石·珍珠》战斗界面的按钮布局、配色与触控判定，解释如何让操作更直观顺手。
search: true
source:
  title: 増田部長のめざめるパワー 第72回
  url: https://www.gamefreak.co.jp/blog/dir/2007/01/index.html
  archive_url: https://web.archive.org/web/*/https://www.gamefreak.co.jp/blog/dir/2007/01/index.html
  source_type: official_blog
gf_archive_id: masuda-072
translation_status: proofread
proofread_confidence: high
glossary_match_count: 1
glossary_missing_targets: []
entities:
  people:
    - "增田顺一"
  organizations:
    - "Game Freak"

---

<aside class="gf-director-translation-note"><strong>中文译稿已完成校对</strong><span>译文按原文段落、换行和图片位置整理；术语表检查结果记录在来源信息中。</span></aside>

## 中文译文

今天继续聊《宝可梦 钻石·珍珠》的话题。

战斗时显示在下屏上的“战斗”按钮，

那个按钮，意外地很大吧。

其实这背后是有原因的。

那就是它与接下来出现的 4 个招式之间的关联。

按下“战斗”之后，就算不移动手指，

直接在原来的位置再按一次，就能选中招式。

也就是说，不用挪动手指，就能连续点击操作。

我们想做的正是这样的设计。

而且，为了让玩家更容易明白这一点，我们还在“战斗”按钮的背后加上了 4 个招式的影子。

顺带一提……

哪怕按到招式影子的那一部分，系统也会判定为选择了“战斗”。

视觉上的位置与实际的判定范围并不一样。

这也是游戏制作中经常用到的小技巧。

目的就是尽可能让玩家不用挪动手指。

无论哪一个下屏界面，我们在设计时都细致地考虑了这一点。

另外，之所以给按钮区分颜色，

也是为了让玩家即使视线停留在上屏，只要余光扫到那个红色按钮，

就能自然认出那是“战斗”。

这样一来，玩家不必把目光移到下屏，

不用特意盯紧也能顺手操作。

招式也按照属性分别配上了不同的颜色，让人一目了然。

像这样区分颜色，看起来好像是很简单的事，

但单单这一步，就能借助颜色的符号性，让信息变得直观又明确。

就算还不识字的小朋友，也能顺利游玩。

从这个意义上来说，颜色也是非常重要的。

那么，再见。


<details class="gf-director-language"><summary>查看日文原文</summary>

今日もDPネタです。

バトルで下画面に表示される「たたかう」というボタン。

意外と大きいですよね、あれ。

それには訳があるんです。

それは、その次に出てくる技４つとの関係性。

「たたかう」を押したあと、指を動かさなくても

そのままの位置でもう一度ボタンを押せば技を選べる。

要するに指を移動させなくても連続タッチが出来る。

そういう設計にしたかったんです。

それで、更に分かりやすいように「たたかう」の後ろに技４つの影もつけてあるんです。

ちなみに、、、

その技の影の部分を押しても「たたかう」を選んだとみなしています。

見た目と実際の判定が違うのです。

ゲーム制作では良くやるテクニックですけどね。

出来るだけ指を動かさなくても良いように。

どの下画面でもそのことを細かく注意して設計しています。

また、色を変えているのも、

上画面を見ながらでも、なんとなく視野にある赤いボタン。

それが「たたかう」だと認識できるようにです。

こうすることで、下画面に目線を合わせなくても、

きっちりと見なくても操作できます。

技もタイプ別に色分けしてあって分かりやすくしています。

こういう色を変える事って単純なように見えますが、

たったそれだけで、記号性があるので分かりやすく明確になる。

文字を読めない小さな子供でも遊べるようになる。

そういう意味でも色はとても重要です。

では。


</details>

<details class="gf-director-language"><summary>查看官方英文版</summary>

I’ll write a bit more about Pokemon Diamond

and Pearl today, too.

When in a battle, the lower screen shows

the “FIGHT” button.

It’s a big button, isn’t it?

There’s a reason.

The button is big because of its relation

with the following four moves.

When you press the ‘FIGHT’ button,

you don’t have to move your finger to select

a move, only press the button once more.

In short, I’d like to enable continuous

touches without moving the finger.

I wanted to design it in such a way.

So, to make it even clearer, behind the

‘FIGHT’ button we added shadows of the four

moves.

Speaking of which…

Even when you touch on the shadow part of

the moves, it means you selected ‘FIGHT.’

How it looks and how it is actually judged

by the game are different.

This is a technique often employed in game development.

In order for players to keep the finger

in the same place as long as possible.

With regard to the lower screen, every scene

is carefully designed with that in mind.

Also, the color is different because,

even when you are looking at the top screen,

that red button is vaguely in sight, and

I want people to remember that it means ‘FIGHT.’

This way, you can keep on playing without

lowering your eyes to the lower screen,

without focusing your eyes.

The moves are labeled with different colors

according to their types so that you

can easily distinguish them.

Using different colors might seem a simple

thing, but it makes a huge difference in

understanding and distinguishing each move,

because colors are symbolic.

Also, little kids with no knowledge of

alphabets can play it.

In that sense colors are very important.

See ya.


</details>

---
layout: gamefreak-legacy-blog
title: 【工作日志】2009年心金·魂银开发随笔
date: '2009-09-25'
permalink: /gamefreak-staff/entry-145/
categories:
- 官方博客
- Game Freak
- 数字存档
tags:
- Game Freak
- Game Freak 员工
- 宝可梦
gf_source_tags: []
gf_blog_categories:
- ja: ポケモン
  zh: 宝可梦
archive_type: gamefreak_legacy_blog
gf_legacy_blog: staff
gf_legacy_post_id: 145
gf_history:
  early_versions: 9
  earliest_capture: '20090926210848'
  themes:
  - clean-minimal
  - staff01_wb
  - staff_hgss
  repaired_lines: 0
  edits: 1
gf_entry_title: 【工作日志】2009年心金·魂银开发随笔
gf_original_title: ＨＧ・ＳＳ 語っちゃいます！ その１
gf_translation_title: 【工作日志】2009年心金·魂银开发随笔
translation_available: true
summary: 程序组负责人森彰人介绍《宝可梦 心金·魂银》下屏菜单触摸化的开发思路，并分享“查看能力”界面中用红蓝字色提示性格加减能力值的小秘密。
translation_status: proofread
search: true
source:
  title: 晴れたり時々曇ったり · ＨＧ・ＳＳ 語っちゃいます！ その１
  url: http://www.gamefreak.co.jp/blog/staff/?p=145
  archive_url: https://web.archive.org/web/20130808162750/http://www.gamefreak.co.jp/blog/staff/?p=145
  source_type: official_blog_wayback
entities:
  people:
    - "森彰人"
    - "森本茂树"
  works:
    - "宝可梦 心金·魂银"
    - "宝可梦 钻石·珍珠"
    - "宝可梦 白金"
    - "宝可梦 红·绿"
  organizations:
    - "Game Freak"
    - "任天堂"

---

<div data-gf-language-panel="zh-CN">
大家好！

正如总监もりもと（森本）之前预告的那样，接下来预计共分8期，<br>

作为《宝可梦 心金·魂银》（以下简称《心金·魂银》）的发售纪念，<br>

我们将以《来聊聊心金·魂银！》为题，陆续刊载参与开发的工作人员的分享。<br>

敬请期待！

作为第1期，这次由开发部程序员森负责。<br>

在《心金·魂银》项目中，我担任程序组负责人。

<figure class="gf-legacy-image"><a href="/assets/images/gamefreak-legacy/staff/145/mori090925-bf8fed83.jpg" target="_blank" rel="noopener"><img src="/assets/images/gamefreak-legacy/staff/145/mori090925-bf8fed83.jpg" alt="森です。" loading="lazy"></a></figure>

程序这份工作，简单来说，就是写下大量数学公式，<br>

重现策划要求的动作表现，<br>

把美术设计师绘制的图像显示在游戏画面上，<br>

让音效设计师创作的乐曲在恰当的时机<br>

播放出来——也就是扮演着将各种游戏素材黏合在一起的“胶水”角色。<br>

大家明白了吗？明白啦！那就好。

这次的《心金·魂银》相比《宝可梦 钻石·珍珠》与《宝可梦 白金》<br>

加入了形形色色的改动，<br>

而首先要说的一大变化，就是按X键打开的菜单<br>

从上屏移到了下屏。

菜单会一直常驻在画面上。<br>

随时都能调用功能，真方便！如果大家能有这样的感受，我会非常开心。

程序组以“下屏化”为课题，<br>

将各种菜单都重新改造成了能用触摸屏操作的样式，<br>

这就是我们所做的工作。<br>

为什么要特意改动，而不沿用已经发售的《钻石·珍珠》与《白金》<br>

那套设计呢？<br>

我想，这源于《心金·魂银》项目启动之初，<br>

总监もりもと所提出的主题。

总监もりもと提出的主题是“怀旧而又新鲜”。

“怀旧”的部分，在于这是 Game Boy 版的重制；<br>

而“新鲜”的部分之一，正是下屏化。<br>

《宝可梦》系列自1996年<br>

发售的《宝可梦 红·绿》算起，如今已迈入第13个年头，<br>

但肯定也有不少玩家是借由任天堂DS才第一次接触游戏的。<br>

对这样的玩家而言，他们会不会希望更多地使用触摸屏，<br>

来进行更直观的操作呢？<br>

我理解もりもと正是想回应这部分玩家的需求，才决定踏入“下屏化”<br>

这个课题的。

无论是觉得怀念的老玩家，<br>

还是初次接触的新玩家，<br>

我们都将希望所有人都能玩得开心的心意满满融入了游戏中。<br>

请一定要亲自上手体验看看！

顺便说个只在这里分享的小秘密……<br>

大家想不想知道宝可梦“查看能力”画面的隐藏细节呢？<br>

在名为“能力”的第2页上屏画面里，<br>

仔细观察“攻击、防御、特攻、特防、速度”<br>

这几个字，就会发现它们微微带着一点红色或蓝色。

其实，这代表宝可梦的“性格”<br>

让对应能力产生了些许变化。<br>

比如性格为“马虎”的宝可梦，<br>

“特防”就会显示成蓝色，“特攻”则会显示成红色。<br>

红色表示该项能力有所提升，蓝色则表示有所下降。<br>

想在对战中变强！有这样想法的玩家不妨<br>

多留意一下这里，说不定就能比身边的人更占优势！<br>

……也许吧。你不这么觉得吗？你也这么觉得吧！

以上就是程序员森的分享。<br>

下一期《来聊聊心金·魂银！》也敬请期待！

<figure class="gf-legacy-image"><a href="/assets/images/gamefreak-legacy/staff/160/hgss_bn-d8057b57.jpg" target="_blank" rel="noopener"><img src="/assets/images/gamefreak-legacy/staff/160/hgss_bn-d8057b57.jpg" alt="ポケットモンスター ハートゴールド・ソウルシルバー 公式サイト" loading="lazy"></a></figure>

<br>
</div>

<div data-gf-language-panel="ja" hidden>
こんにちは！

ディレクターもりもとから告知があったようにこれから全８回の予定で<br>

ポケットモンスター ハートゴールド・ソウルシルバー（以下ＨＧ・ＳＳ）の発売記念として、<br>

『ＨＧ・ＳＳ 語っちゃいます！』と題して、開発に関わったスタッフの話を掲載していきます。<br>

お楽しみに！

第１回目となる今回は開発部プログラマーのもりが担当します。<br>

ＨＧ・ＳＳプロジェクトではプログラムリーダーを務めました。

<figure class="gf-legacy-image"><a href="/assets/images/gamefreak-legacy/staff/145/mori090925-bf8fed83.jpg" target="_blank" rel="noopener"><img src="/assets/images/gamefreak-legacy/staff/145/mori090925-bf8fed83.jpg" alt="森です。" loading="lazy"></a></figure>

プログラムの仕事というのは、簡単に言うと数学の式をたくさん書いて<br>

プランナーの指示した動きを再現したり、<br>

グラフィックデザイナーの書いた絵をゲームの画面に表示したり、<br>

サウンドデザイナーの書いた曲をいい場所で<br>

鳴らしたりするというゲームの素材をくっつける接着剤みたいな役割になります。<br>

理解していただけましたか！そうですか！良かったです。

今回のＨＧ・ＳＳでは、ダイヤモンド・パール・プラチナ バージョンから<br>

色々な変更が加えられていますが、<br>

まずは大きな変更点としてＸボタンで開くメニューが<br>

上画面から下画面に移っている事が挙げられると思います。

ずっと画面にメニューが表示されっぱなしです。<br>

いつでも機能が呼び出せる！便利！そう思っていただけると嬉しいです。

プログラムチームでは「下画面化」という仕事として<br>

様々なメニューをタッチスクリーンで操作できるように<br>

作り変えるという作業を行いました。<br>

どうして既に発売されているダイヤモンド・パール・プラチナ<br>

と同じにしなかったのか？<br>

それはこのＨＧ・ＳＳのプロジェクト発足時から<br>

ディレクター森本が掲げてきたテーマにあると思います。

ディレクター森本が掲げてきたテーマは「懐かしく新しい」でした。

「懐かし」という部分はゲームボーイ版のリメイクという部分、<br>

「新しい」部分の一つが下画面化です。<br>

ポケットモンスターシリーズは1996年に<br>

発売された「赤・緑」から13年目を迎えていますが、<br>

ニンテンドーＤＳで初めてゲームに触れたというユーザーの方もいるはずです。<br>

そういうユーザーはもっとタッチスクリーンを使って<br>

直感的に操作したいと考えるのではないか？<br>

森本はそういう部分を汲み取りたいと考え「下画面化」という<br>

テーマに踏み込んだのだと僕は受け取りました。

懐かしいと思ってくれるユーザー、<br>

初めて触ってくれるユーザーどちらにも<br>

楽しんでもらえるようにという思いを詰め込んだつもりです。<br>

是非手にとって見てください！

ところで、ここだけの話なんですが…<br>

ポケモンの「つよさをみる」画面の秘密を知りたくないですか？<br>

「のうりょく」という２ページの上画面なんですが、<br>

「こうげき・ぼうぎょ・とくこう・とくぼう・すばやさ」<br>

という字をよーく見るとちょっとだけ赤かったり、青かったりしているんです。

実はコレ、ポケモンの『せいかく』で少しだけ<br>

能力に変化が起きている事を示しています。<br>

例えば「うっかりやなせいかく」のポケモンは<br>

『とくぼう』が青い字に、『とくこう』が赤い字になっています。<br>

赤は強さが上がっている、青は強さが下がっている事を知らせているんです。<br>

バトルが強くなりたい！という人はここを<br>

気にしてみると周りの人より有利になれる！<br>

…かもしません。そう思いませんか。思いますよね！

という事でプログラマーのもりでした。<br>

次の『ＨＧ・ＳＳ　語っちゃいます！』もお楽しみに！

<figure class="gf-legacy-image"><a href="/assets/images/gamefreak-legacy/staff/160/hgss_bn-d8057b57.jpg" target="_blank" rel="noopener"><img src="/assets/images/gamefreak-legacy/staff/160/hgss_bn-d8057b57.jpg" alt="ポケットモンスター ハートゴールド・ソウルシルバー 公式サイト" loading="lazy"></a></figure>

<br>
</div>

<aside class="gf-legacy-revision" aria-label="修订记录">
<strong>修订记录</strong><p>对照 Web Archive 里更早的快照，这篇在原站上改过：</p>
<ul><li><span>2009 年 10 月的存档版本</span><q lang="ja">ディレクターもりもとから告知があったようにこれから全６回の予定で</q><span>后来改为</span><q lang="ja">ディレクターもりもとから告知があったようにこれから全８回の予定で</q></li></ul>
</aside>

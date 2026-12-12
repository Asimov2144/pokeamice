---
layout: gamefreak-director
title: '[GameFreak部长专栏] 第126回'
date: '2008-02-29'
permalink: /gamefreak-director/entry-126/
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
gf_entry_no: 126
gf_entry_title: 【开发日记】《宝可梦 皮卡丘》叫声诞生记
gf_archive: 2008-02
gf_categories:
- ポケモン
summary: 增田顺一回顾《宝可梦 皮卡丘》中皮卡丘语音叫声的制作幕后，详解如何用自制转换器将波形转为1比特数据并在 Game Boy 上高速播放的巧妙技术。
gf_translation_title: 【开发日记】《宝可梦 皮卡丘》叫声诞生记
gf_translation_summary: 增田顺一回顾《宝可梦 皮卡丘》中皮卡丘语音叫声的制作幕后，详解如何用自制转换器将波形转为1比特数据并在 Game Boy 上高速播放的巧妙技术。
search: true
source:
  title: 増田部長のめざめるパワー 第126回
  url: https://www.gamefreak.co.jp/blog/dir/2008/02/index.html
  archive_url: https://web.archive.org/web/*/https://www.gamefreak.co.jp/blog/dir/2008/02/index.html
  source_type: official_blog
gf_archive_id: masuda-126
translation_status: proofread
proofread_confidence: high
glossary_match_count: 4
glossary_missing_targets: []
entities:
  people:
    - "增田顺一"
  works:
    - "宝可梦 皮卡丘"
  organizations:
    - "任天堂"
    - "Creatures"
    - "Game Freak"

---

<aside class="gf-director-translation-note"><strong>中文译稿已完成校对</strong><span>译文按原文段落、换行和图片位置整理；术语表检查结果记录在来源信息中。</span></aside>

## 中文译文

12周年纪念企划第二弹！

《宝可梦 皮卡丘》

像动画里的皮卡丘一样，游戏里的皮卡丘也会叫出“皮卡丘”的声音。

由于 Game Boy 并不具备高性能的采样功能，

我们无论如何都得另想办法，让它叫出“皮卡丘”。

于是，当时也兼任程序员的我增田，

制作了一个把语音转换成1比特数据的转换器，

并编写了用来播放这些数据的程序。

其原理是这样的……

首先，用采样器之类的设备将声音数字化。

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_01_s.jpg" alt="" loading="lazy">

※这段波形是帝牙卢卡的叫声。用波形来看大概就是这种感觉。

放大之后，是这个样子。

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_02_s.gif" alt="" loading="lazy">

再进一步放大，

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_03_s.gif" alt="" loading="lazy">

就几乎呈现出数字化的状态了。波形已经作为音量数据被数值化。

接着，用转换器把这些数据转换成0和1。

转换成的数据大概像这样……

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_04_s.gif" alt="" loading="lazy">

就是这种感觉。（图中红色的0和1）

把哪一档电平判定为1也会影响到最终的音质，所以转换器里预先准备了好几种转换方式。

接下来，把这些0和1借助 Game Boy 的点击噪声（啪滋！）来还原：

0就不发声，1就发声——以极高的速度反复执行这一操作。

而“高速执行”这一点，正是关键所在。

速度越快，音质就越好。

就这样，“皮卡丘”的叫声大功告成。

<img src="/assets/images/gamefreak-director/archive/126/multi/pt0229_05.jpg" alt="" loading="lazy">

<p class="gf-director-spacer"></p>

就算现在听起来也依然好可爱……

那么，再见。

(c)1995,1996,1998 Nintendo/Creatures Inc./GAME FREAK inc.


<details class="gf-director-language"><summary>查看日文原文</summary>

１２周年記念企画第二弾！

「ポケットモンスター　ピカチュウバージョン」

アニメのピカチュウのように、ピカチュウが”ピカチュウ”と鳴きます。

ゲームボーイでは高性能なサンプリングの機能はありませんから、

どうにかして、”ピカチュウ”と鳴かせなければなりません。

そこで、当時プログラマでもあったマスダは、

音声を１ビットデータにするコンバータを作成し、

それを再生するプログラムを組みました。

仕組みとしては、、

まず、サンプラーなどの機材で音をデジタル化します。

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_01_s.jpg" alt="" loading="lazy">

※この波形はディアルガの鳴き声です。波形ではこんな感じになります。

拡大すると、こんな感じ。

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_02_s.gif" alt="" loading="lazy">

さらに拡大すると、

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_03_s.gif" alt="" loading="lazy">

ほぼ、デジタルな状態に。波形は音量データとして数値化されています。

これをコンバーターで、０と１に。

データとしては、、、

<img src="/assets/images/gamefreak-director/archive/126/ja/pt0229_04_s.gif" alt="" loading="lazy">

こんな感じに。（画像の赤い０と１）

どのレベルを１にするかでも音に影響するので、コンバーターには変換方式をいくつか用意しておきます。

この０と１をゲームボーイのクリックノイズ（ブチツ！）といった音で、

０は鳴らさない。１は鳴らす。というのを高速に行います。

この高速に行う、というのがポイント。

早いほど良い音になります。

”ピカチュウ”の完成です。

<img src="/assets/images/gamefreak-director/archive/126/multi/pt0229_05.jpg" alt="" loading="lazy">

<p class="gf-director-spacer"></p>

いま聞いても可愛い。。。

では。

(c)1995,1996,1998 Nintendo/Creatures Inc./GAME FREAK inc.


</details>

<details class="gf-director-language"><summary>查看官方英文版</summary>

Pokemon 12th anniversary column PART 2!

“Pokemon YELLOW”

In this game, Pikachu cries “pikachu!”, like TV animation.

Of course, there is no such high quality sampling function

on the Game Boy hardware.

Therefore, we must think different way to recreate

the cry of “pikachu!”.

At that time, I was a programmer and I came up with

following idea to solve this problem.

Program the converter to make the sound into

one bit data, and recreating the sound.

The structure is as follows.

First of all, make the sound degitalize using

the equipment, suich as a sampler.

<img src="/assets/images/gamefreak-director/archive/126/en/pt0229_01_s_en.jpg" alt="" loading="lazy">

*This is the wave of DIALGA’s cry.

Here’s the maximized picture.

<img src="/assets/images/gamefreak-director/archive/126/en/pt0229_02_s_en.gif" alt="" loading="lazy">

Enlarged.

<img src="/assets/images/gamefreak-director/archive/126/en/pt0229_03_s_en.gif" alt="" loading="lazy">

Almost completely degitalized.

Above waves are numerated as sound data.

Then, convert them into “0″ and “1″.

Detail data are…

<img src="/assets/images/gamefreak-director/archive/126/en/pt0229_04_s_en.gif" alt="" loading="lazy">

like above picture.

Since the sound differs depend on

how we set the level of “1″, few different

converting systems were prepared.

Using the Game Boy’s click noise (beep!) to make

“0″ as a silent, and “1″ to sound.

The important part is, to recreate them with very fast speed.

Faster the better. It will give us a nice sound.

Ta-da! “pikachu” is done!

<img src="/assets/images/gamefreak-director/archive/126/multi/pt0229_05.jpg" alt="" loading="lazy">

<p class="gf-director-spacer"></p>

It still sounds cute…

See ya.

(c)1995,1996,1998 Nintendo/Creatures Inc./GAME FREAK inc.


</details>

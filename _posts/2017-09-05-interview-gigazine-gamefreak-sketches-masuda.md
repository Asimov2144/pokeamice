---
archive_type: interview_translation
layout: interview-editorial
title: GIGAZINE 独家特写 GAME FREAK 档案库：从《红／绿》到《日月》绝密手稿大公开——增田顺一与大森滋谈初代汇编极限优化与宝可梦设计原案
subtitle: Game Informer 珍贵影像纪实：盖有“丸秘”印章的特殊球原案、电脑崩溃两天的开发惨剧、8 字节控制正弦波与 40 种波形拼出 151 只叫声的技术揭秘
date: 2017-09-05 12:37:00 +0900
author: GIGAZINE 編集部 / Game Informer
source_url: https://gigazine.net/news/20170905-pokemon-early-design-documents/
categories:
- developer-interviews
- official-archives
tags:
- '增田顺一'
- '大森滋'
- 'Game Freak'
- 'GIGAZINE'
- 'Game Informer'
- '开发手稿'
- '汇编语言'
- '叫声合成'
- '初代红绿'
- '宝可梦 太阳·月亮'
- '底层架构'
era_skin: '2016'
original_lang: ja
interview_id: PKMN-0070
hero_image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s01.webp
workflow:
  proofreading: manual-verified
parallel_items:
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/00_m.jpg
  alt: 大森滋手持《宝可梦 太阳·月亮》宝可梦清爽乐手绘企划速写本
  hidden: true
- type: heading
  level: 2
  translation: 开发资料与采访视频
- original: シリーズ累計販売本数が2億本を突破したゲーム「ポケットモンスター」のゲーム音楽を作曲したりディレクターやプロデューサーを務めてきた増田順一さんに、ポケットモンスター 赤・緑やポケットモンスターブラック・ホワイト、ポケットモンスター サン・ムーンなどの開発秘話を聞いたり初期デザインやアイデアスケッチなどを見せてもらう、という貴重なムービーが公開されています。An Exclusive Look At Pokémon’s Early Design Documents - YouTube
  translation: "曾为累计销量突破 2 亿份的《宝可梦》系列作曲，并历任总监和制作人的增田顺一接受采访，讲述《宝可梦 红·绿》《宝可梦 黑·白》《宝可梦 太阳·月亮》等作的开发秘闻，并展示初期设计与创意草图的珍贵视频现已公开。"
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/yt_thumb.webp
  alt: Game Informer 采访视频封面图：妙蛙草插画与摊开的《宝可梦》早期程序任务清单活页夹
- original: 'Game Informer が公開しているインタビュー動画：[An Exclusive Look At Pokémon’s Early Design Documents (YouTube)](https://www.youtube.com/watch?v=9l8V_eQ6wGQ)'
  translation: 'Game Informer 公开的采访视频：[An Exclusive Look At Pokémon’s Early Design Documents (YouTube)](https://www.youtube.com/watch?v=9l8V_eQ6wGQ)'
- original: インタビューに応えてくれるのはゲームフリークの増田順一さん。
  translation: 接受采访的是 Game Freak 的增田顺一。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s01.webp
  alt: 接受 Game Informer 采访的 Game Freak 增田顺一，背后摆有皮卡丘玩偶与宣传板
- type: heading
  level: 2
  translation: 《金·银》的纸质企划资料
- speaker: 增田顺一
  original: ゲーム開発における資料などのアーカイブについて質問され、増田さんは「最近は保管プロセスがあるけど、昔はFAXとかで送信しているような紙ベースでやっていたもので、コンピューターで絵を描いたりもしていなかったのでなかなかものが残っていないですよね。特に赤・緑時代とかルビー・サファイア時代はこういうものを見せるとも思っていなかったのでね」と笑いながら回答。
  translation: 当被问及游戏开发资料的存档管理时，增田笑着回答道：“如今有了保管流程，但过去都是靠传真机传送之类的纸质办公，也不用电脑画画，所以很难留存下来。尤其是《红·绿》时代和《红宝石·蓝宝石》时代，当时压根没想过会把这些东西拿出来给人看呢。”
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s02.webp
  alt: 翻开的黑色资料夹中保存的早期城镇建筑手绘线稿与精灵球设计草图
- original: ポケットモンスター 金・銀に登場するガンテツボールの種類やボールの材料などが書かれた資料。紙の右上には丸秘のはんこが押されています。
  translation: 记载了《宝可梦 金·银》中登场的钢铁先生特制球（柑果球）种类及制球材料等内容的资料。纸张右上角盖有“丸秘”印章。
- type: heading
  level: 2
  translation: 《红·绿》的开发日记与内存分配
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s03.webp
  alt: 增田顺一翻看《宝可梦 红·绿》Game Boy 内存管理说明活页资料
- original: 手で示している部分にあるのは、赤・緑時代のプログラムのバックの何がどこに入っているのかを示すメモ。
  translation: 他手指所指的位置，是一张标注《红·绿》时代程序内存库（Bank）各处存放内容的便签。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s04.webp
  alt: 增田顺一指着纸质表格，说明《宝可梦 红·绿》各宝可梦数据存放的内存库分布
- speaker: 增田顺一
  original: さらに、開発当時の報告書には「コンピューターのクラッシュにより2日のロス」と書かれているそうです。当時の報告書を見ながら増田さんは、「昔はコンピューターがよくクラッシュしていたので、ポケモン消えなくてよかったと思います」と語ります。
  translation: 此外，当时的开发报告中还写着“因电脑崩溃损失了两天工期”。增田看着当年的报告说：“以前电脑经常崩溃，所以我觉得宝可梦数据没消失真是太好了。”
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s05.webp
  alt: 增田顺一翻开早期开发报告书，纸上记录着因电脑崩溃损失两天工期的备注
- original: ルビー・サファイアの資料には、レジロック・レジアイス・レジスチルという3体のポケモンをゲットするためのイベントに点字を盛り込む、というアイデアについて書かれています。
  translation: 《红宝石·蓝宝石》的资料中，记载了在收服雷吉洛克、雷吉艾斯、雷吉斯奇鲁这三只宝可梦的事件里加入盲文（点字）要素的构想。
- type: heading
  level: 2
  translation: 《黑·白》时期的速写本
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s06.webp
  alt: 翻开的《宝可梦 红宝石·蓝宝石》早期企划文档，内含三只巨人宝可梦盲文解谜构想页面
- original: 資料のアーカイブを意識し始めたのは2010年に発売されたブラック・ホワイトの開発からだそうで、そこからはアイデアスケッチなどに日にちも書き込むようになったそうです。また、手書きでのアイデア出しも続けており、紙の資料としてまとめやすいからか、スケッチブックを使うようになっていったとのこと。
  translation: 据说，他们开始有意识地建立资料档案是从 2010 年发售的《宝可梦 黑·白》开发时期起步的，自那以后会在创意草图上标注日期。手写构思点子的习惯也一直延续下来，或许是便于整理成纸质资料，大家逐渐改用速写本记录。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s08.webp
  alt: 增田顺一双手展示像日记一样按日期记录早期企划思路的手写笔记本
- original: 「ウインドウのシステムがどう」といった具合に、ちょっとしたことでも思いついたことを書き込んでいる模様。
  translation: “窗口系统该怎么做”——看来即便是些零碎想法，只要想到都会随手记下来。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s09.webp
  alt: 增田顺一展示写有“黑森林”与“白城镇”早期版本构想的笔记本内页
- original: 人と会話するというのはローカライズが大変なので、文章の組合わせをやめてスタンプにできないか、と考えたメモ。
  translation: 玩家间对话的本地化工作极为繁重，因此曾构想放弃语句组合、改用简易图章来交流的备忘录。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s11.webp
  alt: 增田顺一展示记录着以简易图章替代文字交流构想的手写草稿页
- speaker: 增田顺一
  original: 「こういうの(紙に)に書いておくと、このアイデアから次のアイデアに進められるというか、アイデアにアイデアを重ねられるので。イラストとかもそうだし、こういうもの(紙にアイデアが残されている)があったときに、それじゃあこういうもの(新しいアイデア)が出せるね、と次々プラスに転じていける」と、アイデアを残しておくことの重要性を語る増田さん。
  translation: “像这样（写在纸上）留下来，就能从这个点子推进到下一个点子，在点子上不断叠加新点子。插画也一样，有了留在纸上的内容，就会想到‘那还能衍生出这样的新点子’，接连往好的方向拓展。”增田如此讲述了留存创意记录的重要性。
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s12.webp
  alt: 增田顺一在镜头前翻阅写满日期与批注的《宝可梦 黑·白》企划日记本
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s13.webp
  alt: 桌面铺开的鲤鱼王设定稿及多张早期宝可梦场景概念插画
- original: 例えば、バトルで自分の手持ちポケモンが振り向くというアイデアをブラック・ホワイト時代に考案したそうですが、これはブラック・ホワイトには実装できなかったそうです。また、メモにはポケモンの性格で振り向くかどうかを決めると書いてあるそうですが、実際にはポケモンをかわいがると振り向くようになるという仕様にして、X・Yで実装することになったとのこと。
  translation: 例如，他们在《宝可梦 黑·白》时期曾构思过让己方同行宝可梦在对战中回头的点子，但当时未能实装。另外，笔记中原本写着根据宝可梦的性格来决定是否回头，后来改为疼爱宝可梦就会回头，并最终在《宝可梦 X·Y》中实装。
- type: heading
  level: 2
  translation: 大森滋的《太阳·月亮》速写
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s14.webp
  alt: 增田顺一展示记录着未在《黑·白》实装、后来演变为《X·Y》宝可友友回头互动的笔记页
- original: サン・ムーンでディレクターを務めた大森滋さんも登場。
  translation: 担任《宝可梦 太阳·月亮》总监的大森滋也登场亮相。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s16.webp
  alt: 接受采访的《宝可梦 太阳·月亮》总监大森滋侧脸特写
- original: 実際に会議をしながらスケッチブックにアイデアやスケッチを書くそうで、イメージを共有するために大きなスケッチブックを使用しているとのこと。以下のスケッチブックに描かれているのはサン・ムーンの、バトル開始時のトレーナーやポケモンの登場シーンの流れを記したもの。
  translation: 他们会在开会时直接在速写本上记录想法和草图，为了便于共享画面构想而特意选用大开本速写本。下面这本速写本上画的，正是《太阳·月亮》中对战开始时训练家与宝可梦登场流程的分镜。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s17.webp
  alt: 大森滋手持大开本速写本，展示《宝可梦 太阳·月亮》进入对战与收服宝可梦的分镜草图
- original: さらに、サン・ムーンで実装されたポケリフについてのアイデアメモ。ポケリフレを通してどうやってポケモンと仲良くなるのかのプロセスや、各動作に至るまで細かくアイデアがメモされています。
  translation: 此外还有《太阳·月亮》中“宝可梦清爽乐”的创意笔记，细致记录了如何通过宝可梦清爽乐与宝可梦增进感情的过程乃至各个具体动作。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s18.webp
  alt: 大森滋手指大开本速写本上《宝可梦 太阳·月亮》宝可梦清爽乐的照顾功能构想图
- original: 以下の資料は戦闘時に与えるダメージに関するパラメーター。しかし、「プログラムしながらどんどん数字とか変えてるから、ここに書かれてる数字が正しいかは別になってくる」とのこと。
  translation: 以下资料是对战伤害相关的参数表。不过据称，“因为一边写程序一边不断调整数值，所以纸上写的数字准不准确就另当别论了”。
- type: heading
  level: 2
  translation: 声音程序与宝可梦叫声
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s19.webp
  alt: 大森滋指着摊开的资料夹内页，展示当年记录的战斗伤害参数表
- speaker: 增田顺一
  original: また、「赤・緑時代はアセンブリ言語で書いてるので、かけ算もない言語なので、足し算を回数することでかけ算にしている」と、赤・緑の開発当初を振り返りながら懐かしむ増田さん。
  translation: 此外，增田顺一怀念起《红·绿》开发初期的情形：“《红·绿》时代是用汇编语言写的，这种语言连乘法都没有，只能靠反复做加法来实现乘法。”
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s20.webp
  alt: Game Boy《宝可梦》初代道馆门口实机游戏画面，字幕说明初代与金银均用汇编语言编写
- original: 現在ならばサインカーブを使えばいくらでも細かくデータをとれますが……
  translation: 如今用正弦波曲线可以要多精细就取多精细的数据，但……
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s21.webp
  alt: 增田顺一站在白板前用黑色马克笔绘制正弦波曲线进行讲解
- original: 昔は曲線に沿って無数のデータを記録するということはできませんでした。
  translation: 过去无法沿着曲线记录无数数据点。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s22.webp
  alt: 白板特写：增田顺一在标有 SIN 的正弦波曲线上用密集短线示意大量数据点
- original: そこで、データの数を減らすためにプラス部分を8つのデータで簡易に表し……
  translation: 于是为了减少数据量，便将正半周用 8 个数据点简化表示……
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s23.webp
  alt: 增田顺一在白板正弦波的正半周上标出 8 个采样点以演示数据简化方法
- speaker: 增田顺一
  original: マイナス部分はプラス部分を反転させること表現したそうです。これにより、サインカーブを8バイトと1ビットでコントロールできたとのこと。
  translation: 负半周则通过翻转正半周来表现。由此，仅用 8 字节加 1 比特便能控制整条正弦波曲线。
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s24.webp
  alt: 白板正弦波示意图完整画面，上方标有数字 8 及正负符号以说明 8 字节加 1 比特编码
- original: また、ポケモンのサウンドプログラムも、赤・緑時代は増田さんが自身で書いていたそうです。鳴き声は以下のように複数の波形を作って表現していたそうです。
  translation: 此外，《红·绿》时代的宝可梦音频程序也是由增田亲自编写的。宝可梦叫声通过构建多种波形来表现，如下所示。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s25.webp
  alt: 增田顺一在白板上画出方波图形，讲解 Game Boy 音频的 A、B 两种基础波形
- speaker: 增田顺一
  original: 指で示しているのがAパターンの波形。この波形が「プー」という音を鳴らすとします。
  translation: 手指所指的是 A 模式波形，假设它会发出“噗——”的声音。
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s27.webp
  alt: 增田顺一用左右手指分别指向白板上方波的 A 段窄脉冲与相邻波形区间
- speaker: 增田顺一
  original: こちらはBパターンの波形で、「ポー」という音を鳴らします。
  translation: 这边是 B 模式波形，会发出“啵——”的声音。
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s28.webp
  alt: 增田顺一双手指着白板上标注为 B 模式的较宽脉冲波形区段
- original: AとBの違いはマジックで書いている部分の長さの違いです。
  translation: A 与 B 的区别在于马克笔所画区段的长度不同。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s26.webp
  alt: 增田顺一用马克笔在白板方波顶部标出脉宽长度差异以解释不同音色
- original: 赤・緑ではこの異なる波形を切替えて、「プポポプポ」といった具合にポケモンの鳴き声を表現したそうです。ベースとなる音は40種類ほどしか存在しないそうで、音の長さと音程を変えることで各ポケモンの進化形の鳴き声なども作ったとのこと。
  translation: 在《红·绿》中，正是通过切换这些不同波形，来表现“噗啵啵噗啵”般的宝可梦叫声。基础音源据说只有约 40 种，通过调整音长与音高，便制作出包括各宝可梦进化形在内的各种叫声。
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s29.webp
  alt: Game Boy《宝可梦》皮卡丘与妙蛙种子对战实机画面，说明初代以约 40 种基础叫声变化时长与音高
- speaker: 增田顺一
  original: 最後は「ポケモンの鳴き声がどこか似ているように感じるのはそういった理由から」と増田さんが語り、ムービーは終了です。
  translation: 最后，增田说道：“大家觉得有些宝可梦的叫声听起来莫名相似，正是这个原因。”视频至此结束。
  role: answer
- type: image
  image: /assets/img/interviews/2017-09-05-interview-gigazine-gamefreak-sketches-masuda/s30.webp
  alt: 增田顺一微笑着总结初代宝可梦叫声听起来彼此相似的原因
interviewee: 增田顺一、大森滋
source:
  title: ポケットモンスターがどうやって作られているのかが垣間見えるデザイン・アイデアスケッチなどの貴重な資料＆インタビューが聞けるムービーが公開中
  url: https://gigazine.net/news/20170905-pokemon-early-design-documents/
entities:
  people:
  - "增田顺一"
  - "大森滋"
  works:
  - 宝可梦 红·绿
  - 宝可梦 太阳·月亮
summary: "Game Informer 探访 Game Freak，增田顺一公开早期开发手稿并接受采访，谈及《宝可梦 红·绿》《宝可梦 金·银》《宝可梦 红宝石·蓝宝石》《宝可梦 黑·白》《宝可梦 太阳·月亮》等作品。他提到《红·绿》以汇编语言开发、无乘法指令只能累加实现，正弦波以 8 字节加 1 比特表示，叫声基础音源约 40 种；《金·银》柑果球资料盖有“丸秘”印章；《红宝石·蓝宝石》雷吉洛克、雷吉艾斯与雷吉斯奇鲁事件曾构思盲文解谜；档案管理自 2010 年《黑·白》起有意识建立。总监大森滋展示《太阳·月亮》对战登场分镜与宝可梦清爽乐笔记。"
dek: "增田顺一与大森滋公开《宝可梦》早期手稿与开发细节"
topics:
- "开发流程"
- "系统设计"
- "角色设计"
- "音乐制作"
- "地区设定"
mentions:
  people:
  - "增田顺一"
  - "大森滋"
  works:
  - "宝可梦 金·银"
  - "宝可梦 红宝石·蓝宝石"
  - "宝可梦 黑·白"
  - "宝可梦 X·Y"
---

编译说明：小标题为便于阅读所加；正文依据 GIGAZINE 对采访视频的图文介绍整理。

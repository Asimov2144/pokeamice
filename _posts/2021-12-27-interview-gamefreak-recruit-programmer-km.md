---
archive_type: interview_translation
layout: interview-editorial
title: GAME FREAK 官方研发总监特写 K.M.：我们所研发的，正是 GAME FREAK 的未来
title_ja: 開発しているのは、ゲームフリークの未来です。｜プログラマ社員紹介 K.M.
date: 2019-12-11 10:00:00 +0900
recruit:
  page: interview-pg-km
  version: '2019-12-11'
  capture: '20191211215625'
  date_basis: 2019 年 12 月招聘站改版时的首批人物页（Wayback 首见 2019-12-11）
era: '2019'
era_skin: '2019'
categories:
- developer-interviews
- gamefreak-recruit
tags:
- Game Freak
- K.M.
- 研发部
- 自研引擎
- 图形渲染
- R&D
- 招聘访谈
interview_id: PKMN-1016
publication: Game Freak 採用情報
original_link: https://www.gamefreak.co.jp/recruit/interview-pg-km/
author: Game Freak 官方
interviewee: K.M.
original_lang: ja
translation_lang: zh-CN
summary: GAME FREAK 官方程序员员工介绍：曾在大型游戏厂商任职 15 年、两次登上 CEDEC 演讲并担任渲染与首席程序员的 K.M.，分享被 Switch 时代《宝可梦》渲染技术成长空间所吸引而跳槽加入 GAME FREAK 研发部的经历；阐释因系列拥有逾 1,000 种形状各异的模型、市面上并无现成引擎能完美应对，因而立志自研引擎并规划面向 5 年后的动作与形变路线图；并介绍研发部在“解决‘困难’，实现‘精雕细琢’”的口号下汇聚业内专家的积极氛围。
hero_image: /assets/img/interviews/gamefreak-recruit-km/mv.jpg
workflow:
  proofreading: manual-verified
entities:
  people:
  - K.M.
  works:
  - 宝可梦系列专有引擎研发
  organizations:
  - 株式会社ゲームフリーク
parallel_items:
- type: image
  src: /assets/img/interviews/gamefreak-recruit-km/mv.jpg
  alt: 身穿深藏青色长袖圆领衫的 GAME FREAK 研发部程序员 K.M. 站在印有日文标语的纯白走廊与玻璃隔断间微笑留影
  caption: GAME FREAK 研发部程序员 K.M.：我们研发的正是 GAME FREAK 的未来
- type: heading
  level: 3
  original: 私なら、『ポケモン』をもっと良くできる。
  translation: 换作是我，能让《宝可梦》变得更出色。
- type: image
  src: /assets/img/interviews/gamefreak-recruit-km/img-01.webp
  alt: K.M. 坐在浅色木会议桌前，右手托腮面带微笑接受采访，桌上摆着皮卡丘与火斑喵的小玩偶
  caption: 在会议室谈及跳槽加入 GAME FREAK 与追求渲染表现的契机
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 大手ゲームメーカーに15年間在籍し、10年以上にわたって人気IPを担当してきました。そこでは描画プログラマやリードプログラマを務め、CEDECにも2回ほど登壇。PlayStation® 4のタイトルも出し、「やれることはすべてやりきった」と感じはじめた頃、市場を見ればモバイル、ソーシャルゲームが台頭し、一方でゲーム以外の分野においても技術革新が進んでいました。そこで、次のキャリアとして「技術研究の道もあるのではないか」と考え、一方でゲームづくりも捨てきれず、社内外を問わず最適な環境を探していた時に候補に上がったのがゲームフリークでした。
  translation: 我曾在大型游戏厂商任职 15 年，负责知名 IP 逾十年，担任过渲染程序员与首席程序员，也曾两次登上 CEDEC 演讲。推出 PlayStation 4 作品后，正当我渐感“能做的都已做完”时，放眼市场，移动端与社交游戏方兴未艾，游戏之外的领域同样技术革新不断。于是我开始思索下一步职业方向：“或许也可以走技术研究之路”，却又始终割舍不下游戏制作。在社内外寻觅理想环境的过程中，GAME FREAK 进入了我的视野。
  role: answer
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 『ポケットモンスター』シリーズはニンテンドー3DS時代から3D表現も取り入れており、「この女の子のシェーダ、俺に描き直させてくれないかな（笑）」などと思っていました。Nintendo Switchで開発するにあたり、さらに高度な描画技術が求められているという状況を知るうちに「今、入社すれば、やれることがあるはずだ」との思いが強くなり、転職を決意。伸びしろのある環境でフレームワークをつくり、描画表現を追求することは、完成された環境で働くよりも面白そうだと感じたのです。入社前は「中小のゲーム会社って、ブラックなんじゃないの？」と少し不安でしたが、ゲームフリークは給料も勤務時間も本当にホワイト。余計な心配でした（笑）。
  translation: 《宝可梦》系列自任天堂 3DS 时代起便引入了 3D 表现，当时看着画面我就常想：“这位女孩的着色器，能不能交给我重写一下啊（笑）。”后来了解到为 Nintendo Switch 开发作品需要更高水准的渲染技术，“如果现在加入，一定大有可为”的念头愈发强烈，便下定决心跳槽。我觉得在充满成长空间的环境中搭建框架、打磨画面表现，远比在已经定型的环境里工作更有趣。入职前我曾有点担心“中小游戏公司会不会是黑心企业？”，结果 GAME FREAK 无论薪资还是工时都非常规范，完全是白操心了（笑）。
  role: answer
- type: heading
  level: 3
  original: 5年後のゲームフリークを、つくっています。
  translation: 我们正在打造五年后的 GAME FREAK。
- type: image
  src: /assets/img/interviews/gamefreak-recruit-km/img-02.webp
  alt: K.M. 在简洁明亮的办公室内注视着面前的银色笔记本电脑屏幕，神情专注地思考研发课题
  caption: 专注思考面向五年后的研发部技术路线规划
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 研究開発部のミッションは、次のタイトルに向けた絵づくりや、ライブラリの基盤設計と再構築です。『ポケモン』シリーズはモデルが1,000体以上存在し、すべて形状が違います。これだけいろいろな形状のモデルを扱うエンジンは、世の中にありません。だから、自分たちでつくるのです。もちろん効率化をめざしながらも、すべてのキャラクター独自の動きや特性は残していきたい。現在、5年後を見据えた上で考案した、モーションやデフォームなど、キャラクター表現のロードマップを仕様に落とし込んでいるところです。
  translation: 研发部的使命，是筹备下一代作品的画面呈现，以及基础库的架构设计与重构。《宝可梦》系列拥有超过 1,000 个模型，而且每一只的形态都截然不同。世上没有任何现成引擎能驾驭如此千姿百态的模型，所以我们选择自己打造。当然，在追求效率的同时，我们也希望完整保留每只角色独有的动作与特质。目前，我们正着眼于五年后的规划，将动作、形变（Deform）等角色表现路线图逐步落实为具体规格。
  role: answer
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 研究開発部のメンバーは、名だたるゲーム会社でキャリアを積んできたエキスパートばかり。描画プログラマだけでも6名在籍していますし、さまざまな会社でライブラリの基盤をつくってきたエンジニアも所属しています。ひとつのIPの基盤に対して、こんなに大規模なチームで挑む会社はほとんどないのではないでしょうか。研究開発部は、まさに『ポケモン』シリーズとゲームフリークの未来を担っています。
  translation: 研发部成员全是在各大知名游戏公司久经沙场的专家。单是渲染程序员就有 6 位，还有曾在多家企业搭建底层基础库的工程师。围绕单一 IP 的技术底座投入如此规模的研发阵容，放眼业界恐怕也寥寥无几。研发部肩负的，正是《宝可梦》系列与 GAME FREAK 的未来。
  role: answer
- type: heading
  level: 3
  original: 発展途上の環境を楽しみ、みずから変えていく。
  translation: 享受发展中的环境，并亲手去改变它。
- type: image
  src: /assets/img/interviews/gamefreak-recruit-km/img-03.webp
  alt: K.M. 坐在会议桌前，双手各举起一只皮卡丘和火斑喵小玩偶端详，面露欣喜笑容
  caption: 端详皮卡丘与火斑喵玩偶，畅想借助新技术实现与宝可梦鲜活互动的未来
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 基盤づくりは、ゲーム本編を制作するためのあくまで手段です。でも、そこには本編を作ることとは違う楽しさがあります。めざすべき開発環境の実現に向けて、現状、まだ足りないものばかり。だからこそ、思い思いに自分のやりたいこと、やるべきことを見つけて、全力で取り組める楽しさがあるんです。「“難しい”を解決し、“つくり込みたい”を実現する」というチームスローガンのもと、仲間はみんな本当にアクティブ。今後、新しく入ってくる人たちも指示を待つのではなく、みずから動ける人がいい。そして、発展途上のこの環境を一緒に楽しんでほしいですね。
  translation: 搭建底层底座终究只是制作游戏本篇的手段，但其中有着不同于本篇开发的别样乐趣。为了实现理想的开发环境，现状仍有诸多空白待填补；也正因如此，大家才能各自发掘想做、该做的课题并全情投入，这正是乐趣所在。在“解决‘困难’，实现‘精雕细琢’”的团队口号下，伙伴们个个积极主动。希望今后新加入的成员也不要被动等待指令，而是能主动出击，与我们一同享受这片尚在成长的沃土。
  role: answer
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 仕事をする上で大切にしていることは、「何が最もユーザーのためになるのか？」を考えぬくこと。ゲームはエンターテインメントなので、遊んでもらってナンボです。遊んでくれたユーザーから、「すごく良かった」という言葉をもらえたその日がゴールです。また、昨今はAIも発達してきましたし、まるで現実の生き物のように、ポケモンとふれ合える未来が実現できたら、という個人的な野望もあります。そのためにも、まずは目の前のミッションから、着実にクリアしつづけていきますよ。
  translation: 工作中我最看重的，是彻底想透“什么才最有利于玩家”。游戏终归是娱乐，唯有让玩家乐在其中才算算数；从玩过的玩家口中听到一句“太棒了”，那天便是我们的终点。此外，近来 AI 技术日新月异，我个人还有一个抱负：希望有朝一日能实现仿佛面对现实生灵一般与宝可梦鲜活互动的未来。为此，眼下我会先脚踏实地，把面前的任务逐一攻克。
  role: answer
source:
  title: 開発しているのは、ゲームフリークの未来です。｜プログラマ社員紹介 K.M.
  url: https://www.gamefreak.co.jp/recruit/interview-pg-km/
  language: ja
  source_type: official_interview
display_title: 我们所研发的，正是 GAME FREAK 的未来。
---

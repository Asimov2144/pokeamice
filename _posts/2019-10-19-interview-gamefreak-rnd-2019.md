---
layout: interview-editorial
archive_type: interview_translation
title: GAME FREAK 官方专访 研究开发部篇（设立第 3 年）：引入多种技术，实现“想要精心打磨”（R.T. × Y.Y.）
display_title: 研究开发部，启动（设立第 3 年）
title_ja: ゲームフリーク、技術開発への挑戦
date: 2017-04-01 10:00:00 +0900
era: '2017'
categories:
- developer-interviews
- gamefreak-recruit
tags:
- Game Freak
- 招聘访谈
publication: Game Freak 採用情報
original_link: https://www.gamefreak.co.jp/recruit/interview_02.html
source_url: https://web.archive.org/web/20191019173830/https://www.gamefreak.co.jp/recruit/interview_02.html
source:
  title: ゲームフリーク、技術開発への挑戦
  url: https://www.gamefreak.co.jp/recruit/interview_02.html
  archive_url: https://web.archive.org/web/20191019173830/https://www.gamefreak.co.jp/recruit/interview_02.html
  language: ja
  source_type: official_interview
author: Game Freak 官方
interviewee: Y.Y.、R.T.
original_lang: ja
translation_lang: zh-CN
translator: PokeAmice（DeepSeek 初译）
summary: 研究开发部步入成立第三年，以“解决‘困难’，实现‘想要精心打磨’”为口号。技术美术 Y.Y. 负责《宝可梦》系列模型表现与 Nintendo Switch 着色器研发，程序员 R.T. 负责开发环境与工具搭建。两人谈及部门致力于主动提出“有这个会更好”的研究氛围，并展望高效优化既有资源、制定新硬件规范及跨界引入多元技术的未来课题。
dek: 以“解决‘困难’，实现‘想要精心打磨’”为口号，步入成立第三年的研究开发部。为了进一步推动技术发展，我们采访了他们正在采取哪些举措。
workflow:
  proofreading: manual-verified
entities:
  people:
  - Y.Y.
  - R.T.
  works:
  - 宝可梦 太阳·月亮
  organizations:
  - 株式会社ゲームフリーク
recruit:
  page: interview_02
  version: '2019-10-19'
  capture: '20191019173830'
  date_basis: 同一网址的上一份快照（2017-03-29）还是 TA 篇，下一份（2019-10-19）已是这一篇；正文说研究开发部「设立第 3 年」（2015 年 4 月成立），推定写于 2017 年 4 月之后
parallel_items:
- type: image
  src: /assets/img/interviews/gamefreak-rnd-2019/keyvisual.webp
  alt: 访谈主视觉横幅：左为身穿灰色长袖衫的技术美术 Y.Y.，右为戴眼镜、身穿红色开衫的程序员 R.T.，下方标注“GAME FREAK，向技术开发发起挑战”
- type: text
  original: '「“難しい”を解決し、“作りこみたい”を実現する」というスローガンのもと、設立3年目に突入した研究開発部。

    さらなる技術の発展のために、どのような取り組みをしているのかインタビューしました。'
  translation: 以“解决‘困难’，实现‘想要精心打磨’”为口号，步入成立第三年的研究开发部。为了进一步推动技术发展，我们采访了他们正在采取哪些举措。
- type: heading
  level: 2
  original: 社員紹介
  translation: 员工介绍
- type: profile
  speaker: Y.Y.
  speaker_orig: Y.Y
  original: '2014年に入社した研究開発部所属テクニカルアーティストのY.Y.です。

    キャラクターモデラー出身で、『ポケットモンスター サン・ムーン』

    開発後、テクニカルアーティストとして研究開発部に合流しました。'
  role: answer
  translation: 我是 2014 年入职的研究开发部技术美术 Y.Y.。我原本是角色建模师，在《宝可梦 太阳·月亮》开发结束后，作为技术美术加入了研究开发部。
  avatar: /assets/img/interviews/gamefreak-rnd-2019/profile_01.webp
- type: profile
  speaker: R.T.
  speaker_orig: R.T.
  original: '2016年に入社した研究開発部所属プログラマのR.T.です。

    入社当初から、研究開発部で開発環境の整備に携わり、

    現在は環境・ツールチームのリーダーをしています。'
  role: answer
  translation: 我是 2016 年入职的研究开发部程序员 R.T.。自入职起便在研究开发部参与开发环境的搭建与完善，目前担任环境与工具团队的负责人。
  avatar: /assets/img/interviews/gamefreak-rnd-2019/profile_02.webp
- type: heading
  level: 2
  original: 「これがあればもっと良くなる」という提案ができる組織
  translation: 能够主动提出“有这个会更好”的组织
- type: heading
  level: 3
  original: 現在担当されている業務について教えてください。
  translation: 请谈谈您目前负责的工作。
- type: text
  speaker: Y.Y.
  speaker_orig: Y.Y.
  original: テクニカルアーティストとして、主に『ポケットモンスター』シリーズのモデル表現周りを担当しています。具体的には、Nintendo Switchに対応したシェーダーの開発や、モデルの仕様決定、過去に制作したモデルを効率よくリファインするための方針決定を行っています。
  role: answer
  translation: 作为技术美术，我主要负责《宝可梦》系列的模型表现相关工作。具体包括开发适配 Nintendo Switch 的着色器、制定模型规范，以及确立高效优化既有模型的方针。
- type: text
  speaker: R.T.
  speaker_orig: R.T
  original: ちょうどNintendo Switch向けの開発環境の整備が本格化する時期に入社したので、当初からそこに関わっております。メモリやリソースを管理する仕組みづくりという基礎的なところから、開発中にデータの入れ替えをすぐにできる機能の整備や、エフェクトなどの見た目の演出に関わる部分などにも携わっており、かなり手広く担当しています。
  role: answer
  translation: 我入职时恰逢面向 Nintendo Switch 的开发环境建设全面启动，因此从一开始便投身其中。从搭建内存与资源管理机制这类底层基础，到完善开发过程中即时替换数据的功能，再到涉及特效等视觉表现的部分都有参与，负责范围相当广泛。
- type: heading
  level: 3
  original: ゲームフリークの研究開発部の特徴はどんなところだと思いますか？
  translation: 您认为 GAME FREAK 研究开发部的特点是什么？
- type: text
  speaker: Y.Y.
  speaker_orig: Y.Y.
  original: テクニカルアーティストとしては、技術開発に注力できる環境があるという点が大きいと思います。私の前職でもそうだったように、現場のデザイナーが技術開発や環境整備も担当するということがよくあります。そうなると、どうしてもリソース作りに時間を取られてしまいがちですが、ゲームフリークではテクニカルアーティストというポジションが確立されているので、仕組みづくりや研究のために時間を使うことができます。
  role: answer
  translation: 作为技术美术，我觉得能专注于技术开发的环境尤为难得。就像我上一份工作那样，一线设计师往往还要兼顾技术开发与环境搭建；那样一来时间难免被资产制作占去大半。而在 GAME FREAK，技术美术这一岗位已经成熟确立，因此可以把精力投入机制搭建与技术研究中。
- type: text
  speaker: R.T.
  speaker_orig: R.T.
  original: 'ゲームフリークの研究開発部は、「現場から求められたからやる」というだけではなく、


    「こういうものがあったらもっと良くなる」という提案ができる組織を目指しているので、そのための研究にさける時間があるというのも特徴かもしれません。


    やはり、技術開発に携わる者としては、こういった環境があることは非常に嬉しいですね。'
  role: answer
  translation: 'GAME FREAK 的研究开发部并非只做“一线提需求才动手”的事，而是致力于成为能够主动提出“要是有这样的东西会更好”的组织，因此拥有专门用于探索研究的时间，或许也是一大特点。


    毕竟，对从事技术开发的人而言，能拥有这样的环境着实令人欣喜。'
- type: text
  speaker: Y.Y.
  speaker_orig: Y.Y.
  original: あとは、表現の部分に対する現場からの要求の難易度が高いので、そういったオーダーにどう応えるかというところが、腕の見せ所であり、やりがいですね。そして、そうやって作り上げた環境が、世界中で遊ばれるゲームで活かされる喜びというのは、他の研究開発部ではなかなか味わえないと思います。
  role: answer
  translation: 另外，开发一线对画面表现的要求难度很高，如何回应这些需求正是施展本领之处，也让人颇有成就感。而且，亲手搭建的环境能助力打造风靡全球的游戏，这种喜悦在其他研究开发部想必很难体会到。
- type: image
  src: /assets/img/interviews/gamefreak-rnd-2019/photo_01.webp
  alt: 身穿红色开衫、戴眼镜的研究开发部程序员 R.T. 双手交叠置于桌前接受采访
- type: heading
  level: 2
  original: 多様な技術を取り入れて、”作りこみたい”の実現へ
  translation: 引入多元技术，实现“想要精心打磨”
- type: heading
  level: 3
  original: これから取り組みたいことは何ですか？
  translation: 今后想要着手推进哪些工作？
- type: image
  src: /assets/img/interviews/gamefreak-rnd-2019/photo_02.webp
  alt: 身穿灰色长袖衫的研究开发部技术美术 Y.Y. 坐在桌前双手托颔讲述开发构想
- type: text
  speaker: Y.Y.
  speaker_orig: 研究開発部部長 S.T.
  original: 今ある膨大な量のリソースを、どう効率よく、新ハードの仕様に合わせて洗練させていくか、次の世代でも使いやすい構造にしていくか、といった【効率化を考えた表現・仕様策定】が一番の課題ですので、しっかり取り組んでいく必要があります。そして、効率化を重視しながらも、見た目は「変わった」「良くなった」と思ってもらえるようにしたいですね。
  role: answer
  translation: 如何将现有的海量资源高效地适配新硬件规格并加以优化升级，同时设计成下一代也便于沿用的结构——这类【兼顾效率的表现与规范制定】是当前最大的课题，必须扎实推进。而且在重视效率的同时，也希望画面效果能让玩家直观感受到“变了”“更好看了”。
  note: 原网页后半部分发言人头像的替代文字误沿用了 2017 年版的“研究开发部部长 S.T.”与“技术美术 K.K.”，据本篇受访者简介及发言内容校订为 Y.Y. 与 R.T.。
- type: text
  speaker: R.T.
  speaker_orig: テクニカルアーティスト K.K.
  original: 『ポケットモンスター』シリーズをずっと携帯機向けに開発してきたゲームフリークにとって、Nintendo Switchという据え置きハードに向けた開発に挑戦することは、大きなステップアップになると思います。このハードの切り替わりに合わせて、伝統的なノウハウとして残すべき部分と、新しく置き換えるべき部分の線引きをしっかりと見極め、より作りやすく、かつ、バグや事故が起こりにくい仕組みを整えていきたいです。
  role: answer
  translation: 对于一直面向掌机开发《宝可梦》系列的 GAME FREAK 而言，挑战 Nintendo Switch 这款家用主机平台的开发是一次重大的跨越。配合这次硬件换代，我们希望能清晰界定哪些传统经验值得保留、哪些部分需要更新换代，从而搭建出更易于开发、且不易产生 Bug 与事故的机制。
- type: heading
  level: 3
  original: どのような人が向いている仕事だと思いますか？
  translation: 您认为什么样的人适合这份工作？
- type: text
  speaker: Y.Y.
  speaker_orig: 研究開発部部長 S.T.
  original: 最新の技術に興味があって、自分からそういった情報を拾っていける人ですね。他社のゲームはもちろんのこと、ゲーム以外の業界や分野からも、活用できる技術はたくさんあると思うので、そういったところにも興味を持てる方は向いていると思います。
  role: answer
  translation: 是对最新技术抱有兴趣、会主动搜集相关信息的人。不仅限于其他公司的游戏，游戏之外的行业和领域也有许多值得借鉴的技术，能对这些方面同样保持好奇心的人很适合这份工作。
- type: text
  speaker: R.T.
  speaker_orig: テクニカルアーティスト K.K.
  original: '何かツールを作って、難しいことや大変なことを解決するというのは、ゲーム開発に限ったことではないと思いますので、そういった技術を「ゲーム開発に持ち込んだらどうなるだろうか」と考えられる方はウェルカムです！

    多様な技術を取り入れて、スローガンである「”難しい”を解決し、”作りこみたい”を実現する」をどんどん進めていきたいですね。'
  role: answer
  translation: '开发某种工具来解决困难或棘手的问题，这并不局限于游戏开发领域，所以能思考“如果把这类技术引入游戏开发会怎样”的人，我们非常欢迎！

    希望能引入多种技术，把“解决‘困难’，实现‘想要精心打磨’”这一口号不断推进下去。'
- type: image
  src: /assets/img/interviews/gamefreak-rnd-2019/photo_03.webp
  alt: 身穿红色开衫、戴眼镜的研究开发部程序员 R.T. 在访谈现场面带微笑
---

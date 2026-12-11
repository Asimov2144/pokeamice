---
layout: interview-editorial
archive_type: interview_translation
title: GAME FREAK 官方对谈 系统程序员篇：乐于拥抱持续变化的人，将塑造10年后的 GAME FREAK
display_title: 乐于拥抱持续变化的人，将塑造10年后的 GAME FREAK。
title_ja: システムプログラマ対談：変化を楽しみ続ける人が、10年後のゲームフリークを作る。
date: 2024-02-13 10:00:00 +0900
era: '2024'
permalink: /interviews/interview-gamefreak-crosstalk-system-programmer/
categories:
- interviews
- gamefreak-recruit
tags:
- Game Freak
- 招聘对谈
- 系统程序员
- 底层架构
- 自研引擎
- CI/CD
- 工具链
- 跨界挑战
- 招聘访谈
publication: Game Freak 採用情報
original_link: https://www.gamefreak.co.jp/recruit/crosstalk-system-programmer/
source_url: https://web.archive.org/web/20240229104144/https://www.gamefreak.co.jp/recruit/crosstalk-system-programmer/
source:
  title: システムプログラマ対談｜採用情報
  url: https://www.gamefreak.co.jp/recruit/crosstalk-system-programmer/
  language: ja
  source_type: official_interview
author: Game Freak 官方
interviewee: K.M.、J.I.、H.T.（系统程序员对谈）
original_lang: ja
translation_lang: zh-CN
translator: PokeAmice（DeepSeek 初译）
summary: GAME FREAK 研发部三位总监（K.M.、J.I.、H.T.（系统程序员对谈））展开对谈。三人分别出身大型游戏公司、自由职业及 AI 初创企业，分管渲染与图形、AI 及基础设施环境方向，介绍系统程序员如何进化开发环境、面向 5～10 年跨度推进研发，并谈及公司决策果断、提案门槛低、因事设岗的企业文化。
dek: 来自不同行业的系统程序员，讲述为打造全新游戏体验而不断进化开发环境的工作。
hero_image: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/mv.webp
workflow:
  proofreading: manual-verified
entities:
  people:
  - K.M.
  - J.I.
  - H.T.（系统程序员对谈）
  works:
  - 宝可梦传说 阿尔宙斯
  - 宝可梦 朱·紫
recruit:
  page: crosstalk-system-programmer
  version: '2024-02-29'
  capture: '20240229104144'
  date_basis: 页面素材批次 ?20240213；Wayback 首见 2024-02-29，2022-10-15 的招聘首页还没有这一篇
parallel_items:
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/mv.webp
  alt: H.T.（系统程序员对谈）（左，穿深色西装外套配灰色高领衫）与 K.M.（右，白发、穿深绿色长袖卫衣）并肩站在泛着虹彩光泽的墙面前微笑合影
- type: profile
  speaker: K.M.
  speaker_orig: K.M.
  role_ja: 2018年入社
  original: 大手ゲームメーカーで描画プログラマを務めた後、技術研究の道を模索する中でゲームフリークと出会う。研究開発部 副部長。描画、アニメーション、テクニカルアーティストを統括するCGテクノロジーラボ ディレクター。
  role: answer
  translation: 曾在大型游戏公司担任渲染程序员，探索技术研究之路时结识 GAME FREAK。现任研发部副部长，兼任统管渲染、动画与技术美术的 CG 技术实验室总监。
  role_zh: 2018年入职
  avatar: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/member-km.webp
- type: profile
  speaker: J.I.
  speaker_orig: J.I.
  role_ja: 2020年入社
  original: 研究開発だけでなく、タイトル開発にも携わりたいという思いからゲームフリークへ。研究開発部 AIセクションを設立し、セクションディレクターに就任。開発二部のプログラマセクションディレクターも兼務。
  role: answer
  removed_on: '2025-06-15'
  translation: 怀着不只做技术研发、也想参与作品开发的想法加入 GAME FREAK。创立研发部 AI 部门并任部门总监，同时兼任开发二部程序部门总监。
  role_zh: 2020年入职
  avatar: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/member-ji.jpg
- type: profile
  speaker: H.T.（系统程序员对谈）
  speaker_orig: H.T.
  role_ja: 2019年入社
  original: 新卒でゲーム会社に入社後、フリーランスとして独立して数社のモバイルゲーム開発を経験。AIスタートアップのCOOを経て、ゲームフリークへ。研究開発部 環境セクションのセクションディレクターを務める。
  role: answer
  translation: 应届毕业进入游戏公司，此后独立为自由职业者，参与多家公司的手游开发，并在担任 AI 初创企业 COO 后加入 GAME FREAK。现任研发部环境部门总监。
  role_zh: 2019年入职
  avatar: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/member-ht.webp
- type: heading
  level: 3
  original: 最高のゲームを作るための、最高の開発環境を作る。異業種からの挑戦も、大歓迎。
  translation: 为了做出最棒的游戏，打造最棒的开发环境。同样热烈欢迎跨行业挑战者。
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: ゲームタイトルそのものの開発を担当するというより、今までにない新しいゲームを作るために開発環境を進化させる。それが、私たちシステムプログラマのミッションです。最先端の技術を取り入れ、新技術を自ら開発し、それをゲーム開発に活用できるように仕組み化していきます。
  role: answer
  translation: 与其说直接负责某款游戏本身的开发，不如说是为了打造以往未曾有过的全新游戏，而不断推动开发环境进化——这就是我们系统程序员的使命。我们引进前沿技术、自主研发新技术，并将其体系化以真正落地用于游戏开发。
- type: text
  speaker: H.T.（系统程序员对谈）
  speaker_orig: H.T.
  original: ゲームプログラマには遊びについても考えるプランナー的な要素も求められますが、システムプログラマは必ずしもそうではありません。また、私も含め異業種からの転職者が多いのも特徴的です。AIや機械学習、クラウドなど、何かしらの専門分野で強みを持った人が活躍しているイメージですね。
  role: answer
  translation: 游戏程序员需要具备类似策划那样思考玩法的素质，但系统程序员未必如此。另外，包括我在内，跨行业转职而来的人非常多也是一大特色。感觉在 AI、机器学习、云计算等某一专业领域手握硬实力的人才，在这里都很活跃。
- type: text
  speaker: J.I.
  speaker_orig: J.I.
  original: 縁の下の力持ちとして、高品質なゲーム作りを支えるのが、私たちの役割です。できる限り高性能なPCを用意し、開発ツールを作り込み、ギリギリまでエンジンの最適化を行う。「開発環境やシステムがよければ、もっと面白いゲームが作れるのに」なんて言い訳は絶対にさせない。それくらいの意気込みで臨んでいます。
  role: answer
  removed_on: '2025-06-15'
  translation: 作为幕后支柱，托举起高品质的游戏制作，就是我们的职责。尽可能配齐高性能 PC，精心打磨开发工具，把引擎优化到极致。我们怀着绝不让人找出“要是开发环境或系统更好点，就能做出更好玩的游戏了”这种借口的决心，全力以赴。
- type: text
  speaker: H.T.（系统程序员对谈）
  speaker_orig: H.T.
  original: 一方で、縁の下で支えるだけではなく、タイトル開発を引っ張り、ドライブさせていく側面もありますよね。研究開発部だからといって、プロジェクトに関わらないわけではない。むしろ密接に関わって、一緒にタイトルを作り上げています。
  role: answer
  translation: 另一方面，我们不只是在幕后支撑，也肩负着引领并驱动作品开发向前的一面。虽说身在研发部，但绝非游离于项目之外，相反是深度介入、与大家一同把作品打磨成形。
- type: text
  speaker: J.I.
  speaker_orig: J.I.
  original: タイトル開発は2～3年のスパンで動く必要がありますが、私たちは5年～10年スパンで物事を考えなければいけない。短期では実現できない技術やアイデアにも挑めるのが、研究開発部として独立していることの意義なのかなと思いますね。
  role: answer
  removed_on: '2025-06-15'
  translation: 具体作品开发需要按 2～3 年的周期运转，而我们必须以 5～10 年的跨度来布局思考。能够挑战短期内难以落地的技术与构想，我想这正是研发部独立设立的意义所在。
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/img-01.webp
  alt: H.T.（系统程序员对谈）（左，穿深色西装外套与灰色高领衫）与 K.M.（右，穿深绿色长袖卫衣）坐在头顶垂落绿植的明亮办公区微笑对谈
- type: heading
  level: 3
  original: たった1人の入社、1人のアイデアで、組織を大きく変えることもできる。
  translation: 哪怕只是一个人的加入、一个人的创意，也能让组织发生巨变。
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 「こんな機能がほしい」という要望は、全社横断的に各プロジェクトのディレクターと会議をして、優先度を決めて実装しています。実際に機能を使うのはプロジェクトだから当事者同士で要望をすり合わせるべきだ、と、J.I.さんの発案で始めました。「こうしてみたら」というアイデアに対して、「いいね！」と賛同する人が積極的に動けば、組織はどんどん変わっていきます。
  role: answer
  removed_on: '2025-06-15'
  translation: 对于“希望增加这项功能”之类的需求，我们会跨公司召集各项目总监开会排定优先级，再推进实装。因为实际使用功能的是各项目组，理应由使用方之间直接对齐需求——这项机制正是源自 J.I. 的提议。面对“不如试试这样”的想法，只要有人赞同“不错！”并积极付诸行动，组织就会不断向前演进。
- type: text
  speaker: H.T.（系统程序员对谈）
  speaker_orig: H.T.
  original: 「前の会社ではこうしたらうまくいったよ」という知見を持っている人に、ぜひ来てほしいですね。実際、中途入社の方のワークフローを取り入れて、あらゆる場所で改善が進んでいる。意思決定が早くて、即決・即実行するカルチャーがありますから。
  role: answer
  translation: 我们非常欢迎带着“在上一家公司这么做效果很好”这类实战经验的伙伴加入。事实上，引入社招同事的工作流后，公司各处都在持续改善。因为这里决策高效，有着当机立断、即刻落地的文化。
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: ただそこでも、自らの意志を持って説明できることが重要ですよね。「前の会社ではこうでしたよ」と表面的な話で終わるのではなく、「なぜそうしていたのか？」という本質まではっきりと伝えられないといけません。
  role: answer
  removed_on: '2025-06-15'
  translation: 不过在这个过程中，能否怀着自己的见解讲清道理十分关键。不能只停留在“以前公司就是这么干的”这种表面陈述，而必须把“为何要这么做”的本质缘由清晰传达出来。
- type: text
  speaker: J.I.
  speaker_orig: J.I.
  original: 逆に言えば、仕事の進め方に明確な問題意識を持って提案をしていたけれど、様々な要因で提案が通らなかった人、悔しい想いをしていた人にとっては、ゲームフリークは最高の環境だと思います。「こんな提案、コストがかかり過ぎるから通らないだろうな」と思っていても、メリットを伝えられたら驚くほどあっさり通りますから。提案を実行するハードルは極めて低い。その代わり、「やりたいけれど予算がないから」という言い訳はできませんけど（笑）
  role: answer
  translation: 反过来说，对于那些对工作方式有着清晰问题意识并提出过改进方案，却因种种阻力未能获批、心怀不甘的人而言，GAME FREAK 是最理想的舞台。就算心里嘀咕“这方案成本太高，大概批不下来吧”，只要把收益讲透，往往会出乎意料地爽快过关。把提案付诸实践的门槛极低——代价则是，你再也没法拿“想做但没预算”当借口了（笑）。
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 組織体制も固定されているわけではないので、例えばリーダーの資質のある人が入ってきたら、その人をリーダーに据えて新たなチームを作れる。会社の課題解決に繋がるなら、ポジションはいくらでも増やせます。上が詰まっているから昇進できないということはないので、キャリア志向の方も安心してください。
  role: answer
  removed_on: '2025-06-15'
  translation: 组织架构也并非一成不变。比如来了具备领军潜质的人才，完全可以由他带队组建新团队。只要有助于解决公司课题，岗位完全可以按需增设。绝不会出现“上面坑位满了所以升不上去”的情况，注重职业发展的朋友尽可放心。
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/img-02-01.webp
  alt: K.M.（左，穿深绿色长袖卫衣）在白色白板前执笔绘制方框架构图，H.T.（系统程序员对谈）（右，穿深色西装外套、手持黄色皮卡丘玩偶）站在右侧倾听交流
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/img-02-02.webp
  alt: H.T.（系统程序员对谈）（右，穿深色西装外套）面带微笑在蓝色交互大屏上手绘系统框图，前景左侧为面向屏幕的 K.M. 背影
- type: heading
  level: 3
  original: 2030年代に向けて。ゲームフリークなら、誰もが変化の当事者になれる。
  translation: 迈向2030年代。在 GAME FREAK，每个人都能成为变革的亲历者。
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 研究開発部が誕生した頃から比べると、メンバーも増え、開発環境も整ってきました。『ポケットモンスター』シリーズの開発に最適化された独自の取り組みに注力しています。「他社はやらないだろうけれど、将来のゲームフリークと『ポケモン』シリーズには必ず必要」という仕組みや技術。まさに2030年代に向けたチャレンジです。
  role: answer
  translation: 与研发部创立之初相比，团队规模不断壮大，开发环境也日趋完善。我们正倾力投入专为《宝可梦》系列开发量身优化的独家探索——那些“别家公司或许不会做，但未来的 GAME FREAK 和《宝可梦》系列必不可少”的机制与技术。这正是面向 2030 年代的挑战。
- type: text
  speaker: H.T.（系统程序员对谈）
  speaker_orig: H.T.
  original: 私のセクションはインフラと強い繋がりがあって、クラウドシフトを継続して進めています。今後はそれをさらに推進し、少ない人員でも効率的に各プロジェクトに環境提供できる体制を作りたいですね。最小効率で最大インパクトを出せるチームが理想です。
  role: answer
  translation: 我负责的部门与基础设施紧密相连，一直在持续推进云端迁移。今后我希望能进一步提速，建立起凭精干人手即可高效向各项目供给环境的体制。以最少投入发挥最大影响力的团队，正是我的理想。
- type: text
  speaker: J.I.
  speaker_orig: J.I.
  original: 効率化に向けたプロジェクトを多方面で進めているので、そこに注力できる人は直近では重宝されますよね。ただし、そのプロジェクトが成功した後にまた新しい課題を見つけられないといけない。ゲームフリークのめざす理想の姿に『完成』はありません。目の前の課題をクリアしてもすぐに、また新しい課題が立ちふさがる。それを楽しめる人に来てほしいですね。
  role: answer
  removed_on: '2025-06-15'
  translation: 目前我们正从多条线推进提效项目，能够深耕于此的人眼下非常抢手。不过，在一个项目成功收官之后，还必须善于发掘下一个新课题。GAME FREAK 追求的理想形态没有“终点”——攻克了眼前的难题，紧接着又会有新的挑战横亘在前，我们希望乐在其中的人加入进来。
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 「ずっと同じことをやり続けるのが安心」というタイプは向いていないかもしれませんね。むしろ、「それは去年やったからもういいや」と、新しいことに貪欲な人がいい。加えて、「すごい会社に入って、自分のスキルを高めていこう」という人よりは、「自分の力でもっとすごい会社にしてやろう」「ここが未成熟だから自分が入ってなんとかしてやろう」というくらいのマインドが必要なのだと思います。
  role: answer
  removed_on: '2025-06-15'
  translation: “一直重复熟悉的工作才安心”这种类型或许不太适合这里。反倒是抱着“那去年已经做过了，换个新的”的心态、对新事物求知若渴的人更为契合。而且，比起想着“进一家厉害的公司提升自己技能”的人，这里更需要“靠自己的力量把公司变得更厉害”“这里还不够成熟，我进来设法改善它”这般心态的伙伴。
- type: text
  speaker: H.T.（系统程序员对谈）
  speaker_orig: H.T.
  original: まさにそうですね。例えばいちメンバーであっても、「自分がマネージャーだったら、ディレクターだったらどう考えるか」と、問題意識を持って行動できる人が活躍しています。技術面でも、AIやWEB業界も急速に発展しているので、そうした技術をどんどん取り込んで会社への提案に結び付けていってほしいですね。
  role: answer
  translation: 确实如此。比如即便只是一名普通成员，只要怀着“如果我是经理、是总监会怎么考虑”的问题意识去行动，在这里都能大放异彩。技术层面，AI 与 Web 行业同样日新月异，希望大家踊跃汲取这些前沿技术，并将其转化为推动公司进步的提案。
- type: text
  speaker: K.M.
  speaker_orig: K.M.
  original: 新卒とか中途とか入社年次に関係なく、説得力のある提案は即採用される。ゲームフリークなら、誰もが変化の当事者になれるんです。目まぐるしいほどの変化を楽しみ、その可能性にワクワクできる人に来てほしい。10年後のゲームフリークを共に作ってくれる仲間をお待ちしています。
  role: answer
  translation: 无论应届还是社招，也不论入职资历，只要提案有说服力就会当即采纳。在 GAME FREAK，每个人都能成为变革的亲历者。我们期待乐于享受瞬息万变、并对其蕴藏的可能性感到兴奋的人加入，与我们携手塑造 10 年后的 GAME FREAK。
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-system-programmer/img-03.webp
  alt: H.T.（系统程序员对谈）（左，穿深色西装外套）与 K.M.（右，穿深绿色长袖卫衣）隔着白色会议桌坐在泛着虹彩光泽的墙前微笑交谈
era_skin: '2019'
---

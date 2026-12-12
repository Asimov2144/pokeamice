---
archive_type: interview_translation
layout: interview-editorial
title: GAME FREAK 官方云端架构工程师特写 H.T.：全面强化组织效能——推动开发环境向全云端架构演进
title_ja: 「組織の効率」強化へ。開発環境をフルクラウド化したい。｜プログラマ社員紹介 H.T.
date: 2020-11-13 10:00:00 +0900
recruit:
  page: interview-pg-ht
  version: '2020-11-13'
  capture: '20201113062528'
  date_basis: 2020-10-24 的招聘首页还是 Y.I.，2020-12-16 已换成这一页（Wayback 首见 2020-11-13）
era: '2020'
era_skin: '2019'
categories:
- developer-interviews
- gamefreak-recruit
tags:
- Game Freak
- H.T.
- 环境团队
- 云原生开发
- CI/CD
- 组织效能
- 招聘访谈
interview_id: PKMN-1017
publication: Game Freak 採用情報
original_link: https://www.gamefreak.co.jp/recruit/interview-pg-ht/
author: Game Freak 官方
interviewee: H.T.（2020程序员特写）
original_lang: ja
translation_lang: zh-CN
summary: GAME FREAK 官方程序员员工介绍：历经手游初创公司、自由职业与美国 AI 创业公司日本法人 COO 历练后重返游戏界并加入 GAME FREAK 的构建工程师 H.T.（2020程序员特写），分享兼任研发部与开发二部、负责《宝可梦》系列构建流程自动化与内部工具开发的经历，回顾《宝可梦 剑·盾》压盘时的难忘喜悦；并阐述将开发环境全面云端化以提升“组织效率”、在“创作者优先”的弹性办公文化中兼顾工作与育儿的理念。
hero_image: /assets/img/interviews/gamefreak-recruit-ht-pg/mv.webp
workflow:
  proofreading: manual-verified
entities:
  people:
  - H.T.（2020程序员特写）
  works:
  - 宝可梦 剑·盾
  organizations:
  - Game Freak
parallel_items:
- type: image
  src: /assets/img/interviews/gamefreak-recruit-ht-pg/mv.webp
  alt: 身穿黑色休闲西装外套与白 T 恤、腋下夹着笔记本电脑的 GAME FREAK 程序员 H.T.（2020程序员特写）站在原木隔断与绿植装饰的办公区微笑留影
  caption: GAME FREAK 研发部构建工程师 H.T.（2020程序员特写）：以全面云端化强化组织效率
- type: heading
  level: 3
  original: 異業種からの転職。話しやすい人ばかりで驚いた。
  translation: 跨行业跳槽，惊讶于大家竟都如此平易近人。
- type: image
  src: /assets/img/interviews/gamefreak-recruit-ht-pg/img-01.jpg
  alt: H.T.（2020程序员特写）坐在木色会议桌前接受采访，伸出双手做着手势认真阐述观点
  caption: 在会议室谈及跨行业跳槽回归游戏开发的心路历程
- type: text
  speaker: H.T.（2020程序员特写）
  speaker_orig: H.T.
  original: 専門学校を卒業後、モバイルゲームのベンチャー企業に就職しました。その後、数社の転職とフリーランスを経て、ゲーム以外の業界にもチャレンジしようと、アメリカのAIスタートアップへ。日本法人のCOOにも就任しました。AIプロダクトをリリースし、次のステップを考えた時、込み上げてきたのは「大好きなゲーム業界に戻りたい」という気持ち。そこで出会ったのが、ゲームフリークでした。もともと『ポケットモンスター』シリーズが大好きだったということもあるのですが、ちょうどNintendo Switchも出て、コンシューマーゲームが面白くなりそうだと感じていたのも決め手のひとつでしたね。
  translation: 专门学校毕业后，我入职了一家手游初创公司。此后历经数次跳槽和自由职业，为了挑战游戏以外的领域，我加入了一家美国 AI 初创企业，还出任过日本法人 COO。在推出 AI 产品、思考人生下一步时，“想回到最爱的游戏行业”的念头涌上心头，就在那时结识了 GAME FREAK。原本我就非常喜欢《宝可梦》系列，恰逢 Nintendo Switch 问世，觉得主机游戏将会越来越有意思，这也是促使我做出决定的关键因素之一。
  role: answer
- type: text
  speaker: H.T.（2020程序员特写）
  speaker_orig: H.T.
  original: 入社して驚いたのが、プログラマが皆、すごく話しやすい人ばかりだったということ。「チームでつくる」という考えのもと、技術力に加えてコミュニケーション力も大切にしているんです。研究開発部には名だたるゲーム会社出身の優秀なプログラマが揃っていて、一緒に話し合いながら新しいものをつくっていく刺激いっぱいの毎日を送っています。
  translation: 入职后令我惊讶的是，这里的程序员全都非常平易近人。在“以团队合力创作”的理念下，公司不仅看重技术实力，也同样重视沟通能力。研发部汇聚了来自众多知名游戏公司的优秀程序员，每天和大家探讨切磋、共创崭新事物，充实而又充满刺激。
  role: answer
- type: heading
  level: 3
  original: 研究開発と『ポケモン』シリーズの開発を兼務するやりがい。
  translation: 兼顾研发与《宝可梦》系列开发的成就感。
- type: image
  src: /assets/img/interviews/gamefreak-recruit-ht-pg/img-02.webp
  alt: H.T.（2020程序员特写）坐在蓝色高背沙发上，膝头放着银色松下笔记本电脑面带微笑办公，身旁木架摆着绿植与宝可梦小玩偶
  caption: 在办公区沙发上使用笔记本电脑处理研发事务
- type: text
  speaker: H.T.（2020程序员特写）
  speaker_orig: H.T.
  original: 研究開発部のビルドエンジニアとして『ポケモン』シリーズの開発工程の自動化や社内メンバーが使うツールを開発することが、私の主な仕事です。自分の作ったシステムやツールが現場で活躍しているのを見ることができるので、やりがいや嬉しさと同時に大きな責任を感じますね。『ポケモン』シリーズの開発を担当する開発二部も兼務して、現場のプログラマたちとコミュニケーションできていることは、ビルドエンジニアとしての仕事にも生きています。
  translation: 作为研发部的构建工程师，我的主要职责是推动《宝可梦》系列开发工序的自动化，并开发供公司成员使用的内部工具。亲眼看到自己搭建的系统和工具在研发一线派上用场，既倍感欣喜与充实，也深觉责任重大。同时我还兼任负责《宝可梦》系列开发的开发二部职务，能直接与一线程序员保持密切交流，这对构建工程师的工作也大有助益。
  role: answer
- type: text
  speaker: H.T.（2020程序员特写）
  speaker_orig: H.T.
  original: 『ポケットモンスター ソード・シールド』がマスターアップされ、皆で喜び合えた瞬間は今でも忘れられません。数年単位で1つのタイトルを作り上げていくコンシューマー開発ならではの規模と熱量を感じました。『ポケモン』シリーズほどの大規模プロジェクトになると、ビルドエンジニアに求められる役割も非常に大きくなります。「個の効率」以上に「組織の効率」を上げることで、ゲームフリーク全体の開発力を底上げしていきたいと考えています。
  translation: 《宝可梦 剑·盾》压盘完成、全员共同欢庆的那一刻，至今仍历历在目。我深切体会到了以数年为周期打磨一款作品的主机开发所独有的规模与热情。面对《宝可梦》系列如此庞大的项目，构建工程师肩负的作用也举足轻重。比起单纯提升“个人效率”，我希望通过提高“组织效率”，全面夯实 GAME FREAK 整体的开发实力。
  role: answer
- type: heading
  level: 3
  original: 開発環境にも勤務環境にも、積極投資してくれるから。
  translation: 无论是开发环境还是办公环境，公司都不吝投入。
- type: image
  src: /assets/img/interviews/gamefreak-recruit-ht-pg/img-03.jpg
  alt: H.T.（2020程序员特写）左手托着打开的笔记本电脑，右手持黑色白板笔在白色墙面上绘制系统架构流程图
  caption: 手托笔记本电脑在白板墙上勾画系统与云端架构示意
- type: text
  speaker: H.T.（2020程序员特写）
  speaker_orig: H.T.
  original: 私の野望は「ゲームフリークの開発環境をフルクラウド化する」ことです。外的要因により開発環境も変化せざるを得ない状況なので、柔軟に対応していく体制が必要です。ゲームフリークはすでにクラウドサービスを多用していますが、その取り組みを加速させてフルクラウド化することで、在宅勤務の効率向上や、社外の開発パートナーとの連携を強化していきたい。経営も「クリエイターファースト」の風土で現場の意見を柔軟に取り入れてくれます。新しい機材やシステムの導入にも迅速に対応できるスピード感があるので、実現可能だと信じています。
  translation: 我的抱负是“将 GAME FREAK 的开发环境全面云端化”。受外部因素影响，开发环境也在被迫演变，我们必须建立起灵活应对的体制。GAME FREAK 本身已广泛采用云服务，我希望进一步提速推进全面云端化，在提升居家办公效率的同时，加强与外部开发伙伴的协作。管理层也秉持“创作者优先”的文化，乐于采纳一线意见，引入新设备与新系统的决策速度极快，我相信这一目标一定能实现。
  role: answer
- type: text
  speaker: H.T.（2020程序员特写）
  speaker_orig: H.T.
  original: 研究開発部では、より多様なスキルと経験を持った人材を求めています。システムプログラマとして、モバイルゲームの出身者やゲームエンジン開発の経験者だけでなく、SIer出身者にも来てほしいですね。実力があれば若いうちから要職を任せてもらえますし、勤務形態もとても柔軟。私自身も週3日は在宅勤務、子どもの育児との両立もできています。開発環境でも勤務環境でも、新しい仕組みを積極的に取り入れつづけているので、それが働きがいと働きやすさにつながっています。
  translation: 研发部正渴求拥有更多元技能与背景的人才。就系统程序员岗位而言，除了手游出身或具备游戏引擎开发经验的同行，我们也十分欢迎 SIer（系统集成商）背景的工程师加入。这里只要有实力，年轻时就能独当一面，工作方式也格外灵活——我自己就每周居家办公 3 天，能够很好地兼顾育儿。无论开发环境还是工作制度，公司都在持续积极引入新机制，这正是工作成就感与舒适感的源泉。
  role: answer
source:
  title: 「組織の効率」強化へ。開発環境をフルクラウド化したい。｜プログラマ社員紹介 H.T.
  url: https://www.gamefreak.co.jp/recruit/interview-pg-ht/
  language: ja
  source_type: official_interview
display_title: 全面强化“组织效率”——推动开发环境全面云端化。
---

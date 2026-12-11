---
layout: interview-editorial
archive_type: interview_translation
title: 电Fami Nico Gamer 2022：GAME FREAK前泽圭一谈《阿尔宙斯》与《朱·紫》的宝可梦模型共通化
display_title: 两款宝可梦同时开发的模型共通化
dek: GAME FREAK的CG技术总监前泽圭一在CEDEC 2022讲解《阿尔宙斯》与《朱·紫》同时开发时的模型制作环境。
original_title: 『アルセウス』と『スカーレット・バイオレット』を同時に作るポケモンモデルの制作環境とは？ 共通化されたポケモンモデルにタイトルごとの個性をつけていく【CEDEC 2022】
date: '2022-08-25'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- '访谈'
- 'Game Freak'
- '电Fami Nico Gamer'
- 'CEDEC 2022'
- '宝可梦传说 阿尔宙斯'
- '宝可梦 朱·紫'
- '前泽圭一'
- '模型制作'
- '技术专题'
hero_image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/001.webp
publication: 电Fami Nico Gamer（2022-08-25）
source_kind: lecture_report
author: 柳本マリエ
interviewer: 柳本マリエ
interviewee: 前泽圭一
translator: PokeAmice（DeepSeek 初译）
original_lang: ja
translation_lang: zh-CN
source:
  title: 『アルセウス』と『スカーレット・バイオレット』を同時に作るポケモンモデルの制作環境とは？ 共通化されたポケモンモデルにタイトルごとの個性をつけていく【CEDEC 2022】
  url: https://news.denfaminicogamer.jp/kikakuthetower/220825t
  language: ja
  source_type: media_interview
original_link: https://news.denfaminicogamer.jp/kikakuthetower/220825t
summary: CEDEC 2022 讲座中，GAME FREAK 的 CG 技术总监前泽圭一介绍《宝可梦传说 阿尔宙斯》与《宝可梦 朱·紫》同时开发时对宝可梦模型制作环境与流程的重构，包括交付规格共通化、图形库更新、动作复制与动作捕捉的引入。
entities:
  people:
  - 前泽圭一
  works:
  - 宝可梦传说 阿尔宙斯
  - 宝可梦 朱·紫
  - 宝可梦 剑·盾
  - 宝可梦 红·绿
workflow:
  fetch: live
  translation: deepseek-chat
  proofreading: manual-verified
  published: draft
parallel_items:
- original: 8月23日から25日の3日間にわたり、ゲーム開発者向けカンファレンス「CEDEC2022」が今年もオンラインで開催されている。
  translation: 8月23日至25日为期三天，面向游戏开发者的会议“CEDEC 2022”今年继续在线上举办。
- original: 今回は3日目に行われたセッション『Pokémon LEGENDS アルセウス』（以下、『アルセウス』）と『ポケットモンスター スカーレット・バイオレット』（以下、『スカーレット・バイオレット』）において、「ポケモン2つを同時に作る、ポケモンモデル制作環境」についてレポートしていく。
  translation: 本文将报道第3天举行的专题讲座——围绕《宝可梦传说 阿尔宙斯》（以下简称《阿尔宙斯》）与《宝可梦 朱·紫》（以下简称《朱·紫》），题为“同时制作两款宝可梦的宝可梦模型制作环境”的分享内容。
- original: 本セッションには、株式会社ゲームフリークのCGテクノロジーディレクターである前澤圭一氏が登壇。
  translation: 本场讲座由株式会社GAME FREAK的CG技术总监前泽圭一登台主讲。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/001.webp
  alt: CEDEC 2022 讲演者前泽圭一（GAME FREAK 研究开发部 CG 技术总监）个人简介幻灯片，附肖像照与履历说明
  caption: 讲演者前泽圭一（GAME FREAK 研究开发部 CG 技术总监）的简介与履历。
- original: 『アルセウス』と『スカーレット・バイオレット』はゲーム性もルックの方向性も異なる2つのタイトル。本セッションでは同時に開発するにあたって取り組んだ、環境・フローの見直しについて語られた。
  translation: 《阿尔宙斯》与《朱·紫》在玩法和画面风格方向上截然不同。本场讲座介绍了为同时开发这两款作品而推进的制作环境与流程重构。
- type: heading
  level: 2
  original: ポケモンモデルの総数が1000種を超え、限界を迎える
  translation: 宝可梦模型总数超过1000种，迎来极限
- original: 株式会社ゲームフリークはゲームソフトの企画、開発、販売を行っており、『ポケットモンスター』シリーズを開発している会社である。
  translation: 株式会社GAME FREAK从事游戏软件的企划、开发与销售，正是《宝可梦》系列的开发公司。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/002.webp
  alt: CEDEC 2022 开场介绍幻灯片：展示 GAME FREAK 开发的《Let's Go！皮卡丘·伊布》《剑·盾》《阿尔宙斯》《朱·紫》盒装封面
  caption: 开场介绍：GAME FREAK 于 2018 至 2022 年间推出的多款《宝可梦》3D 作品。
- original: 上記すべて3Dのゲームとなっているため、キャラクターとなるポケモンの「3Dモデル」が存在する。
  translation: 上述作品全部为3D游戏，因此都需要为作为角色的宝可梦制作“3D模型”。
- original: 同社におけるポケモンモデル制作の体制は下記のとおり。
  translation: 该公司的宝可梦模型制作体制如下图所示。
- original: 本セッションでは、R&D（研究開発部）の部分を中心に解説された。R&Dにはアニメーション関係のエンジニアが集約されているという。
  translation: 本场讲座主要围绕R&D（研究开发部）展开讲解。据介绍，动画相关工程师都集中在R&D部门。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/003.webp
  alt: CEDEC 2022 宝可梦模型制作体制幻灯片：展示作品开发团队、R&D（CG 技术实验室）、交付质检团队与外部合作公司的协作架构图
  caption: 宝可梦模型制作体制：由 R&D（CG 技术实验室）、作品开发团队、交付质检团队及外部合作公司共同构成。
- original: 『ソード・シールド』までの仕様・環境は、タイトルごとに分かれていたとのこと。
  translation: 据介绍，截至《剑·盾》，每款作品的规格与制作环境都是彼此独立的。
- original: タイトルごとに「どのような要素が必要なのか」、「どのような表現をするのだろうか」という点をもとに仕様や環境を決め、それぞれ開発されている。
  translation: 每款作品都会基于“需要哪些要素”“要呈现怎样的表现”来制定规格与环境，并各自独立开发。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/004.webp
  alt: CEDEC 2022 幻灯片：展示截至《宝可梦 剑·盾》按作品各自搭建规格与制作环境的流程图
  caption: 截至《宝可梦 剑·盾》的制作环境：按每款作品单独制定规格与制作环境。
- original: しかしながら『赤・緑』から『ソード・シールド』まで、ポケモンモデルの総数は1000種類を超えている。タイトルごとに仕様から練り直して揃えていくのはそろそろ厳しい。それが2018年くらいのことだったという。
  translation: 然而，从《红·绿》到《剑·盾》，宝可梦模型的总数已超过1000种。每款作品都从头重新梳理规格并逐一备齐，已经逐渐难以为继。据称，这一问题在2018年前后便已浮现。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/005.webp
  alt: CEDEC 2022 面临课题幻灯片：列出历代《宝可梦》作品封面，标注模型总数超过 1000 种与按作品制定规格两大课题
  caption: 面临的课题：模型总数已超过 1000 种，按作品逐一制定规格渐趋极限。
- original: 1タイトルでも厳しいという状況の中で、ルックの異なる2つのタイトル『アルセウス』と『スカーレット・バイオレット』が2022年に発売されることとなり、いよいよ課題解決が急務となった。
  translation: 仅开发一款作品都已吃力，视觉风格截然不同的《阿尔宙斯》与《朱·紫》又将于2022年相继发售，解决这一课题终于成了当务之急。
- original: そこで、ポケモンモデル制作体制の環境・フローの見直しが行われることとなった。
  translation: 于是，团队决定重新审视宝可梦模型制作体制的环境与流程。
- type: heading
  level: 2
  original: 納品仕様の共通化
  translation: 交付规格的共通化
- original: 環境・フローの見直しによって、納品物の共通化が行われた。
  translation: 通过重新审视制作环境与流程，团队实现了交付物的共通化。
- original: これまでタイトルごとに納品してきたのであれば、共通の仕様・環境にすればいいのではないか、という発想だ。
  translation: 思路很简单：既然此前都是按作品分别交付，那不如统一改为共通的规格与环境。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/006.webp
  alt: CEDEC 2022 流程重构概要①幻灯片：对比旧流程与新流程，展示由 R&D 提供共通环境与共通规格，统一制作并交付资产给《阿尔宙斯》与《朱·紫》团队
  caption: 流程重构概要①：由 R&D 提供共通环境与共通规格，统一完成资产制作与交付。
- original: 標準マテリアル・基本骨格にて納品し、各タイトルの開発チームに引き渡す。納品後、後工程で手を加え、タイトルごとのグラフィックに整える。
  translation: 模型按标准材质与基本骨骼完成交付，再移交给各作品的开发团队。交付后，在后续工序中加以调整，整理成契合各作品风格的画面表现。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/007.webp
  alt: CEDEC 2022 流程重构概要②幻灯片：展示共通材质与基本骨骼的交付物经各作品后续工序与运行时处理后，呈现《阿尔宙斯》与《朱·紫》不同画风
  caption: 流程重构概要②：以共通材质与基本骨骼交付后，再经各作品的后续工序与运行时加工出各自画风。
- original: また、ライティングもプリセットを用意することで時間や天候に応じて変えていく。
  translation: 此外，光照也提前准备了多套预设，可根据时间与天气进行切换。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/008.webp
  alt: CEDEC 2022 交付环境光照幻灯片：以姆克儿与小猫怪为例展示 12 种按场景、时间与天气准备的光照预设
  caption: 交付环境的光照设定：按地点、时间与天气准备了多种光照预设（图示为姆克儿与小猫怪）。
- original: このように納品することで、これまでかかっていた工数を削減することができる。
  translation: 采用这种交付方式，就能有效削减此前耗费的工时。
- original: 検品については、自動チェックと目視チェックの2段構えになっているとのこと。見た目や負荷をチェックしていく。
  translation: 质检环节采取自动检查与人工目视检查的双重机制，从外观与性能负载两方面把关。
- original: 足の付け根や耳の付け根などはポリゴンが重なり負荷がかかりやすく、必要であれば削減しているという。
  translation: 据称，脚根、耳根等部位的多边形容易重叠并加重渲染负载，必要时会加以精简。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/009.webp
  alt: CEDEC 2022 资产质检幻灯片：并列列出自动检查（命名规范、三角面上限、多重材质指定）与目视检查（闪烁、光影、贴图错位）要点
  caption: 资产质检机制：结合自动检查（命名、三角面数、材质指定等）与人工目视检查（闪烁、光影、贴图错位等）。
- type: heading
  level: 2
  original: グラフィックスライブラリの一新
  translation: 图形库的全面更新
- original: では、共通マテリアル・基本骨格を引き渡したあとの「後工程」ではどのようなことを行っているのか。
  translation: 那么，交付共通材质与基本骨骼之后的“后续工序”会进行哪些工作呢？
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/010.webp
  alt: CEDEC 2022 基本骨骼规范幻灯片：以四臂的怪力 3D 模型为例标注标准化骨骼与手指关节命名规范
  caption: 基本骨骼规范：以怪力为例展示统一的肩、臂、手及手指关节命名规则。
- original: すべてのポケモンに一括して設定するものと、各ポケモンに個別で調整するものがあるとのこと。
  translation: 据介绍，后续工序中既有对所有宝可梦统一应用的设定，也有针对每只宝可梦单独调整的项目。
- original: たとえば、後光の出方、食べ物の配置、ZLで注目したときにどこを見るか、などはゲームのルールに基づいているためタイトル側で設定していく。
  translation: 例如光晕的出现方式、食物的摆放位置、按ZL键注视时的朝向等，都与游戏规则挂钩，因此由各作品开发团队自行设定。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/011.webp
  alt: CEDEC 2022 定位器示例幻灯片：展示《阿尔宙斯》中劈斧螳螂的金色光晕、钻角犀兽进食表现与超音蝠 ZL 锁定注视点
  caption: 定位器（Locator）应用示例：《阿尔宙斯》中的光晕（劈斧螳螂）、进食表现（钻角犀兽）与 ZL 键注视点（超音蝠）。
- original: そのほか、IK（インバース・キネマティクス）などの動的な処理やルックなどもタイトル依存で後付け設定をする。
  translation: 此外，IK（反向运动学）等动态处理与画面风格（Look）也取决于具体作品，会在后续工序中追加设定。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/012.webp
  alt: CEDEC 2022 后置动态处理幻灯片：展示皮卡丘地形射线检测与视线跟踪界面，以及索罗亚克关节控制配置
  caption: IK 等动态处理的后置配置：皮卡丘的地形射线与视线（LookAt）调节界面，以及索罗亚克的关节设置。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/013.webp
  alt: CEDEC 2022 画面风格后置加工幻灯片：展示同一份皮卡丘交付数据分别经管线①与管线②输出为《阿尔宙斯》与《朱·紫》视觉风格
  caption: 画面风格的后置加工：同一份交付数据经不同渲染管线分别适配《阿尔宙斯》与《朱·紫》。
- original: 下記画像の左は納品データのピカチュウ、右は『アルセウス』のピカチュウである。人物や背景はタイトルに合わせて制作されているため、もとの納品データとタイトルのイメージを埋めるため色合わせや質感の調整を行っている。
  translation: 下图左侧为交付数据中的皮卡丘，右侧为《阿尔宙斯》中的皮卡丘。由于人物和背景是按各自作品定制的，为了弥合原始交付数据与作品视觉印象之间的差距，团队会进行配色与质感的调整。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/014.webp
  alt: CEDEC 2022 光照对比幻灯片：左侧为交付环境中的标准皮卡丘模型，右侧为《阿尔宙斯》实机光照下的淡雅色调皮卡丘
  caption: 光照与配色调整对比：左侧为交付数据中的皮卡丘，右侧为《阿尔宙斯》中的实机表现。
- original: 版画風の『アルセウス』では淡い色味、リアル寄りの『スカーレット・バイオレット』ではハッキリとした色味になっている。
  translation: 版画风格的《阿尔宙斯》采用淡雅色调，偏写实的《朱·紫》则采用鲜明色调。
- original: また、『スカーレット・バイオレット』のピカチュウはポケモン史上最高のふさふさ感を出しているという。ピカチュウファンにはたまらないのではないだろうか。
  translation: 此外，据称《朱·紫》的皮卡丘展现了宝可梦史上最蓬松的毛发质感，想必会让皮卡丘粉丝爱不释手吧。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/015.webp
  alt: CEDEC 2022 毛发质感幻灯片：对比《阿尔宙斯》（左）与《朱·紫》（右）中皮卡丘的毛发蓬松质感
  caption: 毛发质感对比：左侧为《阿尔宙斯》的皮卡丘，右侧为呈现系列最蓬松毛发质感的《朱·紫》皮卡丘。
- original: そのほかにも、ジェル状の部位や発光粒子、新しい「テラスタイル」など『スカーレット・バイオレット』ではさまざまな質感が施されている。
  translation: 除此之外，《朱·紫》还加入了凝胶状部位、发光粒子以及新要素“太晶化”等多种质感表现。
  note: 原文误作“テラスタイル”，实指《宝可梦 朱·紫》的新要素“テラスタル”（太晶化）。
- type: heading
  level: 2
  original: アニメーションも「モーションコピー」で共通化する
  translation: 动画也通过“动作复制”实现共通化
- original: アニメーションについても、本当に作るべきものが精査された。というのも、体型の似たポケモンが複数存在しているからだ。すると、「ベースの動きは共通化できるのではないか」という仮説が生まれる。
  translation: 在动画方面，团队也重新梳理了真正需要制作的内容。因为宝可梦中存在不少体型相似的种类，由此便产生了“基础动作能否共通化”的假设。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/016.webp
  alt: CEDEC 2022 相似体型宝可梦对照幻灯片：展示腕力与路卡利欧、叶伊布与伦琴猫等体型相似的宝可梦
  caption: 关注宝可梦特征：许多宝可梦之间存在相似体型（如腕力与路卡利欧、叶伊布与伦琴猫）。
- original: まずは「人型」、「犬猫型」、「ヘビ型」、「ドラゴン型」などポケモンの体型分類を行う。そこで分類されたポケモン同士を「モーションコピー」してみると、共通化ができるという。
  translation: 首先按“人型”“犬猫型”“蛇型”“龙型”等类别对宝可梦进行体型分类。在归类后的宝可梦之间进行“动作复制”，就能实现动作共通化。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/017.webp
  alt: CEDEC 2022 动作精简幻灯片：展示腕力与路卡利欧白模同步做出高举右臂的动作
  caption: 精简真正需要制作的内容：腕力与路卡利欧共用同一套基础动作演示。
- original: 基本的には骨と骨をマッピングして同じ部位に該当するものをコピーするシンプルなものとなっている。
  translation: 原理很简单，基本上是将骨骼与骨骼一一映射，把对应部位的动作复制过去。
- original: 大きさや骨構造が異なっていても、似ていれば対応ができるとのこと。
  translation: 据称，即便体型大小和骨骼结构不同，只要形态相近也能对应处理。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/018.webp
  alt: CEDEC 2022 体型缩放复制幻灯片：以胖丁与波克比线框模型叠加图说明按体型缩放后复制动作的原理
  caption: 体型大小不同时的处理：以胖丁与波克比为例，先进行比例缩放再复制动作。
- type: image
  image: /assets/img/interviews/2022-08-25-interview-cedec-2022-legends-arceus-scarlet-violet-pipeline/019.webp
  alt: CEDEC 2022 骨骼重定向幻灯片：展示通过重定向将路卡利欧的骨骼层级动画映射到腕力骨骼结构上
  caption: 骨骼结构不同时的处理：将路卡利欧的动画经重定向（Retarget）映射到腕力的骨骼上。
- original: 実際にモーションコピーを使った例は下記のとおり。ドラゴン型の歩き方やしっぽの動かし方、ヘビ型のうねうね感などがコピーできる。
  translation: 实际应用动作复制的示例如下：龙型的步态与甩尾动作、蛇型的蜿蜒扭动感等都可以直接复制。
- original: このようにポケモンからポケモンへモーションの流し込みをすることで工数を減らすことができる。
  translation: 像这样将动作从一只宝可梦套用到另一只宝可梦上，就能有效减少工时。
- original: しかし、もととなるポケモンがいない場合はコピーが使えない。
  translation: 不过，如果没有可作为来源的宝可梦，就无法使用复制。
- original: その場合は社内のモーションキャプチャを導入しているという。撮影したデータをポケモンに流しこむことでイメージをつかみやすくなり、工数を減らすことができるとのこと。
  translation: 这种情况下会启用公司内部的动作捕捉设备。将拍摄数据导入宝可梦模型，有助于快速把握整体效果，从而减少工时。
- original: こうした仕組みの導入によってアニメーションの効率化を図ることに成功している。
  translation: 通过引入这套机制，团队成功提升了动画制作效率。
- original: ポケモン2タイトルを同時に作るため、納品物を共通化するという抜本的な見直しが行われていた。
  translation: 为了同时开发两款宝可梦作品，团队推进了将交付物共通化的根本性重构。
- original: 個人的には、これまでのポケモンモデル1000種類以上がタイトルごとに作られていたことにも驚いている。
  translation: 就我个人而言，过去超过1000种宝可梦模型竟然都是按作品分别制作的，这一点也让我颇感惊讶。
- original: 共通化の仕組みが導入されたことにより工数を減らすことができたということは、今後の『ポケモン』シリーズの発売スパン短縮にも繋がるかもしれない。 もしそうであればファンにとっては朗報となるだろう。
  translation: 引入共通化机制后减少了工作量，这或许也有助于今后缩短《宝可梦》系列的发售间隔。倘若如此，对粉丝来说无疑是个好消息。
- original: そして、ポケモン史上最高のふさふさ感を出したという『バイオレット・スカーレット』のピカチュウが楽しみでならない。
  translation: 而且，据称呈现宝可梦史上最蓬松毛发质感的《朱·紫》皮卡丘，也实在令人期待。
era: 2019–2026 · Expansion / 极巨化与开放世界
---

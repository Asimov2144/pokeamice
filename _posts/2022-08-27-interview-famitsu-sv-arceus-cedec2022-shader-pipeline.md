---
archive_type: interview_translation
layout: interview-editorial
title: Fami通 CEDEC 2022 报道：两款宝可梦作品并行开发的模型与动画制作流程
original_title: 『ポケモン スカーレット・バイオレット』のピカチュウはシリーズ史上最高のふさふさ感を実現。『ポケモンレジェンズ アルセウス』との同時制作における制作環境を解説【CEDEC2022】
date: 2022-08-27 12:00:00 +0900
era_skin: 2022
source_url: https://www.famitsu.com/news/202208/27273621.html
source:
  title: 『ポケモン スカーレット・バイオレット』のピカチュウはシリーズ史上最高のふさふさ感を実現。『ポケモンレジェンズ アルセウス』との同時制作における制作環境を解説【CEDEC2022】
  url: https://www.famitsu.com/news/202208/27273621.html
  language: ja
  source_type: web_article
original_lang: ja
original_language: ja
translation_lang: zh-CN
hero_image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/001.webp
categories:
- 访谈
- 技术解析
tags:
- 宝可梦 朱·紫
- 宝可梦传说 阿尔宙斯
- CEDEC
- Game Freak
- 3D建模
- 着色器
- 皮卡丘
- 开放世界
author: ファミ通.com 編集部
interviewee: 前泽圭一（GAME FREAK 研究开发部 CG 技术总监）
cast:
- id: maezawa
  name: 前泽圭一
  role: GAME FREAK 研究开发部 CG 技术总监
parallel_items:
- type: paragraph
  speaker: Fami通编辑部
  original: 2022年8月23日～25日の期間に開催された、日本最大のコンピュータエンターテインメント開発者向けカンファレンス“CEDEC 2022”。本稿では、8月25日に行われたセッション“【アルセウス＋スカーレット・バイオレット】ポケモン2つを同時に作る、ポケモンモデル制作環境”の模様をお届け。
  translation: 日本规模最大的计算机娱乐开发者大会“CEDEC 2022”于8月23日至25日举行。本文报道8月25日举行的讲座“【阿尔宙斯＋朱·紫】同时制作两款宝可梦：宝可梦模型制作环境”的现场内容。
  role: commentary
- type: heading
  level: 2
  original: 1年で2タイトルを制作するため、1000種類以上のポケモンモデルを共通化
  translation: 为在一年内制作两款作品，将超过1000种宝可梦模型共通化
- type: paragraph
  speaker: Fami通编辑部
  original: セッションではまず、ポケモンのモデルの制作体制について紹介。前澤氏の所属するR＆D（研究開発部）では、ゲームエンジンやグラフィックの表現を実現するためのシステムを開発し、各タイトルの開発チームに提供する。その際、ゲームフリーク内部や外部の協力会社にある納品チームのチェックが行われている。
  translation: 讲座首先介绍了宝可梦模型的制作体制。前泽所在的研究开发部（R&D）负责开发游戏引擎以及用于实现图形表现的系统，并提供给各作品的开发团队。在此过程中，GAME FREAK 内部及外部合作公司的交付团队也会进行检查。
  role: commentary
- type: paragraph
  speaker: Fami通编辑部
  original: なお、R＆Dにはグラフィック、アニメーション関係のエンジニアが集約している。
  translation: 此外，图形与动画相关的工程师都集中在研究开发部。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/001.webp
  alt: CEDEC 2022 讲演现场：GAME FREAK 研究开发部 CG 技术总监前泽圭一在讲台发言
  caption: GAME FREAK 研究开发部 CG 技术总监前泽圭一。
  caption_original: ゲームフリーク 研究開発部 CGテクノロジーディレクター・前澤圭一氏。
- type: paragraph
  speaker: Fami通编辑部
  original: 本セッションでは、『ポケットモンスター』シリーズを開発するゲームフリークの研究開発部 CGテクノロジーディレクターの前澤圭一氏が登壇。
  translation: 本场讲座由《宝可梦》系列开发商 GAME FREAK 研究开发部 CG 技术总监前泽圭一登台主讲。
  role: commentary
- type: paragraph
  speaker: Fami通编辑部
  original: 2022年1月28日に発売された『Pokémon LEGENDS アルセウス』（以下、『アルセウス』）と、同じく2022年11月18日に発売予定の『ポケットモンスター スカーレット・バイオレット』（以下、『スカーレット・バイオレット』）、ゲーム性も見た目の方向性も異なるふたつのタイトルを同時に開発するにあたって行った“環境・フローの見直し”について解説された。
  translation: 《宝可梦传说 阿尔宙斯》（以下简称《阿尔宙斯》）已于2022年1月28日发售，《宝可梦 朱·紫》（以下简称《朱·紫》）则预定于同年11月18日发售。本场讲座讲解了为同时开发这两款玩法与画面风格方向迥异的作品所推进的“制作环境与流程重构”。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/002.webp
  alt: CEDEC 2022 宝可梦模型制作体制幻灯片：展示作品开发团队、R&D（CG 技术实验室）、交付质检团队与外部合作公司的协作架构图
  caption: 宝可梦模型制作体制：由 R&D（CG 技术实验室）、作品开发团队、交付质检团队及外部合作公司共同构成。
- type: paragraph
  speaker: Fami通编辑部
  original: 『ポケットモンスター ソード・シールド』（以下、『ソード・シールド』）までは、各タイトルごとの仕様・環境に合わせて、「どのような要素が必要か」、「どのような表現をするのか」という点をもとにシステムを開発し、提供していたという。
  translation: 据介绍，截至《宝可梦 剑·盾》（以下简称《剑·盾》），团队一直配合每款作品各自的规格与制作环境，基于“需要哪些要素”“要呈现怎样的表现”来开发并提供相应系统。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/003.webp
  alt: CEDEC 2022 制作环境幻灯片：展示截至《宝可梦 剑·盾》按每款作品独立制定规格与环境的流程
  caption: 截至《宝可梦 剑·盾》的制作环境：按每款作品单独制定规格与制作环境。
- type: paragraph
  speaker: Fami通编辑部
  original: しかし、初代の『ポケットモンスター 赤・緑』から近年の『ソード・シールド』までのポケモンモデルの総数は1000種類を超えている。これを各タイトルごとに仕様から練り直して揃えていくのは、そろそろ厳しいものがあったという。それは、2018年ごろから感じていたそうだ。
  translation: 然而，从初代《宝可梦 红·绿》到近年的《剑·盾》，宝可梦模型的总数已超过1000种。如果每开发一款作品都从头重新梳理规格并逐一备齐，已经逐渐难以为继。据称，团队从2018年前后便开始感受到这一问题。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/004.webp
  alt: CEDEC 2022 面临课题幻灯片：列出历代《宝可梦》作品封面，标注模型总数超过 1000 种与按作品制定规格两大课题
  caption: 面临的课题：模型总数已超过 1000 种，按作品逐一制定规格渐趋极限。
- type: paragraph
  speaker: Fami通编辑部
  original: 1タイトルでも厳しいというときに、版画テイストでアクション寄りの『アルセウス』と、リアルテイストでオープンワールド調の『スカーレット・バイオレット』、ルックの異なる2タイトルを同時制作するのは限界がある。そのため、環境・フローの見直しが行われた。
  translation: 仅开发一款作品都已吃力，还要同时制作版画风格、偏向动作玩法的《阿尔宙斯》，以及偏写实风格、开放世界形式的《朱·紫》，两款画面风格截然不同的作品并行开发显然触及极限。为此，团队对制作环境与流程进行了重构。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/005.webp
  alt: CEDEC 2022 迈向次世代时间轴幻灯片：对比 2018 年秋起并行推进、分别于 2022 年 1 月和 11 月发售的《阿尔宙斯》与《朱·紫》
  caption: 迈向次世代：2018 年秋起并行推进版画动作风的《阿尔宙斯》（2022 年 1 月发售）与写实开放世界的《朱·紫》（2022 年 11 月发售），解决流程课题刻不容缓。
- type: heading
  level: 2
  original: 共通の環境・仕様を提供し、後工程でタイトルに合ったポケモンモデルに
  translation: 提供共通的制作环境与规格，在后续工序中调整为契合各作品的宝可梦模型
- type: paragraph
  speaker: Fami通编辑部
  original: 環境・フローの見直しとして最初に行われたのは“納品仕様の共通化”。これまで各タイトルごとに環境・仕様を制作してきたところの共通化を図った。この共通環境・仕様に則り、アセット制作・納品の工程を経てそれぞれのタイトル開発チームへ提供を行う。納品時には、標準マテリアル・基本骨格が設定されたものが引き渡され、各チームの後工程でタイトルごとに調整される。
  translation: 制作环境与流程重构的第一步，是推进“交付规格的共通化”。过去按每款作品分别搭建环境与规格的做法，由此改为统一共用。美术资产遵循这套共通环境与规格完成制作和交付，再移交给各作品的开发团队。交付时，模型已配置好标准材质与基本骨骼，之后由各团队在后续工序中按作品需求加以调整。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/006.webp
  alt: CEDEC 2022 流程重构概要①幻灯片：展示 R&D 统一提供共通环境与规格，完成资产制作与交付给两款作品团队
  caption: 流程重构概要①：由 R&D 提供共通环境与共通规格，统一完成资产制作与交付。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/source-l_6308ecf0e74f0.webp
  alt: CEDEC 2022 流程重构概要②幻灯片：展示共通材质与基本骨骼经各作品后续工序与运行时加工出不同画面风格
  caption: 流程重构概要②：以共通材质与基本骨骼交付后，再经各作品的后续工序与运行时加工出各自画风。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/007.webp
  alt: CEDEC 2022 交付规格着色示例幻灯片：以烈咬陆鲨 3D 模型演示多层基础色调色器参数调整界面
  caption: 交付规格着色示例：以烈咬陆鲨模型演示通过基础色图层参数进行配色调节。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/source-l_6308ecf0c5b82.webp
  alt: CEDEC 2022 眼球与毛发表现幻灯片：分别以洗翠卡蒂狗与魔尼尼 3D 模型特写展示标准材质下的毛发与眼部结构
  caption: 交付规格中的眼球与毛发表现（图示为洗翠卡蒂狗与魔尼尼）。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/008.jpg
  alt: CEDEC 2022 顶点动画幻灯片：以烈焰猴头部火焰为例说明使用置换贴图（DisplacementMap）表现摇曳动态
  caption: 顶点动画示例：以烈焰猴为例，通过置换贴图（DisplacementMap）表现火焰摇曳感。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/source-l_6308ecf079b54.webp
  alt: CEDEC 2022 交付环境光照幻灯片：以姆克儿与小猫怪为例展示 12 种按地点、时间与天气准备的光照预设
  caption: 交付环境的光照设定：按地点、时间与天气准备了多种光照预设（图示为姆克儿与小猫怪）。
- type: paragraph
  speaker: Fami通编辑部
  original: 検品は、自動チェックと目視チェックによって、見た目や負荷に問題がないかをチェック。負荷については、首の付け根や耳の付け根などはポリゴンが重なり負荷が大きくなりやすいので、軽くするために削減しているという。
  translation: 质检环节通过自动检查与人工目视检查，确认模型的外观与性能负载是否存在问题。据称，颈部、耳根等部位的多边形容易重叠而加重渲染负载，因此会加以精简以减轻开销。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/009.webp
  alt: CEDEC 2022 资产质检幻灯片：并列列出自动检查（命名规范、三角面上限、多重材质指定）与目视检查（闪烁、光影、贴图错位）要点
  caption: 资产质检机制：结合自动检查（命名、三角面数、材质指定等）与人工目视检查（闪烁、光影、贴图错位等）。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/010.webp
  alt: CEDEC 2022 简易负载检查幻灯片：以多角度皮卡丘模型热力剪影演示对多边形重叠程度进行评分检测
  caption: 简易性能负载检查：将多边形重叠程度量化评分，便于排查过密区域（图示为皮卡丘）。
- type: paragraph
  speaker: Fami通编辑部
  original: 続く後工程では、ポケモンのモデルに細かい調整が実施されるが、すべてのポケモンに一括して設定するものと、各ポケモンに個別で調整するものがある。たとえば『アルセウス』でいうと、後光の出かたや食事の際の食べ物の位置、ZLボタンを押して注目したときにどこを向くか、といったところはゲームのルールに紐づいているため、タイトル側で設定する。
  translation: 在随后的后续工序中，团队会对宝可梦模型进行精细调整，其中既有面向所有宝可梦统一应用的设定，也有针对每只宝可梦单独调整的项目。例如在《阿尔宙斯》中，光晕的出现方式、进食时食物的摆放位置，以及按下ZL键注视时的朝向，都与游戏规则直接挂钩，因此由各作品开发团队自行设定。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/011.webp
  alt: CEDEC 2022 定位器示例幻灯片：展示《阿尔宙斯》中劈斧螳螂的金色光晕、钻角犀兽进食表现与超音蝠 ZL 锁定注视点
  caption: 定位器（Locator）应用示例：《阿尔宙斯》中的光晕（劈斧螳螂）、进食表现（钻角犀兽）与 ZL 键注视点（超音蝠）。
- type: paragraph
  speaker: Fami通编辑部
  original: そのほかには、IK（インバース・キネマティクス）や視線制御などの動的処理もタイトル依存のものとして後付けしていく。
  translation: 此外，IK（反向运动学）与视线控制等动态处理也因作品而异，会在后续工序中追加配置。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/012.webp
  alt: CEDEC 2022 后置动态处理幻灯片：展示皮卡丘地形射线检测与视线跟踪界面，以及索罗亚克关节控制配置
  caption: IK 等动态处理的后置配置：皮卡丘的地形射线与视线（LookAt）调节界面，以及索罗亚克的关节设置。
- type: heading
  level: 2
  original: 各タイトルの世界観に合ったグラフィックに調整。『スカーレット・バイオレット』のピカチュウは“『ポケモン』史上最高のふさふさ感”を表現
  translation: 调整为契合各作品世界观的画面：《朱·紫》的皮卡丘呈现“《宝可梦》史上最蓬松的毛发质感”
- type: paragraph
  speaker: Fami通编辑部
  original: 環境・フローの見直しとして、グラフィックスライブラリも一新。各タイトルの後工程によってルックの後付けなど加工を行い、グラフィックのさらなるクオリティーアップも図れるようになった。
  translation: 作为制作环境与流程重构的一部分，团队还全面更新了图形库。各作品能够在后续工序中进行画面风格（Look）的后置加工，从而进一步提升画面品质。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/013.webp
  alt: CEDEC 2022 材质流程重构幻灯片：对比《剑·盾》在 Maya 中打包材质二进制与新环境仅输出材质名、在运行时绑定材质的架构
  caption: 流程重构对比：《剑·盾》将材质与网格一同打包输出，新环境改为仅传递材质名并由运行时对应具体材质。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/014.webp
  alt: CEDEC 2022 画面风格后置加工幻灯片：展示同一份皮卡丘交付数据经管线①与管线②分别输出为《阿尔宙斯》与《朱·紫》画风
  caption: 画面风格的后置加工：同一份交付数据经不同渲染管线分别适配《阿尔宙斯》与《朱·紫》。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/015.webp
  alt: CEDEC 2022 渲染管线分步图幻灯片：按①至④展示《阿尔宙斯》场景从基础渲染到叠加版画滤镜与光照的合成步骤
  caption: 《阿尔宙斯》渲染管线分步演示：画面经①至④逐步叠加光照与风格化后期处理。
- type: paragraph
  speaker: Fami通编辑部
  original: 以下の画像では、左が納品環境のピカチュウで右は『アルセウス』のピカチュウ。納品データは共通のものだが、人物や背景などはタイトルに合わせて制作されているため、その間のイメージの差を埋めるべく、色合わせや質感の調整などが行われる。
  translation: 下图左侧为交付环境中的皮卡丘，右侧为《阿尔宙斯》中的皮卡丘。尽管交付数据是共通的，但人物与背景均按各自作品定制，因此需要通过配色与质感调整来弥合两者之间的视觉差距。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/016.webp
  alt: CEDEC 2022 光照对比幻灯片：左侧为交付环境中的标准皮卡丘模型，右侧为《阿尔宙斯》实机光照下的淡雅色调皮卡丘
  caption: 光照与配色调整对比：左侧为交付环境中的皮卡丘，右侧为《阿尔宙斯》中的实机表现。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/017.webp
  alt: CEDEC 2022 质感调整幻灯片：展示为毒刺水母与雪妖女追加质感，以及修正火伊布耳部法线接缝与幽尾玄鱼嘴部显示错误
  caption: 质感调整与错误修正：为毒刺水母、雪妖女追加材质表现，并修正火伊布与幽尾玄鱼的模型及法线瑕疵。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/018.webp
  alt: CEDEC 2022 半透明处理幻灯片：左侧标注三蜜蜂翅膀全部改为不透明，右侧标注花岩怪仅背面改为不透明
  caption: 针对各作品进行调整，例如把三蜜蜂等虫宝可梦的翅膀改为不透明，或只让花岩怪的背面不透明。
  caption_original: ミツハニーのようなむしポケモンの羽根を不透明にしたり、ミカルゲのようなポケモンの場合は背面だけを不透明にしたりするといった、タイトルにあった調整が実施されている。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/019.webp
  alt: CEDEC 2022 火焰与烟雾特效幻灯片：以鸭嘴炎兽、烈焰马与鬼斯为例演示后续工序追加粒子特效
  caption: 火花和烟雾等效果通过粒子实现。
  caption_original: 火の粉や煙などを表現する際には、パーティクルで対応。
- type: paragraph
  speaker: Fami通编辑部
  original: 各タイトルのコンセプトにあったグラフィックにするため、『アルセウス』では版画風のニュアンスを追加。また、空や水などをコンセプトに合わせた景観表現を行ったり、色調補正を行って淡い色調に加工したりしている。
  translation: 为呈现契合各作品视觉概念的画面，《阿尔宙斯》融入了版画般的质感；天空、水面等景观也围绕这一方向打造，并通过色调校正加工出淡雅的色彩。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/020.webp
  alt: CEDEC 2022 渐变表现幻灯片：对比初期概念图与《阿尔宙斯》实机画面，说明追加版画风格渐变层次
  caption: 渐变表现：对照初期概念图，在《阿尔宙斯》实机画面中融入版画风的明暗与色彩渐变。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/021.webp
  alt: CEDEC 2022 天空与水面表现幻灯片：展示《阿尔宙斯》晴朗天空云层与河岸水面反光的景观效果
  caption: 天空与水面：契合《阿尔宙斯》整体概念的云层与水域景观表现。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/022.webp
  alt: CEDEC 2022 色调校正对比幻灯片：同一处洗翠原野画面左右分屏展示色调校正前后的淡雅色彩差异
  caption: 色调校正对比：左右分屏展示《阿尔宙斯》通过后期调色营造淡雅色调的效果。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/023.webp
  alt: CEDEC 2022 其余后期滤镜幻灯片：展示夜晚篝火与昼间天空岩壁在色调校正基础上叠加其他滤镜的前后对比
  caption: 其余后期滤镜：配合色调校正一并套用的光晕与柔和滤镜前后对比。
- type: paragraph
  speaker: Fami通编辑部
  original: セッションでは、『スカーレット・バイオレット』における後工程での調整についても紹介。たとえば、ピカチュウは“『ポケモン』史上最高のふさふさ感”を表現。新ポケモン・クワッサのジェル部位、ミライドンの発光粒子、新要素“テラスタル”の質感も演出。そのほか、空・海・街並みもリアル寄りの表現となっている。
  translation: 讲座还介绍了《朱·紫》在后续工序中的调整。例如，皮卡丘呈现了“《宝可梦》史上最蓬松的毛发质感”；此外还着力刻画了新宝可梦润水鸭的凝胶状部位、密勒顿的发光粒子，以及新要素“太晶化”的质感。天空、海洋与街景也均采用偏写实的表现手法。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/024.webp
  alt: CEDEC 2022 毛发质感幻灯片：对比《阿尔宙斯》（左）与《朱·紫》（右）中皮卡丘的毛发蓬松质感
  caption: 毛发质感对比：左侧为《阿尔宙斯》的皮卡丘，右侧为呈现系列最蓬松毛发质感的《朱·紫》皮卡丘。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/025.webp
  alt: CEDEC 2022 凝胶状部位与发光粒子幻灯片：左侧为《朱·紫》润水鸭头顶凝胶光泽，右侧为骑乘形态密勒顿体表发光粒子
  caption: 《朱·紫》特有材质：润水鸭的凝胶状头部（左）与密勒顿的发光粒子效果（右）。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/026.webp
  alt: CEDEC 2022 太晶化质感幻灯片：展示《朱·紫》中皮卡丘、伊布等宝可梦呈现晶体切面折射的太晶化画面
  caption: 《朱·紫》新要素“太晶化”的晶体折射质感表现。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/027.webp
  alt: CEDEC 2022 太晶化变体幻灯片：展示不同太晶属性宝可梦头顶草、水、火系结晶皇冠的多样特效
  caption: 太晶化的多样变体：对应不同太晶属性呈现各异的头冠结晶与光效。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/028.webp
  alt: CEDEC 2022 天空海洋与街景幻灯片：展示《朱·紫》海滩毛球与帕底亚风车小镇向日花怪两张偏写实场景截图
  caption: 天空、海洋与街景：《朱·紫》偏向写实的帕底亚地区环境表现（图示为毛球与向日花怪）。
- type: heading
  level: 2
  original: ポケモンたちの膨大なアニメーションは、“モーションコピーツール”で共通化。ときにはモーションキャプチャーも活用
  translation: 用“动作复制工具”实现海量动画共通化，并灵活运用动作捕捉
- type: paragraph
  speaker: Fami通编辑部
  original: 『ポケモン』作品において、各ポケモンの特徴にあった動きというのも重要だが、それをひとつずつアニメーションで制作するとなると、膨大な物量となってくる。一方で、体形の似たポケモンも複数存在している。
  translation: 在《宝可梦》作品中，契合每只宝可梦特征的动作固然重要，但若逐一制作动画，工作量将极为庞大。另一方面，宝可梦中也存在不少体型相似的种类。
  role: commentary
- type: paragraph
  speaker: Fami通编辑部
  original: であれば、「ベースとなる動きを共通化してから個性付けをしていけば開発の労力が減るのではないか？」という考えが生まれた。これをきっかけに、アニメーションの物量対策を実施することになる。
  translation: 由此便产生了“如果先将基础动作共通化，再分别赋予个性，岂不是能减轻开发负担”的思路。动画制作工作量的应对方案也由此展开。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/029.webp
  alt: CEDEC 2022 动画制作清单幻灯片：表格列出待机、旋转、行走、奔跑、跳跃、睡眠、进食等各类动作与帧数，标注乘以宝可梦总数
  caption: 庞大的动画清单：待机、移动、跳跃、睡眠、进食等数十项动作都需乘以宝可梦总数。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/030.webp
  alt: CEDEC 2022 相似体型宝可梦对照幻灯片：展示腕力与路卡利欧、叶伊布与伦琴猫等体型相似的宝可梦
  caption: 关注宝可梦特征：许多宝可梦之间存在相似体型（如腕力与路卡利欧、叶伊布与伦琴猫）。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/031.webp
  alt: CEDEC 2022 动作精简幻灯片：展示腕力与路卡利欧白模同步做出高举右臂的动作
  caption: 精简真正需要制作的内容：腕力与路卡利欧共用同一套基础动作演示。
- type: paragraph
  speaker: Fami通编辑部
  original: まずはポケモンを人型、犬猫型、ヘビ型、ドラゴン型などで体型を分類。そこからモーションを共通化するための“モーションコピーツール”が開発された。
  translation: 团队首先按人型、犬猫型、蛇型、龙型等类别为宝可梦进行体型分类，并以此为基础开发了用于动作共通化的“动作复制工具”。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/032.webp
  alt: CEDEC 2022 宝可梦体型分类幻灯片：四宫格列出人型（腕力、路卡利欧）、犬猫型（伦琴猫、叶伊布）、蛇型（大岩蛇、大钢蛇）与龙型（尖牙陆鲨、烈咬陆鲨）
  caption: 宝可梦体型分类：按人型、犬猫型、蛇型、龙型等类别归组，以便动作共通化。
- type: paragraph
  speaker: Fami通编辑部
  original: “モーションコピーツール”では、基本的に骨と骨をマッピングして同じ部位に該当するものをコピー。大きさが違う場合にも補正をかけてコピーが可能。骨構造が異なる場合でも、手が2本、足が2本と構造が似ていれば、リターゲットによって対応できる。
  translation: “动作复制工具”的基本原理是将骨骼与骨骼一一映射，把对应部位的动作复制过去。即便体型大小不同，也可先校正比例再复制；即便骨骼结构存在差异，只要同为两臂两腿等相似结构，也能通过重定向（Retarget）处理。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/033.webp
  alt: CEDEC 2022 动作复制工具开发幻灯片：展示工具列表界面与旧世代数据尾部骨骼关节关联复制示例
  caption: “动作复制工具”开发界面：将源骨骼与目标骨骼关节建立映射关联，即可批量复制旧世代动作数据。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/034.webp
  alt: CEDEC 2022 体型缩放复制幻灯片：以胖丁与波克比线框模型叠加图说明按体型缩放后复制动作的原理
  caption: 体型大小不同时的处理：以胖丁与波克比为例，先进行比例缩放再复制动作。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/035.webp
  alt: CEDEC 2022 骨骼重定向幻灯片：展示通过重定向将路卡利欧的骨骼层级动画映射到腕力骨骼结构上
  caption: 骨骼结构不同时的处理：将路卡利欧的动画经重定向（Retarget）映射到腕力的骨骼上。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/036.webp
  alt: CEDEC 2022 龙型重定向示例幻灯片：展示快龙与喷火龙 3D 白模同步演示步态、振翅与甩尾动作
  caption: 龙型宝可梦除了步态，还可以复制翅膀和尾巴的动作。
  caption_original: ドラゴン型の場合、歩きかたのほかに翼や尻尾の動きをコピーできる。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/037.webp
  alt: CEDEC 2022 蛇型重定向示例幻灯片：展示烈空坐与土龙弟弟 3D 白模同步演示蜿蜒扭动动作
  caption: 蛇型宝可梦则可以复制蜿蜒扭动的动作。
  caption_original: ヘビ型の場合、うねうねとした動きがコピー可能だ。
- type: paragraph
  speaker: Fami通编辑部
  original: コピーのもととなるポケモンがいない場合には、ゲームフリーク内部のモーションキャプチャーを導入。撮影したデータをそのままポケモンに流しこむことでイメージをつかむことができ、大幅な工数削減ができるそうだ。
  translation: 如果没有合适的宝可梦可作为动作来源，团队则会启用 GAME FREAK 内部的动作捕捉设备。将拍摄数据直接导入宝可梦模型即可快速把握整体效果，据称能大幅削减工时。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/038.webp
  alt: CEDEC 2022 动作捕捉环境引入幻灯片：展示 GAME FREAK 内部动作捕捉摄影棚、惯性动捕套装设备箱及控制软件界面
  caption: 引入公司内部动作捕捉环境：内部拍摄场地、穿戴式动捕设备箱与配套处理界面。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/039.webp
  alt: CEDEC 2022 动作捕捉应用示例幻灯片：左侧为人体动捕骨架数据，右侧实时驱动腕力 3D 白模做出对应动作
  caption: 动作捕捉应用示例：将人体动捕骨架数据直接映射到腕力模型上。
- type: paragraph
  speaker: Fami通编辑部
  original: 一方、課題として、リガ―（※）が不足していることが挙げられるという。これについては、“ポケリグ”を開発して構造の標準化を行うことで、アニメーション制作の効率化を図ることができたそうだ。
  translation: 另一方面，团队也面临绑定师（※）人手不足的课题。对此，团队开发了“PokeRig”工具将绑定结构标准化，成功提升了动画制作效率。
  role: commentary
- type: note
  original: ※CGキャラクターにアニメーションを付けるための“リグ（動かす仕組み）”を設定する人。
  translation: ※绑定师：为CG角色配置“绑定”（即驱动角色动作的结构）的人员。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/040.webp
  alt: CEDEC 2022 PokeRig 开发幻灯片：以烈空坐与钻角犀兽及积木式部件（面部、尾部、脊柱、手臂）示意图说明绑定结构标准化
  caption: “PokeRig”绑定工具开发：通过模块化组合面部、尾部、脊柱、手臂等组件，缓解绑定师人手不足并实现结构标准化。
- type: paragraph
  speaker: Fami通编辑部
  original: また、ランタイムでの動的制御を行う場合も。ポケモンの背骨をシミュレーションすることで、アーボのうねうねとした動きや、レントラーなどの四足歩行のポケモンの傾斜歩行を自然と行えるようにしている。
  translation: 此外，部分动作也会在运行时进行动态控制。通过模拟宝可梦的脊柱，阿柏蛇的蜿蜒滑行以及伦琴猫等四足宝可梦在斜坡上的行走姿态，都能呈现得更为自然。
  role: commentary
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/041.webp
  alt: CEDEC 2022 运行时动态控制幻灯片：展示草地上阿柏蛇沿路径蜿蜒爬行的脊柱实时模拟参数面板
  caption: 运行时动态控制：通过实时模拟脊柱动画，让阿柏蛇自然呈现蜿蜒滑行轨迹。
- type: image
  image: /assets/img/interviews/2022-08-27-interview-famitsu-sv-arceus-cedec2022-shader-pipeline/042.webp
  alt: CEDEC 2022 斜坡地形适配幻灯片：以皮卡丘与伦琴猫为例展示基于多条地形射线检测实时贴合坡面姿态
  caption: 斜坡地形适配：通过多点地形射线检测，让皮卡丘与伦琴猫等宝可梦在斜坡上自然站立与行走。
- type: paragraph
  speaker: Fami通编辑部
  original: 共通の環境・仕様を用意することで各タイトルに合わせて制作する必要がなくなり、納品までの制作時間の短縮に成功。そして、後工程によってタイトルごとによる異なるルックとゲーム性を高い品質で実現。アニメーション制作の効率化も図られたことで、『アルセウス』と『スカーレット・バイオレット』の2タイトル同時制作が可能となった。
  translation: 准备共通的环境与规格后，团队不必再为每款作品分别从头制作，成功缩短了交付前的开发周期；随后再经后续工序，高品质实现了两款作品各自迥异的画风与玩法。再加上动画制作效率的提升，《阿尔宙斯》与《朱·紫》两款作品的并行制作才得以实现。
  role: commentary
- type: paragraph
  speaker: Fami通编辑部
  original: 我々が大きな間を置かずに高品質なゲームを手にできるのは、こうした企業努力のおかげ。日々感謝しつつ楽しみたいところだ。
  translation: 我们之所以无需久等便能玩到高品质的游戏，离不开企业在这些环节的持续投入。游玩之余，也不妨常怀感念。
  role: commentary
entities:
  people:
  - 前泽圭一
  works:
  - 宝可梦传说 阿尔宙斯
  - 宝可梦 朱·紫
  - 宝可梦 剑·盾
  - 宝可梦 红·绿
workflow:
  proofreading: manual-verified
source_kind: technical_report
summary: CEDEC 2022 讲演介绍《宝可梦传说 阿尔宙斯》与《宝可梦 朱·紫》同时开发时的制作流程：统一交付规格与制作环境，再在后续工序按各作品调整视觉风格，并借助动作复制工具、动作捕捉与 PokeRig 绑定工具提升动画制作效率。
dek: GAME FREAK 介绍两款宝可梦作品并行开发时，如何共用模型素材和动画。
topics:
- "开发流程"
- "角色设计"
- "动画制作"
- "系统设计"
- "图形技术"
mentions:
  people:
  - "前泽圭一"
  works:
  - "宝可梦 红·绿"
  - "宝可梦 剑·盾"
  - "宝可梦传说 阿尔宙斯"
  - "宝可梦 朱·紫"
---

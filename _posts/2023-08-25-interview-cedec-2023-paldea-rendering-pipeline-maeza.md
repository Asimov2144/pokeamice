---
layout: interview-editorial
archive_type: interview_translation
title: '[访谈翻译] 4Gamer CEDEC 2023 报告：前泽圭一详解《宝可梦 朱·紫》帕底亚全开放世界视觉呈现与流式渲染管线'
display_title: 《宝可梦 朱·紫》如何描绘帕底亚地区
dek: GAME FREAK 前泽圭一在 CEDEC 2023 详解《宝可梦 朱·紫》从着色器处理到资源构成的视觉表现机制。
original_title: ［CEDEC 2023］「ポケモンSV」はリアルな世界を目指していた。「パルデア地方を描き出す――見た目の仕組みを徹底解説！」レポート
date: '2023-08-25'
era_skin: '2019'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 访谈
- GAME FREAK
- 4Gamer
- CEDEC 2023
- 前泽圭一
- 朱紫
- 帕底亚
- 图形渲染
- 开放世界
- 技术报告
- Pokemon
- CEDEC
publication: 4Gamer.net（2023-08-25）
source_kind: lecture_report
author: Igarashi
interviewer: Igarashi
interviewee: 前泽圭一
translator: PokeAmice（DeepSeek 初译）
original_lang: ja
translation_lang: zh-CN
source:
  title: ［CEDEC 2023］「ポケモンSV」はリアルな世界を目指していた。「パルデア地方を描き出す――見た目の仕組みを徹底解説！」レポート
  url: https://www.4gamer.net/games/619/G061991/20230823075/
  language: ja
  source_type: media_interview
original_link: https://www.4gamer.net/games/619/G061991/20230823075/
hero_image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/002.webp
summary: GAME FREAK 前泽圭一在 CEDEC 2023 演讲，介绍《宝可梦 朱·紫》以“写实与风格化”为外观概念，详解宝可梦的次表面散射（SSS）阴影、太晶化材质、主角外观自定义与表情系统，以及帕底亚地区地形、水面与天空等视觉渲染手法。
entities:
  people:
  - 前泽圭一
  works:
  - 宝可梦 朱·紫
  - 宝可梦 剑·盾
  - 宝可梦传说 阿尔宙斯
workflow:
  fetch: live
  translation: deepseek-chat
  proofreading: manual-verified
  published: draft
parallel_items:
- original: 前澤圭一氏
  translation: 前泽圭一
  hidden: true
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/source-001.jpg
  alt: CEDEC 2023 讲座现场：登台演讲的 GAME FREAK CG 技术实验室总监前泽圭一
  caption: 登台演讲的前泽圭一
- original: 2023年8月23日，ゲーム開発者向けカンファレンス「CEDEC 2023」にて，ゲームフリークの前澤圭一氏による講演「【ポケットモンスター スカーレット・バイオレット】 パルデア地方を描き出す――見た目の仕組みを徹底解説！」が行われた。
  translation: 2023年8月23日，在面向游戏开发者的技术大会“CEDEC 2023”上，GAME FREAK 前泽圭一发表了题为“【宝可梦 朱·紫】描绘帕底亚地区——视觉机制全解析！”的演讲。
  note: 前泽圭一：GAME FREAK 研发部 CG 技术实验室（CG Technology Lab）总监，负责宝可梦系列图形渲染技术研发。
- original: 本講演は，「絵を見ればどのタイトルかわかる」を前提に開発しているという「ポケットモンスター」シリーズ。本公演は，「ポケットモンスター スカーレット・バイオレット」（以下，ポケモンSV）を例に，ポケモン，主人公，世界のそれぞれについて，シェーダ処理からアセット構成まで徹底的に解説するというものだ。
  translation: 《宝可梦》系列向来以“看画面就能辨出是哪部作品”为开发前提。本场演讲以《宝可梦 朱·紫》（以下简称《朱·紫》）为例，分别围绕宝可梦、主角与世界三大板块，从着色器处理到资源构成进行了全面解析。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/002.webp
  alt: 讲座幻灯片“冒险的舞台”：帕底亚地区全境地图与四幅各地风光实机截图
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/003.webp
  alt: 讲座幻灯片“所谓‘描绘’”：列举外观概念实现与玩法表现所需的渲染功能及工作流要点，附巨锻匠插图
- original: 前澤氏によると，ポケモンSVにおけるルックコンセプトは“リアルとデフォルメ”であり，背景の質感や形状はリアル方面に寄せていくのが目標だったという。しかし，ポケモンや人物キャラクターはデフォルメされているため，それらを統合したときの落としどころを探る必要があったそうだ。
  translation: 据前泽介绍，《朱·紫》的外观概念是“写实与风格化”，目标是将背景的质感与造型往更写实的方向靠拢；但由于宝可梦与人类角色仍采用风格化变形设计，因此必须不断探索两者融合后的平衡点。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/004.webp
  alt: 讲座幻灯片“外观概念”：以帕底亚野外画面说明“写实与风格化”方针及依轮廓调整质感的原则
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/005.webp
  alt: 讲座幻灯片“材质”：列举 BaseColorMap、NormalMap 等六种贴图，说明直接沿用 PBR 交付规范
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/006.webp
  alt: 讲座幻灯片“使用 G-Buffer”：说明通过 Flags 分支处理并存入模板缓冲、依据 Mesh ID 索引附加信息的 G-Buffer 分配结构
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/007.webp
  alt: 讲座幻灯片“可用光源”：列出平行光、点光源、聚光灯与 IBL，并注明本作未采用 IrradianceVolume，附萌芽鹿插图
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/008.webp
  alt: 讲座幻灯片“点光源”：以城镇夜晚灯火展示点光源的实际照明效果与范围可视化
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/009.webp
  alt: 讲座幻灯片“IBL”：说明为适应昼夜时间变化，DiffuseProbe 以灰度制作并另行叠加色调
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/010.webp
  alt: 讲座幻灯片“光照计算”：列出基本 BRDF（镜面反射 GGX、漫反射 Lambert）及半透明前向渲染方案，附吼叫尾插图
- original: 講演ではまず，マテリアルの構成やライティングなど，作品全体の基本的な表現方法が紹介されたのち，ポケモンに使用されている特殊表現について解説された。
  translation: 演讲首先介绍了材质构成与光照等作品整体的基础表现方法，随后详细解说了应用于宝可梦身上的特殊表现技术。
- original: ポケモンの主な表現としてまず挙げられたのは，SSS（Subsurface Scattering）による陰影表現だ。この表現は体の大きさや密度などに合わせて，さまざまな設定で使い分けられており，ポケモンの個性に大きな影響を与えているようだ。
  translation: 宝可梦的主要表现手法中，首先提到的是基于次表面散射（SSS）的阴影表现。团队会根据体型大小与密度等特性区分套用多种参数配置，这对塑造宝可梦的独特质感影响甚大。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/011.webp
  alt: 讲座幻灯片“SSS（近似计算）”：以飞天螳螂模型对比次表面散射开关效果，说明采用球面高斯近似计算避免 LUT 纹理开销
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/012.webp
  alt: 讲座幻灯片“SSS（体型参数）”：以吃吼霸与米立龙模型说明依据宝可梦体型大小调节次表面散射参数
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/013.webp
  alt: 讲座幻灯片“SSS（厚度与密度）”：以蜂女王与眷恋云模型说明较薄部位设为较亮数值、同为白色亦区分毛发与云朵参数
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/014.webp
  alt: 讲座幻灯片“凝胶”：以润水鸭头部为例说明仅在轮廓边缘应用 SSS 模拟外缘半透明感
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/015.webp
  alt: 讲座幻灯片“结构色”：以虫甲圣模型说明放弃物理模拟、改用基于相机与法线夹角的三色渐变方案
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/016.webp
  alt: 讲座幻灯片“粒子”：展示 4×4 共 16 帧粒子纹理序列动画与用于控制视差强度的深度纹理
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/017.webp
  alt: 讲座幻灯片“火焰（顶点动画）”：以苍炎刃鬼剪影图示置换贴图与顶点色相乘控制火焰摇曳部位的原理
- original: ほかにもジェルのような質感の出し方や，構造色の表現，パラドックスポケモンの粒子の表現などさまざまな手法が紹介されつつ，ポケモンSVの大きな特徴となっている「テラスタル」についても触れられた。
  translation: 此外，前泽还介绍了凝胶质感、结构色以及悖谬宝可梦的粒子效果等多种表现手法，并重点讲解了《朱·紫》的一大核心特色——“太晶化”。
- original: テラスタルでは，本体（ポケモン）部分については元々のモデルそのままにマテリアルを差し替え，ノーマルマップやカラーマップ，ノイズテクスチャを適用することで，宝石の質感を表現しているという。ただ，すべてを宝石化してしまうと見栄えが良くないため，テラスタル“しない”メッシュを指定できるようにもしているとのことだ。
  translation: 在太晶化表现中，宝可梦本体部分保留原有模型不变，仅替换材质并叠加法线贴图、颜色贴图与噪点纹理来呈现宝石质感。不过，全身一律宝石化有时会影响观感，因此系统也支持指定“不”进行太晶化的网格。
- original: また，テラスタル化の際にポケモンの頭上に現れるテラスタルジュエルは，表のメッシュを半透明にしつつ，裏面のメッシュを不透明にすることで，奥行きを生み，立体感を表現しているという。
  translation: 另外，太晶化时浮现在宝可梦头顶的太晶宝石，通过将表层网格设为半透明、背面网格设为不透明，成功营造出纵深感与立体感。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/018.webp
  alt: 讲座幻灯片“太晶化（本体演示）”：呈现测试场景中套用宝石材质后的太晶化路卡利欧模型
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/019.webp
  alt: 讲座幻灯片“太晶化（本体贴图）”：展示宝石切割质感法线贴图、色散颜色贴图、边缘发光法线贴图及噪点纹理
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/020.webp
  alt: 讲座幻灯片“太晶化（排除网格）”：以电肚蛙对比关闭与开启 EnableJewel 参数的效果，说明可指定不太晶化的网格
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/021.webp
  alt: 讲座幻灯片“太晶宝石”：拆解太晶宝石的不透明内层、半透明表层、球面贴图与色散渐变贴图构成
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/022.webp
  alt: 讲座幻灯片“太晶化（完成效果）”：展示本体宝石材质与头顶太晶宝石结合后的太晶化路卡利欧完整形态
- original: 続いては，主人公（人物）キャラクターに関する表現方法だ。まずは，ゲーム開始時にカスタマイズできる主人公の“メイク”をどのように表現しているのかについて。
  translation: 接下来是关于主角（人类）角色的表现手法，首先介绍游戏开局即可自定义的主角“妆容”是如何实现的。
- original: ポケモンSVでは主人公のキャラメイクで，つり目やたれ目，目の大きさなとを選べるが，これは，Mayaのラティス機能を使って作成されている。この機能を使って目尻の上げ下げや目の大小，口の大きさや唇の厚さなどの制御を可能にしたそうだ。ただ，すべてを細かくいじれるようにすると煩雑になってしまうため，それぞれの変形値の組み合わせをプリセットとして用意したとのこと。
  translation: 在《朱·紫》的主角外观自定义中，玩家可以选择上挑眼、下垂眼以及眼睛大小等选项，这些均借助 Maya 的晶格变形（Lattice）功能制作。通过该功能，团队得以控制眼角起伏、眼睛大小、嘴部宽窄与唇部厚薄等参数；但考虑到全部开放微调会过于繁琐，最终将各项变形值的组合整理为预设供玩家选用。
- original: 一方で，まゆげは基本的にテクスチャで描写しているが，先端をアルファで階層を持たせることによって，まゆげの長さにバリエーションをつけているという。
  translation: 另一方面，眉毛基本依靠纹理描绘，但通过在眉梢处赋予不同灰度的 Alpha 层级，衍生出了多种眉毛长度变化。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/023.webp
  alt: 讲座幻灯片“眼睑与嘴部自定义”：以主角面部晶格网格标注 makeup_all、makeup_eye 与 makeup_mouth 三层控制关系
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/024.webp
  alt: 讲座幻灯片“眼睑晶格变形样式”：图示 up、down、small、big、peak00 与 peak01 六种眼型晶格变形目标
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/025.webp
  alt: 讲座幻灯片“嘴部晶格变形样式”：图示 small、big、thick、thin、peak00 与 peak01 六种唇形与嘴角变形目标
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/026.webp
  alt: 讲座幻灯片“混合变形样式”：展示 Maya 晶格权重滑块与眼型预设数值对照表
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/027.webp
  alt: 讲座幻灯片“眉毛与睫毛款式变化”：以灰度 Alpha 纹理与对照表说明白、80%灰、50%灰对应的眉长与睫毛样式
- original: なお，表情は顔を五つのパーツに分けたモーフターゲットとして作成。ラインタイムではこれを最初に適応し，次に先程のラティス（メイク）の反映を行うことで，実際のキャラクターの顔形状が実現されているそうだ。
  translation: 此外，表情系统将脸部划分为五个部位制作变形目标（Morph Target）。运行时先应用表情变形，再叠加前述晶格变形（妆容自定义），最终得到角色实际的脸部造型。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/028.webp
  alt: 讲座幻灯片“表情”：将主角面部划分为眉周、右眼、左眼、嘴部与整体五个分区，说明按部位制作变形目标
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/029.webp
  alt: 讲座幻灯片“表情与妆容”：列出运行时整合部位变形目标、混合基础网格与应用晶格变形的三步顺序，附布拨插图
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/030.webp
  alt: 讲座幻灯片“眼球”：展示眼部网格结构与骨骼绑定，说明通过非均匀缩放让竖长眼型也能顺畅旋转
- original: また，肌の表現については，偽装の法線を作成し，素の法線とブレンドしている。そして，顔とカメラの角度，光の方向などさまざまなシチュエーションで，どの割合が一番見栄えが良いのかを調整したり，スペキュラ（光の反射）をなだらかに抑えたりと，さまざまな試行錯誤を繰り返し，ルックコンセプトに見合う出来に仕上げることができたという。
  translation: 关于肌肤表现，团队创建了伪装法线并与模型原始法线进行混合，进而针对脸部与相机的夹角、光照方向等各种情境反复测试最佳混合比例，同时柔化抑制镜面高光（Specular），历经多次试错才打磨出契合外观概念的成品效果。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/031.webp
  alt: 讲座幻灯片“明暗着色（法线伪装）”：以主角与润水鸭图示伪装法线 N0 = normalize(P0 - O) 及基准点 O 绑定 head joint 的原理
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/032.webp
  alt: 讲座幻灯片“明暗着色（风格调整）”：横向排列五张主角面部渲染图，展示原始法线到伪装法线不同混合参数的变化
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/033.webp
  alt: 讲座幻灯片“镜面高光调整（问题示例）”：以开发中主角手臂与肩部截图说明原始高光过于生硬、缺乏肌肤质感
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/034.webp
  alt: 讲座幻灯片“镜面高光调整（优化对比）”：以妮莫面部与肩部对比平滑校正 dot(normal, light) 前后的柔和肤质效果
- original: 最後に，パルデア地方の世界を作り上げる表現についての解説も行われた。
  translation: 最后，演讲围绕构建帕底亚地区世界的环境表现展开了介绍。
- original: まずは大地（マップ）の作り方だ。パルデア地方の大地は，Mayaのメッシュを元にHoudiniでディテールを追加し，HightMapや質感を選択したり，草花を生やすためのMaskを出力したとのこと。また，それだけでは表現しきれないので，Houdiniでプロシージャルモデリングした崖や岩などを後から配置することで，地形を整えていったそうだ。
  translation: 首先是大地（地图）的制作方法：帕底亚地区的大地以 Maya 网格为基础在 Houdini 中增添细节，并输出高度图（HeightMap）以及用于选择地表材质和生长花草的遮罩（Mask）。由于仅靠地形本身仍不足以呈现完整风貌，团队还会在后续摆放用 Houdini 程序化建模生成的悬崖与岩石来完善地貌。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/035.webp
  alt: 讲座幻灯片“大地的制作方法 1/3”：展示 Maya 基础地形网格及 Houdini 开启程序化侵蚀前后的地形细节对比
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/036.webp
  alt: 讲座幻灯片“大地的制作方法 2/3”：展示 Houdini 输出的帕底亚区域高度图与地表遮罩可视化图
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/037.webp
  alt: 讲座幻灯片“大地的制作方法 3/3”：说明用 SplatMask 选择材质、DetailMask 生长花草并在地表叠加摆放悬崖岩石
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/038.webp
  alt: 讲座幻灯片“悬崖与岩石（程序化建模）”：展示 Houdini 程序化生成的悬崖网格及同步输出的材质混合遮罩
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/039.webp
  alt: 讲座幻灯片“悬崖与岩石（遮罩重生成）”：说明在 Maya 二次加工悬崖网格后借助专用工具仅重生成遮罩的流程
- original: 続いて海，川といった水辺の表現について。こちらは頂点アニメーションの動き，フローマップによる流れ，水深に応じた透明度の変化，スクリーンスペースの屈折表現を組み合わせ，基本的な処理を行っているという。さらに，波打ち際の白波を表現するため専用モデルを用意し，陸地に近いほど大きく変化するようにすることで“波打ってる感”を強調している。
  translation: 接着是海洋与河流等水体表现。基础渲染结合了顶点动画波浪、流动贴图（Flow Map）水流、随水深变化的透明度以及屏幕空间折射效果。此外，为了表现拍岸白浪，团队特意准备了专用模型，通过让越靠近陆地的部分变化幅度越大，强化了“海浪拍岸感”。
- original: スタッフから「ここ頑張ってるのでぜひ紹介してください」と言われたそう
  translation: 据称开发成员表示“这里花了不少心思，请务必介绍一下”
  hidden: true
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/040.webp
  alt: 讲座幻灯片“海与川（水面核心技术）”：以海滩上的海地鼠画面列出 Gerstner Wave、流动贴图、水深透明与屏幕空间折射要点
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/041.webp
  alt: 讲座幻灯片“海与川（贴图细节）”：展示水面法线贴图、流动贴图方向色块及手绘 SpecularProbe 纹理
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/042.webp
  alt: 讲座幻灯片“海与川（拍岸白浪）”：展示海岸白浪实机效果、带顶点色的专用白浪网格及浪花泡沫遮罩贴图
  caption: 拍岸白浪专用模型：据称开发成员特意嘱咐“这里花了不少心思，请务必介绍一下”。
- original: そして空は，水平線にグラデーションをのせるため，Precomputed Atmospheric Scatteringなどの先行技術をベースに表現。また，雲の表現として，モデリングした雲に6方向からライトを当てた結果を2枚のテクスチャにベイクし．実際の世界の光情報をもとに描画色を計算しているとのことだ。
  translation: 天空方面，为了在水平线上叠加柔和渐变，团队以 Precomputed Atmospheric Scattering（预计算大气散射）等既有技术为基础进行渲染。云朵则先对建模云团从 6 个方向打光并将结果烘焙至两张纹理中，再结合游戏世界内的实时光照信息计算最终渲染色。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/043.webp
  alt: 讲座幻灯片“天空”：以夕阳海面与海地鼠画面说明基于预计算大气散射并叠加水平线渐变的做法
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/044.webp
  alt: 讲座幻灯片“云（Houdini 离线渲染）”：展示在 Houdini 中构建三维云团模型并离线渲染蓬松体积云的过程
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/045.webp
  alt: 讲座幻灯片“云（六方向烘焙与公告牌）”：展示从 ±XYZ 六方向打光烘焙的两张纹理及贴附公告牌后的云层分布图
- original: 屋内はシンプルにライトマップで表現
  translation: 室内场景则简洁地采用光照贴图（Lightmap）表现。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/046.webp
  alt: 讲座幻灯片“室内（昼夜光照贴图）”：以主角房间截图展示建筑物内部采用昼夜两套光照贴图的光影效果
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/047.webp
  alt: 讲座幻灯片“室内（光照贴图乘算）”：对比白天与夜晚室内光照贴图俯视展开图，说明将其乘算至基础色的渲染方式
- original: 以上が「【ポケットモンスター スカーレット・バイオレット】 パルデア地方を描き出す――見た目の仕組みを徹底解説！」の内容だ。これらのさまざまな表現方法を用いることで，ポケモンSVのパルデア地方を描き出すことができたと，前澤氏は講演を締めくくった。
  translation: 以上便是“【宝可梦 朱·紫】描绘帕底亚地区——视觉机制全解析！”的全部内容。前泽在演讲尾声总结道，正是综合运用了上述种种表现手法，才得以成功描绘出《朱·紫》的帕底亚地区。
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/048.webp
  alt: 讲座总结幻灯片“《朱·紫》的世界”：以草原、雪山、风车城镇与商店街四幅实机截图回顾帕底亚风貌
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/049.webp
  alt: 讲座总结幻灯片“基本表现”：概括写实化外观概念、PBR 材质规范及多光源 GGX+Lambert 光照架构，附故勒顿与密勒顿背景插图
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/050.webp
  alt: 讲座总结幻灯片“宝可梦的特殊表现”：以太晶化电肚蛙为背景汇总 SSS、凝胶、结构色、粒子、火焰、眼部、太晶化与污渍系统
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/051.webp
  alt: 讲座总结幻灯片“主角（及人物）的表现”：附捏脸界面与主角怀抱润水鸭截图，总结妆容、表情与脸部肌肤打磨成果
- type: image
  image: /assets/img/interviews/2023-08-25-interview-cedec-2023-paldea-rendering-pipeline-maeza/052.webp
  alt: 讲座总结幻灯片“世界的表现”：以海滩上的三只海地鼠截图收尾，概括大地、海与川、天空云朵及室内四大环境模块
era: 2019–2026 · Expansion / 极巨化与开放世界
toc: true
toc_sticky: true
---

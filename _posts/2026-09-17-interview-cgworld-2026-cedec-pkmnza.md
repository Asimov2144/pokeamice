---
layout: interview-editorial
archive_type: interview_translation
title: CGWORLD.jp 2026：GAME FREAK谈《宝可梦 LEGENDS Z-A》密阿雷市渲染技术
display_title: 密阿雷市如何被画出来
dek: GAME FREAK 在 CEDEC 2026 详解支撑《宝可梦传说 Z-A》都市空间的渲染、PokeRig 绑定与 Switch 2 适配技术。
original_title: 『Pokémon LEGENDS Z-A』は「1つの街」をどう描いた？ ミアレシティを支える描画技術～CEDEC 2026（2）
date: '2026-09-17'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 访谈
- Game Freak
- CGWORLD
- CEDEC 2026
- Pokémon LEGENDS Z-A
- 前泽圭一
- Alfredo Spadafina
- 赤木达也
- 渲染技术
- 技术专题
publication: CGWORLD.jp（2026-09-17）
source_kind: lecture_report
author: 葛西祝（CGWORLD）
interviewer: 葛西祝（CGWORLD）
interviewee: Alfredo Spadafina、前泽圭一、赤木达也
translator: PokeAmice（DeepSeek 初译）
original_lang: ja
translation_lang: zh-CN
source:
  title: 『Pokémon LEGENDS Z-A』は「1つの街」をどう描いた？ ミアレシティを支える描画技術～CEDEC 2026（2）
  url: https://cgworld.jp/article/202609-cedec-pkmnza.html
  language: ja
  source_type: media_interview
original_link: https://cgworld.jp/article/202609-cedec-pkmnza.html
hero_image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/001.webp
summary: GAME FREAK 在 CEDEC 2026 介绍《宝可梦传说 Z-A》的渲染与绑定技术：以密阿雷市为舞台，运用实例化绘制与遮挡剔除、天空水面与烘焙阴影渲染，并讲解集成绑定系统 PokeRig 及 Nintendo Switch 2 适配。
entities:
  people:
  - Alfredo Spadafina
  - 前泽圭一
  - 赤木达也
  works:
  - Pokémon LEGENDS Z-A
relations:
  related_posts:
  - /访谈翻译/翻译/访谈整理/interview-cedec-2026-za-lumiose-rendering-deck/
  - /访谈翻译/翻译/访谈整理/interview-denfami-2026-cedec-pokerig/
workflow:
  fetch: live
  translation: deepseek-chat
  proofreading: manual-verified
  published: draft
parallel_items:
- original: 2026年7月22日（水）〜24日（金）、国内最大級のゲーム開発者向けカンファレンス「CEDEC 2026」が開催された。約200ものセッションが行われた同カンファレンスから、本稿では「ミアレシティがメガシンカ!? 『Pokémon LEGENDS Z-A』の描画技術」の内容を紹介する。
  translation: 2026年7月22日（周三）至24日（周五），日本国内规模最大的游戏开发者会议“CEDEC 2026”如期举办。本文从约 200 场讲座中，介绍“密阿雷市超级进化！？《宝可梦传说 Z-A》的渲染技术”的内容。
  note: CEDEC是日本计算机娱乐协会主办的游戏开发者会议。
- type: heading
  level: 2
  original: 都市空間のための効率的な描画設計
  translation: 面向都市空间的高效渲染设计
- original: 2025年にリリースされた『Pokémon LEGENDS Z-A（以下、Z-A）』は、数ある『ポケットモンスター』シリーズの中でも、特に挑戦的な作品だ。2013年発売の『ポケットモンスター X・Y』に登場した「ミアレシティ」という1つの街を舞台とし、ゲーム全体がその中で完結するという大胆なつくりになっている。
  translation: 2025年发售的《宝可梦传说 Z-A》（以下简称《Z-A》）在《宝可梦》系列中尤为具有挑战性。本作以2013年发售的《宝可梦 X·Y》中登场的“密阿雷市”这一座城市为舞台，整部游戏都在其中完结，构思十分大胆。
- original: リアルタイム3Dで描画される大きな街を舞台としたゲームは数多い。しかし、『ポケットモンスター』シリーズがそうした方向へ舵を切ったことは、多くのゲームファンを驚かせた。
  translation: 以实时3D渲染的大城市为舞台的游戏为数众多。然而，《宝可梦》系列转向这一方向，令众多游戏粉丝感到惊讶。
- original: この挑戦を支えるため、ゲームフリークでは様々な描画技術やワークフローの工夫を行なってきた。本セッションでは、その中でも都市空間を支える描画技術について紹介された。
  translation: 为支撑这一挑战，GAME FREAK在渲染技术与工作流上做了各种努力。本演讲介绍了其中支撑都市空间的渲染技术。
- original: 本セッションには、株式会社ゲームフリーク CGテクノロジーラボより、ディレクターの前澤圭一氏、基盤技術セクション技術展開チームリーダーのスパダフィーナ・アルフレド氏、ワークフローセクション セクションディレクターの赤木達也氏が登壇。「ミアレシティ」を支える描画技術について解説した。
  translation: 本场讲座由株式会社 GAME FREAK CG 技术实验室的总监前泽圭一、基础技术部门技术推广团队负责人 Alfredo Spadafina、工作流部门总监赤木达也登台，讲解支撑“密阿雷市”的渲染技术。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/001.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示“地图特征”幻灯片，呈现密阿雷市街道与庭院的俯瞰实机截图
  caption: ▲Alfredo Spadafina（GAME FREAK CG 技术实验室 基础技术部门 技术推广团队负责人）
  caption_original: ▲スパダフィーナ・アルフレド氏（ゲームフリーク CGテクノロジーラボ 基盤技術セクション 技術展開チーム リーダー）
- original: 『Z-A』は、前作『ポケットモンスター スカーレット・バイオレット（以下、SV）』の広大な自然環境とは打って変わって、1つの都市空間を緻密につくり込む必要があった。
  translation: 《Z-A》与前作《宝可梦 朱·紫（以下简称SV）》广阔的自然环境截然不同，需要将一座都市空间细致地构建出来。
- original: 都市空間特有の3Dモデルの特徴として、スパダフィーナ氏は2点を挙げた。街灯やベンチ、煙突など、座標違いで同一オブジェクトが多数配置されるインスタンスモデルが多いこと、そしてプレイヤーが道を歩いている際には、ビルなどに遮蔽されて見えない描画物が多く存在することだ。この2つの特徴から、Instanced Drawとカリングのしくみが特に重要になったという。
  translation: Spadafina 列举了都市空间特有 3D 模型的两大特征：一是路灯、长椅、烟囱等仅坐标不同、同一对象大量配置的实例模型极多；二是玩家走在街道上时，存在大量被大楼等遮挡而不可见的渲染物。基于这两点，Instanced Draw 与剔除机制变得尤为关键。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/002.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 在“地图特征”幻灯片中以黄圈标出重复建筑实例、红圈标出遮挡区域
  pair: start
  caption: 密阿雷市地图特征：黄圈为重复实例，红圈为被遮挡区域
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/003.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示“实例化”幻灯片，结合商业街实机画面说明按模型种类大量运用 InstancedDraw
  pair: end
  caption: 按实例模型种类大量运用 InstancedDraw 的街景示意
- original: Instanced Drawは、複数の同一オブジェクトを1ドローコールで一括描画するしくみだ。『Z-A』では過去作以上に活用しているとスパダフィーナ氏は語った。同一グループのオブジェクトは一括描画の対象となり、アーティスト側でパラメータをコントロールできるようにしている。
  translation: Instanced Draw 是用单次绘制调用批量渲染多个同一对象的机制。Spadafina 表示，《Z-A》对其运用超过历代作品；同一组对象纳入批量绘制，并允许美术侧调节相关参数。
- original: カリングについては、フラスタムカリングとオクルージョンカリングの2種類を実装。フラスタムカリングはカメラの視野外にあるオブジェクトを、オクルージョンカリングはビルなどに遮蔽されて見えないオブジェクトをカリングするしくみだ。
  translation: 剔除方面实装了视锥剔除与遮挡剔除两种。视锥剔除用于剔除相机视野外的对象，遮挡剔除用于剔除被大楼等遮挡而不可见的对象。
- original: オクルージョンカリングは、ユニークモデルとインスタンスモデルでしくみが異なる。ユニークモデルはCPU側でバウンディングスフィアを用いてカリングし、インスタンスモデルはグループ単位でCPU側のカリングを行なった後、大量インスタンスのカリングをGPU側で行ない、インダイレクトドローで描画するかどうかの判断をGPUへ委ねている。
  translation: 遮挡剔除在独立模型与实例模型上的机制不同：独立模型在 CPU 侧用包围球剔除；实例模型先在 CPU 侧以组为单位剔除，再将大量实例的剔除交给 GPU 侧执行，通过间接绘制把是否绘制的判断交由 GPU 决定。
  note: 按官方 CEDEC 讲演幻灯片（第 11、17–18 页），CPU/GPU 分级剔除对应视锥剔除；遮挡剔除则对独立模型采用硬件 OcclusionQuery（AABB 测试），对实例模型采用 Hi-Z ComputeCulling（球体测试）加 IndirectDraw。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/004.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示灰阶 DepthPrePass 遮挡剔除幻灯片，讲解复用阴影贴图网格削减遮挡体面数
- original: オクルージョンカリングにはHierarchical Z Cullingを採用した。デプスプリパスでオクルーダ（ビルなど遮蔽しやすい大きなオブジェクト）の深度のみを描画し、そのMipmapをGPU側で生成してカリングを行う。
  translation: 遮挡剔除采用了 Hierarchical-Z Culling。在深度预通道（DepthPrePass）中仅绘制遮挡体（如建筑等易形成遮挡的大型物体）的深度，再于 GPU 侧生成其 Mipmap 进行剔除。
- original: ユニークモデルにはハードウェアオクルージョンクエリを採用。『Z-A』では4分の1解像度のMipmapを使用することで、十分な効果と軽量なパフォーマンスのバランスを実現した。Switch 2では非同期コンピュートへの移行により、さらに軽量化できたという。
  translation: 独立模型采用了硬件遮挡查询。《Z-A》使用四分之一分辨率的 Mipmap，在充足效果与轻量性能间取得平衡；在 Switch 2 上通过转向异步计算，进一步减轻了负载。
- original: ポイントライトについてもカリングのしくみを導入している。距離フェードにより一定距離で処理を完全にスキップさせるほか、ステンシルマスクによってポイントライトが実際に計算すべき範囲を絞る手法も採用した。壁に隠れたポイントライトが多い『Z-A』では有効な手法だったとスパダフィーナ氏は述べた。
  translation: 点光源同样引入了剔除机制。除通过距离淡出在特定距离外完全跳过处理外，还采用模板遮罩缩小点光源实际计算范围。Spadafina 表示，在墙后点光源众多的《Z-A》中，这一手法行之有效。
- type: heading
  level: 2
  original: 空・水・影で都市空間を描く描画技術
  translation: 用天空、水面与阴影描绘都市空间的渲染技术
- original: 空の表現には天球モデルを採用し、スカイシェーダで昼夜や天候の変化に対応している。雲については、仮想的な平面とカメラの交差点を計算して雲のUVとして使用し、天候に合わせてテクスチャのアルファ閾値を変えることで雲量を調整。さらにRGBノイズを加えることで、より自然な表現を実現した。
  translation: 天空表现采用天球模型，通过天空着色器应对昼夜与天气变化。云层方面，计算相机视线与虚拟平面的交点作为云纹理 UV，按天气调整纹理 Alpha 阈值以控制云量，并叠加 RGB 噪声，实现更自然的效果。
- original: 大気散乱については、スタイライズ寄りの表現を採用しているため物理ベースにはしていないが、ミー散乱のみ物理ベースで実装した。レイリー散乱とミー散乱のうち、色が単色でアーティストがコントロールしやすいミー散乱を採用することで、夕焼け表現の改善とフォグへの影響という効果を得ている。
  translation: 大气散射方面，由于本作偏向风格化表现，整体未采用基于物理的模型，仅对米氏散射进行了物理实现。在瑞利散射与米氏散射中，米氏散射色彩单一且便于美术控制，由此改善了晚霞表现并作用于雾效。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/005.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示“天空表现”幻灯片，左右对比黄昏暖色与夜晚深蓝天球着色器渲染效果
- original: 水面はフローマップによる流れの表現とスクリーンスペース屈折を採用。リアルタイム反射にはSSR（スクリーンスペースリフレクション）ではなく、レイマーチが不要なSSPR（スクリーンスペースプラナーリフレクション）を採用した。
  translation: 水面采用流向贴图表现流动，并结合屏幕空间折射。实时反射未采用 SSR（屏幕空间反射），而是采用了无需光线步进的 SSPR（屏幕空间平面反射）。
- original: SSPRはSSRより大幅に低コストで、プラナリフレクションよりも軽量だ。ただし、水面の高さが固定である必要があるという制約があり、高さの異なる川や池が存在するミアレシティでは条件を満たせなかった。そこで、水面の高さを3つのグループに分け、それぞれ異なるSSPRテクスチャを参照する実装で対応した。
  translation: SSPR 成本大幅低于 SSR，也比平面反射更轻量，但要求水面高度固定，而河流与池塘高度各异的密阿雷市无法满足这一条件。为此，团队将水面高度分为 3 组，分别引用不同的 SSPR 纹理来解决。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/006.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示“水面表现”幻灯片，对比运河水面开启 SSPR 反射前后的棱镜塔倒影变化
- original: 影の表現については、通常のカスケードシャドウマップ（CSM）では距離が伸びるほど負荷が増大するため、CSMと事前ベイクによる影を組み合わせた。数十メートル先まではCSM、それ以降はベイクした影を使用することで、遠距離まで情報量のある影を実現している。
  translation: 阴影方面，常规级联阴影贴图（CSM）随距离拉长负载会骤增，因此将 CSM 与预烘焙阴影结合：数十米内使用 CSM，更远处使用烘焙阴影，从而在远距离仍保留丰富的阴影信息。
- original: ベイク影は時間帯の変化に対応するため、4方向からベイクした結果を1枚のRGBAテクスチャに格納。ゲーム中は時間帯に合わせてRGBAをブレンドすることで、CSMと同様に動いているように見せている。
  translation: 烘焙阴影为应对时段变化，将 4 个方向的烘焙结果存入同一张 RGBA 纹理；游戏中按时间段动态混合 RGBA，使其呈现与 CSM 一致的动态变化感。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/007.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示“烘焙阴影（远景）”开启后的密阿雷市街道画面，前景为主角与菊草叶
- type: heading
  level: 2
  original: シリーズで課題となっていたリグ運用を刷新
  translation: 刷新系列中成为课题的绑定运用
- original: 最後は赤木氏がキャラクターリグについて解説した。まず、『ポケットモンスター』シリーズのリグ運用には複数の課題が存在していたという。
  translation: 最后，赤木讲解了角色绑定。他表示，《宝可梦》系列的绑定运维原本存在多项课题。
- original: 1つ目は、操作可能なポケモン数に加えてモーション数も膨大であること。2つ目は、ゲームの進化に伴って継続的な更新が発生すること。3つ目は、『SV』以前は人物リグとポケモンリグで異なるリグシステムを使用しており、スタッフの学習コストや運用コストが分散していたことだ。
  translation: 第一，不仅可操控的宝可梦数量庞大，动作数量也极为可观；第二，随着游戏演进会持续产生更新；第三，《朱·紫》之前人物绑定与宝可梦绑定使用不同系统，导致员工的学习与运维成本分散。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/008.webp
  alt: CEDEC 2026 线上直播画面：赤木达也展示“宝可梦作品制作课题”幻灯片，说明 1000 种以上宝可梦与人物体量及 PokeRig 三大支柱
  caption: ▲赤木达也（GAME FREAK CG 技术实验室 工作流部门 部门总监）
  caption_original: ▲赤木達也氏（ゲームフリーク CGテクノロジーラボ ワークフローセクション セクションディレクター）
- original: これらの課題を解決するために開発したのが、統合リギングシステム「ポケリグ」。ポケリグは、「誰もがリグをつくることができる」「効率的なデータの再利用」「人物リグとポケモンリグの統合」の3つを柱としている。
  translation: 为解决这些课题而开发的正是集成绑定系统“PokeRig”。PokeRig 以“任何人都能制作绑定”“高效的数据复用”“人物绑定与宝可梦绑定的整合”为三大支柱。
- original: リグモジュールとビルドシステムにより、機能ごとに分割したリグモジュールを設定するだけで、リグに詳しくないスタッフでもリグを構築できるしくみを実現した。
  translation: 借助绑定模块与构建系统，只需配置按功能拆分的绑定模块，即使不熟悉绑定的成员也能搭建绑定。
- original: 「リグ生成の中で処理を完成させるということで、リグ生成が終わった後に手作業での作業は基本的に行わない」（赤木氏）という原則により、手作業によるエラー防止と品質の安定化を図っている。
  translation: “所有处理都在绑定生成流程内完成，绑定生成结束后原则上不进行手工修改”（赤木），借由这一原则防止人工失误并稳定品质。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/009.webp
  alt: CEDEC 2026 线上直播画面：赤木达也展示“PokeRig：绑定模块与构建系统”幻灯片，含 Maya 界面 PokeRig Builder 与女主角 T-Pose 绑定视图
- original: モーションリターゲットについては、骨構造が異なるポケモン間でも、リターゲット元とリターゲット先のリグからリマップ処理を経てコンバートシーンを作成し、大量のモーションを効率的にリターゲットできるしくみを構築した。ポケモンは2足歩行や4足歩行などカテゴリー分けが可能で、骨構造が異なっていてもモーションの再利用が可能だ。
  translation: 动作重定向方面，即使在骨骼结构各异的宝可梦之间，也可基于重定向源与目标绑定经重映射处理创建转换场景，从而高效批量重定向动作。宝可梦可按双足、四足等分类，即便骨骼不同也能复用动作。
- original: 『Z-A』での新たな取り組みとして、人物キャラクターへのポケリグ対応を実施した。キャラクターエディット（服の着替えや顔の変更）については、複数のパーツリグを1つのリグとして組み上げる多段階のリグビルドシステムを拡張して対応している。
  translation: 作为《Z-A》的新举措，团队将 PokeRig 扩展至人物角色。针对角色编辑（换装与面部调整），则扩展多阶段绑定构建系统，将多个部件绑定组合为一套完整绑定来应对。
- original: 人物へのモーションキャプチャ対応では、人物の骨構造は基本的に共通化が可能なため、コンバートシーンを作成せずHumanIKを利用してモーションを変換する方式を採用した。人物リグとポケモンリグで共通のワークフロー・データフローにこだわった理由について、「大量のデータを扱う上で共通のものにしておいた方が運用コストが低くなる」（赤木氏）と語った。
  translation: 人物动作捕捉支持方面，由于人物骨骼结构基本可统一，团队未创建转换场景，而是利用 HumanIK 直接转换动作。谈及为何坚持人物与宝可梦绑定共用工作流与数据流，赤木表示：“处理海量数据时，保持流程统一能有效降低运维成本。”
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/010.webp
  alt: CEDEC 2026 线上直播画面：赤木达也展示“PokeRig：动作重定向”幻灯片，以快龙与喷火龙 3D 模型图示重映射与转换场景流程
- type: heading
  level: 2
  original: 限られたメンバーで進めたSwitch 2対応
  translation: 以有限成员推进的Switch 2适配
- original: 前澤氏は、『Z-A』のSwitch 2対応について、開発体制にまつわる興味深いエピソードも紹介した。というのも、開発当時はSwitch 2がまだ発売前で開示できる情報が限られており、Switch版の開発メンバー全員がSwitch 2の情報を知れる状況ではなかったからだという。
  translation: 前泽还分享了《Z-A》Switch 2 适配中与开发体制相关的趣闻。当时 Switch 2 尚未发售、可公开信息有限，并非所有 Switch 版开发成员都能知晓 Switch 2 的情况。
- original: そのため、限られたメンバーだけでSwitch版の開発と並行してSwitch 2版を開発する必要があった。情報管理と作業環境は厳密に整備され、「施錠可能な会議室を専用の作業スペースとして確保し、常駐メンバー4名と必要に応じて追加で入るメンバーで作業を進めた」（前澤氏）という。
  translation: 因此只能由有限成员在开发 Switch 版的同时并行推进 Switch 2 版。信息管理与作业环境均严格部署，前泽表示：“我们确保了一间可上锁的会议室作为专用作业空间，由 4 名常驻成员与按需加入的成员推进开发。”
- original: もちろん、こうした開発体制ならではの課題もあった。管理権限をもつメンバーの中にSwitch 2の情報を知らない人も含まれていたため、初期段階ではConfluenceなどの社内ツールを利用できないケースも発生した。
  translation: 当然，这种体制也带来了特有课题。由于拥有管理权限的成员中包含不知晓 Switch 2 信息的人员，初期出现了无法使用 Confluence 等内部工具的情况。
  note: Confluence是Atlassian公司提供的团队协作与文档共享工具。
- original: 後に管理権限の整理によって解消されたものの、そこまでには数ヵ月を要したという。「今後こういう一部の人しか知らないという情報を扱うことを想定している会社は、あらかじめ管理者の整理を行なっておくとよい」と、前澤氏は語った。
  translation: 虽然之后通过梳理管理权限得以解决，但也花费了数月时间。前泽提醒道：“今后预计会处理此类仅限部分人知晓信息的公司，最好提前把管理员权限梳理清楚。”
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/011.webp
  alt: CEDEC 2026 线上直播画面：前泽圭一展示 Switch 2“开发准备”幻灯片，介绍 4 人常驻可上锁会议室、LED 投光灯与 Slack 信息集中机制
  caption: ▲前泽圭一（GAME FREAK CG 技术实验室 总监）
  caption_original: ▲前澤圭一氏（ゲームフリーク CGテクノロジーラボ ディレクター）
- original: こうした状況を踏まえ、開発効率化のため、Switch版の環境を基にSwitch 2版を自動生成するスクリプトも作成した。
  translation: 鉴于这一状况，为提高开发效率，团队还编写了以 Switch 版环境为基础自动生成 Switch 2 版的脚本。
- original: Visual Studioのソリューションファイルの置換、Switch 2版ライブラリへの差し替え、システムで管理するテクスチャフォーマットの切り替えなどをスクリプト化。さらに、Switch 2版のデータが誤ってプッシュされないようGitの設定も行ない、Switch版をベースにSwitch 2版をデイリーで自動生成するCI環境を整備した。
  translation: 团队将 Visual Studio 解决方案文件替换、Switch 2 版库文件切换及系统管理纹理的格式转换全部脚本化，并配置 Git 规则以防误推送 Switch 2 版数据，搭建起基于 Switch 版每日自动生成 Switch 2 版的 CI 环境。
- original: テクスチャについては、マスターデータを高解像度で用意し、Switch版はダウンスケールしたものを、Switch 2版はそのままのサイズで出力する形で切り分けた。
  translation: 纹理方面，母版数据按高分辨率制作，Switch 版输出降分辨率版本，Switch 2 版按原尺寸输出，以此区分。
- original: 品質向上面では、60fps対応、DLSS、SSAOを実装した。60fps対応については、「試してみたら結構動いた」（前澤氏）とのことで、60fps化で発生したバグを都度修正していくアプローチを採用。DLSSではフェンスの線など細部の描画精度向上が確認でき、SSAOもNintendo Switch 2の処理能力の余裕を生かしたクオリティ向上に貢献したという。
  translation: 品质提升方面实现了 60fps 支持、DLSS 与 SSAO。关于 60fps，前泽称“试跑一下发现运行得挺顺”，遂采取逐一修复 60fps 化所现 Bug 的做法；DLSS 提升了栅栏线条等细节渲染精度，SSAO 也借助 Nintendo Switch 2 的算力余量助力画质提升。
- original: 本セッションでは、都市空間を描くための描画技術に加え、シリーズ全体のリグ運用、さらに発売前のSwitch 2対応まで、『Pokémon LEGENDS Z-A』を支える技術的な取り組みが幅広く紹介された。ゲームフリークが新たなゲーム体験を実現するために積み重ねてきた技術開発と、その背景にある試行錯誤が窺えるセッションだった。
  translation: 本场讲座除描绘都市空间的渲染技术外，还广泛分享了系列整体的绑定运维，乃至发售前的 Switch 2 适配等支撑《宝可梦传说 Z-A》的技术举措，让人得以一窥 GAME FREAK 为实现全新游戏体验所积累的技术研发与幕后试错。
- type: image
  image: /assets/img/interviews/2026-09-17-interview-cgworld-2026-cedec-pkmnza/012.webp
  alt: CEDEC 2026 线上直播画面：前泽圭一展示“Switch 2 版自动生成”幻灯片，列出 sln/vcxproj 字符串替换、库文件配置与 gitignore 防误推脚本要点
---

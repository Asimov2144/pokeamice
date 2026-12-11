---
layout: interview-editorial
archive_type: interview_translation
title: 电Fami Nico Gamer 2026：GAME FREAK谈《宝可梦传说 Z-A》密阿雷市渲染技术
display_title: 密阿雷市的渲染技术
dek: GAME FREAK 在 CEDEC 2026 详解《宝可梦传说 Z-A》密阿雷市渲染、PokeRig 集成绑定与 Switch 2 适配。
original_title: 「1000種類を超えるポケモン＋人間」という圧倒的物量に対応するために開発された「ポケリグ」とは？【CEDEC2026】
date: '2026-07-23'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 访谈
- Game Freak
- 电Fami Nico Gamer
- CEDEC 2026
- Pokémon LEGENDS Z-A
- 前泽圭一
- Alfredo Spadafina
- 赤木达也
- 渲染技术
- 技术专题
publication: 电Fami Nico Gamer（2026-07-23）
source_kind: lecture_report
interviewer: 電ファミ
interviewee: Alfredo Spadafina、前泽圭一、赤木达也
translator: PokeAmice（DeepSeek 初译）
original_lang: ja
translation_lang: zh-CN
source:
  title: 「1000種類を超えるポケモン＋人間」という圧倒的物量に対応するために開発された「ポケリグ」とは？【CEDEC2026】
  url: https://news.denfaminicogamer.jp/kikakuthetower/2607233k
  language: ja
  source_type: media_interview
original_link: https://news.denfaminicogamer.jp/kikakuthetower/2607233k
hero_image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/001.webp
summary: GAME FREAK 前泽圭一、Alfredo Spadafina、赤木达也在 CEDEC 2026 介绍《宝可梦传说 Z-A》的渲染与制作技术，涵盖密阿雷市实例化绘制与剔除、天空水面与远景烘焙阴影表现、集成绑定系统 PokeRig 与动作重定向，以及 Nintendo Switch 2 版的适配工作。
entities:
  people:
  - Alfredo Spadafina
  - 前泽圭一
  - 赤木达也
  works:
  - Pokémon LEGENDS Z-A
workflow:
  fetch: live
  translation: deepseek-chat
  proofreading: manual-verified
  published: draft
parallel_items:
- original: 『ポケットモンスター X・Y』（以下、 X・Y）や『Pokémon LEGENDS Z-A』（以下、Z-A）の舞台となっている「ミアレシティ」。『X・Y』最大の都市として登場したこの街は、『Z-A』でメガシンカのような変貌をとげた。
  translation: 《宝可梦 X·Y》（以下简称《X·Y》）与《宝可梦传说 Z-A》（以下简称《Z-A》）的舞台均为“密阿雷市”。这座在《X·Y》中作为最大都市登场的城市，在《Z-A》中经历了宛如超级进化般的巨变。
- original: 果たして開発チームは、前作で描かれた大自然とは異なる「建物ばかりの都市空間」を、どのように表現したのであろうか？
  translation: 那么，开发团队究竟是如何呈现与前作所描绘的大自然截然不同的“满是建筑物的都市空间”的呢？
- original: 国内最大級のゲームカンファレンス「CEDEC2026」のセッション「ミアレシティがメガシンカ!? 『Pokémon LEGENDS Z-A』の描画技術」では株式会社ゲームフリークの前澤圭一氏、スパダフィーナ・アルフレド氏、赤木達也氏の3名により『Z-A』の描画技術について語られた。
  translation: 在日本国内规模最大的游戏开发者会议“CEDEC 2026”的讲座“密阿雷市超级进化！？《宝可梦传说 Z-A》的渲染技术”中，株式会社 GAME FREAK 的前泽圭一、Alfredo Spadafina、赤木达也三人讲述了《Z-A》的渲染技术。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/001.webp
  alt: CEDEC 2026 讲座封面幻灯片：标题“密阿雷市超级进化！？《宝可梦传说 Z-A》的渲染技术”，署名 GAME FREAK 前泽圭一、Alfredo Spadafina、赤木达也
- original: 本稿ではそのレポートをお届けする。
  translation: 本文为您带来该场讲座的报道。
- type: heading
  level: 2
  original: 都市を効率的に描画する
  translation: 高效渲染城市
- original: スパダフィーナ氏は、「同じデザインの建物や物がたくさん立ち並び、さらに物陰に隠れて見えない部分も多い」ことがミアレシティの特徴であると語る。
  translation: Spadafina 表示，密阿雷市的特征在于“相同设计的建筑和物体大量林立，而且许多部分被遮挡在物体后方而看不见”。
- original: 効率的な描画には、同じ形の3Dモデルを一括で大量表示する「InstancedDraw」と画面に映らないオブジェクトの描画を省き最適化する「カリング」が重要だとした。
  translation: 他指出，高效渲染的关键在于批量显示大量相同 3D 模型的“InstancedDraw”，以及省去画面中不显示物体渲染的“剔除”。
- original: 『Z-A』は、「InstancedDraw」をもっとも活用したタイトルという。
  translation: 据介绍，《Z-A》是系列中最充分运用“InstancedDraw”的作品。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/002.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 结合密阿雷市街景幻灯片讲解按实例模型种类大量运用 InstancedDraw
- original: 本作では2種類のカリングが用いられ、視野外をカリングするフラスタムカリングの実演と、モデルにより処理方法が異なると紹介された。
  translation: 本作采用了两种剔除方式：会上演示了剔除视野外物体的视锥剔除，并介绍了按模型类型区分处理的方法。
- original: 遮蔽物をカリングするオクルージョンカリングでは、「DeapthPrePass」や「Hierarchical-Z カリング」という描画最適化技術を採用し、モデルによって異なる処理をしたという。
  translation: 在遮挡剔除中，团队采用了“DepthPrePass”与“Hierarchical-Z 剔除”等渲染优化技术，并按模型类别区别处理。
- original: また、動くキャラクターは、余裕のある描画範囲を設定したとのこと。
  translation: 此外，对于会移动的角色，还设置了留有余量的包围范围。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/003.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示灰阶 DepthPrePass 深度缓冲幻灯片，说明复用阴影贴图网格作遮挡体
- original: 『Z-A』では、ライトにもカリングを導入している。効率アップのため無駄な計算を省く仕組みを作ったと、スパダフィーナ氏は語った。
  translation: 在《Z-A》中，光源同样引入了剔除。Spadafina 表示，为提高效率，团队构建了省去多余计算的机制。
  note: Alfredo Spadafina：GAME FREAK CG 技术实验室基础技术部门技术推广团队负责人，在 CEDEC 2026 主讲《宝可梦传说 Z-A》渲染技术。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/004.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示“点光源剔除”幻灯片与黑白模板遮罩图，讲解两趟包围体绘制生成 StencilMask
- type: heading
  level: 2
  original: 都市の景観を表現するために
  translation: 为了表现城市景观
- original: 時間帯や天候で変わる空は、天球モデルと空シェーダーを使って表現したという。
  translation: 随时间段和天气变化的天空，通过天球模型与天空着色器来表现。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/005.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示昼夜棱镜塔对比幻灯片，讲解应对动态时段与天气的天空表现
- original: より自然な雲のための工夫をし、夕焼けの改善のため大気散乱の演算としてMie散乱を導入したとのこと。
  translation: 团队为让云朵更自然下了一番功夫，并为改善晚霞表现，引入了米氏散射进行大气散射运算。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/006.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示日落屋顶对比幻灯片，对比引入米氏散射前后的晚霞光晕差异
- original: フローマップテクスチャで水面を表現し、水面の反射には、負荷の大きさから、多く用いられる反射の計算ソフト、SSR（Screen Space Reflections）ではなく、SSPR（Screen Space Planar Reflections）を採用したという。
  translation: 水面使用流向贴图表现流动；水面反射则因负载较高，未采用常见的反射方案 SSR（屏幕空间反射），而是采用了 SSPR（屏幕空间平面反射）。
- original: SSPRは低負荷だが、水面の高さを固定する必要があり、テクスチャを3つに絞って実装したという。
  translation: SSPR 负载低但要求水面高度固定，团队最终将反射纹理收束为 3 张来实现。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/007.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示运河倒影对比幻灯片，演示 SSPR 开启前后棱镜塔水面反射的变化
- original: 『Z-A』では遠くの影の表現も求められた。影の演算ソフトCSMは遠くなると負荷が跳ね上がるため、遠景には「ベイク影」を用いた。
  translation: 《Z-A》同样需要呈现远处的阴影。由于阴影方案 CSM 在距离拉远时负载会骤增，远景改用了“烘焙阴影”。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/008.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示红蓝分区广场幻灯片，说明前景 CSM 阴影与远景烘焙阴影的分工
- original: 4方向の太陽の影を計算した結果をあらかじめ保存（ベイク）し、時間帯ごとに混ぜて影を表現した。夜は光源が太陽から月へ変化するため、夜用のテクスチャを別個作成したとのこと。
  translation: 团队预先烘焙 4 个方向的太阳阴影计算结果，再按时间段混合以呈现阴影变化；夜晚光源由太阳变为月亮，因此另行制作了夜间专用纹理。
- original: また、ミアレシティの半分近くを覆ってしまうプリズムタワーの影は除外したそうだ。
  translation: 此外，可能覆盖密阿雷市近半面积的棱镜塔阴影被予以排除。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/009.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示烘焙阴影流程图，说明从 Y+ 深度生成 4 方向阴影并打包进 RGBA 纹理
- original: そして、ベイク影によって発生した不自然な点は緩和措置をし、対処の難しい問題は許容したとのこと。
  translation: 对于烘焙阴影产生的不自然之处，团队采取了缓解措施，难以彻底解决的问题则酌情容忍。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/010.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示建筑外墙对比幻灯片，呈现烘焙工具端滤波缓解阴影锯齿伪影的效果
- original: 『Z-A』は街灯にもこだわり、灯りによって表現方法を変え、スポットライトが円錐モデルだと気づかせない様々な処理をしたと、スパダフィーナ氏は語った。
  translation: Spadafina 表示，《Z-A》在路灯上也颇费心思，根据灯光类型变换表现手法，并做了多种处理，让玩家察觉不到聚光灯其实是圆锥模型。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/011.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示夜间街景幻灯片，以红圈标出路灯的公告板光晕及深度与距离淡出效果
- type: heading
  level: 2
  original: キャラクターの描画と「ポケリグ」
  translation: 角色渲染与“PokeRig”
- original: 今作のキャラはディファードとフォワードを用いて時間帯ごとに表現し、メガシンカのエフェクトは、ポケモンのサイズごとに設定したとスパダフィーナ氏は語った。
  translation: Spadafina 表示，本作角色结合延迟渲染与前向渲染按时间段进行表现，超级进化特效则按宝可梦体型分组设定参数。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/012.webp
  alt: CEDEC 2026 线上直播画面：Alfredo Spadafina 展示三时段路卡利欧对比幻灯片，讲解角色前向主光与边缘光渲染机制
- original: 続いて「ポケリグ」の取り組みが紹介された。ポケモンの最大の課題は「物量」であり、この解決策が「ポケリグ」だという。
  translation: 接着介绍了“PokeRig”的相关举措。宝可梦开发最大的课题在于“体量”，而解决这一问题的方案正是“PokeRig”。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/013.webp
  alt: CEDEC 2026 线上直播画面：赤木达也展示“宝可梦作品制作课题”幻灯片，说明 1000 种以上宝可梦与人物的体量及 PokeRig 三大支柱
- original: 「ポケリグ」には、リグ（骨組み）を知らない人でも使えるシステムや、効率的にデータ再利用が可能なモーションリターゲットがあるという。
  translation: 据介绍，“PokeRig”内置即使不懂绑定（骨骼结构）也能上手的系统，以及能够高效复用数据的动作重定向功能。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/014.webp
  alt: CEDEC 2026 线上直播画面：赤木达也展示“PokeRig：动作重定向”幻灯片，以快龙与喷火龙演示重映射与转换场景流程
- original: ポケリグは段階的に導入され、本作では人物への対応が大きなポイントであり、大量のデータを扱うため、可能な限り共通フローを用いる方針を掲げたとのこと。
  translation: PokeRig 采取分阶段导入策略，本作中支持人物角色是一大重点；由于要处理海量数据，团队确立了尽可能采用共通流程的方针。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/015.webp
  alt: CEDEC 2026 线上直播画面：赤木达也展示“PokeRig 分阶段导入”幻灯片，对比《朱·紫》与《宝可梦传说 Z-A》的人物支持进展
- original: 人物の作成には服と顔それぞれのリグを統合し、モーションはポケモンのリターゲットの派生で対応したと赤木氏は語った。過去作からのリターゲットも共通フローで対応することでスムーズに処理ができたという。
  translation: 赤木表示，人物制作整合了服装与面部各自的绑定，动作则作为宝可梦重定向流程的派生来应对；旧作动作重定向同样走共通流程，得以顺畅完成。
- original: 赤木氏は、全ポケモンのポケリグ化が目標と語った。
  translation: 赤木表示，目标是将全部宝可梦纳入 PokeRig。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/016.webp
  alt: CEDEC 2026 线上直播画面：赤木达也展示“角色编辑”幻灯片，演示服装与面部部件绑定模块组装为单一绑定的构建流程
- type: heading
  level: 2
  original: Nintendo Switch2への対応
  translation: 对 Nintendo Switch 2 的支持
- original: 『Z-A』は、Nintendo Switch版とNintendo Switch2版が発売されたが、開発は新ハード発表前から進んでいた。このときの課題として、「情報開示者が限られている」「差別化」の二点を前澤氏は挙げた。
  translation: 《Z-A》推出了 Nintendo Switch 版与 Nintendo Switch 2 版，但开发在新硬件公布前就已启动。前泽列举了当时的两大课题：“知情人员有限”与“版本差异化”。
- original: 作業は施錠した会議室で進められ、情報は開示者のみのSlackに集約していたが、「こういう事態に備えた管理者の整備が大切だ」と前澤氏は知見を述べた。
  translation: 作业在可上锁的会议室中进行，信息仅汇集于知情人员专用的 Slack。前泽分享心得称：“为应对这类情况，提前梳理好管理员权限非常重要。”
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/017.webp
  alt: CEDEC 2026 线上直播画面：前泽圭一展示 Switch 2“开发准备”幻灯片，介绍 4 人常驻上锁会议室、2 台 LED 投光灯与 Slack 沟通机制
- original: 毎日進むNintendo Switch版の開発に少数で対応するための、Nintendo Switch版を自動的にNintendo Switch2版に変換する環境が紹介された。
  translation: 会上介绍了为以少数成员跟进每日推进的 Nintendo Switch 版开发，而搭建的将 Nintendo Switch 版自动转换为 Nintendo Switch 2 版的环境。
- original: 高解像度マスターデータの実装処理を変えることで、2つのバージョンを差別化し、60fpsでも大きな問題は起きなかったため、発生したバグを消す形で開発したと前澤氏は語った。
  translation: 前泽表示，团队通过调整高分辨率母版数据的输出处理来区分两个版本；60fps 运行时也未出现大问题，便采用逐一修复所遇 Bug 的方式推进开发。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-denfami-2026-cedec-pokerig/018.webp
  alt: CEDEC 2026 线上直播画面：前泽圭一展示“60 fps 支持”幻灯片，列举爬梯掉落、光标打滑、消息连响与一投耗两球等修复案例
- original: 本講演では、ミアレシティを中心に、ポケモン世界の構築方法が紹介された。
  translation: 本场讲座以密阿雷市为核心，介绍了宝可梦世界的构建方法。
- original: ミアレシティがどのようにメガシンカしたのか気になる方は、『Z-A』をプレイしてみてはいかがだろうか。
  translation: 如果你好奇密阿雷市究竟如何实现了超级进化，不妨亲自体验一下《Z-A》。
---

---
layout: interview-editorial
archive_type: interview_translation
title: CEDEC 2026：GAME FREAK 讲《Pokémon LEGENDS Z-A》密阿雷市渲染与绑定技术
display_title: 《Z-A》密阿雷市渲染技术
dek: 从《朱·紫》的广阔自然转向都市空间，GAME FREAK 详解密阿雷市高效渲染、景观表现、PokeRig 绑定与 Switch 2 适配。
original_title: ミアレシティがメガシンカ!? 『Pokémon LEGENDS Z-A』の描画技術
date: '2026-07-23'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 技术专题
- CEDEC 2026
- 讲演资料
- CEDiL
- 前泽圭一
- Alfredo Spadafina
- 赤木达也
- Game Freak
publication: CEDEC 2026 講演資料（CEDEC Digital Library）
source_kind: technical_report
article_kind: slide_deck
author: 前澤圭一、スパダフィーナアルフレド、赤木達也
interviewer: CEDEC 2026
interviewee: 前泽圭一、Alfredo Spadafina、赤木达也
organization: 株式会社ゲームフリーク
translator: PokeAmice（DeepSeek 初译）
original_lang: ja
translation_lang: zh-CN
source:
  title: ミアレシティがメガシンカ!? 『Pokémon LEGENDS Z-A』の描画技術
  url: https://cedil.cesa.or.jp/cedil_sessions/view/3366
  language: ja
  source_type: conference_slides
  file: ミアレシティがメガシンカ⁉ 『Pokémon LEGENDS Z-A』の描画技術.pdf
  access: CEDiL 免费注册后可下载
  text_is: 幻灯片文字
original_link: https://cedil.cesa.or.jp/cedil_sessions/view/3366
hero_image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-01.webp
summary: 本场讲座由 GAME FREAK 的前泽圭一、Alfredo Spadafina、赤木达也主讲，介绍《宝可梦传说 Z-A》中以密阿雷市为舞台的都市空间实现方案。内容涵盖实例化绘制与剔除等高效渲染机制、天空与水面及烘焙阴影等景观表现、角色渲染与超级进化表现、PokeRig 的模块化构建与动作重定向举措，以及 Nintendo Switch 2 Edition 的开发适配工作。
session_abstract: '『Pokémon LEGENDS Z-A』で生まれ変わった"ミアレシティ"。

  前作『スカーレット・バイオレット』の広大な自然環境から一変し、多数の建物が立ち並ぶ都市空間をどのように実装したのか。

  本セッションでは、多数の建造物などを効率的に描画する仕組みや都市環境に適したライティング表現、キャラクターのリギングについてなど、網羅的に解説します。

  Nintendo Switch 2 Edition に向けた対応についてもお話します。'
session_abstract_zh: '《宝可梦传说 Z-A》中焕然一新的“密阿雷市”。


  从前作《朱·紫》的广阔自然环境一变，本作要如何实现众多建筑林立的都市空间？


  本场讲座将全面解说高效渲染大量建筑物等对象的机制、适合都市环境的灯光表现、角色骨骼绑定等内容。


  此外也会谈及面向 Nintendo Switch 2 Edition 的适配工作。'
speakers:
- name: 前澤圭一
  org: 株式会社ゲームフリーク
  dept: CGテクノロジーラボ
  role: ディレクター
- name: スパダフィーナ アルフレド
  org: 株式会社ゲームフリーク
  dept: CGテクノロジーラボ 基盤技術セクション 技術展開チーム
  role: リーダー
- name: 赤木達也
  org: 株式会社ゲームフリーク
  dept: CGテクノロジーラボ ワークフローセクション
  role: セクションディレクター
entities:
  people:
  - 前泽圭一
  - Alfredo Spadafina
  - 赤木达也
  works:
  - Pokémon LEGENDS Z-A
  organizations:
  - 株式会社ゲームフリーク
workflow:
  fetch: cedil-pdf
  translation: deepseek-chat
  proofreading: manual-verified
  published: draft
parallel_items:
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-01.webp
  alt: CEDEC 2026 讲座封面幻灯片：标题“密阿雷市超级进化！？《宝可梦传说 Z-A》的渲染技术”，署名 GAME FREAK 前泽圭一、Alfredo Spadafina、赤木达也
- original: 'ミアレシティがメガシンカ!?


    『Pokémon LEGENDS Z-A』の描画技術

    株式会社ゲームフリーク ／ 前澤圭一 ／ スパダフィーナアルフレド ／ 赤木達也'
  translation: '密阿雷市超级进化！？


    《宝可梦传说 Z-A》的渲染技术

    株式会社 GAME FREAK ／ 前泽圭一 ／ Alfredo Spadafina ／ 赤木达也'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-02.webp
  alt: 讲座声明幻灯片：红框内列明宝可梦、Z-A、X·Y、朱·紫等简称对照，并注明画面均摄于开发机
- original: 'おことわり

    1. 本講演では、紙面の都合等により以下の省略表記を使用しています。


    2. 使用しているゲーム画面は開発機で撮影したものです。


    『ポケットモンスター』シリーズ

    →ポケモン

    『Pokémon LEGENDS Z-A』


    →Z-A ／ 『ポケットモンスターX・Y』 ／ →X・Y

    『ポケットモンスタースカーレット・バイオレット』


    →スカーレット・バイオレット'
  translation: '声明

    1. 本场讲座出于篇幅等考虑，使用以下简称。


    2. 使用的游戏画面均在开发机上拍摄。


    《宝可梦》系列

    →宝可梦

    《宝可梦传说 Z-A》

    →Z-A ／ 《宝可梦 X·Y》 ／ →X·Y

    《宝可梦 朱·紫》

    →朱·紫'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-03.webp
  alt: 《Z-A》简介幻灯片：以密阿雷市俯瞰插图为背景，说明本作从《朱·紫》广阔自然环境转向都市空间
- original: '- 『ポケットモンスター』シリーズの新たな

    挑戦作

    - 『X・Y』に登場した街のひとつ、『ミアレ

    シティ』が舞台

    - 『スカーレット・バイオレット』の広大な

    自然環境から一変し、都市空間へ

    『Z-A』について'
  translation: '- 《宝可梦》系列的全新挑战作

    - 以《X·Y》中登场的城市之一“密阿雷市”为舞台

    - 从《朱·紫》的广阔自然环境一变，转向都市空间

    关于《Z-A》'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-04.webp
  alt: 讲座目录幻灯片：分列都市空间（高效渲染机制、景观表现）、角色（渲染机制、骨骼绑定）及 Nintendo Switch 2 支持三大议题
- original: '- 都市空間について

    – 効率的に描画する仕組み ／ – 景観表現

    - キャラクターについて

    – 描画の仕組み（ちょっとだけ）


    – リグの取り組み

    - Nintendo Switch 2 対応

    本日の内容'
  translation: '- 关于都市空间

    – 高效渲染机制 ／ – 景观表现

    - 关于角色

    – 渲染机制（简要介绍）


    – 骨骼绑定的举措

    - Nintendo Switch 2 支持

    今日内容'
- type: heading
  level: 2
  original: 都市空間を効率的に描画
  translation: 高效渲染都市空间
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-06.webp
  alt: “地图特征”幻灯片（其一）：密阿雷市街道与庭院的俯瞰实机截图，展现成排重复的欧式建筑群
- original: マップの特徴 ／ [降り立ちのスクショ]
  translation: 地图特征 ／ [初抵街区截图]
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-07.webp
  alt: “地图特征”幻灯片（其二）：俯瞰截图上以黄圈标出大量同模型实例、红圈标出被建筑遮挡的区域
- original: 'マップの特徴 ／ [降り立ちのスクショ]

    - 同モデルのインスタンスが多い

    - 都市空間のため、遮蔽される描画物が多い'
  translation: '地图特征 ／ [初抵街区截图]


    - 相同模型的实例很多


    - 因属都市空间，被遮挡的渲染物体很多'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-08.webp
  alt: “地图特征”总结幻灯片：指出 InstancedDraw 与剔除机制是高效渲染的关键，右下角附爆香猴插图
- original: '- 効率的な描画を行うにはこの点が重要となる

    – InstancedDraw

    – カリングの仕組み ／ マップの特徴'
  translation: '- 要实现高效渲染，以下两点至关重要


    – InstancedDraw


    – 剔除机制 ／ 地图特征'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-09.webp
  alt: “实例化”幻灯片：密阿雷市商业街实机画面，主角站在路灯、花坛与店铺之间，左下角注明按实例模型种类大量运用 InstancedDraw
- original: 'インスタンシング

    インスタンスモデルの種類ごとに

    InstancedDrawを大活用'
  translation: '实例化

    按实例模型种类

    大量使用 InstancedDraw'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-10.webp
  alt: “剔除”概览幻灯片：划分视锥剔除（视野外）与遮挡剔除（被遮挡物）两类，右下角附月亮伊布插图
- original: '- フラスタムカリング

    – 視野外のものをカリング

    - オクルージョンカリング

    – 遮蔽されているものをカリング

    カリング'
  translation: '- 视锥剔除


    – 剔除视野外的物体


    - 遮挡剔除


    – 剔除被遮挡的物体


    剔除'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-11.webp
  alt: “视锥剔除”机制幻灯片：对比独立模型在 CPU 侧执行与实例模型分 CPU 组粒度及 GPU 实例粒度（IndirectDraw）执行的差异
- original: '- ユニークモデル

    – CPU側で行う

    - インスタンスモデル

    – CPU側でグループ粒度で行う

    – GPU側でインスタンス粒度で行う

    (IndirectDraw) ／ フラスタムカリング'
  translation: '- 独立模型


    – 在 CPU 侧执行


    - 实例模型


    – 在 CPU 侧以组粒度执行


    – 在 GPU 侧以实例粒度执行（IndirectDraw） ／ 视锥剔除'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-12.webp
  alt: “视锥剔除”实机调试俯瞰图：画面中仅保留相机视锥内的密阿雷市街区建筑，视野外区域已被剔除留白
- original: フラスタムカリング
  translation: 视锥剔除
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-13.webp
  alt: “遮挡剔除”DepthPrePass 说明幻灯片：灰阶深度缓冲画面上方列出复用阴影贴图网格作遮挡体并控制其不超出渲染网格的要点
- original: 'オクルージョンカリング

    - オクルーダーをDepthPrePassに描画

    - オクルーダーのポリゴン数削減のため

    –

    シャドウマップ用のメッシュを利用

    – ／ （アーティスト側で用意） ／ –

    描画用メッシュからはみ出ないように調整'
  translation: '遮挡剔除


    - 将遮挡体绘制到 DepthPrePass


    - 为削减遮挡体的多边形数：

    – 复用阴影贴图用网格（由美术团队准备）

    – 调整使其不超出渲染用网格'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-14.jpg
  alt: “遮挡剔除”完整灰阶深度图：清晰呈现密阿雷市建筑群在 DepthPrePass 中的前后层次与遮挡轮廓
- original: オクルージョンカリング
  translation: 遮挡剔除
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-15.webp
  alt: “遮挡剔除”Hierarchical-Z 金字塔示意图：四幅递减分辨率灰阶深度图演示层级 Z 缓冲 Mipmap 的生成流程
- original: '- Hierarchical-Z カリング用のミップマップを作成

    オクルージョンカリング'
  translation: '- 创建用于 Hierarchical-Z 剔除的 Mipmap


    遮挡剔除'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-16.webp
  alt: “遮挡剔除”渲染通道流程图：DepthPrePass 分别接入独立模型 OcclusionQuery 与实例模型 ComputeCulling，再进入 GBuffer 绘制
- original: '- パス構成

    オクルージョンカリング ／ DepthPrePass ／ OcclusionQuery ／ ComputeCulling ／ GBuffer描画等 ／ ユニークモデル ／ インスタンスモデル'
  translation: '- 通道构成


    遮挡剔除 ／ DepthPrePass ／ OcclusionQuery ／ ComputeCulling ／ GBuffer 绘制等 ／ 独立模型 ／ 实例模型'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-17.webp
  alt: 独立模型遮挡剔除管线图：从四分之一分辨率 Mip 经 AABB 测试与 OcclusionQuery 输出至 GPU Counter 驱动 DrawConditional，无需 CPU 与 GPU 同步
- original: '- ユニークモデル

    オクルージョンカリング ／ OcclusionQuery ／ AABBテスト

    DrawConditional

    GPU Counter ／ ¼ミップ

    （CPU・GPU間の同期不要）'
  translation: '- 独立模型


    遮挡剔除 ／ OcclusionQuery ／ AABB 测试


    DrawConditional


    GPU Counter ／ ¼ Mip


    （无需 CPU 与 GPU 同步）'
  note: OcclusionQuery 是 GPU 查询遮挡的机制；AABB 为轴对齐包围盒。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-18.webp
  alt: 实例模型遮挡剔除管线图：从 Hi-Z Mip 经球体测试与 ComputeCulling 输出至 IndirectDraw，并标注 Nintendo Switch 2 上采用 AsyncCompute 执行
- original: '- インスタンスモデル

    オクルージョンカリング ／ ComputeCulling ／ 球体テスト ／ IndirectDraw ／ Hi-Zミップ

    ＊Nintendo Switch 2では

    AsyncComputeで実行'
  translation: '- 实例模型

    遮挡剔除 ／ ComputeCulling ／ 球体测试 ／ IndirectDraw ／ Hi-Z Mip

    ＊在 Nintendo Switch 2 上

    使用 AsyncCompute 执行'
  note: Hi-Z 为层次 Z 缓冲；AsyncCompute 指异步计算。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-19.webp
  alt: 角色遮挡剔除调试截图：密阿雷市街道上一名 NPC 外围包覆留有动作余量的白色线框包围盒
- original: 'オクルージョンカリング

    キャラクターはアニメを考慮するため、

    余裕を持ったバウンディングを利用'
  translation: '遮挡剔除

    角色因需考虑动画，

    使用留有余量的包围体'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-20.webp
  alt: “点光源剔除”距离淡出示意图：傍晚密阿雷市运河街道与远景棱镜塔画面，沿街排列的暖色路灯随距离逐步淡出
- original: 'ポイントライトのカリング

    - ポイントライトは距離によるフェード'
  translation: '点光源剔除


    - 点光源随距离淡出'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-21.webp
  alt: “点光源剔除”模板遮罩对比图：左为红圈标出墙后光源的夜间街景，右为对应生成的黑白模板遮罩轮廓
- original: 'ポイントライトのカリング

    - Stencilマスクでポイントライトの計算範囲を絞る

    – 壁に隠れたライトに効果的'
  translation: '点光源剔除


    - 用模板遮罩（Stencil Mask）缩小点光源计算范围


    – 对隐藏在墙壁后的光源尤为有效'
  note: Stencil 遮罩即模板缓冲遮罩。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-22.webp
  alt: “点光源剔除”模板遮罩流程幻灯片：说明分两次批量绘制点光源包围体生成 StencilMask，随后启用模板测试计算光照，配黑白遮罩结果图
- original: 'ポイントライトのカリング

    - Stencilマスクでポイントライトの計算範囲を絞る

    – ポイントライトのバウンディングを一括描画（2回）


    → StencilMaskを生成

    – ステンシルテスト有効で ／ 実際にライトを計算'
  translation: '点光源剔除

    - 用模板遮罩（Stencil Mask）缩小点光源计算范围

    – 批量绘制点光源包围体（2 次）


    → 生成 StencilMask

    – 启用模板测试 ／ 实际计算光源'
- type: heading
  level: 2
  original: 都市空間の景観表現
  translation: 都市空间的景观表现
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-24.webp
  alt: “天空表现”天球模型对比图：左右并列展示天空着色器驱动下的暖色黄昏天球（左）与深蓝夜空天球（右）
- original: '空の表現

    - 天球モデルを利用

    - 空シェーダーで各種表現を実装'
  translation: '天空的表现

    - 使用天球模型

    - 通过天空着色器实现各种表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-25.webp
  alt: “天空表现”动态时段实机对比图：左侧为晴朗白昼云空下的棱镜塔，右侧为深蓝星空笼罩的夜晚棱镜塔
- original: '- 動的時間帯や天候に対応

    空の表現'
  translation: '- 支持动态时间段和天气

    天空的表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-26.webp
  alt: “天空表现”云层合成示意图：展示 RGB 云纹理乘以灰阶噪声生成自然云团的过程，右侧附相机视线投射至云平面的球面网格示意
- original: '- 雲表現

    – カメラのレイ＋雲平面の交点を計算（UV)


    – 天候に合わせて、

    雲テクスチャのアルファの閾値を変更

    – さらにノイズを加味 ／ 空の表現'
  translation: '- 云层表现

    – 计算相机视线与云平面的交点（UV）


    – 根据天气调整云纹理的 Alpha 阈值

    – 进一步叠加噪声 ／ 天空的表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-27.webp
  alt: “天空表现”米氏散射对比幻灯片：并排对比密阿雷市屋顶日落画面在“无米氏散射”（左）与“有米氏散射”（右）下的晚霞光晕差异
- original: '- Precomputed Atmospheric Scattering (Bruneton08)を参考に

    LUT参照でMie散乱を上乗せ

    - Rayleigh散乱はグラデーションで表現

    空の表現 ／ Mie散乱無し ／ Mie散乱有り'
  translation: '- 参考 Precomputed Atmospheric Scattering (Bruneton08)，通过 LUT 查表叠加米氏散射

    - 瑞利散射以渐变表现

    天空的表现 ／ 无米氏散射 ／ 有米氏散射'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-28.webp
  alt: “水面表现”实机特写截图：运河水体呈现流向贴图驱动的波纹流动与屏幕空间折射，水中可见游动的鲤鱼王
- original: '- 水面の描画

    水面の表現

    - フローマップテクスチャによる流れの表現

    - スクリーンスペース屈折'
  translation: '- 水面绘制


    水面的表现


    - 通过流向贴图表现水流


    - 屏幕空间折射'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-29.webp
  alt: “水面表现”反射对比幻灯片：左右对比运河水面开启 SSPR 前（左，无倒影）与开启后（右，清晰映出棱镜塔与沿岸建筑倒影）的差异
- original: '- 水面の反射

    – ／ SSRは負荷により断念 ／ –

    代わりにレイマーチが不要なScreen Space Planar Reflectionsを採用

    水面の表現 ／ 無し ／ 有り'
  translation: '- 水面反射


    – 因负载过高放弃 SSR

    – 改用无需光线步进的屏幕空间平面反射（Screen Space Planar Reflections）


    水面的表现 ／ 无 ／ 有'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-30.webp
  alt: “水面表现”SSPR 特性幻灯片：归纳无需光线步进、不重绘场景的低成本优势及固定水面高度限制，右下角附呱呱泡蛙插图
- original: '- SSPRの特徴

    – レイマーチを行わない（SSRより低コスト）


    – シーンをもう一度描画しない（PlanarReflectionより低コスト）


    – 制約：水面は固定の高さ（PlanarReflectionと同様）


    水面の表現'
  translation: '- SSPR 的特点

    – 不进行光线步进（成本低于 SSR）


    – 不重绘场景（成本低于 PlanarReflection）


    – 限制：水面高度须固定（与 PlanarReflection 相同）


    水面的表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-31.webp
  alt: “水面表现”SSPR 条件与课题幻灯片：说明密阿雷市河流与池塘高度各异导致难以满足固定高度限制，右下角附妙喵插图
- original: '- SSPRの条件

    – 水面が固定の高さである

    - 問題

    – ミアレシティは川や池があり、高さはバラバラ

    → 条件を満たせない ／ 水面の表現'
  translation: '- SSPR的条件

    – 水面高度固定

    - 问题

    – 密阿雷市有河流和池塘，高度各不相同

    → 无法满足条件 ／ 水面的表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-32.webp
  alt: “水面表现”三纹理分组规避方案：圆形密阿雷市俯瞰地图以红箭标出各处厘米级水面高度，示意按高度相近程度共用 3 张 SSPR 纹理
- original: '- 回避策

    - ３つのSSPRテクスチャを計算

    – ／ 主要な水面のみに適用 ／ （他はIBLのみ） ／ –

    高さが近いものは同じテクスチャ

    を参照 ／ – ／ 処理負荷が増えるが ／ SSRよりまだまだ軽い ／ 水面の表現 ／ 高さはcm単位'
  translation: '- 规避方案


    - 计算 3 张 SSPR 纹理


    – 仅应用于主要水面（其余仅用 IBL）

    – 高度相近的水面共用同一纹理

    – 虽增加处理负载，但仍比 SSR 轻得多 ／ 水面的表现 ／ 高度以 cm 为单位'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-33.webp
  alt: “水面表现”SSPR 合成管线幻灯片：左侧为黑底半分辨率 SSPR 计算结果，右侧为经水面着色器合成并用周边像素补全缺失倒影后的夜景运河
- original: '水面の表現

    SSPR計算結果（1/2解像度）


    水シェーダーで合成

    反射が取れないところは周辺ピクセルの色で補完'
  translation: '水面的表现

    SSPR 计算结果（1/2 分辨率）


    在水面着色器中合成

    无法获取反射的区域以周边像素颜色补全'
  note: SSPR 即屏幕空间平面反射（Screen Space Planar Reflection）。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-34.webp
  alt: “阴影”概览幻灯片：白昼密阿雷市广场上主角与菊草叶同框，要点说明近至中景采用 CSM、中至远景采用烘焙阴影
- original: '影

    - 中景まではCSMで表現

    - 中～遠景はベイク影で表現'
  translation: '阴影


    - 中景以内用 CSM 表现


    - 中远景用烘焙阴影表现'
  note: CSM 即级联阴影贴图（Cascaded Shadow Maps）。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-35.webp
  alt: “阴影”分区示意幻灯片：广场画面以蓝色覆层标出前景“CSM 阴影”区域，以红色覆层标出远景建筑的“烘焙阴影”区域
- original: 影 ／ CSM影 ／ ベイク影
  translation: 阴影 ／ CSM 阴影 ／ 烘焙阴影
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-36.webp
  alt: 远景烘焙阴影关闭时的街道实机截图：前景主角与菊草叶站立于广场，远处街道与楼宇立面缺乏阴影层次
  pair: start
  caption: 远景烘焙阴影：关闭（街道视角）
- original: ベイク影（遠景） ／ ベイク影無し
  translation: 烘焙阴影（远景） ／ 无烘焙阴影
  hidden: true
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-37.webp
  alt: 远景烘焙阴影开启时的街道实机截图：同一视角下远处建筑立面与路面增添清晰投射阴影，立体感明显增强
  pair: end
  caption: 远景烘焙阴影：开启（街道视角）
- original: ベイク影（遠景） ／ ベイク影有り
  translation: 烘焙阴影（远景） ／ 有烘焙阴影
  hidden: true
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-38.webp
  alt: 远景烘焙阴影关闭时的密阿雷市俯瞰全景：高空视角下广场、穹顶建筑与远景街区缺少整体建筑投影
  pair: start
  caption: 远景烘焙阴影：关闭（俯瞰视角）
- original: ベイク影（遠景） ／ ベイク影無し
  translation: 烘焙阴影（远景） ／ 无烘焙阴影
  hidden: true
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-39.webp
  alt: 远景烘焙阴影开启时的密阿雷市俯瞰全景：同一高空视角下成排楼宇在街道与广场上投下连贯长影
  pair: end
  caption: 远景烘焙阴影：开启（俯瞰视角）
- original: ベイク影（遠景） ／ ベイク影有り
  translation: 烘焙阴影（远景） ／ 有烘焙阴影
  hidden: true
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-40.webp
  alt: “烘焙阴影（远景）”技术原理幻灯片：列明复用雨水遮蔽用 Y 轴深度离线烘焙 4 个太阳方向、存入 RGBA 纹理动态混合并自 Y 轴投影的方案
- original: '- ベイク手法

    – 雨の遮蔽計算にも使われる、ミアレシティ全体のY軸デプスを用

    いて、オフラインで計算

    - ベイク影の時間帯対応

    – ４つの太陽の方向からベイクし、RGBAテクスチャに格納

    – 時間帯に合わせてRGBAを動的にブレンド

    - 結果をY軸（上）から投影

    ベイク影（遠景）'
  translation: '- 烘焙方法


    – 使用同样用于雨水遮蔽计算的密阿雷市整体 Y 轴深度，离线计算


    - 烘焙阴影的时间段适配


    – 从 4 个太阳方向烘焙并存入 RGBA 纹理


    – 按时间段动态混合 RGBA


    - 将结果自 Y 轴（上方）投影


    烘焙阴影（远景）'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-41.webp
  alt: “烘焙阴影”RGBA 通道烘焙流程图：左侧红色 Y+ 城市深度图生成 4 张圆形方向阴影图，分别写入 R、G、B、A 通道并按时间轴混合
- original: ベイク影 ／ Y+デプス ／ 影ベイク ／ 4方向ベイク結果 ／ R ／ G ／ B ／ A ／ 時間
  translation: 烘焙阴影 ／ Y+深度 ／ 阴影烘焙 ／ 4方向烘焙结果 ／ R ／ G ／ B ／ A ／ 时间
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-42.webp
  alt: “烘焙阴影”昼夜分图与棱镜塔除外说明：右侧并列展示白天用与夜晚用圆形烘焙阴影图，注明因月亮轨迹不同而分图且排除棱镜塔阴影
- original: '- ロワイヤルナイト（夜）


    – メインライト（月）の方向と軌道が

    太陽と異なる

    – 昼間とテクスチャを分けてベイク

    – ロワイヤルナイトの出入りの演出で

    切り替えが見えない

    - プリズムタワーの影は除外

    – 大きすぎるため ／ ベイク影 ／ （昼用） ／ （夜用）'
  translation: '- 登峰战之夜（夜）


    – 主光源（月亮）的方向与轨迹不同于太阳

    – 与白天的纹理分开烘焙

    – 借由登峰战之夜进出时的演出隐藏切换过程

    - 排除棱镜塔的阴影

    – 因其体量过大 ／ 烘焙阴影 ／ （白天用） ／ （夜晚用）'
  note: 登峰战之夜（Royale Night）指《宝可梦传说 Z-A》夜间在密阿雷市开启“ZA登峰战”对战特区的时段。
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-43.webp
  alt: “烘焙阴影”Y 轴投影伪影说明幻灯片：右侧建筑屋顶红圈标出垂直墙面上的锯齿状投影伪影，左下附黑白阴影像素锯齿特写
- original: '- Y軸投影によるアーティファクト

    – 建物の壁等、Y軸に平行な表面では

    アーティファクトが発生

    – 影ピクセルのエイリアシングが原因

    ベイク影'
  translation: '- Y 轴投影导致的伪影


    – 建筑墙壁等与 Y 轴平行的表面会出现伪影


    – 成因为阴影像素锯齿


    烘焙阴影'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-44.webp
  alt: “烘焙阴影”工具端滤波方案图：左侧圆形深度图以绿色检测墙壁区域作为遮罩，右侧流程图示意结合周边像素明确阴影并柔化边缘
- original: '- ベイクツール側でフィルタリングして緩和

    ベイク影 ／ デプスから壁などを検知（緑） ／ マスクとして利用 ／ フィルター処理 ／ エッジをぼかす ／ 周辺のピクセルを考慮して、

    影があるかないかはっきりさせる

    ＋'
  translation: '- 在烘焙工具侧滤波缓解


    烘焙阴影 ／ 从深度检测墙壁等（绿色） ／ 作为遮罩使用 ／ 滤波处理 ／ 柔化边缘 ／ 结合周边像素明确阴影有无 ＋'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-45.webp
  alt: “烘焙阴影”滤波前后对比图：同一建筑外墙在“改善前”（左）的锯齿阴影伪影经滤波后在“改善后”（右）变得干净平滑
- original: '- ベイクツール側でフィルタリングして緩和

    ベイク影 ／ 改善前 ／ 改善後'
  translation: '- 在烘焙工具侧滤波缓解


    烘焙阴影 ／ 改善前 ／ 改善后'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-46.webp
  alt: “烘焙阴影”Y 轴投影高度层限制示意：左侧阴影图与右侧实机画面均以红圈标出桥体阴影穿透至下方通道的现象
- original: '- Y軸投影による制限：高さレイヤーに対応できない

    –

    上にある物の影状態が下に引き継がれる

    ベイク影 ／ 橋'
  translation: '- Y 轴投影的限制：无法支持高度分层


    – 上方物体的阴影状态会被下方继承


    烘焙阴影 ／ 桥'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-47.webp
  alt: “路灯表现”夜景实机图集：左右两幅密阿雷市夜间街景展现装饰路灯照亮咖啡馆门面与对战特区入口的氛围
- original: '- 夜の絵作りに重要な街灯

    街灯の表現'
  translation: '- 对夜景营造至关重要的路灯


    路灯表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-48.webp
  alt: “路灯表现”公告板光源幻灯片：夜间街景中以红圈标出路灯灯头的发光光晕，左列公告板、深度淡出与距离淡出要点，左下附红花花叶蒂插图
- original: '- 光源部分はビルボード

    - デプスフェード

    - 距離フェード

    街灯の表現'
  translation: '- 光源部分采用公告板（Billboard）


    - 深度淡出


    - 距离淡出


    路灯表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-49.webp
  alt: “路灯表现”聚光灯体积光幻灯片：夜间街道右侧红框标出路灯下方的半透明光锥，说明以半透明圆锥模型近似体积光，左下附花叶蒂插图
- original: '- スポットライトのボリューム表現

    - 半透明の

    円錐モデルで疑似表現 ／ 街灯の表現'
  translation: '- 聚光灯的体积表现


    - 用半透明圆锥模型进行近似表现 ／ 路灯表现'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-50.webp
  alt: “路灯表现”光锥模型与着色器代码幻灯片：左侧为三维视口中的半透明圆锥光束模型，右侧列出基于法线、顶点距离与深度距离的 Alpha 淡出代码
- original: '- 法線によるαフェード

    街灯の表現

    - 頂点距離によるαフェード

    - デプス距離によるαフェード'
  translation: '- 基于法线的 Alpha 淡出


    路灯表现


    - 基于顶点距离的 Alpha 淡出


    - 基于深度距离的 Alpha 淡出'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-51.jpg
  alt: 章节过渡幻灯片“角色渲染机制（简要介绍）”：左下角配有头戴白色冬帽、身着黑色大衣的女性角色插图
- original: キャラクターの描画の仕組み ／ （ちょっとだけ）
  translation: 角色渲染机制 ／ （简要介绍）
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-52.webp
  alt: “角色渲染机制”前向渲染示意幻灯片：三幅不同时段下的路卡利欧画面并排展示主光源与边缘光通过前向计算输入至 Emission 的效果
- original: '- 背景は全ディファード

    - キャラクターは一部フォワードで計算（Emissionに入力）


    – ／ メインライト成分 ／ – ／ リムライト表現 ／ キャラクターの描画の仕組み ／ 時間帯'
  translation: '- 背景全部采用延迟渲染

    - 角色部分采用前向渲染计算（输出至 Emission）


    – 主光源成分 ／ – 边缘光表现 ／ 角色渲染机制 ／ 时间段'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-53.webp
  alt: “角色渲染机制”延迟渲染示意幻灯片：夜间广场中的路卡利欧实机截图与暗景小图，说明全局光照合成及点光源、聚光灯在延迟阶段计算
- original: 'キャラクターの描画の仕組み

    - GIの合成

    - ポイントライト・スポットライト（LambertDiffuseのみ）


    - ディファードで計算'
  translation: '角色渲染机制

    - 全局光照（GI）合成

    - 点光源与聚光灯（仅 LambertDiffuse）


    - 在延迟渲染中计算'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-54.webp
  alt: “超级进化表现”幻灯片：右侧展示周身泛起彩光波纹的超级耿鬼，左下为彩虹色图加噪声纹理示意 Triplanar 滚动叠加与体型分组参数
- original: 'メガシンカの表現

    - メガシンカ時の見た目

    –

    リムライト＋ノイズテクスチャを

    上乗せ（Triplanar) ／ – ／ スクロールアニメーション ／ –

    ポケモンのサイズグループ単位で

    パラメータを設定 ／ ＋ ／ 色 ／ 強度'
  translation: '超级进化的表现


    - 超级进化时的外观


    – 叠加边缘光与噪声纹理（Triplanar）

    – 滚动动画

    – 按宝可梦体型分组设置参数 ／ ＋ ／ 颜色 ／ 强度'
- type: heading
  level: 2
  original: リグの取り組み
  translation: 骨骼绑定的举措
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-56.webp
  alt: 绑定部分目录幻灯片：列出宝可梦作品制作课题、PokeRig 介绍、课题解决方式、《Z-A》实施内容与今后计划五项议程
- original: '目次(リグパート)


    - ポケモンタイトル制作での課題

    - ポケリグとは？


    - ポケリグによる課題解決

    - 『Z-A』で取り組んだ内容

    - 今後の予定'
  translation: '目录（绑定部分）


    - 宝可梦作品制作中的课题

    - 什么是 PokeRig？


    - 通过 PokeRig 解决课题

    - 《Z-A》中实施的内容

    - 今后的计划'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-57.webp
  alt: “宝可梦作品制作课题”总览幻灯片：标明“1000 种以上宝可梦 + 人物”的庞大体量，并映射至 PokeRig 三大支柱，左上附妙喵插图
- original: '総数1000種以上のポケモン+ 人物

    ポケモンタイトル制作での課題

    - 登場するキャラクタの数が膨大(x モーションの数)


    - 継続・進化していくシリーズタイトル(一度作ったら終わり、ではない)


    - 『スカーレット・バイオレット』以前は、人物リグとポケモンリグは異なるリグシステム

    解決のアプローチ

    これらを解決する統合リギングシステム=ポケリグを開発し解決

    誰もがリグを作る事が出来る

    関わるデザイナーが多くとも堅牢かつ安定

    リグモジュール・ビルドシステム

    効率的なデータ再利用

    リグや骨が異なっていてもモーションを再利用

    モーションリターゲット ／ リグシステムの統合 ／ 学習コスト・運用コスト低減 ／ 段階的な導入'
  translation: '总数 1000 种以上的宝可梦 + 人物

    宝可梦作品制作中的课题

    - 登场角色数量庞大（× 动作数量）


    - 持续进化的系列作品（并非做完一次就结束）


    - 在《朱·紫》之前，人物绑定与宝可梦绑定分属不同系统

    解决思路

    开发集成绑定系统“PokeRig”以解决上述课题

    任何人都能制作绑定

    即使参与美术众多也能稳健运行

    绑定模块与构建系统

    高效复用数据

    即使绑定与骨骼不同也能复用动作

    动作重定向 ／ 绑定系统整合 ／ 降低学习与运维成本 ／ 分阶段导入'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-58.webp
  alt: “PokeRig：绑定模块与构建系统”幻灯片：左侧为 Maya 界面的 PokeRig Builder 面板与 T-Pose 女主角绑定视图，右侧为绑定生成流程图
- original: 'ポケリグ：リグモジュール・ビルドシステム

    リグモジュール ／ リグ生成 ／ リグ用モデル ／ IK設定 ／ 補助骨設定 ／ リグシーン ／ 手作業による ／ エラー防止 ／ 部分更新可能 ／ 規則・最適化 ／ 自動適用

    必ずリグ生成内の処理で完成させる！'
  translation: 'PokeRig：绑定模块与构建系统


    绑定模块 ／ 绑定生成 ／ 绑定用模型 ／ IK 设置 ／ 辅助骨骼设置 ／ 绑定场景 ／ 防止手工操作出错 ／ 支持部分更新 ／ 规则与优化自动应用


    务必在绑定生成流程内完成全部处理！'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-59.webp
  alt: “PokeRig：动作重定向”幻灯片：左侧流程图演示快龙动作经重映射与转换场景迁移至喷火龙，右侧为 Maya 动作转换器中两只宝可梦的灰模视口
- original: 'ポケリグ：モーションリターゲット

    モーション ／ リマップ処理 ／ FKコントローラ ／ IKコントローラ

    - 骨名の変換

    - 抽象化

    コンバートシーン ／ リターゲット ／ 元キャラ ／ リグ ／ リグ ／ リターゲット ／ 先キャラ

    ポケモンにおけるモーションリターゲット

    - ポケモン毎に骨構造が異なる

    関係性を表すシーンが必要

    - コンバートシーンを用意する事

    で大量リターゲットに対応 ／ モーション'
  translation: 'PokeRig：动作重定向


    动作 ／ 重映射处理 ／ FK 控制器 ／ IK 控制器


    - 骨骼名称转换


    - 抽象化


    转换场景 ／ 重定向源角色 ／ 绑定 ／ 绑定 ／ 重定向目标角色


    宝可梦的动作重定向


    - 每种宝可梦的骨骼结构各异，需要描述对应关系的场景


    - 借由转换场景支持大批量重定向 ／ 动作'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-60.webp
  alt: “PokeRig 分阶段导入”对照图：对比前作《宝可梦 朱·紫》（仅部分宝可梦导入）与本作《宝可梦传说 Z-A》（扩展至部分宝可梦与人物角色）
- original: '前作：『ポケットモンスタースカーレット・バイオレット』


    ポケリグの段階的な導入

    今作：『Pokémon LEGENDS Z-A』


    人物 ／ ポケモン ／ ポケリグ ／ 一部ポケモンで初導入 ／ 一部ポケモンおよび人物で導入 ／ 人物 ／ ポケモン ／ ポケリグ ／ 段階的な導入中：リスク低減

    人物キャラクタ対応が大きなポイント'
  translation: '前作：《宝可梦 朱·紫》


    PokeRig 的分阶段导入

    本作：《宝可梦传说 Z-A》


    人物 ／ 宝可梦 ／ PokeRig ／ 部分宝可梦首次导入 ／ 部分宝可梦及人物导入 ／ 人物 ／ 宝可梦 ／ PokeRig ／ 分阶段导入中：降低风险

    支持人物角色是一大重点'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-61.webp
  alt: “《Z-A》实施内容”架构幻灯片：橙色卡片汇总 PokeRig 面向人物角色扩展的三大方向——角色编辑、人物动作捕捉与旧作动作重定向
- original: 『Z-A』で取り組んだ内容 ／ キャラクタエディット ／ 過去作からの ／ モーションリターゲット ／ 人物への ／ モーションキャプチャ ／ ポケリグを拡張し ／ 人物キャラクタに対応する
  translation: 《Z-A》中实施的内容 ／ 角色编辑 ／ 旧作动作重定向 ／ 人物动作捕捉 ／ 扩展 PokeRig 以支持人物角色
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-62.webp
  alt: “应对方针”幻灯片：两张白色要点卡片阐述“不针对宝可梦与人物分别单独适配”与“建立共通工作流与数据流”的原则
- original: '対応の方針

    - 共通のワークフロー・データフロー化

    リグの機能・仕様はなるべく統一する。


    - 個別の対応を行わない。


    ポケモンと人物のリグの対応をそれぞれ行わない。'
  translation: '应对方针

    - 建立共通工作流与数据流

    尽量统一绑定的功能与规格。


    - 不做单独适配


    不分别针对宝可梦与人物的绑定做独立处理。'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-63.webp
  alt: “角色编辑”多阶段绑定构建幻灯片：左侧 Maya 视口陈列女主角可替换发型、面容、帽饰与外套，右侧流程图示意服装与面部模块合成为单一绑定场景
- original: 'キャラクタエディット

    複数のパーツリグを合成し一つのリグとして組み上げるフロー

    服パーツリグモジュール ／ リグ生成 ／ リグ用服モデル ／ FKリグ ／ 補助骨設定 ／ 服パーツリグ ／ リグシーン ／ リグ生成 ／ 顔パーツリグモジュール ／ リグ生成 ／ リグ用顔モデル ／ FKリグ ／ Eyeリグ ／ 顔パーツリグ

    リグビルドシステムの拡張で対応'
  translation: '角色编辑


    将多个部件绑定合成为一套绑定的流程


    服装部件绑定模块 ／ 绑定生成 ／ 绑定用服装模型 ／ FK 绑定 ／ 辅助骨骼设置 ／ 服装部件绑定 ／ 绑定场景 ／ 绑定生成 ／ 面部部件绑定模块 ／ 绑定生成 ／ 绑定用面部模型 ／ FK 绑定 ／ 眼部绑定 ／ 面部部件绑定


    通过扩展绑定构建系统应对'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-64.webp
  alt: “人物动作捕捉支持”流程图幻灯片：展示 T-Pose 动捕数据在重映射处理中分支经 HumanIK 输出至控制器，人物共用骨骼因而跳过转换场景
- original: '人物へのモーションキャプチャ対応

    フローは変えずに、ポケモンの仕様の一つとして

    リマップ処理内で対応 ／ FKコントローラ ／ IKコントローラ ／ T-Pose ／ HumanIK ／ リマップ処理 ／ ポケリグ ／ リターゲット ／ 先キャラ ／ モーション ／ モーキャプモーション ／ 人物は骨構造の共通化可能 ／ コンバートシーン無し

    - リマップ処理内で分岐

    - モーキャプデータの入力時

    に切替'
  translation: '人物动作捕捉支持


    保持流程不变，作为宝可梦规格的一部分在重映射处理内应对 ／ FK 控制器 ／ IK 控制器 ／ T-Pose ／ HumanIK ／ 重映射处理 ／ PokeRig ／ 重定向目标角色 ／ 动作 ／ 动捕动作 ／ 人物可统一骨骼结构 ／ 无需转换场景


    - 在重映射处理内分支


    - 输入动捕数据时切换'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-65.webp
  alt: “旧作动作重定向支持”流程图幻灯片：展示旧作绑定与动作在重映射处理中弥补规格差异后经 HumanIK 转换为 PokeRig 控制器动作
- original: '過去作からのリターゲット対応

    フローは変えずに、ポケモンの仕様の一つとして

    リマップ処理内で対応 ／ FKコントローラ ／ IKコントローラ ／ 過去作モーション ／ 過去作リグ ／ ポケリグ ／ リターゲット ／ 先キャラ ／ モーション

    - リマップ処理内で分岐

    - 人物の仕様は、リグシステムに

    つき１つだけなので、過去作リグ

    の仕様差を補間する処理を通す ／ リマップ処理 ／ HumanIK'
  translation: '旧作动作重定向支持


    保持流程不变，作为宝可梦规格的一部分在重映射处理内应对 ／ FK 控制器 ／ IK 控制器 ／ 旧作动作 ／ 旧作绑定 ／ PokeRig ／ 重定向目标角色 ／ 动作


    - 在重映射处理内分支


    - 每套绑定系统仅有一套人物规格，因此通过专门处理弥补旧作绑定的规格差异 ／ 重映射处理 ／ HumanIK'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-66.webp
  alt: “今后计划”幻灯片：三项要点规划全宝可梦 PokeRig 化、引入中间结构提升抽象度，以及不依赖绑定结构的动作重定向
- original: '⚫全ポケモンのポケリグ化

    ⚫中間構造を挟む事で抽象度を上げる

    ⚫リグの構造に依らないモーションリターゲット

    今後の予定'
  translation: '● 全部宝可梦纳入 PokeRig


    ● 插入中间结构提升抽象度


    ● 实现不依赖绑定结构的动作重定向


    今后的计划'
- type: heading
  level: 2
  original: Nintendo Switch 2 対応
  translation: Nintendo Switch 2 支持
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-68.webp
  alt: Nintendo Switch 2 适配“课题”幻灯片：标注“保密要求”与“品质提升”双标签，概括知情人员有限与版本差异化两大课题，右下带宝可梦 30 周年水印
- original: '- 情報開示者が限られている

    – Switch 版の開発メンバー全員が情報にアクセスでき

    るわけではない

    – 一部のメンバーだけで、こっそりとSwitch 2 対応を

    行う必要がある

    - Switch 版と差別化が必要

    – より魅力的にする必要がある

    課題 ／ 機密保持 ／ 品質向上'
  translation: '- 信息知情人员有限


    – 并非所有 Switch 版开发成员都能接触相关资料


    – 需仅由部分成员私下推进 Switch 2 适配


    - 需与 Switch 版形成差异化


    – 需要使其更具吸引力


    课题 ／ 保密要求 ／ 品质提升'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-69.webp
  alt: “开发准备”幻灯片（保密要求）：记录独占可上锁会议室、4 人常驻、配设 2 台 LED 投光灯及以 Slack 集中沟通的保密措施
- original: '- 作業場所として施錠可能な会議室を占有

    – 4人が常駐

    – 明るさが足りなかったため、LED投光器を2基設置

    - 情報はSlack に集約

    – Confluence / Jira 管理者に非開示者が

    含まれていたため（後日解消） ／ 開発準備 ／ 機密保持'
  translation: '- 占用可上锁的会议室作为工作场所


    – 4 人常驻


    – 因照明不足，配置 2 台 LED 投光灯


    - 信息集中至 Slack


    – 因 Confluence / Jira 管理员中包含未获披露权限的人员（日后解决） ／ 开发准备 ／ 保密要求'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-70.webp
  alt: “Switch 2 版自动生成”幻灯片（保密要求）：列举转换脚本对 sln/vcxproj 字符串替换、配置 Switch 2 库、替换系统纹理与 gitignore 防误推要点
- original: '- Switch 版のソリューションをSwitch 2 版に

    変換するスクリプトを作成

    – sln / vcxproj を文字列置換

    – Switch 2 版のライブラリを配置

    – システム用テクスチャを変換・差し替え

    – 誤push 防止のため、gitignore 設定

    Switch 2 版の自動生成

    機密保持'
  translation: '- 编写将 Switch 版解决方案转换为 Switch 2 版的脚本


    – 对 sln / vcxproj 进行字符串替换


    – 部署 Switch 2 版库文件


    – 转换并替换系统用纹理


    – 为防误推送，配置 gitignore


    Switch 2 版的自动生成


    保密要求'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-71.webp
  alt: “源代码管理与构建”幻灯片（保密要求）：列出基于 Switch 版新建并解除 Fork 关系的验证用 GitLab 项目，以及专用 IncrediBuild 构建组
- original: '- GitLab プロジェクト（検証用）


    – Switch 版のプロジェクトを基に生成

    – 誤操作防止のため、フォーク関係を解除

    - IncrediBuild

    – 専用のBuild Group を作成

    ソース管理とビルド ／ 機密保持'
  translation: '- GitLab 项目（验证用）


    – 基于 Switch 版项目生成

    – 为防误操作，解除 Fork 关系

    - IncrediBuild

    – 创建专用 Build Group

    源代码管理与构建 ／ 保密要求'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-72.webp
  alt: “CI/CD 环境建设”幻灯片（保密要求）：说明双套 Jenkins 环境、p4 protect 隔离工作区，以及每日基于 Switch 版生成高分辨率 Switch 2 版的流水线
- original: '- Jenkins 環境を二重化

    – Switch 用/ Switch 2 用

    - P4 環境の切り分けは、p4 protect で制御

    – ワークスペースはそれぞれ保持

    - Switch 版をベースにSwitch 2 版が

    デイリー生成されるよう、環境を構築

    – テクスチャは高解像度に ／ CI/CD 環境の整備 ／ 機密保持'
  translation: '- 部署双套 Jenkins 环境


    – 分别用于 Switch 与 Switch 2


    - 通过 p4 protect 隔离 P4 环境


    – 各自保留独立工作区


    - 构建基于 Switch 版每日自动生成 Switch 2 版的环境


    – 纹理保持高分辨率 ／ CI/CD 环境建设 ／ 保密要求'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-73.webp
  alt: “纹理分辨率分支”幻灯片（品质提升）：对比母版高分辨率纹理在 Switch 版转换时降分辨率、在 Switch 2 版通过参数分支原样输出的策略
- original: '- テクスチャのマスターデータは高解像度

    – Switch 版では、コンバート時にダウンスケールして

    いる

    - Switch 2 版はそのままコンバートするよう、

    引数で分岐 ／ テクスチャ解像度の分岐 ／ 品質向上'
  translation: '- 纹理母版数据为高分辨率


    – Switch 版在转换时会降分辨率


    - Switch 2 版则通过参数分支按原分辨率直接转换 ／ 纹理分辨率分支 ／ 品质提升'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-74.webp
  alt: “60 fps 支持”幻灯片（品质提升）：列举跑通 60 fps 后逐一修复的 4 个 Bug——爬梯登顶掉落、UI 列表光标打滑、消息音效连播两次与投球一投减两颗
- original: '- 試してみたら、そこそこ動いた

    - おかしなところを直していった

    – はしごを昇ると屋根に上がろうとするところで落下す

    る

    – UIのリストでスクロール時にカーソルが滑る

    – メッセージ送り音が2連続で再生される

    – ボール投げすると、1投で2個減る

    60 fps 対応 ／ 品質向上'
  translation: '- 试跑了一下，表现还算不错


    - 逐一修复发现的异常问题


    – 爬梯子即将登上屋顶时会掉落


    – UI 列表滚动时光标打滑


    – 消息推进音效连续播放两次


    – 投掷精灵球时，投 1 次会消耗 2 个


    60 fps 支持 ／ 品质提升'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-75.webp
  alt: Nintendo Switch 版 DLSS 关闭实机截图：密阿雷市公园广场画面及右上角黄框放大特写，远处建筑栏杆与树叶边缘呈现较明显锯齿
  pair: start
  caption: DLSS 关闭（Nintendo Switch）
- original: 'DLSS OFF (Switch)


    品質向上'
  translation: 'DLSS 关闭（Switch）


    品质提升'
  hidden: true
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-76.webp
  alt: Nintendo Switch 2 版 DLSS 开启实机截图：同一公园广场视角及右上角黄框放大特写，建筑栏杆线条与植被轮廓明显更清晰锐利
  pair: end
  caption: DLSS 开启（Nintendo Switch 2）
- original: 'DLSS ON (Switch 2)


    品質向上'
  translation: 'DLSS 开启（Switch 2）


    品质提升'
  hidden: true
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-77.webp
  alt: Nintendo Switch 版 SSAO 关闭实机截图：欧式建筑拱门与庭院角落缺乏环境光遮蔽，墙角与门洞过渡显得较为平淡
  pair: start
  caption: SSAO 关闭（Nintendo Switch）
- original: 'SSAO OFF (Switch)


    品質向上'
  translation: 'SSAO 关闭（Switch）


    品质提升'
  hidden: true
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-78.webp
  alt: Nintendo Switch 2 版 SSAO 开启实机截图：同一拱门与庭院视角在开启 SSAO 后，墙角、门廊凹槽及花盆底部呈现自然柔和的接触阴影
  pair: end
  caption: SSAO 开启（Nintendo Switch 2）
- original: 'SSAO ON (Switch 2)


    品質向上'
  translation: 'SSAO 开启（Switch 2）


    品质提升'
  hidden: true
- type: heading
  level: 2
  original: まとめ
  translation: 总结
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-80.webp
  alt: 讲座“总结”幻灯片：回顾都市空间高效渲染与景观表现、角色渲染与骨骼绑定以及 Nintendo Switch 2 支持四大板块
- original: '- 都市空間について

    – 効率的に描画する仕組み ／ – 景観表現

    - キャラクターについて

    – 描画の仕組み（ちょっとだけ）


    – リグの取り組み

    - Nintendo Switch 2 対応

    まとめ'
  translation: '- 关于都市空间

    – 高效渲染机制 ／ – 景观表现

    - 关于角色

    – 渲染机制（简要介绍）


    – 骨骼绑定的举措

    - Nintendo Switch 2 支持

    总结'
- type: image
  image: /assets/img/interviews/2026-07-23-interview-cedec-2026-za-lumiose-rendering-deck/slide-81.webp
  alt: 致谢尾页幻灯片“非常感谢各位聆听！”：中央配《宝可梦传说 Z-A》昼夜斜分主视觉图（男女主角、菊草叶、暖暖猪、小锯鳄、比雕与宝石海星等），左下附版权声明
---

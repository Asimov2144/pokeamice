---
layout: interview-editorial
archive_type: interview_translation
interview_id: PKMN-0789
title: CGWORLD.jp 深度技术特写［No.1 设计与建模篇］：动画《宝可梦 地平线》飞空艇“勇祝号”3DCG制作内幕——OLM Digital 详述空气动力学架构与世界观融合
display_title: 勇祝号3DCG制作内幕：设计与建模篇
dek: OLM Digital团队详解飞空艇“勇祝号”从设计到3D建模的制作流程，以及3D布局在动画中的活用。
original_title: テレビアニメ『ポケットモンスター』主人公たちの飛行船「ブレイブアサギ号」のCGメイキングを解説！ 〜No.1／デザイン＆モデリング篇
date: '2024-03-22'
era_skin: '2024'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 3DCG
- 动画制作
- 飞空艇
- 建模
- OLM Digital
publication: CGWORLD.jp（2024-03-22）
source_kind: media_feature
interviewer: CGWORLD.jp
interviewee: OLM Digital CG制作团队
translator: PokeAmice（DeepSeek逐段对照翻译）
original_lang: ja
original_lang_name: 日本語
translation_lang: zh-CN
source:
  title: テレビアニメ『ポケットモンスター』主人公たちの飛行船「ブレイブアサギ号」のCGメイキングを解説！ 〜No.1／デザイン＆モデリング篇
  url: https://cgworld.jp/article/animecg136-pokemon01.html
  language: ja
  source_type: media_feature
original_link: https://cgworld.jp/article/animecg136-pokemon01.html
summary: 本文介绍电视动画《宝可梦》中飞空艇“勇祝号”的3DCG制作幕后，包括基于设计图制作3D资产、利用3D布局作为作画指南等流程。CGI导演川崎崇由谈及制作中的挑战与各团队协作。
entities:
  people:
  - 川崎崇由
  - 高桥峻
  - 矢伏勇贵
  - 谷﨑咲织
  - 芦田徳之
  - 髙尾克己
  - 由利聪
  works:
  - 宝可梦 地平线
workflow:
  fetch: archive-verified
  translation: deepseek-chat
  proofreading: aligned-verified
  published: imported
parallel_items:
- original: 今回は、 テレビアニメ『ポケットモンスター』 （2023～）に登場する飛行船「ブレイブアサギ号」のメイキングと、3D背景の使用に伴って必要となった3Dレイアウトの制作プロセスについて、全3回にわたり紹介していきたい。
  translation: 本次将分三回介绍电视动画《宝可梦》（2023～）中登场的飞空艇“勇祝号”的制作幕后，以及伴随3D背景使用而必要的3D布局制作流程。
  role: narration
- type: heading
  level: 2
  original: 飛行船を3DCGアセット化し、効率化を図る
  translation: 将飞空艇3DCG资产化以提高效率
- original: テレビアニメ『ポケットモンスター』は作画メインの作品だが、カメラワークなどの演出によって作画コストが高くなるショットは3DCGが活用されており、 OLM Digital が制作を担当している。今回紹介するブレイブアサギ号も バーンストーム・デザインラボ によるデザインを基にOLM Digitalが3Dアセットを作成し、ショット内で使用されている。
  translation: 电视动画《宝可梦》是以作画为主的作品，但在镜头运动等演出导致作画成本高昂的镜头中会活用3DCG，由OLM Digital负责制作。本次介绍的勇祝号也是基于Barnstorm Design Lab的设计，由OLM Digital制作3D资产并在镜头中使用。
  role: narration
- original: 「ブレイブアサギ号は、主人公であるリコたちの旅の生活空間として使われており、キャラクターが甲板を動き回ったり、飛行しているカットがあることから3Dアセットを制作することになりました。バーンストーム・デザインラボさんから上がってきたデザイン画を基に、どのようなシーンで使われるのかなどを監督陣と詰めながら、3Dモデルの制作を進めていきました。当初は遠景の飛行シーンでの使用が想定されていましたが、船上の階段や手すりなどの3次元的に複雑な形状を作画のみで描くことは困難だったため、作成された3Dアセットを利用して3Dレイアウトを作成し、作画用のガイドとしても利用しています。加えて、ブレイブアサギ号は物語が進んでいくなかで仕様変更やギミックの追加も多く、また変形のギミックも非常に複雑だったため、対応に苦心しましたが設定担当スタッフや3Dチームなどの各セクションの協力のおかげで良いものができたと思います」とCGIディレクターの川崎崇由氏は話す。
  translation: “勇祝号被用作主人公莉可等人旅途中的生活空间，由于角色会在甲板上走动，也有飞行中的镜头，因此决定制作3D资产。我们基于Barnstorm Design Lab提供的设计图，与导演团队反复推敲会在哪些场景中使用，同时推进3D模型的制作。最初设想是在远景飞行场景中使用，但船上的阶梯和扶手等三维复杂形状仅靠作画难以描绘，因此利用制作的3D资产创建3D布局，并作为作画用的参考。此外，勇祝号随着故事推进有许多规格变更和机关追加，变形机关也非常复杂，应对起来颇为费力，但在设定担当人员和3D团队等各部门的协助下，我认为做出了不错的东西。”CGI导演川崎崇由说道。
  role: answer
  speaker: 川崎崇由
- original: 取材協力_CGIディレクター・川崎崇由氏、トゥーンモデルスーパーバイザー・高橋 峻氏、リギングスーパーバイザー・矢伏勇貴氏、CGIプロダクションマネージャー・谷﨑咲織氏、CGIプロデューサー・芦田徳之氏（以上、 OLM Digital ） 3D美術・ 髙尾克己氏（ARED）
  translation: 采访协助_CGI导演·川崎崇由、卡通模型总监·高桥峻、绑定总监·矢伏勇贵、CGI制作经理·谷﨑咲织、CGI制片人·芦田徳之（以上，OLM Digital）3D美术·髙尾克己（ARED）
  role: narration
- original: モデリングやリギングには Maya を使用。また、 After Effects （以下、AE）の 内製プラグイン「OLM_UV_MAP」 （※後述） を使って作画素材を擬似的に貼り付けるなど、社内ツールを使った効率化も図られている。
  translation: 建模和绑定使用Maya。此外，还使用After Effects（以下简称AE）的内部插件“OLM_UV_MAP”（※后述）来模拟贴合作画素材等，通过公司内部工具提高效率。
  role: narration
- type: heading
  level: 2
  original: ライジングボルテッカーズの飛行船ブレイブアサギ号のデザイン
  translation: 升空伏特攻击队的飞空艇勇祝号的设计
- original: ブレイブアサギ号のデザインはバーンストーム・デザインラボの由利 聡氏が基となる設定を作成し、それを基に3D美術を担当する髙尾克己氏が実際に3Dアセットになった際の整合性やギミック、色味や質感など細かい部分の調整を施しながらモデリング用のデザイン線画を用意している。モデリング用の設定は、髙尾氏が実際に3Dモデルを作成し、ギミックが稼働する際の整合性などを確認しながら制作していったという。また、ブレイブアサギ号は美術背景に近いルックでデザインされている。
  translation: 勇祝号的设计由Barnstorm Design Lab的由利聪制作基础设定，在此基础上，负责3D美术的髙尾克己在调整3D资产化时的整合性、机关、色调和质感等细节的同时，准备了用于建模的设计线画。用于建模的设定由髙尾实际制作3D模型，并在确认机关运作时的整合性等过程中完成。此外，勇祝号被设计成接近美术背景的外观。
  role: narration
- original: 「ブレイブアサギ号は背景として描画されることも多く、アップになるときは背景に近いルック、遠景のときはメカとして見えないといけないため、同じアセットでその整合性がとれるようにテクスチャをデザインしています。カメラが寄った場合を想定して、美術背景だったらこんな感じだろうと、陰影やハイライトなども全部テクスチャに描き込んでいます。ただ、あまり描き込みすぎると引いた際に情報過多になってしまうので、寄りの場合はレタッチを前提に、あまり描き込まないようにしました」と髙尾氏。
  translation: “勇祝号经常被作为背景描绘，特写时需要接近背景的外观，远景时又必须看起来像机械，因此我们设计纹理以使同一资产能保持这种整合性。设想镜头拉近的情况，我们像美术背景那样将阴影和高光等全部绘制到纹理中。不过，绘制过多在拉远时会导致信息过载，所以特写时以修图为前提，尽量不绘制过多。”髙尾说道。
  role: answer
  speaker: 髙尾克己
- type: heading
  level: 2
  original: ブレイブアサギ号のデザインと線画
  translation: 勇祝号的设计与线画
- original: ブレイブアサギ号のデザイン画の例。
  translation: 勇祝号的设计图示例。
  role: narration
- type: heading
  level: 2
  original: 美術ボードとテクスチャの制作
  translation: 美术板与纹理的制作
- original: 髙尾氏が作成したブレイブアサギ号の美術ボードの一例。髙尾氏はブレイブアサギ号のカラーリングやデザインに関して、監督に様々な提案をしながら設定を決めていったという。なお、船体の上下で色が分かれており、下部が赤くなっているのはモンスターボールをイメージしたデザインだとのこと。また、船尾にあるウイングデッキはリコのポケモン、ニャオハのイメージを意識して緑にしたという。
  translation: 髙尾制作的勇祝号美术板示例。髙尾就勇祝号的配色和设计与导演进行了各种提案并确定设定。此外，船体上下颜色分开，下部为红色是借鉴了精灵球的形象。另外，船尾的翼甲板意识到莉可的宝可梦新叶喵的形象而采用了绿色。
  role: narration
- original: No.2 に続く。
  translation: 待续第2回。
  role: narration
- original: TEXT＿大河原浩一（ビット プランクス） EDIT＿海老原朱里 / Akari Ebihara（CGWORLD）、山田桃子 / Momoko Yamada
  translation: TEXT＿大河原浩一（Bit Planks） EDIT＿海老原朱里 / Akari Ebihara（CGWORLD）、山田桃子 / Momoko Yamada
  role: narration
---

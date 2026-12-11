---
layout: interview-editorial
archive_type: interview_translation
title: GAME FREAK 官方对谈 新人程序员篇：不是「只是实现」，而是「解决问题」（T.K. × R.H.）
display_title: 程序员说“做不到”，再好的点子也无法实现
title_ja: 新卒プログラマ対談｜採用情報
date: 2021-12-27 10:00:00 +0900
era: '2021'
categories:
- developer-interviews
- gamefreak-recruit
tags:
- Game Freak
- 招聘访谈
publication: Game Freak 採用情報
original_link: https://www.gamefreak.co.jp/recruit/crosstalk-new-programmer/
source_url: https://web.archive.org/web/20220425080732/https://www.gamefreak.co.jp/recruit/crosstalk-new-programmer/
# Original endpoint returned 404 on 2026-11-11; this saved snapshot returned 200.
preferred_source_url: https://web.archive.org/web/20220425080732/https://www.gamefreak.co.jp/recruit/crosstalk-new-programmer/
source:
  title: 新卒プログラマ対談｜採用情報
  url: https://www.gamefreak.co.jp/recruit/crosstalk-new-programmer/
  archive_url: https://web.archive.org/web/20220425080732/https://www.gamefreak.co.jp/recruit/crosstalk-new-programmer/
  language: ja
  source_type: official_interview
author: Game Freak 官方
interviewee: T.K.（新卒程序员对谈）、R.H.
original_lang: ja
translation_lang: zh-CN
translator: PokeAmice（DeepSeek 初译）
summary: T.K.（新卒程序员对谈）在《宝可梦 剑·盾》中负责“宝可梦露营”小游戏开发，并在《宝可梦传说 阿尔宙斯》中担任玩家动作实装主负责人；R.H. 隶属研发部，主要负责渲染相关工具开发与功能完善。两人探讨了团队工具环境、跨岗位协作及从零挑战动作要素的经历，并强调程序员应持续钻研、不轻易说“做不到”。
dek: 专才与通才并存：支撑高效协作的工具环境，与绝不轻易说“做不到”的程序员信念。
hero_image: /assets/img/interviews/gamefreak-crosstalk-new-programmer/mv.webp
workflow:
  proofreading: manual-verified
entities:
  people:
  - T.K.（新卒程序员对谈）
  - R.H.
  works:
  - 宝可梦 剑·盾
  - 宝可梦传说 阿尔宙斯
  organizations:
  - 株式会社ゲームフリーク
recruit:
  page: crosstalk-new-programmer
  version: '2022-04-25'
  capture: '20220425080732'
  date_basis: 招聘首页 2021-12-13 的快照还没有、2022-03-11 的已有，与策划对谈（首见 2022-01-25）同批；2025-03 起首页已不再列出
parallel_items:
- type: image
  src: /assets/img/interviews/gamefreak-crosstalk-new-programmer/mv.webp
  alt: R.H.（左，戴黑框眼镜、穿深色格纹开衫配白衬衫）与 T.K.（新卒程序员对谈）（右，穿白色圆领长袖卫衣）并排坐在木质阶梯长椅上微笑合影
- type: profile
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  role_ja: 2018年新卒入社
  original: 『ポケットモンスター ソード・シールド』で「ポケモンキャンプ」のミニゲーム開発を担当。『Pokémon LEGENDS アルセウス』ではプレイヤー挙動実装の主担当となる。
  role: answer
  translation: 在《宝可梦 剑·盾》中负责“宝可梦露营”小游戏开发；在《宝可梦传说 阿尔宙斯》中担任玩家动作实装主负责人。
  role_zh: 2018年应届入职
  avatar: /assets/img/interviews/gamefreak-crosstalk-new-programmer/member-tk.jpg
- type: profile
  speaker: R.H.
  speaker_orig: R.H.
  role_ja: 2019年新卒入社
  original: 専門学校卒業後、ゲームフリークへ入社。研究開発部に所属し、『Pokémon LEGENDS アルセウス』では主に描画周りのツール開発と機能整備を担当。
  role: answer
  translation: 专门学校毕业后入职 GAME FREAK，隶属研发部。在《宝可梦传说 阿尔宙斯》中主要负责渲染相关工具开发与功能完善。
  role_zh: 2019年应届入职
  avatar: /assets/img/interviews/gamefreak-crosstalk-new-programmer/member-rh.webp
- type: heading
  level: 3
  original: スペシャリストもいる。ジェネラリストもいる。そんなチーム力を最大化するツール環境とは。
  translation: 既有专才，也有通才。能够最大化团队合力的工具环境究竟如何？
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: 私がゲームフリークに入社したのは、技術的な視点で『ポケットモンスター』シリーズがどのように作られているのか興味があったからです。2-3年スパンで新作が発売され、世界中で評価され続けている。その技術や、開発方法を吸収したいと思いました。
  role: answer
  translation: 我当初加入 GAME FREAK，是出于对《宝可梦》系列在技术层面如何打造出来的浓厚兴趣。每隔两三年便推出新作，且持续享誉全球——我很想汲取其中的技术与开发方法。
- type: text
  speaker: R.H.
  speaker_orig: R.H.
  original: 私はインターンに参加した際、ちょっとした提案にプログラマやプランナーの皆さんが、ものすごい量のアイデアや意見を返してくれたことが印象に残り、成長できそうな環境だと思って入社しました。研究開発部は専門分野の技術に尖った先輩が多くて、まるで研究者みたいな人もいる。最新の技術をフォローし続けているので、常に学びがありますね。
  role: answer
  translation: 我参加实习时随口提了个小建议，各位程序员和策划竟反馈给我海量的点子与意见，这让我印象深刻，觉得这里是非常有利于成长的环境，于是决定入职。研发部里在各自专业领域功底极深的前辈比比皆是，甚至有人简直像研究者一样。他们一直在紧跟最新技术，每天都能学到新东西。
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: 研究開発部と比べると、タイトル開発側のプログラマはジェネラリストと言えるかもしれません。何かに特化しているというより、幅広く知識を備えてゲームを面白くするためには何でもやる人が多い。仕様策定に関わったり、企画書を書くプログラマもいますし、プロジェクトマネジメントまでやっている人もたくさんいます。
  role: answer
  translation: 与研发部相比，负责具体作品开发的程序员或许更偏向通才。与其说专精某一细分方向，不如说大家知识面很广，只要能让游戏更有趣什么都愿意做。有参与规格制定的，有亲自写企划书的，还有不少人兼顾项目管理。
- type: text
  speaker: R.H.
  speaker_orig: R.H.
  original: 社内のコミュニケーションもとても活発ですよね。プランナーからの相談をタイトル側のプログラマを通して受けたり、デザイナーとツールについての話をしたり。一人で黙々と作業するのは最終段階だけで、実はチームプレーが多い仕事だと思います。
  role: answer
  translation: 社内沟通也非常活跃。比如经由项目组程序员转达策划的需求咨询，或是与设计师讨论工具的使用细节。一个人埋头写代码其实只占最后阶段，本质上这是一份高度依赖团队协作的工作。
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: 1人で作っていると何が正解なのか分からなくなることも多いので、やっぱり相談は大切ですよね。プロジェクト開始時にはキックオフMTGをしますし、動き出してからもプランナーやデザイナーと話し合って、仕様を調整していきます。ツールでいうと、会議はGoogleカレンダーで設定してGoogle Meetで。議事録や仕様書はConfluenceに集約して残しています。細かい相談事は、Slackもしくは口頭で随時やり取りしています。
  role: answer
  translation: 一个人闷头做时，常常容易迷失方向、拿不准什么才是正解，所以沟通商议十分重要。项目启动时会开启动会，推进过程中也会不断与策划、设计师讨论并调整规格。工具方面，会议用 Google 日历排期并在 Google Meet 上进行，会议纪要与规格书统一沉淀在 Confluence 里；日常细碎的沟通则通过 Slack 或口头随时交流。
- type: text
  speaker: R.H.
  speaker_orig: R.H.
  original: 進捗管理にはJiraを使っています。研究開発部では毎月のようにリリースがあるので、スケジュール管理がとても重要です。私たちがまずツールの機能を作らないことには、ゲーム作りが始まらないというケースも多いので。自分の工数を正確に見積もれないと、他の人の業務に影響を与えてしまいます。常に仕事の優先度を考えて、調整するクセがつきましたね。
  role: answer
  translation: 进度管理使用 Jira。研发部几乎每个月都有版本发布，因此日程管理至关重要。很多时候，我们不先把工具功能做出来，游戏制作就无从起步。如果自己工时估算不准，就会牵连他人工作，所以我养成了时刻权衡优先级并动态调整的习惯。
- type: image
  src: /assets/img/interviews/gamefreak-crosstalk-new-programmer/img-01.webp
  alt: R.H.（左，戴眼镜、穿深色格纹开衫）与 T.K.（新卒程序员对谈）（右，穿白色卫衣）面对面坐在办公桌两侧，桌上放着笔记本电脑，两人微笑交谈
- type: heading
  level: 3
  original: ゼロからの挑戦の連続。アクション要素を取り入れた『Pokémon LEGENDS アルセウス』。
  translation: 从零开始的连番挑战：融入动作要素的《宝可梦传说 阿尔宙斯》。
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: 『Pokémon LEGENDS アルセウス』は、これまでゲームフリークが培ってきた経験をそのまま転用することができず、ゼロから積み上げるような新しい挑戦の連続でした。フィールドの規模も大きくなったし、オブジェクトも増えた。物理挙動やAIを安定して処理するためにHavokを導入したのですが、使いこなしていくために研究開発部と協力して調査していきました。
  role: answer
  translation: 《宝可梦传说 阿尔宙斯》无法直接套用 GAME FREAK 以往积累的经验，而是如从零搭积木般接连面对全新挑战。原野规模大幅扩大，场景物件也成倍增加。为了稳定处理物理模拟与 AI，我们引入了 Havok，并与研发部通力合作展开调研以将其用透。
  note: Havok 是用于物理模拟与 AI 的中间件。
- type: text
  speaker: R.H.
  speaker_orig: R.H.
  original: 私は初期のワークフロー構築の段階から関わり、エフェクト作成ツールを作ったり、SDKの研究をして使いやすいように工夫したりしていました。ツールを実装し終わった後もプログラマやデザイナーからの要望に合わせて改修やサポートを続けて、リリースまでずっと伴走し続けたという感じです。継続的に使って見つかる改善点や不具合も多いので、随時フィードバックをもらえるのは開発者としても嬉しいですね。
  role: answer
  translation: 我从初期搭建工作流阶段便深度参与，负责制作特效工具，并钻研 SDK 设法让它更加趁手。工具实装完毕后，我也持续响应程序员与设计师的需求，一路迭代维护、提供支持，可以说是全程陪跑直至发售。很多改进点与缺陷只有在持续使用中才会浮现，能随时收到一线反馈，作为开发者也十分开心。
- type: image
  src: /assets/img/interviews/gamefreak-crosstalk-new-programmer/img-02-01.webp
  alt: R.H.（中，戴黑框眼镜、穿深色格纹开衫）坐在笔记本电脑前微笑发言，屏幕显示3D荒野场景画面，前景右侧为 T.K.（新卒程序员对谈）侧影
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: 私からR.H.さんに機能に関する要望を出したこともありましたね。システムのことだからと研究開発部に任せっきりにするのではなく、最後まで一緒に作り上げていったのが『Pokémon LEGENDS アルセウス』ならではの経験でした。大変なことが多かったですが、同時にこれまでにない大きなやりがいもありました。
  role: answer
  translation: 我也曾向 R.H. 提过不少功能需求。不是因为归属系统层就全权甩给研发部，而是携手并肩一路做到最后，这正是《宝可梦传说 阿尔宙斯》独有的经历。虽然一路波折重重，但也带来了以往未曾体验过的巨大成就感。
- type: text
  speaker: R.H.
  speaker_orig: R.H.
  original: T.K.さんはプレイヤー挙動のメイン担当だったから色々な苦労があったと思います。私は断片的にツールや機能を開発しているのでゲームの全体像は見ていなくて、最後に出来上がったゲーム内の派手なエフェクトを、「これ、根幹は自分がやったんだよな〜」と密かに嬉しく思いながら見ていました。
  role: answer
  translation: T.K. 是玩家动作的主负责人，肯定吃了不少苦。我因为主要分模块开发工具与功能，平时看不到游戏全貌，直到最后看见成品里华丽的特效，才会暗自窃喜地心想：“这背后的底层根基可是我做的呀。”
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: 最初期はHavokの物理を全く制御できず、キャラクターを坂に立たせたいのにどこまでも滑って飛んで行ってしまいました。そこから始まったことを考えると、本当に感動しますね。開発途中ではカクカクした動きに心配になったこともありましたが、最終的には処理負荷を抑えてきれいなビジュアルとアクションになりました。ブラッシュアップできる間にできることは全部やろう！と、後悔がないレベルに到達できました。ユーザーの方々に楽しんでもらえるクオリティになったと思います。
  role: answer
  translation: 最早期我们完全驾驭不了 Havok 的物理演算，明明想让角色稳稳站在斜坡上，结果却一路打滑飞了出去。回想当初是从那种状况起步的，真是感慨万千。开发途中我也一度担心过动作卡顿生硬，但最终在控制性能开销的同时，呈现出了精美的画面与流畅动作。抱着“在能打磨的期限内把能做的全做完！”的决心，我们做到了问心无愧的水准，相信成品的品质能让玩家乐在其中。
- type: image
  src: /assets/img/interviews/gamefreak-crosstalk-new-programmer/img-02-02.webp
  alt: T.K.（新卒程序员对谈）（右，穿白色卫衣）在银色笔记本电脑后微笑讲述开发经历，前景左侧为 R.H. 侧影
- type: heading
  level: 3
  original: 「ただ実装する」のではなく「課題を解決する」。そのために、業界最先端を目指し、学び続ける。
  translation: 不是“照单实装”，而是“解决问题”。为此，瞄准业界前沿持续学习。
- type: text
  speaker: R.H.
  speaker_orig: R.H.
  original: プログラマとして大切にしているのは、ただ要望のまま実装しないということです。例えば、グラフィックデザイナーから「こんな機能がほしい」という相談が来たとします。その場合、どういう経緯でそれが必要になったのかを深く掘り下げるようにしています。そうすると、当初の要望とは全く違う解決策を提案できることがよくあるんです。「実装する」というより、「課題を根っこから解決する」という意識が大事ですね。
  role: answer
  translation: 作为程序员，我很看重的一点是不盲目照单实装。比如图形设计师来咨询说“想要这样一个功能”，我会深入追问背后的缘由：究竟是出于什么情况才需要它？追根溯源之后，往往能提出与最初需求截然不同的解决思路。与其说是“实现功能”，不如说怀有“从根源解决问题”的意识更为重要。
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: 対話を何回も繰り返しながら作っていく感じですよね。開発初期にプランナーとプログラマとグラフィックデザイナーが集まって、実装キックオフMTGを開きます。プランナーの仕様書と企画意図を元に各職種の観点から、「それを実現したいなら、こういう実装にした方がいい」とアイデアを出して、実現するためにはどうすれば良いのか分担を決めていきます。仕様書も、内容によってはプログラマやグラフィックデザイナーが書く場合もあります。本当に職種の垣根なく相談ができる、フラットな環境です。
  role: answer
  translation: 确实就是在反复对话中打磨出来的。开发初期，策划、程序员和图形设计师会聚在一起召开实装启动会，以策划的规格书与企划意图为基础，从各自专业视角出谋划策，比如“如果想实现这个效果，采用这种实装方式更好”，再商定各自的分工。视内容而定，规格书有时也会由程序员或图形设计师执笔。这真的是一个打破职种壁垒、可以坦诚商讨的扁平环境。
- type: text
  speaker: R.H.
  speaker_orig: R.H.
  original: これからは、プロジェクトの中で何かやりたいことが出てきた時に、真っ先に相談してもらえるプログラマになりたい。そのために最新の技術を追い続け、勉強し続けたいですね。困った時に研究開発部の先輩たちに相談すると、必ず何か解決案をくれるんです。いろいろなバックグラウンドを持つ優秀な先輩に囲まれて、すごく恵まれた環境だと思います。いつ先輩たちの領域まで到達できるか分かりませんが、自分も頼られる存在を目指し続けたいですね。
  role: answer
  translation: 今后，我想成为项目里只要冒出新想法、大家第一时间就会找来商量的程序员。为此，我要不断紧跟前沿技术、持续学习。每当遇到难题向研发部的前辈请教时，他们总能给出破解方案。身处来自各行各业的优秀前辈之中，我觉得自己十分幸运。虽不知何时才能企及前辈们的高度，但我会一直朝着成为值得信赖之人的目标努力。
- type: text
  speaker: T.K.（新卒程序员对谈）
  speaker_orig: T.K.
  original: やっぱり勉強熱心であることがプログラマの条件ですよね。今まで自分が身につけていない技術でも恐れず、学べる人がいい。私自身、「ゲームフリークの技術を業界の最先端と言われるレベルまで押し上げたい」という気持ちはすごく強いですね。ゲーム作りって、プログラマが「無理」と言ってしまうとどんな素晴らしいアイデアも無理になってしまうんです。だからこそ簡単に諦めずに、何とかできる方法を粘り強く考えて、勉強して。絶対に「無理」と言わないプログラマを目指したいですし、そういう人に入社してもらいたいですね。
  role: answer
  translation: 勤奋好学果然是程序员的必备素质，面对从未接触过的技术也不怯场、勇于钻研的人最为合适。我自己也怀着强烈的抱负：“想把 GAME FREAK 的技术水平推升至公认业界最前沿的高度。”在游戏开发中，只要程序员说一句“做不到”，再绝妙的创意也会胎死腹中。正因如此，绝不能轻言放弃，而要锲而不舍地思考变通之法、不断学习。我立志成为绝不说“做不到”的程序员，也期待这样的伙伴加入我们。
- type: image
  src: /assets/img/interviews/gamefreak-crosstalk-new-programmer/img-03.webp
  alt: R.H.（左，戴眼镜、穿深色格纹开衫）与 T.K.（新卒程序员对谈）（右，穿白色卫衣）坐在木质阶梯长椅上相视开怀大笑
era_skin: '2019'
---

---
layout: interview-editorial
archive_type: interview_translation
title: CGWORLD.jp 2023：Creatures 谈《宝可梦 朱·紫》动画制作
display_title: 《宝可梦 朱·紫》动作制作幕后（Part 1）
dek: Creatures 的动画师与建模师讲述《宝可梦 朱·紫》中宝可梦动作与表情的制作流程，涵盖生态取材、风格动作与表情预设工具。
original_title: 『ポケットモンスター スカーレット・バイオレット』メイキング［PART1］扱う動きの幅が広い上に、いろいろなアイデアが求められる
date: '2023-04-19'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 访谈
- Game Freak
- CGWORLD
- 宝可梦 朱·紫
- Creatures
- 动作设计
- 技术专题
hero_image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/004.webp
publication: CGWORLD.jp（2023-04-19）
source_kind: media_interview
author: 若杉（CGWORLD）
interviewer: 若杉（CGWORLD）
interviewee: 小野寺瞬、深谷卓、米谷由贵
translator: PokeAmice（DeepSeek 初译）
original_lang: ja
translation_lang: zh-CN
source:
  title: 『ポケットモンスター スカーレット・バイオレット』メイキング［PART1］扱う動きの幅が広い上に、いろいろなアイデアが求められる
  url: https://cgworld.jp/article/202304-pokemon1.html
  language: ja
  source_type: media_interview
original_link: https://cgworld.jp/article/202304-pokemon1.html
summary: Creatures 的深谷卓、米谷由贵、小野寺瞬接受采访，介绍《宝可梦 朱·紫》中宝可梦 3D 资产与动作的制作流程，包括依据生态设计动作、收集参考、关节与表情规格变更，以及自制工具的使用。
entities:
  people:
  - 小野寺瞬
  - 深谷卓
  - 米谷由贵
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
- original: 『ポケットモンスター スカーレット』、『ポケットモンスター バイオレット』（以下、『ポケモン S・V』）は『ポケットモンスター』シリーズの完全新作で、シリーズ初のオープンワールドを採用しています。『ポケモン S・V』の舞台であるパルデア地方に生息するたくさんのポケモンに生命を吹き込んだクリーチャーズのアニメーターの仕事を、全3回にわたって若杉編集長が深掘りします。
  translation: 《宝可梦 朱》《宝可梦 紫》（以下简称《宝可梦 朱·紫》）是《宝可梦》系列的完全新作，也是系列首次采用开放世界形式。由若杉主编执访，本系列将分三期深入探讨为帕底亚地区众多宝可梦注入生命的Creatures动画师的工作。
  note: Creatures是一家参与宝可梦系列3D模型与动画制作等工作的公司。
- original: ※本記事は月刊『CGWORLD + digital video』vol.296（2023年4月号）掲載の「とことん深掘り！ゲームのアニメーション PART02 ポケットモンスター スカーレット・バイオレット」を再編集したものです。
  translation: '※本文重新编辑自月刊《CGWORLD + digital video》vol.296（2023年4月号）刊载的特辑《彻底深挖！游戏的动画 PART02 宝可梦 朱·紫》。'
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/001.webp
  alt: CGWORLD 远程办公创作者订阅优惠广告横幅
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/002.webp
  alt: 《宝可梦 朱》《宝可梦 紫》任天堂 Switch 日版实体包装盒封面（故勒顿与密勒顿）
  caption: 《宝可梦 朱》《宝可梦 紫》日版实体包装盒封面
- original: 『ポケットモンスター スカーレット』
  translation: 《宝可梦 朱》
  hidden: true
- original: 『ポケットモンスター バイオレット』
  translation: 《宝可梦 紫》
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/003.png
  alt: Creatures 公司蓝色英文徽标
  caption: Creatures（www.creatures.co.jp）
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/004.webp
  alt: 从左至右：Creatures 美术团队副经理米谷由贵（怀抱新叶喵玩偶）、美术团队经理小野寺瞬（怀抱润水鸭玩偶）、美术团队经理深谷卓（怀抱呆火鳄玩偶）
  caption: 从左至右：米谷由贵（美术团队副经理）、小野寺瞬（美术团队经理）、深谷卓（美术团队经理）
- type: heading
  level: 2
  original: 各ポケモンの生態や気性を基に、モーションを掘り下げて考える
  translation: 基于各宝可梦的生态与性情深入构思动作
- original: 若杉 遼（以下、若杉）：まずは『ポケモン S・V』での皆さんの役割を教えてください。
  role: question
  speaker: CGWORLD
  translation: 若杉辽（以下简称若杉）：首先请介绍一下各位在《宝可梦 朱·紫》中的职责。
- original: 卓さん（以下、深谷）：『ポケモン S・V』では、（株）ポケモンさんがプロデュースとブランドマネジメント、ゲームフリークさんがポケモン3Dアセットの仕様設計を含めたゲーム開発全般、当社が多くのポケモンの3Dアセット制作を担当しています。
  role: answer
  speaker: 深谷卓
  translation: 深谷卓（以下简称深谷）：在《宝可梦 朱·紫》中，株式会社宝可梦负责制作统筹与品牌管理，GAME FREAK负责含宝可梦3D资产规格设计在内的游戏开发整体，我们公司则承担大量宝可梦的3D资产制作。
- original: 米谷由貴さん（以下、米谷）：私も深谷に準ずるかたちで、モーション班のマネジメントやディレクションを担当しました。
  role: answer
  speaker: 米谷由贵
  translation: 米谷由贵（以下简称米谷）：我也与深谷类似，负责动作组的管理与指导工作。
- original: 瞬さん（以下、小野寺）：私はモデリングのリードとして参加しました。本作の開発ではモデラーとアニメーターの連携が不可欠だったので、私もインタビューに同席させていただきます。
  role: answer
  speaker: 小野寺瞬
  translation: 小野寺瞬（以下简称小野寺）：我作为建模负责人参与项目。本作开发中建模师与动画师的协作密不可分，因此我也一同出席本次采访。
- original: 皆さんのキャリアも教えてください。
  role: question
  speaker: CGWORLD
  translation: 也请介绍一下各位的职业经历。
- original: 今年で14年目で、その大半をゲーム業界で過ごしてきました。当社に入って最初に携わったのが『ポケットモンスター ソード・シールド』（2019、以下『ポケモン ソード・シールド』）で、それ以降、ずっと『ポケットモンスター』シリーズを手がけています。
  role: answer
  speaker: 深谷卓
  translation: 今年是我工作的第14年，其中大部分时间都在游戏行业度过。进入公司后，我最初参与的项目是《宝可梦 剑·盾》（2019，以下简称《宝可梦 剑·盾》），此后一直负责《宝可梦》系列。
- original: 私はCG映像の仕事から始めて、2017年に当社に入りました。通算のキャリアは11年ほど、ゲーム業界では6年目です
  role: answer
  speaker: 米谷由贵
  translation: 我是从CG影像相关工作起步的，2017年进入公司。累计职业生涯约11年，在游戏行业是第6年。
- original: 私も米谷と同様で、2018年に当社に入るまではCG映像制作に携わっていました。通算のキャリアは12年ほど、ゲーム業界では5年目です。
  role: answer
  speaker: 小野寺瞬
  translation: 我和米谷一样，在2018年进入公司之前一直从事CG影像制作。累计职业生涯约12年，在游戏行业是第5年。
- original: 『ポケモン S・V』の3Dアセット制作は、何から始まるのでしょうか？
  role: question
  speaker: CGWORLD
  translation: 《宝可梦 朱·紫》的3D资产制作是从什么环节开始的呢？
- original: 『ポケモン S・V』には400種類以上のポケモンが登場し、この中の約120種類が新しく登場したポケモンでした。それらに関しては、ゲームフリークさんが設定資料やモーションの指示書などをつくります。そこには三面図、待機や攻撃時のポーズ集、表情設定などが含まれていて、それを基に当社のモデル班が3Dモデルをつくります。次に（株）ポケモンさんやゲームフリークさんによるモデル監修があり、OKが出たら社内のアートディレクター、モデリングとモーションのリード、担当アニメーターなどが一堂に会するミーティングを実施します。
  role: answer
  speaker: 小野寺瞬
  translation: "《宝可梦 朱·紫》中登场了400种以上的宝可梦，其中约120种是新登场的宝可梦。关于这些宝可梦，GAME FREAK会制作设定资料和动作指示书等。其中包含三面图、待机与攻击时的姿势集、表情设定等，我们公司的模型组会以此为基础制作3D模型。接着由（株）宝可梦公司和GAME FREAK进行模型监修，通过后，会召开由公司内部的美术总监、建模与动作负责人、担当动画师等齐聚一堂的会议。"
- original: 社内ではこれを「キャラ打ち」と呼んでおり、ポケモンの設定や動きの方向性を確認します。例えば、そのポケモンの種としての個性だったり、関節の可動範囲だったりをすり合わせていきます。基本的にはゲームフリークさんの設定資料などに準拠しますが、そこに書かれているのは攻撃モーションが中心で、喜怒哀楽の感情表現は当社にお任せいただく部分が多いです。なお、ジョイント設定とスキニングまではモデラーが担当し、コントローラはリガーが設定します。
  role: answer
  speaker: 深谷卓
  translation: 公司内部称之为“角色碰头会”，用来确认宝可梦的设定和动作方向。例如，会就那只宝可梦作为物种的个性、关节的可动范围等进行磨合。基本上会遵循GAME FREAK的设定资料等，但其中写的以攻击动作为主，喜怒哀乐的情感表现大多交给我们公司负责。另外，关节设定和蒙皮由建模师负责，控制器由绑定师设置。
- original: アニメーターの意見を受けて、ジョイントを調整したりもするのでしょうか？
  role: question
  speaker: CGWORLD
  translation: 也会根据动画师的意见来调整关节吗？
- original: はい。モーション班と相談して、彼らが動かしたいところにはジョイントを入れた上でリガーにわたします。実際にモーションを付けた後で、「ここも揺れてほしいから、ジョイントを追加してください」といった要望をもらうこともあります。動きを付けることで、初めて見えてくる課題も多々あるので、モデラーとアニメーターのやり取りの頻度は高いです。
  role: answer
  speaker: 小野寺瞬
  translation: 是的。我们会和动作组商量，在他们想要活动的地方加入关节后再交给绑定师。实际加上动作之后，有时也会收到“这里也希望它晃动，请追加关节”之类的需求。加上动作后，往往会出现许多初次显现的问题，所以建模师和动画师之间的沟通频率很高。
- original: 設定資料や指示書の中で、アニメーターにとって重要な情報は何でしょうか？
  role: question
  speaker: CGWORLD
  translation: 在设定资料和指示书中，对动画师来说重要的信息是什么？
- original: 生態ですね。どんな環境で、どうやって生きているのか。群れで行動するのか、仲間思いなのか、気性は荒いのか、荒いけど戦闘時には冷静になるのか。優しい気性のポケモンだって、バトルでは攻撃をしなければいけません。このポケモンの場合は、相手が痛くないように攻撃するんじゃないか、といったことまで掘り下げて考えます。
  role: answer
  speaker: 深谷卓
  translation: 是生态。在什么样的环境下、如何生存。是成群行动，还是重视伙伴，性格是粗暴，还是虽然粗暴但战斗时会冷静下来。即使是性格温柔的宝可梦，在战斗中也必须攻击。对于这只宝可梦，我们会深入思考它是不是会为了不让对方疼痛而攻击，等等。
- original: すごく面白いけど、そのリクエストに応じるのは難しそうです（笑）
  role: question
  speaker: CGWORLD
  translation: 虽然非常有趣，但要满足这些要求似乎很难（笑）。
- original: そうですね（笑）。生態やポーズ集などを基に担当アニメーターがリファレンスを集めたり、皆でアイデアを出しあったりしながら動きのイメージを固めます。キャラ打ちが終わったら、モーション用の仮モデルを使い、Maya上でいくつかのテイストモーションを制作します。それの監修が通ったら、残りのモーションを仕上げていきます。
  role: answer
  speaker: 米谷由贵
  translation: 是啊（笑）。负责动画师会根据生态与姿势集等收集参考资料，大家一起出主意来明确动作印象。角色碰头会结束后，我们会用动作用的临时模型在Maya上制作几段风格动作，通过监修后再完成其余动作。
- original: モーション用の仮モデルは、形状とジョイントは完成していますが、テクスチャやシェーダは未完成の状態です。
  role: answer
  speaker: 小野寺瞬
  translation: 动作用的临时模型已完成造型与关节设置，但贴图和着色器尚未完工。
- original: モデルが完成したら、仮モデルと差し替えてモーションをブラッシュアップします。モーションを実機に組み込むためには、ツール上でアニメーションステートの設定をする必要があって、これもアニメーターが担当します。
  role: answer
  speaker: 深谷卓
  translation: 模型完成后，会替换临时模型并进一步打磨动作。要将动作整合到实机中，需要在工具上设置动画状态，这项工作也由动画师负责。
- original: そのツールは内製ですか？
  role: question
  speaker: CGWORLD
  translation: 那款工具是自制的吗？
- original: ゲームフリークさんが開発したツールです。アニメーションステートの設定時には、ゲームフリークさんが用意してくれたテンプレートを基に、各アニメーターが遷移先を設定していきます。ひと通り終わったら納品となりますが、それで完了というわけではなく、遷移を確認しながらのモーションの微調整はマスターアップ直前まで続きます。
  role: answer
  speaker: 深谷卓
  translation: 是GAME FREAK开发的工具。设置动画状态时，各位动画师会依据GAME FREAK提供的模板设定状态切换目标。全部完成后便进入交付，但并非就此结束，边检查过渡效果边微调动作的工作会一直持续到母盘定版（Master Up）前夕。
- original: クワッスの設定資料
  translation: 润水鸭的设定资料
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/005.webp
  alt: 润水鸭 2D 角色设定资料：展示正面、侧面、背面三视图、脚蹼特写及头顶羽毛未抹发胶时的形态
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/006.webp
  alt: 润水鸭 8 种面部表情设定图：依次包含基本、半眯眼、闭眼、生气、悲伤、微笑、受击与惊讶表情
  caption: 润水鸭的设定资料（形态与表情设定）：团队依据此类设定资料制作风格动作。
- original: クワッスのテイストモーション
  translation: 润水鸭的风格动作
- original: クワッスの待機のテイストモーション
  translation: 润水鸭的待机风格动作
- original: クワッスの感情表現のテイストモーション
  translation: 润水鸭的情感表现风格动作
- original: クワッスの攻撃のテイストモーション
  translation: 润水鸭的攻击风格动作
- original: クワッスの場合は、どのモーションでも頭のぷるぷる感を大事にしている。「新しく登場するポケモンの場合はテイストモーションでキャラ性が定まるので、時間をかけてチェックします。これまでのタイトルにも登場しているポケモンの場合は、そのポケモンらしいポージングにすることや、キャラ性をぶれさせないことを重視しています」（米谷氏）
  translation: 制作润水鸭时，无论哪种动作都注重表现头部的Q弹质感。“新登场的宝可梦会通过风格动作确立角色气质，因此我们会花时间仔细审核；而对以往作品登场过的宝可梦，则更看重摆出符合其特点的姿势，确保角色形象不走样。”（米谷）
- type: heading
  level: 2
  original: 生き物はもちろん、無生物のリファレンスも集める
  translation: 不仅收集生物参考，也收集非生物参考
- original: 角度によっては魅力的に見せるのが難しいポケモンも多い気がします。例えばクワッスの場合、「頭のトンガリは常にこの角度を維持」といった指定はありましたか？
  role: question
  speaker: CGWORLD
  translation: 感觉有很多宝可梦从某些角度很难展现魅力。比如润水鸭，有没有“头部尖角必须始终保持这一角度”之类的要求？
- original: 角度指定はなかったのですが、クワッスの頭はぷるぷるした質感なんです。そこはどのモーションでも維持してほしいという依頼があって、調整が難しかったです。
  role: answer
  speaker: 米谷由贵
  translation: 角度倒没有硬性指定，但润水鸭的头部带有Q弹质感，对方要求在所有动作中都保留这种效果，调整起来颇具难度。
- original: 設定資料には「このディテールは常に見えてほしい」といったリクエストも書かれているので、モデリングの段階で見映えを維持できる形状にしたり、調整用のジョイントを入れたりしています。
  role: answer
  speaker: 小野寺瞬
  translation: 设定资料里也会写明“希望这个细节始终可见”等需求，因此我们在建模阶段就会调整造型以维持观感，或加入用于微调的关节。
- original: キャラ打ち段階で集めるリファレンスにはどんなものがありましたか？
  role: question
  speaker: CGWORLD
  translation: 角色碰头会阶段通常会收集哪些参考资料？
- original: 実在する生き物がモチーフになっているポケモンは、その生き物の生態を映した動画を集めます。例えば犬がモチーフになっているポケモンだったら、そのポケモンのイメージに近い犬種の動画を探すんです。柴犬は喜んでいるときに尻尾をブンブン振りますが、ゴールデンレトリバーは振り方が穏やかですよね。どちらがイメージに近いかという点まで掘り下げて検討します。
  role: answer
  speaker: 米谷由贵
  translation: 以真实生物为原型的宝可梦，我们会收集记录该生物生态的视频。例如以狗为原型时，就会寻找与宝可梦形象相近的犬种视频。柴犬高兴时会飞快猛摇尾巴，金毛寻回犬则摇得比较舒缓，我们会深入讨论哪一种更贴近角色形象。
- original: 同様にカエルがモチーフになっていたら「どのカエルだろう？」という深さまで考えて、動きのエッセンスを取り入れます。
  role: answer
  speaker: 深谷卓
  translation: 同理，如果以青蛙为原型，我们也会深究“究竟是哪一种青蛙”，再提炼其动作精髓。
- original: 単体の生き物ではなく、複数の生き物や無生物がモチーフに含まれているポケモンが多いので、どこにどの要素を入れるかも検討します。例えばパピモッチは、犬とパンがモチーフになっています。体表は、もちもちしっとりなパン生地のイメージですが、小型犬の動きや仕草も大事にしています。
  role: answer
  speaker: 米谷由贵
  translation: 很多宝可梦并非单一生物，而是融合了多种生物或非生物原型，所以还要斟酌把各要素融入哪些部位。比如狗仔包融合了狗与面包两种原型：体表呈现软糯湿润的面团质感，同时也注重小型犬的动作与神态。
- original: 難しい！（笑）
  role: question
  speaker: CGWORLD
  translation: 真难啊！（笑）
- original: パピモッチの眠りモーション
  translation: 狗仔包的睡眠动作
- original: 「パン生地を観察して、要所要所でパンのもちもち感を混ぜていきました。CG映像の仕事でも、ゲームの仕事でも、観察する姿勢がすごく大事だなと思います」（米谷氏）
  translation: “我们观察了面包面团，在关键细节中融入面团的软糯弹性。无论是CG影像还是游戏开发，善于观察的态度都非常关键。”（米谷）
- original: 無生物のみがモチーフになっているポケモンは、どうやって生き物らしさを出すかを考えながらつくります。スナノケガワは「U」の字型の磁石みたいな足をもつポケモンで、接地すると周辺の砂鉄を集めてしまうという設定があるのです。担当アニメーターは「砂鉄ってこうやって動くんですね」と言いながら砂鉄の動画を見ていました。
  role: answer
  speaker: 深谷卓
  translation: 仅以非生物为原型的宝可梦，则需要一边思考如何赋予生命感一边制作。沙铁皮长着U字形磁铁般的双足，设定上着地时会吸附周围的铁砂。负责动画师当时还一边看铁砂视频一边感叹“原来铁砂是这么动的”。
- original: 確かに、砂鉄の動きって想像だけではつくれないですね。
  role: question
  speaker: CGWORLD
  translation: 确实，铁砂的动态光靠凭空想象是做不出来的。
- original: アニメーター人生の中で、砂鉄を動かすことってそうそうないですよね（笑）
  role: answer
  speaker: 小野寺瞬
  translation: 动画师职业生涯里，给铁砂做动画的机会可不多见呢（笑）。
- original: はい。面白かったです。
  role: answer
  speaker: 米谷由贵
  translation: 是的，非常有趣。
- original: 扱う動きの幅が広い上に、いろいろなアイデアが求められそうですね。
  role: question
  speaker: CGWORLD
  translation: 涉及的动作跨度极大，而且还需要各种巧思创意呢。
- original: ここまで幅のあるゲームは珍しいと思います。自分で演じてみるだけでは、なかなか想像できないものが多いですね。
  role: answer
  speaker: 米谷由贵
  translation: 跨度如此之广的游戏确实少见，很多动作光靠自己比划表演是很难想象出来的。
- original: スナノケガワの歩きモーション
  translation: 沙铁皮的行走动作
- original: 足運びは砂鉄の動きを参考にしている
  translation: 迈步动态参考了铁砂的运动方式
- original: これまでのタイトルに登場したポケモンは、既存モーションを流用しているのでしょうか？
  role: question
  speaker: CGWORLD
  translation: 以往作品中登场过的宝可梦，会沿用原有动作吗？
- original: 流用できるところは活かしていますが、新しい仕様に沿った調整をしたり、新規のモーションをつくったりもしています。
  role: answer
  speaker: 深谷卓
  translation: 能沿用的部分会加以复用，但也会按新规格进行调整，或是重新制作全新动作。
- original: 『ポケモン S・V』ではジョイントの仕様変更があって、ジョイント名が全て変わりました。その結果、これまでのタイトルのモーションをそのまま使用することは難しくなったので、どういうスクリプトがあればモーションを低コストで移行できるのか、リガーやテクニカルアーティストに相談しながらデータを整理していきました。
  role: answer
  speaker: 米谷由贵
  translation: 《宝可梦 朱·紫》调整了关节规格，所有关节名称全部变更。结果以往作品的动作难以直接沿用，我们便与绑定师和技术美术商讨该编写怎样的脚本以低成本迁移动作，并逐步梳理数据。
- original: 先々を見越して扱いやすいデータにしたいというゲームフリークさんからの提案を受けての変更でした。さらにフェイシャルの仕様も変更しており、ほぼ全てのフェイシャルを新規に制作しました。『ポケットモンスター』シリーズのフェイシャルはテクスチャのスクロールアニメーションで表現してきたのですが、『Pokémon LEGENDS アルセウス』（2022）からジョイントのアニメーションに変更しました。目や口がしっかり動いた方が可愛いですし、表現の幅も広がるので、『ポケモン S・V』では特にフェイシャルに注力しています。
  role: answer
  speaker: 小野寺瞬
  translation: 这是应GAME FREAK提出的“放眼未来、让数据更易于维护”这一建议所做的变更。此外面部表情规格也随之改动，几乎所有表情动画都重新制作。《宝可梦》系列以往一直通过贴图滚动动画表现面部表情，从《宝可梦传说 阿尔宙斯》（2022）起改用关节动画。眼睛和嘴巴能够立体活动会更可爱，表现空间也更广阔，因此《宝可梦 朱·紫》尤为注重面部表情。
- original: クワッスの表情のプリセット
  translation: 润水鸭的表情预设
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/007.webp
  alt: 润水鸭 3D 模型表情预设（基本表情）：双眼圆睁、嘴部微张的正面渲染图
  caption: 润水鸭表情预设：基本表情
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/008.webp
  alt: 润水鸭 3D 模型表情预设（半眯眼）：上眼睑下压呈半睁状态的正面渲染图
  caption: 润水鸭表情预设：半眯眼
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/009.webp
  alt: 润水鸭 3D 模型表情预设（闭眼）：双眼向下轻闭的正面渲染图
  caption: 润水鸭表情预设：闭眼
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/010.webp
  alt: 润水鸭 3D 模型表情预设（笑眯眯眼）：双眼弯成笑弧的正面渲染图
  caption: 润水鸭表情预设：笑眯眯眼
- original: やられ目
  translation: 受击眼
  hidden: true
- original: UIのボタンごとに表情のプリセットを登録しているため、担当アニメーターは動きのタイミングを計りながらボタンを押すだけでフェイシャルを制作できる。これにより作業が効率化されるのに加え、担当アニメーターによるテイストのバラツキやデザインの崩れを防ぐことができる。「フェイシャルの表現手段をテクスチャからジョイントへ変更するにあたり、テクニカルアーティストがモデラーやアニメーターの要望を聞きながら内製ツールをつくってくれました。『ポケモン』ブランドを守るためには、各ポケモンの個性をぶれずに表現することが大事です。その実現を目指して、チーム一丸となって日々奮闘しています」（小野寺氏）
  translation: 由于UI的各个按钮分别绑定了表情预设，负责动画师只需配合动作节奏点击按钮，即可完成面部表情制作。这不仅大幅提升了作业效率，也能避免不同动画师造成的风格偏差与造型走样。“将面部表情的实现方式从贴图改为关节时，技术美术听取了建模师与动画师的需求，为我们开发了内部专用工具。要守护《宝可梦》品牌，稳定呈现每只宝可梦的个性至关重要。为了达成这一目标，整个团队每天都在全力以赴。”（小野寺）
- type: image
  image: /assets/img/interviews/2023-04-19-interview-cgworld-2023-sv-making-1/011.webp
  alt: 月刊《CGWORLD +digitalvideo》vol.296（2023年4月号）杂志封面，刊载“彻底深挖！游戏的动画”特辑
  caption: 月刊《CGWORLD +digitalvideo》vol.296（2023年4月号）封面，本篇连载取材自本期游戏动画特辑。
- original: 月刊『CGWORLD +digitalvideo』vol.296（2023年4月号）
  translation: 月刊《CGWORLD +digitalvideo》vol.296（2023年4月号）
- original: 特集：とことん深掘り！ゲームのアニメーション
  translation: 特辑：彻底深挖！游戏的动画
- original: INTERVIEWER＿若杉 遼（CGWORLD）／Ryo Wakasugi
  translation: 采访＿若杉辽（CGWORLD）／Ryo Wakasugi
- original: TEXT＿尾形美幸（CGWORLD）／Miyuki Ogata
  translation: 撰文＿尾形美幸（CGWORLD）／Miyuki Ogata
- original: 文字起こし＿大上陽一郎／Yoichiro Oue
  translation: 文字整理＿大上阳一郎／Yoichiro Oue
- original: EDIT＿尾形美幸（CGWORLD）／Miyuki Ogata、中川裕介（CGWORLD）／Yusuke Nakagawa
  translation: 编辑＿尾形美幸（CGWORLD）／Miyuki Ogata、中川裕介（CGWORLD）／Yusuke Nakagawa
- original: PHOTO ＿弘田 充／Mitsuru Hirota
  translation: 摄影＿弘田充／Mitsuru Hirota
series: 『ポケットモンスター スカーレット・バイオレット』メイキング
series_part: 1
---

---
layout: interview-editorial
archive_type: interview_translation
title: GAME FREAK 官方对谈 游戏程序员篇：最重要的是否能把握住“玩法的本质”（M.O. × K.I.）
display_title: 最关键的是能否把握住“玩法的本质”。
title_ja: ゲームプログラマ対談｜採用情報
date: 2024-02-13 10:00:00 +0900
era: '2024'
permalink: /interviews/interview-gamefreak-crosstalk-game-programmer/
categories:
- interviews
- gamefreak-recruit
tags:
- Game Freak
- 程序员
- 宝可梦传说 阿尔宙斯
- 招聘访谈
- 底层架构
- 游戏设计
publication: Game Freak 採用情報
original_link: https://www.gamefreak.co.jp/recruit/crosstalk-game-programmer/
source_url: https://web.archive.org/web/20240229104448/https://www.gamefreak.co.jp/recruit/crosstalk-game-programmer/
source:
  title: ゲームプログラマ対談｜採用情報
  url: https://www.gamefreak.co.jp/recruit/crosstalk-game-programmer/
  language: ja
  source_type: official_interview
author: GAME FREAK 招聘团队
interviewee: M.O.、K.I.
original_lang: ja
translation_lang: zh-CN
translator: PokeAmice（DeepSeek 初译）
summary: GAME FREAK 两位游戏程序员（M.O.、K.I.）谈《宝可梦传说 阿尔宙斯》等作的开发变化：试作阶段加长，从零开始做新玩法，深究宝可梦像真实生物般自然的动作与体验。他们希望把“游戏趣味”体系化、共享方法，并招募能把握玩法本质、兴趣多元的伙伴，一起打造让全世界乐在其中的游戏。
dek: 游戏制作正迎来巨变，引领者是游戏程序员。
hero_image: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/mv.webp
workflow:
  proofreading: manual-verified
entities:
  people:
  - M.O.
  - K.I.
  works:
  - 宝可梦传说 阿尔宙斯
recruit:
  page: crosstalk-game-programmer
  version: '2024-02-29'
  capture: '20240229104448'
  date_basis: 页面素材批次 ?20240213；Wayback 首见 2024-02-29，2022-10-15 的招聘首页还没有这一篇
parallel_items:
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/mv.webp
  alt: GAME FREAK 游戏程序员 K.I.（左，戴眼镜、穿橄榄绿长袖上衣）与 M.O.（右，戴眼镜、穿灰色拉链外套）站在绿植墙前的明亮办公区微笑合影
- type: profile
  speaker: M.O.
  speaker_orig: M.O.
  role_ja: 2010年入社
  original: 『ポケットモンスターブラック・ホワイト』からシリーズタイトルの開発に携わる。現在は開発一部プログラマのセクションディレクターと、プログラマ職種の採用責任者を務める。
  role: answer
  translation: 自《宝可梦 黑·白》起参与系列作品开发，现任开发一部程序部门总监，兼任程序员岗位招聘负责人。
  role_zh: 2010年入职
  avatar: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/member-mo.webp
- type: profile
  speaker: K.I.
  speaker_orig: K.I.
  role_ja: 2010年入社
  original: 幼少期に『ポケットモンスター 赤・緑』と出会い、ゲームプログラマを志す。入社後は数々の『ポケモン』シリーズの開発に携わり、ディレクターも担当。現在は開発二部の副部長を務める。
  role: answer
  translation: 幼时结缘《宝可梦 红·绿》，由此立志成为游戏程序员。入职后参与多部《宝可梦》系列开发并担任过总监，现任开发二部副部长。
  role_zh: 2010年入职
  avatar: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/member-ki.webp
- type: heading
  level: 3
  original: 大きく変わろうとしているゲーム作り。それをリードしていくのが、ゲームプログラマ。
  translation: 游戏制作正迎来巨变。引领这一变革的，正是游戏程序员。
- type: text
  speaker: M.O.
  speaker_orig: M.O.
  original: ゲームフリークでは今、ゲームの作り方そのものが大きく変わりつつあります。例えば『Pokémon LEGENDS アルセウス』。このゲームは今までとは全く異なるコンセプトで、企画書の段階から「新しいものを作ろう」という意志が感じ取れるものでした。
  role: answer
  translation: 在 GAME FREAK，如今游戏制作方式本身正发生巨大变化。以《宝可梦传说 阿尔宙斯》为例，这款作品采用了与以往截然不同的理念，从企划书阶段就能感受到“要做出新东西”的意志。
- type: text
  speaker: K.I.
  speaker_orig: K.I.
  original: 今までの開発プロセスを取っ払って、一からゲームを作っていくようなものでしたね。プロジェクトを進めていく前に、まず「野生のポケモンがフィールドにいて、そこに直接ボールを投げて捕まえる」という部分の試作から始まりました。
  role: answer
  translation: 那就像抛开以往的开发流程、从零开始重塑游戏一样。在正式推进项目之前，我们首先从“野生宝可梦就在原野中，直接朝它投球捕捉”这一核心部分的试作起步。
- type: text
  speaker: M.O.
  speaker_orig: M.O.
  original: 試作段階から、「茂みに隠れてポケモンに近づく時、ポケモンの視線や動きがどうなれば生き物として自然で、面白く感じられるか？」ということまで突き詰めていました。ゲームフリークのゲームプログラマには、ゲームではこういうものだからと作っていくのではなく、こういった現実世界でも感じられる面白さを理解して、ゲームとして再構築する力が求められています。
  role: answer
  translation: 从试作阶段起，我们就一直在深究：“躲在草丛里靠近宝可梦时，它的视线和举动要怎样表现，才会像真实生物一样自然又有趣？”GAME FREAK 对游戏程序员的要求，不是按“游戏惯例就是如此”照本宣科，而是能理解这种在现实世界里也能感受到的乐趣，并将其重构进游戏中。
- type: text
  speaker: K.I.
  speaker_orig: K.I.
  original: 最近は試作フェーズにより時間をかけるようになりましたね。それにより、ゲームの世界にそのままポケモンが生活しているような、リアリティ溢れる新しい体験を実現できるようになりつつあると思っています。こういうところから、『ポケットモンスター』シリーズの中で、「ポケモンの挙動を見ているだけで楽しい」「追いかけてみるだけでも楽しい」というユーザー体験が生まれると思うんです。
  role: answer
  translation: 近来我们在试作阶段投入了更多时间。正因如此，我们正逐渐实现宝可梦仿佛真实生活在游戏世界里一般、极具真实感的新体验。我认为，《宝可梦》系列中“光是看着宝可梦的举动就很开心”“光是追着它们跑都很有趣”的玩家体验，正是从中诞生的。
- type: text
  speaker: M.O.
  speaker_orig: M.O.
  original: 『ポケモン』シリーズでは毎タイトル、アクションゲームの要素やオープンワールドの要素など、新しい遊びに挑戦しています。新しいことにチャレンジしていくというのは社風でもあります。ゲームフリークでは、必ずしもプランナーだけがプロジェクトをリードしていくべきとは思っていません。ゲーム全体の仕組みを把握できるという強みを活かし、「ゲーム作りを技術でリードしていくこと」が、ゲームフリークでのゲームプログラマに期待される役割です。
  role: answer
  translation: 《宝可梦》系列每部新作都在挑战动作要素、开放世界要素等全新玩法，勇于求新本就是公司的风气。在 GAME FREAK，我们并不认为项目只能由策划来主导。发挥熟悉游戏整体运作机制的优势，“以技术引领游戏制作”，正是 GAME FREAK 对游戏程序员的期待。
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/img-01.webp
  alt: K.I.（左，穿橄榄绿长袖上衣俯身指向屏幕）与 M.O.（右，穿灰色拉链外套）坐在摆满显示器与开发设备的工位前微笑交流
- type: heading
  level: 3
  original: 「ゲームの面白さ」を作る方法をみんなで共有し、新しい遊びを開発する集団へ。
  translation: 共享打造“游戏乐趣”的方法，成为开拓新玩法的团队。
- type: text
  speaker: K.I.
  speaker_orig: K.I.
  original: これからのゲームプログラマのビジョンとして、「ゲームの面白さ」を体系化していきたいと考えています。これまで各々が試行錯誤して作ってきた「ゲームの面白さ」ですが、「こういう風に作ればゲームは面白くなる」というノウハウと知識を蓄積してメソッド化し、勉強会などを通じてみんなで共有し、実際のゲーム作りに活かしていきたいです。
  role: answer
  translation: 作为今后游戏程序员团队的愿景，我希望将“游戏的乐趣”体系化。过去大家都是各自摸索试错来打磨“乐趣”，今后我们想把“这样做就能让游戏好玩”的经验与知识沉淀为方法论，通过学习会等形式在团队内共享，并运用到实际的游戏开发中。
- type: text
  speaker: M.O.
  speaker_orig: M.O.
  original: ジャンプ一つとっても、ユーザーが気持ち良く操作できるように作るのはすごく難しい。私自身もすごく苦労した経験があります。踏み切りの挙動や空中に浮いている時のモーションを、どのようにゲームとして演出していけばいいのか？マントや髪の毛をどのようにふわっとさせると自然に感じられるのか？落ちるスピードや視線の揺れ具合は？などなど、一つひとつを考え抜いて作り込む必要があります。
  role: answer
  translation: 哪怕只是一个跳跃，要做得让玩家操作起来舒心顺手都非常困难，我自己也深有体会。起跳动作与滞空姿态该如何在游戏中呈现？披风和头发要怎样轻扬才显得自然？下落速度、镜头视线的晃动幅度又该如何拿捏？凡此种种，都必须逐一想透并打磨到位。
- type: text
  speaker: K.I.
  speaker_orig: K.I.
  original: 例えば、投げたボールの回転や軌跡がどうなっているとユーザーが気持ち良いのかということを検証して調整したり。フィールドで走りながら旋回する動きがより自然に見えるように、ポケモンそれぞれが持つ形状に沿った身体の動きを表現したり。ゲームとしての遊びとリアルな表現を両立させる部分は、どこまでもこだわれますよね。そして、それが作り手として一番楽しい時間でもあります。
  role: answer
  translation: 比如，反复测试并微调投出的精灵球以怎样的旋转和轨迹飞出才最令玩家畅快；再比如，为了让宝可梦在原野奔跑转向时显得更自然，依据每只宝可梦自身的体型去表现躯体动作。把游戏玩法与真实表现两相兼顾，这方面怎么钻研都不嫌深，而这也正是作为创作者最快乐的时光。
- type: text
  speaker: M.O.
  speaker_orig: M.O.
  original: ゲームプログラマがシステムプログラマと違うのは、「遊び」を考え、具体的な形にしていくことに特化している点です。「人は何を楽しいと感じるのか？」を理解し、かつ、その設計も含めた作り方が分かるからこそ、ゲーム作りを推進できる。ビジュアルやサウンドなどあらゆるものを統合しながら、新しい遊びを形にしていけるような集団でありたいと思っています。
  role: answer
  translation: 游戏程序员与系统程序员的不同之处，在于我们专攻思考“玩法”并将其落为具体形态。正因为理解“人会觉得什么有趣”，又懂得连同设计在内该如何实现，才能真正推动游戏制作。我希望我们成为一支能统合画面、音效等所有要素、把全新玩法变为现实的团队。
- type: text
  speaker: K.I.
  speaker_orig: K.I.
  original: そんな「面白さの追求」という感覚的な部分に興味がある人を、もっと増やしていきたいですよね。現在、システムプログラマがさまざまな技術を研究し、充実した開発環境が出来上がりつつあります。そこに「次はこういう遊びを実現したいから、こんな技術を研究してほしい！」と、もっとゲームプログラマが提案して、相互に高め合っていける組織を作っていきたいです。
  role: answer
  translation: 我希望能吸纳更多对“追求趣味”这种偏感性领域感兴趣的人。目前系统程序员正在研究各类前沿技术，完善的开发环境已逐步成型。在此之上，我希望游戏程序员能更积极地提议“接下来想实现这样的玩法，希望能研究这类技术！”，打造一个彼此切磋、共同精进的组织。
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/img-02-01.webp
  alt: K.I.（右，穿橄榄绿长袖上衣）坐在绿植墙前手持 Nintendo Switch 微笑交谈，前景左侧为手持另一台 Switch 的 M.O. 背影
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/img-02-02.webp
  alt: M.O.（右，穿灰色拉链外套）在大屏前手持白色笔记本电脑微笑交谈，屏幕显示测试执行界面，前景左侧为 K.I. 侧影
- type: heading
  level: 3
  original: 多様な興味を持つ人たちと、世界中を楽しませるゲームを作りたい。
  translation: 想与兴趣多元的伙伴一同，打造让全世界玩家乐在其中的游戏。
- type: text
  speaker: M.O.
  speaker_orig: M.O.
  original: 求める人物像としては、やはり「遊びの本質を捉えている人」です。例えば「いないいないばあをした時に、何で赤ちゃんが喜ぶのか？」「積み木は積むだけでは面白くないかもしれないけれど、家や街を作れるから面白い。だから子どもたちは夢中になるんだ」といったことを考え抜けるかどうか。そこから新しい遊びは開発されると思います。
  role: answer
  translation: 我们想招募的人才，归根结底还是“能把握玩法本质的人”。比如能否深入思考：“玩躲猫猫时，婴儿为什么会开心？”“积木光是一块块堆高或许没意思，但能搭出房子和城镇就变得好玩，孩子们才会着迷。”我认为全新的玩法正是从这种思考中诞生的。
- type: text
  speaker: K.I.
  speaker_orig: K.I.
  original: 『ポケモン』シリーズは、さまざまな遊びの要素を内包し、世界中で多くの方に親しまれているタイトルです。RPGの要素に加えてアクションっぽいミニゲームはもちろん、シューティングや音楽ゲームなど遊びの幅はいくらでも広げていける。だからこそ、多様な興味を持つ人たちが活躍できる環境があるといえます。
  role: answer
  translation: 《宝可梦》系列囊括了丰富多样的玩法要素，深受全球玩家喜爱。除了 RPG 核心体验，偏动作类的小游戏自不必说，射击、音乐游戏等各类玩法边界都可以无限延展。正因如此，这里拥有让怀揣多元兴趣的人才各展所长的舞台。
- type: text
  speaker: M.O.
  speaker_orig: M.O.
  original: ゲームが好きなことはもちろん、スポーツが好き、アウトドアが好きなど、何でもいい。それぞれの経験から遊びの本質につながりそうなものを見出す感覚と、それを形にするためのスキル。それがあれば、世界中を楽しませる面白いゲームが作れると思います。
  role: answer
  translation: 热爱游戏自不必说，喜欢运动、热衷户外等等，什么兴趣都可以。只要具备从自身经历中捕捉“玩法本质”的敏锐感，以及将其变为现实的技术能力，就一定能做出让全世界乐在其中的有趣游戏。
- type: text
  speaker: K.I.
  speaker_orig: K.I.
  original: 「それ面白いね、ゲームになりそうだね」「やってみようか！」といった会話が日常的に行われ、新しい提案が生まれる。それを、スピード感を持ってゲームに反映していく。そんな雰囲気がゲームフリークにはあります。今までなかった新しい遊び作りを、試行錯誤しながら一緒に楽しんでくれる仲間に出会えることを期待しています。私たちと一緒に、新しいことにどんどんチャレンジして、これまでにないゲーム体験を世界中に届けましょう！
  role: answer
  translation: “那个挺有意思，好像能做成游戏”“那咱们试试吧！”——这样的对话在日常中随处可见，新点子层出不穷，并能迅速落地到游戏中。GAME FREAK 正拥有这样的氛围。期待结识愿意与我们一道、在反复试错中享受创造全新玩法之乐的伙伴。让我们一起不断挑战新事物，将以往未曾有过的游戏体验带给全世界玩家！
- type: image
  src: /assets/img/interviews/2021-gamefreak-crosstalk-game-programmer/img-03.webp
  alt: K.I.（左）与 M.O.（右）在会议桌前面对面笑着交流，桌上有白色笔记本电脑，身后大屏显示代码评测界面，左侧摆着超极巨化皮卡丘大玩偶，右侧摆着可达鸭、呆火鳄与润水鸭玩偶
era_skin: '2019'
topics:
- 开发流程
- 系统设计
- 玩法验证
- 人才培养
- 开放世界
mentions:
  people: []
  works:
  - 宝可梦 黑·白
  - 宝可梦 红·绿
---

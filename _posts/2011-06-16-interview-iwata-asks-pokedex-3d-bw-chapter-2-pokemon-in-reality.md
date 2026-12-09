---
layout: interview-editorial
title: '[访谈翻译] 社长问《宝可梦立体图鉴BW》第2章：仿佛宝可梦就伫立在那里（N64时代传承至今的3D建模、自投阴影与30人精工动作）'
original_title: 社長が訊く『ポケモン立体図鑑BW』 2. まるでポケモンがそこにいるように
date: '2011-06-16'
era: 2010–2012 · Connected / 互联时代
era_skin: '2011'
publication: 任天堂官网《社长问》
source_kind: official_interview
author: 岩田聪 (任天堂社长)
interviewer: 岩田聪
translator: Poke Amice Studio
interviewee: 石原恒和、小笠原博之、竹内理惠、折本胜则
toc: true
toc_sticky: true
parallel_view: translation
featured_image: /assets/img/interviews/2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2/mainvisual2.jpg
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 'Pokemon'
- '宝可梦立体图鉴 BW'
- '宝可梦 黑·白'
- 'Creatures'
- '岩田聪'
- '石原恒和'
- '小笠原博之'
- '竹内理惠'
- '折本胜则'
- '社长问'
- '开发秘辛'
archive_type: interview_translation
source:
  title: 任天堂公式ウェブサイト「社長が訊く」『ポケモン立体図鑑BW』 第2回
  url: https://www.nintendo.co.jp/3ds/interview/jrva/vol1/index2.html
  language: ja
  source_type: official_web
original_link: https://www.nintendo.co.jp/3ds/interview/jrva/vol1/index2.html
summary: 《社长问〈宝可梦立体图鉴 BW〉》第2章聚焦3DS裸眼3D建模与动画表现。岩田聪回顾了N64时代协助石原恒和在Creatures组建“宝可梦建模中心”参与《宝可梦竞技场》《宝可梦随乐拍》开发的往事；竹内理惠与小笠原博之介绍了约30名建模师与5名动作师的协作方式，以及在3DS上运用近似可编程着色器的图形技术与自投阴影来增强真实感的做法。此外，团队放弃动作复用、为每只新宝可梦量身打造动画（部分还带有两种动作），并赶在最后关头加入六国语言即时切换，连宝可梦公司的授权与设计部门都拿它当业务参考工具。
entities:
  people:
  - 岩田聪
  - 石原恒和
  - 小笠原博之
  - 竹内理惠
  - 折本胜则
  works:
  - 宝可梦立体图鉴 BW
  - 宝可梦 黑·白
  - 宝可梦竞技场
  - 宝可梦随乐拍
workflow:
  proofreading: manual-verified
parallel_items:
- type: image
  image: /assets/img/interviews/2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2/mainvisual2.jpg
  caption: 任天堂官网《社长问》：《宝可梦立体图鉴 BW》第2章卷首题图
  alt: 社长问《宝可梦立体图鉴 BW》第2章卷首题图
- type: heading
  level: 2
  original: 2. まるでポケモンがそこにいるように
  translation: "2. 就像宝可梦就在那里一样"
- speaker: 岩田聪
  original: 今回は図鑑ですから、まずポケモンの３Ｄモデルをつくることからはじまったんですよね。
  translation: "这次因为是图鉴，所以首先是从制作宝可梦的3D模型开始的吧。"
  role: question
- speaker: 石原恒和
  original: そうですね。
  translation: "是的。"
  role: answer
- speaker: 岩田聪
  original: ポケモンの立体のモデルというと、本当に大昔の話になりますけど、N64の時代に『ポケモンスタジアム』（※8）や『ポケモンスナップ』（※9）などでわたしは石原さんとご一緒して、たくさんのモデリングをする仕組みづくりをお手伝いしました。
  translation: "说到宝可梦的立体模型，那是真的很久以前的事了，在N64时代，我曾在《宝可梦竞技场》（※8）和《宝可梦随乐拍》（※9）等作品中和石原先生一起，帮忙搭建了制作大量模型的机制。"
  note: '※8：《宝可梦竞技场》＝1998年8月发售的NINTENDO 64软件。可用3D宝可梦展开对战，并通过附带的“64GB转换器”读取、整理Game Boy卡带中的“宝可梦存储盒”，对应《宝可梦 红·绿·青·皮卡丘》。

    ※9：《宝可梦随乐拍》＝1999年3月发售的NINTENDO 64摄影动作游戏。'
  role: question
- speaker: 石原恒和
  original: そうでした（笑）。クリーチャーズのなかに「ポケモンモデリングセンター」というチームをつくって、そこでたくさんのモデルをつくりましたね。
  translation: "是啊（笑）。我们在Creatures里组建了名为“宝可梦建模中心”的团队，在那里制作了很多模型。"
  role: answer
- speaker: 竹内理惠
  original: そのN64の時代に、ポケモンのモデリングにかかわったスタッフがいまして、今回もこの仕事にかかわってくれたんです。
  translation: "在N64时代参与过宝可梦建模的工作人员，这次也参与了这项工作。"
  role: answer
- type: image
  image: /assets/img/interviews/2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2/photo8.jpg
  caption: 竹内理惠（株式会社Creatures 设计师）
  alt: 竹内理惠肖像
- speaker: 岩田聪
  original: だから、ポケモンを３Ｄ化するという意味では、長い伝統やたくさんの経験を積んでいるので、「クリーチャーズさんにお任せ」という感じなんですよね。
  translation: "所以在把宝可梦3D化这方面，有着悠久的传统和丰富的经验，因此给人一种“交给Creatures就行”的感觉。"
  role: question
- speaker: 竹内理惠
  original: はい（笑）。
  translation: "是的（笑）。"
  role: answer
- speaker: 岩田聪
  original: 今回のその仕事は、何人くらいで行ったんですか？
  translation: "这次的工作，大概是多少人来做的？"
  role: question
- speaker: 竹内理惠
  original: 図鑑の開発とは別に、モデラーだけで３０人くらいです。モーション担当も５人ほどいました。
  translation: "除图鉴开发外，仅建模师就有30人左右，负责动作的也有大约5人。"
  role: answer
- speaker: 石原恒和
  original: まさに人海戦術です。
  translation: "真的是人海战术。"
  role: answer
- speaker: 岩田聪
  original: ただ、それほどたくさんのスタッフがいると、品質をそろえるのが大変だったりしますよね。とくに『ポケモン』のようなソフトではたくさんのキャラクターが出てくるうえに、お客さんひとりひとりのお気に入りが異なりますので、特定の１匹だけに力をそそぐこともできないですし。
  translation: "不过人数这么多，要统一品质会很辛苦吧。尤其是《宝可梦》这样登场角色众多、每位玩家喜爱的宝可梦又各不相同的作品，也不能只偏重某一只。"
  role: question
- speaker: 竹内理惠
  original: そうですね。実際にはアートチームの中で割り振りを決めていてわたしは指示してないのですが、形状が複雑なポケモンは難しいモデルを描くのが得意な人に、かわいいポケモンは、それに向いてる人に、という感じでデザイナーの特性によって割り振っていました。
  translation: "是的。具体分工由美术团队内部决定，并非我来指派，但大致是按设计师所长来分配——外形复杂的交给擅长制作复杂模型的人，可爱的交给适合的人。"
  role: answer
- speaker: 岩田聪
  original: まず、“誰に割り振るか”が大事だったんですね。3DSというハードでつくることに関しては、どのようなことを感じましたか？
  translation: "首先“分配给谁”很重要啊。对于在3DS这个硬件上制作，你们有什么感受？"
  role: question
- speaker: 竹内理惠
  original: 3DSでは、プログラマブルシェーダ（※10）に準じた新しいグラフィックス技術が使えるようになりましたので、とても豊かな表現ができるようになったと思います。
  translation: "3DS上可以使用近似可编程着色器（※10）的新图形技术，我认为这让我们能够做出非常丰富的表现。"
  note: ※10：可编程着色器（Programmable Shader）＝用于计算光影、材质与色彩等表现的图形处理技术，可由开发者编写程序实现多样的明暗与质感效果。任天堂3DS的GPU虽非通用可编程着色器，但内置了近似可编程着色器的典型处理功能。
  role: answer
- speaker: 小笠原博之
  original: それからセルフシャドウを使っているのも、今回の特徴のひとつですね。
  translation: "另外，使用了自投阴影也是这次的特点之一。"
  role: answer
- speaker: 岩田聪
  original: 「社長が訊く」の読者のみなさんのために、セルフシャドウとはどんなものなのか、少し説明していただけますか？
  translation: "为了《社长问》的读者们，能请您稍微说明一下自投阴影是什么吗？"
  role: question
- speaker: 小笠原博之
  original: ふつうＣＧに影をつけるとき、モデルが立ってる床や地面につけることが多いですけど、セルフシャドウというのは文字通り、自分の影を自分自身に落とすことです。たとえばポケモンには、大きい耳のタイプが多いですけど、その耳の影が、背中にも落ちるようになっています。
  translation: "通常给CG加阴影时，大多只投在模型站立的地板或地面上，而自投阴影顾名思义，是把自己的影子投在自己身上。例如宝可梦中有很多大耳朵的类型，耳朵的影子也会落在自己背上。"
  role: answer
- speaker: 岩田聪
  original: 現実世界では自分自身にも影が落ちるのは当たり前ですが、そのように細かいところまで、お客さんに見てほしいということですね。
  translation: "现实世界里影子落在自己身上本就理所当然，但你们是想让玩家连这样的细节也能看到，对吧。"
  role: question
- speaker: 小笠原博之
  original: はい。影はＡＲのためにも必要でした。
  translation: "是的。影子对AR来说也是必需的。"
  role: answer
- speaker: 竹内理惠
  original: 影をいれることでまるでポケモンがそこにいるような現実感を出すことができたんじゃないかと思います。
  translation: "我觉得加上影子之后，就能营造出宝可梦仿佛就在那里的真实感。"
  role: answer
- speaker: 小笠原博之
  original: あと、Ａボタンを押すと、それぞれのポケモンのアニメーションが見られますので、そこもいろんな角度から見てほしいですね。
  translation: "还有，按下A键就能看到每只宝可梦的动画，希望大家也能从各种角度欣赏。"
  role: answer
- type: image
  image: /assets/img/interviews/2011-06-16-interview-iwata-asks-pokedex-3d-bw-chapter-2/photo9.jpg
  caption: 小笠原博之（株式会社Creatures 程序员）
  alt: 小笠原博之肖像
- speaker: 岩田聪
  original: そのアニメーションというのはどうやって決めていったんですか？ ポケモンそれぞれに動きがありますし、ましてや今回は新ポケモンなので参考にするものはありませんよね？
  translation: "那些动画是怎么定下来的？每只宝可梦都有各自的动作，况且这次又是新宝可梦，没有可以参考的先例吧？"
  role: question
- speaker: 竹内理惠
  original: 今回はダウンロードソフトなので、容量にも制限がありますし、ひとつのアニメーションをつくって、いろんなポケモンで使い回したほうが効率よくつくれるんですが・・・。
  translation: "这次因为是下载软件，容量有限，本来做一个动画给多只宝可梦复用会更有效率……"
  role: answer
- speaker: 岩田聪
  original: でも、「今回はそうしたくはなかった」ということですか？
  translation: "但“这次不想那样做”，是这个意思吗？"
  role: question
- speaker: 竹内理惠
  original: はい。やっぱりポケモンにはそれぞれ個性がありますので、流用や尺の長さなどのしばりを厳しく設けずにデータをつくってもらうようにアートチームにお願いしました。
  translation: "是的。毕竟每只宝可梦都有各自的个性，所以我请美术团队制作数据时，不必死板地要求复用或限制动画时长。"
  role: answer
- speaker: 岩田聪
  original: 全部同じにするんじゃなくて、むしろどうしたら個性が立つか、という方向でアニメーションをつけていったんですね。
  translation: "不是全都做成一样，而是朝着怎样凸显个性的方向来制作动画，对吧。"
  role: question
- speaker: 竹内理惠
  original: そうです。なので、個性を立たせるために、すごく長い尺をとっているものも、まれにあります。
  translation: "是的。所以为了凸显个性，极少数宝可梦的动画做得非常长。"
  role: answer
- speaker: 石原恒和
  original: たとえば、あるポケモンには、２種類のアニメーションがあって、Ａボタンを押して、アニメーションが出て、もう１回押すと、別のアニメーションになる場合もあるんです。すると、「このようなポケモンはあといくついるの？」という気持ちになりますよね。
  translation: "比如有些宝可梦有2种动画，按一下A键播一种，再按一次有时会切换成另一种。这样就会让人忍不住想“像这样的宝可梦还有几只呢？”。"
  role: answer
- speaker: 岩田聪
  original: だから、集めたポケモンの全部のアニメーションを見たくなるんですね。
  translation: "所以会想看齐收集到的所有宝可梦的动画呢。"
  role: question
- speaker: 石原恒和
  original: そうです。しかも下画面の図鑑を見ると、テキストが書いてあって、そのポケモンにはどういう能力があって、どんなわざを覚えて、どういうふうに進化するのか、というところの系譜も、全部わかりますので、ゲームをしなくても、生き物としてのポケモンの“ありよう”というか、ディテールが理解できるんじゃないかなと思います。
  translation: "是的。而且看下屏幕的图鉴，上面写着说明文字，这只宝可梦有什么能力、能学会什么招式、如何进化等谱系也一目了然，所以我觉得即使不玩游戏，也能理解宝可梦作为生物的存在样貌与细节。"
  role: answer
- speaker: 岩田聪
  original: 気になるところをタッチしたら、さらに詳しい情報に飛ぶような構造になっていますね。
  translation: "做成了点击在意的地方就会跳转到更详细信息的结构呢。"
  role: question
- speaker: 小笠原博之
  original: はい。たとえば技の名前をタッチしたら、それがどんな技なのか、とか、さらに、その技を覚えられるポケモンの一覧が見られるようになっています。
  translation: "是的。比如点击招式名称，就能查看那是什么招式，还能看到能学会该招式的宝可梦一览。"
  role: answer
- speaker: 石原恒和
  original: で、今回のソフトの特徴のひとつなんですけど、６カ国語対応になっているんです。
  translation: "此外，这次软件的特点之一是支持6种语言。"
  role: answer
- speaker: 小笠原博之
  original: それができるようになって、本当に最後の最後でしたよね（笑）。
  translation: "把这项功能做出来，真是到了最后关头呢（笑）。"
  role: answer
- speaker: 石原恒和
  original: 最後の最後に僕が、「６カ国語対応にならないの？」と聞いたら「えー・・・なります」って言うので、「ぜひ」と（笑）。そこで、日本語のほかに、英語、フランス語、ドイツ語、イタリア語、スペイン語に切り替えできるようになりまして、「言語切り替え」というボタンひとつで、瞬時に切り替わるのが、すごく不思議な感じなんです。だから、うちのライセンスチームとかも、「このポケモンは英語で何て言うの？」というときに、これを見ながら確認しています（笑）。
  translation: "在最后关头我问“能不能支持6种语言？”，对方说“呃……可以”，我就说“那就拜托了”（笑）。于是除日语外，还可以切换英语、法语、德语、意大利语和西班牙语，按一下“切换语言”按钮就能瞬间切换，感觉很奇妙。连我们公司的授权团队想知道“这只宝可梦用英语怎么说”时，也会看着这个来确认（笑）。"
  role: answer
- speaker: 岩田聪
  original: なるほど（笑）。
  translation: "原来如此（笑）。"
  role: question
- speaker: 石原恒和
  original: さらに、デザインに携わっているような人たちも、「このポケモンの後ろ姿は？」とか「あのポケモンのしっぽの形は？」というときに、ぐるぐる回しながらチェックして、「ああ、そうか、そうか」と（笑）。
  translation: "而且参与设计的人想知道“这只宝可梦背面长什么样？”“那只宝可梦尾巴是什么形状？”时，也会一边旋转模型一边核对，说“啊，原来如此”（笑）。"
  role: answer
- speaker: 岩田聪
  original: なるほど。ポケモンのライセンス管理をされているみなさんから見ると、そういう便利さもあるんですね。
  translation: "原来如此。对负责宝可梦授权管理的各位来说，也有这样的便利呢。"
  role: question
- speaker: 石原恒和
  original: なので、今回の立体図鑑は業務用としても十分、使えます。
  translation: "所以，这次的立体图鉴拿来当业务工具也完全够用。"
  role: answer
- speaker: 众人
  original: （笑）
  translation: "（笑）"
  role: answer
---

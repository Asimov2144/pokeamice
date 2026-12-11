---
archive_type: interview_translation
layout: interview-editorial
title: GAME FREAK 官方访谈 3D图形设计师篇：『宝可梦』系列首度全面3D化的巨大变革（T.O. × F.K.）
title_ja: 社員インタビュー 「最近、どう？」 vol.1 3Dグラフィック デザイナー篇 「ポケットモンスター」初のフル３Ｄ
date: 2013-10-20 10:00:00 +0900
recruit:
  page: interview_1
  version: '2013-10-22'
  capture: '20131022004448'
  date_basis: 招聘首页 2013-04-03 的快照还没有、2013-10-20 的已有；2016-11 至 2017-01 之间撤下
era: '2013'
categories:
- developer-interviews
- gamefreak-recruit
tags:
- 'Game Freak'
- '宝可梦 X·Y'
- '3D图形'
- '杉森建'
- '角色建模'
- '动作设计'
- 'Gear Project'
- '招聘访谈'
- 'Wayback历史存档'
interview_id: PKMN-1021
publication: Game Freak 採用情報 (Wayback 历史存档)
original_link: http://web.archive.org/web/20140209100018/http://www.gamefreak.co.jp/recruit/interview_1.html
author: Game Freak 採用チーム
interviewee: F.K., T.O.
original_lang: ja
translation_lang: zh-CN
summary: 《宝可梦 X·Y》发售之际，GAME FREAK 官方招聘专访邀请角色模型团队组长 T.O. 与角色动作团队组长 F.K.，回顾系列首次迈入全 3D 时代的开发历程。两人谈及与外部技术交流的收获、为贴合杉森建插画笔触而与程序员协同实现的非寻常着色方案、手绘关键帧动画与动作捕捉等表现手法的取舍，并分享了公司人才需求从多面手转向专业化的趋势，以及在 GAME FREAK “制作游戏本身而非仅仅制作素材”的创作体验。
workflow:
  proofreading: manual-verified
entities:
  people:
  - T.O.
  - F.K.
  - 杉森建
  works:
  - 宝可梦 X·Y
  - Gear Project（齿轮企划）
  organizations:
  - 株式会社ゲームフリーク
parallel_items:
- type: image
  src: /assets/img/interviews/2013-gamefreak-recruit-3d-graphics/top_image.webp
  caption: GAME FREAK 招聘专访《最近怎么样？》3D图形设计师篇 vol.1：“3D图形，变革之时”
  alt: GAME FREAK 员工访谈《最近怎么样？》3D图形设计师篇第一期横幅：左侧为四名开发者围坐会议室圆桌观看壁挂屏幕上的 3D 场景画面，右侧青绿底上印有“3D图形，变革之时”日文标题
- type: heading
  level: 2
  original: 「ポケットモンスター」初のフル３Ｄ
  translation: "《宝可梦》系列首部全3D作品"
- type: heading
  level: 3
  original: ― まずはおふたりのことを教えてください。
  translation: "——首先请两位介绍一下自己。"
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: 僕は４年前に中途で入社しました。直近のプロジェクト（ポケットモンスターX・Y）ではキャラクターモデルチームのリーダーとして、主人公のモデル作成やモデルの管理をしていました。ゲーム業界に入った時からモデラーでしたけど、主人公のモデルを１から作ったというのは今回が初めてです。
  translation: "我是4年前中途入职的。在最近的项目（《宝可梦 X·Y》）中，我担任角色模型团队的组长，负责主角的模型制作与模型管理。从进入游戏行业起我就一直担任建模师，不过从零开始制作主角模型还是头一次。"
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: 僕は職種としてはモーションデザイナーで、立場はＯさんと同じです。２年前に入社して、いまはキャラクターモーションチームのリーダーとして実際のモーション開発と管理をしています。
  translation: "我的岗位是动作设计师，职责层级和O先生一样。我是2年前入职的，目前担任角色动作团队的组长，负责实际的动作开发与管理。"
  role: answer
- type: heading
  level: 3
  original: ― 今回はポケモンが初めてフル３Dになったので、デザイナーとしては色々と苦労が多かったのではないですか？
  translation: "——这次《宝可梦》首次全3D化，对设计师来说一定有不少辛苦之处吧？"
- type: image
  src: /assets/img/interviews/2013-gamefreak-recruit-3d-graphics/pic_01.webp
  caption: 受访的 3D 图形设计师 T.O. 与 F.K. 合影
  alt: 两位受访的 GAME FREAK 3D图形设计师（T.O. 与 F.K.）并肩站在白墙前微笑合影，左侧身穿蓝白条纹门襟短袖衬衫，右侧留着胡须身穿浅蓝色 Polo 衫
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: デザイナーだけでなく、プランナーもプログラマーも色々ありましたよ。白紙の状態から作り上げていくので面白い、けどその未踏の地に道を造る為の苦労はすごかったですね。
  translation: "不只是设计师，策划和程序员也都经历了不少波折。从一张白纸起步去搭建确实很有意思，但要在无人涉足的领域开辟道路，其中的辛苦也相当惊人。"
  role: answer
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: キャラクターモデルに関しては、他社から協力を受けたおかげで、一気に最新の技術を手に入れることが出来たんですよ。外部と技術交流をすることで教わることも多く、本当に有意義でした。それでもやっぱり、現状のものに「これで完璧だ！！」とは言えないと思っています。
  translation: "角色模型方面，多亏得到外部公司的协助，我们一口气掌握了最新的技术。通过与外部开展技术交流，学到了很多东西，真的非常有意义。不过即便如此，我觉得就目前的水准还远不能说“这样就完美了！！”。"
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: うん、出来ることはまだたくさんあるでしょうね。モーションはポケモンの世界観を表現するためにはやっぱり手付けが適していると考えているけれど、デモにリアルさを出すならモーションキャプチャーを使ってもいいし、表情にはジョイントだけでなく、モーフィングを使うのもあり。そうやって「思い描いている表現」に近づけるために、工夫するのが面白いなと。僕個人はそう思います。
  translation: "嗯，能做的事情应该还有很多。在动作方面，要表现宝可梦的世界观，我依然认为手动关键帧制作最为合适；但若想让过场演出更写实，也可以引入动作捕捉；表情上除了骨骼关节之外，也可以结合变形动画（Morphing）。像这样为了贴近“心中理想的表现效果”而不断摸索，我个人觉得非常有意思。"
  role: answer
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: 今回は杉森（ゲームフリークデザイングループ、アートディレクター）のイラストを３Dで再現するっていうのがグラフィック表現の、ひとつの大きな方針だったから、それについてはかなり面白いことをしてますよ。普通は立体に対して影が入るところをイラストのタッチに合わせて、そうではない出し方をしているんです。
  translation: "这次画面表现的一大方针，就是用3D来还原杉森（GAME FREAK设计组美术总监）的插画风格，为此我们做了不少颇具巧思的尝试。平时立体模型按常规会出现阴影的地方，为了贴合插画的笔触，我们特意采用了与众不同的呈现手法。"
  role: answer
- type: heading
  level: 3
  original: ― それは具体的にどういうことを？
  translation: "——具体是怎么做的呢？"
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: プレイしながら、ポケモンのモデルをよーく見てもらえればわかります（笑）。あれは普通のシェーディングではなくかなり面白いことをプログラマーと一緒にやっています。（「CGWORLD」10月10日発売号掲載記事参照）
  translation: "大家边玩边仔细观察宝可梦的模型就会明白（笑）。那并不是普通的着色处理，而是我们和程序员一起做出的相当有趣的尝试。（参见《CGWORLD》10月10日发售号刊载报道）"
  note: '详见 2013 年《CGWORLD》10 月 10 日发售号专访。'
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: そういう「えっ？」って言われるようなことを、どんどんやっていけるうちの環境が、僕にとっては魅力的です。ゲームの大方針はもちろんあるんですが、そこにたどり着くための手段は本当に自由。今回フル３Dになったことで、ゲームの作り方も大きく変わりましたよ。そこをどうやっていくかが面白いというか、腕の見せ所じゃないですかね。
  translation: "能不断做出让人惊呼“诶？”的巧思，公司这种氛围对我来说很有魅力。游戏的大方针固然明确，但抵达目标的手段却非常自由。这次全面3D化后，游戏的开发方式也发生了巨大变化。该如何应对这种转变，既充满乐趣，也是大展身手的好机会吧。"
  role: answer
- type: heading
  level: 2
  original: ゲームフリークで働くとは思わなかった
  translation: 未曾想过自己会在 GAME FREAK 工作
- type: heading
  level: 3
  original: ― 作り方が変わるということは、求められるスキルも異なってきますか？
  translation: "——制作方式变了，对技能的要求也会有所不同吗？"
- type: image
  src: /assets/img/interviews/2013-gamefreak-recruit-3d-graphics/pic_02.webp
  caption: GAME FREAK 3D 角色建模工作台实景：双屏显示角色 T-pose 模型与贴图，桌角配有 Nintendo 3DS 主机
  alt: 俯拍 GAME FREAK 3D角色设计师的工作桌面：设计师双手操作数位板与键盘，左侧显示器呈现 T-pose 站姿的 3D 人物角色模型，右侧屏幕显示彩色贴图与文件窗口，桌角立有一台 Nintendo 3DS 主机
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: そうですね。うちは長年「色々なことが幅広く出来る人材」をずっと求めてきた会社だと思うんです。グラフィックなら２Dのイラストも描けてモデルも作れて、っていうマルチタイプを。でも個人的にはひとつの分野に対しての強い熱意があっても面白いと思うんですよね。ゲームの中でも、きれいにまとまっているより「ここ、こだわってんなー！」と思われるような小粋なこと、小憎らしいようなことがあってもいいんじゃないかと。
  translation: "是的。我觉得我们公司长年以来一直在寻找“样样都会一些的通才”。比如美术方面，既能画2D插画又能做3D模型的多面手。但我个人觉得，对某一领域怀有强烈热忱的人也很有意思。游戏里也是如此，比起规规矩矩、四平八稳，如果能有一些让人感叹“这地方真讲究啊！”的精巧心思、甚至巧妙得让人暗自佩服的细节，不是也很棒吗。"
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: 汎用性より専門性が重視されるようになってきた感じがします。新しく入社してくる人達をみていると特にそう。でも専門性の高い人が「応募しよう」って気にはなりにくいんじゃないかって危惧する思いもあるよ。「ゲームフリーク＝ポケモンを作っている会社」という事実から連想される、「モンスターデザインを描けないと働けないだろう」、「３Dは重視されていないだろう」、っていうイメージは持っている人多いと思うんだよね。自分も２年前に応募した時は実はそう思っていたし。だからダメ元だったんです（笑）。
  translation: "我感觉现在比起通用性，公司越来越看重专业性，看新入职的同事时尤其明显。但我也担心，专业性强的人未必会萌生“去应聘看看”的念头。从“GAME FREAK＝做宝可梦的公司”这一印象出发，很多人可能会想“不会画怪兽设计大概没法去工作吧”“应该不太重视3D吧”。其实我自己2年前应聘时也这么想，所以当时完全是抱着碰碰运气的心态（笑）。"
  role: answer
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: そういう人って実はすごく求められているのにね。どうすれば伝わるのかな～。今まで「画力」と「発想力」が重要だったけど、例えばキャラクターモデラーなら人体デッサンを理解していることのほうが重要だし。
  translation: "其实公司非常需要这样的人才啊，该怎么才能让大家知道呢～。以前确实很看重“画功”和“想象力”，但比如角色建模师，理解人体素描结构反而更为重要。"
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: 技術的な部分はそうなっていくだろうね。でも、自分で考えて、自分で動ける主体的な人物を求めているっていうのは変わらないところだと思うな。
  translation: "技术层面确实会朝这个方向发展吧。不过，寻找能够独立思考、主动行动的人才，这一点是不会变的。"
  role: answer
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: 確かに。この会社にいると、「ゲームの素材」じゃなくて「ゲームそのもの」を作っているって感じがするんですよね。その分仕組みまで気にしなきゃいけないから苦労も多いですが…でも「俺はこのゲームを作っている」と強く思えるんです。そういう会社なんで、やりたい人にはいいでしょうね。
  translation: "确实如此。在这家公司，会让人觉得自己做的不是“游戏的素材”，而是“游戏本身”。也正因如此，连底层机制都得操心，辛苦自然也多……但你会强烈地感受到“这款游戏是我亲手做的”。这里就是这样一家公司，对有干劲的人来说应该很合适。"
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: 自分でやりたいとかやりたくないとか、考えないままにキャリアを積んできた人も世の中にはいると思うけど…一遍、ちょっと見に来て欲しいと思いますね。
  translation: "世上或许也有不少人在没细想过自己想做什么、不想做什么的情况下，就这么积累了职业履历……我真希望他们能来这里稍微看一看。"
  role: answer
- type: heading
  level: 2
  original: デザイナーとして向かう先
  translation: "作为设计师的前进方向"
- type: heading
  level: 3
  original: ― 今後やっていきたいことは？
  translation: "——今后想做些什么呢？"
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: デザイナーとしてゲームの表現の方向性を決定付けられるようになりたいです。そしてこの会社ならではの、キャラクターモデルの形を確立させたいですね。シルエットを見ただけで、「ああ、これはゲームフリークだな」ってわかるようにしたいんです。出来れば「あそこが作るのは、やっぱり違うね」と思わせられたらなと。キャラクターモデルに関してはまだまだ適用させられる技術がたくさんあるので、やりがいありますよ！
  translation: "我希望作为设计师，能成长为足以左右游戏表现方向的人，同时确立起这家公司独有的角色模型风格——只看剪影就能让人认出“啊，这是 GAME FREAK 的作品”。如果能让人感叹“那家公司做出来的东西果然与众不同”就更好了。角色模型领域还有很多技术可以引入应用，做起来非常有干劲！"
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: モーションもそうですね。「より気持ちのいい動き」を追求していきたいです。僕の場合、今後やっていきたいことはそれに尽きるかな。後、もっと大きなところではポケモンと並ぶ作品を生み出したいって思ってます。
  translation: "动作方面也是如此，我想继续追求“更畅快舒适的动作手感”。对我而言，今后想做的事大概就归结于这一点吧。此外往更大的目标来说，我想打造出能与《宝可梦》并驾齐驱的作品。"
  role: answer
- type: heading
  level: 3
  original: ― それはギア・プロジェクト制度（社員が自ら企画を立て、プロジェクト化する開発制度）を利用して、ということですか？
  translation: "——那是指借助“齿轮企划（Gear Project）”制度（由员工自主立项并推进为项目的开发制度）来实现吗？"
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: 厳密には違うかな。 "自分でアイデア出したゲームを作りたい" というだけでなく、そこで生まれたプロジェクトが大規模になった時に上手く走らせられるような組織にもしていきたいんです。
  translation: "严格来说不太一样。不只是“想做自己构思创意的游戏”，我还希望把公司建设成这样一种组织：当由此诞生的项目发展为大规模工程时，也能顺利运转下去。"
  role: answer
- type: text
  speaker: T.O.
  speaker_orig: T.O.
  original: そうなんだ…。僕はグラフィックから離れて考えることがまだ出来てないな～。
  translation: "原来如此……我目前还没法跳出图形领域去思考呢～。"
  role: answer
- type: text
  speaker: F.K.
  speaker_orig: F.K.
  original: いやいや、もちろん自分だって組織の枠組みだけでなく、グラフィックをしっかり見つめていきたいと思ってますよ！
  translation: "不不，我当然也不是只看组织框架，同样会扎扎实实地钻研图形表现的！"
  role: answer
- type: heading
  level: 3
  original: ― 楽しみですね！ありがとうございました！
  translation: "——真令人期待呢！非常感谢两位！"
source:
  title: 社員インタビュー 「最近、どう？」 vol.1 3Dグラフィック デザイナー篇 「ポケットモンスター」初のフル３Ｄ
  url: http://web.archive.org/web/20140209100018/http://www.gamefreak.co.jp/recruit/interview_1.html
---
<!-- 底部人物背景说明 -->
<div class="interview-profile-card mt-4 p-4 rounded bg-light border">
  <div class="row align-items-center">
    <div class="col-md-6 border-end">
      <h4 class="fw-bold mb-1">T.O.</h4>
      <p class="text-muted small mb-1"><strong>入职：</strong>2009年中途入社</p>
      <p class="text-muted small mb-2"><strong>职务：</strong>《宝可梦 X·Y》角色模型团队组长（Character Model Leader）</p>
      <p class="small text-secondary mb-0">自进入游戏行业起便深耕 3D 建模，在《宝可梦 X·Y》中首次从零主导主角 3D 模型的设计制作与模型管线管理，攻克定制手绘水彩 Shader 渲染。</p>
    </div>
    <div class="col-md-6 ps-md-4">
      <h4 class="fw-bold mb-1">F.K.</h4>
      <p class="text-muted small mb-1"><strong>入职：</strong>2011年中途入社</p>
      <p class="text-muted small mb-2"><strong>职务：</strong>《宝可梦 X·Y》角色动作团队组长（Character Motion Leader）</p>
      <p class="small text-secondary mb-0">资深动作设计师，统领《宝可梦 X·Y》全 3D 动作开发，主张手工逐帧 K 帧的生物神韵，并积极倡导齿轮企划（Gear Project）推动公司大规模研发体系进化。</p>
    </div>
  </div>
</div>


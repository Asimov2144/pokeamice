---
layout: interview-editorial
archive_type: interview_translation
title: CGWORLD.jp 2023：Creatures动画师谈《宝可梦 朱·紫》动作制作
display_title: 《宝可梦 朱·紫》动作制作幕后（Part 2）
dek: Creatures 动画师与建模师详解《宝可梦 朱·紫》用关节还原贴图表情、60fps 重制、攻击重心转移与 360 度待机轮廓调整。
original_title: 『ポケットモンスター スカーレット・バイオレット』メイキング［PART2］360度、どの角度から見ても画になるモーションを心がける
date: '2023-04-20'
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
hero_image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/004.webp
publication: CGWORLD.jp（2023-04-20）
source_kind: media_interview
author: 若杉（CGWORLD）
interviewer: 若杉（CGWORLD）
interviewee: 小野寺瞬、深谷卓、米谷由贵
translator: PokeAmice（DeepSeek 初译）
original_lang: ja
translation_lang: zh-CN
source:
  title: 『ポケットモンスター スカーレット・バイオレット』メイキング［PART2］360度、どの角度から見ても画になるモーションを心がける
  url: https://cgworld.jp/article/202304-pokemon2.html
  language: ja
  source_type: media_interview
original_link: https://cgworld.jp/article/202304-pokemon2.html
summary: 本文为CGWORLD.jp 2023年对Creatures动画师的访谈，讲述《宝可梦 朱·紫》中宝可梦动作与表情的制作。内容涉及用关节还原贴图表情、60fps重制旧作动作、攻击后重心转移，以及为360度观看调整待机动作等。
entities:
  people:
  - 小野寺瞬
  - 深谷卓
  - 米谷由贵
  works:
  - 宝可梦 朱·紫
workflow:
  fetch: live
  translation: deepseek-chat
  proofreading: manual-verified
  published: draft
parallel_items:
- original: 『ポケットモンスター スカーレット』、『ポケットモンスター バイオレット』（以下、『ポケモン S・V』）は『ポケットモンスター』シリーズの完全新作で、シリーズ初のオープンワールドを採用しています。『ポケモン S・V』の舞台であるパルデア地方に生息するたくさんのポケモンに生命を吹き込んだクリーチャーズのアニメーターの仕事を全3回にわたって若杉編集長が深掘りします。
  translation: 《宝可梦 朱》《宝可梦 紫》（以下简称《宝可梦 朱·紫》）是《宝可梦》系列的完全新作，也是系列首次采用开放世界形式。由若杉主编执访，本系列将分三期深入探讨为帕底亚地区众多宝可梦注入生命的Creatures动画师的工作。
  note: Creatures是一家参与宝可梦系列3D模型与动画制作等工作的公司。
- original: ※本記事は月刊『CGWORLD + digital video』vol.296（2023年4月号）掲載の「とことん深掘り！ゲームのアニメーション PART02 ポケットモンスター スカーレット・バイオレット」を再編集したものです。
  translation: '※本文重新编辑自月刊《CGWORLD + digital video》vol.296（2023年4月号）刊载的特辑《彻底深挖！游戏的动画 PART02 宝可梦 朱·紫》。'
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/001.webp
  alt: CGWORLD 远程办公创作者订阅优惠广告横幅
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/002.webp
  alt: 《宝可梦 朱》《宝可梦 紫》任天堂 Switch 日版实体包装盒封面（故勒顿与密勒顿）
  caption: 《宝可梦 朱》《宝可梦 紫》日版实体包装盒封面
- original: 『ポケットモンスター スカーレット』
  translation: 《宝可梦 朱》
  hidden: true
- original: 『ポケットモンスター バイオレット』
  translation: 《宝可梦 紫》
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/003.png
  alt: Creatures 公司蓝色英文徽标
  caption: Creatures（www.creatures.co.jp）
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/004.webp
  alt: 从左至右：Creatures 美术团队副经理米谷由贵（怀抱新叶喵玩偶）、美术团队经理小野寺瞬（怀抱润水鸭玩偶）、美术团队经理深谷卓（怀抱呆火鳄玩偶）
  caption: 从左至右：米谷由贵（美术团队副经理）、小野寺瞬（美术团队经理）、深谷卓（美术团队经理）
- type: heading
  level: 2
  original: テクスチャで表現していた表情を、ジョイントで再現する
  translation: 用关节再现过去靠贴图表现的表情
- original: テクスチャとジョイントとではフェイシャルのつくり方がけっこうちがいますよね。難しかったことはありますか？
  role: question
  speaker: CGWORLD
  translation: 用贴图和用关节制作面部表情的方式差别很大吧，其中有哪些难点？
- original: ポケモンが400種類以上もいるので、担当アニメーターによるテイストのバラツキが出ないようにするため、表情設定を参考にしながらモデラーが表情のプリセットをつくり、それを使ってもらいました。
  role: answer
  speaker: 小野寺瞬
  translation: 宝可梦有400种以上，为了避免负责的动画师之间出现风格差异，建模师参考表情设定制作了表情预设，并让大家使用这些预设。
- original: 各アニメーターが直接ジョイントを操作すると、自由度が高すぎてテイストの統一が難しくなると判断したわけです。
  role: answer
  speaker: 深谷卓
  translation: 这是因为我们判断，如果每位动画师直接操作关节，自由度过高，会很难统一风格。
- original: ポケモンはすごくシンプルなデザインだから、ちょっと変えるだけで作画崩壊的な事態が起こりそうですね。
  role: question
  speaker: CGWORLD
  translation: 宝可梦的设计非常简洁，所以稍微改动一下，就可能出现类似作画崩坏的情况。
- original: はい。少し口角が上がるだけで、だいぶ印象が変わってしまいます（笑）
  role: answer
  speaker: 深谷卓
  translation: 是的。只是嘴角稍微上扬一点，给人的印象就会大不相同（笑）。
- original: 加えて、テクスチャで表現していた表情をどこまでジョイントで再現するのか精査する必要もありました。例えばヌメラというポケモンは身体が縦に伸びたり縮んだりする動きが特徴的で、テクスチャであれば表情が崩れることは少なかったのですが、メッシュ化すると再現が難しい表情があり、調整を重ねました。
  role: answer
  speaker: 小野寺瞬
  translation: 此外，还需要仔细研究原本用贴图表现的表情，究竟能在多大程度上用关节来还原。比如黏黏宝这只宝可梦，其特征是身体会纵向伸缩，用贴图时表情很少会崩坏，但改成网格模型后，有些表情很难还原，我们反复做了调整。
- original: マンガやアニメ的な「く」の字型の目もジョイントだけだと再現が難しく、別の手段を考える必要がありました。
  role: answer
  speaker: 深谷卓
  translation: 漫画和动画中常见的折线形闭眼（“＞＜”状），仅靠关节也很难还原，必须另寻办法。
- original: 『ポケットモンスター』シリーズでは各ポケモンの個性をすごく大事にしているので、お馴染みの表情はなるべく残したくて、（株）ポケモンさんやゲームフリークさんと一緒に話し合いを重ねました。それからテクスチャで描いた「ニッコリ目」がなくなると、同じモーションでも印象がちがって見えることが多々あって、モーションをつくり直したりもしました。
  role: answer
  speaker: 米谷由贵
  translation: 在《宝可梦》系列中，每只宝可梦的个性都备受重视，所以我们希望尽量保留大家熟悉的表情，为此与株式会社宝可梦和GAME FREAK反复商讨。另外，贴图绘制的“笑眯眯眼”取消后，同样的动作往往会给人截然不同的印象，因此我们也重做了一些动作。
- original: ヌメラとプリンのフェイシャル
  translation: 黏黏宝与胖丁的面部表情
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/005.webp
  alt: 黏黏宝 3D 面部表情关节绑定正面视图，显示眼部与嘴部周围的骨骼连线
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/006.webp
  alt: 黏黏宝 3D 面部表情关节绑定侧面视图，展示眼周权重与 Root 关节结构
  caption: 黏黏宝的面部表情关节（正面与侧面视图）。通过设置可整体移动眼部的 Root 关节并固定眼周权重，确保全身缩放时眼部造型也不会崩坏。
- original: ヌメラの表情変化
  translation: 黏黏宝的表情变化
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/007.webp
  alt: 黏黏宝与胖丁受到伤害时的 3D 面部表情渲染图，双眼均呈现折线形闭眼
  caption: 受到伤害时黏黏宝与胖丁的表情。折线形闭眼（“＞＜”状）通过关节与 UV 滚动结合实现。过去用贴图表现表情时只能分阶段切换，改用关节后便能自然开合双眼与嘴巴。配置面部表情关节时，每只宝可梦都会按以下流程协作：① 动作组向模型组说明希望实现的动态细节（如全身缩放还是局部缩放、大张嘴时身体是否剧烈晃动等）；② 模型组据此配置关节与权重，以可整体移动眼部的 Root 关节为父级，按表情与造型逐只调整；③ 对于以往作品登场过的宝可梦，动作组会导入既有表情数据排查崩坏或穿模并修复问题；④ 将完成的表情制作成预设，登记到内部专用工具中。
- original: 『ポケモン S・V』ではポケモンのルックも一新しており、それに伴ってシェーダも全て新しくなっています。発光ギミックや体表の模様が流動するギミックのしくみもガラッと変わっているので、そのモーションも付け直してもらいました。これまでのタイトル以上にモーション班の負荷が高いプロジェクトだったと思います。
  role: answer
  speaker: 小野寺瞬
  translation: 《宝可梦 朱·紫》中宝可梦的画面风格全面更新，着色器也随之全部重写。发光特效与体表花纹流动特效的机制截然不同，因此相关动作也请动作组重新制作。我认为这是比以往作品都更考验动作组负荷的项目。
- original: 『ポケモン S・V』の四足歩行のポケモンはこれまで以上に動きがリアルで、骨格の動きが見えるような走り方をしている点が印象的でした。これまでのタイトルに登場したポケモンの走りモーションも調整したのでしょうか？
  role: question
  speaker: CGWORLD
  translation: 《宝可梦 朱·紫》中四足行走的宝可梦动作比以往更加真实，奔跑时能看出骨骼的运动，这一点令人印象深刻。以往作品中登场的宝可梦的奔跑动作也做了调整吗？
- original: そう感じてもらえたなら嬉しいです。本作ではオープンワールドを採用しており、シンボルエンカウントでポケモンと遭遇します。フィールド上のポケモンを遠目から確認できるので、生息している感じや、自然な動きを意識しながら仕様に合わせて調整しました。これまでのタイトルのモーションの中には30fps時代のデータもあったので、60fpsでつくり直したりもしています。
  role: answer
  speaker: 深谷卓
  translation: 能有这样的感受让我很高兴。本作采用开放世界，通过明雷遇敌与宝可梦相遇。玩家从远处就能观察到场地上的宝可梦，所以我们一边注重营造栖息感与自然动态，一边按新规格做了调整。以往作品的部分动作还是30fps时代的数据，我们也以60fps重新制作了。
- original: ナゲツケサルのモーション変更
  translation: 投掷猴的动作变更
- original: ナゲツケサルは待機モーション時に木の実を手で持っている
  translation: 投掷猴在待机动作时手里拿着树果。
- original: これまでの登場タイトルでは待機モーションから走りモーションへの遷移を想定していなかったため、走りモーション時には尻尾でボールを運んでいた
  translation: 在以往登场的作品中，由于没有设想从待机动作过渡到奔跑动作的情况，因此在奔跑动作时是用尾巴运送球的。
- original: 『ポケモン S・V』ではオープンワールドのフィールド上で待機から走りへ遷移する場面が加わったため、手に持ったまま走るモーションに変更した。「待機から走りへの遷移をモーションブレンドで制御すると木の実が身体を貫通したので、走りモーションを変更しました。専用の移動遷移モーションを用意するという選択肢もありましたが、［待機→移動遷移→走り］にするとプレイ時のレスポンスが悪くなるので、移動遷移は極力つくらない方針にしています。［待機→走り］にしたことで遷移時のつながりが良くなったし、一段とキャラ性にマッチした動きになったと思います」（深谷氏）
  translation: 在《宝可梦 朱·紫》中，由于加入了在开放世界场地上从待机过渡到奔跑的场景，因此改为手持树果奔跑的动作。“用动作混合来控制从待机到奔跑的过渡时，树果会穿透身体，所以更改了奔跑动作。虽然也可以选择准备专用的移动过渡动作，但如果做成［待机→移动过渡→奔跑］，游玩时的响应会变差，因此我们采取尽量不制作移动过渡的方针。改为［待机→奔跑］后，过渡时的衔接变好了，动作也更加契合角色特性了。”（深谷）
- type: heading
  level: 2
  original: 攻撃後のモーションは、体重移動まで丁寧につくり込む
  translation: 攻击后的动作，连重心转移都细致地制作出来。
- original: ポケモンがバトルで相手を攻撃した後に、元の位置に戻ってから体重移動をする動きもすごく好きです。例えば足を1歩踏み出してパンチした後で、足を1歩引いて元の位置に戻り、反対側の足も動かして体重移動をしてから落ち着くといった動きが入っていますよね。ポケモンはデザインがシンプルなのでスタイライズされた動きにしても違和感は少ないと思うのですが、なぜ体重移動まで表現したのでしょうか？
  role: question
  speaker: CGWORLD
  translation: 宝可梦在战斗中攻击对手后，回到原来位置再进行重心转移的动作，我也非常喜欢。例如，向前迈出一步出拳后，退后一步回到原位，另一只脚也移动进行重心转移，然后才稳定下来，这样的动作被加入了进去。宝可梦的设计很简洁，所以即使采用风格化的动作也不会感到违和，但为什么要表现到重心转移的程度呢？
- original: 気をつけている点は2つあります。1点目は尺とのバランスです。攻撃モーションは開始からヒットまでの尺がけっこう短いので、やれることが限られています。だからヒット前は動きのカッコ良さを重視して、比較的尺の長いヒット後の動きを丁寧につくり込むようにしています。2点目は待機モーションとのつなぎ方です。攻撃モーションと待機モーションの切れ目が際立たないように、アニメーションカーブや動きのながれなどをかなり調整しています。
  role: answer
  speaker: 米谷由贵
  translation: 我注意的有两点。第一点是和时长的平衡。攻击动作从开始到命中的时长相当短，所以能做的事情有限。因此，命中前重视动作的帅气，而相对时长较长的命中后动作则细致地制作。第二点是与待机动作的衔接方式。为了不让攻击动作和待机动作的分界显得突兀，我们对动画曲线和动作的流程等进行了相当多的调整。
- original: プレイヤーが攻撃ボタンを押してからのテンポ感が重要だから、開始からヒットまでの尺は短いということでしょうか？
  role: question
  speaker: CGWORLD
  translation: 因为玩家按下攻击按钮后的节奏感很重要，所以从开始到命中的时长才短吗？
- original: そうです。プロジェクトごとに仕様は異なるので一概にそうとは言えませんが、『ポケモン S・V』の場合は短かったです。
  role: answer
  speaker: 米谷由贵
  translation: 是的。每个项目的规格不同，所以不能一概而论，但《宝可梦 朱·紫》的情况下是短的。
- original: CG映像の制作会社から移ってきた人は、必ず待機モーションに戻らなければいけないという仕様を知って驚かれる場合が多いですね。「どうして戻らなければいけないんですか？ ちがうポーズに遷移しても良いじゃないですか」と思うみたいです。
  role: answer
  speaker: 深谷卓
  translation: 从CG影像制作公司过来的人，在得知必须回到待机动作这一规格后，很多人会感到惊讶。他们似乎会想：“为什么必须回去呢？过渡到不同的姿势不也可以吗？”
- original: 当社に入った直後は私もそう思っていました（笑）
  role: answer
  speaker: 米谷由贵
  translation: 刚进公司时我也这么想（笑）。
- original: ニャローテの攻撃モーションから待機モーションへの遷移
  translation: 从蒂蕾喵的攻击动作到待机动作的过渡
- original: ヒットして離脱した後、待機に戻るまでの体重移動がしっかり表現されている。この動きが入ることで、攻撃と待機のモーションの切れ目が目立たなくなるという効果もある
  translation: 命中并撤回后，直到回到待机状态为止的重心转移都表现得非常扎实。加入这一动作后，攻击与待机动作之间的衔接也显得更加自然。
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/008.webp
  alt: 动画状态机专用工具界面截图：左侧为触发参数与开关列表，右侧为动画节点列表及下方密集的网状状态过渡关系图
  caption: 用于调整动画状态切换的专用工具作业界面。
- original: バトルが始まるとプレイヤーは自分のポケモンを斜め後ろから見続けることが多いですよね。退屈な画になったり、どのポケモンなのか見分けがつかなくなったりしそうで、難しいだろうと昔から思っています。
  role: question
  speaker: CGWORLD
  translation: 战斗开始后，玩家很多时候会一直从斜后方看着自己的宝可梦。我一直觉得这容易变成无聊的画面，或者难以分辨是哪只宝可梦，所以应该挺难的。
- original: 「正面から見たら良いけど、斜め後ろから見たときのシルエットが良くないから、腕をほんのちょっと下げましょう」といったやり取りを、モーション班では日常的にしています。プレイヤーが目にする機会の多い待機モーションは特に時間をかけて調整しており、360度、どの角度から見ても画になるモーションを心がけています。
  role: answer
  speaker: 米谷由贵
  translation: 在动作组里，日常会有这样的交流：“正面看没问题，但从斜后方看剪影不太好，所以手臂稍微放下来一点吧。”玩家看到机会较多的待机动作尤其花时间调整，我们注意做到360度无论从哪个角度看都上镜的动作。
- original: 映画の仕事でキャラクターを背後から映す場合は、正面から見た場合のデザインを崩してでも、背後の見映えを整えるといったことをよくやります。ゲームの場合は、どこから見ても破綻のないようにつくる必要があるのでしょうか？
  role: question
  speaker: CGWORLD
  translation: 在电影工作中，从背后拍摄角色时，经常会即使破坏正面看到的设计，也要把背后的观感调整好。游戏的话，是不是必须做到无论从哪个角度看都没有破绽呢？
- original: はい。ゲームでのカメラの切り替わりを意識して、どの角度から見ても整合性のとれたモーションを心がけています。ポケモンはシンプルなデザインなので、見る角度によってニュアンスが変わってしまうことが多々あって難しいですね。
  role: answer
  speaker: 深谷卓
  translation: 是的。我们会意识到游戏中镜头的切换，注意做出无论从哪个角度看都保持整合性的动作。宝可梦的设计很简洁，所以根据观看角度不同，感觉经常会发生变化，这很难处理。
- original: CG映像の制作会社から転職してきた直後はこの仕様に手こずりました。リードのチェックを受ける度に「この角度から見ると駄目ですね」と、脇の甘さを指摘されていました。
  role: answer
  speaker: 米谷由贵
  translation: 刚从CG影像制作公司跳槽过来时，我对这个规格很头疼。每次接受组长检查时，都会被指出“从这个角度看不行”，说我不够细致。
- original: ルービックキューブみたいな感じですよね（笑）。正面を直したら、反対側が破綻しちゃったりして、すごく難しそうです。
  role: question
  speaker: CGWORLD
  translation: 感觉就像魔方一样呢（笑）。修好了正面，另一面又出问题了，看起来非常难。
- original: そんな感じです（笑）。ポケモンの3Dアセットをつくる段階でゲームの仕様が固まっていて、カメラの演出も決まっていれば、そのカメラからの見映えを整えるだけでこと足ります。実際には必ずしもそうとは限らないので、360度からのチェックが必要になりますね。ただ、だいたいこの角度から映すだろうという予想はできるので、その角度からの見映えは入念にチェックします。例えば、特徴的なツノが見えるようにとか、しっかり動きが見えるようにといった調整をしています。
  role: answer
  speaker: 深谷卓
  translation: 就是那种感觉（笑）。如果在制作宝可梦3D资产的阶段游戏规格已经确定，镜头演出也定下来的话，只要把那个镜头下的观感调整好就够了。但实际上并不一定如此，所以需要从360度进行检查。不过，大致能预想到会从这个角度拍摄，所以会仔细检查那个角度下的观感。例如，调整到能看见特征性的角，或者能清楚看到动作等。
- original: 特に調整が難しかったのはどのポケモンですか？
  role: question
  speaker: CGWORLD
  translation: 特别难调整的是哪只宝可梦？
- original: 揺れものがいっぱい付いているポケモンは難しいですね。例えばクワッスの最終進化形のウェーニバルは羽の装飾が付いていて、シルエットがゴチャゴチャしがちで苦労しました。
  role: answer
  speaker: 米谷由贵
  translation: 带有大量摆动部件的宝可梦很难处理。比如润水鸭的最终进化形狂欢浪舞鸭带有羽毛装饰，轮廓容易显得杂乱，让我们费了不少功夫。
- original: 正面から見ても複雑なデザインなので、後ろから見た場合の調整はかなり難しそうですね。
  role: question
  speaker: CGWORLD
  translation: 从正面看设计就很复杂，从背面看时的调整想必相当困难吧。
- original: 何回も薄目で見て、シルエットを整理していきました。
  role: answer
  speaker: 米谷由贵
  translation: 我多次眯起眼睛审视，一点点梳理出清晰的轮廓。
- original: 揺れものも手付けですか？
  role: question
  speaker: CGWORLD
  translation: 摆动部件也是手动调帧制作的吗？
- original: 手付けです。シミュレーション用のスクリプトもありますが、ほとんど使っていません。自動化も試みてはみましたが、最終的には手で見映えを調整する必要があって、導入は見送りました。
  role: answer
  speaker: 深谷卓
  translation: 是手动制作的。虽然也有用于物理模拟的脚本，但几乎没用。我们也尝试过自动化，但最终仍需手工打磨视觉效果，所以没有采用。
- original: ウェルカモとウェーニバルの待機モーション
  translation: 涌跃鸭和狂欢浪舞鸭的待机动作
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/009.webp
  pair: start
  alt: 《宝可梦 朱·紫》对战画面：从斜后方视角呈现己方涌跃鸭面对迷你芙时的待机动作
  caption: 战斗中己方涌跃鸭的待机动作
- original: バトル時の自分のウェルカモの待機モーション
  translation: 战斗中己方涌跃鸭的待机动作
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/010.webp
  pair: end
  alt: 《宝可梦 朱·紫》对战画面：己方烈箭鹰视角下呈现对手涌跃鸭的正面待机动作
  caption: 战斗中对手涌跃鸭的待机动作
- original: バトル時の相手のウェルカモの待機モーション
  translation: 战斗中对手涌跃鸭的待机动作
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/011.webp
  pair: start
  alt: 《宝可梦 朱·紫》对战画面：从斜后方视角呈现己方狂欢浪舞鸭面对雪绒蛾时的待机动作
  caption: 战斗中己方狂欢浪舞鸭的待机动作
- original: バトル時の自分のウェーニバルの待機モーション
  translation: 战斗中己方狂欢浪舞鸭的待机动作
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/012.webp
  pair: end
  alt: 《宝可梦 朱·紫》对战画面：己方烈箭鹰视角下呈现对手狂欢浪舞鸭张开尾羽的正面待机动作
  caption: 战斗中对手狂欢浪舞鸭的待机动作
- original: バトル時の相手のウェーニバルの待機モーション
  translation: 战斗中对手狂欢浪舞鸭的待机动作
  hidden: true
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/013-s.webp
  pair: start
  alt: 黑底渲染的狂欢浪舞鸭 3D 待机姿态正面与左侧视图，展示展开的羽饰剪影
  caption: 狂欢浪舞鸭待机动作的正面与左侧剪影。
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/014-s.webp
  pair: end
  alt: 黑底渲染的狂欢浪舞鸭 3D 待机姿态背面与右侧视图，展示羽饰层次与轮廓整理效果
  caption: 从四个方向审视狂欢浪舞鸭的待机动作：团队仔细梳理了轮廓剪影，确保从任何角度看都足够上镜。
- type: image
  image: /assets/img/interviews/2023-04-20-interview-cgworld-2023-sv-making-2/015.webp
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
series_part: 2
---

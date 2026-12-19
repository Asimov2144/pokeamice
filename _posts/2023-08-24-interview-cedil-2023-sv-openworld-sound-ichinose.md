---
layout: interview-editorial
archive_type: interview_translation
interview_id: PKMN-0821
title: CEDiL 官方论文库［CEDEC 2023］：宝可梦世界的纵横音响——开放世界声音生态设计与动态音效工程实践
display_title: 宝可梦世界的纵横音响
dek: 基于《宝可梦 朱／紫》与《宝可梦传说 阿尔宙斯》的开发经验，介绍无现实生物存在的宝可梦世界中环境音与叫声的制作方法。
original_title: ポケモンの せかいを かけめぐる おと！ おんきょうデザインで ひろがる ぼうけんの すがた！ | CEDiL
date: '2023-08-24'
era_skin: '2023'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 声音设计
- 开放世界
- 环境音
- 叫声
- 调试优化
- CEDEC 2023
publication: CEDiL (CESA)（2023-08-24）
source_kind: conference_abstract
interviewer: CEDiL (CESA)
interviewee: GAME FREAK 音响开发团队、Connecteco 音效工程团队
translator: PokeAmice（DeepSeek逐段对照翻译）
original_lang: ja
original_lang_name: 日本語
translation_lang: zh-CN
source:
  title: ポケモンの せかいを かけめぐる おと！ おんきょうデザインで ひろがる ぼうけんの すがた！ | CEDiL
  url: https://cedil.cesa.or.jp/cedil_sessions/view/2819
  language: ja
  source_type: conference_abstract
original_link: https://cedil.cesa.or.jp/cedil_sessions/view/2819
summary: 本讲座分享在开放世界宝可梦作品中实现真实感环境音与叫声的设计思路，以及高效实现与调试优化的工程实践。讲演者来自GAME FREAK与Connecteco的音效团队。
entities:
  people: []
  works:
  - 宝可梦 朱／紫
  - 宝可梦传说 阿尔宙斯
workflow:
  fetch: archive-verified
  translation: deepseek-chat
  proofreading: aligned-verified
  published: imported
parallel_items:
- original: 2023年08月24日(木)13時30分〜14時30分
  translation: 2023年8月24日（周四）13:30～14:30
  role: narration
- original: レギュラーセッション(60分)
  translation: 常规会议（60分钟）
  role: narration
- type: heading
  level: 2
  original: プラットフォーム
  translation: 平台
- original: コンシューマ
  translation: 家用主机
  role: narration
- original: サウンドデザイナーとしての知識、経験 サウンドプログラマーとしての知識、経験が有るとスムーズに理解できるかと思います。
  translation: 具备声音设计师的知识与经验、声音程序员的知识与经验，理解起来会更加顺畅。
  role: narration
- type: heading
  level: 2
  original: 受講者が得られるであろう知見
  translation: 听众可获得的见解
- original: サウンドデザインで架空の世界にリアリティを与える表現の工夫と、デバッグ機能の活用について。
  translation: 通过声音设计赋予虚构世界真实感的表现手法，以及调试功能的活用。
  role: narration
- type: heading
  level: 2
  original: セッションの内容
  translation: 讲座内容
- original: 『ポケットモンスター スカーレット・バイオレット』および『Pokémon LEGENDS アルセウス』の開発に携わった経験をもとに、 一般の生物がいない「ポケモンの世界でのリアル」な環境音と鳴き声の制作方法について紹介します。 広大な冒険の世界を埋め尽くす環境音の実装を効率化するための施策や、ポケモンの鳴き声表現の発展、各種デバッグ機能や最適化についても解説します。
  translation: 基于参与开发《宝可梦 朱／紫》及《宝可梦传说 阿尔宙斯》的经验，介绍在没有一般生物存在的“宝可梦世界”中，制作真实感环境音与叫声的方法。讲解为高效实现填满广阔冒险世界的环境音而采取的措施、宝可梦叫声表现的发展，以及各类调试功能与优化。
  role: narration
- original: ※資料のダウンロードには ログイン が必要です。
  translation: ※下载资料需要登录。
  role: narration
- type: heading
  level: 2
  original: 講演者プロフィール
  translation: 讲演者简介
- original: 1993年株式会社ゲームフリーク入社。ポケモンシリーズにおいてサウンドデザイナーとして、ポケットモンスター金銀から現在まで鳴き声や楽曲を制作している。その他、好きな競馬とカードゲームのソリティアを合わせた「ソリティ馬」の企画発案、プランニング、サウンドに携わる等。
  translation: 1993年入职GAME FREAK株式会社。在宝可梦系列中担任声音设计师，从《宝可梦 金／银》至今一直制作叫声与乐曲。此外，还参与了结合喜欢的赛马与纸牌游戏接龙的《赛马接龙》的企划提案、规划与声音工作等。
  role: narration
- type: heading
  level: 2
  original: 《講演者からのメッセージ》
  translation: 《来自讲演者的留言》
- original: 2Dのドット絵から始まったポケモンの世界も、今やオープンワールドに進化しました。ここでは実在の虫や鳥の鳴き声が聴こえてくることはありません。このファンタジーの世界で、リアルにポケモンが生きているのだという事を感じていただくために、鳴き声や環境音をどう演出しているか？をご案内いたします。
  translation: 从2D像素图起步的宝可梦世界，如今已进化到开放世界。在这里听不到现实中的虫鸣鸟叫。为了让您感受到这个幻想世界中宝可梦真实地生活着，我们将介绍如何设计叫声与环境音。
  role: narration
- original: 1985年東京都出身。 大学在学中にビクターエンタテインメントより【livetune】名義でデビュー。 ボーカロイド楽曲で世界初のメジャーアルバムをリリース。 洗足学園音楽大学を主席卒業後、 株式会社カプコンにサウンドデザイナーとして入社。 2017年1月6日、株式会社コネクテコを設立。 また、同年4月より洗足学園音楽大学にてサウンドデザインの講師を務める。
  translation: 1985年出生于东京都。大学在读期间以【livetune】名义从Victor Entertainment出道。发行了使用VOCALOID乐曲的世界首张主流专辑。以首席毕业于洗足学园音乐大学后，作为声音设计师入职CAPCOM株式会社。2017年1月6日创立Connecteco株式会社。同年4月起在洗足学园音乐大学担任声音设计讲师。
  role: narration
- original: ポケットモンスターの世界に本当に入り込んだようなサウンドデザインを目指しました！ 当セッションをご覧頂けましたら、ぜひゲームもプレイして体験してみて下さいね。 肩ひじ張らずリラックスして聞いていただけたらと思います。
  translation: 我们以打造仿佛真正进入宝可梦世界般的声音设计为目标！如果您观看了本讲座，也请务必游玩游戏亲身体验。希望大家能放松心情、不必拘谨地聆听。
  role: narration
- type: heading
  level: 2
  original: サウンドプログラマー
  translation: 声音程序员
- original: 株式会社スクウェア・エニックス在籍時にサウンドプログラマーとして内製サウンドエンジンの音楽制御システム開発を担当。 CEDEC2016にて講演「ゲームにおけるインタラクションのための音楽技術「MAGI」～瞬間、波形、重ねて～」 GDC2017にて講演「Epic AND Interactive Music in FINAL FANTASY XV」 その後独立し、フリーランスのサウンドプログラマーとして株式会社ゲームフリーク開発の「Pokémon LEGENDS アルセウス」および「ポケットモンスター スカーレット・バイオレット」に携わる。 ゲームと音楽の融合を目指し、インタラクティブミュージックの研究やインディーゲームの開発を行っている。
  translation: 在株式会社Square Enix任职期间，作为声音程序员负责自研声音引擎的音乐控制系统开发。在CEDEC2016发表演讲《游戏交互音乐技术“MAGI”～瞬间、波形、叠加～》，在GDC2017发表演讲《Epic AND Interactive Music in FINAL FANTASY XV》。之后独立，作为自由职业声音程序员参与GAME FREAK株式会社开发的《宝可梦传说 阿尔宙斯》及《宝可梦 朱／紫》。致力于游戏与音乐的融合，进行交互音乐研究及独立游戏开发。
  role: narration
- original: 広大なオープンワールドとなったポケットモンスターの世界に対するサウンド実装・デバッグを効率化するため、さまざま工夫を盛り込みました。 サウンドは目に見えない分、位置情報の視覚化や時系列の視覚化が重要になってきます。 サウンドプログラマの工夫でサウンドデザインの可能性が大きく広がるので、参考にしていただければ幸いです。
  translation: 为了高效实现和调试面向广阔开放世界的宝可梦世界的声音，我们融入了多种巧思。声音是看不见的，因此位置信息的可视化和时间序列的可视化尤为重要。声音程序员的巧思能大幅拓展声音设计的可能性，希望能供大家参考。
  role: narration
---

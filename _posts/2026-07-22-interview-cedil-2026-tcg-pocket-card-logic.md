---
layout: interview-editorial
archive_type: interview_translation
interview_id: PKMN-0822
title: CEDiL 官方论文库［CEDEC 2025］：支撑《Pokémon TCG Pocket》稳定对战实现的卡牌逻辑基础设计——附三种代码生成技术
display_title: 《Pokémon TCG Pocket》卡牌逻辑基础设计
dek: 介绍《Pokémon TCG Pocket》中约500种卡牌逻辑的长期运营基础设计，以及三种代码生成技术的应用。
original_title: Pokémon TCG Pocket の安定したバトル実装を支えるカードロジック基盤設計 ～３種のコード生成技術を添えて～ | CEDiL
date: '2026-07-22'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 卡牌逻辑
- 代码生成
- 数字卡牌游戏
- C#
- 长期运营
publication: CEDiL (CESA)（2026-07-22）
source_kind: conference_abstract
interviewer: CEDiL (CESA)
interviewee: DeNA 游戏客户端工程师（2021届新卒）
translator: PokeAmice（DeepSeek逐段对照翻译）
original_lang: ja
original_lang_name: 日本語
translation_lang: zh-CN
source:
  title: Pokémon TCG Pocket の安定したバトル実装を支えるカードロジック基盤設計 ～３種のコード生成技術を添えて～ | CEDiL
  url: https://cedil.cesa.or.jp/cedil_sessions/view/3259
  language: ja
  source_type: conference_abstract
original_link: https://cedil.cesa.or.jp/cedil_sessions/view/3259
summary: 本演讲分享数字卡牌游戏（DCG）类型中，大量固有逻辑实体在复杂规则下相互干涉的课题，以及卡牌逻辑实现基础的设计与运用经验。并深入探讨Incremental Source Generator、custom protoc plugin、补完字符串处理器三项技术要素。
entities:
  people: []
  works:
  - Pokémon TCG Pocket
workflow:
  fetch: archive-verified
  translation: deepseek-chat
  proofreading: aligned-verified
  published: imported
parallel_items:
- original: 2026年07月22日(水)18時00分〜19時00分
  translation: 2026年7月22日（周三）18:00～19:00
  role: narration
- original: レギュラーセッション(60分)
  translation: 常规会议（60分钟）
  role: narration
- original: '- C# のコーディング経験がある方 - DCG のカードロジック設計に興味がある方 - C# コードの自動生成に興味がある方 - C# の文字列補完の深淵を覗きたい方 ※ Unity の知識は不要です'
  translation: '- 有C#编程经验的人 - 对DCG卡牌逻辑设计感兴趣的人 - 对C#代码自动生成感兴趣的人 - 想窥探C#字符串补完深渊的人 ※无需Unity知识'
  role: narration
- type: heading
  level: 2
  original: 受講者が得られるであろう知見
  translation: 听众将获得的见解
- original: '- DCG 類型のゲーム開発における、大規模・長期運営に耐えうるカード固有ロジック群の基盤設計事例 - Incremental Source Generator および custom protoc plugin の大規模運営タイトルにおける活用事例 - C# 10 で追加された補完文字列ハンドラのカスタム実装の（黒魔術的）活用事例'
  translation: '- DCG类型游戏开发中，能够承受大规模长期运营的卡牌固有逻辑群的基础设计案例 - Incremental Source Generator及custom protoc plugin在大规模运营作品中的活用案例 - C# 10新增的补完字符串处理器的自定义实现（黑魔法式）活用案例'
  role: narration
- type: heading
  level: 2
  original: セッションの内容
  translation: 会议内容
- original: 『Pokémon TCG Pocket』はリリース以降、膨大な数のカードを追加し続けています。 これらが持つバトルにおける効果や固有のダメージ計算処理（以下、カードロジック）は、パラメータ差異を除いても約500種類に及び、今後も留まることなく増加していきます。 通常、固有ロジックの増加は保守コストや学習コストの増大を招きますが、本作では独自のコーディング基盤を設計することで、長期運営における高い開発効率と堅牢性を両立しています。 本セッションでは、複雑なルール体系の上で固有ロジックを持つ大量のエンティティが干渉し合う「デジタルカードゲーム（DCG）」類型特有の課題に対し、我々がいかにカードロジック実装基盤を設計・運用して対応してきたかを、ひとつの解決方針としてご紹介します。 また、その裏側を支える以下の3つの技術要素についてもサブトピックとして掘り下げます。 - Incremental Source Generator による、メソッドを起点とする関連メソッドチェーンの自動生成 - Protocol Buffers + custom protoc plugin による、通信スキーマをもとにした基盤実装の自動生成 - 補完文字列ハンドラのカスタム実装による C# string のテンプレートエンジン化 コード自動生成を用いたエンバグリスク・レビューコストの低減は、DCG に限らず様々なゲーム開発において有用なアプローチです。 大規模タイトルにおけるひとつの活用事例として、皆様のご参考となれば幸いです。
  translation: 《Pokémon TCG Pocket》自发布以来，持续添加了大量卡牌。这些卡牌在对战中的效果及固有伤害计算处理（以下简称卡牌逻辑），即使排除参数差异也达到约500种，且今后仍将不断增加。通常，固有逻辑的增加会导致维护成本和学习成本上升，但本作通过设计独特的编码基础，实现了长期运营中高开发效率与健壮性的兼顾。本演讲将介绍，面对复杂规则体系下大量拥有固有逻辑的实体相互干涉的“数字卡牌游戏（DCG）”类型特有课题，我们如何设计并运用卡牌逻辑实现基础来应对，作为一项解决方案。此外，还将作为子主题深入探讨支撑其背后的以下三项技术要素。 - 通过Incremental Source Generator，以方法为起点自动生成相关方法链 - 通过Protocol Buffers + custom protoc plugin，基于通信模式自动生成基础实现 - 通过补完字符串处理器的自定义实现，将C# string模板引擎化 利用代码自动生成降低引入bug的风险和审查成本，不仅是DCG，在各种游戏开发中都是有效的方法。作为大规模作品中的一个活用案例，希望能对大家有所参考。
  role: narration
- original: ※資料のダウンロードには ログイン が必要です。
  translation: ※下载资料需要登录。
  role: narration
- type: heading
  level: 2
  original: 講演者プロフィール
  translation: 演讲者简介
- original: ゲームクライアントエンジニア
  translation: 游戏客户端工程师
  role: narration
- original: 21新卒として株式会社ディー・エヌ・エーに入社。 現在は Pokémon Trading Card Game Pocket のバトル班テックリードを務めている。
  translation: 作为2021届新卒入职株式会社DeNA。目前担任Pokémon Trading Card Game Pocket对战组技术负责人。
  role: narration
- type: heading
  level: 2
  original: 《講演者からのメッセージ》
  translation: 《来自演讲者的留言》
- original: ドメイン知識の差、経験の差、今日はなんか眠い――様々な要因で人間や LLM の出力はブレて、バグを生みます。 バグが生まれるのは仕方がない、しかしそれを世に出してはならない。そのための検査・修正を人間や LLM がやるとどうなるか？ そう、バグを生みます。 ゆえに決定論的コード生成や、不具合を静的解析可能な設計が重要視されるわけです。 ……待てよ、そもそも仕様をコード化する過程がなければバグは生まれないのでは？ そんな夢物語を現実に落とし込んだ話をします。
  translation: 领域知识的差异、经验的差异、今天有点困——各种因素导致人类和LLM的输出波动，从而产生bug。产生bug是无可奈何的，但绝不能将其公之于世。为此，如果由人类或LLM进行检查和修正会怎样？没错，会产生bug。因此，确定性代码生成和可静态分析缺陷的设计才备受重视。……等等，そもそも如果没有将规格代码化的过程，bug不就不会产生了吗？我将讲述把这个梦想变为现实的故事。
  role: narration
---

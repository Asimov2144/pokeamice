---
layout: interview-editorial
archive_type: interview_translation
interview_id: PKMN-0820
title: AUTOMATON 深度技术特写：GAME FREAK 研发专家与东京大学教授联合发表次世代轻量化水体物理模拟新算法
display_title: GAME FREAK 与东大教授发表水体模拟新算法
dek: GAME FREAK 程序员成田史弥与东京大学教授金井崇在 Pacific Graphics 2026 发表论文，提出在维持水面视觉品质的同时降低计算负荷的新水体模拟方法。
original_title: ゲームフリーク社員と東大教授が「水表現を美しいまま軽くする新技術」発表。計算負荷だけごっそり削減、水シミュレーション高速化
date: '2026-10-22'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 水体模拟
- 计算机图形学
- GAME FREAK
- 东京大学
- 技术论文
- 游戏开发
publication: AUTOMATON（2026-10-22）
source_kind: media_feature
interviewer: AUTOMATON
interviewee: 成田史弥、金井崇
translator: PokeAmice（DeepSeek逐段对照翻译）
original_lang: ja
original_lang_name: 日本語
translation_lang: zh-CN
source:
  title: ゲームフリーク社員と東大教授が「水表現を美しいまま軽くする新技術」発表。計算負荷だけごっそり削減、水シミュレーション高速化
  url: https://automaton-media.com/articles/newsjp/20261022-475027/
  language: ja
  source_type: media_feature
original_link: https://automaton-media.com/articles/newsjp/20261022-475027/
summary: 论文提出 Extended Quadtree Tall Cells 方法，整合 Quadtree Tall Cells 与 Adaptive Optical Layers 两种技术，在雨景等场景中实现约 1.5 倍整体加速。研究同时指出该方法在浅水等场景存在局限，并展望了在游戏开发工作流中的应用可能。
entities:
  people:
  - 成田史弥
  - 金井崇
  works:
  - 宝可梦 风与浪
workflow:
  fetch: archive-verified
  translation: deepseek-chat
  proofreading: aligned-verified
  published: imported
parallel_items:
- original: '10月6日にシンガポールで開催された国際会議「Pacific Graphics 2026」にて、ゲームフリークのプログラマーである成田史弥氏と東京大学大学院総合文化研究科教授の金井崇氏による論文「 Beyond Horizontal Refinement: Extending Quadtree Tall Cells with Adaptive Optical Layers 」が発表された。本研究は、液体のシミュレーションにおいて、見た目の品質を維持しながら計算負荷を減らすことを目指すものとなっている。'
  translation: '10月6日在新加坡举行的国际会议“Pacific Graphics 2026”上，GAME FREAK 程序员成田史弥与东京大学研究生院综合文化研究科教授金井崇发表了论文《Beyond Horizontal Refinement: Extending Quadtree Tall Cells with Adaptive Optical Layers》。本研究旨在液体模拟中维持视觉品质的同时减少计算负荷。'
  role: narration
- original: まず背景として、CGの液体シミュレーションの分野では、「格子法」と「粒子法」、そしてそれらを組み合わせたハイブリッド型の手法などが用いられている。「FLIP（Fluid-Implicit-Particle）」や「APIC（Affine Particle-in-Cell）」などのハイブリッド型によって精細な液体表現が可能となってきた一方で、大規模かつ高解像度のシミュレーションでは、圧力計算などによる負荷が課題となっている。
  translation: 首先作为背景，CG 液体模拟领域采用“格子法”与“粒子法”，以及将两者结合的混合型方法等。通过“FLIP（Fluid-Implicit-Particle）”和“APIC（Affine Particle-in-Cell）”等混合型方法，精细的液体表现成为可能，但大规模且高分辨率的模拟中，压力计算等带来的负荷成为课题。
  role: narration
- original: そして今回の研究の出発点となっているのが、2006年に登場した「Tall Cell」だ。格子を構成する各区画はセルとも呼ばれるが、この手法では水面付近には細かな格子を維持しつつ、水の深い部分にTall Cell（縦長セル）を用いることで計算コストを減らすことができる。そして成田氏らはこれをベースに、その場所の複雑さに応じて水平方向の格子の細かさを変える「Quadtree Tall Cells」と呼ばれる手法を2025年に発表。さらに同氏は2026年に金井氏とともに、水面付近を細かく計算する層の厚さを、水の動きにあわせて変化させる「Adaptive Optical Layers」を発表していた。
  translation: 而本次研究的出发点，是2006年出现的“Tall Cell”。构成格子的各个区划也称为单元，该方法在水面附近维持细密格子的同时，在水深部分使用 Tall Cell（纵长单元），从而减少计算成本。成田等人以此为基础，于2025年发表了根据该处复杂度改变水平方向格子细密度的“Quadtree Tall Cells”方法。此外，成田于2026年与金井共同发表了根据水的运动变化水面附近精细计算层厚度的“Adaptive Optical Layers”。
  role: narration
- original: ただしQuadtree Tall Cellsには、水面の広い範囲に細かな形状や高周波の振動が存在するケースで効率化の効果が下がるという弱点が存在。もう一方のAdaptive Optical Layersでも、層の厚さを決める評価関数の値が格子の解像度や空間の大きさに影響されやすいという弱点があった。
  translation: 然而 Quadtree Tall Cells 存在弱点：在水面大范围存在精细形状或高频振动的情况下，效率化效果会下降。另一方面，Adaptive Optical Layers 也存在弱点：决定层厚度的评价函数值容易受格子分辨率和空间大小影响。
  role: narration
- type: heading
  level: 2
  original: 最新研究を合体させた新手法
  translation: 融合最新研究的新方法
- original: これを踏まえ、本研究ではこれら2つの手法を統合し、それぞれの課題の解決を目指す「Extended Quadtree Tall Cells」と呼ばれる新たな手法を提案している。すなわち、Quadtree Tall Cellsの格子の上にAdaptive Optical Layersを実装する手法だ。加えて、層の厚みの急激な変化によって数値的な不安定さが生じるのを避けるため、縦長セルの高さ情報を表すハイトフィールドに対して、空間的な平滑化処理をおこなっている。
  translation: 基于此，本研究提出了一种旨在解决各自课题、整合上述两种方法的新方法“Extended Quadtree Tall Cells”。即在 Quadtree Tall Cells 的格子上实现 Adaptive Optical Layers 的方法。此外，为避免层厚度的急剧变化导致数值不稳定，对表示纵长单元高度信息的高度场进行了空间平滑处理。
  role: narration
- original: また、評価関数が解像度や空間の大きさに依存する問題に対しては、水底から水面まで縦方向に積分した評価値を、計算空間全体の高さで割って「正規化」する式を導入。そのほか、静止した物体の周囲を通常の細かな格子に戻すことなく縦長セルのまま物体の境界を扱えるように、圧力計算の仕組みを拡張している。
  translation: 另外，针对评价函数依赖分辨率和空间大小的问题，引入了将从水底到水面纵向积分的评价值除以计算空间整体高度进行“归一化”的公式。此外，为在不将静止物体周围恢复为普通细密格子的情况下、以纵长单元处理物体边界，扩展了压力计算机制。
  role: narration
- original: 検証では、通常のベンチマークに加え、Quadtree Tall Cells単体では高速化に限界があったさまざまなシーンで比較をおこなっている。たとえば、多数の水滴によって広い範囲に細かな波が生じる雨のシーンでは、見た目を顕著に損なうことなく、計算時間を短縮しつつセル数を削減することに成功。ほかにも、水を注ぎ続けるシーンでは、均一な大きさのセルを使う従来手法だと、計算時間が水位の上昇とともに増える一方で、Quadtree Tall CellsとExtended Quadtree Tall Cellsはともに計算時間をほぼ一定に維持。そのうえで、Extended Quadtree Tall Cellsではさらに層の厚さを調整することで、追加の高速化を実現している。
  translation: 在验证中，除常规基准测试外，还在 Quadtree Tall Cells 单独使用时加速效果有限的多种场景中进行了比较。例如，在大量水滴于大范围产生细密波纹的雨景中，成功在未显著损害视觉效果的情况下缩短计算时间并减少单元数。此外，在持续注水的场景中，使用均匀大小单元的传统方法计算时间随水位上升而增加，而 Quadtree Tall Cells 与 Extended Quadtree Tall Cells 均能将计算时间维持在大致恒定。在此基础上，Extended Quadtree Tall Cells 通过进一步调整层厚度，实现了额外加速。
  role: narration
- original: 一方で、柱や斜面を含むダムの決壊シーンなど、従来のQuadtree Tall Cellsでも十分に効率化できているために、追加の高速化幅が小さなケースもあった。Extended Quadtree Tall Cellsは、水面の広い範囲に細かな特徴が存在する場合に追加の高速化の効果が特に大きく、成田氏らは雨を含む3つのテストシーンで、Quadtree Tall Cellsと比べて圧力計算で約2.5倍～3.0倍、シミュレーション全体では約1.5倍の高速化を報告している。
  translation: 另一方面，在包含柱子和斜面的溃坝场景等中，由于传统 Quadtree Tall Cells 已能充分效率化，额外加速幅度较小的情况也存在。Extended Quadtree Tall Cells 在水面大范围存在精细特征时额外加速效果尤为显著，成田等人报告称，在包含雨景在内的3个测试场景中，与 Quadtree Tall Cells 相比，压力计算约加速2.5倍至3.0倍，整体模拟约加速1.5倍。
  role: narration
- type: heading
  level: 2
  original: ただし改善の余地も
  translation: 但仍有改善余地
- original: ただし、論文中ではExtended Quadtree Tall Cellsの限界も紹介されている。水の動きが落ち着いた場面では、層の構築に伴う追加負荷は小さい一方で、計算時間は少し長くなるケースがあるという。また、注水するシーンで水が浅いときには、正規化した評価関数が必要な層の厚さを過小評価し、見た目にわずかな差が生じる場合があるという。その差は水位が上がった際には無視できる程度ではありつつ、正規化の方法には改善の余地があるとしている。ちなみに、セル数を削減する効果がある一方、今回の実装では最高解像度の格子もメモリ上に確保しており、メモリ消費は増えるそうだ。
  translation: 不过，论文中也介绍了 Extended Quadtree Tall Cells 的局限。在水流平稳的场景中，构建层带来的额外负荷较小，但计算时间有时会略微变长。此外，在注水场景中水位较浅时，归一化后的评价函数可能低估所需层厚度，导致视觉上出现细微差异。该差异在水位上升后可忽略不计，但归一化方法仍有改善余地。顺便一提，虽然具有减少单元数的效果，但本次实现中最高分辨率的格子也保留在内存中，内存消耗会增加。
  role: narration
- original: 液体のシミュレーションにおいて、水面の見た目の品質と処理速度の両立を目指す今回の研究。場面によって効果は異なるものの、一部のシーンでは高速化を実現できるようだ。成田氏らは今後の課題として、層を構築する際の追加の負荷の削減や、より複雑な液体と固体の相互作用への対応などを挙げている。
  translation: 本次研究旨在液体模拟中兼顾水面视觉品质与处理速度。虽然效果因场景而异，但在部分场景中可实现加速。成田等人将减少构建层时的额外负荷、应对更复杂的液体与固体相互作用等列为今后课题。
  role: narration
- original: ところで、成田氏が所属するゲームフリークは『ポケットモンスター』シリーズの開発元としても知られる。同社が開発するシリーズ完全新作『ポケットモンスター ウインド・ウェーブ』は2027年に発売予定。同作では、広大な海をもつ新たな地方が舞台となることが明かされている。ただし、今回の論文内で実験として扱っているのは、ゲーム内の水表現の用途で用いられるようなリアルタイムでのシミュレーションではなく、1ステップあたり十数秒程度かかる高精細なシミュレーションとなっている。そのため直接的な関連性は薄いとみられるものの、将来的にはゲーム開発のなんらかのワークフローに活かされる未来もあるのかもしれない。
  translation: 顺便一提，成田所属的 GAME FREAK 也以《宝可梦》系列开发方而闻名。该公司开发的系列完全新作《宝可梦 风与浪》计划于2027年发售。已公布该作将以拥有广阔海洋的新地区为舞台。不过，本次论文中作为实验处理的并非游戏内水表现所用的实时模拟，而是每步耗时约十几秒的高精细模拟。因此虽被认为直接关联性较弱，但未来或许有可能应用于游戏开发的某种工作流程中。
  role: narration
- original: 【UPDATE 2026/10/23 9:45】 実験がリアルタイムでの動作を前提としたものではない点について本文を修正
  translation: 【更新 2026/10/23 9:45】已修正正文中关于实验并非以实时运行为前提的表述。
  role: narration
---

---
layout: interview-editorial
archive_type: interview_translation
title: CEDEC 2026：《宝可梦传说 Z-A》Kubernetes×Windows 容器 CI/CD 构建实例（GAME FREAK 髙山玲央名）
display_title: 《宝可梦传说 Z-A》CI/CD 容器化实践
dek: GAME FREAK 讲述将《宝可梦》系列 CI/CD 从公有云 VM 迁移到 Kubernetes 与 Windows 容器的历程。
original_title: 『Pokémon LEGENDS Z-A』におけるKubernetes × Windowsコンテナを活用したCI/CDの構築事例
date: '2026-07-22'
era_skin: '2026'
categories:
- 访谈翻译
- 翻译
- 访谈整理
tags:
- 技术专题
- CEDEC 2026
- 讲演资料
- CEDiL
- 髙山玲央名
- Game Freak
publication: CEDEC 2026 講演資料（CEDEC Digital Library）
source_kind: technical_report
article_kind: slide_deck
author: 髙山玲央名
interviewer: CEDEC 2026
interviewee: 髙山玲央名
organization: 株式会社ゲームフリーク
translator: PokeAmice（对照日文原件逐页译校）
original_lang: ja
translation_lang: zh-CN
source:
  title: 『Pokémon LEGENDS Z-A』におけるKubernetes × Windowsコンテナを活用したCI/CDの構築事例
  url: https://cedil.cesa.or.jp/cedil_sessions/view/3341
  language: ja
  source_type: conference_slides
  file: 『Pokémon LEGENDS Z-A』におけるKubernetes × Windowsコンテナを活用したCI_CDの構築事例.pdf
  access: CEDiL 免费注册后可下载
original_link: https://cedil.cesa.or.jp/cedil_sessions/view/3341
hero_image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-01.webp
summary: 过去《宝可梦》系列的 CI/CD 依赖公有云 Windows Server 虚拟机，存在环境更新繁琐、状态难以保障、费用高昂与运行时间受限等问题。在《宝可梦传说 Z-A》开发中，团队引入 Kubernetes 与 Windows 容器，实现按作业需求自动扩缩容、环境代码化与安全隔离，并克服容器镜像拉取耗时、网络稳定性及网络费用翻倍等导入难题，最终稳定运维至发售并显著改善了原有瓶颈。
session_abstract: |-
  過去のポケモンシリーズの開発ではCI/CDをパブリッククラウドの仮想マシン(Windows Server)で構築していましたが、費用とビルド環境の並列化で課題がありました。
  2025年10月16日に全世界同時発売した『Pokémon LEGENDS Z-A』の開発ではこれらの課題を解決するため、CI/CDにKubernetesとWindowsコンテナを導入しました。
  Windowsコンテナを活用した事例は少なく、いろいろな試行錯誤がありましたが、リリースまで運用し、当初の課題を改善することができました。
  本セッションでは、CI/CDにKubernetesを導入することのメリット・デメリット、Windowsコンテナを導入する上で直面した課題とその課題をどのように乗り越えたかを事例としてご紹介します。
session_abstract_zh: 过去《宝可梦》系列的开发中，CI/CD 搭建在公有云虚拟机（Windows Server）上，在费用与构建环境并行化方面存在课题。在 2025 年 10 月 16 日全球同步发售的《宝可梦传说 Z-A》开发中，为解决这些课题，我们在 CI/CD 中引入了 Kubernetes 与 Windows 容器。活用 Windows 容器的实例并不多，过程中经历了诸多试错，但我们一路稳定运维到了发售，改善了当初的课题。本场讲演将以实例形式介绍在 CI/CD 中引入 Kubernetes 的优缺点、引入 Windows 容器时直面的课题，以及我们如何克服这些课题。
speakers:
- name: 髙山玲央名
  org: 株式会社ゲームフリーク
  dept: 研究開発部
  role: プログラマ
entities:
  people:
  - 髙山玲央名
  works:
  - Pokémon LEGENDS Z-A
  organizations:
  - 株式会社ゲームフリーク
workflow:
  fetch: cedil-pdf
  translation: deepseek-chat
  proofreading: manual-verified
  published: draft
parallel_items:
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-01.webp
  alt: CEDEC 2026 讲演封面幻灯片，黑底配红蓝橙几何色块，白色标题写有《宝可梦传说 Z-A》基于 Kubernetes 与 Windows 容器的 CI/CD 构建实例，右下标注 GAME FREAK 髙山玲央名
- original: |-
    『Pokémon LEGENDS Z-A』における
    Kubernetes × Windowsコンテナ
    を活用したCI/CDの構築事例
    株式会社ゲームフリーク 髙山 玲央名
  translation: |-
    《宝可梦传说 Z-A》中
    利用 Kubernetes × Windows 容器
    构建 CI/CD 的实例

    株式会社 GAME FREAK 髙山玲央名
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-02.webp
  alt: 讲演须知幻灯片，列出可拍照与发社交平台、设有 Ask the Speaker 环节及计划在 CEDiL 公开资料，下方配有绿色相机“摄影 OK”与橙色对话气泡“社交平台投稿 OK”图标
- original: |-
    本講演について
    - 撮影・SNS投稿はOKです
    - Ask the Speakerの場を設けております
    - 資料はCEDiLに公開を予定しています
  translation: |-
    关于本讲演

    - 可以拍照和发社交平台
    - 设有 Ask the Speaker 环节
    - 资料计划在 CEDiL 上公开
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-03.webp
  alt: 引言幻灯片，分三条说明将《宝可梦》系列 CI/CD 构建环境从公有云虚拟机迁移至 Kubernetes Windows 容器的背景，底部蓝框注明本讲演以 Z-A 简称《宝可梦传说 Z-A》
- original: |-
    はじめに
    - 本講演では、『ポケットモンスター』シリーズ開発のCI/CD ビルド環境を
    パブリッククラウドの仮想マシン(VM)からWindowsコンテナ(Kubernetes)に移行し
    た話をします。

    - Windowsコンテナに移行した経緯、移行する上で直面した課題、実際に移行して
    得られた成果をお伝えできればと思います。

    - Windowsコンテナは機能としては2016年にリリースされたものの、実践的な事例は
    決して多くありませんので、1つの参考になれば幸いです。

    本講演では、表記の都合により『Pokémon LEGENDS Z-A』をZ-Aと略記します。
  translation: |-
    引言

    - 本讲演将介绍将《宝可梦》系列开发的 CI/CD 构建环境从公有云虚拟机（VM）迁移至 Windows 容器（Kubernetes）的经历。
    - 希望向大家分享迁移到 Windows 容器的经过、迁移中遇到的课题以及实际迁移后取得的成果。
    - Windows 容器虽早在 2016 年就已发布，但实战案例并不算多，希望能为大家提供一份参考。

    本讲演中，为表述方便，将《宝可梦传说 Z-A》简称为 Z-A。
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-04.webp
  alt: 讲者自我介绍幻灯片，列出髙山玲央名 2020 年作为构建工程师加入 GAME FREAK 研究开发部环境组及负责开发基础设施改善、安全强化与成本优化的履历
- original: |-
    - 所属：研究開発部 環境セクション
    - 2020年 ビルドエンジニアとしてゲームフリークに入社
    - 『ポケットモンスター』シリーズ開発のCI/CD構築やツール開発に横断的に携わる
    - 現在は主に開発インフラのサービスレベル改善・セキュリティ強化・コスト最適化を担当
    自己紹介 ／ 髙山 玲央名
  translation: |-
    自我介绍 ／ 髙山玲央名

    - 所属：研究开发部 环境组
    - 2020 年作为构建工程师入职 GAME FREAK
    - 横向参与《宝可梦》系列开发的 CI/CD 构建与工具开发
    - 目前主要负责开发基础设施的服务水平改善、安全强化与成本优化
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-05.webp
  alt: 讲演目录幻灯片，列举四章结构：Z-A 之前的 CI/CD 构建环境介绍与课题、采用 Windows 容器与 Kubernetes 的理由、导入时的课题与对策、导入成果与总结
- original: |-
    目次
    1. Z-A以前のCI/CD ビルド環境の紹介と課題
    2. WindowsコンテナとKubernetesを採用した理由
    3. 導入時の課題と対策 ／ 4. 導入成果・まとめ
  translation: |-
    目录

    1. Z-A 之前的 CI/CD 构建环境介绍与课题
    2. 采用 Windows 容器与 Kubernetes 的理由
    3. 导入时的课题与对策
    4. 导入成果·总结
- type: heading
  level: 2
  original: Z-A以前のCI/CD ビルド環境の紹介
  translation: Z-A 之前的 CI/CD 构建环境介绍
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-07.webp
  alt: Z-A 之前 CI/CD 构建环境示意图，左侧展示 GitLab CI 下按项目 A、项目 B 与引擎开发团队划分的约 90 台 Windows VM 节点池，右侧说明使用 Azure Windows VM 且仅在工作时间运行，底部绿框注明必须使用 Windows 环境
- original: |-
    CI/CDにおけるビルド環境 (Z-A以前)

    GitLab CI
    - CI/CDツールにはGitLab CIを利用
    - GitLab Runner(ビルドエージェント)には
    AzureのWindows VMを利用
    - Windows VMのプールはプロジェクト毎に分
    離し、全プロジェクト合計で約90台
    - 費用削減のためにWindows VMは営業時間
    のみ稼働 ／ Windows VM ／ Windows VM ／ Windows VM
    ．．．
    プロジェクトA ／ Windows VM ／ Windows VM ／ Windows VM
    ．．．
    プロジェクトB ／ Windows VM ／ Windows VM ／ Windows VM
    ．．．
    エンジン開発チーム
    約90台のWindows VM
    開発環境とプラットフォームの要件でWindows
    のビルド環境が必須
  translation: |-
    CI/CD 中的构建环境（Z-A 之前）

    GitLab CI
    - CI/CD 工具使用 GitLab CI
    - GitLab Runner（构建代理）使用 Azure 的 Windows VM
    - Windows VM 池按项目分离，所有项目合计约 90 台
    - 为削减成本，Windows VM 仅在工作时间运行

    ［节点池示意图］项目 A（Windows VM…）｜项目 B（Windows VM…）｜引擎开发团队（Windows VM…）——合计约 90 台 Windows VM
    因开发环境与平台要求，必须使用 Windows 构建环境
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-08.webp
  alt: Z-A 之前混合云构建架构图，展示办公据点的 GitLab 服务器经专网与互连据点路由器，分别通过 Direct Connect 连接 AWS（CodeArtifact、Amazon S3）与通过 ExpressRoute 连接 Azure Virtual Machine Scale Sets 中的 Windows VM 构建节点
- original: |-
    CI/CDにおけるビルド環境 (Z-A以前)

    Azure
    Virtual Machine
    Scale Sets
    GitLab Runner（Windows VM）

    VM ／ VM ／ VM ／ … ／ スケジュール設定で台数を増減
    事前作成したビルド用マシンイメージで起動
    AWS ／ CodeArtifact ／ ライブラリ ／ パッケージ管理 ／ Amazon S3 ／ ビルド成果物の管理 ／ GitLab サーバー ／ ソースコード管理 ／ CI/CD制御 ／ Express ／ Route ／ (閉域網) ／ Direct ／ Connect ／ (閉域網) ／ オフィス拠点 ／ 相互接続拠点DC ／ Router ／ 閉域網
  translation: |-
    CI/CD 中的构建环境（Z-A 之前）

    Azure Virtual Machine Scale Sets —— GitLab Runner（Windows VM）：VM …，通过定时计划增减台数，使用预先制作的构建用机器镜像启动

    AWS：CodeArtifact（依赖库与包管理）、Amazon S3（构建产物管理）
    办公据点：GitLab 服务器（源代码管理 / CI/CD 控制）
    网络链路：办公据点 ── 私有专网 ── 互连据点 DC（Router）── Direct Connect（私有专网）接 AWS ／ ExpressRoute（私有专网）接 Azure
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-09.webp
  alt: CI/CD 规模统计幻灯片，列出单次构建耗时约 20 至 30 分钟、日均执行 1200 至 1800 次，折合每日约 625 小时构建需求，平时由 90 台工作时间 8 小时节点勉强支撑
- original: |-
    CI/CDの規模
    1回のビルド所要時間：約 20〜30分
    1日のビルド実行回数：約 1200～1800件
    →　単純計算で平均 1500 × 25分 ≒ 625 時間/日のビルド需要がある
    →　ピーク時にはノード待ちが発生するが、通常時は90台(営業時間 8h ×
    90台 = 720時間/日)でなんとか捌ける規模
  translation: |-
    CI/CD 的规模

    单次构建耗时：约 20～30 分钟
    单日构建次数：约 1200～1800 次

    → 单纯计算，平均 1500 × 25 分钟 ≒ 每日 625 小时的构建需求
    → 高峰期会出现节点排队等待，但平时靠 90 台（工作时间 8 小时 × 90 台 = 每日 720 小时）勉强能够处理
- type: heading
  level: 2
  original: Z-A以前のCI/CD ビルド環境の課題
  translation: Z-A 之前 CI/CD 构建环境的课题
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-11.webp
  alt: 课题一幻灯片，蓝框流程列出环境更新的三个手动步骤：创建 Azure VM 机器镜像、部署验证用 VM、重建生产环境 VM，底部红框强调维护负担逐年加重
- original: |-
    課題①：不定期に発生するCI/CD環境の更新作業が煩雑
    プロジェクトごとに言語/SDK/ビルドツールのバージョンは異なる
    バージョン更新は月に数回発生することもあり、その度に以下の更新作業を実施
    ① マシンイメージ作成
    バージョン更新したAzure VMのマシンイメージを手動で作成
    ② 検証用VM作成
    本番環境のCI/CDに影響しない検証環境でVMを①で作成したマシンイメージをもとに作成
    ※ ビルド確認やビルド成果物の動作確認は別チームが担当
    ③ 本番環境に適用
    本番環境のVMを新しいイメージで再作成
    保守するCI/CD環境の数が年々増加しており、作業負担が大きくなっていた
  translation: |-
    课题①：不定期发生的 CI/CD 环境更新作业繁杂

    每个项目的语言 / SDK / 构建工具版本各不相同。
    版本更新每月可能发生数次，每次都需执行以下更新步骤：
    ① 创建机器镜像：手动制作升级了版本的 Azure VM 机器镜像
    ② 创建验证用 VM：在不影响生产环境 CI/CD 的验证环境中，基于①创建的机器镜像部署 VM
    ※ 构建确认与构建产物的运行验证由其他团队负责
    ③ 应用到生产环境：用新镜像重建生产环境 VM

    需要维护的 CI/CD 环境数量逐年增加，作业负担越来越重
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-12.webp
  alt: 课题二幻灯片，以红字箭头指出手动管理 VM 镜像难以保障环境状态而沦为“秘传酱汁”、残留上次作业结果影响构建稳定性，以及遗忘清理认证信息带来安全风险
- original: |-
    課題②：ビルド環境の状態を担保しづらい
    ビルドの再現性・セキュリティの観点でリスクがあった
    - 手動でイメージを管理するVMでは、環境に何がインストールされている
    かの担保が困難 ／ → 秘伝のタレ
    - VMには前回ジョブの結果が意図せず残るため、次のジョブに影響を及
    ぼす可能性がある
    → ビルドの安定性を損なうリスク
    - 認証情報をPost処理で消し忘れると、他のジョブから使用される恐れも
    ある ／ → セキュリティ上のリスク
  translation: |-
    课题②：难以保障构建环境的状态

    在构建可复现性与安全性方面存在风险：
    - 手动管理镜像的 VM 难以保证环境中究竟安装了什么 → 沦为“秘传酱汁”
    - VM 中会无意残留上次作业的结果，可能影响下次作业 → 损害构建稳定性的风险
    - 若在 Post 处理中忘记清理认证信息，可能被其他作业误用 → 安全风险
  note: “秘传酱汁”是日本 IT 圈常用比喻，指历经多年手动修补叠加、无人说清内部具体配置且难以复现的“祖传环境”。
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-13.webp
  alt: 课题三幻灯片，以红字标注工作时间常驻约 90 台固定节点在空闲时段造成浪费、更新时增设验证 VM 增加开支，灰框附注尝试过竞价实例但中断恢复不稳定
- original: |-
    課題③：クラウド費用の負担が大きくなっていた
    - 営業時間中は約90台のWindows VMを台数固定で常時稼働
    - ビルド要求がなければVMはアイドル状態だが、その間も費用は発生
    →　明確に無駄なコスト
    - CI/CD環境の更新作業中はさらに検証用のVMを増設していた
    →　一時的とはいえ無視できないコスト
    コンピューティング費用の削減に苦戦していた
    ※ スポットインスタンスも試したが...
    →　ビルド中にスポット中断が発生した時のリカバリーが安定せず、現場に求められるサービスレベルを満たせないと判断
  translation: |-
    课题③：云费用负担越来越重

    - 工作时间内固定常驻运行约 90 台 Windows VM
    - 没有构建请求时 VM 处于空闲状态，但期间照常计费 → 明显是无效成本
    - CI/CD 环境更新期间还会额外增设验证用 VM → 虽属临时，却也是不可忽视的成本

    削减计算费用一直步履维艰。
    ※ 也尝试过竞价实例（Spot Instance），但构建中发生中断时的恢复不够稳定，判断无法满足现场要求的服务水平
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-14.webp
  alt: 课题四幻灯片，说明因成本限制仅在工作时间开启 CI/CD、周末或夜间运行需事先协调，红框指出成本与开发者便利性形成权衡并损害开发体验
- original: |-
    課題④：CI/CD稼働時間の制限
    - 費用を理由にCI/CD(Windows VM)の稼働は営業時間内に制限
    - 土日や夜間に動かしたい場合は事前に相談が必要
    →　開発のスピード感を損なう要因に
    - 台数固定の運用では費用と開発者の利便性がトレードオフになる
    費用の制約が開発者体験を損なう要因になっていた
  translation: |-
    课题④：CI/CD 运行时间的限制

    - 出于成本考量，CI/CD（Windows VM）的运行被限制在工作时间内
    - 若需在周末或夜间运行，必须事先沟通协调 → 成为拖慢开发节奏的因素
    - 固定台数运维下，成本与开发者便利性形成权衡关系

    成本制约成为损害开发者体验的因素
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-15.webp
  alt: 过渡总结幻灯片，以两句设问“能否灵活切换构建环境”“能否按作业需求自动扩缩 VM”经向下箭头引出底部蓝框结论：开始探讨 CI/CD 环境的容器化与 Kubernetes 化
- original: |-
    仮想マシンベースのビルド環境に限界を感じた
    「CI/CDのビルド環境を柔軟に切り替えられないか？」

    「ジョブ需要に応じてVMを自動スケールできないか？」

    CI/CD環境のコンテナ(Kubernetes)化の検討を開始
  translation: |-
    感到基于虚拟机的构建环境已达极限

    “能否灵活切换 CI/CD 的构建环境？”
    “能否根据作业需求自动扩缩容 VM？”

    开始探讨 CI/CD 环境的容器化（Kubernetes）
- type: heading
  level: 2
  original: WindowsコンテナとKubernetesを採用した理由
  translation: 采用 Windows 容器与 Kubernetes 的理由
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-17.webp
  alt: 采用容器的理由第一页，以蓝字小节列举单主机安全共存多版本、用 Dockerfile 以代码定义构建环境以及利用镜像标签轻松并行运行与回滚三大优势
- original: |-
    コンテナを採用した理由 - 1 / 2
    - 1台のホストに複数バージョンを安全に同居できる
    - SDK・コンパイラ・ビルドツールをジョブ単位で隔離
    - VM内に複数バージョンを入れた時のツールチェイン競合や切替ミスが起きない
    - Dockerfile = ビルド環境の定義
    - ビルド環境に何がインストールされているかがコードで確認可能
    - 課題で挙げた「環境の担保が困難」な状態をコードで解消できる
    - 新旧バージョンの並行運用・ロールバックが容易
    - 現環境に触れずに新環境を追加でき、切り戻しもタグを戻すだけで可能
    - 過去ジョブの実行環境はイメージタグで追跡可能
    「煩雑な環境更新作業」と「環境の担保」をコンテナ化で解消
  translation: |-
    采用容器的理由 - 1 / 2

    - 单台主机上可安全共存多个版本
      - 按作业粒度隔离 SDK、编译器与构建工具
      - 不会出现 VM 内混装多版本时的工具链冲突或切换失误
    - Dockerfile = 构建环境的定义
      - 可通过代码明确核查构建环境中安装了哪些组件
      - 以代码化解课题中提到的“环境难以保障”状态
    - 新旧版本并行运行与回滚轻松便捷
      - 无需触碰现网环境即可新增环境，回退也只需切回镜像标签
      - 历史作业的执行环境可通过镜像标签追溯

    通过容器化解决“繁琐的环境更新作业”与“环境状态保障”难题
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-18.webp
  alt: 采用容器的理由第二页，说明容器相比 VM 更易按作业快速创建与销毁干净的运行环境，避免作业残留与凭证泄漏，底部蓝框总结其对安全与稳定性的改善
- original: |-
    - クリーンな実行環境を担保しやすい
    - コンテナはVMと比べて環境の生成/破棄が容易かつ迅速にできる
    - ジョブ単位で環境を生成/破棄すれば課題で挙げた「前回ジョブの結果が次ジョブに
    影響を及ぼす」と「認証情報の消し忘れ」のリスクがない
    コンテナを採用した理由 - 2 / 2
    セキュリティ・安定性の課題をコンテナ化で改善
  translation: |-
    采用容器的理由 - 2 / 2

    - 易于保障干净的运行环境
      - 与 VM 相比，容器能更轻松、迅速地创建与销毁环境
      - 按作业粒度创建和销毁环境，即可消除课题中提到的“上次作业结果影响下次作业”与“遗忘清理认证信息”风险

    通过容器化改善安全性与稳定性课题
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-19.webp
  alt: 采用 Kubernetes 的理由幻灯片，分两大蓝字要点阐述支持主流 CI 工具联动并按需自动扩缩容 VM，以及基于开源标准与多云托管服务可复用配置并避免供应商锁定
- original: |-
    Kubernetesを採用した理由
    ベンダー依存度が低い、ジョブ需要に応じたVMの自動スケールを実現
    - ジョブ需要に応じたVMの自動スケールが可能
    - 主流なCIツールはKubernetesと連携可能
    - Jenkins／GitHub Actions／GitLab CI等
    - ピーク時のキャパシティ確保とオフピーク時のコスト削減を両立
    - ベンダーロックインを回避できる
    - Kubernetes自体はOSSでセルフホスト可能
    - 大手クラウドベンダーもマネージドサービスを提供
    - 他マネージドサービスやオンプレミスへの移行時も、
    Kubernetesのマニフェストファイルの大部分は使い回せる
  translation: |-
    采用 Kubernetes 的理由

    降低供应商依赖，实现按作业需求自动扩缩容 VM

    - 可按作业需求自动扩缩容 VM
      - 主流 CI 工具均可与 Kubernetes 联动（Jenkins / GitHub Actions / GitLab CI 等）
      - 兼顾高峰期的容量保障与低谷期的成本削减
    - 可避免供应商锁定
      - Kubernetes 本身是开源软件（OSS），支持自托管
      - 主流云厂商均提供托管服务
      - 迁移至其他托管服务或本地环境时，Kubernetes 的 Manifest 清单文件大部分可直接复用
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-20.webp
  alt: 导入验证结果幻灯片，蓝字指出在 AWS 与 Azure 混合云各自的托管 Kubernetes 服务中均验证了不降性能的自动扩缩容，红字引出镜像拉取耗时、容器网络稳定性与意外网络费用三大新课题
- original: |-
    - ゲームフリークではAWSとAzureをハイブリッドで運用
    - それぞれのKubernetesマネージドサービスで検証を実施
    - 結論、AWSとAzureどちらのサービスでもビルド性能を下げることなく、期
    待通りの自動スケールが実現できることを確認
    - しかし、導入する過程でいくつかの課題に直面
    - コンテナイメージの取得時間
    - Windowsコンテナネットワークの安定性
    - 想定外のネットワーク費用の増加
    導入検証を実施
  translation: |-
    实施导入验证

    - GAME FREAK 以混合云方式运维 AWS 与 Azure
    - 分别在各自的 Kubernetes 托管服务上开展了验证
    - 结论：确认在 AWS 与 Azure 任一服务上，均可在不降低构建性能的前提下实现预期的自动扩缩容
    - 然而在导入过程中直面了几项新课题：
      - 容器镜像的拉取耗时
      - Windows 容器网络的稳定性
      - 超出预期的网络费用增长
- type: heading
  level: 2
  original: 導入時の課題と対策
  translation: 导入时的课题与对策
- type: heading
  level: 3
  original: コンテナイメージの取得時間
  translation: 容器镜像的拉取耗时
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-22.webp
  alt: 容器镜像体积对比表，列出 Alpine、Debian、Ubuntu 与红框标出的三种 Windows 镜像解压前后体积，其中 Windows Server Core 解压后达 4.9GB，底部说明因 Nano Server 无法运行构建工具而选用 Windows Server Core
- original: |-
    WindowsのコンテナイメージはLinuxと比べて桁違いにサイズが大きい
    OS種別 ／ イメージサイズ(解凍前) ／ イメージサイズ(解凍後) ／ Alpine ／ 3.7MB ／ 8.3MB ／ Debian ／ 47MB ／ 106MB ／ Ubuntu ／ 40MB ／ 118MB
    Windows Nano Server
    180MB ／ 450MB
    Windows Server Core
    2GB ／ 4.9GB ／ Windows Server ／ 5.9GB ／ 13.7GB
    ※ 2026年6月時点の最新イメージで計測
    ビルド用イメージのベースにはWindows Server Coreを採用
    (Nano Serverはビルドツールが動作しない)
  translation: |-
    Windows 容器镜像的体积比 Linux 大好几个数量级

    | OS 类型 | 镜像体积（解压前） | 镜像体积（解压后） |
    | --- | --- | --- |
    | Alpine | 3.7MB | 8.3MB |
    | Debian | 47MB | 106MB |
    | Ubuntu | 40MB | 118MB |
    | Windows Nano Server | 180MB | 450MB |
    | Windows Server Core | 2GB | 4.9GB |
    | Windows Server | 5.9GB | 13.7GB |

    ※ 按 2026 年 6 月时的最新镜像实测

    构建用镜像的基础镜像选用 Windows Server Core（Nano Server 无法运行构建工具）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-23.webp
  alt: 作业耗时流程图，以绿黄红蓝四段横向箭头对比作业启动各阶段耗时：节点分配在 1 分钟内，镜像拉取却耗时 15 至 20 分钟，几乎与 20 至 30 分钟的构建本身相当，下方红字指出其无法满足实用需求
- original: |-
    ジョブ開始時のイメージ取得時間が最大の課題
    - ジョブ実行時にコンテナイメージを取得するステップが増えた
    - ビルド用イメージにはベースOSに加え、ビルドツール・SDKも含まれる
    - イメージ取得だけで15〜20分かかってしまう
    ジョブ開始 ／ ノード割当 ／ (1分以内)

    イメージ取得 (15～20分)

    ビルド実行 (20～30分)

    VM時代にはなかったオーバーヘッド
    これでは実用に耐えない
  translation: |-
    作业启动时的镜像拉取耗时是最大课题

    - 作业执行时新增了拉取容器镜像的步骤
    - 构建镜像除基础 OS 外，还包含构建工具与 SDK
    - 仅拉取镜像就要耗费 15～20 分钟

    作业开始 → 节点分配（1 分钟内）→ 镜像拉取（15～20 分钟）→ 构建执行（20～30 分钟）

    这是 VM 时代不存在的开销，这样无法满足实用需求
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-24.webp
  alt: 镜像耗时改善方案对比页，先以红字否决仅靠优化镜像体积的方案一，再以蓝字提出作为核心对策的方案二——仅将作业调度至已缓存镜像的节点，并引出两种实现方法
- original: |-
    改善案
    案①：イメージサイズの縮小(最適化)

    - 結論、これだけでは不十分
    - イメージサイズをいくら最適化しても、ベースイメージの大きさで頭打ちになる
    - ジョブ内でコンテナイメージ取得する処理自体がVM時代には無かった
    - ジョブ内でのイメージ取得時間はなるべくゼロに近づけたい
    案②：イメージキャッシュ済みノードにのみジョブをスケジュールする
    - こちらが本命
    - コンテナイメージは一度pullすれば、そのイメージはノード内にキャッシュされ、二回目以降
    はイメージ取得をスキップできる
    - イメージキャッシュ済みノードにのみジョブをスケジュールできれば、ジョブ内のイメージ取
    得時間はゼロにできる
    案②を実現するアプローチを2つ検討
  translation: |-
    改善方案

    方案①：缩小镜像体积（优化）
    - 结论：仅靠这一点并不充分
    - 无论如何精简镜像，都会受限于基础镜像本身的体量
    - 作业内拉取容器镜像这一环节在 VM 时代原本就不存在
    - 希望尽量将作业内的镜像拉取时间压至趋近于零

    方案②：仅将作业调度到已缓存镜像的节点
    - 这才是治本方案
    - 容器镜像只要 pull 过一次就会缓存在节点内，第二次起便可跳过拉取
    - 若能只向已缓存镜像的节点调度作业，作业内镜像拉取时间就能降为零

    为此探讨了两种实现方案②的方法
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-25.jpg
  alt: 黑底分节封面幻灯片，配红蓝橙几何角饰，白色标题标明镜像缓存调度方法一：活用 Kubernetes 的 DaemonSet 与 Taint
- original: |-
    イメージキャッシュ済みノードにのみ
    ジョブをスケジュールする方法
    アプローチ① - KubernetesのDaemonSetとTaintの活用
  translation: |-
    仅将作业调度到已缓存镜像节点的方法

    方法① - 活用 Kubernetes 的 DaemonSet 与 Taint
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-26.webp
  alt: Kubernetes 术语预告页，简洁列出接下来说明将用到的三个核心概念：Pod、DaemonSet 与 Taint/Toleration
- original: |-
    登場するKubernetes用語
    - Pod
    - DaemonSet
    - Taint/Toleration
    この後の説明に登場するKubernetesの用語を3つ紹介します
  translation: |-
    涉及的 Kubernetes 术语

    介绍后续说明中将出现的 3 个 Kubernetes 术语：
    - Pod
    - DaemonSet
    - Taint / Toleration
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-27.webp
  alt: Pod 概念图解页，左侧文字说明 Pod 为最小运行单元及按作业启停机制，右侧嵌套框图展示 Windows Node 内单个 Pod 包含通过 localhost 通信的 Build Container 与 Helper Container
- original: |-
    Pod（ポッド） ／ Windows Node ／ Pod
    Build Container
    実際のビルド処理を行 ／ うコンテナ
    Helper Container
    GitLabサーバーとの通 ／ 信を担うコンテナ
    Kubernetes上でコンテナを動かす最小単位
    - KubernetesはコンテナをPod単位で配置・管理
    - 1つのPodに1つ以上のコンテナを含めることが可能
    - コンテナ間はlocalhostで通信
    - GitLab CIではジョブ単位でPodを生成・破棄
    localhost通信
  translation: |-
    Pod

    Kubernetes 上运行容器的最小单位
    - Kubernetes 以 Pod 为单位部署和管理容器
    - 1 个 Pod 可包含 1 个或多个容器
    - 容器间通过 localhost 通信
    - GitLab CI 按作业粒度创建和销毁 Pod

    ［图解］Windows Node → Pod（localhost 通信）：Build Container（执行实际构建处理的容器）｜Helper Container（负责与 GitLab 服务器通信的容器）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-28.webp
  alt: DaemonSet 概念图解页，左侧说明其在符合条件的每个节点上自动部署单个 Pod，右侧连线图示意橙色 DaemonSet 向三个 Windows Node 各分发一个 Pod 并对紫色 Linux Node 标红叉排除
- original: |-
    DaemonSet（デーモンセット）

    条件を満たす全Nodeに必ず1つPodを配置する仕組み
    - 監視ツールやログ収集エージェント等
    各ノードに1つだけ配置したい時によく利用される
    - Nodeが増えると、自動でそのNodeにもPodが配られる
    - Windowsノードにのみ配置するといった指定も可能
    DaemonSet ／ Windows Node ／ Windows Node ／ Windows Node ／ Linux Node ／ Pod ／ Pod ／ Pod
  translation: |-
    DaemonSet

    在满足条件的全部节点上必定部署 1 个 Pod 的机制
    - 常用于监控工具、日志采集代理等需要在每个节点部署单个实例的场景
    - 节点扩容时，会自动向新增节点分发 Pod
    - 也可限定仅部署到 Windows 节点

    ［图解］DaemonSet → 3 个 Windows Node（各部署 1 个 Pod），排除 Linux Node
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-29.webp
  alt: Taint 与 Toleration 机制图解页，左侧定义节点拒绝标记与 Pod 容忍标记，右侧上下两组示意图分别展示无 Toleration 的 Pod 被带 Taint 节点拒绝、而携带匹配 Toleration 的 Pod 获准调度至 SSD 节点
- original: |-
    あるNodeに特定のPodのみスケジュールする仕組み
    - Taint = Nodeに付ける「受け入れ拒否」の印
    - Toleration = Podに付ける「その拒否の許容」の印
    - Taintが付いているNodeには、対応するTolerationを持つ
    Podだけがスケジュールされる
    - 専用のハードウェア(Node)上で特定のワークロードのみ
    実行させたい場合によく利用される
    Taint / Toleration（テイント / トレレーション）

    Windows Node
    Disk = SSD: NoSchedule
    Pod ／ Tolerationあり ／ Windows Node ／ Windows Node
    Disk = SSD: NoSchedule
    Pod ／ Tolerationなし ／ Windows Node
    Disk = SSD : NoSchedule
    Disk = HDD: NoSchedule
  translation: |-
    Taint / Toleration

    仅将特定 Pod 调度至指定节点的机制
    - Taint = 添加到节点上的“拒绝接收”标记
    - Toleration = 添加到 Pod 上的“容忍该拒绝”标记
    - 带有 Taint 的节点，只有具备对应 Toleration 的 Pod 才能被调度上去
    - 常用于仅在专用硬件节点上运行特定工作负载的场景

    ［图解］无 Toleration 的 Pod 无法调度至带 Disk=SSD:NoSchedule 的 Windows Node；带对应 Toleration 的 Pod 可调度至 SSD 节点，仍被 HDD 节点拒绝
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-30.webp
  alt: 组合实现流程页，以三层向下箭头的矩形框概括方案步骤：步骤一用 DaemonSet 部署缓存 Pod、步骤二对非 Running 节点添加 Taint、最终目标实现仅向已缓存节点调度作业
- original: |-
    これらの機能を組み合わせて実現
    STEP①　DaemonSetでWindowsノードにキャッシュPodを配置
    STEP②　キャッシュPodが非Running状態のノードにTaintを付与
    GOAL　イメージキャッシュ済みノードにのみジョブがスケジュールされる
  translation: |-
    组合这些功能加以实现

    STEP①　用 DaemonSet 在 Windows 节点上部署缓存 Pod
    STEP②　对缓存 Pod 处于非 Running 状态的节点添加 Taint
    GOAL　仅将作业调度到已缓存镜像的节点
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-31.webp
  alt: 步骤一图解页，左侧说明用 DaemonSet 在所有 Windows 节点常驻 Sleep 状态的缓存 Pod 以触发镜像拉取，右侧架构图展示橙色 DaemonSet 向三个 Windows 节点分发 Cache Pod 并跳过 Linux 节点
- original: |-
    - DaemonSetを使って全てのWindowsノード
    にビルド用コンテナのイメージキャッシュ
    Podを配置
    - Pod配置と同時にイメージ取得が開始
    - このPod自身は終了しないようにSleep状
    態で常駐
    STEP①  DaemonSetでWindowsノードにキャッシュPodを配置
    全Windowsノードにビルド用イメージが取得(キャッシュ)されることを保証
    DaemonSet ／ Windows Node ／ Windows Node ／ Windows Node ／ Linux Node ／ Cache Pod ／ Cache Pod ／ Cache Pod
  translation: |-
    STEP①  用 DaemonSet 在 Windows 节点上部署缓存 Pod

    - 利用 DaemonSet 在所有 Windows 节点上部署构建容器的镜像缓存 Pod
    - Pod 部署后立即触发镜像拉取
    - 该 Pod 自身以 Sleep 状态常驻运行而不退出

    确保所有 Windows 节点都拉取（缓存）了构建用镜像
    ［图解］DaemonSet → 3 个 Windows Node（各部署 Cache Pod），排除 Linux Node
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-32.webp
  alt: 步骤二图解页，左侧说明以独立监控 Pod 依据缓存 Pod 状态动态增删 Taint，右侧架构图展示处于 Pending 的 Windows Node 1 被添加 Cache=false:NoSchedule 污点，已 Running 的 Node 2 则解除污点
- original: |-
    - DaemonSetでイメージを取得している間にジョブが
    スケジュールされる可能性がある
    - TaintでPodのスケジュールを制限
    - キャッシュPodのステータスが非Runningの
    ノードは未キャッシュとみなし、Taintを「付
    与」

    - キャッシュPodのステータスがRunningになっ
    たらキャッシュ済みとみなし、Taintを「解除」

    - キャッシュPodのステータス監視やTaint管理を行う
    Podを別途用意
    STEP②  キャッシュPodが非Running状態のノードにTaintを付与
    Windows Node 1 ／ Windows Node 2 ／ Cache Pod ／ Pending… ／ Cache Pod ／ Running ／ キャッシュPodのステータス ／ 監視 /  Taint管理 ／ Pod
    イメージ取得が完了していないノードへのジョブ割当を防ぐ
    Cache = false : NoSchedule
    Taint解除 ／ Taint付与
  translation: |-
    STEP②  对缓存 Pod 处于非 Running 状态的节点添加 Taint

    - DaemonSet 拉取镜像期间，作业仍有可能被调度进来
    - 利用 Taint 限制 Pod 调度：
      - 缓存 Pod 处于非 Running 状态的节点视为未缓存，“添加” Taint
      - 缓存 Pod 状态变为 Running 后视为已缓存，“解除” Taint
    - 另行部署专门负责监控缓存 Pod 状态与管理 Taint 的 Pod

    防止作业被分配到尚未拉取完镜像的节点
    ［图解］状态监控 / Taint 管理 Pod → Windows Node 1（Cache Pod Pending… → 添加 Taint：Cache=false:NoSchedule）｜Windows Node 2（Cache Pod Running → 解除 Taint）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-33.webp
  alt: 调度目标达成图解页，右侧架构图显示不带 Toleration 的 Build Pod 被绿圈准入已缓存的 Windows Node 2，同时被红叉阻挡在带 Taint 的未缓存 Node 1 之外，实现免等待拉取立即构建
- original: |-
    GOAL  イメージキャッシュ済みノードにのみジョブをスケジュールする
    Build Pod ／ Tolerationなし ／ Windows Node 1 ／ Windows Node 2 ／ Cache Pod ／ Pending… ／ Cache Pod ／ Running
    Cache = false : NoSchedule
    イメージpullの待ち時間がなくビルドを開始できる
    - ビルドPodにはTolerationを付与しない
    - そのため、Taintが残っている未キャッシュノード
    はスケジュール対象から除外される
    - 結果として、ビルドジョブはキャッシュ済みノード
    にのみ割り当てられる
  translation: |-
    GOAL  仅将作业调度到已缓存镜像的节点

    - 构建 Pod 不设置 Toleration
    - 因此，仍带有 Taint 的未缓存节点会被排除在调度范围之外
    - 结果，构建作业只会被分配给已缓存镜像的节点

    无需等待镜像 pull 即可立即开始构建
    ［图解］Build Pod（无 Toleration）→ 调度至 Windows Node 2（Cache Pod Running），跳过 Windows Node 1（Cache Pod Pending… / Cache=false:NoSchedule）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-34.webp
  alt: 节点生命周期图解第一页，分三栏横向流程展示步骤一 Cluster AutoScaler 扩容空节点、步骤二启动即自动加 Taint 并部署 Pending 缓存 Pod、步骤三缓存 Pod 就绪后自动解除 Taint 开放调度
- original: |-
    ノードライフサイクル 1/2 ／ ① スケールアウト ／ (ノード作成) ／ Windows Node
    Cluster AutoScalerでWindows
    ノードを新規作成 ／ この時点ではイメージ ／ キャッシュは空
    ② Cache Pod配置 &
    Taint自動付与 ／ Windows Node
    起動直後にTaintの自動付与と
    DaemonSetによるCache Pod配
    置が開始 ／ ビルドPodはスケジュールさ ／ れない ／ ③ Taint解除 ／ Windows Node
    Cache Podのステータスが
    Runningになった時点でTaintを自
    動解除 ／ ビルドPodがスケジュール可 ／ 能に
    Cache = false :
    NoSchedule ／ Cache Pod ／ Pending… ／ Cache Pod ／ Running
  translation: |-
    节点生命周期 1 / 2

    ① 扩容（创建节点）：通过 Cluster AutoScaler 新建 Windows 节点，此时镜像缓存为空。
    ② 部署 Cache Pod 与自动添加 Taint：节点启动后立即自动添加 Taint（Cache=false:NoSchedule），并通过 DaemonSet 部署 Cache Pod（Pending…），此时构建 Pod 不会被调度。
    ③ 解除 Taint：当 Cache Pod 状态变为 Running 时自动解除 Taint，构建 Pod 变为可调度状态。
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-35.webp
  alt: 节点生命周期图解第二页，左侧两栏接续展示步骤四构建作业作为 Build Pod 即时拉起执行、步骤五空闲后缩容停机，右侧要点以红字强调缩容必须选择“停止”而非“销毁”以保留镜像缓存磁盘
- original: |-
    ノードライフサイクル 2/2 ／ ④ ビルドジョブ実行
    GitLab CIのビルドジョブがPodと
    してスケジューリング
    キャッシュ済みのためpullは
    即時完了 ／ ⑤ スケールイン(ノー ／ ド停止) ／ Windows Node ／ ビルド終了後、しばらくビルド ／ ジョブが割り当てられなかった ／ ら停止 ／ Windows Node
    - ノードのスケールインを破棄/停止で選択可能
    - 「破棄」を選択するとイメージキャッシュ済みのディスク
    も破棄されてしまう
    - スケールインは「停止」を選択することが重要
    Cache Pod ／ Running ／ Build Pod
  translation: |-
    节点生命周期 2 / 2

    ④ 执行构建作业：GitLab CI 构建作业作为 Build Pod 调度运行，因已缓存，镜像 pull 即刻完成。
    ⑤ 缩容（停止节点）：构建结束后，若一段时间内未分配新作业则停止节点。

    - 节点缩容可选“销毁”或“停止”模式
    - 若选“销毁”，已缓存镜像的磁盘也会一并销毁
    - 缩容务必选择“停止”模式
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-36.webp
  alt: 方法一利弊分析页，上方蓝栏列出不依赖特定云厂商、标准 Kubernetes 功能可复用于本地集群的优点，下方红栏指出新建节点需 30 至 45 分钟预热且停机保留磁盘持续产生费用的缺点
- original: |-
    このアプローチのメリット・デメリット
    環境に依存しない
    - Kubernetesの機能で実現できる
    - オンプレミスのKubernetesクラスターでも応用が利く
    - 新規作成したVMがジョブ実行できるまでにウォームアップ時間が必要
    - ゲームフリークの場合、30～45分
    - スケールインを停止運用するため、VMに付属するOSディスク費用は常時発生
    メリット ／ デメリット
  translation: |-
    该方法的优缺点

    优点：
    - 不依赖特定环境：基于标准 Kubernetes 功能即可实现，本地部署的 Kubernetes 集群同样适用

    缺点：
    - 新建 VM 到可以执行作业需要预热时间（GAME FREAK 的情况为 30～45 分钟）
    - 因缩容采用停机运维，VM 附带的 OS 磁盘费用会持续产生
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-37.jpg
  alt: 黑底分节封面幻灯片，配红蓝橙几何角饰，白色标题标明镜像缓存调度方法二：活用自定义机器镜像
- original: |-
    イメージキャッシュ済みノードにのみ
    ジョブをスケジュールする方法
    アプローチ② -  カスタムマシンイメージの活用
  translation: |-
    仅将作业调度到已缓存镜像节点的方法

    方法② - 活用自定义机器镜像
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-38.webp
  alt: 自定义机器镜像方案图解页，左侧说明先将构建镜像预拉取进节点镜像，右侧流程图展示从容器镜像仓库拉取镜像制作包含 Image cache 的自定义镜像，再由其向 Kubernetes 集群批量启动预缓存 Windows 节点
- original: |-
    イメージpull
    マシンイメージをカスタマイズする
    - Kubernetesのノードに利用するマシンイ
    メージをカスタマイズする
    - ビルドに利用するコンテナイメージをpullし
    たマシンイメージを作成する
    - このマシンイメージから立ち上げるノード
    は起動時点でコンテナイメージがキャッ
    シュされている
    - 結果として、ジョブ開始時のイメージ取得
    をスキップできる ／ コンテナレジストリ
    Container Image
    Windows Node ／ カスタムマシンイメージ ／ System Volume ／ Image cache
    カスタムマシンイメージからノードを起動
    Kubernetes Cluster
    Windows Node ／ image cache ／ Windows Node ／ image cache
  translation: |-
    自定义机器镜像

    - 自定义用于 Kubernetes 节点的机器镜像
    - 预先将构建所需的容器镜像 pull 进机器镜像中
    - 基于该镜像启动的节点在开机时即已缓存容器镜像
    - 由此可跳过作业启动时的镜像拉取

    ［图解］容器镜像仓库（Container Image）── 镜像 pull ── Windows Node 自定义机器镜像（System Volume / Image cache）── 启动节点 ── Kubernetes 集群（各 Windows Node 自带 image cache）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-39.webp
  alt: 方法二利弊分析页，上方蓝栏强调无预热时间可瞬时扩容且无需维护自定义调度资源，下方红栏指出截至 2026 年 6 月仅 AWS 支持而 Azure 与 GCP 尚未支持，且需维护自定义镜像
- original: |-
    このアプローチのメリット・デメリット
    - VM作成後のウォームアップ時間がなく、瞬時にスケールできる
    - DaemonSet + Taintのような独自のKubernetesリソースの管理が不要
    - カスタムマシンイメージに対応しているベンダーが限定 (※2026年6月時点)

    - AWS : 利用可
    - Azure : 未対応
    - GCP : 未対応
    - カスタムマシンイメージの管理が必要
    メリット ／ デメリット
  translation: |-
    该方法的优缺点

    优点：
    - VM 创建后无需预热，可瞬间完成扩容
    - 无需维护 DaemonSet + Taint 这类自定义 Kubernetes 资源

    缺点：
    - 支持自定义机器镜像的云厂商有限（※截至 2026 年 6 月）
      - AWS：可用
      - Azure：未支持
      - GCP：未支持
    - 需要管理自定义机器镜像
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-40.webp
  alt: 方法选型对比页，上方四行表格从供应商依赖、预热时间、磁盘费用与运维负担四维度对比方法一与方法二，下方说明因选用 Windows 实例更便宜但暂不支持自定义镜像的 AKS 而选定方法一，绿框补充本地或 AWS 环境可优先考虑方法二
- original: |-
    ゲームフリークではアプローチ① DaemonSet + Taintを選択
    観点
    アプローチ① DaemonSet + Taint
    アプローチ② カスタムマシンイメージ
    ベンダー依存 ／ なし（標準機能・オンプレ可）

    あり（AWS可 / Azure未対応/ GCP未対応）

    ウォームアップ
    必要（ゲームフリークの場合、30〜45分）

    不要 ／ ディスク費用 ／ 停止VM分が常時発生 ／ VM起動中のみ ／ 運用負荷
    Kubernetesリソースの管理
    カスタムVMイメージの管理
    マシンイメージをカスタマイズできるオンプレ環境もしくはAWSを
    メインで利用しているならアプローチ②も非常に有力
    - Windowsインスタンスの費用がより安価なAzureのKubernetesサービス(AKS)を採用したため
    - AKSはカスタムマシンイメージ機能は2026年6月時点で未対応
    - ウォームアップ時間については頻繁にVMの再作成を行わないため許容とした
  translation: |-
    GAME FREAK 选择了方法① DaemonSet + Taint

    | 比较维度 | 方法① DaemonSet + Taint | 方法② 自定义机器镜像 |
    | --- | --- | --- |
    | 供应商依赖 | 无（标准功能·支持本地集群） | 有（AWS 可用 / Azure 未支持 / GCP 未支持） |
    | 预热时间 | 需要（GAME FREAK 为 30～45 分钟） | 不需要 |
    | 磁盘费用 | 停机 VM 仍持续产生 | 仅 VM 运行期间产生 |
    | 运维负担 | 管理 Kubernetes 资源 | 管理自定义 VM 镜像 |

    - 因选用了 Windows 实例费用更便宜的 Azure Kubernetes 服务（AKS）
    - 截至 2026 年 6 月，AKS 尚不支持自定义机器镜像功能
    - 由于不会频繁重建 VM，预热时间在可接受范围内

    如果主要使用可自定义机器镜像的本地环境或 AWS，方法②同样非常有竞争力
  note: Taint 是 Kubernetes 中用于排斥 Pod 调度的污点标记，配合 DaemonSet 可精准控制各节点的镜像预热与作业调度。
- type: heading
  level: 3
  original: Windowsコンテナネットワークの安定性
  translation: Windows 容器网络的稳定性
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-42.webp
  alt: 实际网络故障说明页，以红字突出特定节点偶发无法解析 GitLab 服务器 DNS 导致作业必败，重启节点即可恢复，底部红框备注发生频率低且难以定位复现条件
- original: |-
    実際に発生した問題：GitLabサーバーのDNS名前解決に失敗
    - 特定ノードでGitLabサーバーのDNS名前解決に失敗する事象が稀に発生
    - GitLab Runner ⇔ GitLab間の通信ができない
    - そのノードに割り当てられたジョブは確定で失敗する
    - ノードを再起動すると正常化する
    発生頻度は低いものの不定期に発生し、再現条件の特定が難しかった
  translation: |-
    实际发生的问题：GitLab 服务器的 DNS 解析失败

    - 特定节点偶发无法解析 GitLab 服务器 DNS 的现象
      - GitLab Runner 与 GitLab 之间无法通信
    - 分配给该节点的作业必然失败
    - 重启节点后即可恢复正常

    虽然发生频率较低，但呈不定期出现，难以定位复现条件
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-43.webp
  alt: 网络故障临时对策架构图，右侧展示 DaemonSet 在三个 Windows 节点部署 Liveness Pod，当 Node 3 出现 CrashLoopBackOff 时，经由 Kubernetes 日志送往 Azure Monitor Log Analytics 触发警报规则，调用 Azure Functions 自动重启异常 VM
- original: |-
    暫定対処：DaemonSetで疎通監視 → 問題ノードを自動再起動
    DaemonSet ／ 疎通監視 Pod
    対症療法的ではあるが、事象の発生頻度の低さから本番運用においても許容範囲とした
    Windows Node 1 ／ Liveness Pod ／ Running ／ Windows Node 2 ／ Liveness Pod ／ Running ／ Windows Node 3 ／ Liveness Pod
    CrashLoopBackOff
    ④ VM再起動
    - 疎通監視用Podを全Windowsノード
    に配置
    - 監視用PodのCrashLoopBackOffを
    検知したらAzure Function経由で
    VMを再起動
    - 問題のあるノードを早期検知・自動
    修復できる状態に
    Kubernetesクラスター
    Azure Monitor ／ Log Analytics
    Azure Functions
    アラートルール ／ Kubernetes ログ ／ ③ イベント発火 ／ ② ログ監視 ／ ① ログ送信
  translation: |-
    临时对策：用 DaemonSet 做连通性监控 → 自动重启问题节点

    - 在全部 Windows 节点上部署连通性监控 Pod（Liveness Pod）
    - 一旦检测到监控 Pod 进入 CrashLoopBackOff 状态，即经由 Azure Functions 重启对应 VM
    - 实现对问题节点的早期发现与自动修复

    虽然属于对症处理，但鉴于故障频率较低，在生产运维中也处于可接受范围

    ［图解］Kubernetes 集群（Node 1/2 Running，Node 3 CrashLoopBackOff）→ ① 发送 Kubernetes 日志至 Azure Monitor Log Analytics → ② 日志监控触发警报规则 → ③ 触发事件调用 Azure Functions → ④ 自动重启异常 VM
  note: CrashLoopBackOff 是 Kubernetes 中 Pod 反复启动失败并进入退避重启循环的状态。
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-44.webp
  alt: Windows 容器网络排障难点图解页，左侧列出多层封装难定界与 Pod 销毁导致故障状态挥发两大原因，右侧五层堆叠图以醒目橙块标出隐藏在 OS 内部的 HNS/VFP 层，底部附注 HNS 与 VFP 定义
- original: |-
    ① 多層構造で「どの層が原因か」を切り分けにくい
    - Pod → CNIプラグイン → kube-proxy → ホストの
    ネットワークと多層
    - WindowsではこれらがHNS/VFP経由でOS内部に隠
    蔽される
    ② エラー状態が揮発し、保全・再現が難しい
    - Pod破棄時にHNSエンドポイントが回収され、障害時
    の状態が消える
    - 低頻度とはいえノード単位で発生するため、再現条
    件の特定も難しい
    ネットワーク関連のトラブルシューティングの難易度が高い
    アプリ / Pod ／ CNI プラグイン ／ kube-proxy
    HNS / VFP（Windows OS）

    ホスト NIC・DNS
    オレンジの層は HNS / VFP として OS 内部で処理される
    ※ HNS(Host Network Service)：コンテナの仮想ネットワーク・エンドポイント・ポリシーを管理する制御プレーン。APIはHCN(Host Compute Network)

    ※ VFP(Virtual Filtering Platform)：Hyper-V仮想スイッチ上でNAT・ロードバランシング・ACL等のパケット処理を行うデータプレーン
  translation: |-
    网络相关故障排查难度高

    ① 多层结构导致难以定位“究竟哪一层出了问题”
    - 从 Pod → CNI 插件 → kube-proxy → 主机网络，层级繁多
    - 在 Windows 上，这些层级经由 HNS / VFP 封装在操作系统内部
    ② 错误状态易挥发，难以留存与复现
    - Pod 销毁时 HNS 端点随即回收，故障现场状态消失
    - 虽发生率低，但以节点为单位触发，复现条件难以锁定

    ［层级图］应用 / Pod → CNI 插件 → kube-proxy → HNS / VFP（Windows OS，橙色层由 OS 内部处理）→ 主机 NIC·DNS
    ※ HNS（Host Network Service）：管理容器虚拟网络、端点与策略的控制平面，API 为 HCN（Host Compute Network）
    ※ VFP（Virtual Filtering Platform）：在 Hyper-V 虚拟交换机上执行 NAT、负载均衡、ACL 等数据包处理的数据平面
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-45.webp
  alt: 后续监控强化规划页，说明在 kube-state-metrics 与 cAdvisor 基础上引入 windows_exporter 以 HostProcess 容器记录 HNS 与 HCS 时序状态，并以 CrashLoop 自动触发 Microsoft SDN 诊断脚本保存日志至持久存储
- original: |-
    - kube-state-metrics・cAdvisorによる監視は行っていたが、これだけでは不十
    分
    - 問題発生時のネットワーク調査を可能な状態にする
    - windows_exporter(HostProcessコンテナ)によってHNS(ネットワーク)と
    HCS(コンテナ実行)の状態を時系列で保存
    - CrashLoopをトリガーにネットワーク診断ツールを自動実行 → 結果を永
    続ストレージに自動保存
    今後の取り組み：モニタリング環境の強化
    ※ ネットワーク診断ツールはMicrosoft SDN GitHubリポジトリで公開されているものを使用。URLは
    本スライドの最後(付録)に記載
  translation: |-
    后续举措：强化监控环境

    - 虽然已通过 kube-state-metrics 和 cAdvisor 实施监控，但仍不够充分
    - 使故障发生时能够开展网络排查：
      - 通过 windows_exporter（HostProcess 容器）按时间序列留存 HNS（网络）与 HCS（容器运行）状态
      - 以 CrashLoop 为触发条件自动运行网络诊断工具 → 诊断结果自动写入持久存储

    ※ 网络诊断工具采用 Microsoft SDN GitHub 仓库公开的脚本，链接附于本幻灯片末尾（附录）
  note: HCS 即 Host Compute Service，是 Windows 系统中负责管理 Windows 容器与 Hyper-V 容器运行的核心服务。
- type: heading
  level: 3
  original: 想定外のネットワーク費用の増加
  translation: 意料之外的网络费用增加
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-47.webp
  alt: 云成本变化对比柱状图页，文字指出引入自动扩缩容后计算费用下降 50% 但网络费用却翻倍，下方柱状对比图直观呈现迁移前后计算柱减半、网络柱增加 100% 及磁盘费用略升的趋势
- original: |-
    コンピューティング費用は削減できたが、別の費用が増えた
    - Kubernetes導入でジョブ要求に応じて VMの自動スケールを実現
    → コンピューティング費用の50%削減に成功
    - ところが何故かネットワーク費用が倍増
    - トータルのクラウド費用としては減っているが、想定と異なることが起きている
    コンピューティング ／ ネットワーク ／ ディスク ／ Before ／ After ／ 50%減 ／ 100%増
  translation: |-
    计算费用得以削减，另一项费用却涨了

    - 引入 Kubernetes 后实现了按作业需求自动扩缩容 VM → 成功削减 50% 的计算费用
    - 但不知为何网络费用翻了一倍
    - 尽管云账单总额有所下降，仍出现了偏离预期的状况

    ［成本对比图］Before vs After：计算减少 50%、网络增加 100%、磁盘略有上升
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-48.webp
  alt: 网络费用翻倍原因对比图，左侧文字与右侧双栏架构图并列对比迁移前后：VM 时代下载一次依赖包即可本地缓存复用，容器化后每个 Build Pod 在作业结束即销毁，导致每次构建都需跨云从 AWS CodeArtifact 重新拉取
- original: |-
    コンテナ移行後、パッケージダウンロードの通信量が急増
    ネットワーク費用の増加要因 ／ AWS ／ CodeArtifact ／ ライブラリパッケージ管理 ／ Azure ／ コンテナ移行前(VM) ／ ①初回DL ／ Windows VM ／ Job 1 ／ Job 2 ／ パッケージキャッシュ ／ ② 保存 ／ ③ 参照 ／ Azure ／ コンテナ移行後 ／ Windows VM ／ Build ／ Pod 1 ／ Build ／ Pod 2 ／ パッケージ ／ キャッシュ ／ パッケージ ／ キャッシュ ／ ジョブ終了時にPod破棄 ／ コンテナ移行前(VM)

    - 一度ダウンロードしたパッケージはVMのローカ
    ルディスクにキャッシュされる
    - 同一パッケージのダウンロードはマシン寿命中
    の1回で済んでいた ／ コンテナ移行後
    - ジョブ毎に環境(Pod)が破棄される
    - 取得したパッケージもジョブ終了時に消える
    - ジョブ実行毎にパッケージをダウンロードするよ
    うになった ／ 毎回DL
  translation: |-
    网络费用增长原因：容器迁移后，依赖包下载流量激增

    容器迁移前（VM）：
    - 下载过的依赖包会缓存在 VM 本地磁盘
    - 同一依赖包在机器生命周期内只需下载一次（AWS CodeArtifact → ① 首次下载 → ② 本地缓存 → ③ Job 1/2 复用）

    容器迁移后：
    - 每个作业结束后环境（Pod）即刻销毁
    - 已下载的依赖包也随之消失
    - 每次执行构建作业都必须重新跨云拉取（Build Pod 1/2 每次构建均重新从 AWS CodeArtifact 下载）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-49.webp
  alt: 依赖包缓存对策说明页，阐述利用 GitLab CI 缓存功能将依赖包以 Git 锁定文件为键存至同区域 Azure Blob Storage，命中即免费内网读取，未命中才回源 AWS CodeArtifact 并回写缓存，蓝框注明网络费用已回落至 VM 时代水平
- original: |-
    対策：パッケージキャッシュの仕組みを導入
    - GitLab CIのパッケージキャッシュ機能を利用
    - パッケージキャッシュの保存先：Azure Blob Storage (オブジェクトストレージ)

    - オブジェクトのキー：ライブラリの依存関係を記述したロックファイル (Git管理)

    - パッケージ取得時にロックファイルの内容からキーを計算し、キーに対応するオブジェクトが存
    在するかをチェック
    - 存在する場合：Azure Blob Storageから取得
    - 存在しない場合：AWS CodeArtifact(オリジン)から取得 ＆ Azure Blob Storageにアップ
    ロード(キャッシュ生成)

    - 同一リージョンのAzure VM ⇔ Azure Blob Storage 間のデータ転送料金は発生しない
    ネットワーク費用をVM時代の水準まで戻すことに成功
  translation: |-
    对策：引入依赖包缓存机制

    - 利用 GitLab CI 的包缓存功能
      - 缓存存储位置：Azure Blob Storage（对象存储）
      - 对象键（Key）：记录库依赖关系的锁定文件（Git 管理）
    - 拉取依赖包时，依据锁定文件内容计算键值并检查对应对象是否存在：
      - 存在时：直接从 Azure Blob Storage 获取
      - 不存在时：从 AWS CodeArtifact（源站）拉取并上传至 Azure Blob Storage（生成缓存）
    - 同一区域内 Azure VM 与 Azure Blob Storage 间的数据传输免收流量费

    成功将网络费用压回 VM 时代水平
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-50.webp
  alt: 最终混合云整体架构图，展示办公据点 GitLab 经互连据点专网对接 AWS（CodeArtifact 源站与 S3 构建产物）及 Azure Kubernetes Service，AKS 内含自动扩缩容 Windows 节点池、Linux Runner 管理器、缓存与监控机制及 ACR 和 Blob Storage
- original: |-
    GitLab Runner マネージャー (Linux)

    CIジョブをBuild Podとしてスケジュール
    最終的なアーキテクチャ(全体像)

    AWS ／ GitLab サーバー ／ ソースコード管理 ／ CI/CD制御 ／ CodeArtifact ／ ライブラリパッケージ管理 ／ (オリジン) ／ Amazon S3 ／ ビルド成果物の管理 ／ Express ／ Route ／ (閉域網) ／ Direct ／ Connect ／ (閉域網) ／ オフィス拠点 ／ 相互接続拠点DC ／ Azure
    Azure Kubernetes Service
    Router
    Windowsノードプール (自動スケール)

    ジョブ需要に応じてノードが増減
    Build Podでビルドを実行
    キャッシュ制御・監視
    キャッシュ済みノードのみBuild Podを割当
    異常ノードは自動再起動
    Azure Container Registry
    ビルド用イメージ管理
    Azure Blob Storage
    ライブラリパッケージ管理 ／ (キャッシュ) ／ イメージ pull ／ パッケージ ／ キャッシュ取得 ／ 閉域網
  translation: |-
    最终架构（整体图）

    - 办公据点：GitLab 服务器（源代码管理 / CI/CD 控制）经私有专网与互连据点 DC（Router）互联
    - AWS（经 Direct Connect 私有专网）：CodeArtifact（依赖库与包管理·源站）、Amazon S3（构建产物管理）
    - Azure（经 ExpressRoute 私有专网）：Azure Kubernetes Service（AKS）
      - Windows 节点池（自动扩缩容）：按作业需求增减节点，在 Build Pod 中执行构建
      - GitLab Runner 管理器（Linux）：将 CI 作业调度为 Build Pod
      - 缓存控制与监控：仅向已缓存节点分配 Build Pod，异常节点自动重启
    - Azure 配套服务：Azure Container Registry（构建用镜像管理·镜像拉取）、Azure Blob Storage（依赖库与包管理·缓存读取）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-51.webp
  alt: 最终 Azure 内部详细架构图，精细绘出 AKS 中 Windows 用户节点池三个节点各自运行 Cache Pod、Build Pod 与 Liveness Pod 的 Taint 与异常重启状态，以及 Linux 节点池的 Runner 管理器、缓存控制 Pod、ACR、Blob Storage、Log Analytics 与 Azure Functions 的交互链路
- original: |-
    最終的なアーキテクチャ(Azure内部)

    Azure Container Registry
    ビルド用イメージ管理
    Azure Blob Storage
    ライブラリパッケージ管理 ／ (キャッシュ)

    Azure Kubernetes Service
    ユーザーノードプール（Linux）

    GitLab Runner ／ マネージャー ／ キャッシュ制御 Pod ／ Taint 制御
    ユーザーノードプール（Windows）

    自動スケール ／ Windows Node 1 ／ Cache Pod ／ Running ／ Build Pod ／ Running ／ Taint 解除済 ／ Windows Node 2 ／ Cache Pod ／ Running ／ Build Pod ／ 待機 ／ Windows Node 3 ／ Cache Pod ／ Pending… ／ Build Pod ／ なし ／ Taint 付与 ／ イメージ pull ／ パッケージ ／ キャッシュ取得 ／ Liveness Pod ／ Running ／ Taint 解除済 ／ Liveness Pod
    CrashLoopBackOff
    Liveness Pod ／ Running ／ Azure Monitor ／ Log Analytics
    Azure Functions
    アラートルール ／ Kubernetes ログ ／ ログ監視 ／ イベント発火 ／ 異常ノード再起動 ／ ログ送信
  translation: |-
    最终架构（Azure 内部）

    - Azure Container Registry（构建用镜像管理·镜像拉取）｜Azure Blob Storage（依赖库与包管理·缓存读取）
    - Azure Kubernetes Service（AKS）
      - Windows 用户节点池（自动扩缩容）：
        - Windows Node 1：Cache Pod Running / Build Pod Running / Liveness Pod Running（Taint 已解除）
        - Windows Node 2：Cache Pod Running / Build Pod 待机 / Liveness Pod CrashLoopBackOff（Taint 已解除）
        - Windows Node 3：Cache Pod Pending… / 无 Build Pod / Liveness Pod Running（已添加 Taint）
      - Linux 用户节点池：GitLab Runner 管理器、缓存控制 Pod（Taint 控制）
    - 异常自愈链路：Kubernetes 日志 → Azure Monitor / Log Analytics（日志监控·警报规则）→ 事件触发 → Azure Functions（异常节点自动重启）
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-52.webp
  alt: Azure 架构迁移前后对比图，左右两框并置 Before（Virtual Machine Scale Sets 定时调度 Windows VM 机器镜像）与 After（Azure Kubernetes Service 按需自动扩缩容 Windows 容器 Pod，并配合 ACR 拉取镜像与 Blob Storage 读取依赖包缓存）
- original: |-
    Azure構成のBefore & After
    Azure
    Virtual Machine
    Scale Sets
    GitLab Runner（Windows VM）

    VM ／ VM ／ VM ／ … ／ スケジュール設定で台数を増減
    事前作成したビルド用マシンイメージで起動
    Before ／ After ／ Azure
    Azure Kubernetes Service
    GitLab Runner (Windows コンテナ)

    Pod ／ Pod ／ Pod ／ …

    ジョブ需要に応じて台数を自動スケール
    ビルド環境はコンテナイメージで定義
    Azure Container
    Registry
    Azure Blob Storage
    イメージ pull ／ パッケージ ／ キャッシュ取得
  translation: |-
    Azure 架构的 Before & After

    Before（Azure Virtual Machine Scale Sets）：
    - GitLab Runner（Windows VM）：VM …
    - 按定时计划增减台数，基于预制构建机器镜像启动

    After（Azure Kubernetes Service）：
    - GitLab Runner（Windows 容器）：Pod …
    - 按作业需求自动扩缩容，构建环境由容器镜像定义
    - 配合 Azure Container Registry（镜像拉取）与 Azure Blob Storage（依赖包缓存读取）
- type: heading
  level: 2
  original: 導入成果・まとめ
  translation: 导入成果·总结
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-54.webp
  alt: 导入成果一幻灯片，列出以 Dockerfile 自动构建并推送镜像至仓库、作业侧改标签即可切换环境的改进，底部蓝字总结环境更新耗时从原本 1 至 2 天缩短至约 2 小时
- original: |-
    成果① ビルド環境の更新作業にかかる時間が大幅短縮
    - 従来はCI/CDのビルド環境更新のために1～2日要していた
    - 今はDockerfileを作成・更新すると自動でコンテナイメージがコンテナレジ
    ストリにデプロイされる
    - ジョブ側でイメージタグを更新すればビルド環境の切り替えが可能
    1～2日かかる作業が2時間程度で終わるようになった
  translation: |-
    成果① 构建环境更新耗时大幅缩短

    - 过去更新 CI/CD 构建环境需要 1～2 天
    - 如今只需创建或更新 Dockerfile，容器镜像便会自动构建并推送至容器镜像仓库
    - 作业侧修改镜像标签即可切换构建环境

    原本耗时 1～2 天的作业，如今约 2 小时即可完成
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-55.webp
  alt: 导入成果二幻灯片，说明计算费用削减 50% 及免去验证用 VM 开销，并列出控制平面、停机 OS 磁盘、镜像仓库与包缓存等预期内新增支出，底部蓝字亮出 Azure 整体成本削减 35% 的总成果
- original: |-
    成果② クラウド費用の削減効果
    - コンピューティング費用が50%削減
    - Windows VMを営業時間の台数固定 → ジョブ需要に応じた自動スケール
    - バージョン更新時の検証用VM作成が不要に
    - 以下のコストは増加したが、いずれも想定内
    - Kubernetes(AKS)のコントロールプレーンの管理費用
    - VMを停止状態で維持するためのOSディスクの維持費用
    - コンテナレジストリのストレージの費用
    - パッケージキャッシュのストレージの費用
    Azure全体の費用として35%削減
  translation: |-
    成果② 云费用削减效果

    - 计算费用削减 50%
      - Windows VM 从工作时间固定台数改为按作业需求自动扩缩容
      - 版本更新时不再需要搭建验证用 VM
    - 以下支出虽有增加，但均在预期之内：
      - Kubernetes（AKS）控制平面管理费
      - 维持 VM 停机状态的 OS 磁盘保留费
      - 容器镜像仓库存储费
      - 依赖包缓存存储费

    Azure 整体费用削减 35%
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-56.webp
  alt: 导入成果三幻灯片，回顾过去因成本限制仅在工作时间运行 CI/CD 需提前申请加班构建的痛点，展示按需自动扩缩容后取消时段限制，底部蓝字突出周末与夜间均可随时使用
- original: |-
    成果③ CI/CD稼働時間の制限撤廃による開発体験の向上
    - 従来はクラウド費用を理由にCI/CD稼働を営業時間内に制限していた
    - そのため土日や夜間にCI/CDを動かしたい場合は事前相談が必要だった
    - 今はジョブ需要に応じてVMを自動スケール可能になったことで、営業時間に
    よるCI/CD稼働の制限が撤廃された
    CI/CDが土日・夜間もいつでも利用可能に
  translation: |-
    成果③ 取消 CI/CD 运行时间限制，提升开发体验

    - 过去因云成本限制，CI/CD 仅在工作时间运行
    - 周末或夜间需要构建时必须提前沟通申请
    - 如今可按作业需求自动扩缩容 VM，从而彻底取消了工作时间运行限制

    CI/CD 在周末与夜间也可随时使用
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-57.webp
  alt: 讲演总结幻灯片，红字坦承容器化后尤其在网络方面的排障难度高于 VM 时代，蓝字汇总三大硬成果（更新缩至 2 小时、Azure 降本 35%、取消运行时间限制），末尾强调将持续强化监控以改善排障课题
- original: |-
    まとめ
    - トラブルシューティングの難易度は VM 時代より上がった
    - 特にネットワーク関連
    - ジョブ終了時に環境が破棄されるので、事後調査が複雑化
    - しかしそれを上回るリターンは得られた
    - ビルド環境の更新作業：1〜2日 → 2時間程度に短縮
    - Azure 全体のコスト：35% 削減
    - 営業時間によるCI/CD稼働制限の撤廃：開発体験が向上
    - モニタリング環境を強化し、トラブルシューティングの課題も継続的に改
    善していく
  translation: |-
    总结

    - 故障排查难度较 VM 时代有所上升
      - 尤其是网络相关问题
      - 作业结束后环境即被销毁，事后排查更加复杂
    - 但收获了远超代价的回报：
      - 构建环境更新作业：1～2 天 → 缩短至约 2 小时
      - Azure 整体成本：削减 35%
      - 取消按工作时间限制 CI/CD 运行：显著改善开发体验
    - 今后将继续强化监控环境，持续改进故障排查方面的课题
- type: image
  image: /assets/img/interviews/2026-07-22-interview-cedec-2026-za-kubernetes-windows-containers/slide-59.webp
  alt: 附录参考资料幻灯片，列出七条官方与开源技术文档链接，涵盖微软 Windows 容器排障与性能调优指南、Microsoft SDN 诊断脚本、已知问题追踪，以及 GitLab Runner、GitHub Actions 与 Jenkins 的 Kubernetes Windows 支持文档
- original: |-
    - Kubernetes / Windowsコンテナのトラブルシューティング
    - https://learn.microsoft.com/en-us/virtualization/windowscontainers/kubernetes/common-problems
    - Kubernetes / Windowsコンテナのネットワーク診断ツール
    - https://github.com/Microsoft/SDN/blob/master/Kubernetes/windows/debug/collectlogs.ps1
    - Windowsコンテナのパフォーマンスチューニング
    - https://learn.microsoft.com/en-us/windows-server/administration/performance-tuning/role/windows-server
    - container/
    - Windowsコンテナの既知の問題
    - https://github.com/microsoft/Windows-Containers/issues
    - GitLab Runner：Kubernetes executor
    - https://docs.gitlab.com/runner/executors/kubernetes/#example-for-windowsamd64
    - GitHub Actions：Actions Runner Controller
    - https://docs.github.com/en/actions/tutorials/use-actions-runner-controller
    - Jenkins：Kubernetes Plugin
    - https://plugins.jenkins.io/kubernetes/#plugin-content-windows-support
    付録
  translation: |-
    附录

    - Kubernetes / Windows 容器故障排查
      - https://learn.microsoft.com/en-us/virtualization/windowscontainers/kubernetes/common-problems
    - Kubernetes / Windows 容器网络诊断工具
      - https://github.com/Microsoft/SDN/blob/master/Kubernetes/windows/debug/collectlogs.ps1
    - Windows 容器性能调优
      - https://learn.microsoft.com/en-us/windows-server/administration/performance-tuning/role/windows-server-container/
    - Windows 容器已知问题
      - https://github.com/microsoft/Windows-Containers/issues
    - GitLab Runner：Kubernetes executor
      - https://docs.gitlab.com/runner/executors/kubernetes/#example-for-windowsamd64
    - GitHub Actions：Actions Runner Controller
      - https://docs.github.com/en/actions/tutorials/use-actions-runner-controller
    - Jenkins：Kubernetes Plugin
      - https://plugins.jenkins.io/kubernetes/#plugin-content-windows-support
---

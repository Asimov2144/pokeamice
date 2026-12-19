---
title: "资料元数据与校对验收规范（V2）"
permalink: /metadata-schema/
layout: single
toc: true
toc_sticky: true
toc_label: "V2 规范目录"
categories: [文档, 站点]
tags: [metadata, workflow, v2-spec, schema]
archive_type: article
description: "Poke Amice Docs 馆藏文章、双语对照访谈、原刊扫描热区、音视频时间轴、专题考证与 V2 零伪造八道硬性验收门禁的技术规范。"
source:
  title: "Poke Amice Docs 馆藏编纂与校对标准（V2）"
  source_type: site_note
workflow:
  scan: done
  preprocess: done
  ocr: done
  translation: done
  proofreading: done
  published: done
entities:
  organizations:
    - Poke Amice Docs
relations:
  related_posts: []
references:
  - id: csl-project
    type: documentation
    author: "Citation Style Language Project"
    title: "Citation Style Language"
    url: "https://citationstyles.org/"
    note: "站内参考文献与引文格式（GB/T 7714、APA 7th、BibTeX、Wikipedia cite web）设计参考 CSL 分层结构。"
---

本规范定义 **Poke Amice Docs** 全站文献的 YAML Front Matter 字段标准、排版模板路由、工作流状态映射、音视频时间轴结构以及 **V2 零伪造与八道硬性校对验收门禁**。所有新入库稿件、原刊补扫及修订合并前均须符合本规范。

---

## 一、文献类型与版式路由（`archive_type` × `layout`）

站内每篇文献按原始媒介形态与研究用途进入对应版式，严禁混用：

| 文献类型（`archive_type` / 标记） | 推荐 `layout` | 核心数据载体 | 适用文献范围 |
| :--- | :--- | :--- | :--- |
| `interview_translation` / `developer_memoir` / `developer_message` | `interview-editorial` | `parallel_items` | 网页与纸媒主创访谈、回忆录连载、官方开发者寄语（自动按发表年份匹配 7 套年代视觉皮肤 `era_skin`） |
| `scan_translation` | `interview-editorial` | `scan_set` + `translation_segments` | 实体杂志、官方图鉴、攻略本、剧场版场刊的实扫页图与双栏热区对照译文 |
| `media_feature`（或 `source_kind: technical_report`） | `interview-editorial` | `parallel_items` | CEDEC / GDC 技术讲座纪要、发布会报道等记者客观叙述与引语混合体裁 |
| `source_record: true` | `single` | `source` + 结构化书目 | 在著作权保护期内不便转载全书正文的商业单行本、攻略本或馆藏导引卷宗 |
| `original_article`（或 `article`） | `original-article` / `single` | Markdown 正文 + `references` | 站长原创考证长文、版本调查与站点技术文档 |
| `gamefreak_director_column` / `gamefreak_legacy_blog` | `gamefreak-director` / `gamefreak-legacy-blog` | 双语正文与历史皮肤 | 增田顺一部长专栏（No.001–258）及 GAME FREAK 早期官方博客历史原貌复刻 |

---

## 二、核心必选字段与工作流映射

每篇入库文献的 Front Matter 顶部必须声明完整的来源字典（`source`）、工作流状态（`workflow`）与关联实体（`entities`）：

```yaml
title: "[访谈翻译] Nintendo DREAM 2011年7月号：『宝可梦 黑·白』角色与音乐开发秘话"
display_title: "角色与音乐是怎么一步步立起来的"
date: 2011-05-21
layout: interview-editorial
archive_type: interview_translation
interview_id: PKMN-0412
publication: "Nintendo DREAM"
issue: "2011年7月号（Vol.207）"
source_pages: "pp.18-25"
interviewee: "杉森建、增田顺一、景山将太"
interviewer: "Nintendo DREAM 编辑部"
translator: "Poke Amice 译校组"
original_lang: ja
translation_lang: zh-CN
source:
  title: "Nintendo DREAM 2011年7月号（Vol.207）"
  url: "https://example.org/original-or-archive-url"
  source_type: magazine_interview
  language: ja
  pages: "18-25"
workflow:
  scan: done
  preprocess: done
  ocr: done
  translation: done
  proofreading: done
  published: done
entities:
  people:
    - 杉森建
    - 增田顺一
    - 景山将太
  works:
    - 宝可梦 黑·白
  organizations:
    - GAME FREAK
  events: []
```

### 前端检索筛选口径映射

1. **校对状态（`workflow.proofreading`）**：
   - **已校对**（检索参数 `proof=proofed`）：`done`、`source-checked`、`reviewed`、`complete`（已完成人工核对原文、说话人归属与术语统一）。
   - **初译待校**（检索参数 `proof=draft`）：`draft`、`pending`、`processing`、`ai_draft`、`machine`（初译草稿或待对照原刊复核，卡片与正文显著标注状态）。
2. **原文语种（`source.language` / `original_lang`）**：
   - 使用标准 ISO 语言代码：`ja`（日文）、`en`（英文）、`zh`（中文）、`fr`（法文）、`es`（西班牙文）、`de`（德文）、`ko`（韩文）、`it`（意大利文），直接驱动检索中心与首页的「原文语种」分面过滤。

---

## 三、双语访谈段落规范（`parallel_items`）

`interview-editorial` 与 `parallel-translation` 版式统一采用 `parallel_items` 数组承载逐段原文与译文，严禁在 Markdown 正文中手写双语 HTML 块或双语对比表格：

```yaml
parallel_items:
  - role: commentary
    original: "2010年秋に発売された『ポケットモンスター ブラック・ホワイト』の開発陣に話を聞いた。"
    translation: "我们就 2010 年秋季发售的《宝可梦 黑·白》采访了核心开发团队。"

  - role: question
    speaker: "编辑部"
    chapter: "从零重绘 156 只新宝可梦的决断"
    original: "――今回はイッシュ地方の新ポケモンのみがクリア前に登場しますね。"
    translation: "——本作在通关前只会出现合众地区的新宝可梦，这是相当大胆的决定。"

  - role: answer
    speaker: "杉森建"
    pull: "如果想让老玩家再次体验第一次踏上草丛时的未知感，就必须让所有宝可梦都是陌生的面孔。"
    note: "合众图鉴共收录 156 种全新宝可梦，为历代首发新增数量之最。"
    original: "昔からのプレイヤーにも、もう一度『赤・緑』の草むらに足を踏み入れたときの未知の感覚を味わってほしかったんです。"
    translation: "我们希望陪伴系列多年的老玩家，也能再次体会当年在《红·绿》里第一次踏入草丛时的那种未知感。"
```

- **段落锚点与一键引用**：前端自动为每个条目生成 `#segment-1`、`#segment-2` 固定深链及 `§N` 段落链接复制按钮；点击或划词即可生成带精确出处的标准引文（GB/T 7714、APA 7th、BibTeX、Wikipedia `cite web`）或引文卡片，并支持自动附带页面上下文的一键报错。
- **结构节点（`type`）**：除对话回合外，可使用 `type: heading`（编者小标题须置 `original: ""`）、`type: image`（配图与双语图注 `caption` / `caption_original`）、`type: video` 或 `type: hr`。

---

## 四、原刊扫描双栏与热区规范（`translation_segments`）

实体书刊扫描文献需配置 `scan_set` 图集标识、印刷页码标签 `scan_page_labels` 与带归一化坐标框的 `translation_segments`：

```yaml
archive_type: scan_translation
scan_set: ndream-2011-07-bw
scan_page_labels:
  1: "封面"
  2: "P.18"
  3: "P.19"
translation_segments:
  - id: p18-s01
    scan_page: 2
    reading_page: 1
    region_type: question
    writing_direction: vertical
    scan_box: [0.68, 0.12, 0.24, 0.36] # [x, y, width, height]，取值 0.0–1.0
    speaker: "记者"
    original: "開発初期のコンセプトについて教えてください。"
    translation: "请谈谈开发初期的核心构想。"
```

- **单页 / 双页跨页模式**：扫描阅读器支持单页与双页对开切换、原刊竖排原文排印开关（`writing_direction: vertical`）、热区联动高亮，以及带 `#scan-page-N` 的**页链**一键复制。

---

## 五、带时间轴的音视频访谈规范（`media` & `timestamp`）

针对视频专访、播客对谈、GDC / CEDEC 录像演讲及直面会开发者访谈，可在 Front Matter 中声明 `media` 并在 `parallel_items` 回合上添加 `timestamp`（支持 `MM:SS` 或 `HH:MM:SS`），版式将自动渲染**时间轴播放器横栏、章节跳转轨道与段落级 `⏱ MM:SS` 点击跳播标签**：

```yaml
media:
  provider: youtube          # 可选：youtube | bilibili | audio | video | external
  embed_id: "dQw4w9WgXcQ"    # YouTube 视频 ID（bilibili 填 bvid；本地/直链音视频填 src）
  url: "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  title: "GAME FREAK 开发者圆桌访谈完整录像"
  duration: "28:45"
  chapters:
    - time: "00:00"
      title: "开场与企划缘起"
      segment: 1
    - time: "04:12"
      title: "通信交换与双版本构想"
      segment: 4

parallel_items:
  - role: question
    speaker: "主持人"
    timestamp: "04:12"
    chapter: "通信交换与双版本构想"
    original: "通信ケーブルを使った交換のアイデアはどこから生まれたのでしょうか。"
    translation: "使用连接线进行交换的构想最初是从哪里诞生的？"
```

- **交互行为**：点击任意章节胶囊或正文回合旁的 `⏱ 04:12` 按钮，嵌入式播放器（YouTube 隐私增强嵌入、Bilibili、原生 `<audio>` / `<video>`）会立即定位至对应秒数，同时同步浏览器地址栏 `#t=04:12` 深链并高亮当前发言段落；若仅登记外部音视频地址（`provider: external`），原片按钮会自动拼合 `?t=252` 时间戳参数。

---

## 六、实体图谱、图鉴回链与专题考证层

1. **四维实体图谱（`entities`）**：
   - `people`、`works`、`organizations`、`events` 由 `ruby tools/build-resource-index.rb` 汇总生成 `_data/resource-index.json`，驱动 [人物库](/people/)、[作品库](/works/) 与文章底部自动关联推荐；人物统一归并至规范 `/people/<slug>/` 档案页，消除异名与旧路径分叉。
2. **本篇提及图鉴层（`_data/post_lore.yml`）**：
   - 记录单篇访谈实际谈及的宝可梦物种、招式、特性、地点与设计概念，在文章末尾渲染可折叠的「本篇提到」图鉴卡片层。
3. **专题考证与 30 年开发编年史（`/topics/`）**：
   - 专题考证源数据位于 `data/pilot_topic_*.yml`、`data/master_intellectual_chronology.yml` 与 `data/cross_topic_network_analysis.yml`，由 `python tools/build-topics-site.py` 交叉核验全库文献并生成 `_data/topics_site.yml` 与 `_data/topic_backlinks.yml`。
   - 每条专题引文必须具备可核验的 `interview_id` 与原文锚点，自动精确回链至站内文章的 `#segment-N` 具体对话回合；尚未托管全文的原刊摘录须显式标记 `is_unpublished`，绝不生成死链。

---

## 七、V2 零伪造与八道硬性校对验收门禁

基于全库多轮文献审计制定的八道硬性质量门禁（详见仓库 `docs/ARCHIVE_ACCEPTANCE_SPEC_V2.md` 与自动化校验脚本），任何违反门禁的稿件不得合入主分支：

| 门禁编号 | 门禁名称 | 核心硬性验收标准 |
| :--- | :--- | :--- |
| **V2-G1** | **双语结构统一门** | 访谈与扫图页必须使用 `parallel_items` 或 `translation_segments`；正文禁止残留旧式双语 HTML 块或双语 Markdown 表格；非小标题段落禁止 `original` 或 `translation` 为空。 |
| **V2-G2** | **原文零伪造与 6-gram 忠实门** | **零容忍伪造外文原话或 AI 反向回译**；严禁以本站域名自指为文献来源；禁用“考证前言”“文献档案库说明”等伪学术综述；与原始网页/OCR 源做多分页 6-gram（拉丁文 12-gram）比对，全篇命中率须 **≥ 90%**。 |
| **V2-G3** | **译文防注水与语感一致门** | 日译中有效段落中位长度比 `med ≤ 0.90`（单段膨胀比 `> 1.15` 触发人工复核）；严禁臆测假名人名汉字或擅加履历背景；行内 `note` 禁留 `TODO`/`待确认` 工作笔记；门面叙述保持克制规范中文，受访者口头对话适度保留自然日系访谈语感，禁用互联网黑话与旧版非官方译名。 |
| **V2-G4** | **网页杂质与边界纯净门** | 彻底剥离原网页跨篇导航、关联文章推荐、购书广告、订阅 CTA 与页脚版权噪声（`noise_candidate == 0`），且剥离时不得截断任何真实访谈原句。 |
| **V2-G5** | **说话人归属与段落对齐门** | 全库禁用“受访嘉宾”等泛化占位名（命中数须为 **0**）；严禁将记者提问或编者按误标为受访开发者；问答回合与引号逐段对齐无错行。 |
| **V2-G6** | **去重与退役隔离门** | 归一化来源 URL（兼容域名迁移如 `gamasutra.com` ↔ `gamedeveloper.com`）在 `_posts/` 中唯一；已移入 `_drafts/retired-*` 的退役稿件严禁重回正式目录。 |
| **V2-G7** | **必需元数据与目录一致门** | `archive_type`、`source`、`workflow`、`entities` 齐全，且 `interview_id` 与主目录索引 1:1 严格对齐。 |
| **V2-G8** | **派生数据零断链同步门** | 任何增删文章、修改段落或更新标题后，必须同步重跑站点清单、实体索引、书刊档案与专题回链构建器，确保全站内部链接与锚点 **0 断链**。 |

---

## 八、参考文献（CSL）与构建校验命令

在考证文章或评注中引用外部学术文献、杂志或网页时，参考 CSL 分层规范在 Front Matter 中声明 `references`{% include citation-ref.html id="csl-project" %}，并在正文中插入 Liquid 引用标记：

```yaml
references:
  - id: famitsu-1996-review
    type: magazine
    authors:
      - 週刊ファミ通編集部
    year: 1996
    title: "ポケットモンスター 赤・緑 クロスレビュー"
    publication: "週刊ファミ通"
    issue: "1996年3月号"
    pages: "32-33"
    language: ja
```

正文插入 `{% raw %}{% include citation-ref.html id="famitsu-1996-review" %}{% endraw %}` 后，将自动生成正文上标编号与文末参考文献卡片。

### 本地派生索引与构建校验命令速查

```powershell
# 1. 更新实体索引与人物/作品/组织/事件聚合页
ruby tools/build-resource-index.rb

# 2. 更新 14 个研究专题、30 年开发编年史与文章 #segment-N 回链
python tools/build-topics-site.py

# 3. 更新书刊档案（/books/）书目交叉引用与纸本杂志分期总表
python tools/build-print-archive.py

# 4. 重算全站文献统计清单（驱动首页、检索中心与英文层计数）
python tools/site_inventory.py build

# 5. 运行检索分面单测与局部页面快速渲染校验
node --test tools/tests/test_search_engine.mjs
ruby tools/preview-pages.rb --css / /search/ /topics/ /books/ /wanted/ /metadata-schema/
```

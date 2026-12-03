---
title: "百宝箱 · 站内工具"
permalink: /toolbox/
layout: single
search: true
sitemap: true
categories: [站点, 工具]
tags: [百宝箱, 站内工具, 使用说明]
archive_type: site_tooling
summary: "宝可梦友会站内工具、工作流、公开数据和开发笔记的说明：图片检索、调色台、作品与合集、老网页档案、今日宝事、宝可旅图、更新日志编辑台、图片标注、作品库接口等。"
sidebar:
  nav: "toolbox"
toc: true
toc_label: "目录"
toc_sticky: true
---

宝可梦友会做资料时用到的工具，大部分也开放给访客使用。这里按「线路」整理：**T 线**是打开就能用的站内工具，**W 线**是从原始资料到发布的工作流，**D 线**是可以直接拿去用的公开数据，**N 线**是做这些东西时的开发笔记。每一站一篇说明，写清楚能做什么、怎么用、有什么限制。

主站入口：[pokeamice.com/toolbox/](https://pokeamice.com/toolbox/)。

## T 站内工具

| 站号 | 工具 | 用来做什么 | 入口 |
| --- | --- | --- | --- |
| T01 | [图片检索](/toolbox/image-search/) | 按名称、标签、文件名找站内图片，支持宝可梦常用译名 | [打开](https://pokeamice.com/image-search/) |
| T02 | [Game Snapshot](/toolbox/game-snapshot/) | 用台词、角色、地点检索游戏截图 | [打开](https://pokeamice.com/game_gallery/) |
| T03 | [杂志资料库](/toolbox/magazine/) | 读完整扫描页，点版面区域看日中对照 | [打开](https://pokeamice.com/magazine/) |
| T04 | [今日宝事 Event](/toolbox/event/) | 查宝可梦活动、发售和纪念日，排进自己的日程 | [打开](https://pokeamice.com/event/) |
| T05 | [宝可旅图 Tour](/toolbox/tour/) | 在地图上找宝可梦中心、井盖、打卡地和活动会场 | [打开](https://pokeamice.com/tour/) |
| T06 | [Pokémon Today](/toolbox/today/) | 看某一天正在进行的活动和宝可梦之日 | [打开](https://pokeamice.com/today/) |
| T07 | [Docs 检索与索引](/toolbox/docs-search/) | 按人物、作品、组织、年份查访谈与资料 | [打开](/search/) |
| T08 | [宝可梦设计者表](/toolbox/designers/) | 查每只宝可梦的主设计者和出处 | [打开](https://pokeamice.com/designers/) |
| T09 | [访客统计](/toolbox/visitor-stats/) | 看全站真人访问量，以及它是怎么算出来的 | [打开](https://pokeamice.com/visitor/) |
| T10 | [调色台](/toolbox/color/) | 按颜色找全站的图，还可以找两种颜色的配色 | [打开](https://pokeamice.com/lab/color/) |
| T11 | [作品与合集](/toolbox/works/) | 每部作品现在有哪些活动、截图和访谈；文章按合集排好顺序 | [打开](https://pokeamice.com/lab/works/) |
| T12 | [宝可梦中心老网页档案](/toolbox/pc-archive/) | 1999–2018 年宝可梦中心网店和博客的存档复刻 | [打开](https://pokeamice.com/pc-archive/) |
| T13 | [可领奖牌](/toolbox/medals/) | 宝可梦 HOME 现在能领的纪念奖牌，按截止日排 | [打开](https://pokeamice.com/event/?view=medals) |

## W 工作流

| 站号 | 文档 | 内容 |
| --- | --- | --- |
| W01 | [本地编辑工具索引](/local-editing-tools/) | 扫描图分区 → VLM OCR → 校对 → 翻译评注 → 扫描对照页 |
| W02 | [资料元数据规范](/metadata-schema/) | 文章 front matter 里的来源、工作流状态、人物 / 作品关系字段 |
| W03 | [旧平台文章迁移](/article-migration-guide/) | 微博、公众号、Notion 长文和图片迁成 Markdown |
| W04 | [更新日志编辑台](/toolbox/updates-desk/) | 每周起草、核对三个站的更新日志，站长勾选后同步发布 |
| W05 | [官网条目入库](/toolbox/official-intake/) | 官网新闻先进线上栏，每期勾选一次进活动库 |
| W06 | [图片标注](/toolbox/image-annotation/) | 给图里的宝可梦框出位置，供图片检索和文章页尾模块使用 |

## D 公开数据

| 站号 | 数据 | 内容 | 地址 |
| --- | --- | --- | --- |
| D01 | [作品库](/toolbox/data-works/) | 393 条作品的统一 ID 和中日英名称，可按名字查 | [`/data-center/api/v1/works`](https://pokeamice.com/data-center/api/v1/works) |
| D02 | [宝可梦井盖](/toolbox/data-pokelids/) | 491 块宝可梦井盖的位置和对应宝可梦 | [`/data-center/pokelids.json`](https://pokeamice.com/data-center/pokelids.json) |
| D03 | [每日简报](/toolbox/data-digest/) | 未来 120 天每天的活动和宝可梦之日 | [`/event/shared/daily-digest.json`](https://pokeamice.com/event/shared/daily-digest.json) |
| D04 | [站内 ID 对照](/toolbox/data-entities/) | 宝可梦、地点、活动、作品、人物等的站内 ID | [`/event/shared/entity-index.json`](https://pokeamice.com/event/shared/entity-index.json) |

## N 开发笔记

| 站号 | 笔记 | 讲什么 |
| --- | --- | --- |
| N01 | [一台小服务器跑全站](/toolbox/notes-small-server/) | 内存怎么分、出事时先停谁、哪些交给 CDN |
| N02 | [真人访客怎么数](/toolbox/notes-real-visitors/) | 伪装爬虫、统计口径和三层拦截 |
| N03 | [不写脚本的交互页](/toolbox/notes-css-only/) | 用单选框和 CSS :has 做筛选，WordPress 正文里的限制 |
| N04 | [页尾互动模块](/toolbox/notes-endplay/) | 找一找、放大镜、取色怎么按页面挑、怎么跳回正文 |
| N05 | [CDN 缓存踩过的坑](/toolbox/notes-cdn/) | 压缩头、查询参数、回源超时和刷新顺序 |

## 截图说明

T01–T09 的截图在 2026-11-01 用普通桌面浏览器（宽 1280）截取，T10–T13 和 W04–W06 的截图截于 2026-12-03；界面以后可能会变；发现和实际页面对不上，欢迎到主站「[向我提问吧](https://pokeamice.com/qa/)」告诉我们。

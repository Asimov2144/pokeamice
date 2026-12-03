---
title: "D04 站内 ID 对照"
permalink: /toolbox/data-entities/
layout: single
search: true
sitemap: true
categories: [站点, 工具]
tags: [百宝箱, 公开数据, ID]
archive_type: site_tooling
summary: "宝可梦、地点、活动、作品、地区、路线、文档、人物在宝可梦友会站内的 ID 和中文名，几个子站互相链接都靠它。"
sidebar:
  nav: "toolbox"
toc: true
toc_label: "目录"
toc_sticky: true
---

**地址：** [`/event/shared/entity-index.json`](https://pokeamice.com/event/shared/entity-index.json)（约 580 KB）

宝可梦友会的几个子站，互相链接时都用站内 ID：一只宝可梦、一个地点、一部作品、一篇 Docs 文章，都有固定的 ID。这份文件列出所有 ID 和对应的中文名，方便把站内的东西对上号。

## 包含哪些

| 类别 | 内容 | ID 举例 |
| --- | --- | --- |
| `pokemon` | 全国图鉴编号和中文名，另有形态表 | `0025` → 皮卡丘 |
| `place` | 打卡旅图的地点 | `carrot_tower` → 胡萝卜塔-Game Freak |
| `event` | 今日宝事的活动（附开始日期）和活动系列 | |
| `work` | 作品（和 [D01 作品库](/toolbox/data-works/) 同一套） | `anime-journeys` → 宝可梦 旅途 |
| `region` | 地区和城市 | `city_beijing` → 北京 |
| `route` | 打卡旅图的历史路线 | `gamefreak` → Game Freak 与作品开发 |
| `document` | Docs 文章（附日期） | |
| `person` | Docs 人物页 | `abe-kyoko` → 阿部杏子 |

每一类下面是 `[ID, 中文名]` 或 `[ID, 中文名, 日期]` 的列表。文件顶部的 `version` 在内容变化时会改变，可以用它判断要不要重新下载。

## 使用须知

- 数据可以直接读取。做成别的工具或转载时，请注明来自宝可梦友会，并链接回这一页。
- 字段以后可能会增加；如果要删除或改名，会先在这一页说明。
- 请缓存结果，不要高频轮询；文件本身每天只更新一次左右。

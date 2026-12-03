---
title: "D01 作品库"
permalink: /toolbox/data-works/
layout: single
search: true
sitemap: true
categories: [站点, 工具]
tags: [百宝箱, 公开数据, 作品, API]
archive_type: site_tooling
summary: "宝可梦游戏、动画、剧场版、漫画的统一作品 ID 和中日英名称，今日宝事、打卡旅图和 Docs 共用；JSON 接口，可以按名字查。"
sidebar:
  nav: "toolbox"
toc: true
toc_label: "目录"
toc_sticky: true
---

**地址：** [`/data-center/api/v1/works`](https://pokeamice.com/data-center/api/v1/works)

宝可梦友会几个子站都用同一套作品 ID，例如 `work:pokemon-scarlet-violet`。作品库把它们和中日英名称、发售年份、世代、开发商等信息放在一起，可以按名字查询。

现在共 393 条：6 个系列伞，加上主系列 26、外传 179、动画 8、剧场版 63、漫画 111。

## 查询

| 写法 | 作用 |
| --- | --- |
| `/data-center/api/v1/works` | 全部（默认一次 500 条） |
| `?q=朱紫` | 按名字查，中文、日文、英文、站内惯用简称都可以 |
| `?kind=game` | 按类型：`game`、`anime`、`movie`、`manga`、`umbrella` |
| `?series=main` | 按系列：`main`、`spinoff`、`anime`、`movie`、`manga` |
| `?core=1` | 只要核心作品 |
| `?year_from=2019&year_to=2022` | 按发售年份 |
| `?offset=0&limit=100` | 分页，`limit` 最多 1000 |
| `/data-center/api/v1/works/pokemon-scarlet-violet` | 查单部作品，前面的 `work:` 可以省略；返回的单条记录还带别名列表 |

## 返回的字段

```json
{
  "success": true,
  "total": 1,
  "works": [{
    "id": "work:pokemon-scarlet-violet",
    "kind": "game",
    "series": "main",
    "name": "宝可梦 朱／紫",
    "shortName": "朱／紫",
    "title_en": "Pokémon Scarlet and Violet",
    "title_ja": "ポケットモンスター スカーレット",
    "year": 2022,
    "generation": 9,
    "developer": "Game Freak",
    "platform": "Nintendo Switch / Nintendo Switch 2"
  }]
}
```

上面省略了部分字段，实际还有 `parentId`（所属系列伞）、`core`、图标地址等。

## 数据从哪来

由三个来源合成：今日宝事的作品目录（ID 以它为准）、Docs 站的作品库、宝可梦百科的作品条目。

## 使用须知

- 数据可以直接读取。做成别的工具或转载时，请注明来自宝可梦友会，并链接回这一页。
- 字段以后可能会增加；如果要删除或改名，会先在这一页说明。
- 请缓存结果，不要高频轮询；文件本身每天只更新一次左右。

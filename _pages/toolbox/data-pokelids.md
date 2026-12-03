---
title: "D02 宝可梦井盖"
permalink: /toolbox/data-pokelids/
layout: single
search: true
sitemap: true
categories: [站点, 工具]
tags: [百宝箱, 公开数据, 井盖, ポケふた]
archive_type: site_tooling
summary: "日本各地宝可梦井盖（ポケふた）的位置、地址和对应宝可梦，打卡旅图的井盖图层就是读这份数据。"
sidebar:
  nav: "toolbox"
toc: true
toc_label: "目录"
toc_sticky: true
---

**地址：** [`/data-center/pokelids.json`](https://pokeamice.com/data-center/pokelids.json)（约 1 MB）

宝可梦井盖（ポケふた）是日本各地设置的宝可梦图案井盖。这份数据整理了每一块井盖的位置、地址和对应的宝可梦，现在共 491 块。[宝可旅图](https://pokeamice.com/tour/) 的井盖图层就是读这一份。

## 一条记录

```json
{
  "id": "pokelid-1",
  "name": "指宿市-伊布",
  "coords": [31.237194, 130.642861],
  "address": "鹿児島県指宿市湊1丁目1-1",
  "prefectureName": "鹿儿岛",
  "cityName": "指宿市",
  "pokemon": [{ "id": "0133", "name": "伊布", "jpName": "イーブイ" }],
  "titleLink": "https://local.pokemon.jp/manhole/desc/1/?is_modal=1"
}
```

上面只列了常用字段，实际还有宝可梦编号、图片地址、更新时间、状态等。

- `coords` 是 `[纬度, 经度]`。做 GeoJSON 时要反过来写成 `[经度, 纬度]`。
- `titleLink` 指向官方「ポケふた」页面上对应的那一块。

## 数据从哪来

位置和宝可梦对照整理自官方「ポケふた」网站。井盖图片的版权归原权利人。

## 使用须知

- 数据可以直接读取。做成别的工具或转载时，请注明来自宝可梦友会，并链接回这一页。
- 字段以后可能会增加；如果要删除或改名，会先在这一页说明。
- 请缓存结果，不要高频轮询；文件本身每天只更新一次左右。

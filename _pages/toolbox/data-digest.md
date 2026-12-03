---
title: "D03 每日简报"
permalink: /toolbox/data-digest/
layout: single
search: true
sitemap: true
categories: [站点, 工具]
tags: [百宝箱, 公开数据, 今日宝事, 机器人]
archive_type: site_tooling
summary: "未来 120 天每一天的活动开始、结束、进行中和宝可梦之日，一个静态文件，群聊机器人每天早上就是读它出图。"
sidebar:
  nav: "toolbox"
toc: true
toc_label: "目录"
toc_sticky: true
---

**地址：** [`/event/shared/daily-digest.json`](https://pokeamice.com/event/shared/daily-digest.json)（约 190 KB，压缩传输约 27 KB）

一次请求拿到未来 120 天每一天的情况：哪些活动当天开始、当天结束、正在进行，那天是哪只宝可梦的「宝可梦之日」，以及历史上的今天。适合做群聊机器人、桌面小组件这类每天读一次的工具。

## 结构

```json
{
  "version": 1,
  "timezone": "Asia/Shanghai",
  "range": { "from": "2026-10-03", "to": "2027-02-01", "today": "2026-10-04" },
  "days": {
    "2026-10-10": {
      "weekday": 6,
      "starting": ["活动 id", "…"],
      "ending":   ["活动 id", "…"],
      "ongoing":  ["活动 id", "…"],
      "major":    ["活动 id", "…"],
      "pokemonDays": [{ "name_zh": "七夕青鸟", "dex": [334] }],
      "onThisDay": [{ "kind": "history", "year": 2008, "title": "…" }]
    }
  },
  "events": {
    "活动 id": { "title": "…", "start": "2026-10-08", "end": "2026-10-12", "scale": "major", "url": "…" }
  }
}
```

- `days` 里只放活动 id，活动内容在 `events` 里只存一份。
- `starting`、`ending`、`ongoing` 各自独立：想发「今日开始」就读 `starting`，「最后机会」读 `ending`，「只推大型」读 `major`。
- 每天的列表已经排好：规模大的在前，再按开始时间。
- 只有约 3% 的活动有具体时刻（`startTime`、`tz`），其余都是整天的活动；日本活动的时区是 `Asia/Tokyo`。

## 更新

每天凌晨生成一次。判断「今天」请用你自己的本地日期，不要用 `range.today`（那是生成文件的日期）。不含历史、日常、资讯类条目。

## 使用须知

- 数据可以直接读取。做成别的工具或转载时，请注明来自宝可梦友会，并链接回这一页。
- 字段以后可能会增加；如果要删除或改名，会先在这一页说明。
- 请缓存结果，不要高频轮询；文件本身每天只更新一次左右。

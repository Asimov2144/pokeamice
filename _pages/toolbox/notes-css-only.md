---
title: "N03 不写脚本的交互页"
permalink: /toolbox/notes-css-only/
layout: single
search: true
sitemap: true
categories: [站点, 工具]
tags: [百宝箱, 开发笔记, WordPress, CSS]
archive_type: site_tooling
summary: "主站时间轴的线路筛选只用单选框和 CSS :has。在 WordPress 正文里做交互的几条限制和对策。"
sidebar:
  nav: "toolbox"
toc: true
toc_label: "目录"
toc_sticky: true
---

[主站时间轴](https://pokeamice.com/pokeamice-timeline/) 是一张宝可梦系列历史的线路图，可以按游戏、动画、剧场版、卡牌、线下活动筛选。整页只有 HTML 和 CSS，一行脚本都没有。

## 为什么不写脚本

主站的页面正文存在 WordPress 里。正文里的内联脚本会被编辑器和过滤器改写，例如 `&` 会被转义，脚本因此出错。可以另外挂一个脚本文件，但那就要改插件、走上线流程。纯 CSS 的写法可以直接写在正文里，随页面一起发布。

## 筛选怎么做

1. 一组单选框，每个代表一条线路（全部、游戏、动画……），视觉上做成按钮。
2. 每个节点带上自己的线路类名，例如 `l-game`。
3. 用 `:has()` 判断哪个单选框被选中，再隐藏不属于这条线路的节点：

```css
.pamtl:has(#pamtl-r-game:checked) .pamtl-node:not(.l-game) { display: none; }
```

4. 同样的写法也能隐藏整个空了的年份和时代，以及筛选时不再准确的计数。

## 几条限制

- **主题样式会抢优先级**：主题对正文里的 `p`、`ul` 有自己的边距。自己的选择器要多加一层类名，例如 `.pamtl .pamtl-note`，才压得住主题。
- **自动加图标的插件**：主站有个插件会给正文里的宝可梦名字加图标。在正文里放一条约定好的注释，可以让它跳过整页。
- **类名前缀要唯一**：同一套主题下，别的页面已经用过的前缀不能再用，否则样式会互相串。

## 学到的

- 能用 CSS 完成的交互，就不要引入脚本；发布和回滚都更简单。
- `:has()` 让「状态在上、效果在下」的筛选写得很直接。不支持它的旧浏览器，只是看不到筛选效果，内容照常显示。

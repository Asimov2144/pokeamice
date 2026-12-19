# 英文 / 日文首页（2026-12-19）

`/en/` 和 `/ja/` 改用中文首页的骨架与样式表。先出样张（`en.html`、`ja.html`、`compare-*.jpg`，由 `gen.py` 生成），站主同意后写成正式页面。

## 正式页面由哪些文件组成

| 部分 | 文件 |
|---|---|
| 版式 | `_layouts/language-home.html`、`_includes/lang-home/` |
| 条目、年表、索引的数据 | `_plugins/language_home.rb`（读现有帖子和 `_ja`，不另存一份） |
| 两种语言的界面字、媒体名、作品名、要跳过的帖 | `_data/language_home.yml` |
| 筛选、搜索、排序、页签 | `assets/js/language-home.js` |
| 新增样式（中 / EN / 日 切换、夜间补色、手机页头） | `assets/css/language-home.css` |

被取代而删掉的：`japanese-archive` 版式与样式、`japanese_discovery.rb`、`_includes/japanese/icons.html`、`_includes/english/tiles.html`。

## 定下来的做法

- 卡片只放“这种语言能读的篇数”。英文 = 英文原文访谈 + 已发表的英译 + 带 `english:` 块的帖；日文 = `_ja`。日文原文仍不另做日文页（10-05 的决定）。
- 英文卡片有三种标签：English original（原文就是英文）、English translation（已发表的英译，名单在 `language_home.yml` 的 `translated`）、AI translation（本站翻译，未校对）。
- 有 AI 英译的帖自动排在最前，前台大卡换成这几篇；没有时大卡显示最新一篇。
- 旧锚点（`/ja/#operator`、`#y2019` 等）都还能到对应页签。
- 文章页 `?view=original` 只管这一次打开，不改读者存下的偏好；首页的“英文原文”卡用它直接打开原文。
- 顶栏导航在手机上先让标题和语言切换，放不下的进菜单；最早两款年代皮肤的导航自成一行。

## 还没做

- 图块、右栏索引通向的人物、作品、时间线、图谱页仍是中文界面。
- `/en/interviews/` 等四个英文子页还是旧版式，夜间主题也没跟上。
- 7 部作品没有英文 / 日文名，卡片上不显示它们的图标。

## 顺带看到、没有改的

- 中文首页夜间主题下，搜索栏的条数看不见（`.front__count b`），年表和来源的底色仍是白的。
- 没有头像的人名前面是一个方框：样式点名 Font Awesome 6，页面加载的是 `@latest`。
- `tools/check_english_discovery.py`、`check_internal_links.py` 要读 `._site-seo-checks/entity-manifest.json`，仓库里没有脚本生成它；缺这份清单时前者会误报三条“interview”错误。

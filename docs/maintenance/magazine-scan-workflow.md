# 杂志扫描收录标准工作流（v2 · PokeAmiceScanner → 站内双视图存档）

本文档定义当前仓库新增杂志扫描件的**唯一权威工作流**（`prepare-scanner-export.py` → `import-scan-set.py` → `scan-boxes.py` → 人工精校 → 全站数据同步）。旧版切块标注脚本（`publish_scan_archive_docs.py`、`ocr_rework_loop.py` 等）仅供历史批次参考，新增扫描件请一律走本流程。

---

## 一、全链路 6 步流程

### 1. 导出预检与标准目录转换（`tools/prepare-scanner-export.py`）
从 `PokeAmiceScanner` 导出的目录（`export-manifest.json` + `0001.jpg..`）出发，先人工肉眼浏览每张图，确认**刊名、期号、实际页码、无关/混入页、以及四边是否存在书脊裁切缺字**：

```powershell
# 1) 检视导出目录分辨率与四边墨迹裁切预警
python tools/prepare-scanner-export.py inspect "P:\PokeAmiceScanner\Data\scan-exports\<导出目录>"

# 2) 按实际页码筛选命名，生成 300dpi archive/ 原件 + 2048px web/ 网页图，并登记到 design/scan_sets_2026-09.json
python tools/prepare-scanner-export.py prepare "P:\PokeAmiceScanner\Data\scan-exports\<导出目录>" `
  --slug <set-slug> `
  --pages "0001:TOC:1,0002:P06:6,..." `
  --publication "<日文刊名>" `
  --publication-zh "<中文刊名>" `
  --issue "<期号>" `
  --date YYYY-MM-DD `
  --publisher "<出版社>" `
  --register
```

完成后在 `design/scan_sets_2026-09.json` 中为该 `slug` 补充 `features`（`slug`、`title_ja`、`kind`、`people`、`speaker_map`、`interviewer`、`works`、`tags`、`plate_only`、`files`）。

### 2. 高清整页视觉转写与初译建帖（`tools/import-scan-set.py`）
确保已配置 `DASHSCOPE_API_KEY`（或 `VLM_OCR_API_KEY`）与 `DEEPSEEK_API_KEY`：

```powershell
# 1) 调用 qwen3.8-max 对 300dpi 原图整页高分辨率转写（缓存至 data/cache_scan/<slug>/）
python tools/import-scan-set.py ocr <set-slug> --workers 4

# 2) 检查各页识别标题与字数，确认无缺页或整段漏识
python tools/import-scan-set.py pages <set-slug>

# 3) DeepSeek 术语表初译 + 生成 _posts/YYYY-MM-DD-scan-<feature-slug>.md + 元数据丰富
python tools/import-scan-set.py build <set-slug>
python tools/import-scan-set.py enrich <set-slug>
```

### 3. 页图上传腾讯云 COS 图床（`gallery.pokeamice.com`）
页图不入 git 仓库，统一托管在腾讯云 COS（`scan-archive/<feature-slug>/pages/*.jpg`）。脚本会自动从环境变量或向上递归查找 `pokeamice/event/.env`（兼容 git worktree）：

```powershell
python tools/import-scan-set.py upload <set-slug>
```

### 4. 页图热区坐标与纵横排标注（`tools/scan-boxes.py`）
为每条文本生成 0–1000 相对坐标（`scan_box` / `scan_boxes`）并用 RapidOCR 判定纵横排，使前端 `interview-body-scan.html` 支持「阅读 / 档案」双视图联动高亮：

```powershell
python tools/scan-boxes.py run <set-slug> --workers 4
python tools/scan-boxes.py apply <set-slug>
python tools/scan-boxes.py report <set-slug>
```

### 5. 逐页对照原图人工精校（核心质量门槛）
对照每一张原刊扫描图，逐条核查并精校：
- **日文原文（`original`）**：修正 OCR 漏字、跨栏错序、振假名误并入、说话人归属错误，并同步回写 `data/cache_scan/<slug>/*.txt` 留档；
- **中文译文（`translation` / `speaker`）**：去除机翻直译腔、统一站内宝可梦专名与人名、清零残余假名/日式引号 `「」『』`/日文中点 `・`/全角空格 `\u3000`；
- **结构与状态**：将所有已校对条目 `review_status` 标为 `verified`，设置 `pending_review_regions: 0`，更新 `workflow.translation: manual-proofread`、`workflow.proofreading: source-checked` 及 `review_scope`。

### 6. 全站数据联动与一键审计
一篇新扫描件上线前，同步补齐以下外围数据并跑审计脚本：
1. `_data/covers.yml`：运行 `python tools/build-cover-dims.py` 补全 COS 页图宽高；
2. `data/pokemon_1000_interviews.csv` & `.json`：分配新 `PKMN-xxxx` 编号登记；
3. `_data/wanted.yml`：若命中待收清单，更新状态、关联新帖与原刊说明；
4. `_data/quotes.yml`（及 `design/quotes-review.txt`）：精选 3–5 条代表金句；
5. `assets/img/people/` & `_data/people.yml`：如原刊含清晰且站内缺年份的开发者肖像，裁切入库并重跑 `tools/build-people.py` / `tools/build-people-profiles.py`；
6. 衍生索引重算（注意 `build-post-lore.py` 必须带 `--only <无日期前缀slug>`，避免全站 1,200+ 篇重跑，且先 `git add _posts/...` 再跑 `--collect`）：
   ```powershell
   git add _posts/YYYY-MM-DD-scan-<feature-slug>.md
   python tools/build-post-lore.py --only scan-<feature-slug>
   python tools/build-timeline.py
   python tools/build-feed.py
   python tools/site_inventory.py build
   ```
7. 一键全检：

```powershell
python tools/check-scan-post-sync.py _posts/YYYY-MM-DD-scan-<feature-slug>.md --strict
```

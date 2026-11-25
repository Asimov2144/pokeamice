"""微博碎片 → App 数据（assets/data/app/fragments/）。

和 /notes/weibo/ 用同一份源（P:/weibo/_work 的 dataset.json + analysis.jsonl），同一套
作品 / 宝可梦识别（weibo_mentions），所以两边的条数、分类、贴纸对得上。网页那边的版式
（软木板、便签、照片编排）是网页自己的设计，这里只导内容，App 用自己的版式。

产物
  fragments/index.json   总数、分类（名字 / 颜色 / 条数）、年份（条数 / 文件）、作品与宝可梦的出现次数
  fragments/<year>.json  这一年的碎片，新的在前

每条
  id      碎片 id（网页锚点是 f-<id>）
  d       "YYYY-MM-DD HH:MM"，发帖时的北京时间
  text    原文；链接是 [字](https://…) 的写法，换行是 \n
  cat     分类，可能为空
  topics  话题词，最多三个
  rs      有依据的程度 0–3（模型给的，网页「只看有依据的」是 rs >= 2）
  imgs    [{u, w, h}] 全部配图，原比例
  works   提到的作品名（和 works.json 的 name 一致）
  dex     提到的宝可梦全国编号
  q       只用来搜索的字：图中字与图片说明（小写）；不要显示
  url     原微博
  post    这条是某篇长文的预告时，那篇长文在 posts/ 里的 id
  video   原帖带视频（没有收录）

用法：python tools/export-weibo-fragments.py [--out assets/data/app]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, OrderedDict
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from weibo_common import WORK, img_url  # noqa: E402
import weibo_mentions  # noqa: E402

CATS = OrderedDict([
    ("考据观察", "#b5532f"), ("情报新闻", "#2f6fb5"), ("人物与制作", "#7a4fa3"), ("原型与现实", "#3a8a5a"),
    ("资料与扫描", "#8a7a2f"), ("随想吐槽", "#c0577f"), ("对战与卡牌", "#c0892f"), ("日常杂项", "#777777"),
    ("周边与展会", "#2f8a8a"), ("同人与创作", "#a3504f"),
])

BRACKETS = re.compile(r"[\[\]\(\)（）【】]")
DATE_PREFIX = re.compile(r"^\d{4}-\d{2}-\d{2}-")


def post_id(stem: str) -> str:
    """和 export-docs-archive.py 的文章 id 同一个算法（去日期前缀、去括号、并连字符）。"""
    return re.sub(r"-{2,}", "-", BRACKETS.sub("", DATE_PREFIX.sub("", stem))).strip("-")


_dims: dict[str, tuple[int, int]] = {}


def dims(rel: str) -> tuple[int, int]:
    name = rel.rsplit("/", 1)[-1]
    if name not in _dims:
        try:
            from PIL import Image
            with Image.open(WORK / "cos" / name) as im:
                _dims[name] = im.size
        except Exception:
            _dims[name] = (4, 3)
    return _dims[name]


def article_posts() -> dict[str, str]:
    """mid of an announcement post -> id of the long article in posts/ (the post's file stem)."""
    path = WORK / "articles.json"
    if not path.exists():
        return {}
    import importlib.util
    spec = importlib.util.spec_from_file_location("bwp", ROOT / "tools" / "build-weibo-posts.py")
    bwp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bwp)
    arts = json.loads(path.read_text(encoding="utf-8"))
    first: dict[str, str] = {}
    for a in arts:
        first[a["id"]] = min(first.get(a["id"], "9"), a["d"])
    out = {}
    for a in arts:
        aid = a["id"]
        if aid == bwp.EXISTING:
            out[a["post"]] = post_id("2024-10-24-[长文]-拨云见日-从百代市到水脉图书馆")
        elif aid in bwp.SLUGS:
            out[a["post"]] = post_id(f"{first[aid][:10]}-{bwp.SLUGS[aid]}")
    return out


def dump(path: Path, obj) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    path.write_text(text + "\n", encoding="utf-8", newline="\n")
    return len(text.encode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "assets" / "data" / "app"))
    args = ap.parse_args()
    out = Path(args.out) / "fragments"

    data = json.loads((WORK / "dataset.json").read_text(encoding="utf-8"))
    posts = sorted(data["posts"], key=lambda p: p["d"], reverse=True)
    ana = {}
    apath = WORK / "analysis.jsonl"
    if apath.exists():
        for line in apath.read_text(encoding="utf-8").splitlines():
            if line.strip():
                o = json.loads(line)
                if "_err" not in o:
                    ana[o["id"]] = o
    mid_to_post = article_posts()
    post_ids = {post_id(f.stem) for f in (ROOT / "_posts").glob("*.md")}  # 仓库里的 posts/ 是旧的，部署时才重导

    by_year: dict[str, list] = OrderedDict()
    cat_n, work_n, dex_n = Counter(), Counter(), Counter()
    dex_name: dict[int, str] = {}
    for p in posts:
        o = ana.get(p["id"], {})
        cat = o.get("category") if o.get("category") in CATS else ""
        topics = [t for t in (o.get("topics") or []) if isinstance(t, str)][:3]
        ocr = (o.get("ocr") or "").strip() if isinstance(o.get("ocr"), str) else ""
        cap = (o.get("caption") or "").strip() if isinstance(o.get("caption"), str) else ""
        rs = o.get("research") if isinstance(o.get("research"), int) else 0
        ws, sp = weibo_mentions.find(p["text"], " ".join(topics), cap, ocr)
        item = {"id": p["id"], "d": p["d"][:16], "text": p["text"].strip()}
        if cat:
            item["cat"] = cat
            cat_n[cat] += 1
        if topics:
            item["topics"] = topics
        if rs:
            item["rs"] = rs
        if p["imgs"]:
            item["imgs"] = [{"u": img_url(r), "w": dims(r)[0], "h": dims(r)[1]} for r in p["imgs"]]
        if ws:
            item["works"] = [w["name"] for w in ws]
            work_n.update(item["works"])
        if sp:
            item["dex"] = [s["id"] for s in sp]
            dex_n.update(item["dex"])
            for s in sp:
                dex_name[s["id"]] = s["zh"]
        q = " ".join(x for x in (cap, ocr) if x).lower()
        if q:
            item["q"] = q
        mid = p.get("mid")
        if mid:
            item["url"] = f"https://m.weibo.cn/detail/{mid}"
            post = mid_to_post.get(mid)
            if post and post in post_ids:
                item["post"] = post
        if p.get("video"):
            item["video"] = True
        by_year.setdefault(p["d"][:4], []).append(item)

    total_bytes = 0
    years = []
    for year, items in by_year.items():
        size = dump(out / f"{year}.json", {"year": int(year), "items": items})
        total_bytes += size
        years.append({"year": int(year), "count": len(items), "file": f"fragments/{year}.json", "bytes": size})
    index = {
        "schema_version": 1,
        "latest": posts[0]["d"][:16] if posts else None,
        "total": len(posts),
        "page": "https://docs.pokeamice.com/notes/weibo/",
        "note": "分类、话题与图片检索信息由模型生成，可能有误；每条的 url 可对照原帖。",
        "categories": [{"name": c, "color": col, "count": cat_n[c]} for c, col in CATS.items()],
        "years": years,
        "works": [{"name": n, "count": c} for n, c in work_n.most_common()],
        "dex": [{"id": i, "name": dex_name[i], "count": c} for i, c in dex_n.most_common()],
    }
    total_bytes += dump(out / "index.json", index)
    print(f"fragments: {len(posts)} in {len(years)} years, {total_bytes} bytes -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

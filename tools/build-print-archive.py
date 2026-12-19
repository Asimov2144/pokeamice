#!/usr/bin/env python3
"""书刊档案（/books/）数据构建器：把书籍书目、全站交叉引用与纸本杂志分期档案合一。

    python tools/build-print-archive.py    # 读 _data/books_catalog.yml + _posts/ + _data/wanted.yml，写 _data/print_archive.yml

设计原则：
1. 书籍（单行本著作、官方图鉴与攻略本、MOOK／场刊／附册）以 _data/books_catalog.yml 为权威书目来源；
   本脚本自动解析 post_globs（站内已收扫描或来源登记页）与 mention_regex（全站访谈／扫描正文提及），
   统计跨文献关联，绝不编造原文或页图。
2. 纸本杂志自动整合全站所有纸本杂志扫描／刊载帖与 _data/wanted.yml 原刊线索，按「刊物 → 期号」聚合
   （例如 illustration No.229 下的 8 篇扫描、SWITCH Vol.39 No.11 下的 3 篇扫描、Nintendo DREAM 各期多篇特集
   各归为一期卡片），避免把同一期拆散或重复计数。
3. 自动跳过 published: false 的草稿，确保输出链接全部可解析。
"""
from __future__ import annotations

import fnmatch
import importlib.util
import io
import re
import sys
from collections import OrderedDict
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

spec = importlib.util.spec_from_file_location("bh", ROOT / "tools" / "build-hubs.py")
bh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bh)
bt = bh.bt

GF_BLOG_TYPES = {
    "gamefreak_director_column",
    "gamefreak_masuda_lineblog",
    "gamefreak_legacy_blog",
}

# 已归入书籍/攻略本/MOOK 书架的 wanted.yml 条目 ID（不在杂志板块重复列）
BOOK_WANTED_IDS = {
    "shodai-zukan-1996",
    "gs-guidebook-1999",
    "we-love-pokemon-xy",
    "guide-xy",
    "guide-oras-check",
    "pokemon-life-2015-07",
    "guide-swsh",
}

# 纸本杂志分刊定义（有序）
MAGAZINE_DEFS = [
    ("ndream", "Nintendo DREAM", "日本", "アンビット / 毎日コミュニケーションズ", "任天堂系核心月刊（前身为 The 64 DREAM），长期刊载 GAME FREAK 深度开发秘话与角色/音乐专访。"),
    ("famitsu", "週刊ファミ通", "日本", "エンターブレイン / KADOKAWA", "日本综合游戏周刊，覆盖历代发售纪念长访、别册附录与增刊号声音/系统专题。"),
    ("famimaga", "ファミマガ64 / FC Magazine", "日本", "徳間書店", "初代至金银黎明期的重要任天堂系刊物，刊有田尻智×裕木奈江对谈与早期《宝可梦2》传真问答。"),
    ("64dream", "The 64 DREAM", "日本", "毎日コミュニケーションズ", "《Nintendo DREAM》前身，收录 2000 年《金·银》发售期核心开发访谈。"),
    ("continue", "CONTINUE", "日本", "太田出版", "流行文化与游戏深度访谈双月刊，多次推出 GAME FREAK 专题、田尻智访谈与森本茂树／杉森建长访。"),
    ("illustration", "illustration（イラストレーション）", "日本", "玄光社", "日本插画专业双月刊，No.229 推出宝可梦集换式卡牌 25 周年大型特辑，含 8 篇画师与 Creatures 专访。"),
    ("switch", "SWITCH", "日本", "スイッチ・パブリッシング", "文化与视觉杂志，Vol.39 No.11 推出宝可梦 25 周年大型特辑，涵盖化石博物馆、POKÉTOON 与石原恒和对谈。"),
    ("dengeki", "電撃系杂志（GAMES / N64 / DS）", "日本", "アスキー・メディアワークス", "涵盖《電撃GAMES》《電撃NINTENDO64》《電撃DS&Wii》《デンゲキニンテンドーDS》等电击系纸本刊物。"),
    ("corocoro", "コロコロコミック", "日本", "小学館", "《快乐龙》月刊及别册附录，长期承担宝可梦新作独家首发情报与早期开发访谈。"),
    ("cgworld", "CGWORLD", "日本", "ボーンデジタル", "日本 3DCG 专业月刊，刊载宝可梦 3D 制作管线与美术技术专题。"),
    ("critique", "ゲーム批評 / ゲーム会議", "日本", "マイクロデザイン出版局 / 新紀元社", "1990 年代末硬核游戏评论志，收录杉森建封面画家专访与 GAME FREAK 四人座谈。"),
    ("culture", "ダ・ヴィンチ / オトナファミ", "日本", "メディアファクトリー / エンターブレイン", "大众阅读与娱乐文化月刊，黑白世代前后刊载多篇增田顺一与杉森建面向大众读者的专访。"),
    ("overseas", "海外纸本杂志（NP / GI / Acción 等）", "海外", "Nintendo of America / Game Informer / Axel Springer 等", "北美与欧洲实体游戏杂志：Nintendo Power、Game Informer、Nintendo Acción、ONM、N-ZONE、GamesMaster、TIME 等。"),
    ("other", "其他纸本刊物与别册", "其他", "各发行机构", "大学宣传刊《筑波通信》、剧场版别册宣传特集等非定期或跨界纸本刊物。"),
]

STATUS_RANK = {"scan": 4, "text": 3, "found": 2, "known": 1, "candidate": 0}


def parse_post_fast(path: Path) -> tuple[dict, str]:
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    if not raw.startswith("---"):
        return {}, raw
    # Split frontmatter quickly
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", raw, re.S)
    if not m:
        return {}, raw
    fm_block, body = m.group(1), m.group(2)
    # Keep header lines before huge segment arrays for super-fast YAML parsing
    head_lines = []
    for line in fm_block.splitlines():
        if re.match(r"^(parallel_items|translation_segments|ocr_regions|scan_pages|segments)\s*:", line):
            break
        head_lines.append(line)
    try:
        fm = yaml.load("\n".join(head_lines), Loader=LOADER) or {}
    except Exception:
        fm = {}
    return fm, raw


def normalize_pages(fm: dict) -> str:
    src = fm.get("source") if isinstance(fm.get("source"), dict) else {}
    pg = fm.get("source_pages") or src.get("pages") or ""
    if isinstance(pg, list):
        return ""
    pg = str(pg).strip()
    if pg.startswith("http"):
        return ""
    # Trim verbose parenthetical scan diagnostics for compact badge display
    pg = re.sub(r"（[^）]{16,}）", "", pg).strip()
    if len(pg) > 48:
        pg = pg[:46].rstrip("，、； ") + "…"
    return pg


def classify_magazine_post(stem: str, fm: dict) -> tuple[str, str, str] | None:
    """Return (mag_key, issue_key, issue_label) for a print magazine post, or None if not a print magazine."""
    pub = str(fm.get("publication") or "")
    iss = str(fm.get("issue") or "")
    src = fm.get("source") if isinstance(fm.get("source"), dict) else {}
    src_iss = str(src.get("issue") or "")
    combined = f"{pub} {iss} {src_iss} {stem}"
    low = combined.lower()

    # Nintendo DREAM (including special appendix booklet)
    if "nintendo dream" in low or "ニンテンドードリーム" in combined or "ndream" in stem:
        if "tanjou-hiwa" in stem or "誕生秘話" in combined:
            return ("ndream", "ndream-bw-tanjou-hiwa", "2011年7月号 特別付録（Vol.207）『ポケモン誕生秘話』完全総集版")
        m_vol = re.search(r"Vol\.?\s*(\d+)", combined, re.I) or re.search(r"ndream-0?(\d{2,3})\b", stem)
        if m_vol:
            vol = int(m_vol.group(1))
            m_ym = re.search(r"(20\d{2}年\d{1,2}月(?:\d{1,2}日(?:・\d{1,2}月\d{1,2}日合併)?号|号))", combined)
            ym = m_ym.group(1) if m_ym else ""
            extra = " 別冊付録" if "別冊" in combined or "别册" in combined else ""
            label = f"Vol.{vol}" + (f"（{ym}{extra}）" if ym else extra)
            return ("ndream", f"ndream-{vol}", label)
        return ("ndream", f"ndream-{stem[:10]}", iss or pub)

    # The 64 DREAM
    if "64 dream" in low or "64dream" in stem:
        m_no = re.search(r"#(\d+)|64dream-(\d+)", low)
        no = m_no.group(1) or m_no.group(2) if m_no else ""
        return ("64dream", f"64dream-{no}", f"#{no}（2000年2月号）" if no == "41" else f"#{no}")

    # ファミマガ64 / FC Magazine
    if "ファミマガ" in combined or "famimaga" in stem:
        m_no = re.search(r"Issue\s*(\d+)|famimaga64-(\d+)", combined, re.I)
        if m_no:
            no = m_no.group(1) or m_no.group(2)
            ym_map = {"26": "1997年11月号", "28": "1998年1月号"}
            ym = ym_map.get(no, "")
            return ("famimaga", f"famimaga64-{no}", f"ファミマガ64 Issue {no}" + (f"（{ym}）" if ym else ""))
        return ("famimaga", f"famimaga-{stem[:10]}", "ファミマガ64（跨期摘要）")

    # 週刊ファミ通
    if "ファミ通" in combined or "fami通" in low or "famitsu" in stem:
        if "2019-swsh" in stem:
            return ("famitsu", "famitsu-2019-11-28", "2019年11月28日号（剑·盾发售纪念特集）")
        m_no = re.search(r"No\.?\s*(\d{3,4})|famitsu-(\d{3,4})", combined, re.I)
        if m_no:
            no = m_no.group(1) or m_no.group(2)
            special_labels = {
                "880": "No.880（2005年10月28日号）",
                "1084": "No.1084（2009年9月24日号）",
                "1085": "No.1085（2009年10月1日号）",
                "1137": "No.1137（2010年9月30日号）",
                "1138": "No.1138（2010年10月7日号）",
                "1146": "No.1146（2010年12月16日号）",
                "1153": "No.1153（2011年1月）",
                "1155": "No.1155（2011年2月3日号）",
                "1233": "No.1233（2012年8月2日・9日合併号）",
                "1355": "No.1355（2014年12月4日号 別冊付録 冒険ナビBOOK）",
                "1361": "No.1361（2015年1月15日増刊号）",
            }
            return ("famitsu", f"famitsu-{no}", special_labels.get(no, f"No.{no}"))
        return ("famitsu", f"famitsu-{stem[:10]}", iss or pub)

    # CONTINUE
    if "continue" in low:
        m_vol = re.search(r"vol\.?\s*(\d+)", low)
        if m_vol:
            vol = int(m_vol.group(1))
            ym_map = {23: "2005年8月号", 31: "2006年12月号", 32: "2007年2月号"}
            return ("continue", f"continue-{vol}", f"Vol.{vol}（{ym_map.get(vol, '')}）".replace("（）", ""))

    # illustration
    if "illustration" in low or "イラストレーション" in combined:
        m_no = re.search(r"No\.?\s*(\d+)|illustration-(\d+)", combined, re.I)
        no = (m_no.group(1) or m_no.group(2)) if m_no else "229"
        return ("illustration", f"illustration-{no}", f"No.{no}（2021年3月号・宝可梦卡牌25周年特辑）" if no == "229" else f"No.{no}")

    # SWITCH
    if "switch" in low and ("vol.39" in low or "switch-2021" in stem):
        return ("switch", "switch-39-11", "Vol.39 No.11（2021年11月号・宝可梦25周年特辑）")

    # CGWORLD
    if "cgworld" in low:
        return ("cgworld", "cgworld-227", "Vol.227（2017年7月号）")

    # 電撃GAMES
    if "電撃games" in low or "dengeki-games" in stem:
        return ("dengeki", "dengeki-games-14", "電撃GAMES Vol.14（2010年10月15日発行）")

    # コロコロコミック
    if "コロコロ" in combined or "corocoro" in stem:
        return ("corocoro", "corocoro-2005-08", "2005年8月号 別冊付録")

    # ゲーム批評 / ゲーム会議
    if "ゲーム批評" in combined or "gamehihyou" in stem:
        return ("critique", "gamehihyou-14", "ゲーム批評 Vol.14（1997年4月）")
    if "ゲーム会議" in combined or "game-kaigi" in stem:
        return ("critique", "game-kaigi-9", "ゲーム会議 Vol.9（1997年8月号）")

    # ダ・ヴィンチ / オトナファミ
    if "ダ・ヴィンチ" in combined or "davinci" in stem:
        if "davinci-2011-01" in stem or "2011年1月" in combined:
            return ("culture", "davinci-2011-01", "ダ・ヴィンチ 2011年1月号（通巻201号）")
        return ("culture", "davinci-2011-02", "ダ・ヴィンチ 2011年2月号")
    if "オトナファミ" in combined or "otonafami" in stem:
        if "201103" in stem or "2011年3月" in combined:
            return ("culture", "otonafami-2011-03", "オトナファミ 2011年3月号")
        return ("culture", "otonafami-2010-bw", "オトナファミ（黑白御三家与比克提尼专题）")

    # Overseas print
    if "nintendo power" in low or "nintendo-power" in stem:
        if "bw-masuda-sugimori" in stem or "#265" in combined:
            return ("overseas", "np-265", "Nintendo Power #265（2011年3月号）")
        if "gens-1-4" in stem or "#240" in combined:
            return ("overseas", "np-240", "Nintendo Power #240（2009年4月号）")
        return ("overseas", f"np-{stem[:10]}", f"Nintendo Power（{stem[:7]}）")
    if "nintendo acci" in low or "nintendoaccion" in stem:
        m_no = re.search(r"(\d{3})", combined)
        no = m_no.group(1) if m_no else ""
        return ("overseas", f"accion-{no}", f"Nintendo Acción #{no}")
    if "game informer" in low or "gameinformer" in stem or "-gi-" in stem:
        if "going-big" in stem or "#319" in combined:
            return ("overseas", "gameinformer-319", "Game Informer #319（2019年11月号）")
        return ("overseas", f"gi-{stem[:10]}", f"Game Informer（{stem[:7]}）")
    if "time magazine" in low or "时代周刊" in combined:
        return ("overseas", "time-1999-11-22", "TIME Magazine（1999年11月22日号）")

    # Other print
    if "筑波通信" in combined or "tsukucomm" in stem:
        return ("other", "tsukucomm-3", "筑波大学《筑波通信》Vol.3（2009年4月号）")
    if "zoroark-pamphlet" in stem:
        return ("other", "movie13-zoroark-supp", "《幻影的霸者 索罗亚克》别册杂志宣传特集（2010年7月）")

    return None


def classify_wanted_item(it: dict) -> tuple[str, str, str]:
    """Map a wanted.yml magazine item to (mag_key, issue_key, issue_label) matching post normalization."""
    wid = it["id"]
    pub = str(it.get("pub") or "")
    iss = str(it.get("issue") or "")
    low = pub.lower()

    # Exact canonical overrides so wanted items merge seamlessly with scanned posts!
    overrides = {
        "famitsu-2009-09-24": ("famitsu", "famitsu-1084", "No.1084（2009年9月24日号）"),
        "famitsu-2009-10-01": ("famitsu", "famitsu-1085", "No.1085（2009年10月1日号）"),
        "famitsu-2014-12-04": ("famitsu", "famitsu-1355", "No.1355（2014年12月4日号 別冊付録 冒険ナビBOOK）"),
        "famitsu-1361": ("famitsu", "famitsu-1361", "No.1361（2015年1月15日増刊号）"),
        "ndream-bw-tanjou-hiwa": ("ndream", "ndream-bw-tanjou-hiwa", "2011年7月号 特別付録（Vol.207）『ポケモン誕生秘話』完全総集版"),
        "otonafami-2011-03": ("culture", "otonafami-2011-03", "オトナファミ 2011年3月号"),
        "davinci-2011-01": ("culture", "davinci-2011-01", "ダ・ヴィンチ 2011年1月号（通巻201号）"),
        "davinci-2011-02": ("culture", "davinci-2011-02", "ダ・ヴィンチ 2011年2月号"),
    }
    if wid in overrides:
        return overrides[wid]

    if "nintendo dream" in low:
        m = re.match(r"ndream-(\d+)$", wid)
        if m:
            vol = int(m.group(1))
            return ("ndream", f"ndream-{vol}", f"Vol.{vol}" + (f"（{it.get('date','')}）" if it.get("date") else ""))
        return ("ndream", wid, iss)
    if "ファミ通" in pub:
        return ("famitsu", wid, iss)
    if "ファミマガ" in pub or "ファミリーコンピュータ" in pub:
        return ("famimaga", wid, f"{pub} {iss}".strip())
    if "64 dream" in low:
        return ("64dream", wid, f"{iss}（2000年2月号）" if wid == "64dream-41" else iss)
    if "continue" in low:
        return ("continue", wid, iss)
    if "cgworld" in low:
        return ("cgworld", wid, iss)
    if "電撃" in pub or "デンゲキ" in pub:
        return ("dengeki", wid, f"{pub} {iss}".strip())
    if "コロコロ" in pub:
        return ("corocoro", wid, iss)
    if "ゲーム批評" in pub or "ゲーム会議" in pub:
        return ("critique", wid, f"{pub} {iss}".strip())
    if "ダ・ヴィンチ" in pub or "オトナファミ" in pub:
        return ("culture", wid, f"{pub} {iss}".strip())
    return ("overseas", wid, f"{pub} {iss}".strip())


def main() -> int:
    catalog = yaml.load(io.open(ROOT / "_data" / "books_catalog.yml", encoding="utf-8").read(), Loader=LOADER)
    wanted_data = yaml.load(io.open(ROOT / "_data" / "wanted.yml", encoding="utf-8").read(), Loader=LOADER)
    covers = yaml.load(io.open(ROOT / "_data" / "covers.yml", encoding="utf-8").read(), Loader=LOADER) or {}

    # 1. Load all published _posts/*.md from disk
    posts_by_stem: dict[str, dict] = {}
    raw_by_stem: dict[str, str] = {}
    for md in sorted((ROOT / "_posts").glob("*.md")):
        fm, raw = parse_post_fast(md)
        if fm.get("published") is False:
            continue
        if fm.get("date") is None:
            continue
        stem = md.stem
        post_id = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)
        ent = fm.get("entities") if isinstance(fm.get("entities"), dict) else {}
        rec = {
            "rel": f"_posts/{md.name}",
            "stem": stem,
            "id": post_id,
            "fm": fm,
            "date": str(fm["date"])[:10],
            "kind": bt.kind_of(fm),
            "url": bh.url_of({"id": post_id, "fm": fm}),
            "title": bt.clean_title(fm.get("display_title") or fm.get("title") or stem, 76),
            "full_title": str(fm.get("title") or stem),
            "pub": str(fm.get("publication") or ""),
            "pages": normalize_pages(fm),
            "scan_set": str(fm.get("scan_set") or ""),
            "source_record": bool(fm.get("source_record")),
            "archive_type": str(fm.get("archive_type") or ""),
            "source_kind": str(fm.get("source_kind") or ""),
            "source_type": str((fm.get("source") or {}).get("source_type") or "") if isinstance(fm.get("source"), dict) else "",
            "people": [x for x in (ent.get("people") or []) if isinstance(x, str)],
            "is_blog": str(fm.get("archive_type") or "") in GF_BLOG_TYPES,
        }
        posts_by_stem[stem] = rec
        raw_by_stem[stem] = raw

    print(f"Loaded {len(posts_by_stem)} published posts from _posts/")

    # 2. Build Books shelves
    claimed_book_stems: set[str] = set()
    shelf_map = OrderedDict()
    for sh in catalog["shelves"]:
        shelf_map[sh["key"]] = {
            "key": sh["key"],
            "name": sh["name"],
            "en": sh.get("en", ""),
            "blurb": sh.get("blurb", ""),
            "books": [],
        }

    total_book_direct_posts = 0
    total_book_mentions = 0

    for b in catalog["books"]:
        direct_stems: list[str] = []
        for g in b.get("post_globs") or []:
            hits = sorted(s for s in posts_by_stem if fnmatch.fnmatchcase(s, g))
            for h in hits:
                if h not in direct_stems:
                    direct_stems.append(h)
                    claimed_book_stems.add(h)

        direct_posts = []
        for s in sorted(direct_stems, key=lambda x: (posts_by_stem[x]["date"], x)):
            p = posts_by_stem[s]
            item = {
                "stem": s,
                "title": p["title"],
                "url": p["url"],
                "date": p["date"],
                "kind": "source" if p["source_record"] else p["kind"],
            }
            if p["pages"]:
                item["pages"] = p["pages"]
            direct_posts.append(item)

        # Cross-reference mentions across the entire corpus (excluding direct posts)
        mentions = []
        blog_mention_count = 0
        rx_str = b.get("mention_regex")
        mention_notes = b.get("mention_notes") or {}
        if rx_str:
            rx = re.compile(rx_str, re.I)
            for s, raw in raw_by_stem.items():
                if s in direct_stems:
                    continue
                if rx.search(raw):
                    p = posts_by_stem[s]
                    if p["is_blog"]:
                        blog_mention_count += 1
                    else:
                        m_item = {
                            "stem": s,
                            "title": p["title"],
                            "url": p["url"],
                            "date": p["date"],
                            "kind": p["kind"],
                            "pub": re.split(r"[（(]", bt.plain(p["pub"], 32))[0].strip(),
                        }
                        if s in mention_notes:
                            m_item["note"] = mention_notes[s]
                        mentions.append(m_item)
        # Put annotated / earliest landmark mentions first, cap rendered list at 12 while keeping total count
        mentions.sort(key=lambda x: (0 if x.get("note") else 1, x["date"], x["stem"]))
        mention_total = len(mentions)

        raw_status = b.get("status", "biblio")
        summary_text = b.get("summary", "")
        if raw_status in ("scan", "source") and not direct_posts:
            # Post not yet present in this branch: fall back honestly to biblio so badge matches hosted posts
            eff_status = "biblio"
            summary_text = re.sub(r"本站已收录扫描译文。?|本站建有来源记录与阅读导引页。?", "", summary_text).strip()
        else:
            eff_status = raw_status

        entry = {
            "id": b["id"],
            "shelf": b["shelf"],
            "title": b["title"],
            "title_zh": b.get("title_zh", ""),
            "author": b.get("author", ""),
            "publisher": b.get("publisher", ""),
            "date": str(b.get("date", "")),
            "status": eff_status,
            "summary": summary_text,
            "people": b.get("people") or [],
            "works": b.get("works") or [],
            "posts": direct_posts,
            "mentions": mentions[:12],
            "mention_total": mention_total,
            "blog_mention_count": blog_mention_count,
            "external_links": b.get("external_links") or [],
        }
        if b.get("featured"):
            entry["featured"] = True
        if b.get("pages"):
            entry["pages"] = str(b["pages"])
        if b.get("isbn"):
            entry["isbn"] = str(b["isbn"])
        if b.get("cover"):
            entry["cover"] = b["cover"]
        if b.get("toc"):
            entry["toc"] = b["toc"]

        shelf_map[b["shelf"]]["books"].append(entry)
        total_book_direct_posts += len(direct_posts)
        total_book_mentions += mention_total

    shelves_out = []
    for sh in shelf_map.values():
        sh["books"].sort(key=lambda x: (0 if x.get("featured") else 1, x["date"], x["id"]))
        sh["n"] = len(sh["books"])
        sh["scan_n"] = sum(1 for bk in sh["books"] if bk["status"] == "scan")
        shelves_out.append(sh)

    # 3. Build Print Magazine Archive (posts + wanted.yml unified by magazine -> issue)
    mag_issues: dict[str, dict[str, dict]] = {k: {} for k, *_ in MAGAZINE_DEFS}

    def ensure_issue(mag_key: str, issue_key: str, issue_label: str, date: str) -> dict:
        bucket = mag_issues[mag_key]
        if issue_key not in bucket:
            bucket[issue_key] = {
                "key": issue_key,
                "label": issue_label,
                "date": date,
                "status": "",
                "cover": "",
                "pages": "",
                "wanted_id": "",
                "wanted_title": "",
                "wanted_need": False,
                "people": [],
                "posts": [],
                "_stems": set(),
            }
        else:
            # Prefer richer label / earlier valid date
            cur = bucket[issue_key]
            if len(issue_label) > len(cur["label"]) and "（" in issue_label:
                cur["label"] = issue_label
            if date and (not cur["date"] or (len(date) > len(cur["date"]) and date[:4] == cur["date"][:4])):
                cur["date"] = date
        return bucket[issue_key]

    # 3a. Ingest wanted.yml magazine items first (gives covers, wanted IDs, titles, statuses)
    wanted_linked_stems: set[str] = set()
    for it in wanted_data.get("items", []):
        wid = it["id"]
        if wid in BOOK_WANTED_IDS:
            continue
        mag_key, issue_key, issue_label = classify_wanted_item(it)
        iss_rec = ensure_issue(mag_key, issue_key, issue_label, str(it.get("date") or ""))
        st = it.get("status", "known")
        if STATUS_RANK.get(st, 0) > STATUS_RANK.get(iss_rec["status"], -1):
            iss_rec["status"] = st
        if it.get("cover") and not iss_rec["cover"]:
            iss_rec["cover"] = it["cover"]
        if it.get("pages") and not iss_rec["pages"]:
            iss_rec["pages"] = str(it["pages"])
        iss_rec["wanted_id"] = wid
        iss_rec["wanted_title"] = str(it.get("title") or "")
        iss_rec["wanted_need"] = st in ("known", "text", "candidate")
        for person in it.get("people") or []:
            if person not in iss_rec["people"]:
                iss_rec["people"].append(person)
        post_stem = it.get("post")
        if post_stem and post_stem in posts_by_stem and post_stem not in claimed_book_stems:
            wanted_linked_stems.add(post_stem)
            if post_stem not in iss_rec["_stems"]:
                p = posts_by_stem[post_stem]
                iss_rec["_stems"].add(post_stem)
                p_row = {
                    "stem": post_stem,
                    "title": p["title"],
                    "url": p["url"],
                    "date": p["date"],
                    "kind": p["kind"],
                }
                if p["pages"]:
                    p_row["pages"] = p["pages"]
                iss_rec["posts"].append(p_row)
                for person in p["people"]:
                    if person not in iss_rec["people"]:
                        iss_rec["people"].append(person)

    # 3b. Ingest ALL print magazine posts from _posts/ (not claimed by books)
    for stem, p in posts_by_stem.items():
        if stem in claimed_book_stems:
            continue
        is_print_mag = (
            p["archive_type"] == "scan_translation"
            or bool(p["scan_set"])
            or "scan-" in stem
            or "scan-archive" in stem
            or p["source_type"] in ("magazine_scan", "magazine_interview", "magazine_feature", "magazine")
            or p["source_kind"] in ("magazine_scan", "magazine_interview", "magazine_feature", "scan_magazine_feature", "magazine")
            or stem in wanted_linked_stems
        )
        if not is_print_mag:
            continue
        # Exclude pure web articles that happen to set source_kind=magazine_interview with source_type=web_article
        if p["source_type"] == "web_article" and not p["scan_set"] and "scan-" not in stem:
            continue

        classified = classify_magazine_post(stem, p["fm"])
        if classified is None:
            continue
        mag_key, issue_key, issue_label = classified
        # For CONTINUE Vol.31/23 posts whose frontmatter date is the archive creation date (2026), use original issue date
        eff_date = p["date"]
        if issue_key == "continue-23":
            eff_date = "2005-08-18"
        elif issue_key == "continue-31":
            eff_date = "2006-12-01"
        elif issue_key == "continue-32":
            eff_date = "2007-02-24"

        iss_rec = ensure_issue(mag_key, issue_key, issue_label, eff_date)
        has_scan = (
            p["archive_type"] == "scan_translation"
            or bool(p["scan_set"])
            or "scan-" in stem
            or "scan-archive" in stem
            or p["source_type"] == "magazine_scan"
        )
        post_status = "scan" if has_scan else "text"
        if STATUS_RANK[post_status] > STATUS_RANK.get(iss_rec["status"], -1):
            iss_rec["status"] = post_status
            if post_status == "scan":
                iss_rec["wanted_need"] = False

        if stem not in iss_rec["_stems"]:
            iss_rec["_stems"].add(stem)
            p_row = {
                "stem": stem,
                "title": p["title"],
                "url": p["url"],
                "date": p["date"],
                "kind": p["kind"],
            }
            if p["pages"]:
                p_row["pages"] = p["pages"]
            iss_rec["posts"].append(p_row)
            for person in p["people"]:
                if person not in iss_rec["people"]:
                    iss_rec["people"].append(person)

    # Finalize magazines list
    magazines_out = []
    total_issues = 0
    issues_scan = 0
    issues_text = 0
    issues_wanted = 0
    issues_candidate = 0
    total_mag_posts = 0

    for mag_key, name, region, publisher, note in MAGAZINE_DEFS:
        raw_issues = list(mag_issues[mag_key].values())
        if not raw_issues:
            continue
        issues_clean = []
        for r in sorted(raw_issues, key=lambda x: (x["date"] or "9999", x["key"])):
            r["posts"].sort(key=lambda x: (x.get("pages", ""), x["stem"]))
            item = {
                "key": r["key"],
                "label": r["label"],
                "date": r["date"],
                "status": r["status"],
                "posts": r["posts"],
                "people": r["people"][:6],
            }
            if r["cover"]:
                item["cover"] = r["cover"]
            if r["pages"]:
                item["pages"] = r["pages"]
            if r["wanted_id"]:
                item["wanted_id"] = r["wanted_id"]
            if r["wanted_title"] and not r["posts"]:
                item["wanted_title"] = r["wanted_title"]
            if r["wanted_need"]:
                item["wanted_need"] = True
            issues_clean.append(item)

            total_issues += 1
            total_mag_posts += len(r["posts"])
            if r["status"] == "scan":
                issues_scan += 1
            elif r["status"] == "text":
                issues_text += 1
            elif r["status"] == "candidate":
                issues_candidate += 1
            else:
                issues_wanted += 1

        years = [i["date"][:4] for i in issues_clean if i["date"] and i["date"][:4].isdigit()]
        magazines_out.append({
            "key": mag_key,
            "name": name,
            "region": region,
            "publisher": publisher,
            "note": note,
            "n": len(issues_clean),
            "scan_n": sum(1 for i in issues_clean if i["status"] == "scan"),
            "post_n": sum(len(i["posts"]) for i in issues_clean),
            "from": min(years) if years else "",
            "to": max(years) if years else "",
            "issues": issues_clean,
        })

    total_books = sum(sh["n"] for sh in shelves_out)
    books_scan = sum(1 for sh in shelves_out for b in sh["books"] if b["status"] == "scan")
    books_source = sum(1 for sh in shelves_out for b in sh["books"] if b["status"] == "source")
    books_biblio = sum(1 for sh in shelves_out for b in sh["books"] if b["status"] == "biblio")
    books_wanted = sum(1 for sh in shelves_out for b in sh["books"] if b["status"] == "wanted")

    out = {
        "stats": {
            "books_total": total_books,
            "books_scan": books_scan,
            "books_source": books_source,
            "books_biblio": books_biblio,
            "books_wanted": books_wanted,
            "book_direct_posts": total_book_direct_posts,
            "book_mentions": total_book_mentions,
            "magazines_total": len(magazines_out),
            "issues_total": total_issues,
            "issues_scan": issues_scan,
            "issues_text": issues_text,
            "issues_wanted": issues_wanted,
            "issues_candidate": issues_candidate,
            "mag_posts": total_mag_posts,
        },
        "shelves": shelves_out,
        "magazines": magazines_out,
    }

    header = "# 由 tools/build-print-archive.py 自动生成，请勿手改；书籍书目源在 _data/books_catalog.yml\n"
    text = header + yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000)
    (ROOT / "_data" / "print_archive.yml").write_text(text, encoding="utf-8", newline="\n")

    print("\n=== PRINT ARCHIVE SUMMARY ===")
    for k, v in out["stats"].items():
        print(f"  {k:22s}: {v}")
    print("\nMagazines:")
    for m in magazines_out:
        print(f"  {m['key']:14s} | {m['name']:34s} | issues={m['n']:2d} (scan={m['scan_n']:2d}) | posts={m['post_n']:2d} | {m['from']}–{m['to']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

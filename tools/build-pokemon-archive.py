#!/usr/bin/env python3
"""Build the Pokémon Species Creation-History Index (/pokemon/).

Joins two primary evidence streams across the archive:
  1. Official designer attributions & primary source citations (_data/pokemon_designers.yml)
  2. All developer interview, magazine scan, column, and blog mentions across _posts/
     (data/post_lore/<id>.json + inline `pokemon_refs` on `parallel_items`),
     resolved to verified `#segment-N` deep-link anchors and verbatim context snippets.

Outputs:
  - assets/data/pokemon-species-index.json   (client-side interactive dossier index for /pokemon/)
  - _data/pokemon_species_summary.yml        (Liquid build summary, featured crawlable cards,
                                              per-ndex counts for post-lore & designer-mon,
                                              and direct-hit species entities for ⌘K search)
"""
from __future__ import annotations

import importlib.util
import io
import json
import re
import sys
import urllib.parse
from collections import defaultdict
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
DESIGNERS_YML = ROOT / "_data" / "pokemon_designers.yml"
POKEMON_EN_YML = ROOT / "_data" / "pokemon_en.yml"
NAMES_JSON = ROOT / "data" / "lore_tables" / "pokemon_names.json"
LORE_DIR = ROOT / "data" / "post_lore"
POSTS_DIR = ROOT / "_posts"
SPRITES_DIR = ROOT / "assets" / "img" / "pokemon-sprites"

OUT_JSON = ROOT / "assets" / "data" / "pokemon-species-index.json"
OUT_YML = ROOT / "_data" / "pokemon_species_summary.yml"

FRONT_RE = re.compile(r"\A\ufeff?---\r?\n(.*?)\r?\n---\r?\n?", re.S)
HAN_RE = re.compile(r"[\u3400-\u9fff]")
KANA_RE = re.compile(r"[\u3040-\u30ff]")
ASCII_RE = re.compile(r"^[\x20-\x7e]+$")
MD_CLEAN_RE = re.compile(r"(\*\*|__|`|\[([^\]]+)\]\([^)]*\)|<[^>]+>)")

GEN_BOUNDS = [
    (1, 1, 151),
    (2, 152, 251),
    (3, 252, 386),
    (4, 387, 493),
    (5, 494, 649),
    (6, 650, 721),
    (7, 722, 809),
    (8, 810, 905),
    (9, 906, 1025),
]

KIND_ORDER = {
    "interview": 0,
    "scan": 1,
    "feature": 2,
    "long": 3,
    "topic": 4,
    "other": 5,
    "doc": 6,
    "blog": 7,
}

FEATURED_NDEX = [
    25,   # Pikachu
    1,    # Bulbasaur
    6,    # Charizard
    131,  # Lapras
    133,  # Eevee
    143,  # Snorlax
    151,  # Mew
    249,  # Lugia
    243,  # Raikou
    383,  # Groudon
    448,  # Lucario
    501,  # Oshawott
    571,  # Zoroark
    658,  # Greninja
    778,  # Mimikyu
    869,  # Alcremie
    977,  # Dondozo
    978,  # Tatsugiri
]


def _load_mod(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


xp = _load_mod("export_docs_archive", ROOT / "tools" / "export-docs-archive.py")
si = _load_mod("site_inventory", ROOT / "tools" / "site_inventory.py")


def gen_of(ndex: int) -> int:
    for g, lo, hi in GEN_BOUNDS:
        if lo <= ndex <= hi:
            return g
    return 9


def clean_md(text: str) -> str:
    if not text:
        return ""
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", str(text))
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"[*_`~]+", "", s)
    s = re.sub(r"^【[^】]{1,24}】\s*", "", s.strip())
    return re.sub(r"\s+", " ", s).strip()


def snippet_around(text: str, terms: list[str], limit: int = 110) -> str:
    clean = clean_md(text)
    if not clean:
        return ""
    if len(clean) <= limit:
        return clean
    pos = -1
    for t in terms:
        if not t:
            continue
        idx = clean.lower().find(t.lower())
        if idx >= 0:
            pos = idx
            break
    if pos < 0:
        return clean[: limit - 1].rstrip() + "…"
    start = max(0, pos - 28)
    end = min(len(clean), start + limit)
    prefix = "…" if start > 0 else ""
    suffix = "…" if end < len(clean) else ""
    return prefix + clean[start:end].strip() + suffix


def anchor_map_parallel(items: list) -> list[int]:
    out = []
    for i, raw in enumerate(items, 1):
        if not isinstance(raw, dict):
            continue
        kind = xp.SEGMENT_TYPES.get(xp.clean(raw.get("type"))) or (
            "dialogue" if xp.clean(raw.get("speaker")) else "paragraph"
        )
        image = xp.abs_url(raw.get("image") or raw.get("src"))
        if kind == "image" and not image:
            continue
        if kind != "image" and not xp.clean(raw.get("original")) and not xp.clean(raw.get("translation")):
            continue
        out.append(i)
    return out


def build_species_names(names_blob: dict, pd_blob: dict, pen_blob: dict) -> dict[int, dict]:
    by_ndex: dict[int, dict] = {}
    zh_table = names_blob.get("zh") or {}
    raw_names = names_blob.get("names") or {}

    grouped_en: dict[int, list[str]] = defaultdict(list)
    grouped_ja: dict[int, list[str]] = defaultdict(list)
    grouped_zh: dict[int, list[str]] = defaultdict(list)

    for spelling, ndex in raw_names.items():
        n = int(ndex)
        s = str(spelling).strip()
        if not s:
            continue
        if ASCII_RE.match(s):
            grouped_en[n].append(s)
        elif KANA_RE.search(s):
            grouped_ja[n].append(s)
        elif HAN_RE.search(s):
            grouped_zh[n].append(s)

    def pick_base(cands: list[str]) -> str:
        if not cands:
            return ""
        non_form = [
            c for c in cands
            if not any(tok in c for tok in ("(", "（", "Alolan ", "Galarian ", "Hisuian ", "Paldean ", "Mega ", "Gigantamax ", "阿罗拉", "伽勒尔", "洗翠", "帕底亚", "超级", "超极巨"))
        ]
        pool = non_form or cands
        return sorted(pool, key=lambda x: (len(x), x))[0]

    all_ndex = set(int(k) for k in zh_table.keys()) | set(grouped_en.keys()) | set(grouped_ja.keys()) | set(grouped_zh.keys())
    for d in pd_blob.get("dex") or []:
        if d.get("ndex"):
            all_ndex.add(int(d["ndex"]))

    en_override = (pen_blob or {}).get("names") or {}
    base_dex_lookup: dict[int, dict] = {}
    for d in pd_blob.get("dex") or []:
        n = int(d["ndex"])
        if not d.get("form") and n not in base_dex_lookup:
            base_dex_lookup[n] = d

    for n in sorted(all_ndex):
        bd = base_dex_lookup.get(n)
        zh = (bd and bd.get("zh")) or pick_base(grouped_zh[n]) or zh_table.get(str(n)) or f"#{n:04d}"
        # Guard against zh_table having a regional form name (like 571 洗翠索罗亚克)
        if any(zh.startswith(pfx) for pfx in ("洗翠", "阿罗拉", "伽勒尔", "帕底亚")) and grouped_zh[n]:
            alt_zh = pick_base(grouped_zh[n])
            if alt_zh:
                zh = alt_zh
        en = (bd and bd.get("en")) or en_override.get(zh) or pick_base(grouped_en[n]) or zh
        ja = (bd and bd.get("ja")) or pick_base(grouped_ja[n]) or zh
        by_ndex[n] = {"ndex": n, "zh": zh, "en": en, "ja": ja, "gen": gen_of(n)}
    return by_ndex


def load_all_posts() -> dict[str, dict]:
    posts_by_stem: dict[str, dict] = {}
    for path in sorted(POSTS_DIR.glob("*.md")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        m = FRONT_RE.match(raw)
        if not m:
            continue
        try:
            fm = yaml.load(m.group(1), Loader=yaml.CSafeLoader) or {}
        except yaml.YAMLError:
            continue
        if fm.get("published") is False:
            continue
        stem = path.stem
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)
        full_url = xp.canonical_url(fm, slug)
        rel_url = urllib.parse.unquote(urllib.parse.urlsplit(full_url).path)
        kind = si.classify(fm)
        date_obj = si.post_date(fm, path)
        date_str = date_obj.strftime("%Y-%m-%d") if date_obj else stem[:10]
        year = date_obj.year if date_obj else int(stem[:4])
        source = fm.get("source") if isinstance(fm.get("source"), dict) else {}
        source_kind = str(fm.get("source_kind") or source.get("source_type") or "")
        is_corporate_or_retro = (
            source_kind == "official_corporate_topic"
            or "corporate-topic" in stem
            or "30years" in stem
            or "pokemon-times" in stem
        )
        outlet = str(
            fm.get("publication")
            or source.get("publication")
            or source.get("title")
            or ""
        ).split("（")[0].split("(")[0].strip()
        title = str(fm.get("display_title") or fm.get("title") or stem).strip()
        title = re.sub(r"^\[(?:访谈翻译|扫描访谈)\]\s*", "", title)
        en_block = fm.get("english") if isinstance(fm.get("english"), dict) else None
        title_en = str(en_block.get("title") or "").strip() if en_block else ""
        outlet_en = str(en_block.get("publication") or "").strip() if en_block else ""

        pi = fm.get("parallel_items") if isinstance(fm.get("parallel_items"), list) else []
        ts = fm.get("translation_segments") if isinstance(fm.get("translation_segments"), list) else []
        is_scan = bool(ts and (fm.get("source_pages") or fm.get("scan_pages") or fm.get("archive_type") == "scan_translation"))

        posts_by_stem[stem] = {
            "stem": stem,
            "id": xp.jekyll_title_slug(slug),
            "url": rel_url,
            "has_en": bool(en_block),
            "title": title,
            "title_en": title_en,
            "outlet": outlet,
            "outlet_en": outlet_en,
            "date": date_str,
            "year": year,
            "kind": kind,
            "corp": is_corporate_or_retro,
            "pi": pi,
            "ts": ts,
            "is_scan": is_scan,
            "anchors": anchor_map_parallel(pi) if pi else (anchor_map_parallel(ts) if ts and not is_scan else []),
        }
    return posts_by_stem


def main() -> int:
    names_blob = json.loads(NAMES_JSON.read_text(encoding="utf-8"))
    pd_blob = yaml.load(DESIGNERS_YML.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    pen_blob = yaml.load(POKEMON_EN_YML.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader) if POKEMON_EN_YML.exists() else {}

    existing_sprites = {int(p.stem) for p in SPRITES_DIR.glob("*.png") if p.stem.isdigit()}
    species_names = build_species_names(names_blob, pd_blob, pen_blob)
    posts_by_stem = load_all_posts()
    posts_by_id = {p["id"]: p for p in posts_by_stem.values()}

    # 1. Index designer records & primary sources
    designer_meta: dict[str, dict] = {}
    for group_key in ("designers", "supp_designers"):
        for d in pd_blob.get(group_key) or []:
            designer_meta[d["id"]] = {
                "id": d["id"],
                "zh": d.get("name") or d["id"],
                "en": d.get("en") or d.get("name") or d["id"],
                "ja": d.get("ja") or d.get("name") or d["id"],
                "person": d.get("person") or "",
                "avatar": d.get("avatar") or "",
            }
    designer_meta["unknown-a"] = {
        "id": "unknown-a",
        "zh": "不明人物 A",
        "en": "Unknown Designer A",
        "ja": "不明のデザイナー A",
        "person": "",
        "avatar": "",
    }

    source_lookup: dict[str, dict] = {}
    for s in pd_blob.get("sources") or []:
        code = str(s["n"])
        post_info = posts_by_stem.get(str(s.get("post") or ""))
        ext_links = s.get("links") or []
        ext_url = ext_links[0].get("url", "") if ext_links else ""
        label_zh = s.get("zh") or s.get("text") or (post_info["title"] if post_info else (ext_links[0].get("label", f"出处 #{code}") if ext_links else f"出处 #{code}"))
        label_en = s.get("en") or s.get("text") or (post_info["title_en"] or label_zh if post_info else label_zh)
        label_ja = s.get("ja") or s.get("text") or label_zh
        source_lookup[code] = {
            "code": code,
            "zh": label_zh,
            "en": label_en,
            "ja": label_ja,
            "url": post_info["url"] if post_info else ext_url,
            "internal": bool(post_info),
        }

    for s in pd_blob.get("supp_sources") or []:
        code = str(s["id"])
        post_info = posts_by_stem.get(str(s.get("post") or ""))
        ext_url = s.get("url") or ""
        source_lookup[code] = {
            "code": code,
            "zh": s.get("label") or code,
            "en": s.get("label_en") or s.get("label") or code,
            "ja": s.get("label_ja") or s.get("label") or code,
            "url": post_info["url"] if post_info else ext_url,
            "internal": bool(post_info),
        }

    designers_by_ndex: dict[int, list[dict]] = defaultdict(list)
    sprite_by_ndex: dict[int, int] = {}

    all_dex_entries = list(pd_blob.get("dex") or []) + [
        {**u, "designer": "unknown-a"} for u in (pd_blob.get("unknown") or [])
    ]
    for entry in all_dex_entries:
        n = int(entry["ndex"])
        sp = int(entry.get("sprite") or n)
        if sp in existing_sprites and (n not in sprite_by_ndex or not entry.get("form")):
            sprite_by_ndex[n] = sp
        elif n in existing_sprites and n not in sprite_by_ndex:
            sprite_by_ndex[n] = n

        d_id = entry.get("designer") or "unknown-a"
        dm = designer_meta.get(d_id) or {
            "id": d_id,
            "zh": entry.get("designer_name") or d_id,
            "en": entry.get("designer_en") or d_id,
            "ja": entry.get("designer_ja") or d_id,
            "person": "",
            "avatar": "",
        }
        refs = [source_lookup[str(r)] for r in (entry.get("refs") or []) if str(r) in source_lookup]
        designers_by_ndex[n].append({
            "id": dm["id"],
            "zh": dm["zh"],
            "en": dm["en"],
            "ja": dm["ja"],
            "person_url": f"/people/{dm['person']}/" if dm["person"] else f"/credits/designers/#d-{dm['id']}",
            "designer_anchor": f"/credits/designers/#d-{dm['id']}",
            "avatar": dm["avatar"],
            "form": bool(entry.get("form")),
            "subject_zh": entry.get("zh") or species_names[n]["zh"],
            "subject_en": entry.get("en") or species_names[n]["en"],
            "subject_ja": entry.get("ja") or species_names[n]["ja"],
            "sprite": sp if sp in existing_sprites else None,
            "role_zh": entry.get("role") or "",
            "role_en": entry.get("role_en") or "",
            "role_ja": entry.get("role_ja") or "",
            "remark_zh": entry.get("remark") or "",
            "remark_en": entry.get("remark_en") or "",
            "remark_ja": entry.get("remark_ja") or "",
            "note_zh": entry.get("note") or "",
            "note_en": entry.get("note_en") or "",
            "note_ja": entry.get("note_ja") or "",
            "supp": bool(entry.get("supp")),
            "unsure": bool(entry.get("unsure")),
            "refs": refs,
        })

    for n in species_names:
        if n not in sprite_by_ndex and n in existing_sprites:
            sprite_by_ndex[n] = n

    # 2. Collect mentions from data/post_lore/*.json and inline pokemon_refs
    raw_name_map = {str(k): int(v) for k, v in (names_blob.get("names") or {}).items()}
    mentions_by_ndex: dict[int, dict[str, dict]] = defaultdict(dict)

    for lore_path in sorted(LORE_DIR.glob("*.json")):
        rec = json.loads(lore_path.read_text(encoding="utf-8"))
        post = posts_by_stem.get(rec.get("stem") or "") or posts_by_id.get(rec.get("id") or "")
        if not post:
            continue
        facets_poke = (rec.get("facets") or {}).get("pokemon") or []
        if not facets_poke:
            continue

        obs_list = rec.get("observations") or []
        pi = post["pi"]
        ts = post["ts"]
        anchors_map = post["anchors"]

        for p_hit in facets_poke:
            ndex = int(p_hit["ndex"])
            if ndex not in species_names:
                continue
            sp_info = species_names[ndex]
            spellings = list(dict.fromkeys([
                *(p_hit.get("as") or []),
                p_hit.get("name") or "",
                sp_info["zh"],
                sp_info["ja"],
                sp_info["en"],
            ]))
            spellings = [s for s in spellings if s]

            verified_anchors: list[int] = []
            excerpt_zh = ""
            excerpt_en = ""

            prose_turns = pi or (ts if not post["is_scan"] else [])
            if prose_turns:
                for seg_idx in (p_hit.get("seg") or []):
                    if isinstance(seg_idx, int) and 0 <= seg_idx < len(anchors_map):
                        anc = anchors_map[seg_idx]
                        if anc not in verified_anchors:
                            verified_anchors.append(anc)
                if verified_anchors and (verified_anchors[0] - 1) < len(prose_turns):
                    first_turn = prose_turns[verified_anchors[0] - 1]
                    excerpt_zh = snippet_around(first_turn.get("translation") or first_turn.get("original") or "", spellings, 88)
                    if first_turn.get("translation_en"):
                        excerpt_en = snippet_around(first_turn.get("translation_en") or "", [sp_info["en"], *spellings], 105)
            elif ts and post["is_scan"]:
                for idx_1, seg_obj in enumerate(ts, 1):
                    if not isinstance(seg_obj, dict):
                        continue
                    img = str(seg_obj.get("image") or "")
                    rid = str(seg_obj.get("region_id") or "")
                    if (img and ("/pages/" in img or "fullpage" in rid)) or seg_obj.get("caption_for"):
                        continue
                    blob_txt = f"{seg_obj.get('translation') or ''} {seg_obj.get('original') or ''}"
                    if any(sp_term in blob_txt for sp_term in spellings if len(sp_term) >= 2):
                        verified_anchors.append(idx_1)
                        if not excerpt_zh:
                            excerpt_zh = snippet_around(seg_obj.get("translation") or seg_obj.get("original") or "", spellings, 88)
                            if seg_obj.get("translation_en"):
                                excerpt_en = snippet_around(seg_obj.get("translation_en") or "", [sp_info["en"], *spellings], 105)
                        if len(verified_anchors) >= 6:
                            break

            # Prefer post_lore observation if one specifically names this species
            for ob in obs_list:
                ob_txt = str(ob.get("text") or "").strip()
                if ob_txt and any(sp_term in ob_txt for sp_term in spellings if len(sp_term) >= 2):
                    excerpt_zh = ob_txt
                    ob_anc = ob.get("anchor")
                    if not ob_anc and pi and isinstance(ob.get("seg"), int) and 0 <= ob["seg"] < len(anchors_map):
                        ob_anc = anchors_map[ob["seg"]]
                    if isinstance(ob_anc, int) and ob_anc >= 1 and ob_anc not in verified_anchors:
                        verified_anchors.insert(0, ob_anc)
                    break

            mentions_by_ndex[ndex][post["stem"]] = {
                "stem": post["stem"],
                "title": post["title"],
                "title_en": post["title_en"],
                "url": post["url"],
                "has_en": post["has_en"],
                "outlet": post["outlet"],
                "outlet_en": post["outlet_en"],
                "date": post["date"],
                "year": post["year"],
                "kind": post["kind"],
                "corp": post["corp"],
                "featured_ref": False,
                "anchors": verified_anchors[:6],
                "excerpt": excerpt_zh,
                "excerpt_en": excerpt_en,
            }

    # Also scan explicit inline `pokemon_refs` on parallel_items (e.g. 30th Visual Art Book Vol.1-3)
    for stem, post in posts_by_stem.items():
        pi = post["pi"]
        if not pi:
            continue
        for idx_1, turn in enumerate(pi, 1):
            if not isinstance(turn, dict) or not turn.get("pokemon_refs"):
                continue
            for mon in turn["pokemon_refs"]:
                if not isinstance(mon, dict):
                    continue
                ndex = None
                dex_str = str(mon.get("dex") or "")
                m_dex = re.search(r"(\d{1,4})", dex_str)
                if m_dex:
                    ndex = int(m_dex.group(1))
                elif mon.get("name") in raw_name_map:
                    ndex = raw_name_map[mon["name"]]
                if not ndex or ndex not in species_names:
                    continue

                sp_info = species_names[ndex]
                existing = mentions_by_ndex[ndex].get(stem)
                turn_excerpt_zh = snippet_around(turn.get("translation") or "", [mon.get("name") or sp_info["zh"]], 88)
                turn_excerpt_en = snippet_around(turn.get("translation_en") or "", [sp_info["en"]], 105) if turn.get("translation_en") else ""
                if existing:
                    existing["featured_ref"] = True
                    if idx_1 not in existing["anchors"]:
                        existing["anchors"] = [idx_1, *existing["anchors"]][:6]
                    if not existing["excerpt"] and turn_excerpt_zh:
                        existing["excerpt"] = turn_excerpt_zh
                    if not existing["excerpt_en"] and turn_excerpt_en:
                        existing["excerpt_en"] = turn_excerpt_en
                else:
                    mentions_by_ndex[ndex][stem] = {
                        "stem": stem,
                        "title": post["title"],
                        "title_en": post["title_en"],
                        "url": post["url"],
                        "has_en": post["has_en"],
                        "outlet": post["outlet"],
                        "outlet_en": post["outlet_en"],
                        "date": post["date"],
                        "year": post["year"],
                        "kind": post["kind"],
                        "corp": post["corp"],
                        "featured_ref": True,
                        "anchors": [idx_1],
                        "excerpt": turn_excerpt_zh,
                        "excerpt_en": turn_excerpt_en,
                    }

    # 3. Assemble final species records with a deduplicated posts table
    active_ndex = sorted(set(designers_by_ndex.keys()) | set(mentions_by_ndex.keys()))
    species_records = []
    mention_counts_summary: dict[int, dict] = {}
    gen_counts = {g: 0 for g, _, _ in GEN_BOUNDS}
    post_dict_list: list[dict] = []
    post_idx_by_url: dict[str, int] = {}

    def get_post_idx(m: dict) -> int:
        u = m["url"]
        if u in post_idx_by_url:
            return post_idx_by_url[u]
        idx = len(post_dict_list)
        post_dict_list.append({
            "t": m["title"],
            **({"te": m["title_en"]} if m["title_en"] else {}),
            "u": u,
            **({"en": 1} if m["has_en"] else {}),
            "o": m["outlet"],
            **({"oe": m["outlet_en"]} if m["outlet_en"] else {}),
            "d": m["date"],
            "k": m["kind"],
        })
        post_idx_by_url[u] = idx
        return idx

    total_with_designer = 0
    total_with_mentions = 0
    total_with_both = 0
    total_interview_links = 0

    for ndex in active_ndex:
        base = species_names[ndex]
        d_list = designers_by_ndex.get(ndex, [])
        ref_urls = {r["url"] for d in d_list for r in d["refs"] if r.get("internal") and r.get("url")}
        m_all = list(mentions_by_ndex.get(ndex, {}).values())

        def mention_sort_key(m: dict):
            is_primary_cite = m["url"] in ref_urls
            in_title = base["zh"] in m["title"] or (base["en"].lower() in m["title_en"].lower() if m["title_en"] else False)
            tier = (
                0 if is_primary_cite
                else 1 if (m.get("featured_ref") or (in_title and not m.get("corp")))
                else 2 if (m["kind"] in ("interview", "scan") and not m.get("corp"))
                else 3 if (m["kind"] != "blog" and not m.get("corp"))
                else 4 if m["kind"] != "blog"
                else 5
            )
            return (
                tier,
                0 if m["anchors"] else 1,
                0 if m["excerpt"] else 1,
                -len(m["anchors"]),
                -m["year"],
                m["url"],
            )

        m_all.sort(key=mention_sort_key)

        primary_mentions = [m for m in m_all if m["kind"] != "blog"]
        blog_mentions = [m for m in m_all if m["kind"] == "blog"]
        kept_primary = primary_mentions[:16]
        omitted_primary = max(0, len(primary_mentions) - len(kept_primary))
        kept_blogs = blog_mentions[:6]
        omitted_blogs = max(0, len(blog_mentions) - len(kept_blogs))

        has_confirmed_designer = any(d["id"] != "unknown-a" for d in d_list)
        if d_list:
            total_with_designer += 1
        if m_all:
            total_with_mentions += 1
        if has_confirmed_designer and primary_mentions:
            total_with_both += 1
        total_interview_links += len(primary_mentions)
        gen_counts[base["gen"]] = gen_counts.get(base["gen"], 0) + 1

        # Compact tuple: [postIndex, anchorsArray, excerptZh, excerptEn?]
        compact_mentions = []
        for m in (kept_primary + kept_blogs):
            row = [get_post_idx(m), m["anchors"], m["excerpt"] or ""]
            if m["excerpt_en"]:
                row.append(m["excerpt_en"])
            compact_mentions.append(row)

        rec = {
            "ndex": ndex,
            "gen": base["gen"],
            "zh": base["zh"],
            "en": base["en"],
            "ja": base["ja"],
            "sprite": sprite_by_ndex.get(ndex),
            "designers": d_list,
            "counts": {
                "total": len(m_all),
                "primary": len(primary_mentions),
                "blog": len(blog_mentions),
                "more_primary": omitted_primary,
                "more_blog": omitted_blogs,
            },
            "mentions": compact_mentions,
            "_top_full": (kept_primary + kept_blogs)[:3],
        }
        species_records.append(rec)
        mention_counts_summary[ndex] = {
            "total": len(m_all),
            "primary": len(primary_mentions),
            "designer": bool(d_list),
        }

    # 4. Build featured cards and ⌘K search direct-hit species entities
    rec_by_ndex = {r["ndex"]: r for r in species_records}
    featured_cards = []
    for n in FEATURED_NDEX:
        r = rec_by_ndex.get(n)
        if not r:
            continue
        featured_cards.append({
            "ndex": r["ndex"],
            "gen": r["gen"],
            "zh": r["zh"],
            "en": r["en"],
            "ja": r["ja"],
            "sprite": r["sprite"],
            "designers_zh": "、".join(dict.fromkeys(d["zh"] for d in r["designers"])) if r["designers"] else "",
            "designers_en": ", ".join(dict.fromkeys(d["en"] for d in r["designers"])) if r["designers"] else "",
            "designers_ja": "・".join(dict.fromkeys(d["ja"] for d in r["designers"])) if r["designers"] else "",
            "primary_count": r["counts"]["primary"],
            "total_count": r["counts"]["total"],
            "top_mentions": [
                {
                    "title": m["title"],
                    "title_en": m["title_en"],
                    "url": m["url"],
                    "anchor": m["anchors"][0] if m["anchors"] else None,
                    "outlet": m["outlet"],
                    "date": m["date"][:4],
                }
                for m in r["_top_full"]
            ],
        })

    for r in species_records:
        r.pop("_top_full", None)

    # Top search entities: every species with a designer attribution OR >= 2 primary mentions
    search_species = []
    for r in species_records:
        if not r["designers"] and r["counts"]["primary"] < 2:
            continue
        d_names = "、".join(dict.fromkeys(d["zh"] for d in r["designers"]))
        sub_parts = [f"#{r['ndex']:04d}"]
        if d_names:
            sub_parts.append(f"设计者：{d_names}")
        if r["counts"]["primary"]:
            sub_parts.append(f"{r['counts']['primary']} 篇专访/扫描提及")
        elif r["counts"]["total"]:
            sub_parts.append(f"{r['counts']['total']} 篇档案提及")
        aliases = list(dict.fromkeys([
            r["en"],
            r["ja"],
            f"#{r['ndex']}",
            f"#{r['ndex']:04d}",
            *(d["subject_zh"] for d in r["designers"] if d["subject_zh"] != r["zh"]),
            *(d["subject_en"] for d in r["designers"] if d["subject_en"] != r["en"]),
            *(d["subject_ja"] for d in r["designers"] if d["subject_ja"] != r["ja"]),
        ]))
        search_species.append({
            "ndex": r["ndex"],
            "zh": r["zh"],
            "en": r["en"],
            "ja": r["ja"],
            "sprite": f"/assets/img/pokemon-sprites/{r['sprite']}.png" if r["sprite"] else "",
            "sub": " · ".join(sub_parts),
            "url": f"/pokemon/#ndex-{r['ndex']}",
            "aliases": aliases,
            "count": r["counts"]["primary"] + len(r["designers"]) * 3,
        })

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(
        json.dumps(
            {
                "stats": {
                    "species": len(species_records),
                    "with_designer": total_with_designer,
                    "with_mentions": total_with_mentions,
                    "with_both": total_with_both,
                    "interview_links": total_interview_links,
                    "gens": gen_counts,
                },
                "posts": post_dict_list,
                "species": species_records,
            },
            ensure_ascii=False,
            separators=(",", ":"),
        )
        + "\n",
        encoding="utf-8",
    )

    summary_payload = {
        "stats": {
            "species": len(species_records),
            "with_designer": total_with_designer,
            "with_mentions": total_with_mentions,
            "with_both": total_with_both,
            "interview_links": total_interview_links,
            "gens": gen_counts,
        },
        "featured": featured_cards,
        "by_ndex": mention_counts_summary,
        "search_entities": search_species,
    }
    head = (
        "# 由 tools/build-pokemon-archive.py 自动生成，请勿手改。\n"
        "# 聚合 _data/pokemon_designers.yml 设计者溯源与 data/post_lore/*.json 全站访谈段落提及。\n"
    )
    OUT_YML.write_text(
        head + yaml.safe_dump(summary_payload, allow_unicode=True, sort_keys=False, width=1000),
        encoding="utf-8",
    )

    size_kb = OUT_JSON.stat().st_size / 1024
    print(
        f"Built {OUT_JSON.relative_to(ROOT)} ({size_kb:.1f} KB): "
        f"{len(species_records)} species ({total_with_designer} with designer, "
        f"{total_with_mentions} with mentions, {total_with_both} dual-verified, "
        f"{total_interview_links} primary interview/scan links, {len(search_species)} search entities)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

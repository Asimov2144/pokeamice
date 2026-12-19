#!/usr/bin/env python3
"""Compile verified research topics, 30-year intellectual chronology, and concept atlas
from /data into Jekyll _data and _pages/topics/.

Usage:
    python tools/build-topics-site.py
"""
from __future__ import annotations

import collections
import importlib.util
import json
import re
import sys
import urllib.parse
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
DUMPER = getattr(yaml, "CSafeDumper", yaml.SafeDumper)

FRONT_RE = re.compile(r"\A\ufeff?---\r?\n(.*?)\r?\n---\r?\n?", re.S)
DATED_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-(.+)$")
NORM_STRIP_RE = re.compile(
    r"[\s\u3000「」『』“”\"'’‘\(\)（）\[\]【】—─―…⋯・、，。！？!?,.;:：；<>《》〈〉※*#\-_/\\]+"
)
TITLE_PREFIX_RE = re.compile(r"^\[(?:访谈翻译|扫描访谈|GameFreak部长专栏|专栏翻译|杂志特辑)\]\s*")
BILINGUAL_TITLE_RE = re.compile(r"^(.+?)（([A-Za-z0-9][^）]+)）$")

FACET_META = {
    "design": {"label": "设计理念", "en": "Design Philosophy", "icon": "fa-compass-drafting", "order": 1},
    "system": {"label": "系统与机制", "en": "Systems & Mechanics", "icon": "fa-gears", "order": 2},
    "tech": {"label": "技术与硬件", "en": "Technology & Hardware", "icon": "fa-microchip", "order": 3},
    "art": {"label": "美术与造型", "en": "Art & Character Design", "icon": "fa-palette", "order": 4},
    "audio": {"label": "音乐与声音", "en": "Music & Sound Design", "icon": "fa-music", "order": 5},
    "story": {"label": "叙事与世界观", "en": "Worldview & Narrative", "icon": "fa-book-atlas", "order": 6},
    "process": {"label": "开发流程", "en": "Development Process", "icon": "fa-diagram-next", "order": 7},
    "team": {"label": "团队与组织", "en": "Studio & Organization", "icon": "fa-people-group", "order": 8},
    "business": {"label": "商业与企划", "en": "Business & Publishing", "icon": "fa-briefcase", "order": 9},
    "audience": {"label": "玩家与体验", "en": "Audience & Experience", "icon": "fa-users", "order": 10},
    "franchise": {"label": "跨媒体生态", "en": "Media Mix & Franchise", "icon": "fa-globe", "order": 11},
}

EVIDENCE_TYPE_LABELS = {
    "magazine_interview": "杂志专访",
    "magazine_feature": "杂志特辑",
    "official_site_interview": "官网访谈",
    "official_interview": "官方专访",
    "official_web_magazine": "官方网刊",
    "official_corporate_topic": "官方专题",
    "official_blog": "官方专栏",
    "web_interview": "媒体访谈",
    "media_interview": "媒体专访",
    "media_feature": "媒体专题",
    "media_roundtable": "圆桌访谈",
    "technical_lecture": "技术讲演",
    "technical_report": "技术报告",
    "memoir_serialization": "主创手记",
    "book_excerpt": "书籍摘录",
    "book_interview": "特刊座谈",
}

FACET_ALIASES = {
    "media_mix": "franchise",
    "game_design": "franchise",
}

# Explicit mapping for posts renamed after pilot topic verification
RENAMED_SOURCE_STEMS = {
    "PKMN-1063": "2018-05-02-interview-pokemon-official-pikachu-tanjou-hiwa",
    "PKMN-1173": "2021-11-05-interview-pokemon-card-25th-nagashima",
    "PKMN-1174": "2025-12-06-interview-creatures-recruit-card-management-cross-talk",
    "PKMN-1160": "1999-02-10-interview-hobonichi-1999-ambrella-ozawa",
    "PKMN-1162": "1999-05-13-interview-hobonichi-1999-jack-and-beans-snap",
    "PKMN-1164": "2024-11-20-interview-famitsu-pokemon-sleep-1st-anniversary-utsunomiya-nakahata",
    "PKMN-1342": "2009-04-30-interview-takeshi-shudo-pokemon-memoir-ch183",
}

# Known overly broad rule-matched concepts (excluded from article footer chips to maintain high precision)
BROAD_CONCEPT_IDS = frozenset({
    "children",
    "studio-culture",
    "polish",
    "scenario",
    "before-joining",
    "localization",
    "hiring",
})


def load_exporter():
    spec = importlib.util.spec_from_file_location("export_docs_archive", ROOT / "tools" / "export-docs-archive.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


xp = load_exporter()


def load_yaml(path: Path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=LOADER) or {}


def dump_yaml(data, path: Path, header: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = yaml.dump(data, Dumper=DUMPER, allow_unicode=True, sort_keys=False, width=120)
    path.write_text((header + body) if header else body, encoding="utf-8")


def norm_text(text: str) -> str:
    if not text:
        return ""
    cleaned = re.sub(r"<[^>]+>", "", str(text))
    return NORM_STRIP_RE.sub("", cleaned).lower()


def clean_title(raw: str) -> str:
    return TITLE_PREFIX_RE.sub("", str(raw or "").strip()).strip()


def split_bilingual_name(raw: str) -> tuple[str, str]:
    s = str(raw or "").strip()
    m = BILINGUAL_TITLE_RE.match(s)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return s, ""


def detect_quote_lang(quote_orig: str, fallback: str = "ja") -> str:
    if not quote_orig:
        return fallback or "ja"
    # If it contains hiragana/katakana, definitely Japanese
    if re.search(r"[\u3040-\u30ff]", quote_orig):
        return "ja"
    # Mostly Latin ASCII letters -> English (or European source lang)
    ascii_letters = len(re.findall(r"[A-Za-z]", quote_orig))
    cjk_chars = len(re.findall(r"[\u4e00-\u9fff]", quote_orig))
    if ascii_letters > cjk_chars * 2 and ascii_letters >= 12:
        return fallback if fallback in ("en", "fr", "de", "es", "it") else "en"
    return fallback or "ja"


def segment_emits_id(item: dict, is_scan: bool, scan_layout: str) -> bool:
    if not isinstance(item, dict):
        return False
    if is_scan:
        if scan_layout == "field_guide":
            return False
        img = str(item.get("image") or "")
        rid = str(item.get("region_id") or "")
        if img and ("/pages/" in img or "fullpage" in rid):
            return False
        if item.get("caption_for"):
            return False
        has_content = bool(
            item.get("image")
            or (item.get("type") == "table" and item.get("rows_zh"))
            or str(item.get("translation") or "").strip()
            or str(item.get("original") or "").strip()
            or str(item.get("speaker") or "").strip()
        )
        return has_content
    itype = str(item.get("type") or "paragraph")
    if itype in ("image", "heading", "header", "section", "hr"):
        return False
    return True


def find_segment_anchor(rec: dict, quote_zh: str, quote_orig: str) -> tuple[int | None, int | None]:
    """Return (1-based segment_anchor, 1-based scan_page_num) if verbatim quote matches a rendered turn."""
    fm = rec["fm"]
    layout = str(fm.get("layout") or "")
    if layout not in ("interview-editorial", "parallel-translation"):
        return None, None
    items = fm.get("parallel_items") or fm.get("translation_segments") or fm.get("segments") or []
    if not items:
        return None, None

    is_scan = bool(fm.get("translation_segments")) and bool(
        fm.get("source_pages") or fm.get("scan_pages") or fm.get("archive_type") == "scan_translation"
    )
    scan_layout = str(fm.get("scan_layout") or "")

    nz = norm_text(quote_zh)
    no = norm_text(quote_orig)

    # Slices to tolerate leading/trailing ellipses or multi-sentence excerpts
    probes_zh = [p for p in (nz, nz[:36], nz[8:44], nz[-36:] if len(nz) > 40 else "") if len(p) >= 10]
    probes_or = [p for p in (no, no[:36], no[8:44], no[-36:] if len(no) > 40 else "") if len(p) >= 10]

    best_idx = None
    best_score = 0

    for idx, it in enumerate(items, 1):
        if not segment_emits_id(it, is_scan, scan_layout):
            continue
        tr = norm_text(it.get("translation") or "")
        or_ = norm_text(it.get("original") or "")
        score = 0
        if nz and tr:
            if nz in tr:
                score = max(score, 100)
            else:
                for p in probes_zh:
                    if p in tr:
                        score = max(score, 80)
                        break
        if score < 100 and no and or_:
            if no in or_:
                score = max(score, 95)
            else:
                for p in probes_or:
                    if p in or_:
                        score = max(score, 75)
                        break
        # N-gram overlap fallback for slightly re-punctuated or multi-turn quotes
        if score == 0 and len(nz) >= 16 and len(tr) >= 16:
            grams = {nz[i : i + 6] for i in range(0, min(len(nz) - 5, 60), 3)}
            if grams:
                hit_ratio = sum(1 for g in grams if g in tr) / len(grams)
                if hit_ratio >= 0.55:
                    score = int(50 + hit_ratio * 20)
        if score == 0 and len(no) >= 16 and len(or_) >= 16:
            grams = {no[i : i + 6] for i in range(0, min(len(no) - 5, 60), 3)}
            if grams:
                hit_ratio = sum(1 for g in grams if g in or_) / len(grams)
                if hit_ratio >= 0.55:
                    score = int(48 + hit_ratio * 20)
        if score > best_score:
            best_score = score
            best_idx = idx
            if score == 100:
                break

    if best_idx is None:
        return None, None
    chosen = items[best_idx - 1]
    scan_page = None
    if is_scan:
        sp = chosen.get("reading_page", chosen.get("scan_page"))
        if isinstance(sp, int):
            scan_page = sp + 1
    return best_idx, scan_page


def index_posts() -> tuple[dict[str, dict], dict[str, dict], dict[str, dict]]:
    by_id: dict[str, dict] = {}
    by_stem: dict[str, dict] = {}
    by_slug: dict[str, dict] = {}

    for path in sorted((ROOT / "_posts").rglob("*.md")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        m = FRONT_RE.match(raw)
        if not m:
            continue
        fm = yaml.load(m.group(1), Loader=LOADER) or {}
        is_unpublished = fm.get("published") is False
        dm = DATED_RE.match(path.stem)
        slug = dm.group(4) if dm else path.stem
        abs_u = xp.canonical_url(fm, slug)
        rel_url = "" if is_unpublished else (urllib.parse.unquote(abs_u[len(xp.SITE) :]) if abs_u.startswith(xp.SITE) else abs_u)

        source = fm.get("source") if isinstance(fm.get("source"), dict) else {}
        outlet = (
            str(fm.get("source_name") or fm.get("publication") or source.get("publication") or source.get("title") or "")
            .split("（")[0]
            .split("(")[0]
            .strip()
        )
        if len(outlet) > 28:
            outlet = str(fm.get("publication") or "").strip()

        orig_lang = str(
            fm.get("original_lang") or source.get("language") or fm.get("source_language") or "ja"
        ).strip().lower()
        orig_url = str(source.get("url") or fm.get("source_url") or "").strip()
        date_val = str(fm.get("date") or "")[:10]
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", date_val) and dm:
            date_val = f"{dm.group(1)}-{dm.group(2)}-{dm.group(3)}"

        rec = {
            "path": path,
            "stem": path.stem,
            "slug": slug,
            "fm": fm,
            "is_unpublished": is_unpublished,
            "url": rel_url,
            "title": clean_title(fm.get("display_title") or fm.get("gf_entry_title") or fm.get("title") or slug),
            "full_title": clean_title(fm.get("title") or fm.get("display_title") or slug),
            "outlet": outlet,
            "date": date_val,
            "year": date_val[:4] if len(date_val) >= 4 else "",
            "proof": "整编待公开" if is_unpublished else (xp.proof_label(fm) or ""),
            "orig_lang": orig_lang,
            "orig_url": orig_url,
            "interview_id": str(fm.get("interview_id") or ""),
        }
        if rec["interview_id"]:
            by_id[rec["interview_id"]] = rec
        by_stem[path.stem] = rec
        by_slug[slug] = rec

    return by_id, by_stem, by_slug


def resolve_post(
    source_id: str, docs_url: str, by_id: dict[str, dict], by_stem: dict[str, dict], by_slug: dict[str, dict]
) -> dict | None:
    if source_id and source_id in by_id:
        return by_id[source_id]
    if source_id in RENAMED_SOURCE_STEMS and RENAMED_SOURCE_STEMS[source_id] in by_stem:
        return by_stem[RENAMED_SOURCE_STEMS[source_id]]
    if docs_url:
        dstem = Path(docs_url).stem
        if dstem in by_stem:
            return by_stem[dstem]
        dm = DATED_RE.match(dstem)
        dslug = dm.group(4) if dm else dstem
        if dslug in by_slug:
            return by_slug[dslug]
    return None


def topic_slug_from_file(data_file: str) -> str:
    stem = Path(data_file).stem
    if stem.startswith("pilot_topic_"):
        stem = stem[len("pilot_topic_") :]
    return stem.replace("_", "-")


def main() -> int:
    by_id, by_stem, by_slug = index_posts()
    master = load_yaml(ROOT / "data" / "pilot_topics_master.yml")
    network = load_yaml(ROOT / "data" / "cross_topic_network_analysis.yml")
    chrono_raw = load_yaml(ROOT / "data" / "master_intellectual_chronology.yml")
    concepts_raw = load_yaml(ROOT / "data" / "lore_tables" / "concepts.yml")

    # Map topic_id -> topic basic info first so cross-references & resonances resolve cleanly
    topic_meta_by_id: dict[str, dict] = {}
    raw_topics: list[tuple[dict, dict, str]] = []
    article_topic_memberships: dict[str, list[dict]] = collections.defaultdict(list)

    for entry in master.get("topics", []):
        tf = load_yaml(ROOT / entry["data_file"])
        tslug = topic_slug_from_file(entry["data_file"])
        turl = f"/topics/{tslug}/"
        t_zh, t_en = split_bilingual_name(tf.get("topic_name") or entry.get("topic_name") or tslug)
        tid = str(tf.get("topic_id") or entry.get("topic_id"))
        raw_facet = str(entry.get("facet") or tf.get("facet") or "design")
        fkey = FACET_ALIASES.get(raw_facet, raw_facet)
        if fkey not in FACET_META:
            fkey = FACET_ALIASES.get(str(tf.get("facet") or ""), "design")
        finfo = FACET_META.get(fkey, FACET_META["design"])
        meta = {
            "topic_id": tid,
            "slug": tslug,
            "url": turl,
            "title_zh": t_zh,
            "title_en": t_en,
            "facet": fkey,
            "facet_label": finfo["label"],
        }
        topic_meta_by_id[tid] = meta
        raw_topics.append((entry, tf, tslug))
        for art in tf.get("articles", []):
            sid = str(art.get("source_id") or "")
            if sid:
                article_topic_memberships[sid].append({"slug": tslug, "title": t_zh, "url": turl})

    # Map concept_id -> deep-dive topic(s)
    concept_to_topics: dict[str, list[dict]] = collections.defaultdict(list)
    for tid, meta in topic_meta_by_id.items():
        if tid.startswith("concept:"):
            for cid in tid[len("concept:") :].split("+"):
                cid = cid.strip()
                if cid:
                    concept_to_topics[cid].append({"slug": meta["slug"], "title": meta["title_zh"], "url": meta["url"]})

    # Track backlinks per post stem
    backlinks: dict[str, dict] = collections.defaultdict(lambda: {"topics": [], "eras": [], "concepts": []})

    topics_list: list[dict] = []
    topics_by_slug: dict[str, dict] = {}
    total_seg_hits = 0
    total_art_entries = 0

    for entry, tf, tslug in raw_topics:
        tid = str(tf.get("topic_id") or entry.get("topic_id"))
        meta = topic_meta_by_id[tid]
        boundaries = tf.get("topic_boundaries") or {}

        # Resolve articles
        compiled_articles: list[dict] = []
        art_lookup_in_topic: dict[str, dict] = {}

        for idx, art in enumerate(tf.get("articles", []), 1):
            total_art_entries += 1
            sid = str(art.get("source_id") or "")
            durl = str(art.get("docs_url") or "")
            rec = resolve_post(sid, durl, by_id, by_stem, by_slug)
            if not rec:
                # External print/book excerpt not yet ingested as a full _posts markdown entry
                rec = {
                    "stem": Path(durl).stem if durl else sid.lower(),
                    "is_unpublished": True,
                    "url": "",
                    "full_title": clean_title(art.get("source_title") or sid),
                    "outlet": "",
                    "date": str(art.get("publication_date") or ""),
                    "year": str(art.get("publication_date") or "")[:4],
                    "proof": "原刊摘录 · 全文待入库",
                    "orig_lang": "ja",
                    "orig_url": str(art.get("original_url") or ""),
                }

            vq = art.get("verbatim_quote") or {}
            q_zh = str(vq.get("zh") or "").strip()
            q_orig = str(vq.get("ja") or vq.get("en") or vq.get("orig") or "").strip()
            seg_anchor, scan_page = (None, None) if rec["is_unpublished"] else find_segment_anchor(rec, q_zh, q_orig)
            if seg_anchor:
                total_seg_hits += 1

            anchor_url = "" if rec["is_unpublished"] else (f"{rec['url']}#segment-{seg_anchor}" if seg_anchor else rec["url"])
            ev_type = str(art.get("evidence_type") or "")
            q_lang = detect_quote_lang(q_orig, rec["orig_lang"])

            other_topics = [m for m in article_topic_memberships.get(sid, []) if m["slug"] != tslug]
            art_title = clean_title(art.get("source_title") or rec["full_title"])

            comp_art = {
                "index": idx,
                "source_id": sid,
                "post_stem": rec["stem"],
                "is_unpublished": rec["is_unpublished"],
                "title": art_title,
                "outlet": rec["outlet"],
                "url": rec["url"],
                "anchor_url": anchor_url,
                "segment_anchor": seg_anchor,
                "scan_page": scan_page,
                "publication_date": str(art.get("publication_date") or rec["date"]),
                "event_date": str(art.get("event_date") or ""),
                "evidence_type": ev_type,
                "evidence_label": EVIDENCE_TYPE_LABELS.get(ev_type, "档案文献"),
                "proof_label": rec["proof"] or "已核验引文",
                "relevant_section": str(art.get("relevant_section") or ""),
                "quote_zh": q_zh,
                "quote_orig": q_orig,
                "quote_lang": q_lang,
                "factual_summary": str(art.get("factual_summary") or ""),
                "limitation": str(art.get("limitation") or ""),
                "next_action": str(art.get("next_action") or ""),
                "original_url": str(art.get("original_url") or rec["orig_url"] or ""),
                "other_topics": other_topics,
            }
            compiled_articles.append(comp_art)
            if sid:
                art_lookup_in_topic[sid] = comp_art

            # Record backlink for post-lore.html (only for published posts)
            if not rec["is_unpublished"]:
                existing_slugs = {t["slug"] for t in backlinks[rec["stem"]]["topics"]}
                if tslug not in existing_slugs:
                    backlinks[rec["stem"]]["topics"].append({
                        "slug": tslug,
                        "title": meta["title_zh"],
                        "url": meta["url"],
                        "facet_label": meta["facet_label"],
                        "segment": seg_anchor,
                    })

        # Resolve reader_path
        compiled_path: list[dict] = []
        for step in tf.get("reader_path", []):
            step_arts = []
            for sid in step.get("articles", []):
                sid_s = str(sid)
                if sid_s in art_lookup_in_topic:
                    ca = art_lookup_in_topic[sid_s]
                    step_arts.append({
                        "source_id": sid_s,
                        "title": ca["title"],
                        "url": ca["anchor_url"],
                        "card_anchor": f"#source-{ca['index']}",
                        "date": ca["publication_date"][:4],
                        "segment_anchor": ca["segment_anchor"],
                    })
                else:
                    rec = resolve_post(sid_s, "", by_id, by_stem, by_slug)
                    if rec:
                        step_arts.append({
                            "source_id": sid_s,
                            "title": rec["full_title"],
                            "url": rec["url"],
                            "card_anchor": "",
                            "date": rec["year"],
                            "segment_anchor": None,
                        })
            compiled_path.append({
                "step": int(step.get("step") or len(compiled_path) + 1),
                "title": str(step.get("title") or ""),
                "transition_logic": str(step.get("transition_logic") or ""),
                "articles": step_arts,
            })

        # Resolve cross_relations (strictly separating factual evidence vs editorial interpretation vs limitation)
        def norm_rel_source(raw_s) -> dict:
            if isinstance(raw_s, dict):
                return raw_s
            s = str(raw_s or "").strip()
            m = re.search(r"(PKMN-\d+)", s)
            sid_val = m.group(1) if m else s
            rest = s.replace(sid_val, "").strip(" ：:()（）-—")
            return {"id": sid_val, "title": rest}

        compiled_relations: list[dict] = []
        for rel in tf.get("cross_relations", []):
            sa = norm_rel_source(rel.get("source_a"))
            sb = norm_rel_source(rel.get("source_b"))
            sa_id = str(sa.get("id") or "")
            sb_id = str(sb.get("id") or "")
            ca_a = art_lookup_in_topic.get(sa_id)
            ca_b = art_lookup_in_topic.get(sb_id)
            rec_a = resolve_post(sa_id, str(sa.get("docs_url") or ""), by_id, by_stem, by_slug)
            rec_b = resolve_post(sb_id, str(sb.get("docs_url") or ""), by_id, by_stem, by_slug)

            compiled_relations.append({
                "relation_id": str(rel.get("relation_id") or ""),
                "relation_type": str(rel.get("relation_type") or ""),
                "shared_subject": str(rel.get("shared_subject") or ""),
                "source_a": {
                    "id": sa_id,
                    "title": clean_title(sa.get("title") or (ca_a["title"] if ca_a else (rec_a["full_title"] if rec_a else sa_id))),
                    "url": ca_a["anchor_url"] if ca_a else (rec_a["url"] if rec_a else ""),
                    "section": str(sa.get("evidence_section") or ""),
                    "segment_anchor": ca_a["segment_anchor"] if ca_a else None,
                },
                "source_b": {
                    "id": sb_id,
                    "title": clean_title(sb.get("title") or (ca_b["title"] if ca_b else (rec_b["full_title"] if rec_b else sb_id))),
                    "url": ca_b["anchor_url"] if ca_b else (rec_b["url"] if rec_b else ""),
                    "section": str(sb.get("evidence_section") or ""),
                    "segment_anchor": ca_b["segment_anchor"] if ca_b else None,
                },
                "evidence_a": str(rel.get("evidence_a") or ""),
                "evidence_b": str(rel.get("evidence_b") or ""),
                "relation_explanation": str(rel.get("relation_explanation") or ""),
                "interpretation": str(rel.get("interpretation") or ""),
                "limitations": str(rel.get("limitations") or ""),
                "reader_path": str(rel.get("reader_path") or ""),
            })

        # Filter notes (skip empty placeholder entries)
        compiled_notes: list[dict] = []
        for note in tf.get("anomalies_and_notes", []) or []:
            if not isinstance(note, dict):
                continue
            issue = str(note.get("issue") or note.get("title") or "").strip()
            detail = str(note.get("detail") or note.get("description") or note.get("resolution") or "").strip()
            if issue or detail:
                compiled_notes.append({
                    "category": str(note.get("category") or "note"),
                    "issue": issue,
                    "detail": detail,
                })

        unresolved_qs = [str(q).strip() for q in (tf.get("unresolved_questions") or []) if str(q).strip()]

        years = sorted(a["publication_date"][:4] for a in compiled_articles if len(a["publication_date"]) >= 4)
        year_span = f"{years[0]}–{years[-1]}" if years else ""

        topic_obj = {
            "slug": tslug,
            "url": meta["url"],
            "topic_id": tid,
            "hierarchical_id": str(tf.get("hierarchical_id") or entry.get("hierarchical_id") or ""),
            "title_zh": meta["title_zh"],
            "title_en": meta["title_en"],
            "facet": meta["facet"],
            "facet_label": meta["facet_label"],
            "facet_icon": FACET_META.get(meta["facet"], FACET_META["design"])["icon"],
            "sub_facets": [str(s) for s in (tf.get("sub_facets") or [])],
            "core_question": str(tf.get("core_question") or entry.get("core_question") or ""),
            "inclusions": [str(x) for x in (boundaries.get("inclusions") or [])],
            "exclusions": [str(x) for x in (boundaries.get("exclusions") or [])],
            "articles_count": len(compiled_articles),
            "relations_count": len(compiled_relations),
            "steps_count": len(compiled_path),
            "year_span": year_span,
            "reader_path": compiled_path,
            "articles": compiled_articles,
            "cross_relations": compiled_relations,
            "notes": compiled_notes,
            "unresolved_questions": unresolved_qs,
        }
        topics_list.append(topic_obj)
        topics_by_slug[tslug] = topic_obj

    # Adjacent prev/next topic navigation
    for i, t in enumerate(topics_list):
        prev_t = topics_list[i - 1] if i > 0 else None
        next_t = topics_list[i + 1] if i + 1 < len(topics_list) else None
        t["prev_topic"] = {"title": prev_t["title_zh"], "url": prev_t["url"]} if prev_t else None
        t["next_topic"] = {"title": next_t["title_zh"], "url": next_t["url"]} if next_t else None

    # Cross-topic hub articles (19 shared anchor articles across 2..6 topics)
    hub_articles: list[dict] = []
    for item in master.get("cross_topic_shared_articles", []):
        sid = str(item.get("source_id") or "")
        durl = str(item.get("docs_url") or "")
        rec = resolve_post(sid, durl, by_id, by_stem, by_slug)
        if not rec or rec["is_unpublished"]:
            continue
        linked_topics = article_topic_memberships.get(sid, [])
        hub_articles.append({
            "source_id": sid,
            "title": clean_title(item.get("title") or item.get("source_title") or rec["full_title"]),
            "url": rec["url"],
            "date": rec["date"],
            "outlet": rec["outlet"],
            "degree": len(linked_topics),
            "topics": linked_topics,
        })
    hub_articles.sort(key=lambda x: (-x["degree"], x["date"]))

    # Compile 9-era 30-Year Intellectual Chronology
    compiled_eras: list[dict] = []
    chrono_seg_hits = 0
    chrono_lit_total = 0

    for era in chrono_raw.get("eras", []):
        era_id = str(era.get("era_id") or "")
        era_title_zh = str(era.get("era_name_zh") or "")
        timeframe = str(era.get("timeframe") or "")
        era_short = era_title_zh.split("：")[0] if "：" in era_title_zh else era_title_zh

        lit_list: list[dict] = []
        for lit in era.get("supporting_literature", []):
            chrono_lit_total += 1
            sid = str(lit.get("source_id") or lit.get("id") or "")
            durl = str(lit.get("docs_url") or "")
            rec = resolve_post(sid, durl, by_id, by_stem, by_slug)
            if not rec:
                rec = {
                    "stem": Path(durl).stem if durl else sid.lower(),
                    "is_unpublished": True,
                    "url": "",
                    "full_title": clean_title(lit.get("title") or sid),
                    "outlet": "",
                    "date": str(lit.get("publication_date") or ""),
                    "year": str(lit.get("publication_date") or "")[:4],
                    "proof": "原刊摘录 · 全文待入库",
                    "orig_lang": "ja",
                    "orig_url": "",
                }

            ve = lit.get("verbatim_evidence") or {}
            q_zh = str(ve.get("zh") or "").strip()
            q_orig = str(ve.get("orig") or ve.get("ja") or ve.get("en") or "").strip()
            seg_anchor, scan_page = (None, None) if rec["is_unpublished"] else find_segment_anchor(rec, q_zh, q_orig)
            if seg_anchor:
                chrono_seg_hits += 1
            anchor_url = "" if rec["is_unpublished"] else (f"{rec['url']}#segment-{seg_anchor}" if seg_anchor else rec["url"])
            ev_type = str(lit.get("evidence_type") or "")
            q_lang = detect_quote_lang(q_orig, rec["orig_lang"])

            lit_list.append({
                "source_id": sid,
                "is_unpublished": rec["is_unpublished"],
                "title": clean_title(lit.get("title") or rec["full_title"]),
                "url": rec["url"],
                "anchor_url": anchor_url,
                "segment_anchor": seg_anchor,
                "scan_page": scan_page,
                "publication_date": str(lit.get("publication_date") or rec["date"]),
                "outlet": rec["outlet"],
                "evidence_label": EVIDENCE_TYPE_LABELS.get(ev_type, "核心史料"),
                "proof_label": rec["proof"] or "已核验引文",
                "citation_focus": str(lit.get("citation_focus") or ""),
                "quote_zh": q_zh,
                "quote_orig": q_orig,
                "quote_lang": q_lang,
            })

            if not rec["is_unpublished"]:
                existing_eras = {e["era_id"] for e in backlinks[rec["stem"]]["eras"]}
                if era_id not in existing_eras:
                    backlinks[rec["stem"]]["eras"].append({
                        "era_id": era_id,
                        "timeframe": timeframe,
                        "title": era_short,
                        "url": f"/topics/chronology/#{era_id}",
                        "segment": seg_anchor,
                    })

        resonances: list[dict] = []
        for res in era.get("cross_topic_resonances", []):
            rtid = str(res.get("topic_id") or "")
            tmeta = topic_meta_by_id.get(rtid)
            resonances.append({
                "topic_id": rtid,
                "topic_title": tmeta["title_zh"] if tmeta else rtid,
                "topic_url": tmeta["url"] if tmeta else "/topics/",
                "summary": str(res.get("resonance_summary") or ""),
            })

        compiled_eras.append({
            "era_id": era_id,
            "timeframe": timeframe,
            "era_name_zh": era_title_zh,
            "era_short": era_short,
            "era_name_en": str(era.get("era_name_en") or ""),
            "primary_hardware": str(era.get("primary_hardware") or ""),
            "representative_titles": [str(t) for t in (era.get("representative_titles") or [])],
            "historical_context": str(era.get("historical_context") or ""),
            "philosophical_paradigm": str(era.get("philosophical_paradigm") or ""),
            "technical_breakthroughs": [str(t) for t in (era.get("technical_breakthroughs") or [])],
            "game_design_evolution": [str(t) for t in (era.get("game_design_evolution") or [])],
            "worldview_and_narrative": str(era.get("worldview_and_narrative") or ""),
            "key_figures_and_governance": str(era.get("key_figures_and_governance") or ""),
            "supporting_literature": lit_list,
            "cross_topic_resonances": resonances,
            "dialectical_tensions": [str(t) for t in (era.get("dialectical_tensions") or [])],
        })

    # Compile 114-Concept Atlas & per-post high-precision concept backlinks
    concept_defs: dict[str, dict] = {}
    for c in concepts_raw.get("concepts", []):
        cid = str(c.get("id") or "").strip()
        if not cid:
            continue
        aliases = [str(a).strip() for a in (c.get("aliases") or []) if str(a).strip()]
        # Best search keyword: Chinese name if CJK >= 2 chars, else first CJK alias >= 2 chars, else name
        cname = str(c.get("name") or cid).strip()
        search_q = cname
        if len(search_q) < 2 and aliases:
            search_q = aliases[0]
        concept_defs[cid] = {
            "id": cid,
            "name": cname,
            "facet": str(c.get("facet") or "design"),
            "description": str(c.get("description") or c.get("gloss") or "").strip(),
            "aliases": aliases[:6],
            "search_q": search_q,
            "is_broad": cid in BROAD_CONCEPT_IDS,
            "topics": concept_to_topics.get(cid, []),
            "post_count": 0,
            "sample_posts": [],
        }

    # Aggregate concept hits from data/post_lore/*.json
    lore_dir = ROOT / "data" / "post_lore"
    concept_hits_by_id: dict[str, list[tuple[int, str, dict]]] = collections.defaultdict(list)
    if lore_dir.exists():
        for jpath in sorted(lore_dir.glob("*.json")):
            rec = by_slug.get(jpath.stem) or by_stem.get(jpath.stem)
            if not rec or rec["is_unpublished"]:
                continue
            try:
                ldata = json.loads(jpath.read_text(encoding="utf-8"))
            except Exception:
                continue
            raw_concepts = (ldata.get("facets") or {}).get("concepts") or []
            if not raw_concepts:
                continue

            # Rank concepts for this post: prefer concepts linked to deep-dive topics, more segments, non-broad
            scored_for_post: list[tuple[int, str]] = []
            for rc in raw_concepts:
                cid = str(rc.get("id") or "")
                cdef = concept_defs.get(cid)
                if not cdef:
                    continue
                segs = rc.get("seg") or []
                seg_count = len(segs) if isinstance(segs, list) else 1
                concept_hits_by_id[cid].append((seg_count, rec["date"], rec))

                if not cdef["is_broad"]:
                    topic_bonus = 10 if cdef["topics"] else 0
                    scored_for_post.append((topic_bonus + min(seg_count, 8), cid))

            scored_for_post.sort(key=lambda x: (-x[0], x[1]))
            top_concepts = []
            for _, cid in scored_for_post[:5]:
                cdef = concept_defs[cid]
                primary_topic = cdef["topics"][0] if cdef["topics"] else None
                top_concepts.append({
                    "id": cid,
                    "name": cdef["name"],
                    "url": primary_topic["url"] if primary_topic else f"/topics/#concept-{cid}",
                    "is_topic": bool(primary_topic),
                })
            if top_concepts:
                backlinks[rec["stem"]]["concepts"] = top_concepts

    for cid, cdef in concept_defs.items():
        hits = concept_hits_by_id.get(cid, [])
        cdef["post_count"] = len(hits)
        # Pick top 2 sample posts (most segment mentions, then proofread/interview preference, then date)
        hits_sorted = sorted(
            hits,
            key=lambda h: (1 if h[2]["proof"] == "已校对" else 0, h[0], h[1]),
            reverse=True,
        )
        cdef["sample_posts"] = [
            {"title": h[2]["title"], "url": h[2]["url"], "year": h[2]["year"]}
            for h in hits_sorted[:2]
        ]

    # Group concepts and topics by facet
    concept_facets: list[dict] = []
    for fkey, finfo in sorted(FACET_META.items(), key=lambda kv: kv[1]["order"]):
        f_concepts = [c for c in concept_defs.values() if c["facet"] == fkey]
        f_topics = [
            {"slug": t["slug"], "title": t["title_zh"], "url": t["url"], "articles_count": t["articles_count"]}
            for t in topics_list
            if t["facet"] == fkey
        ]
        if not f_concepts and not f_topics:
            continue
        f_concepts.sort(key=lambda c: (0 if c["topics"] else 1, 1 if c["is_broad"] else 0, -c["post_count"], c["id"]))
        concept_facets.append({
            "key": fkey,
            "label": finfo["label"],
            "en": finfo["en"],
            "icon": finfo["icon"],
            "topics": f_topics,
            "concepts": f_concepts,
        })

    topics_site = {
        "summary": {
            "topics_count": len(topics_list),
            "article_entries_count": total_art_entries,
            "unique_articles_count": int((master.get("global_statistics") or {}).get("total_unique_articles") or 107),
            "cross_relations_count": sum(t["relations_count"] for t in topics_list),
            "reading_steps_count": sum(t["steps_count"] for t in topics_list),
            "hub_articles_count": len(hub_articles),
            "eras_count": len(compiled_eras),
            "concepts_count": len(concept_defs),
            "facets_count": len(concept_facets),
            "segment_anchors_resolved": total_seg_hits,
            "chrono_anchors_resolved": chrono_seg_hits,
        },
        "facets": [
            {
                "key": fk,
                "label": fi["label"],
                "en": fi["en"],
                "icon": fi["icon"],
                "topics_count": sum(1 for t in topics_list if t["facet"] == fk),
            }
            for fk, fi in sorted(FACET_META.items(), key=lambda kv: kv[1]["order"])
            if any(t["facet"] == fk for t in topics_list)
        ],
        "topics": topics_list,
        "topics_by_slug": topics_by_slug,
        "hub_articles": hub_articles,
        "chronology": {
            "title": str(chrono_raw.get("title") or "宝可梦 30 年开发编年史（1989–2026）"),
            "subtitle": str(chrono_raw.get("subtitle") or ""),
            "total_eras": len(compiled_eras),
            "total_literature": chrono_lit_total,
            "eras": compiled_eras,
        },
        "concept_facets": concept_facets,
    }

    # Prune empty backlink records and write YAML outputs
    clean_backlinks = {
        stem: {k: v for k, v in data.items() if v}
        for stem, data in sorted(backlinks.items())
        if data["topics"] or data["eras"] or data["concepts"]
    }

    dump_yaml(
        topics_site,
        ROOT / "_data" / "topics_site.yml",
        header="# Generated by tools/build-topics-site.py — DO NOT EDIT BY HAND.\n",
    )
    dump_yaml(
        clean_backlinks,
        ROOT / "_data" / "topic_backlinks.yml",
        header="# Generated by tools/build-topics-site.py — article -> topic/chronology/concept backlinks.\n",
    )

    # Generate _pages/topics/*.md
    pages_dir = ROOT / "_pages" / "topics"
    pages_dir.mkdir(parents=True, exist_ok=True)

    for t in topics_list:
        fm_lines = [
            "---",
            "layout: topic-detail",
            f"title: {json.dumps(t['title_zh'], ensure_ascii=False)}",
            f"crumb: {json.dumps(t['title_zh'], ensure_ascii=False)}",
            f"topic_slug: {json.dumps(t['slug'], ensure_ascii=False)}",
            f"permalink: /topics/{t['slug']}/",
            f"description: {json.dumps(t['core_question'], ensure_ascii=False)}",
            "---",
            "",
        ]
        (pages_dir / f"{t['slug']}.md").write_text("\n".join(fm_lines), encoding="utf-8")

    print(
        f"Built _data/topics_site.yml: {len(topics_list)} topics, "
        f"{total_art_entries} topic citations ({total_seg_hits} #segment-N anchors), "
        f"{len(compiled_eras)} eras ({chrono_lit_total} citations, {chrono_seg_hits} #segment-N anchors), "
        f"{len(concept_defs)} concepts across {len(concept_facets)} facets, "
        f"{len(clean_backlinks)} posts with backlinks."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

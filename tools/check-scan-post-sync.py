"""Audit a magazine scan post and all downstream site integrations in one pass.

Usage:
    python tools/check-scan-post-sync.py _posts/1997-09-30-scan-famimaga64-1997-11-tajiri-interview.md
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_ZH_RE = re.compile(r"[\u3040-\u30ff\u3000・『』「」]")


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def _construct_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise ValueError(f"Duplicate YAML key: {key!r}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def next_pkmn_id(csv_path: Path) -> str:
    max_num = 0
    if csv_path.exists():
        with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                raw_id = (row.get("id") or row.get("interview_id") or "").strip()
                m = re.match(r"^PKMN-(\d+)$", raw_id)
                if m:
                    max_num = max(max_num, int(m.group(1)))
    return f"PKMN-{max_num + 1:04d}"


def audit_scan_post(post_path: Path, root: Path = ROOT) -> dict:
    raw = post_path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", raw, re.S)
    if not m:
        raise ValueError(f"Missing YAML frontmatter in {post_path}")
    fm = yaml.load(m.group(1), Loader=UniqueKeyLoader)

    errors: list[str] = []
    warnings: list[str] = []
    checks: dict[str, object] = {}

    if fm.get("archive_type") != "scan_translation":
        errors.append(f"archive_type is {fm.get('archive_type')!r}, expected 'scan_translation'")
    for req in ("layout", "title", "date", "publication", "issue", "scan_set", "translation_segments"):
        if not fm.get(req):
            errors.append(f"Missing required frontmatter field: {req}")

    segs = fm.get("translation_segments") or []
    plates = [s for s in segs if s.get("type") == "image"]
    texts = [s for s in segs if s.get("type") != "image"]
    boxed = [s for s in texts if s.get("scan_box") or s.get("scan_boxes")]
    missing_zh = [
        s.get("region_id")
        for s in texts
        if not (s.get("translation") or (s.get("type") == "heading" and s.get("speaker")))
    ]
    pending_count = int(fm.get("pending_review_regions") or 0)
    wf = fm.get("workflow") or {}
    if wf.get("translation") == "manual-proofread" and pending_count != 0:
        errors.append(f"manual-proofread post still has pending_review_regions={pending_count}")
    if missing_zh:
        errors.append(f"{len(missing_zh)} segments missing Chinese translation: {missing_zh[:5]}")

    # Load canonical person names from _data/people.yml that legitimately contain kana (e.g. 斉藤むねお)
    allowed_kana_names: list[str] = []
    people_path = root / "_data" / "people.yml"
    if people_path.exists():
        _pdata = yaml.safe_load(people_path.read_text(encoding="utf-8")) or {}
        _items = _pdata.values() if isinstance(_pdata, dict) else (_pdata if isinstance(_pdata, list) else [])
        for _v in _items:
            if isinstance(_v, dict) and _v.get("name"):
                _nm = str(_v["name"])
                if FORBIDDEN_ZH_RE.search(_nm):
                    allowed_kana_names.append(_nm)
        allowed_kana_names.sort(key=len, reverse=True)

    def _strip_allowed_names(val: str) -> str:
        for _nm in allowed_kana_names:
            if _nm in val:
                val = val.replace(_nm, "")
        return val

    zh_char_hits = []
    for k in ("display_title", "dek", "summary"):
        val = _strip_allowed_names(str(fm.get(k) or ""))
        hit = FORBIDDEN_ZH_RE.search(val)
        if hit:
            zh_char_hits.append(f"fm.{k}:{repr(hit.group(0))}")
    for s in texts:
        for k in ("translation", "comment"):
            val = _strip_allowed_names(str(s.get(k) or ""))
            hit = FORBIDDEN_ZH_RE.search(val)
            if hit:
                zh_char_hits.append(f"{s.get('region_id')}.{k}:{repr(hit.group(0))}")
    if zh_char_hits:
        warnings.append(f"Japanese chars/punctuation in ZH fields ({len(zh_char_hits)}): {zh_char_hits[:6]}")

    scan_images = fm.get("scan_images", True) is not False
    box_pct = round(100.0 * len(boxed) / max(1, len(texts)), 1)
    checks["scan_images"] = scan_images
    checks["plates"] = len(plates)
    checks["text_segments"] = len(texts)
    checks["scan_box_coverage_pct"] = box_pct
    if scan_images and box_pct < 80.0:
        warnings.append(f"Low scan_box coverage: {len(boxed)}/{len(texts)} ({box_pct}%) — run tools/scan-boxes.py")
    if not scan_images and plates:
        errors.append(f"scan_images is false but post still contains {len(plates)} plate image segments")

    stem = post_path.stem
    rel_post = f"_posts/{post_path.name}"
    scan_set = str(fm.get("scan_set") or "")

    # 1. Registry + cache_scan
    reg_path = root / "design" / "scan_sets_2026-09.json"
    if reg_path.exists():
        reg = json.loads(reg_path.read_text(encoding="utf-8"))
        in_reg = any(s.get("slug") == scan_set for s in reg.get("sets") or [])
        checks["in_scan_registry"] = in_reg
        if not in_reg:
            warnings.append(f"scan_set {scan_set!r} not in design/scan_sets_2026-09.json")

    cache_dir = root / "data" / "cache_scan" / scan_set
    checks["cache_txt_count"] = len(list(cache_dir.glob("*.txt"))) if cache_dir.exists() else 0
    checks["cache_boxes_count"] = len(list(cache_dir.glob("*.boxes.json"))) if cache_dir.exists() else 0

    # 2. Covers
    covers_path = root / "_data" / "covers.yml"
    if covers_path.exists():
        covers = yaml.safe_load(covers_path.read_text(encoding="utf-8")) or {}
        missing_covers = [p.get("image") for p in plates if p.get("image") and p.get("image") not in covers]
        checks["missing_covers"] = len(missing_covers)
        if missing_covers:
            warnings.append(f"{len(missing_covers)} plate URLs missing from _data/covers.yml (run tools/build-cover-dims.py)")

    # 3. Master interview CSV / JSON
    csv_path = root / "data" / "pokemon_1000_interviews.csv"
    if csv_path.exists():
        csv_text = csv_path.read_text(encoding="utf-8-sig")
        in_csv = (rel_post in csv_text) or (stem in csv_text)
        checks["in_master_csv"] = in_csv
        if not in_csv:
            warnings.append(f"Not yet registered in data/pokemon_1000_interviews.csv (next free ID: {next_pkmn_id(csv_path)})")

    # 4. Quotes
    quotes_path = root / "_data" / "quotes.yml"
    if quotes_path.exists():
        q_raw = yaml.safe_load(quotes_path.read_text(encoding="utf-8"))
        q_list = q_raw.get("quotes") if isinstance(q_raw, dict) else q_raw
        if isinstance(q_list, dict):
            q_list = list(q_list.values())
        q_hits = [q for q in (q_list or []) if stem in str(q.get("post_slug") or q.get("post") or q.get("url") or "")]
        checks["linked_quotes"] = len(q_hits)
        if not q_hits:
            warnings.append("0 quotes linked in _data/quotes.yml (curate 3-5 representative quotes)")

    # 5. Post lore (dateless post ID, e.g. scan-famimaga64-1997-11-tajiri-interview.json)
    lore_id = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)
    lore_file = root / "data" / "post_lore" / f"{lore_id}.json"
    checks["has_post_lore"] = lore_file.exists()
    if not lore_file.exists():
        warnings.append(f"Missing {lore_file.relative_to(root)} (run: python tools/build-post-lore.py --only {lore_id})")

    # 6. People directory
    people_path = root / "_data" / "people.yml"
    if people_path.exists():
        pdata = yaml.safe_load(people_path.read_text(encoding="utf-8")) or {}
        known_names = set()
        if isinstance(pdata, dict):
            known_names.update(pdata.keys())
            for v in pdata.values():
                if isinstance(v, dict) and v.get("name"):
                    known_names.add(str(v["name"]))
        elif isinstance(pdata, list):
            for v in pdata:
                if isinstance(v, dict) and v.get("name"):
                    known_names.add(str(v["name"]))
        ent_people = (fm.get("entities") or {}).get("people") or []
        unmapped = [p for p in ent_people if p not in known_names]
        checks["unmapped_people"] = unmapped
        if unmapped:
            warnings.append(f"Interviewees not in _data/people.yml: {unmapped} (run tools/build-people.py)")

    return {"post": rel_post, "errors": errors, "warnings": warnings, "checks": checks}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit a scan_translation post and its site-wide sync state.")
    ap.add_argument("post", type=Path)
    ap.add_argument("--strict", action="store_true", help="Exit non-zero on warnings as well as errors.")
    args = ap.parse_args(argv)
    post_path = args.post if args.post.is_absolute() else (ROOT / args.post)
    res = audit_scan_post(post_path, ROOT)
    print(f"Scan Post Audit: {res['post']}")
    for k, v in res["checks"].items():
        print(f"  {k:24s}: {v}")
    if res["errors"]:
        print(f"ERRORS ({len(res['errors'])}):")
        for e in res["errors"]:
            print(f"  [ERR] {e}")
    if res["warnings"]:
        print(f"WARNINGS / TODO ({len(res['warnings'])}):")
        for w in res["warnings"]:
            print(f"  [WARN] {w}")
    if not res["errors"] and not res["warnings"]:
        print("PASS: post and all downstream site sync checks are clean.")
    if res["errors"] or (args.strict and res["warnings"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

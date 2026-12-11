"""Convert a PokeAmiceScanner export folder into a prepared magazine scan set.

Bridges PokeAmiceScanner's flat export (`export-manifest.json` + `0001.jpg..`)
directly into the `<scan_root>/<slug>_prepared/{archive,web,scan-manifest.json}`
structure consumed by `tools/import-scan-set.py` and `tools/scan-boxes.py`, with:
  - selective page inclusion/renaming (`--pages 0001:TOC:1,0002:P06:6,...`)
    or exclusion (`--exclude 0010,0011,0012`)
  - automatic edge-bleed / text-cutoff warning check on all 4 margins
  - untouched 300 dpi archive master copy + EXIF-normalized 2048px web JPEG
  - optional idempotent upsert into `design/scan_sets_2026-09.json` (`--register`)

Examples:
    python tools/prepare-scanner-export.py inspect "P:/PokeAmiceScanner/Data/scan-exports/..."
    python tools/prepare-scanner-export.py prepare "P:/PokeAmiceScanner/Data/scan-exports/..." ^
        --slug famimaga64-1997-11 ^
        --pages "0001:TOC:1,0002:P06:6,0003:P07:7,0004:P08:8,0005:P09:9,0006:P10:10,0007:P11:11,0008:P12:12,0009:P13:13" ^
        --publication "ファミマガ64" --publication-zh "ファミマガ64（Famimaga 64）" ^
        --issue "1997年11月号（Issue 26）" --date 1997-09-30 --publisher "徳間書店インターメディア" ^
        --register
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageOps

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "design" / "scan_sets_2026-09.json"
DEFAULT_SCAN_ROOT = Path(os.environ.get("POKEAMICE_SCAN_ROOT") or "P:/WEBSITE/scan")
WEB_MAX_EDGE = 2048
WEB_JPEG_QUALITY = 88


def load_export_pages(export_dir: Path) -> tuple[dict, list[dict]]:
    manifest_path = export_dir / "export-manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        pages = list(manifest.get("pages") or [])
    else:
        manifest = {"project": export_dir.name, "mode": "directory-fallback"}
        pages = [
            {"file": p.name, "scan": idx, "page": idx}
            for idx, p in enumerate(
                sorted(
                    p for p in export_dir.iterdir()
                    if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png"}
                ),
                start=1,
            )
        ]
    return manifest, pages


def parse_page_spec(spec: str) -> list[tuple[str, str, int | None]]:
    """Parse '0001:TOC:1,0002:P06:6' -> [('0001', 'TOC', 1), ('0002', 'P06', 6)]."""
    out = []
    for chunk in (spec or "").split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        parts = [p.strip() for p in chunk.split(":")]
        src = Path(parts[0]).stem
        dest = Path(parts[1]).stem if len(parts) >= 2 and parts[1] else src
        page_num = int(parts[2]) if len(parts) >= 3 and parts[2] else None
        out.append((src, dest, page_num))
    return out


def edge_ink_warnings(image_path: Path, strip_px: int = 6, dark_thresh: int = 120, ratio_warn: float = 0.22) -> list[str]:
    """Flag margins with heavy dark ink right against the image border (possible cut text)."""
    with Image.open(image_path) as im:
        gray = ImageOps.exif_transpose(im).convert("L")
        w, h = gray.size
        s = max(2, min(strip_px, w // 20, h // 20))
        strips = {
            "top": gray.crop((0, 0, w, s)),
            "bottom": gray.crop((0, h - s, w, h)),
            "left": gray.crop((0, 0, s, h)),
            "right": gray.crop((w - s, 0, w, h)),
        }
        warnings = []
        for side, crop in strips.items():
            px = crop.tobytes()
            dark = sum(1 for v in px if v < dark_thresh)
            ratio = dark / max(1, len(px))
            # Very high ratio (>0.85) is usually a full-bleed color border, not clipped body text.
            if ratio_warn <= ratio <= 0.85:
                warnings.append(f"{side}_edge_ink={ratio:.2f}")
        return warnings


def make_web_derivative(src: Path, dest: Path, max_edge: int = WEB_MAX_EDGE, quality: int = WEB_JPEG_QUALITY) -> tuple[int, int, int]:
    """Produce EXIF-normalized 2048px longest-edge JPEG for COS CDN and scan-boxes."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        w, h = im.size
        longest = max(w, h)
        if longest > max_edge:
            scale = max_edge / float(longest)
            im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.Resampling.LANCZOS)
        im.save(dest, format="JPEG", quality=quality, optimize=True, progressive=True)
        out_w, out_h = im.size
    return out_w, out_h, dest.stat().st_size


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def select_pages(
    raw_pages: list[dict],
    export_dir: Path,
    page_spec: str = "",
    exclude_spec: str = "",
) -> list[dict]:
    by_stem = {Path(str(p["file"])).stem: p for p in raw_pages}
    selected = []
    if page_spec:
        for idx, (src_stem, dest_stem, printed_page) in enumerate(parse_page_spec(page_spec), start=1):
            meta = by_stem.get(src_stem)
            if meta is None:
                raise FileNotFoundError(f"Page stem {src_stem!r} not found in {export_dir}")
            src_path = export_dir / meta["file"]
            if not src_path.exists():
                raise FileNotFoundError(src_path)
            selected.append({
                "src_path": src_path,
                "src_meta": meta,
                "dest_stem": dest_stem,
                "page": printed_page if printed_page is not None else int(meta.get("scan") or idx),
            })
        return selected

    excluded = {Path(x.strip()).stem for x in (exclude_spec or "").split(",") if x.strip()}
    for idx, meta in enumerate(raw_pages, start=1):
        stem = Path(str(meta["file"])).stem
        if stem in excluded:
            continue
        src_path = export_dir / meta["file"]
        if not src_path.exists():
            raise FileNotFoundError(src_path)
        selected.append({
            "src_path": src_path,
            "src_meta": meta,
            "dest_stem": f"P{idx:02d}",
            "page": int(meta.get("scan") or idx),
        })
    return selected


def prepare_export(
    export_dir: Path,
    slug: str,
    scan_root: Path = DEFAULT_SCAN_ROOT,
    page_spec: str = "",
    exclude_spec: str = "",
    max_edge: int = WEB_MAX_EDGE,
    quality: int = WEB_JPEG_QUALITY,
) -> dict:
    manifest, raw_pages = load_export_pages(export_dir)
    chosen = select_pages(raw_pages, export_dir, page_spec=page_spec, exclude_spec=exclude_spec)
    if not chosen:
        raise ValueError("No pages selected for preparation.")

    prep_dir = scan_root / f"{slug}_prepared"
    archive_dir = prep_dir / "archive"
    web_dir = prep_dir / "web"
    archive_dir.mkdir(parents=True, exist_ok=True)
    web_dir.mkdir(parents=True, exist_ok=True)

    prepared_pages = []
    for item in chosen:
        src = item["src_path"]
        dest_stem = item["dest_stem"]
        arch_dst = archive_dir / f"{dest_stem}.jpg"
        web_dst = web_dir / f"{dest_stem}.jpg"
        shutil.copy2(src, arch_dst)
        with Image.open(arch_dst) as im:
            im = ImageOps.exif_transpose(im)
            mw, mh = im.size
        ww, wh, wbytes = make_web_derivative(arch_dst, web_dst, max_edge=max_edge, quality=quality)
        warns = edge_ink_warnings(arch_dst)
        prepared_pages.append({
            "file": dest_stem,
            "page": item["page"],
            "source_file": src.name,
            "raw_sha256": sha256_file(arch_dst),
            "master_size": [mw, mh],
            "master_bytes": arch_dst.stat().st_size,
            "web_size": [ww, wh],
            "bytes": wbytes,
            "edge_warnings": warns,
            "desc": f"P.{item['page']} ({src.name})" if dest_stem != "TOC" else f"目次 / Contents ({src.name})",
        })

    out_manifest = {
        "slug": slug,
        "source_project": manifest.get("project") or export_dir.name,
        "source_export_dir": str(export_dir),
        "exported_at": manifest.get("exportedAt"),
        "web_max_edge": max_edge,
        "pages": prepared_pages,
    }
    (prep_dir / "scan-manifest.json").write_text(
        json.dumps(out_manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return {"prep_dir": prep_dir, "manifest": out_manifest}


def register_set(
    registry_path: Path,
    slug: str,
    scan_root: Path,
    prepared_manifest: dict,
    publication: str,
    publication_zh: str,
    issue: str,
    date: str,
    publisher: str = "",
    scan_note: str = "",
) -> dict:
    reg = json.loads(registry_path.read_text(encoding="utf-8"))
    sets = reg.setdefault("sets", [])
    existing = next((s for s in sets if s.get("slug") == slug), None)

    pages_payload = [
        {
            "file": p["file"],
            "page": p["page"],
            "desc": p["desc"],
            "bytes": p["bytes"],
        }
        for p in prepared_manifest["pages"]
    ]
    entry = {
        "slug": slug,
        "publication": publication,
        "publication_zh": publication_zh or publication,
        "issue": issue,
        "date": date,
        "publisher": publisher,
        "scan_root": scan_root.as_posix(),
        "dir": f"{slug}_prepared",
        "scan_note": scan_note or f"由 PokeAmiceScanner 300dpi 原刊扫描导出（{prepared_manifest['source_project']}），经 prepare-scanner-export.py 生成 2048px 网页页图。",
        "pages": pages_payload,
        "features": existing.get("features", []) if existing else [],
    }
    if existing is not None:
        sets[sets.index(existing)] = entry
    else:
        sets.append(entry)
    registry_path.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return entry


def cmd_inspect(export_dir: Path) -> None:
    manifest, pages = load_export_pages(export_dir)
    print(f"Project : {manifest.get('project', export_dir.name)}")
    print(f"Exported: {manifest.get('exportedAt', 'unknown')}")
    print(f"Pages   : {len(pages)}")
    for p in pages:
        fp = export_dir / p["file"]
        if not fp.exists():
            print(f"  MISSING  {p['file']}")
            continue
        with Image.open(fp) as im:
            w, h = ImageOps.exif_transpose(im).size
        warns = edge_ink_warnings(fp)
        warn_str = f"  WARN[{', '.join(warns)}]" if warns else ""
        print(f"  {p['file']:10s}  {w:4d}x{h:4d}  {fp.stat().st_size // 1024:5d} KB  dpi={p.get('dpi', '?')}{warn_str}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Adapt PokeAmiceScanner exports into PokeAmice scan sets.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_in = sub.add_parser("inspect", help="Inspect export manifest, image sizes, and edge-ink warnings.")
    p_in.add_argument("export_dir", type=Path)

    p_prep = sub.add_parser("prepare", help="Build <scan_root>/<slug>_prepared/{archive,web} and optional registry entry.")
    p_prep.add_argument("export_dir", type=Path)
    p_prep.add_argument("--slug", required=True)
    p_prep.add_argument("--scan-root", type=Path, default=DEFAULT_SCAN_ROOT)
    p_prep.add_argument("--pages", default="", help="Comma list of srcStem:destStem:printedPage (e.g. 0001:TOC:1,0002:P06:6)")
    p_prep.add_argument("--exclude", default="", help="Comma list of source stems to skip (ignored if --pages is given)")
    p_prep.add_argument("--max-edge", type=int, default=WEB_MAX_EDGE)
    p_prep.add_argument("--quality", type=int, default=WEB_JPEG_QUALITY)
    p_prep.add_argument("--register", action="store_true", help="Upsert into design/scan_sets_2026-09.json")
    p_prep.add_argument("--registry", type=Path, default=REGISTRY)
    p_prep.add_argument("--publication", default="")
    p_prep.add_argument("--publication-zh", default="")
    p_prep.add_argument("--issue", default="")
    p_prep.add_argument("--date", default="")
    p_prep.add_argument("--publisher", default="")
    p_prep.add_argument("--scan-note", default="")

    args = ap.parse_args(argv)
    if args.cmd == "inspect":
        cmd_inspect(args.export_dir)
        return 0

    res = prepare_export(
        export_dir=args.export_dir,
        slug=args.slug,
        scan_root=args.scan_root,
        page_spec=args.pages,
        exclude_spec=args.exclude,
        max_edge=args.max_edge,
        quality=args.quality,
    )
    print(f"Prepared {len(res['manifest']['pages'])} pages -> {res['prep_dir']}")
    for p in res["manifest"]["pages"]:
        warn = f"  WARN[{', '.join(p['edge_warnings'])}]" if p["edge_warnings"] else ""
        print(f"  {p['file']:8s} (P.{p['page']}) <- {p['source_file']}  web={p['web_size'][0]}x{p['web_size'][1]} ({p['bytes']//1024} KB){warn}")

    if args.register:
        for req_name in ("publication", "issue", "date"):
            if not getattr(args, req_name):
                raise SystemExit(f"--register requires --{req_name}")
        entry = register_set(
            registry_path=args.registry,
            slug=args.slug,
            scan_root=args.scan_root,
            prepared_manifest=res["manifest"],
            publication=args.publication,
            publication_zh=args.publication_zh or args.publication,
            issue=args.issue,
            date=args.date,
            publisher=args.publisher,
            scan_note=args.scan_note,
        )
        print(f"Registered set {entry['slug']!r} in {args.registry} (features={len(entry['features'])})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

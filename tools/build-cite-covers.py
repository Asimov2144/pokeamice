"""Covers of the scanned magazines for the quote card (assets/js/cite.js).

A scan's pages live on gallery.pokeamice.com, which sends no CORS header, so a canvas that draws one
can no longer be exported. The card draws a small same-origin copy instead:

    assets/img/cite-covers/<set>.jpg      at most 900 px on the long side
    _data/cite_covers.yml                 page address -> that copy

The copies are made from the prepared scans on this machine, never from the network:

    python tools/build-cite-covers.py "P:/WEBSITE/pokeamice-main (1)/pokeamice-main/scan-prepared" [more roots]

A cover with no copy falls back to the 400 px one the timeline has (_data/timeline_thumbnails.yml);
with neither, the card goes without a cover. Covers already in the list are kept.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/img/cite-covers"
DATA = ROOT / "_data/cite_covers.yml"
LONG = 900


def covers() -> list[str]:
    found = []
    for path in sorted((ROOT / "_posts").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if "translation_segments:" not in text:
            continue
        front = yaml.load(text.split("\n---", 1)[0].lstrip("-"), yaml.CSafeLoader) or {}
        plates = [s["image"] for s in front.get("translation_segments") or [] if s.get("type") == "image" and s.get("image")]
        if plates and plates[0].startswith("http") and plates[0] not in found:
            found.append(plates[0])
    return found


def main() -> int:
    roots = [Path(p) for p in sys.argv[1:]]
    known = yaml.safe_load(DATA.read_text(encoding="utf-8")) if DATA.exists() else {}
    known = known or {}
    thumbs = yaml.safe_load((ROOT / "_data/timeline_thumbnails.yml").read_text(encoding="utf-8")) or {}
    wanted = covers()
    places: dict[tuple[str, str], Path] = {}
    for root in roots:
        for folder, _, files in os.walk(root):
            parts = Path(folder).parts
            for url in wanted:
                scan_set, name = url.split("/scan-archive/")[-1].split("/")[0], url.rsplit("/", 1)[-1]
                if scan_set in parts and name in files:
                    places.setdefault((scan_set, name), Path(folder) / name)
    OUT.mkdir(parents=True, exist_ok=True)
    missing = []
    for url in wanted:
        scan_set, name = url.split("/scan-archive/")[-1].split("/")[0], url.rsplit("/", 1)[-1]
        source = places.get((scan_set, name))
        if source:
            image = Image.open(source).convert("RGB")
            image.thumbnail((LONG, LONG), Image.LANCZOS)
            target = OUT / f"{scan_set}.jpg"
            image.save(target, quality=82, optimize=True, progressive=True)
            known[url] = f"/assets/img/cite-covers/{target.name}"
        elif url not in known and url not in thumbs:
            missing.append(url)
    lines = ["# Quote-card covers for scans: page address -> a same-origin copy. Written by tools/build-cite-covers.py.\n"]
    lines += [f'"{url}": {known[url]}\n' for url in sorted(known)]
    DATA.write_text("".join(lines), encoding="utf-8", newline="")
    print(f"{len(wanted)} covers: {len(known)} copied, {sum(u in thumbs and u not in known for u in wanted)} from the timeline, {len(missing)} without")
    for url in missing:
        print("  ", url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

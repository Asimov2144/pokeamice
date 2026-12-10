"""Re-run of design/original-check-2026-11-26/sweep.py on the posts the 12-09/10 proofreading waves changed.

  python sweep2.py score    -> sweep/scores_wave.json + a summary (uses the cached source pages)
  python sweep2.py fetch    -> fetch the pages not cached yet (known-bad URLs of the 11-26 run are skipped)
  python sweep2.py triage   -> page length / coverage both ways for the posts with flagged rows

Same measure as the 11-26 run: per row, the share of the `original` text's 6-grams (12-grams for Latin text) found in the
source page text; a row under 0.5 is flagged. Rows under 40 normalised characters are not checked.
"""
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import yaml

sys.stdout.reconfigure(encoding="utf-8")
WT = r"P:\WEBSITE\.docs-verify\original-recheck-1210"
OUT = os.path.join(WT, "sweep")
PG = os.path.join(OUT, "pages")
SKIP_HOSTS = ("style.fm",)
WAVE = set(open(os.path.join(WT, "wave_stems.txt"), encoding="utf-8").read().split())
_EP = os.path.join(OUT, "extra_pages.json")   # paginate.py: the later pages of multi-page sources
EXTRA = json.load(open(_EP, encoding="utf-8")) if os.path.exists(_EP) else {}


def posts(only_wave=True):
    for p in sorted(glob.glob(os.path.join(WT, "_posts", "*.md"))):
        stem = os.path.basename(p)[:-3]
        if only_wave and stem not in WAVE:
            continue
        t = open(p, encoding="utf-8").read().replace("\r\n", "\n")
        if not t.startswith("---"):
            continue
        try:
            fm = yaml.safe_load(t.split("---", 2)[1])
        except Exception:
            continue
        rows = fm.get("parallel_items") or fm.get("translation_segments")
        if not rows:
            continue
        src = fm.get("source") if isinstance(fm.get("source"), dict) else {}
        urls = []
        for u in (src.get("archive_url"), src.get("url"), fm.get("source_url"), fm.get("archive_url"), fm.get("outlet_url")):
            if u and u not in urls and str(u).startswith("http"):
                urls.append(str(u))
        yield stem, fm, rows, urls + [u for u in EXTRA.get(stem, []) if u not in urls]


def cache_path(u):
    return os.path.join(PG, hashlib.md5(u.encode()).hexdigest() + ".bin")


def decode(b):
    if b[:2] == bytes([31, 139]):
        import gzip
        b = gzip.decompress(b)
    head = b[:4000].decode("ascii", "ignore").lower()
    m = re.search(r"charset=[\"']?([a-z0-9_\-]+)", head)
    for e in ([m.group(1)] if m else []) + ["utf-8", "cp932", "euc-jp"]:
        try:
            return b.decode(e)
        except Exception:
            pass
    return b.decode("utf-8", "ignore")


def page_text(u):
    cp = cache_path(u)
    if not os.path.exists(cp):
        return None
    t = decode(open(cp, "rb").read())
    t = re.sub(r"(?is)<(script|style|noscript|rt|rp)\b.*?</\1>", " ", t)   # ruby readings are not part of the text
    return html.unescape(re.sub(r"<[^>]+>", " ", t))


def norm(s):
    import unicodedata
    s = unicodedata.normalize("NFKC", html.unescape(str(s or ""))).lower()   # full / half width alike
    return re.sub(r"[^0-9a-z\u3040-\u30ff\u3400-\u9fff]+", "", s)


def grams(s, k):
    return {s[i:i + k] for i in range(len(s) - k + 1)}


def k_for(s):
    cjk = len(re.findall(r"[\u3040-\u30ff\u3400-\u9fff]", s))
    return 6 if cjk > len(s) * 0.3 else 12


def fetch_one(u):
    cp = cache_path(u)
    if os.path.exists(cp):
        return u, "cached"
    m = re.match(r"(https?://web\.archive\.org/web/\d+)/(https?://.+)$", u)
    v = (m.group(1) + "id_/" + m.group(2)) if m else u
    code = "000"
    for _ in range(2):
        try:
            r = subprocess.run(["curl", "-sL", "-m", "60", "--max-filesize", "8000000", "-A", "Mozilla/5.0", "-o", cp, "-w", "%{http_code}", v],
                               capture_output=True, text=True, timeout=80)
            code = r.stdout.strip()
        except Exception:
            code = "000"
        if code == "200":
            return u, code
        if os.path.exists(cp):
            os.remove(cp)
    return u, code


cmd = sys.argv[1]
if cmd == "fetch":
    bad = {u for u, _ in json.load(open(os.path.join(OUT, "baseline_fetch_bad.json"), encoding="utf-8"))}
    todo = set()
    for stem, fm, rows, urls in posts():
        for u in urls:
            if any(h in u for h in SKIP_HOSTS) or u in bad or os.path.exists(cache_path(u)):
                continue
            todo.add(u)
    todo = sorted(todo)
    print("to fetch", len(todo), "(known-bad URLs of the 11-26 run skipped)", flush=True)
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(fetch_one, todo))
    from collections import Counter
    print(Counter(c for _, c in res), flush=True)
    json.dump(res, open(os.path.join(OUT, "fetch_wave.json"), "w", encoding="utf-8"), ensure_ascii=False)
elif cmd in ("score", "triage"):
    base = json.load(open(os.path.join(OUT, "baseline_scores.json"), encoding="utf-8"))
    out = {}
    for stem, fm, rows, urls in posts():
        if any("style.fm" in u for u in urls):
            out[stem] = {"status": "style.fm"}
            continue
        if not urls:
            out[stem] = {"status": "nourl"}
            continue
        txt = None
        for u in urls:
            pt = page_text(u)
            if pt and len(norm(pt)) > 200:
                txt = (txt or "") + pt
        if not txt:
            out[stem] = {"status": "nopage", "urls": urls}
            continue
        N = norm(txt)
        flagged, checked = [], 0
        for i, r in enumerate(rows):
            if r.get("type") == "image":
                continue
            o = norm(r.get("original"))
            if len(o) < 40:
                continue
            g = grams(o, k_for(str(r.get("original"))))
            if not g:
                continue
            c = sum(1 for x in g if x in N) / len(g)
            checked += 1
            if c < 0.5:
                flagged.append([i, round(c, 2), r.get("type", ""), str(r.get("original"))[:60]])
        out[stem] = {"status": "ok", "rows": len(rows), "checked": checked, "flagged": flagged, "urls": urls}
    json.dump(out, open(os.path.join(OUT, "scores_wave.json"), "w", encoding="utf-8"), ensure_ascii=False)
    from collections import Counter
    c = Counter(v["status"] for v in out.values())
    print("wave posts", len(out), dict(c))
    ok = {s: v for s, v in out.items() if v["status"] == "ok"}
    clean = [s for s, v in ok.items() if not v["flagged"]]
    fl = sorted(((len(v["flagged"]), v["checked"], s) for s, v in ok.items() if v["flagged"]), reverse=True)
    print("scored", len(ok), "clean", len(clean), "with flagged rows", len(fl), "flagged rows", sum(n for n, _, _ in fl),
          "rows checked", sum(v["checked"] for v in ok.values()))
    seen_before = sum(1 for s in out if s in base)
    print("in the 11-26 baseline:", seen_before)
    for n, ch, s in fl[:40]:
        b = base.get(s, {})
        print(f"{n:3d}/{ch:<3d} {s[:72]}  baseline:{b.get('status','-')}/{len(b.get('flagged', [])) if b.get('status') == 'ok' else '-'}")
    if cmd == "triage":
        res = []
        for stem, fm, rows, urls in posts():
            v = out.get(stem)
            if not v or v["status"] != "ok" or not v["flagged"] or "-scan-" in stem:
                continue
            txt = "".join(page_text(u) or "" for u in urls)
            N = norm(txt)
            O = "".join(norm(r.get("original")) for r in rows if r.get("type") != "image")
            k = k_for(txt[:3000]) if txt else 6
            gO, gN = grams(O, k), grams(N, k)
            a = sum(1 for x in gO if x in N) / max(1, len(gO))
            b = len(gN & gO) / max(1, len(gN))
            res.append((stem, len(N), len(O), round(a, 2), round(b, 2), len(v["flagged"]), v["checked"]))
        json.dump(res, open(os.path.join(OUT, "triage_wave.json"), "w", encoding="utf-8"), ensure_ascii=False)
        for r in sorted(res, key=lambda r: r[3])[:45]:
            print("pageLen %6d postOrigLen %6d  post->page %.2f page->post %.2f  flagged %d/%d  %s" % (r[1], r[2], r[3], r[4], r[5], r[6], r[0][:60]))

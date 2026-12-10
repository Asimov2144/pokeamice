"""Last pass: site-specific page numbering for the multi-page sources the generic crawl could not follow.

  Hobonichi  https://www.1101.com/nintendo/ninN/ninN-1.htm   -> ninN-2.htm .. ninN-9.htm
  Nintendo   .../interview/<code>/volN/index.html            -> index2.html .. index6.html (same folder)
  NOM        https://www.nintendo.co.jp/nom/....../pageNN.html or index.html -> page01.html .. page09.html (same folder)
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
sys.argv = ["x", "none"]
HEAD = open(r"P:/WEBSITE/.docs-verify/original-recheck-1210/sweep2.py", encoding="utf-8").read().split("cmd = sys.argv[1]")[0]
ns = {}
exec(compile(HEAD, "sweep2_head", "exec"), ns)
posts, cache_path, OUT = ns["posts"], ns["cache_path"], ns["OUT"]
scores = json.load(open(os.path.join(OUT, "scores_wave.json"), encoding="utf-8"))
flagged = {s for s, v in scores.items() if v["status"] == "ok" and v["flagged"]}
EP = os.path.join(OUT, "extra_pages.json")
extra = json.load(open(EP, encoding="utf-8")) if os.path.exists(EP) else {}


def cands(u):
    inner = re.sub(r"^https?://web\.archive\.org/web/\d+(?:id_)?/", "", u).split("#")[0]
    m = re.match(r"(https?://www\.1101\.com/nintendo/(nin\d+)/)\2-1\.htm", inner)
    if m:
        return [f"{m.group(1)}{m.group(2)}-{k}.htm" for k in range(2, 10)]
    m = re.match(r"(https?://www\.nintendo\.co\.jp(?::80)?/(?:ds|3ds)/interview/\w+/(?:vol\d+|sp)/)index\d*\.html?", inner)
    if m:
        return [f"{m.group(1)}index{k}.html" for k in range(2, 7)] + [f"{m.group(1)}index.html"]
    m = re.match(r"(https?://www\.nintendo\.co\.jp/nom/.+/)(?:page\d+|index)\.html?", inner)
    if m:
        return [f"{m.group(1)}page{k:02d}.html" for k in range(1, 10)] + [f"{m.group(1)}index.html"]
    return []


def fetch(u):
    cp = cache_path(u)
    if os.path.exists(cp):
        return u, True
    for v in (u, "https://web.archive.org/web/2id_/" + u):
        try:
            r = subprocess.run(["curl", "-sL", "-m", "45", "--max-filesize", "8000000", "-A", "Mozilla/5.0", "-o", cp, "-w", "%{http_code}", v],
                               capture_output=True, text=True, timeout=60)
            code = r.stdout.strip()
        except Exception:
            code = "000"
        if code == "200" and os.path.getsize(cp) > 800:
            return u, True
        if os.path.exists(cp):
            os.remove(cp)
    return u, False


todo = {}
for stem, fm, rows, urls in posts():
    if stem in flagged:
        c = [x for x in cands(urls[0]) if x not in urls]
        if c:
            todo[stem] = c
print("posts:", len(todo), "candidate pages:", sum(len(v) for v in todo.values()), flush=True)
allu = sorted({u for v in todo.values() for u in v})
with ThreadPoolExecutor(6) as ex:
    ok = dict(ex.map(fetch, allu))
for s, v in todo.items():
    got = [u for u in v if ok.get(u)]
    if got:
        extra[s] = sorted(set(extra.get(s, [])) | set(got))
json.dump(extra, open(EP, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("fetched", sum(1 for v in ok.values() if v), "of", len(ok), "; posts with extra pages now:", len(extra), flush=True)

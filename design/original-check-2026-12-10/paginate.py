"""Fetch the later pages of multi-page sources for the posts the sweep flagged, so a row on page 2 is not 'missing'.

  python paginate.py     -> sweep/extra_pages.json  (stem -> the extra page URLs that were fetched and cached)

Next-page links are read from the cached first page: ?page=N, <base>/N or <base>/N/, <name>_N.html, index_N.html (N = 2..9).
Each is fetched live, then from the Wayback Machine (id_ form) if that fails. sweep2.py adds them to the post's URLs.
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urldefrag

sys.stdout.reconfigure(encoding="utf-8")
sys.argv = ["x", "none"]
HEAD = open(r"P:/WEBSITE/.docs-verify/original-recheck-1210/sweep2.py", encoding="utf-8").read().split("cmd = sys.argv[1]")[0]
ns = {}
exec(compile(HEAD, "sweep2_head", "exec"), ns)
posts, cache_path, decode, OUT = ns["posts"], ns["cache_path"], ns["decode"], ns["OUT"]
scores = json.load(open(os.path.join(OUT, "scores_wave.json"), encoding="utf-8"))
flagged = {s for s, v in scores.items() if v["status"] == "ok" and v["flagged"]}
PAGE_RE = re.compile(r"(\?page=[2-9]\b|/[2-9]/?$|_[2-9]\.html?$|index_[2-9]\.html?$|/page/[2-9]/?$)")


def candidates(stem, urls):
    found = []
    for u in urls[:1]:
        cp = cache_path(u)
        if not os.path.exists(cp):
            continue
        inner = re.sub(r"^https?://web\.archive\.org/web/\d+(?:id_)?/", "", u)
        html = decode(open(cp, "rb").read())
        root = inner.split("#")[0].split("?")[0].rstrip("/")
        stem_name = re.sub(r"(_\d)?\.html?$", "", root)
        for h in set(re.findall(r"href=[\"']([^\"']+)[\"']", html)):
            a = urldefrag(urljoin(inner, h))[0]
            if a == inner or not PAGE_RE.search(a):
                continue
            same = a.startswith(root) or a.startswith(stem_name) or (root.rsplit("/", 1)[0] in a and "index_" in a)
            if same and a not in found:
                found.append(a)
    return sorted(found)[:9]


def fetch(u):
    cp = cache_path(u)
    if os.path.exists(cp):
        return u, True
    for v in (u, "https://web.archive.org/web/2id_/" + u):
        try:
            r = subprocess.run(["curl", "-sL", "-m", "60", "--max-filesize", "8000000", "-A", "Mozilla/5.0", "-o", cp, "-w", "%{http_code}", v],
                               capture_output=True, text=True, timeout=80)
            code = r.stdout.strip()
        except Exception:
            code = "000"
        if code == "200" and os.path.getsize(cp) > 500:
            return u, True
        if os.path.exists(cp):
            os.remove(cp)
    return u, False


todo = {}
for stem, fm, rows, urls in posts():
    if stem in flagged:
        c = candidates(stem, urls)
        if c:
            todo[stem] = c
print("posts with next-page links:", len(todo), "pages to fetch:", sum(len(v) for v in todo.values()), flush=True)
allu = sorted({u for v in todo.values() for u in v})
with ThreadPoolExecutor(6) as ex:
    ok = dict(ex.map(fetch, allu))
extra = {s: [u for u in v if ok.get(u)] for s, v in todo.items()}
extra = {s: v for s, v in extra.items() if v}
json.dump(extra, open(os.path.join(OUT, "extra_pages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("fetched", sum(1 for v in ok.values() if v), "of", len(ok), "; posts that gained pages:", len(extra), flush=True)

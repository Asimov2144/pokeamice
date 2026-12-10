"""Fetch the real later pages of the eight 'scattered rows' posts (links read from their cached first pages)."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
sys.argv = ["x", "none"]
HEAD = open(r"P:/WEBSITE/.docs-verify/original-recheck-1210/sweep2.py", encoding="utf-8").read().split("cmd = sys.argv[1]")[0]
ns = {}
exec(compile(HEAD, "sweep2_head", "exec"), ns)
cache_path, OUT = ns["cache_path"], ns["OUT"]

WB = "http://web.archive.org/web/{}id_/{}"
PLAN = {
    "2016-02-17-interview-denfami-xevious-tajiri-sugimori-endo":
        [f"https://news.denfaminicogamer.jp/projectbook/xevious/{k}" for k in range(2, 7)],
    "2009-09-18-interview-dengeki-hgss-shigeki-morimoto":
        [f"https://dengekionline.com/elem/000/000/193/193021/index-{k}.html" for k in range(2, 7)],
    "2013-11-16-interview-dengeki-xy-masuda-kageyama-setting-art":
        [f"https://dengekionline.com/elem/000/000/753/753933/index-{k}.html" for k in range(2, 5)],
    "2010-12-24-interview-nintendo-joshidaisei-masuda-sugimori-bw":
        [WB.format("20101227010653", f"http://www.nintendo.co.jp:80/ds/interview/irbj/sp/index{k}.html") for k in range(2, 9)],
    "2018-05-02-interview-pokemon-official-pikachu-tanjou-hiwa":
        [WB.format("20180530085007", f"http://www.pokemon.co.jp/corporate/pikachu/page_0{k}.html") for k in range(2, 5)],
    "2001-11-01-interview-nom-2001-pokemon-card-e-creatures":
        [WB.format("20021216111423", f"https://www.nintendo.co.jp/nom/0111/01/page0{k}.html") for k in (1, 3, 4, 5)],
}


def fetch(u):
    cp = cache_path(u)
    if os.path.exists(cp):
        return u, True
    cands = [u] if "web.archive.org" in u else [u, "https://web.archive.org/web/2id_/" + u]
    for v in cands:
        try:
            r = subprocess.run(["curl", "-sL", "-m", "60", "-A", "Mozilla/5.0", "-o", cp, "-w", "%{http_code}", v],
                               capture_output=True, text=True, timeout=80)
            code = r.stdout.strip()
        except Exception:
            code = "000"
        if code == "200" and os.path.getsize(cp) > 800:
            return u, True
        if os.path.exists(cp):
            os.remove(cp)
    return u, False


allu = sorted({u for v in PLAN.values() for u in v})
with ThreadPoolExecutor(6) as ex:
    ok = dict(ex.map(fetch, allu))
EP = os.path.join(OUT, "extra_pages.json")
extra = json.load(open(EP, encoding="utf-8")) if os.path.exists(EP) else {}
for s, v in PLAN.items():
    got = [u for u in v if ok.get(u)]
    print(s[:60], "fetched", len(got), "of", len(v))
    if got:
        extra[s] = sorted(set(extra.get(s, [])) | set(got))
json.dump(extra, open(EP, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

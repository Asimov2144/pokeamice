#!/usr/bin/env python3
"""Sample pages for the English and Japanese home: the Chinese home page's own skeleton and style
sheets with the words and the cards of each language. Static, for looking at; nothing here is built.

    python -X utf8 gen.py <folder with index.html, en.html, ja.html, catalogue.json saved from the live site>
"""
import glob, html, json, re, sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, quote
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LIVE = Path(sys.argv[1])
ORIGIN = "https://docs.pokeamice.com"
esc = lambda s: html.escape(str(s), quote=True)
load = lambda p: yaml.load(open(p, encoding="utf-8"), getattr(yaml, "CSafeLoader", yaml.SafeLoader))
read = lambda n: (LIVE / n).read_text(encoding="utf-8")

home, en_live, ja_live = read("index.html"), read("en.html"), read("ja.html")
cat = json.loads(read("catalogue.json"))
by_url = {unquote(c["url"]): c for c in cat}
games = {}
for g in load(ROOT / "_data/credits_games.yml"):
    for k in (g.get("work"), g["title_zh"]):
        if k:
            games.setdefault(k, g)
works = {w["name"]: w for w in load(ROOT / "_data/works.yml")}
inv = {k: int(v) for k, v in re.findall(r'data-inv="(\w+)"[^>]*>(\d+)<', home + en_live)}
front = lambda p: yaml.safe_load(re.match(r"---\r?\n(.*?)\r?\n---", Path(p).read_text(encoding="utf-8"), re.S).group(1))


WRONG_PUB = []
UNNAMED = set()  # games with no English or Japanese name in the data: left off rather than shown in Chinese


def pub(c):
    return re.split(r"（| \(", c.get("publication") or c.get("source") or "")[0].strip()


CJK = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")


def en_outlet(name):
    """An outlet's name without the Chinese around it; "" when nothing English is left."""
    if "TIME Magazine" in name:
        return "TIME"
    name = re.split(r"[《（(]", CJK.split(name)[0])[0].strip(" ·:：/|-—")
    name = re.sub(r"\s+(19|20)\d\d$", "", name)
    return re.sub(r"^(Game Informer|IGN|Nintendo Power|GameSpot|Pokemon\.com)\b.*", r"\1", name)


def ja_title(g):
    """The Japanese name of a game, from the address of its Japanese staff-roll page."""
    m = re.search(r"/wiki/(.+?)のスタッフクレジット", unquote(g.get("source_ja") or ""))
    return re.sub(r"^ポケットモンスター ?", "", m.group(1).replace("_", " ")) if m else g["title"]


def card_works(c, lang="en"):
    out = []
    for name, icon in zip(c.get("works") or [], c.get("work_icons") or []):
        if icon.strip("|"):
            g = games.get(name)
            title = name if not g else ja_title(g) if lang == "ja" else g["title"]
            if not g and re.search(r"[\u4e00-\u9fff]", name):
                UNNAMED.add(name)
                continue
            out.append({"title": title, "icons": [i for i in icon.split("|") if i]})
    return out


def english():
    rows = []
    for vol, stem in ((3, "vol3-designers"), (2, "vol2-sugimori-omura"), (1, "vol1-sugimori")):
        c = by_url[f"/访谈翻译/开发者访谈/scan-pokemon-30th-artbook-{stem}/"]
        txt = (ROOT.parent / f"english-track/design/english-track-2026-12-19/vol{vol}.txt").read_text(encoding="utf-8")
        title = re.search(r"@title\n(.+)", txt).group(1).strip()
        rows.append(dict(c=c, title=title, pub=f"Pokémon Visual Art Book, BOOK {vol}", url=c["url"] + "?lang=en", text="AI translation", lang="ai"))
    for c in cat:
        if c.get("lang") != "en":
            continue
        people = [p.split(" · ")[-1] for p in c.get("people_labels") or []]
        title = c.get("original_title") or f"{pub(c)}: {', '.join(people[:2])}"
        rows.append(dict(c=c, title=html.unescape(re.sub(r"<[^>]+>", "", title)), pub=pub(c), url=c["url"], text="English original", lang="en"))
    out = []
    clean = {unquote(d["zh_url"]): d["source_name"] for d in map(front, glob.glob(str(ROOT / "_ja/*.md")))}
    for r in rows:
        r["pub"] = en_outlet(clean.get(unquote(r["c"]["url"])) or r["pub"])
        if len(r["pub"]) > 44:  # a page title standing in the publication field
            WRONG_PUB.append(r["pub"])
            r["pub"] = ""
            r["pub_unknown"] = True
        r["people"] = [p.split(" · ")[-1] for p in r["c"].get("people_labels") or []]
        if not (r["pub"] or r.get("pub_unknown")) or CJK.search(r["title"]) or "PokeBeach" in r["c"].get("publication", ""):
            print("  left out of the English sample (a Japanese piece we hold in English, or no English name):", r["c"]["title"])
            continue
        out.append(r)
    return out


def japanese():
    rows = []
    for p in sorted(glob.glob(str(ROOT / "_ja/*.md"))):
        d = front(p)
        c = by_url.get(unquote(d["zh_url"]))
        if not c:
            print("no card for", p)
            continue
        rows.append(dict(c=c, title=d.get("display_title") or d["title"], pub=d["source_name"], url=d["permalink"], text="AI翻訳", lang=d["original_lang_name"], people=d.get("people_ja") or []))
    return rows


def feed(rows):
    """Newest first, but no outlet twice in a row while another is waiting."""
    left = sorted(rows, key=lambda r: (r["text"] == "AI translation", r["c"]["date"]), reverse=True)
    out = []
    while left:
        i = next((i for i, r in enumerate(left) if not out or r["pub"] != out[-1]["pub"] or r["text"] == "AI translation"), 0)
        out.append(left.pop(i))
    return out


T = {
    "en": dict(
        author={"站点作者": "Site author", "切换白天 / 黑夜": "Day / night", "邮箱": "Email"}, html="en", title="Poke Amice Docs", sub="Pokémon development research", home="/en/",
        nav=[("Interviews", "/en/interviews/"), ("People", "/en/people/"), ("Credits", "/en/credits/"), ("Sources", "/en/archive/")],
        tabs=[("Overview", None), ("Interviews", "n"), ("People", inv["people"]), ("Credits", inv["credits_games"]), ("Sources", None)],
        ph="Search people, games, magazines…", go="Search",
        count="",
        prof="Developers", prof_who=[("Junichi Masuda", "masuda-junichi"), ("Shigeru Ohmori", "ohmori-shigeru"), ("Ken Sugimori", "sugimori-ken")],
        note="Corrections and sources welcome", filt="Filter", src="Outlet", all_src="All outlets", sort="Sort",
        sorts=["Recommended", "Newest first", "Oldest first", "Title"], shuffle="Shuffle", clear="Clear",
        links=[("Full search", "/search/"), ("People", "/en/people/"), ("Connections", "/resource-graph/")],
        f_text="Text", f_year="Year", f_people="People", f_works="Games", more="Show more", status="{n} of {t}",
        side="Index", hide="Hide sidebar", mark="", kind="Interview",
        idx=[("fa-user", "People", f"{inv['people']}", "/en/people/"), ("fa-cube", "Games", f"{inv['works']}", "/works/"), ("fa-clock", "Timeline", "1996–2026", "/timeline/"),
             ("fa-project-diagram", "Connections", "who made what", "/resource-graph/"), ("fa-archive", "Director blog", "Junichi Masuda", "/gamefreak-director/"),
             ("fa-pencil-alt", "Art blog", "Ken Sugimori", "/gamefreak-art/"), ("fa-users", "Staff blog", "209 posts", "/gamefreak-staff/")],
    ),
    "ja": dict(
        author={"站点作者": "運営者", "切换白天 / 黑夜": "昼 / 夜", "邮箱": "メール"}, html="ja", title="Poke Amice Docs", sub="ポケモン開発資料室", home="/ja/",
        nav=[("インタビュー", "/ja/#list"), ("人物", "/ja/#people"), ("ゲーム", "/ja/#games"), ("年表", "/ja/#nenpyo")],
        tabs=[("総覧", "n"), ("ゲーム別", None), ("人物別", None), ("年表", None), ("掲載元", None)],
        ph="題名・人物・ゲーム・媒体で探す", go="検索", count="",
        prof="開発者", prof_who=[("増田順一", "masuda-junichi"), ("大森滋", "ohmori-shigeru"), ("杉森建", "sugimori-ken")],
        note="誤訳・資料のご連絡はこちら", filt="絞り込み", src="掲載元", all_src="すべての媒体", sort="並べ替え",
        sorts=["おすすめ", "新しい順", "古い順", "題名"], shuffle="入れ替える", clear="解除",
        links=[("人物", "/people/"), ("年表", "/timeline/"), ("相関図", "/resource-graph/")],
        f_text="原文", f_year="年", f_people="人物", f_works="ゲーム", more="もっと見る", status="{t}本中 {n}本",
        side="索引", hide="サイドバーを隠す", mark="", kind="インタビュー",
        idx=[("fa-user", "人物", f"{inv['people']}人", "/people/"), ("fa-cube", "ゲーム", f"{inv['works']}作", "/works/"), ("fa-clock", "年表", "1996–2026", "/timeline/"),
             ("fa-project-diagram", "相関図", "人物 × ゲーム", "/resource-graph/"), ("fa-archive", "部長コラム", "増田順一", "/gamefreak-director/"),
             ("fa-pencil-alt", "美術ブログ", "杉森建", "/gamefreak-art/"), ("fa-users", "スタッフブログ", "209本", "/gamefreak-staff/")],
    ),
}
JA_TILES = {"Director's columns": ("ブログ", "部長コラム"), "Staff blog": ("ブログ", "スタッフブログ"), "Art blog": ("ブログ", "杉森建ブログ"), "Iwata Asks": ("公式", "社長が訊く"),
            "Magazine scans": ("スキャン", "雑誌スキャン"), "Nintendo DREAM": ("雑誌", "ニンドリ"), "Famitsu": ("雑誌", "ファミ通"), "Dengeki": ("雑誌", "電撃"),
            "Game Informer": ("雑誌", "Game Informer"), "CEDEC talks": ("講演", "CEDEC"), "Game Freak recruiting": ("採用", "ゲームフリーク採用")}


def tiles(lang):
    cfg = load(ROOT / "_data/english_discovery.yml")["tiles"]
    counts = {html.unescape(a).strip(): n for n, a in re.findall(r'class="en-tile__kind">[^<]*</span>\s*<b>(\d+)</b>\s*<strong>([^<]+)</strong>', en_live)}
    out = []
    for t in cfg:
        kind, label = (t["kind"], t["label"]) if lang == "en" else JA_TILES[t["label"]]
        n = counts.get(t["label"])
        label = {"Director's columns": "Director blog", "Game Freak recruiting": "GF recruiting"}.get(label, label)
        href = t.get("url") or "/search/?q=" + quote(t["q"])
        src = t.get("img_src") or f"/assets/img/topics/{t['img']}.jpg"
        out.append(f'<a class="front__tile" href="{esc(href)}"><img src="{src}" alt="" width="336" height="192" decoding="async"><span class="front__tile-kind">{kind}</span><strong>{esc(label)}</strong>{f"<b>{n}</b>" if n else ""}</a>')
    return "\n".join(out)


def card(r, t):
    c, size = r["c"], [int(n) for n in r["c"].get("size") or (1, 1)]
    cover = c.get("cover") or ""
    shape = "text" if not cover else "wide" if size[0] * 100 / size[1] > 140 else "tall"
    extra = f" search-result-card__cover--{c['cover_kind']}" if c.get("cover_kind") in ("tile", "portrait") else ""
    pic = f'<a class="search-result-card__cover{extra}" href="{esc(r["url"])}" tabindex="-1" aria-hidden="true"><img src="{esc(cover)}" alt="" width="{size[0]}" height="{size[1]}" loading="lazy" decoding="async"></a>' if cover else ""
    who = "".join(f'<a class="is-person{" has-avatar" if a else ""}" href="/people/{esc(s)}/">{f"<img src={chr(34)}{esc(a)}{chr(34)} alt={chr(34)}{chr(34)} loading={chr(34)}lazy{chr(34)}>" if a else ""}{esc(n)}</a>'
                  for n, a, s in [x for x in zip(r["people"], (c.get("avatars") or []) + [""] * 9, (c.get("slugs") or []) + [""] * 9) if t["html"] != "en" or not CJK.search(x[0])][:4])
    marks = "".join('<i class="is-mark" title="%s">%s</i>' % (esc(w["title"]), "".join(f'<img src="{esc(i)}" alt="" loading="lazy">' for i in w["icons"])) for w in card_works(c, t["html"])[:4])
    note = r["text"] if t["html"] == "en" else f'{r["lang"]}から'
    data = f'data-year="{c["year"]}" data-src="{esc(r["pub"])}" data-text="{esc(r["lang"])}" data-who="{esc("|".join(r["people"]))}" data-work="{esc("|".join(w["title"] for w in card_works(c, t["html"])))}"'
    return f'''<article {data} class="search-result-card search-result-card--interview is-type-interview search-result-card--compact search-result-card--{shape}">
{pic}<div class="search-result-card__body">
<div class="search-result-card__kicker"><span>{t["kind"]}</span>{f'<span>{esc(r["pub"])}</span>' if r["pub"] else ""}</div>
<h2><a href="{esc(r["url"])}">{esc(r["title"])}</a></h2>
{f'<div class="search-result-card__tags">{who}</div>' if who else ""}</div>
<div class="search-result-card__facts"><button type="button" class="pb-btn{" is-done" if r["text"] == "English original" else ""}" aria-hidden="true" tabindex="-1"></button><span>{c["date"]}</span><span><i>{note}</i></span>{f'<span class="search-result-card__works">{marks}</span>' if marks else ""}</div>
</article>'''


def facets(rows, t):
    years = Counter(r["c"]["year"] for r in rows)
    span = range(int(min(years)), int(max(years)) + 1)
    top = max(years.values())
    texts = Counter(r["lang"] for r in rows).most_common()
    name = lambda k: {"en": "English original", "ai": "AI translation"}.get(k, k)
    people, faces = Counter(), {}
    for r in rows:
        for n, a in zip(r["people"], (r["c"].get("avatars") or []) + [""] * 9):
            if t["html"] == "en" and CJK.search(n):
                continue
            people[n] += 1
            if a:
                faces.setdefault(n, a)
    ppl = [(n, k) for n, k in people.most_common() if n in faces][:14]
    wk, icons = Counter(), {}
    for r in rows:
        for w in card_works(r["c"], t["html"]):
            wk[w["title"]] += 1
            icons.setdefault(w["title"], w["icons"])
    short = lambda s: re.sub(r"^Pokémon:? (?=\S)", "", s) if not s.startswith(("Pokémon GO", "Pokémon HOME")) else s
    bars = "".join(f'<i style="height: {max(10, round(years[str(y)] * 100 / top))}%"></i>' for y in list(span)[-16:])
    img = lambda s, w=22: f'<img src="{esc(s)}" alt="" width="{w}" height="{w}" loading="lazy">'
    item = lambda key, pre, label, panel: f'''<details class="fbar__item" name="fbar"><summary>{pre}<span class="fbar__k">{label}</span><span class="fbar__v" data-val="{key}"></span></summary><div class="fbar__panel">{panel}</div></details>'''
    return '<div class="fbar">' + "".join([
        item("text", '<span class="fbar__pre fbar__pre--dots" aria-hidden="true"><i style="background:#2b6cb0"></i><i style="background:#b45309"></i><i style="background:#2f855a"></i></span>', t["f_text"],
             '<div class="dims__types">' + "".join(f'<button type="button" data-dim="text" data-value="{esc(k)}">{esc(name(k))} <b>{n}</b></button>' for k, n in texts) + "</div>"),
        item("year", f'<span class="fbar__pre fbar__pre--bars" aria-hidden="true">{bars}</span>', t["f_year"],
             '<div class="dims__years" role="group">' + "".join(f'<button type="button" data-dim="year" data-value="{y}" data-y="{y}" data-n="{years[str(y)]}" title="{y} · {years[str(y)]}"><i style="height: {round(years[str(y)] * 100 / top)}%"></i><span>{str(y)[2:]}</span></button>' for y in span) + "</div>"),
        item("who", f'<span class="fbar__pre fbar__pre--faces" aria-hidden="true">{"".join(img(faces[n]) for n, _ in ppl[:3])}</span>', t["f_people"],
             '<ul class="dims__people">' + "".join(f'<li><button type="button" data-dim="who" data-value="{esc(n)}">{img(faces[n], 30)}<span>{esc(n)}</span><b>{k}</b></button></li>' for n, k in ppl) + "</ul>"),
        item("work", f'<span class="fbar__pre fbar__pre--faces fbar__pre--icons" aria-hidden="true">{"".join(img(icons[n][0]) for n, _ in wk.most_common(3))}</span>', t["f_works"],
             '<ul class="dims__works">' + "".join(f'<li><button type="button" data-dim="work" data-value="{esc(n)}">{img(icons[n][0], 28)}<span>{esc(short(n))}</span>{img(icons[n][1], 28) if len(icons[n]) > 1 else ""}<b>{k}</b></button></li>' for n, k in wk.most_common(18)) + "</ul>"),
    ]) + f'<button type="button" class="fbar__shuffle" data-shuffle>↻ {t["shuffle"]}</button></div>' + (
        # the phone's rows of chips (the Chinese page shows these instead of the panels)
        '<div class="front__dims">'
        + '<div class="front__dims-row front__dims-row--types">' + "".join(f'<button type="button" data-dim="text" data-value="{esc(k)}">{esc(name(k))} <b>{n}</b></button>' for k, n in texts) + "</div>"
        + '<div class="front__dims-row front__dims-row--years">' + "".join(f'<button type="button" data-dim="year" data-value="{y}">{y}<b>{years[str(y)]}</b></button>' for y in reversed(span) if years[str(y)]) + "</div>"
        + '<div class="front__dims-row front__dims-row--people">' + "".join(f'<button type="button" data-dim="who" data-value="{esc(n)}">{img(faces[n])}{esc(n)}<b>{k}</b></button>' for n, k in ppl) + "</div>"
        + '<div class="front__dims-row front__dims-row--works">' + "".join(f'<button type="button" data-dim="work" data-value="{esc(n)}">{img(icons[n][0])}{esc(short(n))}<b>{k}</b></button>' for n, k in wk.most_common(18)) + "</div></div>")


def doors(lang, rows):
    icon = lambda n: works[n]["icon"]
    stick = "".join(f'<img src="{icon(n)}" alt="" loading="lazy">' for n in ("宝可梦 红·绿", "宝可梦 X·Y", "宝可梦 剑·盾", "宝可梦 太阳·月亮"))
    outlets = [o for o, _ in Counter(r["pub"] for r in rows if r["lang"] != "ai").most_common(4)]
    n = sum(r["lang"] != "ai" for r in rows)
    if lang == "en":
        a = (rows[0]["c"]["cover"], "fa-language", "New · AI translation", "Pokémon Visual Art Book", "Ken Sugimori, Yusuke Ohmura and five younger designers on thirty years of Pokémon design", rows[0]["title"], rows[0]["url"])
        b = ("fa-newspaper", "English originals", f"{n} interviews as first printed", ", ".join(outlets), f"1999–{max(r['c']['year'] for r in rows if r['lang'] == 'en')}", "/en/interviews/")
    else:
        r = rows[0]
        a = (r["c"]["cover"], "fa-language", "新着 · AI翻訳", r["title"], f"{r['pub']} · {r['lang']}", "、".join(r["people"]), r["url"])
        b = ("fa-newspaper", "海外メディア", f"{len({x['pub'] for x in rows})}媒体、{len({x['lang'] for x in rows})}言語", "、".join(outlets), f"{min(x['c']['year'] for x in rows)}–{max(x['c']['year'] for x in rows)}", "/ja/#list")
    return f'''<section class="nb">
<a class="nb-card nb-card--long" href="{esc(a[6])}"><img src="{esc(a[0])}" alt="" width="336" height="192" decoding="async"><span class="nb-card__text"><span class="nb-kicker"><i class="fas {a[1]}" aria-hidden="true"></i>{esc(a[2])}</span><strong>{esc(a[3])}</strong><em>{esc(a[4])}</em><small>{esc(a[5])}</small></span></a>
<a class="nb-card nb-card--frag" href="{b[5]}"><span class="nb-stickers" aria-hidden="true">{stick}</span><span class="nb-card__text"><span class="nb-kicker"><i class="fas {b[0]}" aria-hidden="true"></i>{esc(b[1])}</span><strong>{esc(b[2])}</strong><em>{esc(b[3])}</em><small>{esc(b[4])}</small></span></a>
</section>'''


def page(lang, rows):
    t = T[lang]
    rows = feed(rows)
    if lang == "ja":
        t["count"] = f"<b>{len(rows)}</b>本 · <b>{len({r['pub'] for r in rows})}</b>媒体 · {min(r['c']['year'] for r in rows)}–{max(r['c']['year'] for r in rows)}"
    else:
        t["count"] = f"<b>{len(rows)}</b> interviews in English · <b>{len({r['pub'] for r in rows if r['pub']})}</b> outlets · {min(r['c']['year'] for r in rows)}–{max(r['c']['year'] for r in rows)}"
    links = re.findall(r'<link[^>]+(?:rel="stylesheet")[^>]*>', home)
    inline = re.search(r"<style>\.person-romanized.*?</style>", home, re.S).group(0)
    font = re.search(r"<style>\s*@font-face.*?</style>", ja_live, re.S).group(0) if lang == "ja" else ""
    sw = "".join(f'<a href="{u}" lang="{l}"{" aria-current=page" if l == t["html"] else ""}>{n}</a>' for n, u, l in (("中", "/", "zh-CN"), ("EN", "/en/", "en"), ("日", "/ja/", "ja")))
    num = lambda k: f"<strong>{len(rows) if k == 'n' else k}</strong>" if k else ""
    tabs = "".join(f'<a href="#" class="home-nav-link{" active" if i == 0 else ""}"><span>{n}</span>{num(k)}</a>' for i, (n, k) in enumerate(t["tabs"]))
    outlets = Counter(r["pub"] for r in rows if r["pub"]).most_common()
    author = re.search(r'<section class="front__author".*?</section>', home, re.S).group(0)
    author = re.sub(r'<p class="front__author-group".*?</p>\s*', "", author, flags=re.S).replace("欢迎交流，加入开发群", t["note"])
    author = re.sub(r'<a href="https://weibo\.com.*?</a>', '<a href="https://github.com/Asimov2144" aria-label="GitHub"><i class="fab fa-github" aria-hidden="true"></i></a>', author)
    for zh, word in t["author"].items():
        author = author.replace(zh, word)
    return f'''<!doctype html>
<html lang="{t["html"]}"><head><meta charset="utf-8"><base href="{ORIGIN}/"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Sample · {t["title"]} ({lang})</title>
{"".join(dict.fromkeys(links))}{font}{inline}
<style>{(HERE / "lang-home.css").read_text(encoding="utf-8")}</style>
</head><body class="layout--home theme-bg-white">
<div class="masthead"><div class="masthead__inner-wrap"><div class="masthead__menu"><nav id="site-nav" class="greedy-nav">
<a class="site-logo" href="{t["home"]}"><img src="/assets/avator/rental_logo-128.png" alt=""></a>
<a class="site-title" href="{t["home"]}">{t["title"]}<span class="site-subtitle">{t["sub"]}</span></a>
<ul class="visible-links">{"".join(f'<li class="masthead__menu-item"><a href="{u}">{n}</a></li>' for n, u in t["nav"])}</ul>
<span class="lang-sw">{sw}</span>
<button class="search__toggle" type="button"><i class="fas fa-search" aria-hidden="true"></i></button>
<button class="greedy-nav__toggle" type="button" aria-expanded="false"><div class="navicon"></div></button>
<ul class="hidden-links hidden">{"".join(f'<li class="masthead__menu-item"><a href="{u}">{n}</a></li>' for n, u in t["nav"])}</ul>
</nav></div></div></div>
<div class="initial-content"><div id="main" role="main"><div class="archive"><h1 id="page-title" class="page__title"></h1>
<div class="home-dashboard"><main class="home-feed" id="main-content">
<nav class="home-section-switcher">{tabs}</nav>
<section class="home-section home-overview is-active" id="overview"><section class="front">
<form class="front__bar" role="search" onsubmit="return false"><i class="fas fa-search" aria-hidden="true"></i><input type="search" id="q" placeholder="{t["ph"]}" autocomplete="off"><button type="submit">{t["go"]}</button><span class="front__count">{t["count"]}</span></form>
<nav class="front__topics">{tiles(lang)}</nav>
{doors(lang, rows)}
<section class="home-featured-people"><strong>{t["prof"]}</strong> {" ".join(f'<a href="/people/{s}/">{n}</a>' for n, s in t["prof_who"])}</section>
<div class="front__grid search-lab search-lab--split"><aside class="front__rail search-lab__rail">{author}
<details class="front__rail-fold" open><summary>{t["filt"]}<span id="st" class="front__status"></span></summary>
<section class="search-lab__filters"><label><span>{t["src"]}</span><select id="src"><option value="">{t["all_src"]}</option>{"".join(f'<option value="{esc(o)}">{esc(o)} · {n}</option>' for o, n in outlets)}</select></label>
<label><span>{t["sort"]}</span><select id="sort">{"".join(f'<option value="{i}">{s}</option>' for i, s in enumerate(t["sorts"]))}</select></label></section>
<section class="search-lab__tools"><button type="button" data-shuffle>{t["shuffle"]}</button><button type="button" data-clear>{t["clear"]}</button>{"".join(f'<a href="{u}">{n}</a>' for n, u in t["links"])}</section></details></aside>
<div class="front__main search-lab__main">{facets(rows, t)}
<div class="search-lab__results front__results" id="list">{"".join(card(r, t) for r in rows)}</div>
<div class="search-lab__more"><button type="button" id="more">{t["more"]}</button></div></div></div>
</section></section></main>
<aside class="home-sidebar"><button class="sidebar-toggle" type="button"><span class="sidebar-toggle-icon" aria-hidden="true">›</span><span class="sidebar-toggle-text">{t["hide"]}</span></button>
<div class="home-sidebar-panels"><div class="sidebar-context active"><section class="sidebar-panel"><h2>{t["side"]}</h2><div class="sidebar-reader-grid">{"".join(f'<a href="{u}"><i class="fas {i}" aria-hidden="true"></i><strong>{n}</strong><span>{s}</span></a>' for i, n, s, u in t["idx"])}</div></section></div></div></aside>
</div></div></div></div>
<script>window.LH={json.dumps({"status": t["status"]}, ensure_ascii=False)}</script><script>{(HERE / "lang-home.js").read_text(encoding="utf-8")}</script>
</body></html>'''


for lang, rows in (("en", english()), ("ja", japanese())):
    (HERE / f"{lang}.html").write_text(page(lang, rows), encoding="utf-8", newline="\n")
    print(lang, len(rows), "cards", len({r["pub"] for r in rows}), "outlets")
print("no name:", sorted(UNNAMED))
print("page titles in the publication field:", WRONG_PUB)

#!/usr/bin/env python3
"""What a built site must contain before the push — the navigation layer and the article index.

    python tools/check-build.py <site dir>          # e.g. a git-archive export's _site

Prints one line per check and exits non-zero if any failed. Meant to run against a build
made from the git index, not from the working tree (see the memory note
verify-against-git-index-not-disk): a local build being green says nothing about what a
push would deploy.

This replaces a scratchpad script whose checks were lost when the scratchpad was cleared;
it lives in the repo now so the net survives. It covers what the navigation and the lore
work added - the trail on every kind of page, the tooltip data, the 「本篇提到」 column -
plus the two things that break silently: a crumb pointing at a page that was never built,
and a paragraph anchor that does not exist on the page it claims.
"""
from __future__ import annotations

import io
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path

from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ok = True


def check(cond, msg: str) -> None:
    global ok
    print(("  ok  " if cond else "  !!  ") + msg)
    ok = ok and bool(cond)


def read(path: Path) -> BeautifulSoup | None:
    return BeautifulSoup(io.open(path, encoding="utf-8", errors="replace").read(), "html.parser") if path.exists() else None


def find_page(site: Path, tail: str) -> Path | None:
    """一篇文章的产物：URL 里带分类路径，按目录名找"""
    hits = [p for p in site.glob("**/index.html") if p.parent.name == tail]
    return hits[0] if hits else None


def exists(site: Path, href: str) -> bool:
    if not href or href.startswith(("http://", "https://", "#", "mailto:")):
        return True
    path = urllib.parse.unquote(href.split("#")[0].split("?")[0])
    if path.startswith("/search/"):
        path = "/search/"
    full = site / path.lstrip("/")
    return full.exists() or (site / (path.strip("/") + "/index.html")).exists()


def trail(page: BeautifulSoup) -> list:
    nav = page.select_one("nav.crumbs") if page else None
    return [(li.get_text(" ", strip=True), (li.find("a") or {}).get("href")) for li in nav.select("li")] if nav else []


def check_person_pages(site: Path) -> None:
    """A person's page: the blogs are one source each and listed apart, and a long page gets a jump line that lands."""
    big = read(site / "people" / "masuda-junichi" / "index.html")
    if not big:
        check(False, "person: Masuda's page is built")
        return
    stats = {d.select_one("dt").get_text(strip=True): d.select_one("dd").get_text(strip=True) for d in big.select(".person__stats > div")}
    docs = big.select("#person-docs tbody tr")
    blogs = big.select("#person-blogs .person__stream-list li")
    check(int(stats["收录"]) == len(docs) + len(blogs) and len(docs) > 0 and len(blogs) > 0,
          f"person: {stats['收录']} entries = {len(docs)} documents + {len(blogs)} blog posts, listed apart")
    series = [li.select_one("span").get_text(strip=True) for li in big.select(".person__sources .person__src:first-of-type li")]
    check("部长专栏" in series and "增田顺一 LINE 博客" in series and int(stats["来源"]) < len(docs),
          f"person: the blogs count as one source each ({series}), {stats['来源']} sources in all")
    lines = big.select(".person__sources li")
    counted = sum(int(b.get_text()) for b in big.select(".person__src-kind b"))
    check(len(lines) <= 30 and counted <= int(stats["收录"]), f"person: the sources card is {len(lines)} lines, its groups add up to {counted}")
    check(all(big.select_one(a.get("href")) is not None for a in big.select(".person__sources a[href^='#']")),
          "person: each blog in the sources card opens its list")
    jumps = big.select("[data-person-jump] a")
    check(len(jumps) >= 3 and all(big.select_one(a.get("href")) is not None for a in jumps),
          f"person: the jump line on a long page lands ({[a.get('href') for a in jumps]})")
    games = [a.get("href") for a in big.select(".person__credits-table tbody td:first-child a")]
    credited = int(re.match(r"\d+", stats["署名"]).group())
    check(len(games) == credited and len(set(games)) == credited,
          f"person: the credits table is one row a game ({len(games)} rows, {credited} games)")
    roles = big.select(".person__credit-line")
    check(len(roles) > len(games) and big.select_one(".person__credits-sep") is not None,
          f"person: {len(roles)} roles stay on those rows, and the spin-offs are marked")
    tiny = read(site / "people" / "lu-lai-dao-ying-jie" / "index.html")
    check(tiny is not None and tiny.select_one("[data-person-jump]") is None and len(tiny.select("#person-docs tbody tr")) > 0
          and tiny.select_one("#person-blogs") is None, "person: a short page has no jump line and no blog section")



def check_found_print_sources(site: Path) -> None:
    """External scans stay distinct from hosted page images and existing transcripts."""
    wanted = read(site / "wanted" / "index.html")
    check(wanted is not None, "wanted: source registry is built")
    if wanted is None:
        return
    cases = {
        "np-265": ("interview-nintendo-power-bw-masuda-sugimori", "18–20", "https://reetroz.com/issue/nintendo-power-265?p=20"),
        "np-240": ("interview-nintendo-power-masuda-gens-1-4", "42–44", "https://reetroz.com/issue/nintendo-power-240?p=44"),
        "famimaga64-28": ("scan-famimaga64-1998-01-tajiri-yuuki-interview", "70", "https://archive.org/details/famimaga-64-issue-28-january-1998-600dpi-ozidual/page/n69/mode/1up"),
    }
    for key, (slug, pages, url) in cases.items():
        cards = wanted.select(f"article#{key}")
        check(len(cards) == 1, f"wanted: {key} has one stable source anchor")
        if not cards:
            continue
        card = cards[0]
        text = card.get_text(" ", strip=True)
        check("wst-found" in card.get("class", []) and "wst-scan" not in card.get("class", [])
              and pages in text and "来源说明" in text,
              f"wanted: {key} is external found, with printed pages and attribution")
        check(any(a.get("href") == url for a in card.select("a"))
              and card.select_one(".wanted-card__act") is None,
              f"wanted: {key} links to the original reader and does not solicit another scan")
        check(wanted.select_one(f"#board #{key}") is None
              and any(a.get("href") == f"#{key}" for a in wanted.select("#chain a")),
              f"wanted: {key} moved off the wanted board but remains reachable in the chain")
        # Japanese editions use the same tail; check the original Chinese route explicitly.
        article_paths = [p for p in site.glob("**/index.html")
                         if p.parent.name == slug and p.relative_to(site).parts[0] != "ja"]
        check(len(article_paths) == 1, f"article: {key} has one primary-language page")
        article = read(article_paths[0]) if article_paths else None
        notes = article.select(".ed-cover aside.ed-wanted-note") if article else []
        matching = [n for n in notes if any(a.get("href") == url for a in n.select("a"))]
        note_text = matching[0].get_text() if matching else ""
        expected_status = "已据外部原刊扫描逐字转写并人工精校译文" if slug.startswith("scan-") else "尚未按原刊逐段校对"
        check(len(matching) == 1 and expected_status in note_text
              and "原页未在本站托管" in note_text,
              f"article: {key} visibly separates the scan from its existing text")
        check(not any("原刊征集" in n.get_text() for n in notes),
              f"article: {key} no longer claims the original pages are missing")
    for key in ("famimaga64-26", "64dream-41", "accion-220", "ndream-235"):
        check(wanted.select_one(f'#found [id="{key}"]') is None,
              f"wanted: {key} is not silently given this batch's verification status")


def check_interview_source_records(site: Path) -> None:
    """A source guide is discoverable without being presented as a full translation."""
    cases = {
        "source-inside-jupiter-pokemon-pinball": ("2011-10-29", "https://www.inside-games.jp/article/2011/10/29/52426.html", ["中山誠"]),
        "source-dengeki-pokemon-comaster-ai": ("2016-04-29", "https://dengekionline.com/elem/000/001/264/1264105/", ["三浦昌幸", "大山功一", "伊藤久史", "鈴木直樹"]),
        "source-bunshun-new-pokemon-snap-suzaki": ("2021-05-05", "https://bunshun.jp/articles/-/45108", ["須崎春樹", "河村鳴紘"]),
        "source-wonderfy-pokemon-friends-roundtable": ("2025-09-17", "https://blog.wonderfy.inc/wf20250917/", ["押野洋介", "川島慶", "中室牧子"]),
    }
    category = read(site / "categories" / "访谈资料" / "index.html")
    check(category is not None, "source records: category is built")
    index_path = site / "assets" / "data" / "app" / "index.json"
    exported = json.loads(index_path.read_text(encoding="utf-8")).get("items", []) if index_path.exists() else []
    for slug, (date, url, people) in cases.items():
        path = site / "访谈资料" / "来源登记" / slug / "index.html"
        article = read(path)
        check(article is not None, f"source record: {slug} is built")
        if article is None:
            continue
        body = article.select_one(".page__content-body")
        note = article.select_one(".source-record-note")
        check(note is not None and "不是全文翻译" in note.get_text(),
              f"source record: {slug} declares its limited scope")
        card = article.select_one(".resource-card")
        check(card is not None and any(a.get("href") == url for a in card.select("a"))
              and "访谈翻译" not in card.get_text(),
              f"source record: {slug} has a primary source and no full-translation label")
        check(body is not None and all(person in body.get_text() for person in people)
              and any(t.get("datetime", "").startswith(date) for t in article.select("time")),
              f"source record: {slug} preserves publication date and participant attribution")
        check(body is not None and body.select_one("img") is None
              and article.select_one(".parallel-text__block") is None,
              f"source record: {slug} does not republish images or invent a parallel transcript")
        check(category is not None and any(slug in a.get("href", "") for a in category.select("a")),
              f"source record: {slug} is linked from its category")
        rows = [row for row in exported if row.get("id") == slug]
        check(len(rows) == 1 and rows[0].get("kind") == "article" and rows[0].get("source_record") is True,
              f"source record: {slug} is exported once as an article, not a translation")
        post_path = index_path.parent / "posts" / f"{slug}.json"
        post = json.loads(post_path.read_text(encoding="utf-8")) if post_path.exists() else {}
        markdown = (post.get("body") or {}).get("markdown_zh", "")
        check("不是全文翻译" in markdown and "{%" not in markdown
              and (post.get("source") or {}).get("url") == url,
              f"source record: {slug} keeps attribution and usable links in the App export")
        if slug == "source-bunshun-new-pokemon-snap-suzaki":
            links = {a.get("href") for a in body.select("a")} if body else set()
            check({url, *(f"{url}?page={n}" for n in range(2, 5))} <= links,
                  "source record: New Snap retains all four original pages")
        if slug == "source-wonderfy-pokemon-friends-roundtable":
            text = body.get_text() if body else ""
            check("Think!Think!" in text and "不是 Pokémon Friends" in text and "不另计一篇" in text,
                  "source record: Friends separates study evidence and duplicate reposts")
    # The App's legacy per-person/work interview_count must not grow for source-only records.
    for filename, refs_key, id_key in (("people.json", "people", "slug"), ("works.json", "works", "name")):
        path = index_path.parent / filename
        entities = json.loads(path.read_text(encoding="utf-8")).get("items", []) if path.exists() else []
        affected = {ref.get(id_key) for row in exported if row.get("id") in cases
                    for ref in row.get(refs_key, []) if ref.get(id_key)}
        counts = {row.get(id_key): row.get("interview_count") for row in entities}
        # Unresolved references (for example a new work with no registry entry) have no counter.
        for identity in affected & counts.keys():
            expected = sum(ref.get(id_key) == identity for row in exported if not row.get("source_record")
                           for ref in row.get(refs_key, []))
            check(counts.get(identity) == expected,
                  f"source record: {refs_key}/{identity} count excludes source-only records")


def main() -> int:
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    if not (site / "index.html").exists():
        print(f"no build at {site}")
        return 2

    # ---- the trail ------------------------------------------------------
    home = read(site / "index.html")
    check(home.select_one("nav.crumbs") is None, "crumbs: none on the home page")

    pages = {
        "interview": find_page(site, "interview-wedge-ishihara-pokemon-disney"),
        "scan": find_page(site, "scan-ndream-2011-01-bw-design-secrets"),
        "blog": site / "gamefreak-director" / "entry-001" / "index.html",
        "person": site / "people" / "ishihara-tsunekazu" / "index.html",
        "credits": site / "credits" / "red-green" / "index.html",
        "category": site / "categories" / "访谈翻译" / "index.html",
        "timeline": site / "timeline" / "2013" / "index.html",
        "library": site / "keys" / "index.html",
        "search": site / "search" / "index.html",
    }
    for name, path in pages.items():
        page = read(path) if path else None
        rows = trail(page)
        dead = [h for _, h in rows if h and not exists(site, h)]
        check(page is not None and len(rows) >= 2 and rows[0][0] == "首页" and not dead,
              f"crumbs: {name} -> {[n for n, _ in rows]} dead={dead}")

    article = read(pages["interview"])
    ld = [s for s in article.select('script[type="application/ld+json"]') if "BreadcrumbList" in s.get_text()]
    positions = [x["position"] for x in json.loads(ld[0].get_text())["itemListElement"]] if ld else []
    check(positions == list(range(1, len(positions) + 1)) and len(positions) >= 3,
          f"crumbs: BreadcrumbList numbered 1..{len(positions)}")

    # ---- the tooltips ---------------------------------------------------
    tips_path = site / "assets" / "js" / "tips.json"
    tips = json.load(io.open(tips_path, encoding="utf-8")) if tips_path.exists() else {}
    check(len(tips.get("people", {})) >= 700 and len(tips.get("works", {})) >= 90,
          f"tips: {len(tips.get('people', {}))} people, {len(tips.get('works', {}))} works in tips.json")
    check(all("[" not in v.get("s", "") for v in tips.get("people", {}).values()),
          "tips: no citation marks left in the summaries")
    check((site / "assets" / "js" / "tip.js").exists()
          and all("assets/js/tip.js" in io.open(p, encoding="utf-8", errors="replace").read()
                  for p in (site / "index.html", pages["person"], pages["interview"])),
          "tips: tip.js loaded on the home page, a person page and an article")
    check(len(article.select("[data-tip]")) >= 6, f"tips: the reader carries {len(article.select('[data-tip]'))} hints")

    # ---- 本篇提到 --------------------------------------------------------
    #  这一栏铺在上千页上，抽查三篇看不出问题：整站扫一遍，看关系连的页面在不在、
    #  观察指的那一段在不在（小标题的 id 是 section-N，图片没有 id，钉错了就是个跳不到的锚点）
    lore_pages = 0
    dead_links: list = []
    bad_anchors: list = []
    facet_rows = 0
    lore_re = re.compile(r'<section class="lore".*?</section>', re.S)
    href_re = re.compile(r'href="(/[^"#?]*)"')
    anchor_re = re.compile(r'href="#segment-(\d+)"')
    for path in site.glob("**/index.html"):
        text = io.open(path, encoding="utf-8", errors="replace").read()
        found = lore_re.search(text)
        if not found:
            continue
        lore_pages += 1
        column = found.group(0)
        facet_rows += column.count('class="lore__row"')
        here = os.path.basename(os.path.dirname(path))
        for href in href_re.findall(column):
            if not exists(site, href):
                dead_links.append(here + " -> " + urllib.parse.unquote(href))
        for n in anchor_re.findall(column):
            if f'id="segment-{n}"' not in text:
                bad_anchors.append(f"{here} §{n}")
    check(lore_pages > 0, f"lore: the column is on {lore_pages} pages, {facet_rows} facet rows")
    check(not dead_links, f"lore: {len(dead_links)} links point at a page that was not built {dead_links[:3]}")
    check(not bad_anchors, f"lore: {len(bad_anchors)} observations point at a paragraph the page does not have {bad_anchors[:3]}")

    css = io.open(next(iter(site.glob("assets/css/main.css"))), encoding="utf-8", errors="replace").read()
    check(".crumbs__list" in css and ".tip__card" in css and ".lore__facets" in css,
          "the stylesheet carries the trail, the tip and the column")

    # ---- GF 员工博客：早期版本补回的署名 / 分类 / 修正（tools/gamefreak_staff_history.py）----
    staff_pages = sorted(site.glob("gamefreak-staff/entry-*/index.html"))
    bylines = avatars = mojibake = 0
    missing_avatar = []
    for path in staff_pages:
        page = read(path)
        by = page.select_one(".gf-legacy-byline")
        if by:
            bylines += 1
            for img in by.select("img"):
                avatars += 1
                if not exists(site, img.get("src") or ""):
                    missing_avatar.append(img.get("src"))
        body = page.select_one(".gf-legacy-post__body")
        if body and re.search(r"縲|竏|鰀|怩|怐|怺", body.get_text()):
            mojibake += 1
    check(len(staff_pages) >= 209, f"staff blog: {len(staff_pages)} entries built")
    check(bylines >= 190, f"staff blog: {bylines} entries carry the restored byline ({avatars} avatars)")
    check(not missing_avatar, f"staff blog: every avatar resolves ({missing_avatar[:3]})")
    check(mojibake == 0, f"staff blog: no 2013 mojibake left in the entries ({mojibake} pages)")
    staff_home = read(site / "gamefreak-staff" / "index.html")
    writers = staff_home.select(".gf-legacy-writers li") if staff_home else []
    headers = staff_home.select(".gf-legacy-early img") if staff_home else []
    check(len(writers) >= 50 and len(headers) == 3,
          f"staff blog: the writer list ({len(writers)}) and the three early headers ({len(headers)}) are on the front page")
    check(all(exists(site, img.get("src") or "") for img in headers), "staff blog: the early headers resolve")

    # ---- the timeline ---------------------------------------------------
    tl_index = read(site / "timeline" / "index.html")
    #  overview (desk calendar, 2026-10): a today sheet, era tabs, one sheet per year whose number
    #  links to its year page with that year's latest three documents, and behind them one layer of
    #  cover-legend silhouettes per generation (_data/timeline_covers.yml)
    cols = tl_index.select("a.tlc-sheet__year") if tl_index else []
    check(len(cols) >= 25, f"timeline: the overview lists {len(cols)} years")
    check(all(exists(site, a.get("href") or "") for a in cols), "timeline: every year links to a built year page")
    picks = tl_index.select(".tlc-entries .tl-entry__title a") if tl_index else []
    check(len(picks) >= 40 and all(exists(site, a.get("href") or "") for a in picks),
          f"timeline: {len(picks)} picks, every one resolves")
    check(len(tl_index.select("section.tlc-era")) >= 5 if tl_index else False, "timeline: the eras are there")
    check(len(tl_index.select("[data-tlc-tab]")) == len(tl_index.select("section.tlc-era")) if tl_index else False,
          "timeline: one era tab per era")
    gens = tl_index.select("[data-tlc-gen]") if tl_index else []
    legends = [re.search(r"url\('([^']+)'\)", i.get("style") or "") for i in tl_index.select(".tlc-legend, .tlc-sheet__legend")] if tl_index else []
    check(len(gens) >= 9 and legends and all(m and exists(site, m.group(1)) for m in legends),
          f"timeline: {len(gens)} generation layers, {len(legends)} silhouettes, every picture built")
    #  a year page (_includes/timeline-year.html) is one sheet of the same calendar: its cover legends
    #  behind it, twelve month tabs, every document, the blogs folded, Celebi to the other years
    y2010 = read(site / "timeline" / "2010" / "index.html")
    if y2010:
        check(len(y2010.select(".tl-item")) >= 40 and len(y2010.select("details.tl-stream")) >= 1,
              f"timeline: 2010 has {len(y2010.select('.tl-item'))} cards and {len(y2010.select('details.tl-stream'))} folded blogs")
        check([t for t, _ in trail(y2010)][:2] == ["首页", "时间线"], f"timeline: the year sits under 时间线 {trail(y2010)[:3]}")
        steps = y2010.select(".tl-year-steps a, .tlc-works a, a.tlc-passer, .tlc-yfoot a, .tlc-jump__years a")
        check(len(steps) >= 10 and all(exists(site, a.get("href") or "") for a in steps),
              f"timeline: the neighbouring years, the games, the people of 2010 and Celebi's years resolve ({len(steps)} links)")
        y_legends = [re.search(r"url\('([^']+)'\)", i.get("style") or "") for i in y2010.select(".tlc-legend, .tlc-sheet__legend")]
        tabs = y2010.select(".tlc-months > [data-month]")
        linked = [a for a in tabs if a.name == "a"]
        check(len(y_legends) >= 2 and all(m and exists(site, m.group(1)) for m in y_legends)
              and len(tabs) == 12 and linked and all(y2010.select_one(a.get("href")) for a in linked),
              f"timeline: 2010 stands on {len(y_legends)} silhouettes, {len(tabs)} month tabs, {len(linked)} linked to their month")
    else:
        check(False, "timeline: 2010 is built")

    check_person_pages(site)

    # ---- the two cross-cutting hubs (tools/build-hubs.py) ---------------------
    # 媒体专访 (/media/): the Japanese and the foreign press, a board per named outlet; /overseas/ redirects into it
    md = read(site / "media" / "index.html")
    if md:
        cards = md.select("a.tl-pick[data-hub-item]")
        check(len(cards) >= 150 and all(exists(site, a.get("href") or "") for a in cards),
              f"media: {len(cards)} interviews, every one resolves")
        boards = md.select("section.hub-board")
        check(len(boards) >= 12 and md.select_one("#japan") is not None and md.select_one("#overseas") is not None,
              f"media: {len(boards)} boards on the 日本 and 海外 sides")
        check(all(md.select_one("#" + (a.get("href") or "#")[1:]) is not None for a in md.select(".media-bar a")),
              "media: every jump in the bar lands on a board")
        check([t for t, _ in trail(md)][:2] == ["首页", "媒体专访"], f"media: the crumbs are 首页 › 媒体专访 {trail(md)[:3]}")
    else:
        check(False, "media: the page is built")
    ov = (site / "overseas" / "index.html")
    check(ov.exists() and "/media/" in ov.read_text(encoding="utf-8"), "overseas: the old address redirects to /media/")
    gm = read(site / "games" / "index.html")
    if gm:
        games = gm.select("article.hub-game")
        picks = gm.select(".hub-game__picks a")
        check(len(games) >= 35 and len(gm.select("section.tl-era")) >= 10, f"games: {len(games)} games in {len(gm.select('section.tl-era'))} groups")
        check(len(picks) >= 90 and all(exists(site, a.get("href") or "") for a in picks), f"games: {len(picks)} picks, every one resolves")
        anchors = {g.get("id") for g in games}
        check(all((a.get("href") or "")[1:] in anchors for a in gm.select(".hub-top a")), "games: the 'most talked about' chips point at cards on the page")
        check(all(exists(site, a.get("href") or "") for a in gm.select(".hub-game__foot a[href*='/credits/']")), "games: the staff-roll links resolve")
    else:
        check(False, "games: the page is built")
    home = read(site / "index.html")
    if home:
        hrefs = {a.get("href") for a in home.select("a.front__tile")}
        check({"/media/", "/games/"} <= hrefs, "home: the shelf has the 媒体专访 and 按游戏读 tiles")

    check_found_print_sources(site)
    check_interview_source_records(site)

    # ---- short links (/s/<code>, _plugins/short_links.rb) ---------------
    # every article has one, its citation data prints it, and its page sends the reader to the article
    shorts = list((site / "s").glob("*.html"))
    check(len(shorts) >= 1400, f"short links: {len(shorts)} pages under /s/")
    cite = article.select_one("script#cite-data")
    data = json.loads(cite.get_text()) if cite else {}
    code = (data.get("short") or "").rsplit("/s/", 1)[-1]
    hop = site / "s" / (code + ".html")
    target = urllib.parse.urlparse(data.get("url") or "").path
    check(bool(code) and hop.exists() and target and f'location.replace("{target}"' in hop.read_text(encoding="utf-8"),
          f"short links: the interview's /s/{code} leads to {urllib.parse.unquote(target)}")

    # ---- nothing leaked -------------------------------------------------
    leaks = []
    code = re.compile(r"<(code|pre)\b.*?</\1>", re.S | re.I)
    for path in list(site.glob("**/index.html"))[:4000]:
        text = io.open(path, encoding="utf-8", errors="replace").read()
        # 文档页会把 Liquid 写在 <code> 里当例子（{% raw %} 包着），那不算漏渲染
        text = code.sub(" ", text)
        if "Liquid Exception" in text or "{% include" in text or "{{ page." in text:
            leaks.append(str(path.relative_to(site)))
    check(not leaks, f"pages: no unrendered Liquid left ({leaks[:3]})")

    print("ALL OK" if ok else "PROBLEMS")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

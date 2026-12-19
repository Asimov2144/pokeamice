import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const ROOT = path.resolve(import.meta.dirname, "..", "..");
const Search = require(path.join(ROOT, "assets", "js", "search-engine.js"));

test("pokemon-species-index.json joins designer provenance with verified #segment-N mentions", () => {
  const indexPath = path.join(ROOT, "assets", "data", "pokemon-species-index.json");
  assert.ok(fs.existsSync(indexPath), "pokemon-species-index.json must exist");
  const blob = JSON.parse(fs.readFileSync(indexPath, "utf8"));

  assert.ok(blob.stats.species >= 800, `Expected >= 800 species, got ${blob.stats.species}`);
  assert.ok(blob.stats.with_designer >= 290, `Expected >= 290 species with designers`);
  assert.ok(blob.stats.with_both >= 230, `Expected >= 230 dual-verified species`);
  assert.ok(Array.isArray(blob.posts) && blob.posts.length > 500);

  const spritesDir = path.join(ROOT, "assets", "img", "pokemon-sprites");
  for (const sp of blob.species) {
    assert.ok(sp.ndex >= 1 && sp.ndex <= 1050);
    assert.ok(sp.zh && sp.en && sp.ja);
    if (sp.sprite != null) {
      assert.ok(
        fs.existsSync(path.join(spritesDir, `${sp.sprite}.png`)),
        `Missing sprite file for ndex=${sp.ndex}: ${sp.sprite}.png`
      );
    }
    for (const row of sp.mentions) {
      assert.ok(blob.posts[row[0]], `Invalid post index ${row[0]} on ndex=${sp.ndex}`);
      for (const anc of row[1]) {
        assert.ok(Number.isInteger(anc) && anc >= 1, `Invalid segment anchor ${anc}`);
      }
    }
  }

  const pikachu = blob.species.find((s) => s.ndex === 25);
  assert.ok(pikachu);
  assert.ok(pikachu.designers.some((d) => d.en === "Atsuko Nishida"));
  assert.ok(pikachu.mentions.length >= 10);
});

test("PokeAmiceSearch matches Pokémon species direct-hits in ZH/EN/JA/#dex and pinpoints #segment-N", () => {
  const entities = {
    people: [],
    works: [],
    collections: [],
    topics: [],
    pokemon: [
      {
        ndex: 25,
        zh: "皮卡丘",
        en: "Pikachu",
        ja: "ピカチュウ",
        sprite: "/assets/img/pokemon-sprites/25.png",
        sub: "#0025 · 设计者：西田敦子 · 406 篇专访/扫描提及",
        url: "/pokemon/#ndex-25",
        aliases: ["Pikachu", "ピカチュウ", "#25", "#0025"],
        count: 50
      },
      {
        ndex: 977,
        zh: "吃吼霸",
        en: "Dondozo",
        ja: "ヘイラッシャ",
        sprite: "/assets/img/pokemon-sprites/977.png",
        sub: "#0977 · 设计者：James Turner",
        url: "/pokemon/#ndex-977",
        aliases: ["Dondozo", "ヘイラッシャ", "#977", "#0977"],
        count: 5
      }
    ]
  };

  for (const q of ["皮卡丘", "Pikachu", "ピカチュウ", "#0025"]) {
    const hits = Search.matchEntities(Search.parseQuery(q), entities, {});
    assert.ok(hits.length > 0 && hits[0].kind === "pokemon" && hits[0].ndex === 25, `Failed species hit for ${q}`);
  }
  const dondozoHits = Search.matchEntities(Search.parseQuery("ヘイラッシャ"), entities, {});
  assert.equal(dondozoHits[0].url, "/pokemon/#ndex-977");

  // Anchor resolution from Pagefind d.anchors + d.locations
  const anchor = Search.resolvePagefindAnchor({
    anchors: [
      { element: "h2", id: "chapter-1", location: 5 },
      { element: "div", id: "segment-12", location: 18 },
      { element: "div", id: "segment-14", location: 42 },
      { element: "div", id: "segment-15", location: 90 }
    ],
    locations: [51, 55]
  });
  assert.equal(anchor, "segment-14");

  const deep = Search.buildDeepResultUrl("/访谈翻译/sugimori/", "ごっこ遊び", anchor, { lang: "en" });
  assert.equal(deep, "/访谈翻译/sugimori/?lang=en&find=%E3%81%94%E3%81%A3%E3%81%93%E9%81%8A%E3%81%B3#segment-14");

  // Fusion propagates deepUrl & segmentNum onto catalogue hit
  const items = [{ url: "/访谈翻译/sugimori/", title: "杉森建专访", type: "interview_translation", date: "2026-12-17" }];
  const pfMap = new Map([
    [
      Search.normalizeUrl("/访谈翻译/sugimori/"),
      {
        urlKey: Search.normalizeUrl("/访谈翻译/sugimori/"),
        url: "/访谈翻译/sugimori/",
        title: "杉森建专访",
        anchorId: "segment-14",
        segmentNum: "14",
        excerptHtml: "子どもの<mark>ごっこ遊び</mark>と通信交換",
        score: 0.95
      }
    ]
  ]);
  const ranked = Search.rankCatalogue(items, Search.parseQuery("ごっこ遊び"), null, pfMap);
  assert.equal(ranked.results.length, 1);
  assert.equal(ranked.results[0].segmentNum, "14");
  assert.ok(ranked.results[0].deepUrl.endsWith("#segment-14"));
  assert.ok(ranked.results[0].deepUrl.includes("find="));
});

test("interview-reader-script auto-opens folded Japanese original <details> on ?find= arrival", () => {
  const rawInclude = fs.readFileSync(path.join(ROOT, "_includes", "interview-reader-script.html"), "utf8");
  const scriptCode = rawInclude.replace(/^[\s\S]*?<script>/, "").replace(/<\/script>\s*$/, "");

  function makeBlock(id, origText, transText) {
    const details = {
      textContent: origText,
      open: false,
      attrs: {},
      setAttribute(k, v) { this.attrs[k] = v; if (k === "open") this.open = true; },
      removeAttribute(k) { delete this.attrs[k]; if (k === "open") this.open = false; }
    };
    const trans = { textContent: transText };
    const classes = new Set(["parallel-text__block"]);
    return {
      id,
      details,
      scrolled: false,
      classList: {
        add(c) { classes.add(c); },
        remove(c) { classes.delete(c); },
        toggle(c, on) { if (on) classes.add(c); else classes.delete(c); },
        contains(c) { return classes.has(c); }
      },
      querySelector(sel) {
        if (sel.includes("parallel-text__cell--original")) return details;
        return null;
      },
      querySelectorAll(sel) {
        if (sel === ".parallel-text__cell--translation") return [trans];
        return [];
      },
      scrollIntoView() { this.scrolled = true; }
    };
  }

  const b1 = makeBlock("segment-1", "こんにちは、よろしくお願いします。", "你好，请多指教。");
  const b2 = makeBlock("segment-2", "子どもの頃のごっこ遊びと通信交換が原点です。", "儿时的角色扮演与联机交换正是原点。");
  const blocks = [b1, b2];

  const rootEl = {
    attrs: { "data-view": "translation" },
    hasAttribute: () => false,
    getAttribute(k) { return this.attrs[k] || ""; },
    setAttribute(k, v) { this.attrs[k] = v; },
    removeAttribute(k) { delete this.attrs[k]; },
    addEventListener() {},
    querySelector() { return null; },
    querySelectorAll(sel) {
      if (sel === ".parallel-text__cell--original") return blocks.map((b) => b.details);
      if (sel === ".parallel-text__block") return blocks;
      return [];
    }
  };

  const win = {
    location: { search: "?find=%E3%81%94%E3%81%A3%E3%81%93%E9%81%8A%E3%81%B3", hash: "#segment-2" },
    localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
    addEventListener() {},
    matchMedia: () => ({ matches: true })
  };

  const ctx = vm.createContext({
    window: win,
    URLSearchParams,
    requestAnimationFrame: (fn) => fn(),
    document: {
      body: { scrollTop: 0, classList: { contains: () => false, toggle() {} }, appendChild() {} },
      documentElement: { scrollTop: 0, scrollHeight: 1000, clientHeight: 800 },
      querySelector: (sel) => (sel === "[data-parallel-translation]" ? rootEl : null),
      getElementById: (id) => blocks.find((b) => b.id === id) || null
    }
  });

  vm.runInContext(scriptCode, ctx);

  assert.equal(b1.details.open, false, "Non-matching segment original must remain closed");
  assert.equal(b2.details.open, true, "Matched Japanese original <details> must auto-expand");
  assert.equal(b2.classList.contains("is-search-hit"), true);
  assert.equal(b2.scrolled, true);
});

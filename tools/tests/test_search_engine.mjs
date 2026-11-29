import test from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const search = require("../../assets/js/search-engine.js");

const SAMPLE_ENTITIES = {
  people: [
    { name: "增田顺一", slug: "masuda-junichi", url: "/people/masuda-junichi/", avatar: "/assets/img/people/masuda-junichi.jpg", aliases: ["増田順一", "Junichi Masuda"] },
    { name: "大森滋", slug: "ohmori-shigeru", url: "/people/ohmori-shigeru/", avatar: "/assets/img/people/ohmori-shigeru.jpg", aliases: ["大森滋", "Shigeru Ohmori"] },
    { name: "杉森建", slug: "sugimori-ken", url: "/people/sugimori-ken/", avatar: "/assets/img/people/sugimori-ken.jpg", aliases: ["杉森建", "Ken Sugimori"] }
  ],
  works: [
    { name: "宝可梦 欧米伽红宝石·阿尔法蓝宝石", icon: "/assets/img/works/oras.png" },
    { name: "宝可梦 剑·盾", icon: "/assets/img/works/swsh.png" }
  ],
  collections: [
    { key: "iwata", label: "社长问" },
    { key: "famitsu", label: "Fami通" }
  ]
};

const SAMPLE_ITEMS = [
  {
    title: "增田顺一博客 2020 随笔：今天吃了咖喱",
    display_title: "",
    original_title: "",
    url: "/gamefreak-director/2020-curry/",
    excerpt: "今天天气不错，顺便提了一下原始回归的音乐。",
    dek: "",
    date: "2020-05-01",
    year: "2020",
    type: "Game Freak 博客",
    people: ["增田顺一"],
    people_aliases: ["増田順一 Junichi Masuda"],
    works: [],
    tags: ["博客"],
    topics: [],
    col: [],
    hits: 5
  },
  {
    title: "ntower.de 2014：增田顺一与大森滋谈《宝可梦 欧米伽红宝石·阿尔法蓝宝石》——3D 丰缘、原始回归、翱翔天际与管乐重录",
    display_title: "3D 丰缘、原始回归与管乐重录",
    original_title: "Interview mit Junichi Masuda und Shigeru Ohmori (Game Freak)",
    url: "/%E8%AE%BF%E8%B0%88%E7%BF%BB%E8%AF%91/%E7%BF%BB%E8%AF%91/%E5%AA%92%E4%BD%93%E4%B8%93%E8%AE%BF/interview-ntower-2014-oras-masuda-ohmori/",
    excerpt: "德国任天堂媒体 ntower 专访制作人增田顺一与总监大森滋，详谈原始回归与超级进化。",
    dek: "围绕十周年立项、原始回归与管乐重录展开对谈。",
    date: "2014-10-14",
    year: "2014",
    type: "访谈翻译",
    people: ["增田顺一", "大森滋"],
    people_aliases: ["増田順一 Junichi Masuda", "Shigeru Ohmori"],
    works: ["宝可梦 欧米伽红宝石·阿尔法蓝宝石"],
    tags: ["访谈", "原始回归", "超级进化", "游戏音乐"],
    topics: ["海外媒体专访", "游戏音乐"],
    col: [],
    hits: 40
  },
  {
    title: "4Gamer 2019：大森滋与增田顺一谈《宝可梦 剑·盾》极巨化与旷野地带",
    display_title: "剑与盾的旷野地带",
    original_title: "ポケットモンスター ソード・シールド インタビュー",
    url: "/interviews/2019-swsh/",
    excerpt: "围绕极巨化、旷野地带与宝可梦露营展开对谈。",
    dek: "",
    date: "2019-11-12",
    year: "2019",
    type: "访谈翻译",
    people: ["大森滋", "增田顺一"],
    people_aliases: ["Shigeru Ohmori", "Junichi Masuda"],
    works: ["宝可梦 剑·盾"],
    tags: ["访谈", "极巨化", "旷野地带"],
    topics: ["系统设计"],
    col: ["famitsu"],
    hits: 30
  }
];

search.registerEntitySynonyms(SAMPLE_ENTITIES);

test("Traditional Chinese and Japanese kanji normalize to Simplified Chinese", () => {
  assert.equal(search.normalizeText("増田順一 寶可夢 超級進化 訪談"), "增田顺一 宝可梦 超级进化 访谈");
  assert.equal(search.normalizeText("Ｐｏｋｅｍｏｎ　ＯＲＡＳ"), "pokemon oras");
});

test("Mixed CJK+Latin queries auto-split cleanly without spaces", () => {
  const parsed = search.parseQuery("ORAS音乐");
  assert.deepEqual(parsed.terms, ["oras", "音乐"]);
  assert.ok(parsed.expandedGroups[0].variants.includes("宝可梦 欧米伽红宝石·阿尔法蓝宝石"));
  assert.ok(parsed.expandedGroups[1].variants.includes("管乐"));
});

test("Abbreviations, English surnames, and Traditional Chinese find canonical interviews with relevance ranking", () => {
  const parsed = search.parseQuery("ORAS 原始回歸");
  const out = search.rankCatalogue(SAMPLE_ITEMS, parsed, null, null);
  assert.equal(out.relaxed, false);
  assert.equal(out.results.length, 1);
  assert.match(out.results[0].item.title, /ntower\.de 2014/);

  // Dedicated interview ranks ABOVE newer short blog post mentioning the same keyword!
  const parsed2 = search.parseQuery("增田顺一 原始回归");
  const out2 = search.rankCatalogue(SAMPLE_ITEMS, parsed2, null, null);
  assert.equal(out2.results.length, 2);
  assert.match(out2.results[0].item.title, /ntower\.de 2014/);
  assert.match(out2.results[1].item.title, /随笔/);

  // English surname Ohmori + abbreviation 剑盾
  const parsed3 = search.parseQuery("Ohmori 剑盾");
  const out3 = search.rankCatalogue(SAMPLE_ITEMS, parsed3, null, null);
  assert.equal(out3.results.length, 1);
  assert.match(out3.results[0].item.title, /4Gamer 2019/);

  // Mega maps to 超级进化
  const parsed4 = search.parseQuery("Mega");
  const out4 = search.rankCatalogue(SAMPLE_ITEMS, parsed4, null, null);
  assert.equal(out4.results.length, 1);
  assert.match(out4.results[0].item.title, /ntower\.de 2014/);
});

test("Pagefind full-text fusion surfaces deep body hits and preserves decoded URL matching", () => {
  const parsed = search.parseQuery("高中吹长号");
  // Not in metadata at all — only in Pagefind full text!
  const pfMap = new Map([
    [
      search.normalizeUrl("/访谈翻译/翻译/媒体专访/interview-ntower-2014-oras-masuda-ohmori/index.html"),
      {
        urlKey: search.normalizeUrl("/访谈翻译/翻译/媒体专访/interview-ntower-2014-oras-masuda-ohmori/"),
        excerptHtml: search.sanitizeSnippetHtml("高中时我自己在管乐团里<mark>吹奏长号</mark><script>alert(1)</script>"),
        score: 0.92
      }
    ]
  ]);
  const out = search.rankCatalogue(SAMPLE_ITEMS, parsed, null, pfMap);
  assert.equal(out.results.length, 1);
  assert.equal(out.results[0].fromPagefind, true);
  assert.ok(out.results[0].snippetHtml.includes("<mark>吹奏长号</mark>"));
  assert.ok(!out.results[0].snippetHtml.includes("<script>"));
});

test("Zero-result multi-term query falls back gracefully to partial match", () => {
  const parsed = search.parseQuery("大森滋 太空站不存在词");
  const out = search.rankCatalogue(SAMPLE_ITEMS, parsed, null, null);
  assert.equal(out.relaxed, true);
  assert.ok(out.results.length >= 2);
});

test("Entity direct-hit matching works for Chinese, Japanese, English, and abbreviations", () => {
  const counts = search.computeEntityCounts(SAMPLE_ITEMS);
  const hit1 = search.matchEntities(search.parseQuery("Masuda"), SAMPLE_ENTITIES, counts);
  assert.equal(hit1[0].kind, "person");
  assert.equal(hit1[0].label, "增田顺一");
  assert.equal(hit1[0].count, 3);

  const hit2 = search.matchEntities(search.parseQuery("ORAS"), SAMPLE_ENTITIES, counts);
  assert.equal(hit2[0].kind, "work");
  assert.equal(hit2[0].label, "宝可梦 欧米伽红宝石·阿尔法蓝宝石");

  const hit3 = search.matchEntities(search.parseQuery("Iwata Asks"), SAMPLE_ENTITIES, counts);
  assert.equal(hit3[0].kind, "collection");
  assert.equal(hit3[0].label, "社长问");
});

test("Highlight helper wraps matched terms in <mark> without HTML injection", () => {
  const parsed = search.parseQuery("ORAS 音乐");
  const html = search.highlightPlainText("<b>欧米伽红宝石</b>配乐与管乐重录", parsed, 80);
  assert.ok(!html.includes("<b>"));
  assert.ok(html.includes("&lt;b&gt;"));
  assert.ok(html.includes("<mark>欧米伽红宝石</mark>"));
  assert.ok(html.includes("<mark>配乐</mark>"));
  assert.ok(html.includes("<mark>管乐</mark>"));
});

test("Balanced recommendation feed caps GF blogs <=17%, prioritizes interviews/scans, and prevents back-to-back blog streaks", () => {
  const corpus = [];
  // Mirror real archive skew: 60% short GF blogs, 32% interviews, 8% scans/originals
  for (let i = 0; i < 120; i++) {
    corpus.push({
      title: `GF 博客短篇 #${i}`,
      url: `/blog/${i}/`,
      date: "2026-11-20",
      card: "blog",
      type: "Game Freak 博客",
      hits: 150,
      people: ["增田顺一"],
      works: []
    });
  }
  for (let i = 0; i < 64; i++) {
    corpus.push({
      title: `深度开发专访 #${i}`,
      url: `/interview/${i}/`,
      date: "2014-10-14",
      card: "interview",
      type: "访谈翻译",
      proof: "source-checked",
      hits: 20,
      people: ["大森滋"],
      works: ["宝可梦 欧米伽红宝石·阿尔法蓝宝石"]
    });
  }
  for (let i = 0; i < 16; i++) {
    corpus.push({
      title: `杂志扫描访谈 #${i}`,
      url: `/scan/${i}/`,
      date: "2015-04-21",
      card: "scan",
      type: "扫描翻译",
      proof: "human-checked",
      hits: 15,
      people: ["杉森建"],
      works: ["宝可梦 欧米伽红宝石·阿尔法蓝宝石"]
    });
  }

  const ordered = search.buildBalancedFeed(corpus, { seed: 42, interleave: true });
  assert.equal(ordered.length, corpus.length);

  const top36 = ordered.slice(0, 36);
  const blogs = top36.filter((x) => x.card === "blog").length;
  const interviews = top36.filter((x) => x.card === "interview").length;
  const scans = top36.filter((x) => x.card === "scan").length;

  // Exact 6-round target: 21 interviews (58.3%), 9 scans (25.0%), 6 blogs (16.7%)
  assert.equal(blogs, 6);
  assert.equal(interviews, 21);
  assert.equal(scans, 9);

  // First 5 cards must all be deep content (no GF blog in top 5)
  assert.ok(top36.slice(0, 5).every((x) => x.card !== "blog"));

  // Zero back-to-back GF blogs anywhere in top 72 cards
  const top72 = ordered.slice(0, 72);
  for (let i = 1; i < top72.length; i++) {
    assert.ok(!(top72[i - 1].card === "blog" && top72[i].card === "blog"), `consecutive blogs at index ${i}`);
  }
});

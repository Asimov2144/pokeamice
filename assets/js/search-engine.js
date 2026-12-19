/* PokeAmice Unified Search Engine (v2)
   Combines instant metadata + entity direct-hit search (catalogue.json + search-entities.json)
   with Pagefind full-text CJK search (/pagefind/pagefind.js), Pokémon domain synonyms/abbreviations,
   Traditional/Kanji -> Simplified Chinese normalization, multi-signal relevance ranking,
   safe <mark> passage highlighting, and graceful zero-result relaxation. */
(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory(root);
  } else {
    root.PokeAmiceSearch = factory(root);
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function (root) {
  "use strict";

  // Traditional Chinese & Japanese Shinjitai/Kyujitai -> Simplified Chinese lookup
  var TC_SRC =
    "寶夢順進紅藍綠鑽劍傳說訪談設計開發樂圖鑑對戰劇場樹恆聰將瀨剛譯掃雜誌歷記憶畫動視覺體驗機構系統連網絡際國區島灣銀黃陽極燦歐豐緣奧關眾羅亞舊專編輯錄書頁話語詞點節線團隊館師練實與為這個們長時問後裏還從來會經過無獨總監製創親筆訊電擊週導航飛翔歸變異屬技術程序員繪插牌組織賣銷量獎賽華麗換裝學習傳統稱號數據庫檔案職業歷史答題鍵應該讓給於並卻僅雖然當萬億雙單複雜簡釋義評論報聞頻聽聲響調節譜寫讀講壇網址鏈接續終結靈獸龍鳥魚蟲龜貓鴨鵝雞馬獅鳳蓋騎達萊蒼瑪無頓増広嶋澤齋齊邊國學會長図絵読売対戦伝説剣竜霊気楽発変関実験続訳総単複雑誌週級遊戲選擇環養獲聯權資內積規標準確認識類種優勢勝負敗屆紀慶預閉啟態層階測試採陣風藝審";
  var TC_DST =
    "宝梦顺进红蓝绿钻剑传说访谈设计开发乐图鉴对战剧场树恒聪将濑刚译扫杂志历记忆画动视觉体验机构系统连网络际国区岛湾银黄阳极灿欧丰缘奥关众罗亚旧专编辑录书页话语词点节线团队馆师练实与为这个们长时问后里还从来会经过无独总监制创亲笔讯电击周导航飞翔归变异属技术程序员绘插牌组织卖销量奖赛华丽换装学习传统称号数据库档案职业历史答题键应该让给于并却仅虽然当万亿双单复杂简释义评论报闻频听声响调节谱写读讲坛网址链接续终结灵兽龙鸟鱼虫龟猫鸭鹅鸡马狮凤盖骑达莱苍玛无顿增广岛泽斋齐边国学会长图绘读卖对战传说剑龙灵气乐发变关实验续译总单复杂志周级游戏选择环养获联权资内积规标准确认识类种优势胜负败届纪庆预闭启态层阶测试采阵风艺审";

  var TC_MAP = Object.create(null);
  for (var ci = 0; ci < TC_SRC.length && ci < TC_DST.length; ci++) {
    if (!TC_MAP[TC_SRC[ci]]) TC_MAP[TC_SRC[ci]] = TC_DST[ci];
  }

  // Domain synonym & abbreviation groups.
  // First element of each group is the canonical form used for Pagefind query expansion.
  var SYNONYM_GROUPS = [
    ["宝可梦 红·绿", "红绿", "红·绿", "红蓝", "rgb", "rby", "rg", "第一世代", "gen1", "gen 1", "赤緑", "赤・緑", "red green", "red blue"],
    ["宝可梦 皮卡丘版", "黄版", "皮卡丘版", "pokemon yellow", "ピカチュウ版"],
    ["宝可梦 金·银", "金银", "金·银", "gs", "gsc", "第二世代", "gen2", "gen 2", "金銀", "gold silver"],
    ["宝可梦 水晶版", "水晶", "水晶版", "crystal", "クリスタル"],
    ["宝可梦 红宝石·蓝宝石", "红蓝宝石", "红宝石蓝宝石", "红宝石", "蓝宝石", "rs", "rse", "第三世代", "gen3", "gen 3", "ルビー", "サファイア", "ruby sapphire"],
    ["宝可梦 绿宝石", "绿宝石", "emerald", "エメラルド"],
    ["宝可梦 火红·叶绿", "火红叶绿", "火红", "叶绿", "frlg", "firered", "leafgreen", "ファイアレッド", "リーフグリーン"],
    ["宝可梦 钻石·珍珠", "珍钻", "钻石珍珠", "珍珠钻石", "dp", "dppt", "第四世代", "gen4", "gen 4", "ダイヤモンド", "パール", "diamond pearl"],
    ["宝可梦 白金", "白金", "platinum", "プラチナ"],
    ["宝可梦 心金·魂银", "心金魂银", "心金", "魂银", "hgss", "heartgold", "soulsilver", "ハートゴールド", "ソウルシルバー"],
    ["宝可梦 黑·白", "黑白", "黑·白", "bw", "第五世代", "gen5", "gen 5", "ブラック", "ホワイト", "black white"],
    ["宝可梦 黑2·白2", "黑白2", "黑2白2", "bw2", "b2w2", "ブラック2", "ホワイト2"],
    ["宝可梦 X·Y", "xy", "x·y", "x/y", "第六世代", "gen6", "gen 6"],
    ["宝可梦 欧米伽红宝石·阿尔法蓝宝石", "oras", "欧米伽红宝石", "阿尔法蓝宝石", "终极红宝石", "始源蓝宝石", "红蓝宝石重制", "オメガルビー", "アルファサファイア", "omega ruby", "alpha sapphire"],
    ["宝可梦 太阳·月亮", "日月", "太阳月亮", "太阳·月亮", "sm", "第七世代", "gen7", "gen 7", "サン・ムーン", "サンムーン", "sun moon"],
    ["宝可梦 究极之日·究极之月", "究极日月", "究极之日", "究极之月", "usum", "ultra sun", "ultra moon", "ウルトラサン", "ウルトラムーン"],
    ["宝可梦 Let's Go！皮卡丘·Let's Go！伊布", "lgpe", "去皮", "去伊", "去皮去伊", "lets go", "let's go", "ピカブイ"],
    ["宝可梦 剑·盾", "剑盾", "剑·盾", "剑/盾", "swsh", "第八世代", "gen8", "gen 8", "ソード", "シールド", "sword shield"],
    ["宝可梦 晶灿钻石·明亮珍珠", "bdsp", "珍钻重制", "晶灿钻石", "明亮珍珠", "ブリリアントダイヤモンド", "シャイニングパール"],
    ["宝可梦传说 阿尔宙斯", "pla", "阿尔宙斯", "洗翠", "legends arceus", "レジェンズ アルセウス"],
    ["宝可梦 朱·紫", "朱紫", "朱·紫", "朱/紫", "sv", "第九世代", "gen9", "gen 9", "スカーレット", "バイオレット", "scarlet violet"],
    ["宝可梦传说 Z-A", "za", "z-a", "plza", "密阿雷", "legends z-a"],
    ["超级进化", "mega", "mega进化", "百万进化", "メガシンカ", "mega evolution"],
    ["原始回归", "primal", "primal reversion", "ゲンシカイキ", "protomorphose"],
    ["极巨化", "dynamax", "gigantamax", "超极巨化", "ダイマックス"],
    ["太晶化", "terastal", "tera", "テラスタル"],
    ["z招式", "z-move", "z技", "zワザ"],
    ["社长问", "iwata asks", "社长询问", "社長が訊く", "社长访谈"],
    ["Fami通", "fami通", "法米通", "famitsu", "ファミ通", "周刊fami通", "週刊ファミ通"],
    ["Nintendo DREAM", "nintendo dream", "任梦", "ndream", "nindori", "ニンドリ", "任天堂梦"],
    ["GAME FREAK", "game freak", "gamefreak", "gf", "游戏弗里克", "ゲームフリーク"],
    ["The Pokémon Company", "tpc", "tpci", "宝可梦公司", "株式会社ポケモン"],
    ["宝可梦集换式卡牌游戏", "ptcg", "宝可梦卡牌", "tcg", "ポケカ", "集换式卡牌"],
    ["宝可梦", "口袋妖怪", "神奇宝贝", "宠物小精灵", "精灵宝可梦", "pokemon", "pokémon", "ポケモン"],
    ["宝可梦不可思议迷宫", "不可思议迷宫", "迷宫", "pmd", "mystery dungeon", "不思議のダンジョン"],
    ["名侦探皮卡丘", "侦探皮卡丘", "detective pikachu"],
    ["任天堂3DS", "3ds", "nintendo 3ds"],
    ["Nintendo Switch", "switch", "ns", "任天堂switch"],
    ["Game Boy", "gb", "gbc", "game boy"],
    ["Game Boy Advance", "gba"],
    ["任天堂DS", "nds", "ds"],
    ["异色", "闪光", "色违", "shiny"],
    ["换装皮卡丘", "cosplay皮卡丘", "cosplay pikachu"],
    ["图鉴导航", "dexnav", "図鑑ナビ"],
    ["宝可多功能导航", "宝可梦多功能导航器", "multinav", "pokenav", "マルチナビ"],
    ["超级秘密基地", "秘密基地", "secret base", "ひみつきち"],
    ["华丽大赛", "宝可梦华丽大赛", "contest", "コンテスト"],
    ["翱翔天际", "无限笛", "soaring", "おおぞらをとぶ"],
    ["音乐", "配乐", "作曲", "bgm", "soundtrack", "サウンド", "管乐", "小号"],
    ["设计", "宝可梦设计", "角色设计", "美术", "插画", "像素", "点阵", "原画", "设定"]
  ];

  // Compound alphanumeric tokens that should NOT be split at letter/number boundaries
  var COMPOUND_TOKENS = new Set([
    "z-a", "3ds", "2ds", "bw2", "b2w2", "n64", "ps2", "ps3", "ps4", "ps5",
    "gen1", "gen2", "gen3", "gen4", "gen5", "gen6", "gen7", "gen8", "gen9",
    "mp3", "4gamer", "2083", "3djuegos", "v2", "gba", "nds", "gb", "gbc",
    "oras", "usum", "swsh", "bdsp", "lgpe", "frlg", "hgss", "dppt", "ptcg", "cedec"
  ]);

  var SUGGESTED_QUERIES = [
    { label: "ORAS 音乐", query: "ORAS 音乐" },
    { label: "增田顺一 超级进化", query: "增田顺一 超级进化" },
    { label: "杉森建 宝可梦设计", query: "杉森建 宝可梦设计" },
    { label: "社长问 心金魂银", query: "社长问 心金魂银" },
    { label: "田尻智 红绿开发", query: "田尻智 红绿" },
    { label: "剑盾 旷野地带", query: "剑盾 旷野地带" },
    { label: "Fami通 扫描", query: "Fami通" },
    { label: "首藤刚志手记", query: "首藤刚志" }
  ];

  var RECENT_SEARCH_KEY = "pokeamice.recentQueries.v2";

  function normalizeText(raw) {
    var s = String(raw == null ? "" : raw);
    if (!s) return "";
    // Full-width ASCII & space -> half-width
    s = s.replace(/[\uFF01-\uFF5E]/g, function (ch) {
      return String.fromCharCode(ch.charCodeAt(0) - 0xFEE0);
    }).replace(/\u3000/g, " ");
    // Normalize middle dots & punctuation spacing
    s = s.replace(/[・•‧●]/g, "·");
    // TC / JP Kanji -> SC
    var out = "";
    for (var i = 0; i < s.length; i++) {
      var ch = s[i];
      out += TC_MAP[ch] || ch;
    }
    return out.toLowerCase().replace(/\s+/g, " ").trim();
  }

  function normalizeUrl(url) {
    if (!url) return "";
    var s = String(url).trim();
    s = s.replace(/^https?:\/\/[^/]+/i, "");
    s = s.replace(/#.*$/, "").replace(/\?.*$/, "");
    s = s.replace(/\/index\.html$/i, "/");
    try {
      s = decodeURIComponent(s);
    } catch (e) {
      // keep raw if malformed percent encoding
    }
    if (s && s[0] !== "/") s = "/" + s;
    if (s.length > 1 && s[s.length - 1] !== "/") s += "/";
    return s;
  }

  function escapeHtml(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  function escapeRegex(value) {
    return String(value).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  // Allow ONLY <mark> and </mark> in highlighted excerpts (zero raw HTML/XSS)
  function sanitizeSnippetHtml(html) {
    if (!html) return "";
    var MARK_OPEN = "\uE000MARK_O\uE001";
    var MARK_CLOSE = "\uE000MARK_C\uE001";
    var text = String(html)
      .replace(/<mark\b[^>]*>/gi, MARK_OPEN)
      .replace(/<\/mark>/gi, MARK_CLOSE)
      .replace(/<[^>]+>/g, " ");
    text = escapeHtml(text)
      .replace(new RegExp(MARK_OPEN, "g"), "<mark>")
      .replace(new RegExp(MARK_CLOSE, "g"), "</mark>")
      .replace(/\s+/g, " ")
      .trim();
    return text;
  }

  // Build synonym lookup table (normalized alias -> array of normalized equivalents)
  function buildSynonymIndex(extraGroups) {
    var map = Object.create(null);
    var canonicalOf = Object.create(null);
    var allGroups = SYNONYM_GROUPS.concat(extraGroups || []);
    for (var g = 0; g < allGroups.length; g++) {
      var rawGroup = allGroups[g];
      var normGroup = [];
      var seen = Object.create(null);
      for (var i = 0; i < rawGroup.length; i++) {
        var n = normalizeText(rawGroup[i]);
        if (n && !seen[n]) {
          seen[n] = true;
          normGroup.push(n);
        }
      }
      if (normGroup.length < 2) continue;
      var canon = normGroup[0];
      for (var j = 0; j < normGroup.length; j++) {
        var key = normGroup[j];
        if (!map[key]) map[key] = [];
        for (var k = 0; k < normGroup.length; k++) {
          if (map[key].indexOf(normGroup[k]) === -1) {
            map[key].push(normGroup[k]);
          }
        }
        if (!canonicalOf[key]) canonicalOf[key] = canon;
      }
    }
    return { map: map, canonicalOf: canonicalOf };
  }

  var baseSyn = buildSynonymIndex([]);
  var synMap = baseSyn.map;
  var synCanonical = baseSyn.canonicalOf;

  function registerEntitySynonyms(entities) {
    if (!entities || !Array.isArray(entities.people)) return;
    var extra = [];
    for (var i = 0; i < entities.people.length; i++) {
      var p = entities.people[i];
      if (!p || !p.name) continue;
      var group = [p.name];
      if (Array.isArray(p.aliases)) {
        for (var a = 0; a < p.aliases.length; a++) {
          if (p.aliases[a]) {
            group.push(p.aliases[a]);
            // Also register surname / given name tokens of Romanized aliases >= 4 chars (e.g. "Masuda", "Ohmori", "Sugimori")
            var parts = String(p.aliases[a]).trim().split(/\s+/);
            if (parts.length === 2) {
              for (var pi = 0; pi < parts.length; pi++) {
                if (/^[a-zA-Z]{4,}$/.test(parts[pi])) {
                  group.push(parts[pi]);
                }
              }
            }
          }
        }
      }
      if (group.length > 1) extra.push(group);
    }
    var rebuilt = buildSynonymIndex(extra);
    synMap = rebuilt.map;
    synCanonical = rebuilt.canonicalOf;
  }

  // Tokenize raw query: supports quoted phrases, whitespace separation, and CJK<->Latin boundary splitting
  function parseQuery(rawQuery) {
    var norm = normalizeText(rawQuery);
    if (!norm) return { raw: "", normalized: "", terms: [], expandedGroups: [], canonicalQuery: "" };

    var tokens = [];
    // Extract quoted exact phrases first
    var remainder = norm.replace(/"([^"]+)"/g, function (_, phrase) {
      var p = phrase.trim();
      if (p) tokens.push({ text: p, exact: true });
      return " ";
    });

    // Check if the entire unquoted normalized query itself is a multi-word synonym (e.g. "iwata asks", "red green")
    var trimmedRem = remainder.trim();
    if (trimmedRem && synMap[trimmedRem]) {
      tokens.push({ text: trimmedRem, exact: false });
    } else {
      var rough = trimmedRem.split(/[\s,，、/|]+/).filter(Boolean);
      for (var i = 0; i < rough.length; i++) {
        var tok = rough[i];
        if (synMap[tok] || COMPOUND_TOKENS.has(tok)) {
          tokens.push({ text: tok, exact: false });
          continue;
        }
        // Split CJK <-> ASCII/number boundaries so "ORAS音乐" -> ["oras", "音乐"]
        var splitParts = tok
          .replace(/([\u4e00-\u9fff\u3040-\u30ff])([a-z0-9])/g, "$1 $2")
          .replace(/([a-z0-9])([\u4e00-\u9fff\u3040-\u30ff])/g, "$1 $2")
          .split(" ")
          .filter(Boolean);
        for (var j = 0; j < splitParts.length; j++) {
          tokens.push({ text: splitParts[j], exact: false });
        }
      }
    }

    var terms = [];
    var expandedGroups = [];
    var canonicalParts = [];
    var seenTok = Object.create(null);

    for (var t = 0; t < tokens.length; t++) {
      var text = tokens[t].text;
      if (!text || seenTok[text]) continue;
      seenTok[text] = true;
      terms.push(text);

      var alts = [text];
      if (!tokens[t].exact && synMap[text]) {
        alts = synMap[text].slice();
      }
      expandedGroups.push({
        raw: text,
        exact: tokens[t].exact,
        variants: alts,
        canonical: (!tokens[t].exact && synCanonical[text]) ? synCanonical[text] : text
      });
      canonicalParts.push((!tokens[t].exact && synCanonical[text]) ? synCanonical[text] : text);
    }

    return {
      raw: String(rawQuery || "").trim(),
      normalized: norm,
      terms: terms,
      expandedGroups: expandedGroups,
      canonicalQuery: canonicalParts.join(" ")
    };
  }

  function contentType(raw) {
    var text = String(raw || "");
    if (/gamefreak_director_column|gamefreak_masuda_lineblog|gamefreak_legacy_blog|game freak 博客/i.test(text)) return "Game Freak 博客";
    if (/scan|扫描/i.test(text)) return "扫描翻译";
    if (/interview|访谈/i.test(text)) return "访谈翻译";
    if (/translation|翻译/i.test(text)) return "翻译";
    if (/document|文档/i.test(text)) return "文档";
    return text || "文章";
  }

  function depthBoost(item) {
    var type = contentType(item.type);
    if (type === "扫描翻译") return 18;
    if (type === "访谈翻译") return 16;
    if (type === "站主原创" || type === "文章") return 10;
    if (type === "文档") return 6;
    return 0; // Game Freak 博客 / short entries stay fair without drowning full interviews
  }

  function prepareItem(item) {
    if (item._s) return item._s;
    var titleN = normalizeText((item.title || "") + " " + (item.display_title || ""));
    var origN = normalizeText(item.original_title || "");
    var peopleN = normalizeText((item.people || []).join(" ") + " " + (item.people_aliases || []).join(" "));
    var worksN = normalizeText((item.works || []).join(" "));
    var tagsN = normalizeText(
      (item.tags || []).join(" ") + " " +
      (item.topics || []).join(" ") + " " +
      (item.categories || []).join(" ") + " " +
      (item.publication || "") + " " +
      (item.source || "") + " " +
      (item.issue || "")
    );
    var summaryN = normalizeText((item.dek || "") + " " + (item.excerpt || "") + " " + (item.body || ""));
    var metaN = normalizeText((item.date || "") + " " + (item.year || "") + " " + contentType(item.type));
    var allN = titleN + " " + origN + " " + peopleN + " " + worksN + " " + tagsN + " " + summaryN + " " + metaN;
    item._s = {
      urlKey: normalizeUrl(item.url),
      titleN: titleN,
      origN: origN,
      peopleN: peopleN,
      worksN: worksN,
      tagsN: tagsN,
      summaryN: summaryN,
      allN: allN
    };
    return item._s;
  }

  function groupMatchesField(group, fieldText) {
    if (!fieldText) return false;
    for (var i = 0; i < group.variants.length; i++) {
      if (fieldText.indexOf(group.variants[i]) !== -1) return true;
    }
    return false;
  }

  // Score one catalogue item against parsed query + optional Pagefind full-text hit
  function scoreItem(item, parsed, pfHit) {
    var s = prepareItem(item);
    var groups = parsed.expandedGroups;
    if (!groups.length) return { matched: true, matchedCount: 0, score: 0, fromPagefind: false };

    var score = 0;
    var matchedCount = 0;

    // Whole normalized phrase bonus in title / summary
    if (parsed.normalized.length >= 2) {
      if (s.titleN.indexOf(parsed.normalized) !== -1) score += 110;
      else if (s.origN.indexOf(parsed.normalized) !== -1) score += 70;
      else if (s.summaryN.indexOf(parsed.normalized) !== -1) score += 25;
    }

    for (var i = 0; i < groups.length; i++) {
      var g = groups[i];
      var termScore = 0;
      if (groupMatchesField(g, s.titleN)) termScore = Math.max(termScore, 100);
      if (groupMatchesField(g, s.peopleN) || groupMatchesField(g, s.worksN)) termScore = Math.max(termScore, 82);
      if (groupMatchesField(g, s.origN)) termScore = Math.max(termScore, 75);
      if (groupMatchesField(g, s.tagsN)) termScore = Math.max(termScore, 52);
      if (groupMatchesField(g, s.summaryN)) termScore = Math.max(termScore, 36);
      if (termScore === 0 && groupMatchesField(g, s.allN)) termScore = 24;

      if (termScore > 0) {
        matchedCount += 1;
        score += termScore;
      }
    }

    var fromPagefind = false;
    if (pfHit) {
      fromPagefind = true;
      // Pagefind verified full-text match across the full HTML body!
      score += 45 + Math.round((pfHit.score || 0) * 60);
      // If Pagefind matched all/body terms even when catalogue metadata didn't have the body text, count it as full match
      if (matchedCount < groups.length) {
        matchedCount = groups.length;
      }
    }

    var allMatched = matchedCount >= groups.length;
    if (matchedCount > 0) {
      score += depthBoost(item);
      if (item.hits) score += Math.min(8, Math.log10(item.hits + 1) * 3);
      // Slight recency tie-break (0..5)
      var yr = parseInt(item.year, 10);
      if (yr >= 1996 && yr <= 2035) score += ((yr - 1996) / 40) * 4;
    }

    return {
      matched: allMatched,
      matchedCount: matchedCount,
      score: score,
      fromPagefind: fromPagefind
    };
  }

  // Highlight matched terms in plain text (title or metadata excerpt)
  function highlightPlainText(text, parsed, maxLen) {
    var raw = String(text || "").trim();
    if (!raw) return "";
    if (!parsed || !parsed.expandedGroups.length) {
      return escapeHtml(maxLen && raw.length > maxLen ? raw.slice(0, maxLen) + "…" : raw);
    }

    // Collect match tokens sorted longest first
    var needles = [];
    var seen = Object.create(null);
    for (var i = 0; i < parsed.expandedGroups.length; i++) {
      var vars = parsed.expandedGroups[i].variants;
      for (var j = 0; j < vars.length; j++) {
        var v = vars[j];
        if (v && v.length >= 1 && !seen[v]) {
          seen[v] = true;
          needles.push(v);
        }
      }
    }
    needles.sort(function (a, b) { return b.length - a.length; });

    var normRaw = normalizeText(raw);
    var firstIdx = -1;
    for (var n = 0; n < needles.length; n++) {
      var idx = normRaw.indexOf(needles[n]);
      if (idx !== -1 && (firstIdx === -1 || idx < firstIdx)) firstIdx = idx;
    }

    var slice = raw;
    var prefix = "";
    var suffix = "";
    if (maxLen && raw.length > maxLen) {
      var start = firstIdx > 40 ? Math.max(0, firstIdx - 42) : 0;
      if (start > 0) prefix = "…";
      slice = raw.slice(start, start + maxLen);
      if (start + maxLen < raw.length) suffix = "…";
    }

    // Build highlight ranges using normalized string matching of equal character length
    var normSlice = normalizeText(slice);
    var hits = [];
    if (normSlice.length === slice.length) {
      for (var k = 0; k < needles.length; k++) {
        var needle = needles[k];
        if (needle.length < 2 && /^[a-z0-9]$/.test(needle)) continue;
        var pos = 0;
        while ((pos = normSlice.indexOf(needle, pos)) !== -1) {
          hits.push([pos, pos + needle.length]);
          pos += needle.length;
        }
      }
    } else {
      // Fallback regex on raw slice if length shifted
      var pattern = needles.filter(function (v) { return v.length >= 2 || /[\u4e00-\u9fff]/.test(v); }).slice(0, 12).map(escapeRegex).join("|");
      if (pattern) {
        var re = new RegExp(pattern, "gi");
        var m;
        while ((m = re.exec(slice)) !== null) {
          hits.push([m.index, m.index + m[0].length]);
          if (m[0].length === 0) break;
        }
      }
    }

    if (!hits.length) return prefix + escapeHtml(slice) + suffix;

    // Merge overlapping ranges
    hits.sort(function (a, b) { return a[0] - b[0] || b[1] - a[1]; });
    var merged = [hits[0]];
    for (var h = 1; h < hits.length; h++) {
      var prev = merged[merged.length - 1];
      if (hits[h][0] <= prev[1]) {
        prev[1] = Math.max(prev[1], hits[h][1]);
      } else {
        merged.push(hits[h]);
      }
    }

    var out = prefix;
    var cursor = 0;
    for (var r = 0; r < merged.length; r++) {
      var seg = merged[r];
      if (seg[0] > cursor) out += escapeHtml(slice.slice(cursor, seg[0]));
      out += "<mark>" + escapeHtml(slice.slice(seg[0], seg[1])) + "</mark>";
      cursor = seg[1];
    }
    if (cursor < slice.length) out += escapeHtml(slice.slice(cursor));
    return out + suffix;
  }

  // Match Entity Direct-Hit Cards (People / Works / Collections)
  function matchEntities(parsed, entities, counts) {
    if (!parsed || !parsed.terms.length || !entities) return [];
    var hits = [];
    var qNorm = parsed.normalized;
    var pCounts = (counts && counts.people) || Object.create(null);
    var wCounts = (counts && counts.works) || Object.create(null);
    var cCounts = (counts && counts.collections) || Object.create(null);

    function scoreName(name, aliases) {
      var nName = normalizeText(name);
      var all = [nName].concat((aliases || []).map(normalizeText));
      // Also check expanded query variants
      var queryVariants = [qNorm];
      for (var g = 0; g < parsed.expandedGroups.length; g++) {
        queryVariants = queryVariants.concat(parsed.expandedGroups[g].variants);
      }
      var best = 0;
      for (var i = 0; i < all.length; i++) {
        var candidate = all[i];
        if (!candidate) continue;
        if (candidate === qNorm) best = Math.max(best, 200);
        else if (candidate.indexOf(qNorm) === 0) best = Math.max(best, 150);
        else if (qNorm.length >= 2 && candidate.indexOf(qNorm) !== -1) best = Math.max(best, 110);
        else if (candidate.length >= 2 && qNorm.indexOf(candidate) !== -1) best = Math.max(best, 100);
        for (var j = 0; j < queryVariants.length; j++) {
          var qv = queryVariants[j];
          if (!qv || qv.length < 2) continue;
          if (candidate === qv) best = Math.max(best, 170);
          else if (candidate.indexOf(qv) !== -1) best = Math.max(best, 95);
        }
      }
      return best;
    }

    (entities.people || []).forEach(function (p) {
      var sc = scoreName(p.name, p.aliases);
      if (sc > 0) {
        var cnt = pCounts[p.name] || 0;
        if (cnt > 0 || p.url) {
          hits.push({
            kind: "person",
            label: p.name,
            sub: (p.aliases || []).slice(0, 2).join(" / "),
            url: p.url || "",
            filterParam: { person: p.name },
            avatar: p.avatar || "",
            count: cnt,
            score: sc + Math.min(25, Math.log10(cnt + 1) * 12)
          });
        }
      }
    });

    (entities.works || []).forEach(function (w) {
      var sc = scoreName(w.name, []);
      if (sc > 0) {
        var cnt = wCounts[w.name] || 0;
        if (cnt > 0) {
          hits.push({
            kind: "work",
            label: w.name,
            sub: "作品档案筛选",
            url: "",
            filterParam: { work: w.name },
            icon: w.icon || "",
            icon2: w.icon2 || "",
            color: w.color || "",
            color2: w.color2 || "",
            count: cnt,
            score: sc + Math.min(25, Math.log10(cnt + 1) * 12)
          });
        }
      }
    });

    (entities.collections || []).forEach(function (c) {
      var sc = scoreName(c.label, [c.key]);
      if (sc > 0) {
        var cnt = cCounts[c.key] || 0;
        hits.push({
          kind: "collection",
          label: c.label,
          sub: "专题合集",
          url: "",
          filterParam: { collection: c.key },
          count: cnt,
          score: sc + 15
        });
      }
    });

    (entities.topics || []).forEach(function (tp) {
      var sc = scoreName(tp.label, tp.aliases || []);
      if (sc > 0 && tp.url) {
        hits.push({
          kind: "topic",
          label: tp.label,
          sub: tp.sub || "开发史专题考证",
          url: tp.url,
          filterParam: {},
          count: tp.count || 0,
          score: sc + 22
        });
      }
    });

    (entities.pokemon || []).forEach(function (sp) {
      var sc = scoreName(sp.zh, sp.aliases || []);
      if (sc > 0 && sp.url) {
        hits.push({
          kind: "pokemon",
          ndex: sp.ndex,
          label: sp.zh + (sp.en && sp.en !== sp.zh ? " · " + sp.en : ""),
          labelEn: (sp.en || sp.zh) + (sp.ja ? " · " + sp.ja : ""),
          labelJa: (sp.ja || sp.zh) + (sp.en ? " · " + sp.en : ""),
          sub: sp.sub || ("#" + sp.ndex),
          url: sp.url,
          avatar: sp.sprite || "",
          filterParam: {},
          count: 0,
          score: sc + Math.min(20, (sp.count || 0) * 0.6)
        });
      }
    });

    hits.sort(function (a, b) { return b.score - a.score || b.count - a.count; });
    return hits.slice(0, 6);
  }

  function computeEntityCounts(items) {
    var people = Object.create(null);
    var works = Object.create(null);
    var collections = Object.create(null);
    (items || []).forEach(function (it) {
      (it.people || []).forEach(function (n) { people[n] = (people[n] || 0) + 1; });
      (it.works || []).forEach(function (w) { works[w] = (works[w] || 0) + 1; });
      (it.col || []).forEach(function (c) { collections[c] = (collections[c] || 0) + 1; });
    });
    return { people: people, works: works, collections: collections };
  }

  // Runtime loaders (cached singletons in browser)
  var state = {
    cataloguePromise: null,
    catalogueItems: null,
    catalogueByUrl: null,
    entityCounts: null,
    entitiesPromise: null,
    entitiesData: null,
    pagefindPromise: null,
    pagefindApi: null,
    pagefindUnavailable: false
  };

  function getConfig() {
    var cfg = (root && root.pokeamiceSearchConfig) || {};
    return {
      catalogueUrl: cfg.catalogueUrl || "/assets/js/catalogue.json",
      entitiesUrl: cfg.entitiesUrl || "/assets/js/search-entities.json",
      pagefindUrl: cfg.pagefindUrl || "/pagefind/pagefind.js",
      searchPageUrl: cfg.searchPageUrl || "/search/",
      peopleBase: cfg.peopleBase || (root && root.pokeamicePeopleBase) || "/people/"
    };
  }

  function loadCatalogue() {
    if (state.catalogueItems) return Promise.resolve(state.catalogueItems);
    if (state.cataloguePromise) return state.cataloguePromise;
    var cfg = getConfig();
    state.cataloguePromise = fetch(cfg.catalogueUrl, { credentials: "same-origin" })
      .then(function (r) {
        if (!r.ok) throw new Error("catalogue HTTP " + r.status);
        return r.json();
      })
      .then(function (data) {
        var arr = Array.isArray(data) ? data : [];
        var byUrl = new Map();
        for (var i = 0; i < arr.length; i++) {
          var s = prepareItem(arr[i]);
          if (s.urlKey) byUrl.set(s.urlKey, arr[i]);
        }
        state.catalogueItems = arr;
        state.catalogueByUrl = byUrl;
        state.entityCounts = computeEntityCounts(arr);
        return arr;
      })
      .catch(function (err) {
        state.cataloguePromise = null;
        throw err;
      });
    return state.cataloguePromise;
  }

  function loadEntities() {
    if (state.entitiesData) return Promise.resolve(state.entitiesData);
    if (state.entitiesPromise) return state.entitiesPromise;
    var cfg = getConfig();
    state.entitiesPromise = fetch(cfg.entitiesUrl, { credentials: "same-origin" })
      .then(function (r) {
        if (!r.ok) throw new Error("entities HTTP " + r.status);
        return r.json();
      })
      .then(function (data) {
        state.entitiesData = data || { people: [], works: [], collections: [] };
        registerEntitySynonyms(state.entitiesData);
        return state.entitiesData;
      })
      .catch(function () {
        state.entitiesPromise = null;
        return { people: [], works: [], collections: [] };
      });
    return state.entitiesPromise;
  }

  function loadPagefind() {
    if (state.pagefindApi) return Promise.resolve(state.pagefindApi);
    if (state.pagefindUnavailable) return Promise.resolve(null);
    if (state.pagefindPromise) return state.pagefindPromise;
    var cfg = getConfig();
    // Dynamic ESM import without bundler dependency
    try {
      state.pagefindPromise = (new Function("u", "return import(u)"))(cfg.pagefindUrl)
        .then(function (pf) {
          if (!pf || typeof pf.search !== "function") {
            state.pagefindUnavailable = true;
            return null;
          }
          var initRes = typeof pf.init === "function" ? pf.init() : Promise.resolve();
          return Promise.resolve(initRes).then(function () {
            state.pagefindApi = pf;
            return pf;
          });
        })
        .catch(function () {
          state.pagefindUnavailable = true;
          return null;
        });
    } catch (e) {
      state.pagefindUnavailable = true;
      state.pagefindPromise = Promise.resolve(null);
    }
    return state.pagefindPromise;
  }

  // Pinpoint the nearest #segment-N (or heading id) from Pagefind's d.anchors + d.locations
  function resolvePagefindAnchor(d) {
    var anchors = Array.isArray(d && d.anchors) ? d.anchors : [];
    var locs = Array.isArray(d && d.locations) && d.locations.length
      ? d.locations
      : (Array.isArray(d && d.weighted_locations) ? d.weighted_locations.map(function (w) { return w.location; }) : []);
    if (!anchors.length || !locs.length) return null;
    var firstLoc = locs[0];
    var bestSeg = null;
    var bestAny = null;
    for (var i = 0; i < anchors.length; i++) {
      var a = anchors[i];
      if (!a || !a.id || typeof a.location !== "number") continue;
      if (a.location <= firstLoc + 2) {
        bestAny = a.id;
        if (/^segment-\d+$/.test(a.id)) bestSeg = a.id;
      }
    }
    return bestSeg || bestAny;
  }

  function buildDeepResultUrl(baseUrl, rawQuery, anchorId, extraParams) {
    if (!baseUrl) return "";
    var cleanBase = String(baseUrl).replace(/#.*$/, "");
    var sep = cleanBase.indexOf("?") === -1 ? "?" : "&";
    var parts = [];
    if (extraParams) {
      Object.keys(extraParams).forEach(function (k) {
        if (extraParams[k] != null && extraParams[k] !== "") {
          parts.push(encodeURIComponent(k) + "=" + encodeURIComponent(extraParams[k]));
        }
      });
    }
    var q = String(rawQuery || "").trim();
    if (q) parts.push("find=" + encodeURIComponent(q.slice(0, 80)));
    var out = cleanBase + (parts.length ? sep + parts.join("&") : "");
    if (anchorId) out += "#" + anchorId;
    return out;
  }

  // Run Pagefind full-text query (canonical, normalized, AND literal raw query so Japanese Shinjitai/kana match .ed-orig)
  function queryPagefind(parsed, limit, editionFilter) {
    var maxItems = limit || 30;
    var edition = editionFilter === undefined ? "zh" : editionFilter;
    if (!parsed || !parsed.terms.length) return Promise.resolve(new Map());
    return loadPagefind().then(function (pf) {
      if (!pf) return new Map();
      var queries = [];
      var rawTrim = String(parsed.raw || "").trim();
      if (rawTrim && (/[\u3040-\u30ff]/.test(rawTrim) || rawTrim.toLowerCase() !== parsed.normalized)) {
        queries.push(rawTrim);
      }
      if (parsed.canonicalQuery && queries.indexOf(parsed.canonicalQuery) === -1) {
        queries.push(parsed.canonicalQuery);
      }
      if (parsed.normalized && queries.indexOf(parsed.normalized) === -1) {
        queries.push(parsed.normalized);
      }
      var compactCanon = parsed.canonicalQuery.replace(/宝可梦\s+/g, "").replace(/·/g, " ").trim();
      if (compactCanon && queries.indexOf(compactCanon) === -1) {
        queries.push(compactCanon);
      }

      var searchOpts = edition ? { filters: { edition: edition } } : undefined;

      return Promise.all(queries.slice(0, 4).map(function (qStr) {
        return (searchOpts ? pf.search(qStr, searchOpts) : pf.search(qStr)).catch(function () {
          // Graceful fallback if filter index was built without edition tags
          return searchOpts ? pf.search(qStr).catch(function () { return null; }) : null;
        });
      })).then(function (responses) {
        var bestById = new Map();
        responses.forEach(function (res, qIdx) {
          if (!res || !Array.isArray(res.results)) return;
          var weight = qIdx === 0 ? 1.0 : 0.94;
          res.results.slice(0, maxItems).forEach(function (r) {
            var prev = bestById.get(r.id);
            var sc = (typeof r.score === "number" ? r.score : 0.5) * weight;
            if (!prev || sc > prev.score) {
              bestById.set(r.id, { result: r, score: sc });
            }
          });
        });

        var topEntries = Array.from(bestById.values())
          .sort(function (a, b) { return b.score - a.score; })
          .slice(0, maxItems);

        return Promise.all(topEntries.map(function (entry) {
          return entry.result.data().then(function (d) {
            var anchorId = resolvePagefindAnchor(d);
            var segMatch = anchorId && /^segment-(\d+)$/.exec(anchorId);
            return {
              urlKey: normalizeUrl(d.url),
              url: d.url,
              title: (d.meta && d.meta.title) || "",
              meta: d.meta || {},
              anchorId: anchorId || "",
              segmentNum: segMatch ? segMatch[1] : "",
              excerptHtml: sanitizeSnippetHtml(d.excerpt || ""),
              score: entry.score
            };
          }).catch(function () { return null; });
        })).then(function (hydrated) {
          var map = new Map();
          hydrated.forEach(function (h) {
            if (!h || !h.urlKey) return;
            var existing = map.get(h.urlKey);
            if (!existing || h.score > existing.score) {
              map.set(h.urlKey, h);
            }
          });
          return map;
        });
      });
    });
  }

  function proofBucket(raw) {
    var v = String(raw || "");
    if (/master|professional|manual|verified|done|source-checked|human-checked/.test(v)) return "已校对";
    if (/pending|machine|deepseek|draft/.test(v)) return "初译待校";
    return "";
  }

  function langBucket(raw) {
    var v = String(raw || "").toLowerCase().trim();
    if (!v || v === "unknown") return "";
    if (v === "ja" || v.indexOf("ja-") === 0 || v === "japanese" || v === "日语") return "ja";
    if (v === "en" || v.indexOf("en-") === 0 || v === "english" || v === "英语") return "en";
    if (v === "zh" || v.indexOf("zh-") === 0 || v === "chinese" || v === "中文") return "zh";
    return "other";
  }

  function applyFacetFilters(item, filters) {
    if (!filters) return true;
    if (filters.person && !(item.people || []).includes(filters.person)) return false;
    if (filters.work && !(item.works || []).includes(filters.work)) return false;
    if (filters.year && String(item.year) !== String(filters.year)) return false;
    if (filters.source && String(item.source || "未注明来源") !== filters.source) return false;
    if (filters.type) {
      if (filters.type === "interview_and_scan") {
        var ct = contentType(item.type);
        if (ct !== "访谈翻译" && ct !== "扫描翻译") return false;
      } else if (filters.type === "notes_and_articles") {
        var ct2 = contentType(item.type);
        if (ct2 === "访谈翻译" || ct2 === "扫描翻译" || ct2 === "Game Freak 博客") return false;
      } else if (contentType(item.type) !== filters.type) {
        return false;
      }
    }
    if (filters.collection && !(item.col || []).includes(filters.collection)) return false;
    if (filters.proof && proofBucket(item.proof) !== filters.proof) return false;
    if (filters.lang && langBucket(item.lang) !== filters.lang) return false;
    return true;
  }

  // Synchronous fusion helper (also directly unit-testable!)
  function rankCatalogue(items, parsed, filters, pfMap) {
    var strict = [];
    var partial = [];
    var hasQuery = parsed && parsed.terms.length > 0;
    var pf = pfMap || new Map();

    for (var i = 0; i < items.length; i++) {
      var item = items[i];
      if (!applyFacetFilters(item, filters)) continue;
      if (!hasQuery) {
        strict.push({ item: item, score: 0, snippetHtml: "", fromPagefind: false });
        continue;
      }
      var s = prepareItem(item);
      var pfHit = pf.get(s.urlKey) || null;
      var sc = scoreItem(item, parsed, pfHit);
      if (sc.matched) {
        var anchorId = (pfHit && pfHit.anchorId) || "";
        var segNum = (pfHit && pfHit.segmentNum) || "";
        strict.push({
          item: item,
          score: sc.score,
          snippetHtml: (pfHit && pfHit.excerptHtml) || highlightPlainText(item.excerpt || item.dek || "", parsed, 150),
          fromPagefind: sc.fromPagefind,
          anchorId: anchorId,
          segmentNum: segNum,
          deepUrl: sc.fromPagefind ? buildDeepResultUrl(item.url, parsed.raw, anchorId) : item.url
        });
      } else if (sc.matchedCount > 0 && parsed.terms.length > 1) {
        partial.push({
          item: item,
          score: sc.score + sc.matchedCount * 20,
          matchedCount: sc.matchedCount,
          snippetHtml: highlightPlainText(item.excerpt || item.dek || "", parsed, 150),
          fromPagefind: false
        });
      }
    }

    var relaxed = false;
    var finalList = strict;
    if (hasQuery && strict.length === 0 && partial.length > 0) {
      relaxed = true;
      finalList = partial;
    }

    if (hasQuery) {
      finalList.sort(function (a, b) {
        return b.score - a.score || String(b.item.date || "").localeCompare(String(a.item.date || ""));
      });
    }

    return {
      results: finalList,
      relaxed: relaxed,
      usedPagefind: pf.size > 0
    };
  }

  // Full async hybrid search (entities + catalogue metadata + Pagefind full-text)
  function search(rawQuery, options) {
    var opts = options || {};
    var filters = opts.filters || null;
    var pfLimit = opts.pagefindLimit || 35;

    return Promise.all([loadCatalogue(), loadEntities()]).then(function (pair) {
      var items = pair[0];
      var entities = pair[1];
      var parsed = parseQuery(rawQuery);
      var entityHits = matchEntities(parsed, entities, state.entityCounts);

      if (!parsed.terms.length) {
        var base = rankCatalogue(items, parsed, filters, null);
        return {
          query: parsed,
          entities: [],
          results: base.results,
          relaxed: false,
          usedPagefind: false
        };
      }

      // Optional fast preview callback before Pagefind finishes
      if (typeof opts.onFastResults === "function") {
        var fast = rankCatalogue(items, parsed, filters, null);
        opts.onFastResults({
          query: parsed,
          entities: entityHits,
          results: fast.results,
          relaxed: fast.relaxed,
          usedPagefind: false,
          pendingFulltext: !state.pagefindUnavailable
        });
      }

      return queryPagefind(parsed, pfLimit, opts.edition === undefined ? "zh" : opts.edition).then(function (pfMap) {
        var fused = rankCatalogue(items, parsed, filters, pfMap);
        return {
          query: parsed,
          entities: entityHits,
          results: fused.results,
          relaxed: fused.relaxed,
          usedPagefind: fused.usedPagefind
        };
      });
    });
  }

  // Isolated edition full-text search for /en/* and /ja/* (with local metadata fallback if Pagefind is absent)
  function searchEdition(rawQuery, edition, options) {
    var opts = options || {};
    var ed = edition === "ja" ? "ja" : "en";
    var pfLimit = opts.pagefindLimit || 35;
    var parsed = parseQuery(rawQuery);
    if (!parsed.terms.length) {
      return Promise.resolve({ query: parsed, entities: [], results: [], relaxed: false, usedPagefind: false, edition: ed });
    }

    return Promise.all([loadEntities(), loadCatalogue().catch(function () { return []; }), queryPagefind(parsed, pfLimit, ed)]).then(function (triple) {
      var entities = triple[0];
      var items = triple[1] || [];
      var pfMap = triple[2] || new Map();
      var entityHits = matchEntities(parsed, entities, state.entityCounts).map(function (ent) {
        var copy = Object.assign({}, ent);
        if (ed === "en" && copy.labelEn) copy.label = copy.labelEn;
        if (ed === "ja" && copy.labelJa) copy.label = copy.labelJa;
        if (copy.url && copy.url.indexOf("/pokemon/") === 0) {
          copy.url = "/pokemon/?lang=" + ed + (copy.url.indexOf("#") !== -1 ? copy.url.slice(copy.url.indexOf("#")) : "");
        } else if (copy.url && copy.url.indexOf("/people/") === 0 && ed !== "zh") {
          copy.url = copy.url + "?lang=" + ed;
        }
        return copy;
      });

      var results = [];
      var seenUrls = new Set();

      pfMap.forEach(function (pfHit) {
        var cat = (state.catalogueByUrl && state.catalogueByUrl.get(pfHit.urlKey)) || null;
        var meta = pfHit.meta || {};
        var title, outlet, date, typeLabel, deepUrl;
        if (ed === "en") {
          var isLangEn = meta.en_mode === "lang";
          title = meta.en_title || (cat && cat.original_title) || pfHit.title;
          outlet = meta.outlet || (cat && (cat.publication || cat.source)) || "";
          date = meta.date || (cat && cat.date) || "";
          typeLabel = isLangEn ? "English Translation" : "English Original";
          deepUrl = buildDeepResultUrl(pfHit.url, parsed.raw, pfHit.anchorId, isLangEn ? { lang: "en" } : { view: "original" });
        } else {
          var isJaPage = meta.ja_mode === "ja_page" || String(pfHit.url || "").indexOf("/ja/") === 0;
          title = meta.ja_title || (cat && cat.original_title) || pfHit.title;
          outlet = meta.outlet || (cat && (cat.publication || cat.source)) || "";
          date = meta.date || (cat && cat.date) || "";
          typeLabel = isJaPage ? "日本語版（AI翻訳）" : "日本語原文";
          deepUrl = buildDeepResultUrl(pfHit.url, parsed.raw, pfHit.anchorId, isJaPage ? null : { view: "original" });
        }
        seenUrls.add(pfHit.urlKey);
        results.push({
          item: {
            url: pfHit.url,
            title: title,
            publication: outlet,
            date: date,
            type: typeLabel
          },
          typeLabel: typeLabel,
          score: pfHit.score * 100,
          snippetHtml: pfHit.excerptHtml,
          fromPagefind: true,
          anchorId: pfHit.anchorId,
          segmentNum: pfHit.segmentNum,
          deepUrl: deepUrl
        });
      });

      // Local fallback when Pagefind is unavailable (e.g. local jekyll serve without pagefind build)
      if (!results.length && items.length) {
        for (var i = 0; i < items.length; i++) {
          var it = items[i];
          var itLang = langBucket(it.lang);
          if (ed === "en" && itLang !== "en") continue;
          if (ed === "ja" && itLang !== "ja") continue;
          var sc = scoreItem(it, parsed, null);
          if (!sc.matched) continue;
          var uKey = normalizeUrl(it.url);
          if (seenUrls.has(uKey)) continue;
          seenUrls.add(uKey);
          results.push({
            item: {
              url: it.url,
              title: it.original_title || it.title,
              publication: it.publication || it.source || "",
              date: it.date || "",
              type: ed === "en" ? "English Original" : "日本語原文"
            },
            typeLabel: ed === "en" ? "English Original" : "日本語原文",
            score: sc.score,
            snippetHtml: highlightPlainText(it.excerpt || it.dek || "", parsed, 140),
            fromPagefind: false,
            anchorId: "",
            segmentNum: "",
            deepUrl: buildDeepResultUrl(it.url, parsed.raw, "", { view: "original" })
          });
        }
      }

      results.sort(function (a, b) {
        return b.score - a.score || String(b.item.date || "").localeCompare(String(a.item.date || ""));
      });

      return {
        query: parsed,
        entities: entityHits,
        results: results,
        relaxed: false,
        usedPagefind: pfMap.size > 0,
        edition: ed
      };
    });
  }

  function getRecentQueries() {
    try {
      var arr = JSON.parse(root.localStorage.getItem(RECENT_SEARCH_KEY) || "[]");
      return Array.isArray(arr) ? arr.slice(0, 6) : [];
    } catch (e) {
      return [];
    }
  }

  function saveRecentQuery(q) {
    var clean = String(q || "").trim();
    if (!clean || clean.length < 2) return;
    try {
      var list = getRecentQueries().filter(function (x) { return x !== clean; });
      list.unshift(clean);
      root.localStorage.setItem(RECENT_SEARCH_KEY, JSON.stringify(list.slice(0, 6)));
    } catch (e) { /* ignore storage errors */ }
  }

  function clearRecentQueries() {
    try { root.localStorage.removeItem(RECENT_SEARCH_KEY); } catch (e) { /* ignore */ }
  }

  // Classify a catalogue entry into recommendation feed pools:
  // A = deep interviews & media features (~58% of opening shelf)
  // B = magazine scans, original long analyses, articles/docs (~25%)
  // C = Game Freak blogs (~17% cap, never consecutive while A/B remain)
  function feedPoolOf(item) {
    var card = String(item.card || "");
    var type = contentType(item.type);
    if (card === "blog" || type === "Game Freak 博客") return "C";
    if (card === "interview" || card === "feature" || type === "访谈翻译" || type === "媒体专题") return "A";
    return "B";
  }

  function feedDepthBonus(item) {
    var card = String(item.card || "");
    var type = contentType(item.type);
    var bonus = 0;
    if (card === "blog" || type === "Game Freak 博客") bonus = 0;
    else if (card === "scan" || card === "feature" || type === "扫描翻译" || type === "媒体专题") bonus = 24;
    else if (card === "interview" || type === "访谈翻译" || type === "站主原创") bonus = 20;
    else bonus = 8;

    var pr = String(item.proof || "");
    if (/master|professional|manual|verified|done|source-checked|human-checked/.test(pr)) bonus += 4;
    if (item.source_record === true) bonus -= 10;
    return bonus;
  }

  // Depth-rebalanced recommendation order matching _includes/home-feed.html.
  // Supports optional kinship lead Set, deterministic feedSeed, and 3-pool interleaving
  // (interleave=true on unfiltered browse; false when user narrowed to a single type/blog).
  function buildBalancedFeed(entries, options) {
    var opts = options || {};
    var now = typeof opts.now === "number" ? opts.now : Date.now();
    var seed = typeof opts.seed === "number" ? opts.seed : 0;
    var lead = opts.lead instanceof Set ? opts.lead : new Set();
    var interleave = opts.interleave !== false;

    var scored = (entries || []).map(function (entry, i) {
      var it = entry && entry.item ? entry.item : entry;
      var age = (now - (Date.parse(it.date) || now)) / 86400000;
      var s = age < 8 ? 36 : age < 31 ? 28 : age < 91 ? 22 : age < 366 ? 15 : age < 1096 ? 10 : 5;
      var h = it.hits || 0;
      s += h >= 200 ? 28 : h >= 100 ? 24 : h >= 50 ? 20 : h >= 20 ? 14 : h >= 10 ? 9 : h >= 3 ? 4 : 0;
      s += feedDepthBonus(it);
      s += ((i * 104729 + seed * 7919) % 1009) % 23;
      if ((it.people || []).some(function (n) { return lead.has(n); }) || (it.works || []).some(function (n) { return lead.has(n); })) {
        s += 18;
      }
      return { entry: entry, item: it, score: s, pool: feedPoolOf(it) };
    });

    scored.sort(function (a, b) {
      return b.score - a.score || String(b.item.date || "").localeCompare(String(a.item.date || ""));
    });

    if (!interleave) {
      return scored.map(function (x) { return x.entry; });
    }

    var poolA = [];
    var poolB = [];
    var poolC = [];
    for (var j = 0; j < scored.length; j++) {
      if (scored[j].pool === "A") poolA.push(scored[j].entry);
      else if (scored[j].pool === "B") poolB.push(scored[j].entry);
      else poolC.push(scored[j].entry);
    }

    // Only interleave when there is real depth diversity (at least some A/B AND some C)
    if ((poolA.length + poolB.length) === 0 || poolC.length === 0) {
      return scored.map(function (x) { return x.entry; });
    }

    // Alternating 6-slot rhythm: [A,B,A,A,B,C] then [A,B,A,A,A,C]
    // -> every 12 cards: 7 A (58.3%), 3 B (25.0%), 2 C (16.7%); zero consecutive C while A/B last
    var rhythm = ["A", "B", "A", "A", "B", "C", "A", "B", "A", "A", "A", "C"];
    var ia = 0, ib = 0, ic = 0;
    var out = [];
    var step = 0;
    var total = scored.length;

    while (out.length < total) {
      var want = rhythm[step % rhythm.length];
      step += 1;
      var pick = null;
      if (want === "A") {
        if (ia < poolA.length) pick = poolA[ia++];
        else if (ib < poolB.length) pick = poolB[ib++];
        else if (ic < poolC.length) pick = poolC[ic++];
      } else if (want === "B") {
        if (ib < poolB.length) pick = poolB[ib++];
        else if (ia < poolA.length) pick = poolA[ia++];
        else if (ic < poolC.length) pick = poolC[ic++];
      } else {
        if (ic < poolC.length) pick = poolC[ic++];
        else if (ia < poolA.length) pick = poolA[ia++];
        else if (ib < poolB.length) pick = poolB[ib++];
      }
      if (pick) out.push(pick);
    }
    return out;
  }

  return {
    SUGGESTED_QUERIES: SUGGESTED_QUERIES,
    normalizeText: normalizeText,
    normalizeUrl: normalizeUrl,
    escapeHtml: escapeHtml,
    sanitizeSnippetHtml: sanitizeSnippetHtml,
    parseQuery: parseQuery,
    contentType: contentType,
    highlightPlainText: highlightPlainText,
    registerEntitySynonyms: registerEntitySynonyms,
    matchEntities: matchEntities,
    computeEntityCounts: computeEntityCounts,
    rankCatalogue: rankCatalogue,
    feedPoolOf: feedPoolOf,
    buildBalancedFeed: buildBalancedFeed,
    loadCatalogue: loadCatalogue,
    loadEntities: loadEntities,
    loadPagefind: loadPagefind,
    resolvePagefindAnchor: resolvePagefindAnchor,
    buildDeepResultUrl: buildDeepResultUrl,
    search: search,
    searchEdition: searchEdition,
    getConfig: getConfig,
    getRecentQueries: getRecentQueries,
    saveRecentQuery: saveRecentQuery,
    clearRecentQueries: clearRecentQueries
  };
});

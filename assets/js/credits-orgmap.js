/* 部门与职能图 on a game's staff-roll page (_layouts/credits-game.html): from
   assets/data/credits-orgmap/<game>.json (tools/build-atlas-pages.py).
   Supports zh / en / ja switching via window.pokeamiceRefLang() and pokeamice:ref-lang. */
(function () {
  "use strict";
  var root = document.querySelector("[data-orgmap]");
  if (!root) return;
  var stage = root.querySelector("[data-om-stage]");
  var panel = root.querySelector("[data-om-panel]");
  var bar = root.querySelector("[data-om-bar]");
  var data = null;
  var state = { view: "role", scope: "dev", cat: "", who: "", sel: -1 };

  var CATS = {
    en: { Dir: "Direction / Prod.", Plan: "Planning", Prog: "Programming", Art: "Art", Sound: "Sound", Mgmt: "Management", Debug: "Debug", Other: "Other", "Loc/QA": "Loc / QA", Thanks: "Special Thanks" },
    ja: { Dir: "ディレクター/制作", Plan: "企画", Prog: "プログラム", Art: "アート", Sound: "サウンド", Mgmt: "管理/進行", Debug: "デバッグ", Other: "その他", "Loc/QA": "ローカライズ/QA", Thanks: "スペシャルサンクス" }
  };
  var SCOPES = {
    en: { core: "Core Development", partner: "External Partners", asset: "Pokémon Assets", qa: "QA & Debug", localization: "Localization", production: "Production & Coord.", marketing: "Marketing Art", thanks: "Special Thanks", other: "Other" },
    ja: { core: "開発本体", partner: "外部協力", asset: "ポケモンアセット", qa: "QA・デバッグ", localization: "ローカライズ", production: "制作・進行", marketing: "宣伝アート", thanks: "スペシャルサンクス", other: "その他" }
  };
  var DOMS = {
    en: { "本地化":"Localization","测试 / QA":"QA","音乐音效":"Sound","宣传":"Marketing & PR","剧本 / 文本":"Scenario & Text","对战":"Battle","通信 / 网络":"Network","界面":"UI","地图 / 场景":"Map & Field","工具 / 管线":"Tools & Pipeline","图形技术":"Graphics Tech","AI":"AI","宝可梦资产":"Pokémon Asset","角色":"Character","动作":"Motion","建模":"Modeling","影像 / 演出":"Movie","特效":"VFX","事件":"Event","概念 / 插画":"Concept & Art","管理 / 协调":"Management","未归类":"Unclassified" },
    ja: { "本地化":"ローカライズ","测试 / QA":"QA・テスト","音乐音效":"サウンド","宣传":"宣伝・広報","剧本 / 文本":"シナリオ・テキスト","对战":"バトル","通信 / 网络":"通信・ネットワーク","界面":"UI","地图 / 场景":"マップ・フィールド","工具 / 管线":"ツール・パイプライン","图形技术":"グラフィックス技術","AI":"AI","宝可梦资产":"ポケモンアセット","角色":"キャラクター","动作":"モーション","建模":"モデリング","影像 / 演出":"ムービー・演出","特效":"エフェクト","事件":"イベント","概念 / 插画":"コンセプト・アート","管理 / 协调":"管理・進行","未归类":"未分類" }
  };
  var DEPT_SPECIAL = {
    "总监与负责人": { en: "Directors & Leads", ja: "ディレクター・責任者" },
    "总监/制作人": { en: "Direction / Prod.", ja: "ディレクター/制作" },
    "企划": { en: "Planning", ja: "企画" },
    "程序": { en: "Programming", ja: "プログラム" },
    "美术": { en: "Art", ja: "アート" },
    "音乐": { en: "Sound", ja: "サウンド" },
    "管理/协调": { en: "Management", ja: "管理/進行" },
    "调试": { en: "Debug", ja: "デバッグ" },
    "其他": { en: "Other", ja: "その他" },
    "本地化/海外QA": { en: "Loc / QA", ja: "ローカライズ/QA" },
    "特别感谢": { en: "Special Thanks", ja: "スペシャルサンクス" }
  };
  var UI = {
    zh: {
      groupBy: "怎么分", byDept: "按部门", byRole: "按职能",
      flat: "这部作品的名单没有部门层级，按职能分组。",
      scopeAria: "范围", scopeDev: "开发团队", scopeAll: "含本地化与鸣谢",
      legendAria: "只看一种职能", find: "找人", findPh: "姓名或罗马字",
      defaultScope: "开发本体", emptyStage: "这个范围里没有区块。",
      coUnit: " 家", peopleUnit: " 人",
      rank: function (r) { return r >= 3 ? "总监级" : r === 2 ? "部门负责人" : "Lead"; },
      onlyCo: function (n) { return "这一块只列了公司名（" + n + " 家）。"; },
      locate: "在下面的名单里定位 ↓",
      seatsHead: function (w, n) { return "「" + w + "」在这一作的 " + n + " 个位置"; },
      notFoundHead: function (w) { return "没找到「" + w + "」"; },
      notFoundHint: "换成罗马字试试，或者打开「含本地化与鸣谢」。",
      howHead: "怎么看",
      howDept: "每一块是一个部门，",
      howRole: "每一块是一种职能，",
      howTail: "块越大人越多；里面的小格是名单上的一个区块，颜色是职能。点一格看这一组的人，「找人」看一个人坐在哪几格。",
      sum: function (tot, big) { return tot + " 人次" + (big.length ? "，最大的几块：" + big.join("、") : "") + "。"; },
      note: "人次按区块算：一个人在两个区块里署名，就算两次。这是名单呈现的结构，不是正式的组织架构图。",
      fail: "组织图读取失败，请刷新重试。"
    },
    en: {
      groupBy: "Group by", byDept: "By department", byRole: "By discipline",
      flat: "This credits roll has no department hierarchy; tiles are grouped by discipline.",
      scopeAria: "Scope", scopeDev: "Core team", scopeAll: "Incl. Loc & Thanks",
      legendAria: "Filter by discipline", find: "Find", findPh: "Name or romanization",
      defaultScope: "Core Development", emptyStage: "No sections in this scope.",
      coUnit: " studios", peopleUnit: " entries",
      rank: function (r) { return r >= 3 ? "Director+" : r === 2 ? "Section Dir." : "Lead"; },
      onlyCo: function (n) { return "This section lists company credits only (" + n + ")."; },
      locate: "Jump to section in roll ↓",
      seatsHead: function (w, n) { return n + (n === 1 ? " credit for " : " credits for ") + "“" + w + "”"; },
      notFoundHead: function (w) { return "No match for “" + w + "”"; },
      notFoundHint: "Try romanized spelling, or switch to “Incl. Loc & Thanks.”",
      howHead: "How to read",
      howDept: "Each block is a department; ",
      howRole: "Each block is a discipline; ",
      howTail: "larger blocks mean more credits. Inner tiles represent credit sections colored by discipline. Click a tile to inspect its staff, or use Find to highlight all seats held by one person.",
      sum: function (tot, big) { return tot + " credit seats" + (big.length ? "; largest blocks: " + big.join(", ") : "") + "."; },
      note: "Seats count per section: a person credited in two sections is counted twice. Reflects the credits layout rather than an official org chart.",
      fail: "Failed to load org map. Please refresh."
    },
    ja: {
      groupBy: "表示単位", byDept: "部門別", byRole: "職種別",
      flat: "この作品のクレジットには部門階層がないため、職種別にまとめています。",
      scopeAria: "範囲", scopeDev: "開発チーム", scopeAll: "ローカライズ・謝辞含む",
      legendAria: "職種で絞り込む", find: "検索", findPh: "氏名・ローマ字",
      defaultScope: "開発本体", emptyStage: "この範囲に該当セクションはありません。",
      coUnit: " 社", peopleUnit: " 名",
      rank: function (r) { return r >= 3 ? "ディレクター級" : r === 2 ? "部門責任者" : "Lead"; },
      onlyCo: function (n) { return "このセクションは企業名のみ記載（" + n + " 社）。"; },
      locate: "下のスタッフロールで位置を表示 ↓",
      seatsHead: function (w, n) { return "「" + w + "」の本作クレジット（" + n + " 箇所）"; },
      notFoundHead: function (w) { return "「" + w + "」は見つかりませんでした"; },
      notFoundHint: "ローマ字表記で試すか、「ローカライズ・謝辞含む」に切り替えてください。",
      howHead: "見方",
      howDept: "各ブロックは部門別、",
      howRole: "各ブロックは職種別で、",
      howTail: "大きいほど人数が多く、タイル色は職種を示します。タイルを押すとメンバー一覧を表示、「検索」で特定人物の担当箇所を強調します。",
      sum: function (tot, big) { return "延べ " + tot + " 名" + (big.length ? "（上位：" + big.join("、") + "）" : "") + "。"; },
      note: "複数セクションに重複記載された人物はそれぞれ計上しています。公式組織図ではなくクレジット構造の可視化です。",
      fail: "組織マップの読み込みに失敗しました。再読み込みしてください。"
    }
  };

  function lang() { return window.pokeamiceRefLang ? window.pokeamiceRefLang() : "zh"; }
  function ui() { return UI[lang()] || UI.zh; }
  function esc(v) { return String(v == null ? "" : v).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function catLabel(c) {
    var l = lang();
    if (CATS[l] && CATS[l][c]) return CATS[l][c];
    var x = data.cats.find(function (p) { return p[0] === c; });
    return x ? x[1] : c;
  }
  function scopeLabel(s) {
    var l = lang();
    if (!s) return ui().defaultScope;
    return (SCOPES[l] && SCOPES[l][s]) || data.scopes[s] || s;
  }
  function domLabel(d) {
    var l = lang();
    return (DOMS[l] && DOMS[l][d]) || d;
  }
  function blockLabel(b) {
    var l = lang();
    if (DEPT_SPECIAL[b.l] && DEPT_SPECIAL[b.l][l]) return DEPT_SPECIAL[b.l][l];
    return b.l;
  }
  function inScope(t) { return state.scope === "all" || t.k === "dev"; }
  function holds(t, q) {
    if (!q) return false;
    return t.m.some(function (m) { return String(m[0]).toLowerCase().indexOf(q) >= 0 || String(m[3]).toLowerCase().indexOf(q) >= 0; });
  }
  function tileName(t) {
    var l = lang();
    if (l === "en") return t.l;
    if (l === "ja") return t.j ? t.j.split(" / ").pop() : t.l;
    return t.z || t.l;
  }
  function personDisplay(m) {
    var l = lang();
    if (l === "en") return { main: m[3] || m[0], sub: m[0] && m[0] !== m[3] ? m[0] : "" };
    return { main: m[0], sub: m[3] && m[3] !== m[0] ? m[3] : "" };
  }

  function blocks() {
    var list = state.view === "dept" && data.dept.length ? data.dept : data.role.map(function (r) { return { l: catLabel(r.c), z: "", s: "", o: [], n: r.n, t: r.t, c: r.c }; });
    return list.map(function (b) {
      var ids = b.t.filter(function (i) { return inScope(data.tiles[i]); });
      var n = ids.reduce(function (a, i) { return a + data.tiles[i].n; }, 0);
      return { b: b, ids: ids, n: n };
    }).filter(function (x) { return x.ids.length; });
  }

  function renderBar() {
    var u = ui();
    var cats = {};
    data.tiles.forEach(function (t) { if (inScope(t)) cats[t.c] = (cats[t.c] || 0) + t.n; });
    var views = data.nested
      ? "<div class='om-seg' role='group' aria-label='" + esc(u.groupBy) + "'><button type='button' data-om-view='dept' aria-pressed='" + (state.view === "dept" ? "true" : "false") + "'" + (state.view === "dept" ? " class='is-on'" : "") + ">" + esc(u.byDept) + "</button><button type='button' data-om-view='role' aria-pressed='" + (state.view === "role" ? "true" : "false") + "'" + (state.view === "role" ? " class='is-on'" : "") + ">" + esc(u.byRole) + "</button></div>"
      : "<p class='om-flat'>" + esc(u.flat) + "</p>";
    var scope = "<div class='om-seg' role='group' aria-label='" + esc(u.scopeAria) + "'><button type='button' data-om-scope='dev' aria-pressed='" + (state.scope === "dev" ? "true" : "false") + "'" + (state.scope === "dev" ? " class='is-on'" : "") + ">" + esc(u.scopeDev) + "</button><button type='button' data-om-scope='all' aria-pressed='" + (state.scope === "all" ? "true" : "false") + "'" + (state.scope === "all" ? " class='is-on'" : "") + ">" + esc(u.scopeAll) + "</button></div>";
    var legend = "<div class='om-legend' role='group' aria-label='" + esc(u.legendAria) + "'>" + data.cats.filter(function (c) { return cats[c[0]]; }).map(function (c) {
      return "<button type='button' class='cat-" + esc(c[0]) + (state.cat === c[0] ? " is-on" : "") + "' aria-pressed='" + (state.cat === c[0] ? "true" : "false") + "' data-om-cat='" + esc(c[0]) + "'>" + esc(catLabel(c[0])) + " <b>" + cats[c[0]] + "</b></button>";
    }).join("") + "</div>";
    var names = {};
    data.tiles.forEach(function (t) { if (inScope(t)) t.m.forEach(function (m) { names[lang() === "en" ? (m[3] || m[0]) : m[0]] = 1; }); });
    var find = "<label class='om-find'><span>" + esc(u.find) + "</span><input type='search' list='om-names' placeholder='" + esc(u.findPh) + "' value='" + esc(state.who) + "' data-om-find><datalist id='om-names'>" +
      Object.keys(names).sort().map(function (n) { return "<option value='" + esc(n) + "'>"; }).join("") + "</datalist></label>";
    bar.innerHTML = "<div class='om-row'>" + views + scope + find + "</div>" + legend;
  }

  function renderStage() {
    var u = ui(), l = lang(), q = state.who.trim().toLowerCase();
    var lastScope = null;
    var html = "";
    blocks().forEach(function (x) {
      var b = x.b;
      if (state.view === "dept" && data.dept.length && b.s !== lastScope) {
        if (lastScope !== null) html += "</div>";
        html += "<div class='om-group'><h4>" + esc(scopeLabel(b.s)) + "</h4>";
        lastScope = b.s;
      }
      var org = b.o && b.o.length && !(b.o.length === 1 && b.o[0] === "Game Freak") ? "<em>" + esc(b.o.join(" · ")) + "</em>" : "";
      var subZh = l === "zh" && b.z ? "<small>" + esc(b.z) + "</small>" : "";
      html += "<section class='om-block' style='flex-basis:" + Math.round(140 + Math.sqrt(x.n) * 26) + "px'>" +
        "<header><b>" + esc(blockLabel(b)) + "</b>" + subZh + org + "<span>" + x.n + "</span></header><div class='om-tiles'>" +
        x.ids.map(function (i) {
          var t = data.tiles[i];
          var cls = "om-tile cat-" + t.c;
          if (state.cat && t.c !== state.cat) cls += " is-dim";
          if (q) cls += holds(t, q) ? " is-hit" : " is-dim";
          if (state.sel === i) cls += " is-sel";
          var leads = t.m.filter(function (m) { return m[2] >= 1; }).slice(0, 2).map(function (m) { return personDisplay(m).main; });
          var tip = t.p + (l === "zh" && t.z ? "（" + t.z + "）" : "") + " · " + t.n + u.peopleUnit + (leads.length ? " · " + leads.join(l === "en" ? ", " : "、") : "");
          return "<button type='button' class='" + cls + "' style='flex-grow:" + Math.max(1, t.n) + "' data-om-tile='" + i + "' title='" + esc(tip) + "'>" +
            "<span>" + esc(tileName(t)) + "</span><b>" + (t.n || (t.co ? t.co + u.coUnit : "")) + "</b></button>";
        }).join("") + "</div></section>";
    });
    if (lastScope !== null) html += "</div>";
    stage.innerHTML = html || "<p class='om-empty'>" + esc(u.emptyStage) + "</p>";
  }

  function person(m) {
    var u = ui(), d = personDisplay(m);
    var name = m[1] ? "<a href='/people/" + esc(m[1]) + "/'>" + esc(d.main) + "</a>" : esc(d.main);
    return "<li" + (m[2] >= 1 ? " class='is-lead'" : "") + ">" + name + (d.sub ? "<small>" + esc(d.sub) + "</small>" : "") + (m[2] >= 1 ? "<i>" + esc(u.rank(m[2])) + "</i>" : "") + "</li>";
  }

  function renderPanel() {
    var u = ui(), l = lang(), q = state.who.trim().toLowerCase();
    if (state.sel >= 0) {
      var t = data.tiles[state.sel];
      panel.innerHTML = "<h4>" + esc(tileName(t)) + "</h4><p class='om-path'>" + esc(t.p) + (t.j ? "<br>" + esc(t.j) : "") + "</p>" +
        "<p class='om-tags'><i class='cat-" + esc(t.c) + "'>" + esc(catLabel(t.c)) + "</i>" + (t.d ? "<em>" + esc(domLabel(t.d)) + "</em>" : "") + "<b>" + t.n + esc(u.peopleUnit) + "</b>" + (t.o ? " · " + esc(t.o) : "") + "</p>" +
        (t.m.length ? "<ul class='om-people'>" + t.m.map(person).join("") + "</ul>" : "<p class='om-empty'>" + esc(u.onlyCo(t.co)) + "</p>") +
        "<p class='om-links'><button type='button' data-om-locate='" + state.sel + "'>" + esc(u.locate) + "</button></p>";
      return;
    }
    if (q) {
      var seats = [];
      data.tiles.forEach(function (t, i) { if (inScope(t) && holds(t, q)) seats.push(i); });
      panel.innerHTML = seats.length
        ? "<h4>" + esc(u.seatsHead(state.who, seats.length)) + "</h4><ul class='om-seats'>" + seats.map(function (i) {
            var t = data.tiles[i];
            return "<li><button type='button' data-om-tile='" + i + "'><i class='cat-" + esc(t.c) + "'></i>" + esc(tileName(t)) + "<small>" + esc(t.p) + "</small></button></li>";
          }).join("") + "</ul>"
        : "<h4>" + esc(u.notFoundHead(state.who)) + "</h4><p>" + esc(u.notFoundHint) + "</p>";
      return;
    }
    var bl = blocks();
    var total = bl.reduce(function (a, x) { return a + x.n; }, 0);
    var biggest = bl.slice().sort(function (a, b) { return b.n - a.n; }).slice(0, 4).map(function (x) {
      return esc(blockLabel(x.b)) + (l === "zh" && x.b.z ? "（" + esc(x.b.z) + "）" : "") + " " + x.n;
    });
    panel.innerHTML = "<h4>" + esc(u.howHead) + "</h4><p>" + esc((state.view === "dept" && data.dept.length ? u.howDept : u.howRole) + u.howTail) + "</p>" +
      "<p class='om-sum'>" + u.sum(total, biggest) + "</p>" +
      "<p class='om-note'>" + esc(u.note) + "</p>";
  }

  function render() { renderBar(); renderStage(); renderPanel(); }

  root.addEventListener("click", function (e) {
    var el = e.target.closest ? e.target.closest("button") : null;
    if (!el || !root.contains(el)) return;
    if (el.hasAttribute("data-om-view")) { state.view = el.getAttribute("data-om-view"); state.sel = -1; render(); }
    else if (el.hasAttribute("data-om-scope")) { state.scope = el.getAttribute("data-om-scope"); state.sel = -1; render(); }
    else if (el.hasAttribute("data-om-cat")) { var c = el.getAttribute("data-om-cat"); state.cat = state.cat === c ? "" : c; renderBar(); renderStage(); }
    else if (el.hasAttribute("data-om-tile")) {
      var i = parseInt(el.getAttribute("data-om-tile"), 10);
      state.sel = state.sel === i ? -1 : i;
      renderStage(); renderPanel();
      if (state.sel >= 0 && window.matchMedia && window.matchMedia("(max-width: 900px)").matches) panel.scrollIntoView({ behavior: "smooth", block: "nearest" });
    } else if (el.hasAttribute("data-om-locate")) {
      var t = data.tiles[parseInt(el.getAttribute("data-om-locate"), 10)];
      var heads = Array.prototype.slice.call(document.querySelectorAll(".credits__roll h3"));
      var h = heads.find(function (x) { return x.textContent.trim().indexOf(t.p) === 0; }) || heads.find(function (x) { return x.textContent.indexOf(t.l) >= 0; });
      if (h) { h.scrollIntoView({ behavior: "smooth", block: "start" }); h.classList.add("om-flash"); setTimeout(function () { h.classList.remove("om-flash"); }, 2200); }
    }
  });
  var findTimer = 0;
  root.addEventListener("input", function (e) {
    if (!e.target.hasAttribute || !e.target.hasAttribute("data-om-find")) return;
    clearTimeout(findTimer);
    var v = e.target.value;
    findTimer = setTimeout(function () { state.who = v; state.sel = -1; renderStage(); renderPanel(); }, 150);
  });
  window.addEventListener("pokeamice:ref-lang", function () { if (data) render(); });

  fetch(root.getAttribute("data-src"), { credentials: "same-origin" }).then(function (r) {
    if (!r.ok) throw new Error(String(r.status));
    return r.json();
  }).then(function (d) {
    data = d;
    state.view = d.nested && d.dept.length ? "dept" : "role";
    render();
  }).catch(function () { stage.innerHTML = "<p class='om-empty'>" + esc(ui().fail) + "</p>"; });
})();

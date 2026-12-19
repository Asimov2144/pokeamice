/* 各作团队按职能 on /credits/ (_layouts/credits-index.html): one bar per game, its development team
   split by each person's main 职能 (assets/data/credits-orgmap/index.json, from tools/build-atlas-pages.py -
   the same 主职 the game pages' Development Atlas counts). 人数 draws every bar against the biggest team,
   so the growth shows; 比例 draws each at full width, so the mix shows. A bar opens the game's org map.
   Supports zh / en / ja switching via window.pokeamiceRefLang() and pokeamice:ref-lang. */
(function () {
  "use strict";
  var root = document.querySelector("[data-credits-roles]");
  if (!root) return;
  var list = root.querySelector("[data-cr-list]");
  var legend = root.querySelector("[data-cr-legend]");
  var state = { mode: "count", spin: false };
  var data = null;
  var DEV = ["Dir", "Plan", "Prog", "Art", "Sound", "Mgmt", "Debug", "Other"];
  var CATS = {
    en: { Dir: "Direction / Prod.", Plan: "Planning", Prog: "Programming", Art: "Art", Sound: "Sound", Mgmt: "Management", Debug: "Debug", Other: "Other", "Loc/QA": "Loc / QA", Thanks: "Special Thanks" },
    ja: { Dir: "ディレクター/制作", Plan: "企画", Prog: "プログラム", Art: "アート", Sound: "サウンド", Mgmt: "管理/進行", Debug: "デバッグ", Other: "その他", "Loc/QA": "ローカライズ/QA", Thanks: "スペシャルサンクス" }
  };

  function lang() { return window.pokeamiceRefLang ? window.pokeamiceRefLang() : "zh"; }
  function esc(v) { return String(v == null ? "" : v).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function catLabel(c, zhMap) {
    var l = lang();
    return (CATS[l] && CATS[l][c]) || zhMap[c] || c;
  }
  function gameTitle(g) {
    var l = lang();
    var m = window.__paCreditsTitles && window.__paCreditsTitles[g.slug];
    return (m && m[l]) || g.title;
  }

  function render() {
    var l = lang();
    var zh = {};
    data.cats.forEach(function (c) { zh[c[0]] = c[1]; });
    var games = data.games.filter(function (g) { return g.dev > 0 && (state.spin || g.core); });
    var max = games.reduce(function (m, g) { return Math.max(m, g.dev); }, 1);
    var nestedBadge = l === "en" ? " <em>Depts</em>" : (l === "ja" ? " <em>部門あり</em>" : " <em>有部门</em>");
    legend.innerHTML = DEV.filter(function (c) { return games.some(function (g) { return g.roles[c]; }); }).map(function (c) {
      return "<span><i class='cat-" + c + "'></i>" + esc(catLabel(c, zh)) + "</span>";
    }).join("");
    list.innerHTML = games.map(function (g) {
      var width = state.mode === "count" ? Math.max(2, g.dev / max * 100) : 100;
      var segs = DEV.filter(function (c) { return g.roles[c]; }).map(function (c) {
        var n = g.roles[c];
        var pct = Math.round(n / g.dev * 100);
        var tip = l === "en" ? (catLabel(c, zh) + ": " + n + " (" + pct + "%)")
                : (l === "ja" ? (catLabel(c, zh) + " " + n + "名（" + pct + "%）")
                : (zh[c] + " " + n + " 人（" + pct + "%）"));
        return "<i class='cat-" + c + "' style='flex-grow:" + n + "' title='" + esc(tip) + "'>" + (n / g.dev >= 0.12 && (state.mode !== "count" || g.dev / max > 0.25) ? n : "") + "</i>";
      }).join("");
      return "<a class='cr-row" + (g.core ? "" : " is-spin") + "' href='/credits/" + esc(g.slug) + "/#orgmap'><span class='cr-year'>" + g.year + "</span><span class='cr-title'>" + esc(gameTitle(g)) + (g.nested ? nestedBadge : "") + "</span>" +
        "<span class='cr-bar'><span class='cr-fill' style='width:" + width.toFixed(1) + "%'>" + segs + "</span></span><b>" + g.dev + "</b></a>";
    }).join("");
    root.querySelectorAll("[data-cr-mode]").forEach(function (b) {
      var on = b.getAttribute("data-cr-mode") === state.mode;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    root.querySelectorAll("[data-cr-spin]").forEach(function (b) {
      var on = (b.getAttribute("data-cr-spin") === "1") === state.spin;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  root.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("button") : null;
    if (!b) return;
    if (b.hasAttribute("data-cr-mode")) state.mode = b.getAttribute("data-cr-mode");
    if (b.hasAttribute("data-cr-spin")) state.spin = b.getAttribute("data-cr-spin") === "1";
    if (data) render();
  });
  window.addEventListener("pokeamice:ref-lang", function () { if (data) render(); });

  fetch(root.getAttribute("data-src"), { credentials: "same-origin" }).then(function (r) {
    if (!r.ok) throw new Error(String(r.status));
    return r.json();
  }).then(function (d) { data = d; render(); }).catch(function () {
    var l = lang();
    var msg = l === "en" ? "Failed to load data. Please refresh." : (l === "ja" ? "データの読み込みに失敗しました。再読み込みしてください。" : "读取失败，请刷新重试。");
    list.innerHTML = "<p class='om-empty'>" + msg + "</p>";
  });
})();

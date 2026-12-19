/* The English and Japanese home pages (_layouts/language-home.html): the tabs, and the cards narrowed by text,
   year, person, game and outlet, searched, sorted and shuffled. Every card is in the page, so this only picks
   and orders what is there; the Chinese home does the same over its whole catalogue (catalogue.js). */
(function () {
  "use strict";

  function init() {
    var list = document.getElementById("list"), board = document.querySelector(".home-dashboard");
    if (!list || !board) return;
    var $ = function (id) { return document.getElementById(id); };
    var all = function (sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); };
    var query = $("lhQuery"), outlet = $("lhOutlet"), sort = $("lhSort"), more = $("lhMore"), status = $("lhStatus");
    var cards = Array.prototype.slice.call(list.children), order = cards.slice();
    var PAGE = parseInt(list.dataset.pageSize, 10), shown = PAGE, pick = {};
    var full = document.querySelector("[data-lh-full]"), fullUrl = full && full.getAttribute("href");
    var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var narrow = function () { return window.matchMedia("(max-width: 900px)").matches; };

    // ---- tabs ----
    var tabs = all(".home-section-switcher .home-nav-link"), sections = all(".home-section");
    var at = 0;
    function open(id, target) {
      var next = sections.findIndex(function (s) { return s.id === id; });
      if (next < 0) next = 0;
      board.classList.toggle("is-switching-back", next < at);
      at = next;
      sections.forEach(function (s, i) {
        s.classList.toggle("is-active", i === next);
        s.setAttribute("aria-hidden", String(i !== next));
        if (i === next && !target) s.scrollTop = 0;
      });
      tabs.forEach(function (a) {
        var on = a.getAttribute("href") === "#" + sections[next].id;
        a.classList.toggle("active", on);
        if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
      });
      document.body.classList.toggle("home-focus", next !== 0);
      if (next === 0) masonry();
      if (target) target.scrollIntoView({ behavior: still ? "auto" : "smooth", block: "start" });
      else window.scrollTo(0, 0); // a tab opens at its top, with the masthead in view
    }
    // an address may name a tab or anything inside one (/ja/#operator, /en/#era-2019)
    function follow() {
      var id = decodeURIComponent(location.hash.slice(1));
      var el = id && $(id), section = el && el.closest(".home-section");
      open(section ? section.id : "overview", section && section !== el ? el : null);
    }
    function go(hash) {
      board.classList.add("is-ready"); // the slide-in belongs to a switch the reader made
      if (location.hash !== hash) history.pushState(null, "", hash);
      follow();
    }
    window.addEventListener("popstate", follow);
    window.addEventListener("hashchange", follow);
    // the browser goes to the address's own anchor once the page is in: a tab's is the top of the page
    window.addEventListener("load", function () { if (sections.some(function (s) { return "#" + s.id === location.hash; })) window.scrollTo(0, 0); });

    // ---- the cards ----
    var frame = 0;
    function masonry() {
      if (frame) return;
      frame = requestAnimationFrame(function () {
        frame = 0;
        if (!list.clientWidth) return;
        var many = getComputedStyle(list).gridTemplateColumns.split(" ").length > 1;
        list.classList.toggle("is-masonry", many);
        Array.prototype.forEach.call(list.children, function (c) {
          c.style.gridRowEnd = many ? "span " + Math.ceil((c.getBoundingClientRect().height + 8) / 4) : "";
        });
      });
    }
    function has(card, key, value) { return (card.getAttribute("data-" + key) || "").split("|").indexOf(value) >= 0; }
    function fold(text) { return text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").normalize("NFC").toLowerCase(); }
    var text = new Map();
    function words(card) {
      if (!text.has(card)) text.set(card, fold(card.textContent + " " + card.dataset.find + " " + card.dataset.pbLead));
      return text.get(card);
    }

    function draw() {
      var terms = fold(query.value).split(/\s+/).filter(Boolean), src = outlet.value;
      var hits = order.filter(function (c) {
        return Object.keys(pick).every(function (k) { return has(c, k, pick[k]); }) && (!src || c.dataset.src === src) &&
          terms.every(function (w) { return words(c).indexOf(w) >= 0; });
      });
      list.textContent = "";
      hits.slice(0, shown).forEach(function (c) { c.classList.remove("lh-later"); list.appendChild(c); });
      if (!hits.length) {
        var none = document.createElement("p");
        none.className = "search-lab__empty";
        none.textContent = list.dataset.empty;
        list.appendChild(none);
      }
      more.hidden = hits.length <= shown;
      status.textContent = list.dataset.status.replace("%n%", Math.min(shown, hits.length)).replace("%t%", hits.length);

      all("[data-dim]").forEach(function (b) {
        var on = pick[b.dataset.dim] === b.dataset.value;
        b.classList.toggle("is-on", on);
        if (b.tagName === "BUTTON") b.setAttribute("aria-pressed", String(on));
      });
      all("[data-val]").forEach(function (v) {
        var key = v.dataset.val, value = pick[key] || "";
        var button = value && document.querySelector('.fbar [data-dim="' + key + '"][data-value="' + CSS.escape(value) + '"]');
        var name = button && key !== "year" && button.querySelector("span");
        v.textContent = name ? name.textContent : key === "who" && value ? nameOf(value) : value;
        v.closest(".fbar__item").classList.toggle("is-set", !!value);
      });
      var any = terms.length > 0 || !!src || Object.keys(pick).length > 0;
      all("[data-lh-any]").forEach(function (b) { b.hidden = !any; });
      if (full) full.href = fullUrl + (query.value.trim() ? "?q=" + encodeURIComponent(query.value.trim()) : "");
      scheduleFulltextSearch(query.value.trim());
      masonry();
    }

    // Live isolated Pagefind full-text matches on /en/ and /ja/ home pages
    var ftBox = null, ftTimer = null, ftSeq = 0;
    function ensureFtBox() {
      if (ftBox) return ftBox;
      ftBox = document.createElement("div");
      ftBox.className = "lh-fulltext";
      ftBox.hidden = true;
      list.parentNode.insertBefore(ftBox, list);
      return ftBox;
    }
    function scheduleFulltextSearch(rawQ) {
      clearTimeout(ftTimer);
      var pageEd = String(document.documentElement.lang || "").toLowerCase().indexOf("ja") === 0 ? "ja" : "en";
      if (!rawQ || rawQ.length < 2 || !window.PokeAmiceSearch || typeof window.PokeAmiceSearch.searchEdition !== "function") {
        if (ftBox) { ftBox.hidden = true; ftBox.innerHTML = ""; }
        return;
      }
      var mySeq = ++ftSeq;
      ftTimer = setTimeout(function () {
        window.PokeAmiceSearch.searchEdition(rawQ, pageEd, { pagefindLimit: 8 }).then(function (payload) {
          if (mySeq !== ftSeq) return;
          var hits = (payload && payload.results) ? payload.results.filter(function (r) { return r.fromPagefind && r.snippetHtml; }).slice(0, 6) : [];
          var box = ensureFtBox();
          if (!hits.length) {
            box.hidden = true;
            box.innerHTML = "";
            return;
          }
          var esc = window.PokeAmiceSearch.escapeHtml;
          var headLabel = pageEd === "ja" ? "本文・日本語原文からの一致箇所" : "Full-text transcript matches";
          box.innerHTML =
            '<div class="lh-fulltext__head" style="margin:0 0 8px;font-size:0.82rem;font-weight:700;opacity:0.82;">' + esc(headLabel) + "</div>" +
            '<ul class="lh-fulltext__list" style="list-style:none;margin:0 0 16px;padding:0;display:grid;gap:8px;">' +
            hits.map(function (entry) {
              var it = entry.item;
              var seg = entry.segmentNum ? " §" + esc(entry.segmentNum) : "";
              return (
                '<li style="padding:10px 12px;border:1px solid rgba(128,128,128,0.22);border-radius:8px;">' +
                  '<div style="font-size:0.76rem;opacity:0.75;margin-bottom:2px;">' + esc(entry.typeLabel || "") + (it.publication ? " · " + esc(it.publication) : "") + (it.date ? " · " + esc(it.date) : "") + "<strong>" + seg + "</strong></div>" +
                  '<a href="' + esc(entry.deepUrl || it.url) + '" style="font-weight:700;font-size:0.92rem;">' + esc(it.title) + "</a>" +
                  '<p style="margin:4px 0 0;font-size:0.82rem;opacity:0.88;line-height:1.45;">' + entry.snippetHtml + "</p>" +
                "</li>"
              );
            }).join("") +
            "</ul>";
          box.hidden = false;
        }).catch(function () {});
      }, 200);
    }
    // a person picked from the 人物別 tab who is not among the filter bar's portraits
    function nameOf(key) {
      var card = document.querySelector('.lh-list [data-dim="who"][data-value="' + CSS.escape(key) + '"] b');
      return card ? card.textContent : key;
    }
    function change() { shown = PAGE; draw(); }

    function arrange() {
      var how = sort.value, locale = document.documentElement.lang;
      order = cards.slice();
      if (how === "3") order.sort(function (a, b) { return a.dataset.pbTitle.localeCompare(b.dataset.pbTitle, locale); });
      else if (how !== "0") order.sort(function (a, b) { return (how === "1" ? -1 : 1) * a.dataset.date.localeCompare(b.dataset.date); });
    }
    function shuffle() {
      sort.value = "0";
      order = cards.slice();
      for (var i = order.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)), held = order[i];
        order[i] = order[j]; order[j] = held;
      }
    }
    function clear() { pick = {}; query.value = ""; outlet.value = ""; }
    function closePanels(except) { all(".fbar__item[open]").forEach(function (d) { if (d !== except) d.removeAttribute("open"); }); }
    function toCards() { if (narrow()) $("overview").scrollIntoView({ behavior: still ? "auto" : "smooth", block: "start" }); }

    document.addEventListener("click", function (event) {
      var el = event.target.closest("a, button, summary");
      if (!event.target.closest(".fbar__item")) closePanels();
      if (!el) return;
      if (el.closest(".hidden-links")) { // the phone menu closes on a choice
        el.closest(".hidden-links").classList.add("hidden");
        document.querySelector(".greedy-nav__toggle").classList.remove("close");
      }
      if (el.classList.contains("home-nav-link") || el.hasAttribute("data-lh-tab")) {
        event.preventDefault();
        go(el.getAttribute("href"));
      } else if (el.hasAttribute("data-lh-jump")) { // a card of another tab: the overview, narrowed to just that
        event.preventDefault();
        clear();
        if (el.dataset.dim) pick[el.dataset.dim] = el.dataset.value; else outlet.value = el.dataset.outlet;
        change();
        go("#overview");
      } else if (el.dataset.dim) {
        if (pick[el.dataset.dim] === el.dataset.value) delete pick[el.dataset.dim];
        else pick[el.dataset.dim] = el.dataset.value;
        closePanels();
        change();
        toCards();
      } else if (el.hasAttribute("data-lh-shuffle")) { shuffle(); change(); }
      else if (el.hasAttribute("data-lh-clear")) { clear(); sort.value = "0"; arrange(); change(); }
      else if (el === more) { shown += PAGE; draw(); }
      else if (el.hasAttribute("data-lh-find")) { // the magnifier in the masthead
        go("#overview");
        query.focus();
      }
    });
    document.addEventListener("keydown", function (event) { if (event.key === "Escape") closePanels(); });
    all(".fbar__item").forEach(function (d) { d.addEventListener("toggle", function () { if (d.open) closePanels(d); }); });
    document.querySelector("[data-lh-form]").addEventListener("submit", function (event) { event.preventDefault(); change(); toCards(); });
    query.addEventListener("input", change);
    outlet.addEventListener("change", change);
    sort.addEventListener("change", function () { arrange(); change(); });

    // ---- the sidebar ----
    var toggle = document.querySelector(".sidebar-toggle");
    function side(closed) {
      board.classList.toggle("sidebar-collapsed", closed);
      toggle.setAttribute("aria-expanded", String(!closed));
      toggle.title = toggle.querySelector(".sidebar-toggle-text").textContent = closed ? board.dataset.show : board.dataset.hide;
    }
    side(board.classList.contains("sidebar-collapsed"));
    toggle.addEventListener("click", function () {
      var closed = !board.classList.contains("sidebar-collapsed");
      side(closed);
      try { localStorage.setItem("homeSidebarCollapsed", String(closed)); } catch (e) { /* private window */ }
      masonry();
    });

    list.addEventListener("pb:relayout", masonry);
    list.addEventListener("load", masonry, true);
    if (window.ResizeObserver) new ResizeObserver(masonry).observe(list); else window.addEventListener("resize", masonry);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(masonry);

    var asked = new URLSearchParams(location.search).get("q");
    if (asked) query.value = asked;
    draw();
    follow();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();

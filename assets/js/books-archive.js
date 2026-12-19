/* Interactive filtering for /books/ (books + print magazine issues). */
(function () {
  var root = document.querySelector("[data-books-hub]");
  if (!root) return;

  var kindBtns = Array.prototype.slice.call(root.querySelectorAll("[data-filter-kind]"));
  var statusBtns = Array.prototype.slice.call(root.querySelectorAll("[data-filter-status]"));
  var input = root.querySelector("#booksFilterInput");
  var countEl = root.querySelector("#booksFilterCount");
  var resetBtn = root.querySelector("#booksFilterReset");
  var emptyEl = root.querySelector("#booksEmpty");
  var items = Array.prototype.slice.call(root.querySelectorAll("[data-item-kind]"));
  var sections = Array.prototype.slice.call(root.querySelectorAll("[data-section-kind]"));
  var parts = Array.prototype.slice.call(root.querySelectorAll("[data-part]"));

  var state = { kind: "all", status: "all", query: "" };
  var getLang = function () { return typeof window.pokeamiceRefLang === "function" ? window.pokeamiceRefLang() : "zh"; };
  var lastCounts = { books: 0, mags: 0 };

  function renderCount(booksShown, magsShown) {
    lastCounts.books = booksShown;
    lastCounts.mags = magsShown;
    if (!countEl) return;
    var L = getLang();
    if (L === "en") countEl.textContent = "Showing " + booksShown + " books & " + magsShown + " magazine issues";
    else if (L === "ja") countEl.textContent = "書籍 " + booksShown + " 冊・雑誌 " + magsShown + " 号を表示中";
    else countEl.textContent = "当前显示 " + booksShown + " 部书籍与 " + magsShown + " 期杂志档案";
  }

  function syncButtons(btns, attr, current) {
    btns.forEach(function (btn) {
      var active = btn.getAttribute(attr) === current;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
    });
  }

  function apply() {
    var q = state.query.trim().toLowerCase();
    var terms = q ? q.split(/\s+/).filter(Boolean) : [];
    var booksShown = 0;
    var magsShown = 0;

    items.forEach(function (el) {
      var k = el.getAttribute("data-item-kind");
      var s = el.getAttribute("data-item-status");
      var hay = el.getAttribute("data-search") || "";

      var okKind = state.kind === "all" || k === state.kind;
      var okStatus = state.status === "all" || s === state.status;
      var okQuery = !terms.length || terms.every(function (t) { return hay.indexOf(t) !== -1; });
      var show = okKind && okStatus && okQuery;

      el.hidden = !show;
      if (show) {
        if (k === "book") booksShown += 1;
        else magsShown += 1;
      }
    });

    sections.forEach(function (sec) {
      var visible = sec.querySelector("[data-item-kind]:not([hidden])");
      sec.hidden = !visible;
    });

    parts.forEach(function (part) {
      var visible = part.querySelector("[data-section-kind]:not([hidden])");
      part.hidden = !visible;
    });

    var filtered = state.kind !== "all" || state.status !== "all" || terms.length > 0;
    if (resetBtn) resetBtn.hidden = !filtered;
    if (emptyEl) emptyEl.hidden = (booksShown + magsShown) > 0;
    renderCount(booksShown, magsShown);
  }
  window.addEventListener("pokeamice:ref-lang", function () {
    if (lastCounts.books || lastCounts.mags || state.kind !== "all" || state.status !== "all" || state.query) {
      renderCount(lastCounts.books, lastCounts.mags);
    }
  });

  kindBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.kind = btn.getAttribute("data-filter-kind") || "all";
      syncButtons(kindBtns, "data-filter-kind", state.kind);
      apply();
    });
  });

  statusBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.status = btn.getAttribute("data-filter-status") || "all";
      syncButtons(statusBtns, "data-filter-status", state.status);
      apply();
    });
  });

  if (input) {
    input.addEventListener("input", function () {
      state.query = input.value || "";
      apply();
    });
  }

  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      state.kind = "all";
      state.status = "all";
      state.query = "";
      if (input) input.value = "";
      syncButtons(kindBtns, "data-filter-kind", "all");
      syncButtons(statusBtns, "data-filter-status", "all");
      apply();
    });
  }

  // Boot from URL query parameters (?kind=book|magazine&status=scan|biblio|wanted&q=...)
  try {
    var params = new URLSearchParams(window.location.search);
    var qKind = params.get("kind");
    var qStatus = params.get("status");
    var qText = params.get("q");
    var changed = false;
    if (qKind && ["all", "book", "magazine"].indexOf(qKind) !== -1) {
      state.kind = qKind;
      syncButtons(kindBtns, "data-filter-kind", state.kind);
      changed = true;
    }
    if (qStatus && ["all", "scan", "biblio", "wanted"].indexOf(qStatus) !== -1) {
      state.status = qStatus;
      syncButtons(statusBtns, "data-filter-status", state.status);
      changed = true;
    }
    if (qText) {
      state.query = qText;
      if (input) input.value = qText;
      changed = true;
    }
    if (changed) apply();
  } catch (_) {}
})();

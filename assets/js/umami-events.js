/* Anonymous archival research event telemetry for Umami (cookie-free, zero PII). */
(function () {
  function track(name, data) {
    try {
      if (window.umami && typeof window.umami.track === "function") {
        if (data) window.umami.track(name, data);
        else window.umami.track(name);
      }
    } catch (_) {}
  }

  function sanitizeQuery(raw) {
    var q = String(raw || "").trim().replace(/\s+/g, " ");
    if (q.length < 2) return "";
    // Never log accidental emails or pasted URLs
    if (q.indexOf("@") !== -1 || /https?:\/\//i.test(q)) return "";
    return q.slice(0, 40);
  }

  document.addEventListener("click", function (ev) {
    var t = ev.target && ev.target.closest ? ev.target : null;
    if (!t) return;

    if (t.closest("[data-cite-copy]")) {
      track("cite-copy");
      return;
    }
    if (t.closest("[data-cite-open]")) {
      track("cite-dialog");
      return;
    }
    var seg = t.closest("[data-seg-copy]");
    if (seg) {
      track("segment-link-copy", { segment: String(seg.getAttribute("data-seg-copy") || "").slice(0, 12) });
      return;
    }
    if (t.closest("[data-errata-link], [data-errata-copy]")) {
      track("errata-action");
      return;
    }
    var seriesLink = t.closest(".ed-series-top a, .ed-series-nav a, .ed-related__group--series a");
    if (seriesLink) {
      track("series-navigate", { to: String(seriesLink.getAttribute("href") || "").slice(0, 80) });
      return;
    }
    var langBtn = t.closest("[data-text-lang-set], .lang-sw a, .ed-lang");
    if (langBtn) {
      var targetLang = langBtn.getAttribute("data-text-lang-set") || langBtn.getAttribute("hreflang") || langBtn.getAttribute("lang") || "switch";
      track("language-switch", { lang: String(targetLang).slice(0, 12) });
      return;
    }
    var mediaSeek = t.closest("[data-media-seek]");
    if (mediaSeek) {
      track("media-timestamp-seek", { time: String(mediaSeek.getAttribute("data-media-seek") || "").slice(0, 12) });
    }
  });

  // Debounced site-search term tracking (⌘K modal, /search/ page & /en/ /ja/ home search)
  var searchTimer = null;
  var lastLogged = "";
  var SEARCH_INPUTS = {
    paSearchModalInput: "modal",
    paSearchInput: "modal",
    filteredSearchQuery: "page",
    searchLabInput: "page",
    lhQuery: "lang-home",
    pkdexQuery: "pokemon"
  };
  document.addEventListener("input", function (ev) {
    var el = ev.target;
    var surface = el && el.id ? SEARCH_INPUTS[el.id] : "";
    if (!surface) return;
    clearTimeout(searchTimer);
    searchTimer = setTimeout(function () {
      var q = sanitizeQuery(el.value);
      var key = surface + ":" + q;
      if (q && key !== lastLogged) {
        lastLogged = key;
        track("site-search", { query: q, surface: surface });
      }
    }, 1200);
  });
})();

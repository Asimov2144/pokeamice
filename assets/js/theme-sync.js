/* Global & article reader dark-mode synchronization (Modern Web Guidance two-state override model). */
(function () {
  var body = document.body;
  if (!body || body.classList.contains("archive-reproduction-theme")) return;

  var STORAGE_KEY = "selectedTheme";
  var READER_KEY = "pokeamiceReadingTheme";
  var mql = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

  function getSystemDark() {
    return !!(mql && mql.matches);
  }

  function isDark() {
    return body.classList.contains("theme-bg-black");
  }

  function updateMetaScheme(stored) {
    var meta = document.querySelector('meta[name="color-scheme"]');
    if (!meta) return;
    if (stored === "black") meta.content = "dark";
    else if (stored === "white" || stored === "default") meta.content = "light";
    else meta.content = "light dark";
  }

  function paintToggles() {
    var dark = isDark();
    var lang = (document.documentElement.getAttribute("lang") || "zh-CN").toLowerCase();
    var label;
    if (lang.indexOf("en") === 0) {
      label = dark ? "Switch to light theme" : "Switch to dark theme";
    } else if (lang.indexOf("ja") === 0) {
      label = dark ? "ライトモードに切替" : "ダークモードに切替";
    } else {
      label = dark ? "切换到浅色模式" : "切换到深色模式";
    }

    var buttons = document.querySelectorAll("[data-theme-toggle]");
    for (var i = 0; i < buttons.length; i++) {
      var btn = buttons[i];
      var btnLabel = (dark ? btn.getAttribute("data-day") : btn.getAttribute("data-night")) || label;
      btn.setAttribute("aria-pressed", dark ? "true" : "false");
      btn.setAttribute("title", btnLabel);
      btn.setAttribute("aria-label", btnLabel);
      if (!btn.querySelector(".masthead__theme-icon--sun")) {
        var icon = btn.querySelector("i");
        if (icon) icon.className = dark ? "fas fa-sun" : "fas fa-moon";
      }
    }
  }

  function syncFallbackReaderDom(dark, resetToAuto) {
    var root = document.querySelector("[data-parallel-translation]");
    if (!root) return;
    var rt = "auto";
    try {
      if (resetToAuto) {
        localStorage.removeItem(READER_KEY);
      } else {
        rt = localStorage.getItem(READER_KEY) || "auto";
      }
    } catch (_) {}
    if (rt === "auto") {
      if (dark) root.setAttribute("data-reading-theme", "dark");
      else root.removeAttribute("data-reading-theme");
    }
  }

  function setDark(nextDark, opts) {
    var options = opts || {};
    var dark = !!nextDark;
    body.classList.remove("theme-bg-white", "theme-bg-black");
    body.classList.add(dark ? "theme-bg-black" : "theme-bg-white");

    var stored = null;
    try {
      if (options.persist !== false) {
        if (dark === getSystemDark()) {
          localStorage.removeItem(STORAGE_KEY);
          stored = null;
        } else {
          stored = dark ? "black" : "white";
          localStorage.setItem(STORAGE_KEY, stored);
        }
      } else {
        stored = localStorage.getItem(STORAGE_KEY);
      }
    } catch (_) {}

    updateMetaScheme(stored);
    paintToggles();

    if (!options.fromReader) {
      syncFallbackReaderDom(dark, !!options.resetReaderToAuto);
    }

    window.dispatchEvent(new CustomEvent("pokeamice:theme-change", {
      detail: {
        dark: dark,
        fromReader: !!options.fromReader,
        resetReader: !!options.resetReaderToAuto
      }
    }));
  }

  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest("[data-theme-toggle]");
    if (!btn) return;
    ev.preventDefault();
    setDark(!isDark(), { persist: true, resetReaderToAuto: true });
  });

  if (mql) {
    var onSystemChange = function (ev) {
      var stored = null;
      try { stored = localStorage.getItem(STORAGE_KEY); } catch (_) {}
      if (!stored) {
        setDark(!!ev.matches, { persist: false });
      }
    };
    if (typeof mql.addEventListener === "function") {
      mql.addEventListener("change", onSystemChange);
    } else if (typeof mql.addListener === "function") {
      mql.addListener(onSystemChange);
    }
  }

  window.addEventListener("storage", function (ev) {
    if (ev.key !== STORAGE_KEY && ev.key !== READER_KEY && ev.key !== null) return;
    var stored = null;
    try { stored = localStorage.getItem(STORAGE_KEY); } catch (_) {}
    var dark = stored === "black" || (!stored && getSystemDark());
    body.classList.remove("theme-bg-white", "theme-bg-black");
    if (stored === "default") {
      updateMetaScheme("default");
    } else {
      body.classList.add(dark ? "theme-bg-black" : "theme-bg-white");
      updateMetaScheme(stored);
    }
    paintToggles();
    syncFallbackReaderDom(dark, false);
    window.dispatchEvent(new CustomEvent("pokeamice:theme-change", {
      detail: { dark: dark, fromReader: false, resetReader: false }
    }));
  });

  paintToggles();

  window.PokeAmiceTheme = {
    isDark: isDark,
    setDark: setDark,
    paintToggles: paintToggles
  };
})();

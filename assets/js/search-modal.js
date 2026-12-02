/* Global Ctrl/Cmd+K & Masthead Search Modal (<dialog>)
   Follows modern-web-guidance: light-dismiss-a-dialog, prevent-page-scroll-under-modal-dialog,
   animate-to-from-top-layer, and ime-safe-enter-submit. */
(function () {
  "use strict";

  var dialog = document.getElementById("paSearchDialog");
  if (!dialog) return;

  var form = document.getElementById("paSearchModalForm");
  var input = document.getElementById("paSearchModalInput");
  var clearBtn = document.getElementById("paSearchModalClear");
  var closeBtn = document.getElementById("paSearchModalClose");
  var statusEl = document.getElementById("paSearchModalStatus");
  var bodyEl = document.getElementById("paSearchModalBody");
  var fullLink = document.getElementById("paSearchModalFullLink");
  var scopeBtns = Array.from(dialog.querySelectorAll(".pa-search-scope"));

  var activeScope = "";
  var activeIndex = -1;
  var seq = 0;
  var shownSeq = 0;
  var debounceTimer = null;
  var lastQuery = "";
  var supportsDisplayTransition;

  // Update shortcut hint for non-Apple platforms
  try {
    var isApple = /Mac|iPhone|iPad|iPod/i.test(navigator.platform || navigator.userAgent || "");
    if (!isApple) {
      document.querySelectorAll(".search__kbd").forEach(function (el) {
        el.textContent = "Ctrl K";
      });
    }
  } catch (e) { /* ignore */ }

  // Top-layer exit transition probe (animate-to-from-top-layer fallback for Firefox/Safari)
  function canTransitionDisplay() {
    if (supportsDisplayTransition !== undefined) return supportsDisplayTransition;
    if (!window.CSS || !CSS.supports || !CSS.supports("transition-behavior", "allow-discrete") || !document.body) {
      return false;
    }
    var probe = document.createElement("div");
    probe.style.cssText = "transition: display 1s allow-discrete !important; display: block;";
    document.body.appendChild(probe);
    getComputedStyle(probe).display;
    probe.style.display = "none";
    supportsDisplayTransition = getComputedStyle(probe).display === "block";
    probe.remove();
    return supportsDisplayTransition;
  }

  function supportsTopLayerExit() {
    return Boolean(window.CSS && CSS.supports && CSS.supports("overlay", "auto") && canTransitionDisplay());
  }

  function closeDialog() {
    if (!dialog.open) return;
    if (!supportsTopLayerExit()) {
      if (dialog.hasAttribute("data-closing")) return;
      dialog.setAttribute("data-closing", "");
      var anims = typeof dialog.getAnimations === "function" ? dialog.getAnimations({ subtree: true }) : [];
      if (anims.length > 0) {
        Promise.race([
          Promise.allSettled(anims.map(function (a) { return a.finished; })),
          new Promise(function (resolve) { setTimeout(resolve, 400); })
        ]).then(function () {
          if (!dialog.hasAttribute("data-closing")) return;
          dialog.removeAttribute("data-closing");
          if (dialog.open) dialog.close();
        });
        return;
      }
      dialog.removeAttribute("data-closing");
    }
    dialog.close();
  }

  function openDialog(prefill) {
    dialog.removeAttribute("data-closing");
    // Ensure legacy Minimal Mistakes .initial-content.is--hidden is never stuck
    var ic = document.querySelector(".initial-content");
    if (ic) ic.classList.remove("is--hidden");

    if (!dialog.open) {
      if (typeof dialog.showModal === "function") {
        dialog.showModal();
      } else {
        dialog.setAttribute("open", "");
      }
    }
    if (typeof prefill === "string") {
      input.value = prefill;
    }
    updateClearBtn();
    updateFullLink();

    // Warm up lightweight indexes immediately on open
    if (window.PokeAmiceSearch) {
      window.PokeAmiceSearch.loadEntities();
      window.PokeAmiceSearch.loadCatalogue().catch(function () {});
      window.PokeAmiceSearch.loadPagefind();
    }

    if (input.value.trim()) {
      runSearch(input.value, true);
    } else {
      renderEmptyState();
    }

    requestAnimationFrame(function () {
      input.focus();
      input.select();
    });
  }

  // Fallback light-dismiss for browsers without <dialog closedby="any"> (Safari)
  if (!("closedBy" in HTMLDialogElement.prototype)) {
    dialog.addEventListener("click", function (event) {
      if (event.target !== dialog) return;
      var rect = dialog.getBoundingClientRect();
      var inside =
        rect.top <= event.clientY &&
        event.clientY <= rect.top + rect.height &&
        rect.left <= event.clientX &&
        event.clientX <= rect.left + rect.width;
      if (inside) return;
      closeDialog();
    });
  }

  // Intercept native cancel (Esc / closedby light-dismiss) so exit animation runs cleanly
  dialog.addEventListener("cancel", function (event) {
    event.preventDefault();
    closeDialog();
  });

  if (closeBtn) {
    closeBtn.addEventListener("click", function () {
      closeDialog();
    });
  }

  // Intercept masthead .search__toggle in capture phase so legacy main.min.js never hides .initial-content
  document.addEventListener("click", function (event) {
    var toggle = event.target && event.target.closest ? event.target.closest(".search__toggle") : null;
    if (!toggle) return;
    event.preventDefault();
    event.stopImmediatePropagation();
    openDialog();
  }, true);

  document.addEventListener("DOMContentLoaded", function () {
    if (window.jQuery) {
      try { window.jQuery(".search__toggle").off("click"); } catch (e) { /* ignore */ }
    }
  });

  // Global keyboard shortcuts: Ctrl+K / Cmd+K and "/" outside text fields
  document.addEventListener("keydown", function (event) {
    if ((event.metaKey || event.ctrlKey) && String(event.key || "").toLowerCase() === "k") {
      event.preventDefault();
      if (dialog.open) closeDialog();
      else openDialog();
      return;
    }
    if (event.key === "/" && !event.metaKey && !event.ctrlKey && !event.altKey && !dialog.open) {
      var tag = event.target && event.target.tagName ? event.target.tagName.toLowerCase() : "";
      if (tag === "input" || tag === "textarea" || tag === "select" || (event.target && event.target.isContentEditable)) {
        return;
      }
      event.preventDefault();
      openDialog();
    }
  });

  function getSearchPageHref(q, extraParams) {
    var cfg = window.PokeAmiceSearch ? window.PokeAmiceSearch.getConfig() : { searchPageUrl: "/search/" };
    var params = new URLSearchParams();
    if (q && q.trim()) params.set("q", q.trim());
    if (activeScope && activeScope !== "interview_and_scan" && activeScope !== "notes_and_articles") {
      params.set("type", activeScope);
    }
    if (extraParams) {
      Object.keys(extraParams).forEach(function (k) {
        if (extraParams[k]) params.set(k, extraParams[k]);
      });
    }
    var qs = params.toString();
    return cfg.searchPageUrl + (qs ? "?" + qs : "");
  }

  function updateFullLink() {
    if (!fullLink) return;
    fullLink.href = getSearchPageHref(input.value);
  }

  function updateClearBtn() {
    if (!clearBtn) return;
    clearBtn.hidden = !input.value;
  }

  function esc(v) {
    return window.PokeAmiceSearch ? window.PokeAmiceSearch.escapeHtml(v) : String(v || "");
  }

  function renderEmptyState() {
    activeIndex = -1;
    if (statusEl) statusEl.hidden = true;
    var api = window.PokeAmiceSearch;
    var recent = api ? api.getRecentQueries() : [];
    var suggested = api ? api.SUGGESTED_QUERIES : [];
    var parts = [];

    if (recent.length) {
      parts.push(
        '<div class="pa-search-section">' +
          '<div class="pa-search-section__head"><span>最近搜索</span><button type="button" class="pa-search-section__action" data-clear-recent>清空</button></div>' +
          '<div class="pa-search-chips">' +
            recent.map(function (q) {
              return '<button type="button" class="pa-search-chip" data-pick-query="' + esc(q) + '">' + esc(q) + "</button>";
            }).join("") +
          "</div>" +
        "</div>"
      );
    }

    parts.push(
      '<div class="pa-search-section">' +
        '<div class="pa-search-section__head"><span>试试这样搜（支持简称、英文/日文名、繁简与访谈全文）</span></div>' +
        '<div class="pa-search-chips">' +
          suggested.map(function (s) {
            return '<button type="button" class="pa-search-chip" data-pick-query="' + esc(s.query) + '">' + esc(s.label) + "</button>";
          }).join("") +
        "</div>" +
      "</div>"
    );

    parts.push(
      '<div class="pa-search-section pa-search-quick-doors">' +
        '<div class="pa-search-section__head"><span>常用直达</span></div>' +
        '<div class="pa-search-doors">' +
          '<a href="' + esc(getSearchPageHref("", { type: "访谈翻译" })) + '">全部访谈翻译</a>' +
          '<a href="' + esc(getSearchPageHref("", { type: "扫描翻译" })) + '">全部杂志扫描</a>' +
          '<a href="' + esc(getSearchPageHref("", { collection: "iwata" })) + '">社长问合集</a>' +
          '<a href="/entities/people/">人物索引</a>' +
          '<a href="/works/">作品库</a>' +
          '<a href="/timeline/">资料时间线</a>' +
        "</div>" +
      "</div>"
    );

    bodyEl.innerHTML = parts.join("");
  }

  function renderEntityCard(ent) {
    var href = ent.url || getSearchPageHref("", ent.filterParam);
    var badge = ent.kind === "person" ? "人物" : ent.kind === "work" ? "作品" : "专题";
    var media = "";
    if (ent.kind === "person" && ent.avatar) {
      media = '<img class="pa-entity-card__avatar" src="' + esc(ent.avatar) + '" alt="" loading="lazy">';
    } else if (ent.kind === "work" && ent.icon) {
      media = '<img class="pa-entity-card__icon" src="' + esc(ent.icon) + '" alt="" loading="lazy">';
    } else if (ent.kind === "work" && ent.color) {
      media = '<span class="pa-entity-card__dot" style="background:linear-gradient(135deg,' + esc(ent.color) + " 50%," + esc(ent.color2 || ent.color) + ' 50%)"></span>';
    }
    var subText = ent.count ? (ent.count + " 篇相关") : ent.sub;
    var filterHref = getSearchPageHref("", ent.filterParam);
    return (
      '<div class="pa-entity-card">' +
        '<a class="pa-entity-card__main" href="' + esc(href) + '">' +
          media +
          '<span class="pa-entity-card__text">' +
            '<strong>' + esc(ent.label) + '</strong>' +
            '<small>' + badge + (subText ? " · " + esc(subText) : "") + "</small>" +
          "</span>" +
        "</a>" +
        (ent.url && ent.count ? '<a class="pa-entity-card__filter" href="' + esc(filterHref) + '" title="在检索页查看该人物全部文章">筛选</a>' : "") +
      "</div>"
    );
  }

  function renderResults(payload, callSeq) {
    if (callSeq < shownSeq) return;
    shownSeq = callSeq;
    activeIndex = -1;

    var api = window.PokeAmiceSearch;
    var results = payload.results || [];
    var entities = payload.entities || [];
    var parsed = payload.query;

    if (statusEl) {
      var parts = [];
      if (payload.relaxed) {
        parts.push("未找到同时包含全部词条的文章，已放宽为部分匹配（" + results.length + " 条）");
      } else {
        parts.push("找到 " + results.length + " 篇相关条目");
      }
      if (payload.usedPagefind) parts.push("已含访谈全文检索");
      else if (payload.pendingFulltext) parts.push("正在补充全文检索…");
      statusEl.textContent = parts.join(" · ");
      statusEl.hidden = false;
    }

    var html = [];

    if (entities.length) {
      html.push(
        '<div class="pa-search-section">' +
          '<div class="pa-search-section__head"><span>直达人物 / 作品 / 专题</span></div>' +
          '<div class="pa-entity-strip">' +
            entities.slice(0, 4).map(renderEntityCard).join("") +
          "</div>" +
        "</div>"
      );
    }

    if (!results.length) {
      html.push(
        '<div class="pa-search-empty">' +
          "<p>没有找到与“" + esc(parsed.raw) + "”匹配的条目。</p>" +
          "<p class=\"pa-search-empty__tip\">可以尝试更换简写（如 ORAS / 剑盾 / Mega / 社长问）、减少关键词或切换“全部”范围。</p>" +
        "</div>"
      );
      bodyEl.innerHTML = html.join("");
      return;
    }

    var top = results.slice(0, 18);
    html.push(
      '<div class="pa-search-section">' +
        '<div class="pa-search-section__head"><span>相关文章（按相关性排序）</span>' +
          (results.length > top.length ? '<a class="pa-search-section__action" href="' + esc(getSearchPageHref(parsed.raw)) + '">查看全部 ' + results.length + " 条 →</a>" : "") +
        "</div>" +
        '<ul class="pa-search-list" role="listbox" aria-label="搜索结果">' +
          top.map(function (entry, idx) {
            var it = entry.item;
            var type = api.contentType(it.type);
            var pub = String(it.publication || it.source || "").replace(/\s*[（(].*$/, "");
            var titleHtml = api.highlightPlainText(it.title || it.display_title, parsed, 0);
            var snippetHtml = entry.snippetHtml || api.highlightPlainText(it.excerpt || it.dek || "", parsed, 130);
            var metaParts = [type];
            if (pub) metaParts.push(pub);
            if (it.date) metaParts.push(it.date);
            if (entry.fromPagefind) metaParts.push("正文命中");
            return (
              '<li class="pa-search-item" role="option" aria-selected="false" data-result-index="' + idx + '">' +
                '<a class="pa-search-item__link" href="' + esc(it.url) + '">' +
                  '<div class="pa-search-item__meta">' +
                    metaParts.map(function (m, mi) {
                      return '<span class="' + (mi === 0 ? "is-type" : m === "正文命中" ? "is-ft" : "") + '">' + esc(m) + "</span>";
                    }).join("") +
                  "</div>" +
                  '<div class="pa-search-item__title">' + titleHtml + "</div>" +
                  (snippetHtml ? '<p class="pa-search-item__snippet">' + snippetHtml + "</p>" : "") +
                "</a>" +
              "</li>"
            );
          }).join("") +
        "</ul>" +
      "</div>"
    );

    bodyEl.innerHTML = html.join("");
  }

  function runSearch(rawValue, immediate) {
    var q = String(rawValue || "").trim();
    lastQuery = q;
    updateClearBtn();
    updateFullLink();

    if (!q) {
      clearTimeout(debounceTimer);
      seq += 1;
      shownSeq = seq;
      renderEmptyState();
      return;
    }

    var execute = function () {
      var api = window.PokeAmiceSearch;
      if (!api) return;
      var callSeq = ++seq;
      var filters = activeScope ? { type: activeScope } : null;
      api.search(q, {
        filters: filters,
        pagefindLimit: 50, // the same as /search/ (catalogue.js), so "查看全部 N 条" is the number the page shows
        onFastResults: function (fastPayload) {
          renderResults(fastPayload, callSeq);
        }
      }).then(function (fullPayload) {
        renderResults(fullPayload, callSeq);
      }).catch(function () {
        if (statusEl) {
          statusEl.textContent = "检索数据加载失败，请稍后重试。";
          statusEl.hidden = false;
        }
      });
    };

    clearTimeout(debounceTimer);
    if (immediate) execute();
    else debounceTimer = setTimeout(execute, 110);
  }

  function setActiveItem(nextIdx) {
    var items = Array.from(bodyEl.querySelectorAll(".pa-search-item"));
    if (!items.length) {
      activeIndex = -1;
      return;
    }
    if (nextIdx < 0) nextIdx = items.length - 1;
    if (nextIdx >= items.length) nextIdx = 0;
    activeIndex = nextIdx;
    items.forEach(function (li, i) {
      var on = i === activeIndex;
      li.classList.toggle("is-active", on);
      li.setAttribute("aria-selected", on ? "true" : "false");
      if (on) li.scrollIntoView({ block: "nearest" });
    });
  }

  // IME-safe keyboard handling (ime-safe-enter-submit: guard isComposing || keyCode === 229)
  input.addEventListener("keydown", function (event) {
    if (event.key === "Enter") {
      event.preventDefault();
      if (event.isComposing || event.keyCode === 229) {
        return;
      }
      var activeLink = activeIndex >= 0
        ? bodyEl.querySelector('.pa-search-item[data-result-index="' + activeIndex + '"] a')
        : null;
      if (window.PokeAmiceSearch && input.value.trim()) {
        window.PokeAmiceSearch.saveRecentQuery(input.value);
      }
      if (activeLink) {
        window.location.href = activeLink.href;
      } else if (form && typeof form.requestSubmit === "function") {
        form.requestSubmit();
      } else {
        window.location.href = getSearchPageHref(input.value);
      }
      return;
    }

    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      if (event.isComposing || event.keyCode === 229) return;
      var list = bodyEl.querySelectorAll(".pa-search-item");
      if (!list.length) return;
      event.preventDefault();
      setActiveItem(event.key === "ArrowDown" ? activeIndex + 1 : activeIndex - 1);
    }
  });

  input.addEventListener("input", function () {
    runSearch(input.value, false);
  });

  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var q = input.value.trim();
      if (window.PokeAmiceSearch && q) window.PokeAmiceSearch.saveRecentQuery(q);
      window.location.href = getSearchPageHref(q);
    });
  }

  if (clearBtn) {
    clearBtn.addEventListener("click", function () {
      input.value = "";
      runSearch("", true);
      input.focus();
    });
  }

  scopeBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      activeScope = btn.getAttribute("data-scope") || "";
      scopeBtns.forEach(function (b) {
        var on = b === btn;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
      updateFullLink();
      if (input.value.trim()) runSearch(input.value, true);
    });
  });

  bodyEl.addEventListener("click", function (event) {
    var pick = event.target.closest ? event.target.closest("[data-pick-query]") : null;
    if (pick) {
      var q = pick.getAttribute("data-pick-query") || "";
      input.value = q;
      runSearch(q, true);
      input.focus();
      return;
    }
    var clearRec = event.target.closest ? event.target.closest("[data-clear-recent]") : null;
    if (clearRec && window.PokeAmiceSearch) {
      window.PokeAmiceSearch.clearRecentQueries();
      renderEmptyState();
      return;
    }
    var link = event.target.closest ? event.target.closest("a[href]") : null;
    if (link && window.PokeAmiceSearch && lastQuery) {
      window.PokeAmiceSearch.saveRecentQuery(lastQuery);
    }
  });

  window.paOpenSearchModal = openDialog;
})();

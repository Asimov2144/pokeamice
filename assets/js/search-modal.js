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
  var scopeBar = dialog.querySelector(".pa-search-dialog__scopes");
  var submitBtn = dialog.querySelector(".pa-search-dialog__submit");
  var keysHint = dialog.querySelector(".pa-search-dialog__keys");
  var scopeBtns = Array.from(dialog.querySelectorAll(".pa-search-scope"));

  var activeScope = "";
  var modalEdition = "zh";
  var activeIndex = -1;

  var MODAL_I18N = {
    zh: {
      placeholder: "搜访谈正文、日/英原话、宝可梦、人物或简称（如 ごっこ遊び、通信交換、ORAS）…",
      submit: "检索",
      fullLink: "进入完整检索页 →",
      keys: "<span><kbd>↑</kbd><kbd>↓</kbd> 选择</span><span><kbd>Enter</kbd> 打开</span><span><kbd>Esc</kbd> 关闭</span>",
      scopes: [
        { scope: "", label: "全部" },
        { scope: "interview_and_scan", label: "访谈与扫描" },
        { scope: "Game Freak 博客", label: "官方博客" },
        { scope: "notes_and_articles", label: "笔记与文章" }
      ],
      recentHead: "最近搜索",
      clearRecent: "清空",
      tryHead: "试试这样搜（支持日/英原话自动展开、简称、宝可梦与人物）",
      suggested: null,
      doorsHead: "常用直达",
      doors: [
        { label: "全部访谈翻译", href: "/search/?type=%E8%AE%BF%E8%B0%88%E7%BF%BB%E8%AF%91" },
        { label: "宝可梦物种创作史", href: "/pokemon/" },
        { label: "书刊档案", href: "/books/" },
        { label: "宝可梦设计者表", href: "/credits/designers/" },
        { label: "人物索引", href: "/people/" },
        { label: "资料时间线", href: "/timeline/" }
      ],
      entityHead: "直达人物 / 宝可梦 / 作品 / 专题",
      badges: { person: "人物", pokemon: "宝可梦", work: "作品", topic: "专题", collection: "合集" },
      filterBtn: "筛选",
      relatedSuffix: " 篇相关",
      relaxedMsg: "未找到同时包含全部词条的文章，已放宽为部分匹配（%n% 条）",
      foundMsg: "找到 %n% 篇相关条目",
      ftReady: "已含日/中/英访谈全文检索",
      ftLoading: "正在检索访谈正文与折叠原文…",
      emptyTitle: "没有找到与“%q%”匹配的条目。",
      emptyTip: "可尝试日文原词（如 ごっこ遊び）、英文名、作品简称（ORAS / 剑盾）或切换“全部”范围。",
      resultsHead: "相关文章（按相关性排序）",
      viewAll: "查看全部 %n% 条 →",
      ftHit: "正文",
      errLoad: "检索数据加载失败，请稍后重试。"
    },
    en: {
      placeholder: "Search English interviews, developer quotes, Pokémon species, or games…",
      submit: "Search",
      fullLink: "Open full archive search →",
      keys: "<span><kbd>↑</kbd><kbd>↓</kbd> Navigate</span><span><kbd>Enter</kbd> Open</span><span><kbd>Esc</kbd> Close</span>",
      scopes: [
        { scope: "edition:en", label: "English Edition & Originals" },
        { scope: "all_zh", label: "All Archive (ZH / JA, 1,625)" }
      ],
      recentHead: "Recent searches",
      clearRecent: "Clear",
      tryHead: "Try searching (isolated English full-text + direct species/developer lookup)",
      suggested: [
        { label: "Ken Sugimori pixel art", query: "Sugimori pixel" },
        { label: "Pikachu Atsuko Nishida", query: "Pikachu Nishida" },
        { label: "Gold Silver link cable", query: "link cable" },
        { label: "Satoshi Tajiri", query: "Satoshi Tajiri" },
        { label: "Oshawott freckles", query: "Oshawott" },
        { label: "Mega Evolution", query: "Mega Evolution" }
      ],
      doorsHead: "Quick links",
      doors: [
        { label: "English Home", href: "/en/" },
        { label: "English Interviews", href: "/en/interviews/" },
        { label: "Species Creation History", href: "/pokemon/?lang=en" },
        { label: "Pokémon Designers", href: "/credits/designers/?lang=en" },
        { label: "Developer Profiles", href: "/en/people/" },
        { label: "Staff Credits", href: "/en/credits/" }
      ],
      entityHead: "Direct lookup: People / Pokémon / Games",
      badges: { person: "Person", pokemon: "Pokémon", work: "Game", topic: "Guide", collection: "Collection" },
      filterBtn: "Filter",
      relatedSuffix: " records",
      relaxedMsg: "Partial matches (%n% records)",
      foundMsg: "%n% matching records",
      ftReady: "English full-text index active",
      ftLoading: "Searching full-text transcripts…",
      emptyTitle: "No English records matched “%q%”.",
      emptyTip: "Switch to “All Archive (ZH / JA, 1,625)” above to search untranslated Japanese & Chinese records too.",
      resultsHead: "Matching interviews & records",
      viewAll: "Open all %n% in search lab →",
      ftHit: "Full-text",
      errLoad: "Failed to load search index. Please try again."
    },
    ja: {
      placeholder: "日本語版インタビュー・日本語原文（ごっこ遊び、通信交換など）・ポケモン名で検索…",
      submit: "検索",
      fullLink: "詳細検索ページへ →",
      keys: "<span><kbd>↑</kbd><kbd>↓</kbd> 選択</span><span><kbd>Enter</kbd> 開く</span><span><kbd>Esc</kbd> 閉じる</span>",
      scopes: [
        { scope: "edition:ja", label: "日本語版＋日本語原文" },
        { scope: "all_zh", label: "全アーカイブ横断 (1,625)" }
      ],
      recentHead: "最近の検索",
      clearRecent: "消去",
      tryHead: "検索例（日本語版記事＋全インタビューの日本語原文を全文検索）",
      suggested: [
        { label: "通信交換", query: "通信交換" },
        { label: "ごっこ遊び", query: "ごっこ遊び" },
        { label: "杉森建 ドット絵", query: "杉森建" },
        { label: "ピカチュウ 西田敦子", query: "ピカチュウ" },
        { label: "田尻智", query: "田尻智" },
        { label: "金・銀 開発", query: "金・銀" }
      ],
      doorsHead: "クイックリンク",
      doors: [
        { label: "日本語版ホーム", href: "/ja/" },
        { label: "ポケモン制作史逆引き", href: "/pokemon/?lang=ja" },
        { label: "ポケモンデザイナー一覧", href: "/credits/designers/?lang=ja" },
        { label: "人物一覧", href: "/people/?lang=ja" },
        { label: "スタッフクレジット", href: "/credits/?lang=ja" }
      ],
      entityHead: "ダイレクト検索：人物 / ポケモン / 作品",
      badges: { person: "人物", pokemon: "ポケモン", work: "作品", topic: "特集", collection: "シリーズ" },
      filterBtn: "絞込",
      relatedSuffix: " 本",
      relaxedMsg: "部分一致（%n% 件）",
      foundMsg: "%n% 件ヒット",
      ftReady: "日本語全文検索インデックス適用中",
      ftLoading: "本文・原文を検索中…",
      emptyTitle: "「%q%」に一致する日本語記事・原文は見つかりませんでした。",
      emptyTip: "上の「全アーカイブ横断」タブに切り替えると中国語訳のみの資料も検索できます。",
      resultsHead: "一致した記事・インタビュー（関連度順）",
      viewAll: "全 %n% 件を検索ページで見る →",
      ftHit: "本文",
      errLoad: "検索インデックスの読み込みに失敗しました。"
    }
  };

  function detectPageEdition() {
    var htmlLang = String(document.documentElement.lang || "").toLowerCase();
    if (htmlLang.indexOf("ja") === 0 || location.pathname.indexOf("/ja/") === 0) return "ja";
    if (htmlLang.indexOf("en") === 0 || location.pathname.indexOf("/en/") === 0) return "en";
    var readerRoot = document.querySelector("[data-parallel-translation][data-text-lang]");
    if (readerRoot && readerRoot.getAttribute("data-text-lang") === "en") return "en";
    var refRoot = document.querySelector("[data-ref-lang]");
    if (refRoot) {
      var rl = refRoot.getAttribute("data-ref-lang");
      if (rl === "en" || rl === "ja") return rl;
    }
    return "zh";
  }

  function applyModalLocale(ed) {
    modalEdition = MODAL_I18N[ed] ? ed : "zh";
    var t = MODAL_I18N[modalEdition];
    dialog.setAttribute("lang", modalEdition === "zh" ? "zh-CN" : modalEdition);
    if (input) input.setAttribute("placeholder", t.placeholder);
    if (submitBtn) submitBtn.textContent = t.submit;
    if (fullLink) fullLink.textContent = t.fullLink;
    if (keysHint) keysHint.innerHTML = t.keys;
    if (scopeBar) {
      activeScope = t.scopes[0].scope;
      scopeBar.innerHTML = t.scopes.map(function (s, idx) {
        return '<button type="button" class="pa-search-scope' + (idx === 0 ? " is-active" : "") + '" role="tab" aria-selected="' + (idx === 0 ? "true" : "false") + '" data-scope="' + esc(s.scope) + '">' + esc(s.label) + "</button>";
      }).join("");
      scopeBtns = Array.from(scopeBar.querySelectorAll(".pa-search-scope"));
    }
  }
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
    var detected = detectPageEdition();
    applyModalLocale(detected);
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
    var t = MODAL_I18N[modalEdition] || MODAL_I18N.zh;
    var recent = api ? api.getRecentQueries() : [];
    var suggested = t.suggested || (api ? api.SUGGESTED_QUERIES : []);
    var parts = [];

    if (recent.length) {
      parts.push(
        '<div class="pa-search-section">' +
          '<div class="pa-search-section__head"><span>' + esc(t.recentHead) + '</span><button type="button" class="pa-search-section__action" data-clear-recent>' + esc(t.clearRecent) + '</button></div>' +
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
        '<div class="pa-search-section__head"><span>' + esc(t.tryHead) + '</span></div>' +
        '<div class="pa-search-chips">' +
          suggested.map(function (s) {
            return '<button type="button" class="pa-search-chip" data-pick-query="' + esc(s.query) + '">' + esc(s.label) + "</button>";
          }).join("") +
        "</div>" +
      "</div>"
    );

    parts.push(
      '<div class="pa-search-section pa-search-quick-doors">' +
        '<div class="pa-search-section__head"><span>' + esc(t.doorsHead) + '</span></div>' +
        '<div class="pa-search-doors">' +
          t.doors.map(function (d) {
            return '<a href="' + esc(d.href) + '">' + esc(d.label) + "</a>";
          }).join("") +
        "</div>" +
      "</div>"
    );

    bodyEl.innerHTML = parts.join("");
  }

  function renderEntityCard(ent) {
    var t = MODAL_I18N[modalEdition] || MODAL_I18N.zh;
    var href = ent.url || getSearchPageHref("", ent.filterParam);
    var badge = t.badges[ent.kind] || t.badges.topic;
    var media = "";
    if ((ent.kind === "person" || ent.kind === "pokemon") && ent.avatar) {
      media = '<img class="pa-entity-card__avatar" src="' + esc(ent.avatar) + '" alt="" loading="lazy">';
    } else if (ent.kind === "work" && ent.icon) {
      media = '<img class="pa-entity-card__icon" src="' + esc(ent.icon) + '" alt="" loading="lazy">';
    } else if (ent.kind === "work" && ent.color) {
      media = '<span class="pa-entity-card__dot" style="background:linear-gradient(135deg,' + esc(ent.color) + " 50%," + esc(ent.color2 || ent.color) + ' 50%)"></span>';
    }
    var subText = ent.count ? (ent.count + t.relatedSuffix) : ent.sub;
    var filterHref = getSearchPageHref("", ent.filterParam);
    return (
      '<div class="pa-entity-card">' +
        '<a class="pa-entity-card__main" href="' + esc(href) + '">' +
          media +
          '<span class="pa-entity-card__text">' +
            '<strong>' + esc(ent.label) + '</strong>' +
            '<small>' + esc(badge) + (subText ? " · " + esc(subText) : "") + "</small>" +
          "</span>" +
        "</a>" +
        (ent.url && ent.count && modalEdition === "zh" ? '<a class="pa-entity-card__filter" href="' + esc(filterHref) + '" title="在检索页查看全部文章">' + esc(t.filterBtn) + "</a>" : "") +
      "</div>"
    );
  }

  function renderResults(payload, callSeq) {
    if (callSeq < shownSeq) return;
    shownSeq = callSeq;
    activeIndex = -1;

    var api = window.PokeAmiceSearch;
    var t = MODAL_I18N[modalEdition] || MODAL_I18N.zh;
    var results = payload.results || [];
    var entities = payload.entities || [];
    var parsed = payload.query;

    if (statusEl) {
      var parts = [];
      if (payload.relaxed) {
        parts.push(t.relaxedMsg.replace("%n%", results.length));
      } else {
        parts.push(t.foundMsg.replace("%n%", results.length));
      }
      if (payload.usedPagefind) parts.push(t.ftReady);
      else if (payload.pendingFulltext) parts.push(t.ftLoading);
      statusEl.textContent = parts.join(" · ");
      statusEl.hidden = false;
    }

    var html = [];

    if (entities.length) {
      html.push(
        '<div class="pa-search-section">' +
          '<div class="pa-search-section__head"><span>' + esc(t.entityHead) + '</span></div>' +
          '<div class="pa-entity-strip">' +
            entities.slice(0, 4).map(renderEntityCard).join("") +
          "</div>" +
        "</div>"
      );
    }

    if (!results.length) {
      html.push(
        '<div class="pa-search-empty">' +
          "<p>" + esc(t.emptyTitle.replace("%q%", parsed.raw)) + "</p>" +
          "<p class=\"pa-search-empty__tip\">" + esc(t.emptyTip) + "</p>" +
        "</div>"
      );
      bodyEl.innerHTML = html.join("");
      return;
    }

    var top = results.slice(0, 18);
    html.push(
      '<div class="pa-search-section">' +
        '<div class="pa-search-section__head"><span>' + esc(t.resultsHead) + '</span>' +
          (results.length > top.length ? '<a class="pa-search-section__action" href="' + esc(getSearchPageHref(parsed.raw)) + '">' + esc(t.viewAll.replace("%n%", results.length)) + "</a>" : "") +
        "</div>" +
        '<ul class="pa-search-list" role="listbox" aria-label="' + esc(t.resultsHead) + '">' +
          top.map(function (entry, idx) {
            var it = entry.item;
            var type = entry.typeLabel || api.contentType(it.type);
            var pub = String(it.publication || it.source || "").replace(/\s*[（(].*$/, "");
            var titleHtml = api.highlightPlainText(it.title || it.display_title, parsed, 0);
            var snippetHtml = entry.snippetHtml || api.highlightPlainText(it.excerpt || it.dek || "", parsed, 130);
            var ftBadge = entry.fromPagefind ? (t.ftHit + (entry.segmentNum ? " §" + entry.segmentNum : "")) : "";
            var metaParts = [type];
            if (pub) metaParts.push(pub);
            if (it.date) metaParts.push(it.date);
            if (ftBadge) metaParts.push(ftBadge);
            var targetHref = entry.deepUrl || it.url;
            return (
              '<li class="pa-search-item" role="option" aria-selected="false" data-result-index="' + idx + '">' +
                '<a class="pa-search-item__link" href="' + esc(targetHref) + '">' +
                  '<div class="pa-search-item__meta">' +
                    metaParts.map(function (m, mi) {
                      return '<span class="' + (mi === 0 ? "is-type" : m === ftBadge ? "is-ft" : "") + '">' + esc(m) + "</span>";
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
      var t = MODAL_I18N[modalEdition] || MODAL_I18N.zh;
      if (activeScope === "edition:en" || activeScope === "edition:ja") {
        var edCode = activeScope === "edition:ja" ? "ja" : "en";
        if (statusEl) {
          statusEl.textContent = t.ftLoading;
          statusEl.hidden = false;
        }
        api.searchEdition(q, edCode, { pagefindLimit: 40 }).then(function (edPayload) {
          renderResults(edPayload, callSeq);
        }).catch(function () {
          if (statusEl) {
            statusEl.textContent = t.errLoad;
            statusEl.hidden = false;
          }
        });
        return;
      }

      var filters = (activeScope && activeScope !== "all_zh") ? { type: activeScope } : null;
      api.search(q, {
        filters: filters,
        edition: "zh",
        pagefindLimit: 50,
        onFastResults: function (fastPayload) {
          renderResults(fastPayload, callSeq);
        }
      }).then(function (fullPayload) {
        renderResults(fullPayload, callSeq);
      }).catch(function () {
        if (statusEl) {
          statusEl.textContent = t.errLoad;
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

  if (scopeBar) {
    scopeBar.addEventListener("click", function (ev) {
      var btn = ev.target && ev.target.closest ? ev.target.closest(".pa-search-scope") : null;
      if (!btn) return;
      activeScope = btn.getAttribute("data-scope") || "";
      scopeBtns = Array.from(scopeBar.querySelectorAll(".pa-search-scope"));
      scopeBtns.forEach(function (b) {
        var on = b === btn;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
      updateFullLink();
      if (input.value.trim()) runSearch(input.value, true);
    });
  }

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

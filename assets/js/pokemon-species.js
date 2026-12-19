/* Interactive Pokémon Species Creation-History Lookup (/pokemon/)
   Joins official designer attributions + primary sources with paragraph-level (#segment-N)
   mentions across all interviews, magazine scans, and blogs. Supports live zh / en / ja switching. */
(function () {
  "use strict";

  var root = document.querySelector("[data-pkdex-root]");
  if (!root) return;

  var indexUrl = root.getAttribute("data-index-url") || "/assets/data/pokemon-species-index.json";
  var spriteBase = root.getAttribute("data-sprite-base") || "/assets/img/pokemon-sprites/";
  var searchBase = root.getAttribute("data-search-url") || "/search/";

  var queryInput = document.getElementById("pkdexQuery");
  var sortSelect = document.getElementById("pkdexSort");
  var countEl = document.getElementById("pkdexCount");
  var gridEl = document.getElementById("pkdexGrid");
  var moreBtn = document.getElementById("pkdexMore");
  var spotlightEl = document.getElementById("pkdexSpotlight");
  var evidenceBtns = Array.prototype.slice.call(root.querySelectorAll("[data-pkdex-evidence]"));
  var genBtns = Array.prototype.slice.call(root.querySelectorAll("[data-pkdex-gen]"));

  var PAGE_SIZE = 48;
  var state = {
    posts: [],
    species: [],
    byNdex: Object.create(null),
    evidence: "all",
    gen: 0,
    sort: "mentions",
    query: "",
    shown: PAGE_SIZE,
    activeNdex: null
  };

  var UI = {
    zh: {
      count: "显示 %n% / 共 %t% 种",
      empty: "没有匹配的宝可梦物种，请尝试更短的名称、图鉴号或清除筛选条件。",
      designer: "官方确认设计者",
      designerNone: "暂无公开一手出处确认具体个人设计者（参见历作制作名单）",
      designerAdd: "本站补充一手出处",
      designerUnsure: "存疑 / 部分确认",
      sources: "一手出处：",
      mentionsHead: "全站文献提及与幕后段落",
      mentionsNone: "当前暂无正文点名提及记录（仅收录于设计者出处表）。",
      primaryTag: { interview: "专访", scan: "原刊扫描", feature: "媒体专题", long: "长文考证", topic: "官方专题", other: "文献", doc: "文档", blog: "GF博客" },
      viewDossier: "展开完整创作史档案",
      closeDossier: "收起档案卡",
      copyLink: "复制物种档案链接",
      copied: "已复制链接",
      searchAll: "在检索中心搜「%q%」全部 %n% 篇提及 →",
      designersTable: "在设计者总表查看 →",
      mentionsBadge: "%p% 篇专访/扫描",
      blogsBadge: "+ %b% 篇博客"
    },
    en: {
      count: "Showing %n% of %t% species",
      empty: "No matching Pokémon species found. Try a shorter name, National Dex #, or clear filters.",
      designer: "Verified Designer Attribution",
      designerNone: "No individual designer confirmed in public primary sources yet",
      designerAdd: "Added from primary source",
      designerUnsure: "Uncertain / partial",
      sources: "Primary sources: ",
      mentionsHead: "Archive Mentions & Paragraph Deep Links",
      mentionsNone: "No body-text mentions indexed yet (listed via designer provenance).",
      primaryTag: { interview: "Interview", scan: "Print Scan", feature: "Feature", long: "Analysis", topic: "Topic", other: "Record", doc: "Doc", blog: "GF Blog" },
      viewDossier: "Open full creation dossier",
      closeDossier: "Close dossier",
      copyLink: "Copy species link",
      copied: "Copied!",
      searchAll: "Search all %n% records mentioning “%q%” →",
      designersTable: "View in Designers table →",
      mentionsBadge: "%p% interviews/scans",
      blogsBadge: "+ %b% blogs"
    },
    ja: {
      count: "%t%種中 %n%種を表示",
      empty: "一致するポケモンが見つかりません。別の名前・図鑑番号を試すかフィルタを解除してください。",
      designer: "判明している担当デザイナー・一次出典",
      designerNone: "個人デザイナーを特定できる公開一次出典は未確認",
      designerAdd: "一次出典からの補足",
      designerUnsure: "要確認",
      sources: "出典：",
      mentionsHead: "収録インタビュー・雑誌記事での言及段落",
      mentionsNone: "本文での言及記録はまだありません（デザイナー出典表のみ収録）。",
      primaryTag: { interview: "インタビュー", scan: "雑誌スキャン", feature: "特集", long: "考察", topic: "公式トピック", other: "記事", doc: "資料", blog: "GFブログ" },
      viewDossier: "制作史カルテを開く",
      closeDossier: "閉じる",
      copyLink: "この種族へのリンクをコピー",
      copied: "コピーしました",
      searchAll: "検索センターで「%q%」の全 %n% 件を見る →",
      designersTable: "デザイナー一覧で見る →",
      mentionsBadge: "記事・雑誌 %p% 件",
      blogsBadge: "+ ブログ %b% 件"
    }
  };

  function getLang() {
    if (typeof window.pokeamiceRefLang === "function") return window.pokeamiceRefLang();
    var host = document.querySelector("[data-ref-lang]");
    return (host && host.getAttribute("data-ref-lang")) || "zh";
  }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function padDex(n) {
    var s = String(n);
    while (s.length < 4) s = "0" + s;
    return "#" + s;
  }

  function fold(s) {
    return String(s || "")
      .normalize("NFKD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .trim();
  }

  function pickName(sp, lang) {
    if (lang === "en") return sp.en || sp.zh;
    if (lang === "ja") return sp.ja || sp.zh;
    return sp.zh;
  }

  function pickSecondary(sp, lang) {
    if (lang === "en") return sp.ja + " · " + sp.zh;
    if (lang === "ja") return sp.en + " · " + sp.zh;
    return sp.ja + " · " + sp.en;
  }

  function pickField(obj, base, lang) {
    if (lang === "en") return obj[base + "_en"] || obj[base + "_zh"] || obj[base] || "";
    if (lang === "ja") return obj[base + "_ja"] || obj[base + "_zh"] || obj[base] || "";
    return obj[base + "_zh"] || obj[base] || "";
  }

  function articleUrl(post, anchor, lang) {
    var u = post.u;
    if (lang === "en" && post.en) {
      u += (u.indexOf("?") === -1 ? "?lang=en" : "&lang=en");
    }
    if (anchor) u += "#segment-" + anchor;
    return u;
  }

  function matchesSpecies(sp, terms) {
    if (state.gen > 0 && sp.gen !== state.gen) return false;
    var hasDes = sp.designers && sp.designers.some(function (d) { return d.id !== "unknown-a"; });
    var hasPri = sp.counts && sp.counts.primary > 0;
    if (state.evidence === "both" && !(hasDes && hasPri)) return false;
    if (state.evidence === "designer" && !(sp.designers && sp.designers.length > 0)) return false;
    if (state.evidence === "interview" && !hasPri) return false;

    if (!terms.length) return true;
    if (!sp._hay) {
      var parts = [
        sp.zh, sp.en, sp.ja,
        String(sp.ndex), padDex(sp.ndex),
        "gen" + sp.gen
      ];
      (sp.designers || []).forEach(function (d) {
        parts.push(d.zh, d.en, d.ja, d.subject_zh, d.subject_en, d.subject_ja);
      });
      sp._hay = fold(parts.join(" "));
    }
    return terms.every(function (t) {
      var cleanNum = t.replace(/^#0*/, "");
      if (/^\d+$/.test(cleanNum) && t.charAt(0) === "#") {
        return String(sp.ndex) === cleanNum;
      }
      return sp._hay.indexOf(t) !== -1;
    });
  }

  function renderSpotlight(sp) {
    if (!spotlightEl) return;
    if (!sp) {
      spotlightEl.hidden = true;
      spotlightEl.innerHTML = "";
      return;
    }
    var lang = getLang();
    var t = UI[lang] || UI.zh;
    var primaryName = pickName(sp, lang);

    var spriteHtml = sp.sprite
      ? '<img class="pkdex-spot__sprite" src="' + esc(spriteBase + sp.sprite + ".png") + '" alt="" width="96" height="96" decoding="async">'
      : '<span class="pkdex-spot__crest" aria-hidden="true">' + esc(padDex(sp.ndex)) + "</span>";

    var designersHtml = "";
    if (sp.designers && sp.designers.length > 0) {
      designersHtml = '<ul class="pkdex-spot__designers">' + sp.designers.map(function (d) {
        var dName = lang === "en" ? d.en : (lang === "ja" ? d.ja : d.zh);
        var subj = pickField(d, "subject", lang);
        var role = pickField(d, "role", lang);
        var remark = pickField(d, "remark", lang);
        var note = pickField(d, "note", lang);
        var pUrl = d.person_url + (lang !== "zh" ? (d.person_url.indexOf("#") !== -1 ? "" : "?lang=" + lang) : "");
        var tags = [];
        if (subj && subj !== primaryName) tags.push('<span class="pkdex-tag pkdex-tag--form">' + esc(subj) + "</span>");
        if (role) tags.push('<span class="pkdex-tag">' + esc(role) + "</span>");
        if (d.supp) tags.push('<span class="pkdex-tag pkdex-tag--supp">' + esc(t.designerAdd) + "</span>");
        if (d.unsure) tags.push('<span class="pkdex-tag pkdex-tag--unsure">' + esc(t.designerUnsure) + "</span>");

        var refsHtml = "";
        if (d.refs && d.refs.length) {
          refsHtml = '<div class="pkdex-spot__refs"><span>' + esc(t.sources) + "</span>" + d.refs.map(function (r) {
            var rLabel = lang === "en" ? (r.en || r.zh) : (lang === "ja" ? (r.ja || r.zh) : r.zh);
            if (r.url) {
              var ext = r.internal ? "" : ' target="_blank" rel="noopener"';
              return '<a class="pkdex-ref-link" href="' + esc(r.url) + '"' + ext + ">[" + esc(r.code) + "] " + esc(rLabel) + "</a>";
            }
            return '<span class="pkdex-ref-text">[' + esc(r.code) + "] " + esc(rLabel) + "</span>";
          }).join(" ") + "</div>";
        }

        return (
          '<li class="pkdex-spot__designer-item">' +
            '<div class="pkdex-spot__designer-main">' +
              '<a class="pkdex-spot__designer-name" href="' + esc(pUrl) + '">' + esc(dName) + "</a> " +
              tags.join(" ") +
              (remark ? ' <span class="pkdex-spot__remark">(' + esc(remark) + ")</span>" : "") +
            "</div>" +
            (note ? '<p class="pkdex-spot__note">' + esc(note) + "</p>" : "") +
            refsHtml +
          "</li>"
        );
      }).join("") + "</ul>";
    } else {
      designersHtml = '<p class="pkdex-spot__muted">' + esc(t.designerNone) + "</p>";
    }

    var mentionsHtml = "";
    if (sp.mentions && sp.mentions.length > 0) {
      mentionsHtml = '<ul class="pkdex-spot__mentions">' + sp.mentions.map(function (row) {
        var post = state.posts[row[0]];
        if (!post) return "";
        var anchors = row[1] || [];
        var firstAnc = anchors.length ? anchors[0] : null;
        var title = (lang === "en" && post.te) ? post.te : post.t;
        var outlet = (lang === "en" && post.oe) ? post.oe : post.o;
        var excerpt = (lang === "en" && row[3]) ? row[3] : (row[2] || "");
        var kindLabel = t.primaryTag[post.k] || post.k;

        var segChips = anchors.map(function (a) {
          return '<a class="pkdex-seg pkdex-seg--link" href="' + esc(articleUrl(post, a, lang)) + '">§' + a + "</a>";
        }).join(" ");

        return (
          '<li class="pkdex-spot__mention pkdex-spot__mention--' + esc(post.k) + '">' +
            '<div class="pkdex-spot__mention-head">' +
              '<span class="pkdex-kind pkdex-kind--' + esc(post.k) + '">' + esc(kindLabel) + "</span>" +
              '<a class="pkdex-spot__mention-title" href="' + esc(articleUrl(post, firstAnc, lang)) + '">' + esc(title) + "</a>" +
              (segChips ? '<span class="pkdex-spot__segs">' + segChips + "</span>" : "") +
            "</div>" +
            '<div class="pkdex-spot__mention-meta">' +
              (outlet ? "<span>" + esc(outlet) + "</span> · " : "") +
              "<span>" + esc(post.d) + "</span>" +
            "</div>" +
            (excerpt ? '<blockquote class="pkdex-spot__excerpt">' + esc(excerpt) + "</blockquote>" : "") +
          "</li>"
        );
      }).join("") + "</ul>";
    } else {
      mentionsHtml = '<p class="pkdex-spot__muted">' + esc(t.mentionsNone) + "</p>";
    }

    var searchQueryName = sp.zh;
    var allSearchHref = searchBase + "?q=" + encodeURIComponent(searchQueryName);
    var designersHref = "/credits/designers/" + (lang !== "zh" ? "?lang=" + lang : "") + (sp.designers && sp.designers[0] ? "#d-" + sp.designers[0].id : "");

    spotlightEl.innerHTML =
      '<div class="pkdex-spot">' +
        '<header class="pkdex-spot__head">' +
          '<div class="pkdex-spot__identity">' +
            spriteHtml +
            "<div>" +
              '<p class="pkdex-spot__kicker">' + esc(padDex(sp.ndex)) + " · Gen " + sp.gen + "</p>" +
              '<h2 class="pkdex-spot__title">' + esc(primaryName) + "</h2>" +
              '<p class="pkdex-spot__aliases">' + esc(pickSecondary(sp, lang)) + "</p>" +
            "</div>" +
          "</div>" +
          '<div class="pkdex-spot__actions">' +
            '<button type="button" class="pkdex-btn" data-pkdex-copy="' + sp.ndex + '">' + esc(t.copyLink) + "</button>" +
            '<button type="button" class="pkdex-btn pkdex-btn--close" data-pkdex-close>' + esc(t.closeDossier) + " ×</button>" +
          "</div>" +
        "</header>" +
        '<div class="pkdex-spot__cols">' +
          '<div class="pkdex-spot__col pkdex-spot__col--designer">' +
            "<h3>" + esc(t.designer) + "</h3>" +
            designersHtml +
            (sp.designers && sp.designers.length ? '<p class="pkdex-spot__footlink"><a href="' + esc(designersHref) + '">' + esc(t.designersTable) + "</a></p>" : "") +
          "</div>" +
          '<div class="pkdex-spot__col pkdex-spot__col--mentions">' +
            "<h3>" + esc(t.mentionsHead) + " <small>(" + sp.counts.total + ")</small></h3>" +
            mentionsHtml +
            (sp.counts.total > 0 ? '<p class="pkdex-spot__footlink"><a href="' + esc(allSearchHref) + '">' + esc(t.searchAll.replace("%q%", primaryName).replace("%n%", sp.counts.total)) + "</a></p>" : "") +
          "</div>" +
        "</div>" +
      "</div>";
    spotlightEl.hidden = false;
  }

  function renderCard(sp, lang, t) {
    var primaryName = pickName(sp, lang);
    var isSelected = state.activeNdex === sp.ndex;
    var spriteHtml = sp.sprite
      ? '<img class="pkdex-card__sprite" src="' + esc(spriteBase + sp.sprite + ".png") + '" alt="" width="64" height="64" loading="lazy" decoding="async">'
      : '<span class="pkdex-card__crest" aria-hidden="true">' + esc(padDex(sp.ndex)) + "</span>";

    var dNames = [];
    (sp.designers || []).forEach(function (d) {
      var nm = lang === "en" ? d.en : (lang === "ja" ? d.ja : d.zh);
      if (dNames.indexOf(nm) === -1) dNames.push(nm);
    });

    var samples = (sp.mentions || []).slice(0, 3).map(function (row) {
      var post = state.posts[row[0]];
      if (!post) return "";
      var anc = row[1] && row[1].length ? row[1][0] : null;
      var title = (lang === "en" && post.te) ? post.te : post.t;
      return (
        "<li>" +
          '<a href="' + esc(articleUrl(post, anc, lang)) + '">' + esc(title) + "</a>" +
          (anc ? ' <span class="pkdex-seg">§' + anc + "</span>" : "") +
        "</li>"
      );
    }).join("");

    var countsLine = [];
    if (sp.counts.primary > 0) countsLine.push(t.mentionsBadge.replace("%p%", sp.counts.primary));
    if (sp.counts.blog > 0) countsLine.push(t.blogsBadge.replace("%b%", sp.counts.blog));

    return (
      '<article class="pkdex-card' + (isSelected ? " is-active" : "") + '" id="ndex-' + sp.ndex + '" data-ndex="' + sp.ndex + '">' +
        '<div class="pkdex-card__top">' +
          spriteHtml +
          '<div class="pkdex-card__title-wrap">' +
            '<span class="pkdex-card__dex">' + esc(padDex(sp.ndex)) + " · Gen " + sp.gen + "</span>" +
            '<h2 class="pkdex-card__name"><button type="button" class="pkdex-card__open" data-pkdex-open="' + sp.ndex + '">' + esc(primaryName) + "</button></h2>" +
            '<p class="pkdex-card__sub">' + esc(pickSecondary(sp, lang)) + "</p>" +
          "</div>" +
        "</div>" +
        (dNames.length
          ? '<p class="pkdex-card__designer"><span class="pkdex-card__badge">' + esc(lang === "en" ? "Designer" : (lang === "ja" ? "担当" : "设计者")) + "</span> <strong>" + esc(dNames.join(lang === "en" ? ", " : "、")) + "</strong></p>"
          : "") +
        (samples ? '<ul class="pkdex-card__samples">' + samples + "</ul>" : "") +
        '<footer class="pkdex-card__foot">' +
          '<span class="pkdex-card__counts">' + esc(countsLine.join(" ")) + "</span>" +
          '<button type="button" class="pkdex-card__action" data-pkdex-open="' + sp.ndex + '">' + esc(t.viewDossier) + " →</button>" +
        "</footer>" +
      "</article>"
    );
  }

  function render() {
    if (!state.species.length) return;
    var lang = getLang();
    var t = UI[lang] || UI.zh;
    var terms = fold(state.query).split(/\s+/).filter(Boolean);

    var filtered = state.species.filter(function (sp) {
      return matchesSpecies(sp, terms);
    });

    if (state.sort === "mentions") {
      filtered.sort(function (a, b) {
        var scoreA = a.counts.primary * 4 + (a.designers.length ? 6 : 0) + Math.min(a.counts.blog, 5);
        var scoreB = b.counts.primary * 4 + (b.designers.length ? 6 : 0) + Math.min(b.counts.blog, 5);
        return scoreB - scoreA || a.ndex - b.ndex;
      });
    } else {
      filtered.sort(function (a, b) { return a.ndex - b.ndex; });
    }

    var slice = filtered.slice(0, state.shown);
    if (!slice.length) {
      gridEl.innerHTML = '<p class="pkdex-empty">' + esc(t.empty) + "</p>";
    } else {
      gridEl.innerHTML = slice.map(function (sp) { return renderCard(sp, lang, t); }).join("");
    }

    if (countEl) {
      countEl.textContent = t.count.replace("%n%", slice.length).replace("%t%", filtered.length);
    }
    if (moreBtn) {
      moreBtn.hidden = filtered.length <= slice.length;
    }
    if (state.activeNdex && state.byNdex[state.activeNdex]) {
      renderSpotlight(state.byNdex[state.activeNdex]);
    } else {
      renderSpotlight(null);
    }
  }

  function selectSpecies(ndex, scrollSpotlight) {
    var n = parseInt(ndex, 10);
    if (!n || !state.byNdex[n]) {
      state.activeNdex = null;
      renderSpotlight(null);
      return;
    }
    state.activeNdex = n;
    render();
    try {
      var u = new URL(location.href);
      u.hash = "ndex-" + n;
      history.replaceState(history.state, "", u.pathname + u.search + u.hash);
    } catch (_) {}
    if (scrollSpotlight && spotlightEl) {
      var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      spotlightEl.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "nearest" });
    }
  }

  function syncFromLocation() {
    var m = /^#ndex-(\d+)$/i.exec(location.hash || "");
    var params = new URLSearchParams(location.search);
    var monParam = params.get("mon") || params.get("ndex");
    var qParam = params.get("q");
    if (qParam && queryInput && !queryInput.value) {
      queryInput.value = qParam;
      state.query = qParam;
    }
    var target = m ? parseInt(m[1], 10) : (monParam ? parseInt(monParam, 10) : null);
    if (target && state.byNdex[target]) {
      state.activeNdex = target;
      render();
      if (spotlightEl) spotlightEl.scrollIntoView({ behavior: "auto", block: "start" });
    }
  }

  // Event bindings
  if (queryInput) {
    queryInput.addEventListener("input", function () {
      state.query = queryInput.value;
      state.shown = PAGE_SIZE;
      render();
    });
  }

  if (sortSelect) {
    sortSelect.addEventListener("change", function () {
      state.sort = sortSelect.value;
      state.shown = PAGE_SIZE;
      render();
    });
  }

  evidenceBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.evidence = btn.getAttribute("data-pkdex-evidence") || "all";
      state.shown = PAGE_SIZE;
      evidenceBtns.forEach(function (b) {
        var on = b === btn;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", String(on));
      });
      render();
    });
  });

  genBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.gen = parseInt(btn.getAttribute("data-pkdex-gen") || "0", 10);
      state.shown = PAGE_SIZE;
      genBtns.forEach(function (b) {
        var on = b === btn;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", String(on));
      });
      render();
    });
  });

  if (moreBtn) {
    moreBtn.addEventListener("click", function () {
      state.shown += PAGE_SIZE;
      render();
    });
  }

  root.addEventListener("click", function (ev) {
    var t = ev.target && ev.target.closest ? ev.target : null;
    if (!t) return;
    var openBtn = t.closest("[data-pkdex-open]");
    if (openBtn) {
      ev.preventDefault();
      selectSpecies(openBtn.getAttribute("data-pkdex-open"), true);
      return;
    }
    if (t.closest("[data-pkdex-close]")) {
      state.activeNdex = null;
      try {
        var u = new URL(location.href);
        u.hash = "";
        history.replaceState(history.state, "", u.pathname + u.search);
      } catch (_) {}
      render();
      return;
    }
    var copyBtn = t.closest("[data-pkdex-copy]");
    if (copyBtn) {
      var n = copyBtn.getAttribute("data-pkdex-copy");
      var shareUrl = location.origin + location.pathname + location.search + "#ndex-" + n;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(shareUrl).then(function () {
          var lang = getLang();
          var ui = UI[lang] || UI.zh;
          copyBtn.textContent = ui.copied;
          setTimeout(function () { copyBtn.textContent = ui.copyLink; }, 1600);
        });
      }
      return;
    }
    // Clicking card surface outside links opens its dossier
    var card = t.closest(".pkdex-card");
    if (card && !t.closest("a, button")) {
      selectSpecies(card.getAttribute("data-ndex"), true);
    }
  });

  window.addEventListener("hashchange", syncFromLocation);
  window.addEventListener("pokeamice:ref-lang", function () {
    render();
  });

  fetch(indexUrl, { credentials: "same-origin" })
    .then(function (r) { return r.json(); })
    .then(function (data) {
      state.posts = data.posts || [];
      state.species = data.species || [];
      state.species.forEach(function (sp) {
        state.byNdex[sp.ndex] = sp;
      });
      syncFromLocation();
      render();
    })
    .catch(function () {});
})();

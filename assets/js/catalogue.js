/* The catalogue: the entries of the library as cards, narrowed by the rail's
   filters and powered by window.PokeAmiceSearch (Pagefind full-text + Pokémon
   synonyms/abbreviations + TC/SC normalization + relevance ranking + entity
   direct-hits + <mark> passage highlights). Shared by /search/ and the home page. */
(function () {
  "use strict";

  function init() {
    const queryInput = document.getElementById("filteredSearchQuery");
    const resultList = document.getElementById("filteredSearchResults");
    const status = document.getElementById("searchStatus");
    if (!queryInput || !resultList) return;

    const form = document.querySelector("[data-search-lab-form]");
    const resetButtons = Array.from(document.querySelectorAll("[data-search-reset]"));
    const modeButtons = Array.from(document.querySelectorAll("[data-search-mode]"));
    const dimButtons = Array.from(document.querySelectorAll("[data-dim]"));
    const entityHost = document.getElementById("searchEntityHits");
    const hintsHost = document.getElementById("searchHints");
    const aiPanel = document.getElementById("deepseekLocalPanel");
    const aiButton = document.getElementById("deepseekSearchButton");
    const aiEndpoint = document.getElementById("deepseekEndpoint");
    const aiOutput = document.getElementById("deepseekOutput");

    // Local-only DeepSeek proxy panel stays hidden on public docs.pokeamice.com
    if (aiPanel && (window.location.hostname === "127.0.0.1" || window.location.hostname === "localhost")) {
      aiPanel.hidden = false;
    }

    const filterEls = {
      person: document.getElementById("searchPersonFilter"),
      work: document.getElementById("searchWorkFilter"),
      year: document.getElementById("searchYearFilter"),
      source: document.getElementById("searchSourceFilter"),
      type: document.getElementById("searchTypeFilter"),
      collection: document.getElementById("searchCollectionFilter"),
      proof: document.getElementById("searchProofFilter"),
      lang: document.getElementById("searchLangFilter")
    };

    const PEOPLE_BASE = window.pokeamicePeopleBase || "/people/";
    const PAGE = parseInt(resultList.dataset.pageSize || "60", 10) || 60;
    const dataUrl = resultList.dataset.catalogue || "";
    const prerendered = resultList.dataset.prerendered === "true";
    const compact = resultList.dataset.compact === "true";
    // /search/ draws its results as a one-column list of rows; the home page keeps its cards
    const listMode = resultList.dataset.layout === "list";
    const isSearchPage = !prerendered && window.location.pathname.indexOf("/search") !== -1;

    const sortEl = document.getElementById("searchSort");
    const moreButton = document.getElementById("searchMore");
    const defaultSort = sortEl ? sortEl.value : "date-desc";

    let items = (window.pokeamiceSearchSeed || []).slice();
    let loaded = items.length > 0;
    let loading = null;
    let pendingParams = null;
    let lastEntries = [];
    let lastParsed = null;
    let shown = PAGE;
    let touched = false;
    let manualSortWhileQuery = false;
    let searchSeq = 0;
    let shownSeq = 0;
    let inputTimer = null;

    function api() {
      return window.PokeAmiceSearch || null;
    }

    function escapeHtml(value) {
      return String(value || "").replace(/[&<>"']/g, function (char) {
        return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[char];
      });
    }

    function normalize(value) {
      return api() ? api().normalizeText(value) : String(value || "").toLowerCase().trim();
    }

    function contentType(raw) {
      if (api()) return api().contentType(raw);
      const text = String(raw || "");
      if (/gamefreak_director_column|gamefreak_masuda_lineblog|gamefreak_legacy_blog|game freak 博客/i.test(text)) return "Game Freak 博客";
      if (/scan|扫描/i.test(text)) return "扫描翻译";
      if (/interview|访谈/i.test(text)) return "访谈翻译";
      if (/translation|翻译/i.test(text)) return "翻译";
      if (/document|文档/i.test(text)) return "文档";
      return text || "文章";
    }

    function typeClass(label) {
      return { "扫描翻译": "scan", "访谈翻译": "interview", "Game Freak 博客": "blog", "文档": "doc" }[label] || "article";
    }

    // ---- 综合推荐 feed scoring (depth-rebalanced via PokeAmiceSearch.buildBalancedFeed) ----
    let feedSeed = Date.now() % 100000;
    const RECENT_KEY = "pokeamice.recent";
    const shuffleButtons = Array.from(document.querySelectorAll("[data-feed-shuffle]"));

    function recentReads() {
      try { return JSON.parse(window.localStorage.getItem(RECENT_KEY) || "[]"); } catch (e) { return []; }
    }

    function rememberRead(entry) {
      try {
        const list = recentReads().filter(function (r) { return r.url !== entry.url; });
        list.unshift(entry);
        window.localStorage.setItem(RECENT_KEY, JSON.stringify(list.slice(0, 10)));
      } catch (e) { /* ignore */ }
    }

    function feedLead() {
      const tally = new Map();
      items.forEach(function (it) {
        (it.people || []).concat(it.works || []).forEach(function (n) { tally.set(n, (tally.get(n) || 0) + 1); });
      });
      const many = items.length / 4;
      const recent = recentReads();
      const names = [];
      if (recent.length) {
        recent.slice(0, 8).forEach(function (r) { names.push.apply(names, (r.people || []).concat(r.works || [])); });
      } else {
        items.slice().sort(function (a, b) { return String(b.date || "").localeCompare(String(a.date || "")); }).slice(0, 3)
          .forEach(function (it) { names.push.apply(names, (it.people || []).concat(it.works || [])); });
      }
      return new Set(names.filter(function (n) { return (tally.get(n) || 0) <= many; }));
    }

    function feedScores() {
      const lead = feedLead();
      const now = Date.now();
      const scores = new Map();
      items.forEach(function (it, i) {
        const age = (now - (Date.parse(it.date) || now)) / 86400000;
        let s = age < 8 ? 40 : age < 31 ? 32 : age < 91 ? 24 : age < 366 ? 16 : age < 1096 ? 10 : 5;
        const h = it.hits || 0;
        s += h >= 200 ? 30 : h >= 100 ? 26 : h >= 50 ? 22 : h >= 20 ? 16 : h >= 10 ? 10 : h >= 3 ? 5 : 0;
        s += ((i * 104729 + feedSeed * 7919) % 1009) % 31;
        if ((it.people || []).some(function (n) { return lead.has(n); }) || (it.works || []).some(function (n) { return lead.has(n); })) s += 20;
        scores.set(it, s);
      });
      return scores;
    }

    function getFilters() {
      return {
        query: String(queryInput.value || "").trim(),
        person: filterEls.person ? filterEls.person.value : "",
        work: filterEls.work ? filterEls.work.value : "",
        year: filterEls.year ? filterEls.year.value : "",
        source: filterEls.source ? filterEls.source.value : "",
        type: filterEls.type ? filterEls.type.value : "",
        collection: filterEls.collection ? filterEls.collection.value : "",
        proof: filterEls.proof ? filterEls.proof.value : "",
        lang: filterEls.lang ? filterEls.lang.value : ""
      };
    }

    function langBucket(raw) {
      const v = String(raw || "").toLowerCase().trim();
      if (!v || v === "unknown") return "";
      if (v === "ja" || v.indexOf("ja-") === 0 || v === "japanese" || v === "日语") return "ja";
      if (v === "en" || v.indexOf("en-") === 0 || v === "english" || v === "英语") return "en";
      if (v === "zh" || v.indexOf("zh-") === 0 || v === "chinese" || v === "中文") return "zh";
      return "other";
    }

    function normalizeFilterParam(key, raw) {
      const v = String(raw || "").trim();
      if (!v) return "";
      if (key === "proof") {
        if (/^(done|verified|manual|已校对)$/i.test(v)) return "已校对";
        if (/^(draft|pending|machine|初译待校)$/i.test(v)) return "初译待校";
        return v;
      }
      if (key === "lang") {
        if (/^(other|其他|其他外语)$/i.test(v)) return "other";
        return langBucket(v) || v;
      }
      return v;
    }

    function optionList(values, fallback) {
      return `<option value="">${fallback}</option>` + values.map(function (value) {
        return `<option value="${escapeHtml(value)}">${escapeHtml(value)}</option>`;
      }).join("");
    }

    function setSelect(select, value, allowNew) {
      if (!select) return;
      const known = !value || Array.from(select.options).some(function (o) { return o.value === value; });
      if (!known) {
        if (!allowNew) return;
        const o = document.createElement("option");
        o.value = value;
        o.textContent = value;
        select.appendChild(o);
      }
      select.value = value;
    }

    function populateFilters() {
      const keep = getFilters();
      const people = new Set();
      const works = new Set();
      const years = new Set();
      const sources = new Set();
      const types = new Set();
      items.forEach(function (item) {
        (item.people || []).forEach(function (v) { if (v) people.add(v); });
        (item.works || []).forEach(function (v) { if (v) works.add(v); });
        if (item.year) years.add(String(item.year));
        sources.add(String(item.source || "未注明来源"));
        types.add(contentType(item.type));
      });
      if (filterEls.person) filterEls.person.innerHTML = optionList(Array.from(people).sort(), "全部人物");
      if (filterEls.work) filterEls.work.innerHTML = optionList(Array.from(works).sort(), "全部作品");
      if (filterEls.year) filterEls.year.innerHTML = optionList(Array.from(years).sort().reverse(), "全部年份");
      if (filterEls.source) filterEls.source.innerHTML = optionList(Array.from(sources).sort(), "全部来源");
      if (filterEls.type) filterEls.type.innerHTML = optionList(Array.from(types).sort(), "全部类型");
      setSelect(filterEls.person, keep.person, true);
      setSelect(filterEls.work, keep.work, true);
      setSelect(filterEls.year, keep.year, true);
      setSelect(filterEls.source, keep.source, true);
      setSelect(filterEls.type, keep.type, true);
      setSelect(filterEls.collection, keep.collection, false);
      setSelect(filterEls.proof, keep.proof, false);
      setSelect(filterEls.lang, keep.lang, false);
      if (pendingParams) {
        ["type", "work", "person", "year", "source", "collection", "proof", "lang"].forEach(function (k) {
          if (pendingParams.get(k) && filterEls[k]) setSelect(filterEls[k], normalizeFilterParam(k, pendingParams.get(k)), false);
        });
        pendingParams = null;
      }
    }

    function chips(values, cls, limit) {
      return (values || []).slice(0, limit).map(function (value) {
        return `<span class="${cls}">${escapeHtml(value)}</span>`;
      }).join("");
    }

    function proofLabel(value) {
      const v = String(value || "");
      if (/master|professional|manual|verified|done|source-checked|human-checked/.test(v)) return "已校对";
      if (/pending|machine|deepseek|draft/.test(v)) return "初译待校";
      return "";
    }

    function shape(item) {
      if (!item.cover) return "text";
      const s = item.size;
      return (s && s[0] > s[1] * 1.4) ? "wide" : "tall";
    }

    function coverBlock(item) {
      const label = item.publication || item.source || contentType(item.type);
      if (item.cover) {
        const s = item.size;
        const size = s ? ` width="${parseInt(s[0], 10)}" height="${parseInt(s[1], 10)}"` : "";
        const kind = item.cover_kind === "tile" || item.cover_kind === "portrait" ? ` search-result-card__cover--${item.cover_kind}` : "";
        return `<a class="search-result-card__cover${kind}" href="${escapeHtml(item.url)}" tabindex="-1" aria-hidden="true"><img src="${escapeHtml(item.cover)}" alt=""${size} loading="lazy" decoding="async"></a>`;
      }
      if (compact) return "";
      const initials = String(label).replace(/[（(].*$/, "").slice(0, 12);
      return `<a class="search-result-card__cover search-result-card__cover--blank" href="${escapeHtml(item.url)}" tabindex="-1" aria-hidden="true"><span>${escapeHtml(initials)}</span><small>${escapeHtml(item.year || "")}</small></a>`;
    }

    function renderEntityStrip(entities) {
      if (!entityHost) return;
      if (!entities || !entities.length) {
        entityHost.hidden = true;
        entityHost.innerHTML = "";
        return;
      }
      entityHost.hidden = false;
      entityHost.innerHTML =
        '<div class="search-lab__entities-head">直达人物 / 宝可梦 / 作品 / 专题</div>' +
        '<div class="pa-entity-strip">' +
        entities.map(function (ent) {
          const badge = ent.kind === "person" ? "人物" : ent.kind === "pokemon" ? "宝可梦" : ent.kind === "work" ? "作品" : "专题";
          let media = "";
          if ((ent.kind === "person" || ent.kind === "pokemon") && ent.avatar) {
            media = `<img class="pa-entity-card__avatar" src="${escapeHtml(ent.avatar)}" alt="" loading="lazy">`;
          } else if (ent.kind === "work" && ent.icon) {
            media = `<img class="pa-entity-card__icon" src="${escapeHtml(ent.icon)}" alt="" loading="lazy">`;
          } else if (ent.kind === "work" && ent.color) {
            media = `<span class="pa-entity-card__dot" style="background:linear-gradient(135deg,${escapeHtml(ent.color)} 50%,${escapeHtml(ent.color2 || ent.color)} 50%)"></span>`;
          }
          const dimKey = Object.keys(ent.filterParam || {})[0] || "";
          const dimVal = dimKey ? ent.filterParam[dimKey] : "";
          const sub = ent.count ? `${ent.count} 篇相关` : ent.sub;
          if (ent.url) {
            return (
              `<div class="pa-entity-card">` +
                `<a class="pa-entity-card__main" href="${escapeHtml(ent.url)}">${media}<span class="pa-entity-card__text"><strong>${escapeHtml(ent.label)}</strong><small>${badge} · ${escapeHtml(sub)}</small></span></a>` +
                (dimKey ? `<button type="button" class="pa-entity-card__filter" data-entity-dim="${escapeHtml(dimKey)}" data-entity-val="${escapeHtml(dimVal)}">筛选</button>` : "") +
              `</div>`
            );
          }
          return (
            `<div class="pa-entity-card">` +
              `<button type="button" class="pa-entity-card__main" data-entity-dim="${escapeHtml(dimKey)}" data-entity-val="${escapeHtml(dimVal)}">${media}<span class="pa-entity-card__text"><strong>${escapeHtml(ent.label)}</strong><small>${badge} · ${escapeHtml(sub)}</small></span></button>` +
            `</div>`
          );
        }).join("") +
        "</div>";
    }

    function renderHints() {
      if (!hintsHost) return;
      const engine = api();
      const suggested = engine ? engine.SUGGESTED_QUERIES : [];
      const recent = engine ? engine.getRecentQueries() : [];
      if (!suggested.length) return;
      const list = recent.length
        ? recent.slice(0, 3).map(function (q) { return { label: q, query: q, recent: true }; }).concat(suggested.slice(0, 5))
        : suggested.slice(0, 7);
      hintsHost.innerHTML =
        '<span class="search-lab__hints-label">试试搜：</span>' +
        list.map(function (s) {
          return `<button type="button" class="pa-search-chip${s.recent ? " is-recent" : ""}" data-hint-q="${escapeHtml(s.query)}">${escapeHtml(s.label)}</button>`;
        }).join("");
    }

    // A pagefind excerpt marks the index's own word pieces ("<mark>精灵</mark>球"); mark it again with the
    // query's terms (and their synonyms) so the passage shows the same words the title does. Kept as it
    // came when the query's terms are not in it (a stemmed or partial match).
    function tidySnippet(html) {
      if (!html || !api() || !lastParsed || html.indexOf("<mark>") === -1) return html;
      const box = document.createElement("div");
      box.innerHTML = html;
      const again = api().highlightPlainText(box.textContent, lastParsed, 0);
      return again.indexOf("<mark>") !== -1 ? again : html;
    }

    // One result on /search/: what it is and where it ran, the title, the passage, who is in it.
    // The cover is a thumbnail; works, topics and the proofreading badge are left to the post itself.
    function row(entry) {
      const item = entry.item || entry;
      const type = contentType(item.type);
      // the outlet without a trailing "（2026-11-27，…）" - the row prints the date on its own
      const pub = (item.publication ? (item.issue ? `${item.publication} ${item.issue}` : item.publication) : (item.source || ""))
        .replace(/\s*[（(][^（()）]*\d{4}[^（()）]*[）)]\s*$/, "");
      const proof = proofLabel(item.proof);
      const hasQuery = Boolean(lastParsed && lastParsed.terms.length);
      const leadPlain = item.excerpt || item.dek || "";

      const meta = [`<span class="srow__type">${escapeHtml(type)}</span>`];
      if (pub) meta.push(`<span class="srow__pub">${escapeHtml(pub)}</span>`);
      if (item.date) meta.push(`<span>${escapeHtml(item.date)}</span>`);
      if (item.pages) meta.push(`<span>${item.pages} 页扫描</span>`);
      if (proof === "初译待校") meta.push(`<span class="srow__draft"><i data-tip="机器初译，还没有人工逐句校对；引用前请对照原文">初译待校</i></span>`);

      const titleHtml = (hasQuery && api()) ? api().highlightPlainText(item.title, lastParsed, 0) : escapeHtml(item.title);
      let snippetHtml = "";
      if (hasQuery) snippetHtml = tidySnippet(entry.snippetHtml) || (api() ? api().highlightPlainText(leadPlain, lastParsed, 150) : escapeHtml(leadPlain));
      else if (leadPlain) snippetHtml = escapeHtml(leadPlain.length > 150 ? leadPlain.slice(0, 150) + "…" : leadPlain);
      const where = (hasQuery && entry.fromPagefind) ? `<b class="srow__where">正文${entry.segmentNum ? " §" + escapeHtml(entry.segmentNum) : ""}</b>` : "";
      const targetHref = (hasQuery && entry.deepUrl) ? entry.deepUrl : item.url;

      const names = item.people || [];
      const people = names.slice(0, 3).map(function (name, i) {
        const label = escapeHtml(String((item.people_labels || [])[i] || name).replace(/\s+·\s+.*$/, ""));
        const slug = (item.slugs || [])[i];
        return slug ? `<a class="is-person" href="${escapeHtml(PEOPLE_BASE + slug + "/")}">${label}</a>` : `<span class="is-person">${label}</span>`;
      }).join("、") + (names.length > 3 ? ` 等 ${names.length} 人` : "");

      const cover = item.cover
        ? `<a class="search-result-card__cover srow__thumb" href="${escapeHtml(item.url)}" tabindex="-1" aria-hidden="true"><img src="${escapeHtml(item.cover)}" alt="" loading="lazy" decoding="async"></a>`
        : "";

      return `
        <article data-pb-url="${escapeHtml(item.url)}" data-pb-title="${escapeHtml(item.title)}" data-pb-lead="${escapeHtml(String(leadPlain).slice(0, 220))}" data-pb-pub="${escapeHtml(pub)}" data-pb-orig="${escapeHtml(item.original_title || "")}" class="search-result-card search-result-card--row is-type-${typeClass(type)}${cover ? "" : " is-bare"}">
          <div class="search-result-card__body">
            <p class="srow__meta">${meta.join("")}</p>
            <h2 class="srow__title"><a href="${escapeHtml(targetHref)}">${titleHtml}</a></h2>
            ${snippetHtml ? `<p class="search-result-card__snippet srow__snippet">${where}${snippetHtml}</p>` : ""}
            ${people ? `<p class="srow__people">${people}</p>` : ""}
          </div>
          ${cover}
          <div class="search-result-card__facts"><button type="button" class="pb-btn${proof === "已校对" ? " is-done" : proof ? " is-draft" : ""}" aria-label="速览这一篇（长按分享）" aria-expanded="false"></button></div>
        </article>
      `;
    }

    function card(entry) {
      if (listMode) return row(entry);
      const item = entry.item || entry;
      const type = contentType(item.type);
      const pub = compact ? String(item.publication || item.source || "").replace(/\s*[（(].*$/, "") : (item.publication || item.source);
      const kickerParts = [type, compact ? pub : (item.publication ? (item.issue ? `${item.publication} ${item.issue}` : item.publication) : item.source)].filter(Boolean);
      const kicker = kickerParts.map(function (v) { return `<span>${escapeHtml(v)}</span>`; }).join("") +
        (entry.fromPagefind ? '<span class="is-fulltext-hit">正文命中</span>' : "");

      const facts = [];
      if (item.pages) facts.push(`${item.pages} 页扫描`);
      if (item.date) facts.push(item.date);
      const proof = proofLabel(item.proof);
      if (proof) facts.push(proof);

      const leadPlain = item.excerpt || item.dek || "暂无摘要";
      const hasQuery = Boolean(lastParsed && lastParsed.terms.length);
      const titleHtml = (hasQuery && api())
        ? api().highlightPlainText(item.title, lastParsed, 0)
        : escapeHtml(item.title);
      const snippetHtml = hasQuery
        ? (entry.snippetHtml || (api() ? api().highlightPlainText(leadPlain, lastParsed, 160) : escapeHtml(leadPlain)))
        : escapeHtml(leadPlain);

      const people = (item.people || []).slice(0, 4).map(function (name, i) {
        const av = (item.avatars || [])[i];
        const slug = (item.slugs || [])[i];
        const inner = `${av ? `<img src="${escapeHtml(av)}" alt="" loading="lazy">` : ""}${escapeHtml((item.people_labels || [])[i] || name)}`;
        const cls = `is-person${av ? " has-avatar" : ""}`;
        return slug ? `<a class="${cls}" href="${escapeHtml(PEOPLE_BASE + slug + "/")}">${inner}</a>` : `<span class="${cls}">${inner}</span>`;
      }).join("");

      const marks = compact ? (item.works || []).slice(0, 4).map(function (name, i) {
        const ic = (item.work_icons || [])[i] || "";
        const short = String(name).replace(/^宝可梦[ ：]/, "").replace(/^Pokémon /, "").slice(0, 8);
        if (ic.indexOf("color:") === 0) {
          const cs = ic.slice(6).split("|");
          const grad = `background: linear-gradient(135deg, ${escapeHtml(cs[0])} 50%, ${escapeHtml(cs[1] || cs[0])} 50%)`;
          if (cs[2]) return `<i class="is-mark is-mark--mascot" title="${escapeHtml(name)}" style="${grad}"><img src="${escapeHtml(cs[2])}" alt="${escapeHtml(name)}" loading="lazy"></i>`;
          return `<i class="is-mark is-mark--swatch" title="${escapeHtml(name)}" style="${grad}"><b>${escapeHtml(short)}</b></i>`;
        }
        const icons = ic.split("|").filter(Boolean);
        if (!icons.length) return `<i class="is-mark is-mark--text" title="${escapeHtml(name)}">${escapeHtml(short)}</i>`;
        return `<i class="is-mark" title="${escapeHtml(name)}">${icons.map(function (u, j) { return `<img src="${escapeHtml(u)}" alt="${j ? "" : escapeHtml(name)}" loading="lazy">`; }).join("")}</i>`;
      }).join("") : "";

      const works = compact ? "" : (item.works || []).slice(0, 3).map(function (name, i) {
        const ic = (item.work_icons || [])[i] || "";
        const label = escapeHtml(name);
        if (ic.indexOf("color:") === 0) {
          const cs = ic.slice(6).split("|");
          const c2 = cs[1] || cs[0];
          return `<span class="is-work has-swatch"><i class="work-swatch" style="background: linear-gradient(90deg, ${escapeHtml(cs[0])} 50%, ${escapeHtml(c2)} 50%)"></i>${label}</span>`;
        }
        const icons = ic.split("|").filter(Boolean);
        const before = icons[0] ? `<img src="${escapeHtml(icons[0])}" alt="" loading="lazy">` : "";
        const after = icons[1] ? `<img src="${escapeHtml(icons[1])}" alt="" loading="lazy">` : "";
        return `<span class="is-work${icons.length ? " has-icon" : ""}">${before}${label}${after}</span>`;
      }).join("");

      const topics = compact ? "" : chips(item.topics, "is-topic", 4);
      const showSnippet = !compact || hasQuery;

      return `
        <article data-pb-url="${escapeHtml(item.url)}" data-pb-title="${escapeHtml(item.title)}" data-pb-lead="${escapeHtml(String(leadPlain).slice(0, 220))}" data-pb-pub="${escapeHtml(item.publication ? (item.issue ? item.publication + " " + item.issue : item.publication) : (item.source || ""))}" data-pb-orig="${escapeHtml(item.original_title || "")}" class="search-result-card search-result-card--${escapeHtml(item.card || item.kind)} is-type-${typeClass(type)}${compact ? ` search-result-card--compact search-result-card--${shape(item)}` : ""}">
          ${coverBlock(item)}
          <div class="search-result-card__body">
            <div class="search-result-card__kicker">${kicker}</div>
            <h2><a href="${escapeHtml(item.url)}">${titleHtml}</a></h2>
            ${showSnippet ? `<p class="search-result-card__snippet">${snippetHtml}</p>` : ""}
            ${(people || works) ? `<div class="search-result-card__tags">${people}${works}</div>` : ""}
            ${topics ? `<div class="search-result-card__topics">${topics}</div>` : ""}
          </div>
          <div class="search-result-card__facts"><button type="button" class="pb-btn${proof === "已校对" ? " is-done" : proof ? " is-draft" : ""}" aria-label="速览这一篇（长按分享）" aria-expanded="false"></button>${facts.map(function (v) { return v === proof ? `<span><i data-tip="${proof === "已校对" ? "译文已经人工校对" : "机器初译，还没有人工逐句校对；引用前请对照原文"}">${escapeHtml(v)}</i></span>` : `<span>${escapeHtml(v)}</span>`; }).join("")}${marks ? `<span class="search-result-card__works" aria-label="提到的作品">${marks}</span>` : ""}</div>
        </article>
      `;
    }

    let masonryFrame = 0;
    function masonry() {
      if (!compact) return;
      if (masonryFrame) return;
      masonryFrame = window.requestAnimationFrame(function () {
        masonryFrame = 0;
        if (!resultList.clientWidth) return;
        const cards = Array.from(resultList.children);
        const columns = getComputedStyle(resultList).gridTemplateColumns.split(" ").length;
        if (columns < 2) {
          resultList.classList.remove("is-masonry");
          cards.forEach(function (c) { c.style.gridRowEnd = ""; });
          return;
        }
        resultList.classList.add("is-masonry");
        const gap = 8;
        const unit = 4;
        cards.forEach(function (c) {
          c.style.gridRowEnd = "span " + Math.max(1, Math.ceil((c.getBoundingClientRect().height + gap) / unit));
        });
      });
    }

    if (compact) {
      resultList.addEventListener("pb:relayout", masonry);
      if (window.ResizeObserver) new ResizeObserver(masonry).observe(resultList);
      else window.addEventListener("resize", masonry);
      resultList.addEventListener("load", masonry, true);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(masonry);
      masonry();
    }

    function syncUrl(filters) {
      if (!isSearchPage || !window.history || !window.history.replaceState) return;
      const params = new URLSearchParams();
      if (filters.query) params.set("q", filters.query);
      ["type", "collection", "person", "work", "year", "source", "proof", "lang"].forEach(function (k) {
        if (filters[k]) params.set(k, filters[k]);
      });
      const qs = params.toString();
      const target = window.location.pathname + (qs ? "?" + qs : "");
      try { window.history.replaceState(null, "", target); } catch (e) { /* ignore */ }
    }

    function sortEntries(entries, sortMode, hasQuery, filters) {
      const list = entries.slice();
      if (sortMode === "relevance" && hasQuery) {
        list.sort(function (a, b) {
          return (b.score || 0) - (a.score || 0) || String(b.item.date || "").localeCompare(String(a.item.date || ""));
        });
        return list;
      }
      if (sortMode === "feed" && api() && typeof api().buildBalancedFeed === "function") {
        const hasTypeFilter = Boolean(filters && (filters.type || filters.collection || filters.source));
        return api().buildBalancedFeed(list, {
          seed: feedSeed,
          lead: feedLead(),
          interleave: !hasTypeFilter && !hasQuery
        });
      }
      const scores = sortMode === "feed" ? feedScores() : null;
      list.sort(function (a, b) {
        const ia = a.item;
        const ib = b.item;
        if (scores) return (scores.get(ib) || 0) - (scores.get(ia) || 0) || String(ib.date || "").localeCompare(String(ia.date || ""));
        if (sortMode === "title") return String(ia.title).localeCompare(String(ib.title), "zh");
        const d = String(ia.date || "").localeCompare(String(ib.date || ""));
        return sortMode === "date-asc" ? d : -d;
      });
      return list;
    }

    function paintEntries(entries, filters, meta) {
      const hasQuery = Boolean(filters.query);
      const sortMode = sortEl ? sortEl.value : (hasQuery ? "relevance" : defaultSort);
      const sorted = sortEntries(entries, sortMode, hasQuery, filters);
      lastEntries = sorted;

      if (status && listMode) {
        const narrowed = hasQuery || ["person", "work", "year", "source", "type", "collection", "proof", "lang"].some(function (k) { return filters[k]; });
        const parts = [narrowed ? `<b>${sorted.length}</b> 条结果` : `全部 <b>${sorted.length}</b> 条`];
        if (meta && meta.relaxed) parts.push("没有同时含全部关键词的，已放宽为部分匹配");
        else if (meta && meta.pendingFulltext) parts.push("正在检索正文…");
        status.innerHTML = parts.join(" · ");
      } else if (status) {
        const parts = [`显示 ${Math.min(shown, sorted.length)} / ${sorted.length} 条`];
        if (meta && meta.relaxed) {
          parts.push("已放宽为部分关键词匹配");
        } else {
          parts.push(`库内共 ${items.length} 条`);
        }
        if (meta && meta.usedPagefind) parts.push("含访谈全文检索");
        else if (meta && meta.pendingFulltext) parts.push("正在检索正文…");
        status.textContent = parts.join(" · ");
      }

      if (moreButton) {
        moreButton.hidden = sorted.length <= shown;
        if (listMode) moreButton.textContent = `显示更多（还有 ${sorted.length - shown} 条）`;
      }
      if (listMode && hintsHost) hintsHost.hidden = hasQuery;
      resultList.dataset.prerendered = "false";

      dimButtons.forEach(function (b) {
        const el = filterEls[b.dataset.dim];
        b.classList.toggle("is-on", !!el && el.value === b.dataset.value);
      });
      syncFacets(filters);

      if (!sorted.length) {
        resultList.innerHTML = "<p class='search-lab__empty'>没有找到匹配结果。可以换用简称（如 ORAS、剑盾、Mega、社长问），或放宽筛选条件。</p>";
        masonry();
        return;
      }

      resultList.innerHTML = sorted.slice(0, shown).map(card).join("");
      masonry();
    }

    function render() {
      if (!loaded) { load().then(function () { if (loaded) render(); }); return; }
      const filters = getFilters();
      const hasQuery = Boolean(filters.query);

      // Auto-switch sort to relevance when user types a query; restore default when cleared
      if (sortEl) {
        if (hasQuery && !manualSortWhileQuery) {
          sortEl.value = "relevance";
        } else if (!hasQuery) {
          manualSortWhileQuery = false;
          if (sortEl.value === "relevance") sortEl.value = defaultSort;
        }
      }

      syncUrl(filters);
      const engine = api();

      if (!hasQuery || !engine) {
        lastParsed = null;
        renderEntityStrip([]);
        const filtered = items.filter(function (it) {
          if (filters.person && !(it.people || []).includes(filters.person)) return false;
          if (filters.work && !(it.works || []).includes(filters.work)) return false;
          if (filters.year && String(it.year) !== filters.year) return false;
          if (filters.source && String(it.source || "未注明来源") !== filters.source) return false;
          if (filters.type && contentType(it.type) !== filters.type) return false;
          if (filters.collection && !(it.col || []).includes(filters.collection)) return false;
          if (filters.proof && proofLabel(it.proof) !== filters.proof) return false;
          if (filters.lang && langBucket(it.lang) !== filters.lang) return false;
          if (filters.query) {
            const hay = normalize([it.title, it.display_title, it.original_title, it.excerpt, it.dek, (it.people || []).join(" "), (it.works || []).join(" "), (it.tags || []).join(" ")].join(" "));
            if (!filters.query.toLowerCase().split(/\s+/).every(function (t) { return hay.includes(t); })) return false;
          }
          return true;
        }).map(function (it) { return { item: it, score: 0, snippetHtml: "", fromPagefind: false }; });
        paintEntries(filtered, filters, null);
        return;
      }

      const callSeq = ++searchSeq;
      engine.search(filters.query, {
        filters: filters,
        pagefindLimit: 50,
        onFastResults: function (fast) {
          if (callSeq < shownSeq) return;
          shownSeq = callSeq;
          lastParsed = fast.query;
          renderEntityStrip(fast.entities);
          paintEntries(fast.results, filters, { relaxed: fast.relaxed, usedPagefind: false, pendingFulltext: fast.pendingFulltext });
        }
      }).then(function (full) {
        if (callSeq < shownSeq) return;
        shownSeq = callSeq;
        lastParsed = full.query;
        renderEntityStrip(full.entities);
        paintEntries(full.results, filters, { relaxed: full.relaxed, usedPagefind: full.usedPagefind, pendingFulltext: false });
      }).catch(function () {
        if (status) status.textContent = "检索出错，请稍后重试。";
      });
    }

    function load() {
      if (loaded) return Promise.resolve();
      if (loading) return loading;
      if (status && touched) status.textContent = "正在读取目录...";
      const engine = api();
      const loader = engine
        ? Promise.all([engine.loadCatalogue(), engine.loadEntities()]).then(function (pair) { return pair[0]; })
        : fetch(dataUrl, { credentials: "same-origin" }).then(function (r) {
            if (!r.ok) throw new Error(String(r.status));
            return r.json();
          });

      loading = loader.then(function (data) {
        items = Array.isArray(data) ? data : [];
        loaded = true;
        populateFilters();
      }).catch(function () {
        if (status && touched) status.textContent = "目录读取失败，请刷新重试。";
        loading = null;
      });
      return loading;
    }

    function change(immediate) {
      touched = true;
      shown = PAGE;
      clearTimeout(inputTimer);
      if (immediate) render();
      else inputTimer = setTimeout(render, 100);
    }

    function setMode(mode) {
      Object.values(filterEls).forEach(function (select) { if (select) select.value = ""; });
      if (mode === "interview" && filterEls.type) setSelect(filterEls.type, "访谈翻译", true);
      if (mode === "scan" && filterEls.type) setSelect(filterEls.type, "扫描翻译", true);
      change(true);
    }

    function applyQueryParams() {
      const params = new URLSearchParams(window.location.search);
      let any = false;
      if (params.get("q")) { queryInput.value = params.get("q"); any = true; }
      const keys = ["type", "work", "person", "year", "source", "collection", "proof", "lang"].filter(function (k) { return params.get(k) && filterEls[k]; });
      if (keys.length) {
        any = true;
        if (loaded) keys.forEach(function (k) { setSelect(filterEls[k], normalizeFilterParam(k, params.get(k)), false); });
        else pendingParams = params;
      }
      return any;
    }

    // Track recent reads for homepage kinship feed + recent searches
    resultList.addEventListener("click", function (event) {
      const link = event.target.closest ? event.target.closest("a[href]") : null;
      const cardEl = link && link.closest(".search-result-card");
      if (!cardEl) return;
      if (api() && queryInput.value.trim()) api().saveRecentQuery(queryInput.value);
      const url = link.getAttribute("href");
      const item = items.find(function (it) { return it.url === url; });
      rememberRead(item ? { url: url, people: item.people || [], works: item.works || [] } : {
        url: url,
        people: Array.from(cardEl.querySelectorAll(".is-person")).map(function (el) { return el.textContent.trim(); }),
        works: Array.from(cardEl.querySelectorAll(".is-mark[title], .is-work")).map(function (el) { return el.getAttribute("title") || el.textContent.trim(); })
      });
    });

    // Entity direct-hit inline filter button
    if (entityHost) {
      entityHost.addEventListener("click", function (event) {
        const btn = event.target.closest ? event.target.closest("[data-entity-dim]") : null;
        if (!btn) return;
        const dim = btn.getAttribute("data-entity-dim");
        const val = btn.getAttribute("data-entity-val");
        if (!dim || !filterEls[dim]) return;
        queryInput.value = "";
        Object.values(filterEls).forEach(function (select) { if (select) select.value = ""; });
        setSelect(filterEls[dim], val, true);
        change(true);
      });
    }

    if (hintsHost) {
      hintsHost.addEventListener("click", function (event) {
        const btn = event.target.closest ? event.target.closest("[data-hint-q]") : null;
        if (!btn) return;
        queryInput.value = btn.getAttribute("data-hint-q") || "";
        change(true);
        queryInput.focus();
      });
      renderHints();
    }

    // IME-safe Enter handling on search input (ime-safe-enter-submit)
    queryInput.addEventListener("keydown", function (event) {
      if (event.key === "Enter") {
        event.preventDefault();
        if (event.isComposing || event.keyCode === 229) return;
        if (api() && queryInput.value.trim()) api().saveRecentQuery(queryInput.value);
        change(true);
      }
    });

    if (form) {
      form.addEventListener("submit", function (event) {
        event.preventDefault();
        if (api() && queryInput.value.trim()) api().saveRecentQuery(queryInput.value);
        change(true);
      });
    }
    queryInput.addEventListener("input", function () { change(false); });
    Object.values(filterEls).forEach(function (select) { if (select) select.addEventListener("change", function () { change(true); }); });
    if (sortEl) {
      sortEl.addEventListener("change", function () {
        if (queryInput.value.trim()) manualSortWhileQuery = true;
        change(true);
      });
    }
    if (moreButton) {
      moreButton.addEventListener("click", function () {
        shown += PAGE;
        paintEntries(lastEntries, getFilters(), null);
      });
    }
    resetButtons.forEach(function (resetButton) {
      resetButton.addEventListener("click", function () {
        queryInput.value = "";
        manualSortWhileQuery = false;
        if (sortEl) sortEl.value = defaultSort;
        Object.values(filterEls).forEach(function (select) { if (select) select.value = ""; });
        change(true);
      });
    });
    modeButtons.forEach(function (button) {
      button.addEventListener("click", function () { setMode(button.dataset.searchMode); });
    });
    shuffleButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        feedSeed = (feedSeed + 137 + Math.floor(Math.random() * 997)) % 100000;
        if (sortEl) {
          manualSortWhileQuery = false;
          sortEl.value = "feed";
        }
        change(true);
      });
    });

    // Homepage dimension panel & topic shelf chips
    dimButtons.forEach(function (button) {
      button.addEventListener("click", function (event) {
        const el = filterEls[button.dataset.dim];
        if (!el) return;
        event.preventDefault();
        const next = el.value === button.dataset.value ? "" : button.dataset.value;
        if (button.closest("[data-topics]")) {
          queryInput.value = "";
          Object.values(filterEls).forEach(function (select) { if (select) select.value = ""; });
        }
        setSelect(el, next, true);
        change(true);
        closeFacets();
        const anchor = document.getElementById("overview") || resultList;
        if (window.matchMedia && window.matchMedia("(max-width: 900px)").matches) anchor.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });

    function closeFacets(except) {
      document.querySelectorAll(".fbar__item[open]").forEach(function (d) { if (d !== except) d.removeAttribute("open"); });
    }

    function syncFacets(filters) {
      document.querySelectorAll("[data-facet-val]").forEach(function (v) {
        const value = filters[v.dataset.facetVal] || "";
        const select = filterEls[v.dataset.facetVal];
        const option = value && select ? Array.from(select.options).find(function (o) { return o.value === value; }) : null;
        v.textContent = option ? option.textContent : value;
        const item = v.closest(".fbar__item");
        if (item) item.classList.toggle("is-set", !!value);
      });
      const any = !!(filters.query || filters.person || filters.work || filters.year || filters.source || filters.type || filters.collection || filters.proof || filters.lang);
      document.querySelectorAll("[data-fbar-clear]").forEach(function (b) { b.hidden = !any; });
    }

    document.querySelectorAll(".fbar__item").forEach(function (d) {
      d.addEventListener("toggle", function () { if (d.open) closeFacets(d); });
    });
    document.addEventListener("click", function (event) {
      if (!event.target.closest || !event.target.closest(".fbar__item")) closeFacets();
    });
    document.addEventListener("keydown", function (event) { if (event.key === "Escape") closeFacets(); });

    Array.from(document.querySelectorAll("[data-find]")).forEach(function (input) {
      const kind = input.dataset.find;
      const list = document.querySelector('[data-found="' + kind + '"]');
      const select = filterEls[kind];
      if (!list || !select) return;
      function run() {
        if (!loaded) { load().then(function () { if (loaded) run(); }); return; }
        const q = normalize(input.value);
        const all = input.hasAttribute("data-find-all");
        const hits = (q || all) ? Array.from(select.options).map(function (o) { return o.value; })
          .filter(function (v) { return v && (!q || normalize(v).includes(q)); }).slice(0, all ? 400 : 12) : [];
        list.innerHTML = hits.map(function (v) { return `<li><button type="button" data-pick="${escapeHtml(v)}">${escapeHtml(v)}</button></li>`; }).join("")
          || (q ? "<li class='fbar__none'>没有匹配的结果</li>" : "");
      }
      input.addEventListener("input", run);
      input.addEventListener("focus", function () { if (!loaded) load(); });
      if (input.hasAttribute("data-find-all")) {
        const panel = input.closest(".fbar__item");
        if (panel) panel.addEventListener("toggle", function () { if (panel.open && !list.children.length) run(); });
      }
      list.addEventListener("click", function (event) {
        const pick = event.target.closest ? event.target.closest("[data-pick]") : null;
        if (!pick) return;
        setSelect(select, pick.dataset.pick, true);
        input.value = "";
        list.innerHTML = "";
        change(true);
        closeFacets();
      });
    });

    Array.from(document.querySelectorAll("[data-q]")).forEach(function (el) {
      el.addEventListener("click", function (event) {
        event.preventDefault();
        Object.values(filterEls).forEach(function (select) { if (select) select.value = ""; });
        queryInput.value = queryInput.value.trim() === el.dataset.q ? "" : el.dataset.q;
        change(true);
        const anchor = document.getElementById("filteredSearchResults");
        if (anchor && window.matchMedia && window.matchMedia("(max-width: 900px)").matches) anchor.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });

    if (aiButton && aiEndpoint && aiOutput) {
      aiButton.addEventListener("click", function () {
        const query = queryInput.value.trim();
        const context = lastEntries.slice(0, 12).map(function (entry) {
          const item = entry.item || entry;
          return { title: item.title, type: contentType(item.type), source: item.source, date: item.date, excerpt: item.excerpt || item.dek };
        });
        aiOutput.hidden = false;
        aiOutput.textContent = "正在连接本地 DeepSeek 代理...";
        fetch(aiEndpoint.value, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ query: query, filters: getFilters(), context: context })
        }).then(function (response) {
          return response.json().then(function (data) {
            if (!response.ok) throw new Error(data.error || "AI 检索失败");
            aiOutput.textContent = data.answer || "没有返回内容。";
          });
        }).catch(function () {
          aiOutput.textContent = "尚未连接本地 AI 代理。可在本地运行 tools/deepseek-search-proxy.mjs 后重试。详情见编辑工作台。";
        });
      });
    }

    if (loaded) {
      populateFilters();
      applyQueryParams();
      render();
    } else if (applyQueryParams() || !prerendered) {
      touched = true;
      load().then(function () { if (loaded) render(); });
    } else {
      const idle = window.requestIdleCallback ? function (fn) { window.requestIdleCallback(fn, { timeout: 4000 }); } : function (fn) { setTimeout(fn, 1200); };
      idle(function () { if (!touched) load(); });
    }
  }

  function shelf() {
    const row = document.querySelector("[data-topics]");
    if (!row || (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches)) return;
    let hold = false, timer = 0;
    const step = function () {
      if (hold || row.scrollWidth <= row.clientWidth + 4) return;
      const chip = row.querySelector("a");
      const by = chip ? chip.getBoundingClientRect().width + 8 : 180;
      if (row.scrollLeft + row.clientWidth >= row.scrollWidth - 2) row.scrollTo({ left: 0, behavior: "smooth" });
      else row.scrollBy({ left: by, behavior: "smooth" });
    };
    const start = function () { if (!timer) timer = setInterval(step, 4500); };
    ["pointerenter", "focusin", "touchstart"].forEach(function (ev) { row.addEventListener(ev, function () { hold = true; }, { passive: true }); });
    ["pointerleave", "focusout", "touchend"].forEach(function (ev) { row.addEventListener(ev, function () { hold = false; }, { passive: true }); });
    document.addEventListener("visibilitychange", function () { hold = document.hidden; });
    setTimeout(start, 3000);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { init(); shelf(); });
  else { init(); shelf(); }
})();

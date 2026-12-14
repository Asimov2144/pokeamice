/*
  Quote and cite an article page.

  Reads the record _includes/cite-data.html writes (#cite-data) and gives the page four things:
    - a long copy from the article carries its source: who said it, where and when it ran, and
      a reference in the reader's chosen style (GB/T 7714 by default), with a link to the turn;
    - a small bar over a selection: copy as a quotation, make a quote card, copy the link;
    - a "引用" dialog with the page's reference in GB/T 7714, APA, MLA, Markdown and BibTeX;
    - the quote card: a PNG drawn on a canvas - the passage, the question it answered, the
      original wording if wanted, the speaker, and the full reference - to save, copy or share;
    - §N links on every turn and paragraph, and the errata report (a prefilled GitHub issue) -
      merged in from cite-feedback.js on 2026-12-14, so the page has one citation system:
      header "引用 · 报错", footer "复制引用 · 引用格式 · 报错 · 复制勘误卡片" (_includes/article-cite-feedback.html).

  Nothing here is required to read the page; without script the "引用" button stays hidden.
*/
(function () {
  "use strict";

  var dataEl = document.getElementById("cite-data");
  if (!dataEl || !window.getSelection) return;
  var D;
  try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }

  var JA = D.lang === "ja";
  var T = JA ? {
    cite: "引用", copyQuote: "引用をコピー", card: "引用画像", link: "リンク",
    copyFail: "コピーできませんでした。長押しでコピーしてください", copied: "コピーしました", copiedSrc: "出典付きでコピーしました", linkCopied: "リンクをコピーしました",
    copy: "コピー", download: "保存", copyImg: "画像をコピー", share: "共有", imgCopied: "画像をコピーしました",
    question: "質問", original: "原文", dark: "ダーク", autoCopy: "長い文をコピーするとき出典を付ける",
    whole: "段落全体", onlyText: "出典なし", textCopied: "出典なしでコピーしました", formats: "引用形式", save: "保存",
    close: "閉じる", excerpt: "抜粋", q: "Q", wholeTurn: "原文（段落全体）", accessed: "閲覧",
    origIn: "初出", origTitle: "原題", trans: "AI翻訳", sep: "、", colon: "：", page: function (p) { return "p." + p; },
    refCopied: "引用をコピーしました", errataCopied: "報告テンプレートをコピーしました", citeAt: "引用箇所：", unpin: "記事全体にする", draft: "",
    scanPage: function (n) { return "スキャン " + n + " 枚目"; }, segLink: function (n) { return "第 " + n + " 段落へのリンクをコピー（§" + n + "）"; },
    segCopied: function (n) { return "コピー済 §" + n; }
  } : {
    cite: "引用", copyQuote: "复制引文", card: "引文图", link: "链接",
    copyFail: "没能复制，请长按文字手动复制", copied: "已复制", copiedSrc: "已复制 · 附出处", linkCopied: "已复制链接",
    copy: "复制", download: "下载", copyImg: "复制图片", share: "分享", imgCopied: "已复制图片",
    question: "提问", original: "原文", dark: "深色", autoCopy: "复制长段文字时附上出处",
    whole: "整段", onlyText: "去掉出处", textCopied: "已复制 · 不带出处", formats: "引用格式", save: "保存图片",
    close: "关闭", excerpt: "节选", q: "问", wholeTurn: "原文 · 整段", accessed: "引用日期",
    origIn: "原载", origTitle: "原题", trans: "中译", sep: "，", colon: "：", page: function (p) { return "第 " + p + " 页"; },
    refCopied: "已复制引用", errataCopied: "已复制勘误卡片", citeAt: "引用位置：", unpin: "改为整篇", draft: "这篇是初译待校稿，引用前请核对原文。",
    scanPage: function (n) { return "扫描第 " + n + " 页"; }, segLink: function (n) { return "复制第 " + n + " 段的链接（§" + n + "）"; },
    segCopied: function (n) { return "已复制 §" + n; }
  };

  /* ---------------------------------------------------------------- settings */
  var KEY = "pa-cite";
  var prefs = { copy: true, style: "gbt", q: true, orig: false, dark: false };
  try { var saved = JSON.parse(localStorage.getItem(KEY) || "{}"); for (var k in saved) if (k in prefs) prefs[k] = saved[k]; } catch (e) {}
  function savePrefs() { try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch (e) {} }

  /* ---------------------------------------------------------------- cleaning */
  function clean(s) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim(); }
  // "[访谈翻译] 标题" -> "标题"
  function stripPrefix(s) { return clean(s).replace(/^(\[[^\]]{1,24}\]\s*)+/, ""); }
  // "的场昴树（企划领队）" -> name + role
  function nameRole(s) {
    var m = clean(s).match(/^(.*?)\s*[（(]([^（）()]*(?:[（(][^（）()]*[）)][^（）()]*)*)[）)]\s*$/);
    return m ? { name: m[1].trim(), role: m[2].trim() } : { name: clean(s), role: "" };
  }
  // split on 、 ， , × at the top level only - a role in brackets may hold commas of its own
  function splitNames(s) {
    var out = [], cur = "", depth = 0, str = String(s || "");
    for (var i = 0; i < str.length; i++) {
      var ch = str[i];
      if ("（(《「".indexOf(ch) >= 0) depth++;
      if ("）)》」".indexOf(ch) >= 0) depth = Math.max(0, depth - 1);
      if (depth === 0 && "、，,×;；".indexOf(ch) >= 0) { if (cur.trim()) out.push(cur.trim()); cur = ""; continue; }
      cur += ch;
    }
    if (cur.trim()) out.push(cur.trim());
    return out.map(nameRole).filter(function (p) { return p.name && p.name !== "未标注"; });
  }
  // an outlet's own brackets often repeat the date or the pages: "ファミ通.com（2024-03-13）"
  function cleanOutlet(s) {
    var t = clean(s);
    for (var i = 0; i < 2; i++) t = t.replace(/\s*[（(][^（）()]*(\d{4}|pp?\.|#|＃|第\s*\d|\d+\s*页)[^（）()]*[）)]\s*$/, "");
    return t;
  }
  function host(u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return ""; } }

  var people = splitNames(D.people || D.author);
  var roleOf = {};
  people.forEach(function (p) { if (p.role) roleOf[p.name] = p.role; });
  var title = stripPrefix(D.title || D.fullTitle);
  var origTitle = clean(D.origTitle);
  if (origTitle === title) origTitle = "";
  var outlet = cleanOutlet(D.outlet) || host(D.srcUrl);
  var issue = clean(D.issue);
  if (issue && outlet.indexOf(issue) >= 0) issue = "";
  var outletFull = outlet + (issue ? " " + issue : "");
  // the translator field records the process ("逐段校对", "DeepSeek 初译"); the translation of record is the site's
  var translator = JA ? D.site + "（" + T.trans + "）" : D.site;
  var pages = clean(D.pages).replace(/\s*[（(][^（）()]*[）)]\s*$/, "");
  var translated = D.translated !== false;
  var interviewer = cleanOutlet(nameRole(D.interviewer).name);
  var today = new Date();
  var todayISO = today.getFullYear() + "-" + pad(today.getMonth() + 1) + "-" + pad(today.getDate());
  function pad(n) { return (n < 10 ? "0" : "") + n; }

  var MON = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."];
  var MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var dp = (D.date || "").split("-").map(Number);
  function dateZh() { return (D.dateApprox ? (JA ? "" : "不晚于 ") : "") + D.date + (D.dateApprox && JA ? " 以前" : ""); }
  function dateAPA() { return D.dateApprox ? "ca. " + dp[0] : dp[0] + ", " + MONTH[dp[1] - 1] + " " + dp[2]; }
  function dateMLA(y, m, d) { return d + " " + MON[m - 1] + " " + y; }

  var kindWord = (function () {
    var k = (D.kind + " " + D.sourceKind).toLowerCase();
    if (/blog/.test(k)) return "Blog post";
    if (/memoir|column|serial/.test(k)) return "Column";
    if (/interview|talk|crosstalk/.test(k)) return "Interview";
    return "";
  })();

  /* ---------------------------------------------------------------- references */
  function namesGBT(list) {
    var n = list.map(function (p) { return p.name; });
    return n.length > 3 ? n.slice(0, 3).join(", ") + (JA ? ", ほか" : ", 等") : n.join(", ");
  }
  function namesAPA(list) {
    var n = list.map(function (p) { return p.name; });
    if (n.length <= 1) return n.join("");
    if (n.length > 20) n = n.slice(0, 19).concat(["… " + n[n.length - 1]]);
    return n.slice(0, -1).join(", ") + ", & " + n[n.length - 1];
  }
  function namesMLA(list) {
    var n = list.map(function (p) { return p.name; });
    if (n.length === 1) return n[0];
    if (n.length === 2) return n[0] + ", and " + n[1];
    return n.length ? n[0] + ", et al" : "";
  }
  function endDot(s) { return /[.。!?！？]$/.test(s) ? s : s + "."; }
  // GB/T 7714 gives the page quoted (引文页码) where a quotation has one, else the article's pages
  function origNote(atPage) {
    var bits = [], pg = atPage || pages;
    if (outletFull) bits.push(T.origIn + ": " + outletFull + ", " + dateZh() + (pg ? ": " + pg : ""));
    if (origTitle) bits.push(T.origTitle + ": " + origTitle);
    return bits.map(endDot).join(" ");
  }

  function ref(style, url, atPage) {
    var list = people;
    url = url || D.url;
    if (style === "apa") {
      var a = namesAPA(list);
      var head = a ? endDot(a) + " (" + dateAPA() + "). " + title : title + ". (" + dateAPA() + ")";
      return head + (kindWord ? " [" + kindWord + "]" : "") + (translated ? " (" + translator + ", Trans.)" : "") + ". " + D.site + ". " + url +
        (outletFull ? " (Original work published in " + outletFull + ")" : "");
    }
    if (style === "mla") {
      var m = namesMLA(list);
      return (m ? endDot(m) + " " : "") + "“" + endDot(title) + "” " +
        (kindWord === "Interview" && interviewer ? "Interview by " + endDot(interviewer) + " " : "") +
        (translated ? "Translated by " + translator + ", " : "") + D.site + ", " + url + ". " +
        (outletFull ? "Originally published in " + outletFull + ", " + (D.dateApprox ? "ca. " + dp[0] : dateMLA(dp[0], dp[1], dp[2])) + ". " : "") +
        "Accessed " + dateMLA(today.getFullYear(), today.getMonth() + 1, today.getDate()) + ".";
    }
    if (style === "bibtex") return bibtex(list, url);
    if (style === "md") {
      var who = list.map(function (p) { return p.name; }).join(JA ? "・" : "、");
      var pg = atPage ? T.page(atPage) : pages;
      var src = outletFull ? T.origIn + " " + outletFull + "（" + dateZh() + (pg ? T.sep + pg : "") + "）" : dateZh();
      var by = translated ? (JA ? translator : D.site + " " + T.trans) : D.site;
      return (who ? who + T.colon : "") + "[" + title.replace(/([\[\]])/g, "\\$1") + "](" + url + ")" + T.sep + src + T.sep + by + T.sep + T.accessed + " " + todayISO + (JA ? "" : "。");
    }
    // GB/T 7714-2015, electronic resource: 责任者. 题名[EB/OL]. 译者, 译. (发布日期)[引用日期]. 网址.
    var g = namesGBT(list);
    return (g ? g + ". " : "") + title + "[EB/OL]. " + (translated ? translator + ", " + (JA ? "訳" : "译") + ". " : "") + "[" + todayISO + "]. " + url + ". " + origNote(atPage);
  }

  function bibtex(list, url) {
    var key = "pokeamice:" + (D.date || "").replace(/-/g, "") + (D.slug ? "-" + String(D.slug).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 32) : "");
    var esc = function (s) { return String(s).replace(/([{}])/g, "\\$1"); };
    var note = [];
    if (outletFull) note.push(T.origIn + T.colon + outletFull + T.sep + dateZh() + (pages ? T.sep + pages : ""));
    if (origTitle) note.push(T.origTitle + T.colon + origTitle);
    if (translated) note.push((JA ? "訳" : "译") + T.colon + translator);
    if (D.proof === "draft" && !JA) note.push("初译待校");
    var f = [
      ["author", list.map(function (p) { return "{" + esc(p.name) + "}"; }).join(" and ")],
      ["title", "{" + esc(title) + "}"],
      ["howpublished", esc(D.site)],
      ["year", String(dp[0] || "")],
      ["month", D.dateApprox ? "" : (MONTH[dp[1] - 1] || "").slice(0, 3).toLowerCase()],
      ["url", url],
      ["urldate", todayISO],
      ["note", esc(note.join("；"))],
      ["language", JA ? "japanese" : "chinese"]
    ].filter(function (r) { return r[1]; });
    return "@misc{" + key + ",\n" + f.map(function (r) {
      var v = r[0] === "month" ? r[1] : "{" + r[1] + "}";
      return "  " + (r[0] + "            ").slice(0, 12) + " = " + v;
    }).join(",\n") + "\n}";
  }

  /* ---------------------------------------------------------------- reading a selection */
  // where a passage can come from: the reading body of each article layout (a new layout can mark its own with data-cite-root)
  var ROOT_SEL = "[data-cite-root], #parallel-reading, .ed-body, .ed-prose, .gf-director-post__content, .gf-legacy-post__body, .original-article__content, .page__content, .ed-article";
  var NOISE = "summary, button, .ed-orig-toggle, .ed-seg-copy, .cf-panel, .cf-inline-actions, .cf-header-bar, .parallel-text__note-popover, .ed-turn__who, rt, rp, script, style, noscript, [aria-hidden='true'], .cite-bar";
  var PSEUDO = /^(body|caption|note|image|title|──|—+|予想)$/i;

  function rootOf(node) {
    var el = node && (node.nodeType === 1 ? node : node.parentElement);
    return el && el.closest ? el.closest(ROOT_SEL) : null;
  }
  // a fragment as text, one line per block, without the toggles, note marks and speaker labels
  function fragText(frag) {
    Array.prototype.forEach.call(frag.querySelectorAll(NOISE), function (n) { n.remove(); });
    var out = "";
    (function walk(n) {
      for (var c = n.firstChild; c; c = c.nextSibling) {
        if (c.nodeType === 3) out += c.nodeValue.replace(/\s+/g, " ");
        else if (c.nodeType === 1) {
          var tag = c.tagName;
          if (tag === "BR") { out += "\n"; continue; }
          var block = /^(P|DIV|LI|H[1-6]|BLOCKQUOTE|TR|DT|DD|FIGCAPTION|SECTION|ARTICLE|PRE|TABLE|UL|OL)$/.test(tag);
          if (block) out += "\n";
          walk(c);
          if (block) out += "\n";
        }
      }
    })(frag);
    return out.split("\n").map(function (l) { return l.trim(); }).filter(Boolean).join("\n");
  }
  function clipText(range, el) {
    if (!range.intersectsNode(el)) return "";
    var r = document.createRange();
    r.selectNodeContents(el);
    if (range.compareBoundaryPoints(Range.START_TO_START, r) > 0) r.setStart(range.startContainer, range.startOffset);
    if (range.compareBoundaryPoints(Range.END_TO_END, r) < 0) r.setEnd(range.endContainer, range.endOffset);
    if (r.collapsed) return "";
    return fragText(r.cloneContents());
  }
  function fullText(el) { var r = document.createRange(); r.selectNodeContents(el); return fragText(r.cloneContents()); }
  function speakerOf(block) {
    var s = clean(block.getAttribute("data-speaker"));
    return s && !PSEUDO.test(s) ? s : "";
  }
  function isQuestion(block) { return block.classList.contains("ed-turn--question") || block.classList.contains("speaker-is-question"); }

  // the passage, turn by turn: [{text, speaker, q, block}], plus where it is and what it answers
  var SENT_END = /[。！？!?…」』”）).]$/;
  function cuts(p, cell) {
    p.head = p.tail = false;
    if (!cell || !p.text) return p;
    var full = clean(fullText(cell)), t = clean(p.text), at = full.indexOf(t);
    if (at > 0) p.head = !SENT_END.test(full.slice(0, at).trim());
    if (at >= 0 && at + t.length < full.length) p.tail = !SENT_END.test(t);
    return p;
  }
  function readSelection(range) {
    var root = rootOf(range.commonAncestorContainer) || rootOf(range.startContainer);
    if (!root) return null;
    var scope = root.closest(".ed-article") || root;
    var blocks = Array.prototype.filter.call(scope.querySelectorAll("[id^='segment-']"), function (b) {
      return range.intersectsNode(b) && !b.parentElement.closest("[id^='segment-']");
    });
    var parts = [];
    var lang = "translation";
    if (blocks.length) {
      blocks.forEach(function (b) {
        // a numbered prose paragraph (see paragraphLinks) is its own cell, not a turn
        var cell = b.classList.contains("prose-segment-block") ? b : b.querySelector(".ed-trans, .parallel-text__cell--translation");
        var text = cell ? clipText(range, cell) : "";
        parts.push(cuts({ text: text, speaker: speakerOf(b), q: isQuestion(b), block: b }, cell));
      });
      // the original view hides the translation: quote what the reader actually selected
      if (!parts.some(function (p) { return p.text; })) {
        lang = "original";
        parts.forEach(function (p) {
          var cell = p.block.querySelector(".ed-orig, .parallel-text__cell--original");
          p.text = clipText(range, cell || p.block);
          cuts(p, cell || p.block);
        });
      }
    } else {
      var t = clipText(range, root);
      if (t) parts.push(cuts({ text: t, speaker: "", q: false, block: null }, null));
    }
    parts = parts.filter(function (p) { return p.text; });
    if (!parts.length) return null;

    var first = parts[0].block;
    var anchor = first ? first.id : "";
    var context = null;
    // the question this passage answers, if the passage does not already include it
    var firstAnswer = parts.filter(function (p) { return !p.q; })[0];
    if (firstAnswer && firstAnswer.block && !parts[0].q) {
      var chap = firstAnswer.block.closest(".ed-chapter");
      var qb = chap && chap.querySelector(".ed-turn--question");
      if (qb && qb !== firstAnswer.block && (qb.compareDocumentPosition(firstAnswer.block) & Node.DOCUMENT_POSITION_FOLLOWING)) {
        var qc = qb.querySelector(".ed-trans");
        var qt = qc ? fullText(qc) : "";
        if (qt) context = { text: qt, speaker: speakerOf(qb) || interviewer };
      }
    }
    // the printed page, where the scan says which one it is
    var page = "";
    if (first && first.hasAttribute("data-scan-page-index") && D.pageLabels) {
      var lab = D.pageLabels[first.getAttribute("data-scan-page-index")];
      if (lab) page = String(lab);
    }
    // the original wording of the turns touched (whole turns: a partial selection cannot be mapped)
    var original = "", partial = false;
    if (lang === "translation") {
      parts.forEach(function (p) {
        if (!p.block) return;
        var oc = p.block.querySelector(".ed-orig");
        if (!oc) return;
        var ot = fullText(oc);
        if (!ot) return;
        var tc = p.block.querySelector(".ed-trans");
        if (tc && clean(fullText(tc)) !== clean(p.text)) partial = true;
        original += (original ? "\n" : "") + ot;
      });
    }
    var speakers = [];
    parts.forEach(function (p) { if (!p.q && p.speaker && speakers.indexOf(p.speaker) < 0) speakers.push(p.speaker); });
    return {
      parts: parts, speakers: speakers, anchor: anchor, context: context, page: page, lang: lang,
      original: original, originalPartial: partial,
      hasBlocks: blocks.some(function (b) { return !b.classList.contains("prose-segment-block"); })
    };
  }

  // marks: an ellipsis where the passage starts or stops inside a sentence (the card; a copy keeps the reader's own selection)
  function turns(q, marks) {
    var multi = q.parts.some(function (p) { return p.q; }) || q.speakers.length > 1;
    var last = q.parts.length - 1, prev = null;
    return q.parts.map(function (p, i) {
      var who = p.q ? (p.speaker || interviewer || T.q) : p.speaker;
      var t = p.text;
      if (marks && i === 0 && p.head) t = "……" + t;
      if (marks && i === last && p.tail) t = t.replace(/[，、,;；:：\s]+$/, "") + "……";
      var label = multi && who && who !== prev ? who : "";
      prev = who;
      return { label: label, text: t };
    });
  }
  function quoteBody(q, marks) {
    return turns(q, marks).map(function (t) { return (t.label ? t.label + T.colon : "") + t.text; }).join("\n\n");
  }
  // who the passage is attributed to: the turns' speakers; narration is the outlet's; a page with no turns is its author's
  function quoteWho(q) {
    if (q.hasBlocks) return q.speakers.map(function (s) { return { name: s, role: roleOf[s] || "" }; });
    return people;
  }
  function quoteUrl(q) { return D.url + (q.anchor ? "#" + q.anchor : ""); }
  function attribution(q) {
    var who = quoteWho(q).map(function (p) { return p.name; }).join(JA ? "・" : "、");
    var where = [outletFull || D.site, dateZh()].filter(Boolean).join(T.sep) + (q.page ? T.sep + T.page(q.page) : "");
    return "——" + (who ? who + (where ? "｜" + where : "") : where);
  }
  function compose(q, style) {
    var body = quoteBody(q);
    var url = quoteUrl(q);
    var line = attribution(q);
    var reference = style === "link" ? title + " · " + D.site + "\n" + url : ref(style === "bibtex" ? "gbt" : style, url, q.page);
    var text = body + "\n\n" + line + "\n" + reference;
    var esc = function (s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); };
    var html = "<blockquote>" + body.split(/\n+/).map(function (p) { return "<p>" + esc(p) + "</p>"; }).join("") + "</blockquote>" +
      "<p>" + esc(line) + "</p><p><small>" + esc(reference).replace(esc(url), '<a href="' + esc(url) + '">' + esc(url) + "</a>") + "</small></p>";
    return { text: text, html: html };
  }

  /* ---------------------------------------------------------------- clipboard and toast */
  // the async clipboard first; if the browser refuses it (no focus, no permission, an older WebView), the old way
  function copyText(text, html) {
    var fallback = function () { return legacyCopy(text, html); };
    if (navigator.clipboard && window.ClipboardItem && html) {
      try {
        return navigator.clipboard.write([new ClipboardItem({
          "text/plain": new Blob([text], { type: "text/plain" }),
          "text/html": new Blob([html], { type: "text/html" })
        })]).catch(function () { return navigator.clipboard.writeText(text); }).catch(fallback);
      } catch (e) {}
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try { return navigator.clipboard.writeText(text).catch(fallback); } catch (e) {}
    }
    return fallback();
  }
  // execCommand on a hidden textarea; the copy event it fires fills both formats (see the copy listener)
  function legacyCopy(text, html) {
    var sel = window.getSelection(), kept = [];
    for (var i = 0; sel && i < sel.rangeCount; i++) kept.push(sel.getRangeAt(i).cloneRange());
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.cssText = "position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;pointer-events:none;font-size:16px";
    document.body.appendChild(ta);
    try { ta.focus({ preventScroll: true }); } catch (e) { ta.focus(); }
    ta.select();
    try { ta.setSelectionRange(0, text.length); } catch (e) {}
    var ok = false;
    pending = { text: text, html: html || "" };
    try { ok = document.execCommand("copy"); } catch (e) {}
    pending = null;
    ta.remove();
    if (sel && kept.length) { sel.removeAllRanges(); kept.forEach(function (r) { sel.addRange(r); }); }
    return ok ? Promise.resolve() : Promise.reject(new Error("copy"));
  }
  function isTouch() { return !!(window.matchMedia && window.matchMedia("(pointer: coarse)").matches); }
  function sheetMode() { return !!(window.matchMedia && window.matchMedia("(max-width: 760px)").matches); }
  function stillMotion() { return !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches); }
  // a light tick under the finger when something lands on the clipboard (Android; iOS has no web vibration)
  function tick() { if (navigator.vibrate && isTouch()) { try { navigator.vibrate(8); } catch (e) {} } }

  var toastEl, toastTimer;
  // one line at the foot of the screen; with an action, a button the reader has a few seconds to press
  function toast(msg, action) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "cite-toast";
      toastEl.setAttribute("role", "status");
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = "";
    var span = document.createElement("span");
    span.textContent = msg;
    toastEl.appendChild(span);
    if (action) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "cite-toast__act";
      b.textContent = action.label;
      b.addEventListener("click", function () { action.fn(); });
      toastEl.appendChild(b);
    }
    toastEl.classList.toggle("has-act", !!action);
    toastEl.classList.toggle("is-raised", bar.classList.contains("is-on") && bar.classList.contains("cite-bar--dock") && !bar.classList.contains("is-top"));
    toastEl.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove("is-on"); }, action ? 5000 : 1800);
  }
  // the passage alone, for a reader who only wanted the words
  function offerPlain(q) {
    var plain = quoteBody(q);
    return { label: T.onlyText, fn: function () { copyText(plain).then(function () { toast(T.textCopied); tick(); }, failed); } };
  }
  function failed() { toast(T.copyFail); }

  /* ---------------------------------------------------------------- a long copy carries its source */
  var MIN_COPY = 50; // a long passage: fifty characters or more, not counting spaces
  var pending = null; // what legacyCopy is putting on the clipboard
  document.addEventListener("copy", function (e) {
    if (pending) {
      if (e.clipboardData) {
        e.clipboardData.setData("text/plain", pending.text);
        if (pending.html) e.clipboardData.setData("text/html", pending.html);
        e.preventDefault();
      }
      return;
    }
    if (!prefs.copy || !e.clipboardData) return;
    var t = e.target && e.target.nodeType === 1 ? e.target : e.target && e.target.parentElement;
    if (t && t.closest && t.closest("input, textarea, [contenteditable='true'], .cite-dlg")) return;
    var sel = window.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) return;
    var q = readSelection(sel.getRangeAt(0));
    if (!q) return;
    var n = q.parts.reduce(function (s, p) { return s + p.text.replace(/\s/g, "").length; }, 0);
    if (n < MIN_COPY) return;
    var out = compose(q, prefs.style === "bibtex" ? "gbt" : prefs.style);
    e.clipboardData.setData("text/plain", out.text);
    e.clipboardData.setData("text/html", out.html);
    e.preventDefault();
    toast(T.copiedSrc, offerPlain(q));
    tick();
  });

  /* ---------------------------------------------------------------- whole turns */
  // the turn (or paragraph) a boundary sits in: the cell the reader is looking at, else the nearest block
  function blockAt(node, root) {
    var el = node.nodeType === 1 ? node : node.parentElement;
    if (!el) return null;
    var cell = el.closest(".ed-trans, .ed-orig");
    if (cell && root.contains(cell)) return cell;
    var seg = el.closest("[id^='segment-']");
    if (seg && root.contains(seg)) {
      var view = (seg.closest("[data-view]") || document.body).getAttribute("data-view");
      return seg.querySelector(view === "original" ? ".ed-orig" : ".ed-trans") || seg;
    }
    var b = el.closest("p, li, blockquote, h2, h3, h4, dd, figcaption, pre");
    return b && root.contains(b) ? b : null;
  }
  function wholeRange(range) {
    var root = rootOf(range.commonAncestorContainer) || rootOf(range.startContainer);
    if (!root) return null;
    // the first and last text the selection really holds: a triple-click ends at offset 0 of the next block
    var scope = range.commonAncestorContainer.nodeType === 3 ? range.commonAncestorContainer.parentNode : range.commonAncestorContainer;
    var w = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT), n, first = null, last = null;
    if (scope.nodeType === 1 && range.commonAncestorContainer.nodeType === 3) { first = last = range.commonAncestorContainer; }
    else {
      while ((n = w.nextNode())) {
        if (!n.nodeValue.trim() || !range.intersectsNode(n)) continue;
        if (n === range.endContainer && range.endOffset === 0) continue;
        if (!first) first = n;
        last = n;
      }
    }
    if (!first) return null;
    var a = blockAt(first, root), b = blockAt(last, root);
    if (!a || !b) return null;
    var r = document.createRange();
    r.setStart(a, 0);
    r.setEnd(b, b.childNodes.length);
    return r;
  }
  function isWhole(range) {
    var w = wholeRange(range);
    if (!w) return true;
    return w.toString().replace(/\s/g, "").length <= range.toString().replace(/\s/g, "").length;
  }

  /* ---------------------------------------------------------------- the selection bar */
  // on a mouse: a small bar over the selection. On a touch screen: docked at the foot of the screen,
  // big enough for a thumb and clear of the handles and the system menu; it does not chase the handles.
  var bar = document.createElement("div");
  bar.className = "cite-bar";
  bar.setAttribute("role", "toolbar");
  bar.setAttribute("aria-label", T.cite);
  bar.innerHTML =
    '<button type="button" data-act="whole" hidden>' + T.whole + "</button>" +
    '<button type="button" data-act="copy">' + T.copyQuote + "</button>" +
    '<button type="button" data-act="card">' + T.card + "</button>" +
    '<button type="button" data-act="link">' + T.link + "</button>";
  document.body.appendChild(bar);
  var current = null;

  function hideBar() { bar.classList.remove("is-on"); }
  function placeBar() {
    var sel = window.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) { hideBar(); return; }
    var range = sel.getRangeAt(0);
    if (!rootOf(range.commonAncestorContainer) && !rootOf(range.startContainer)) { hideBar(); return; }
    if (sel.toString().replace(/\s/g, "").length < 2) { hideBar(); return; }
    var rects = range.getClientRects();
    if (!rects.length) { hideBar(); return; }
    current = range.cloneRange();
    noteSelection(range);
    var dock = isTouch();
    bar.querySelector("[data-act='whole']").hidden = !dock || isWhole(range);
    if (dock) {
      var lastR = rects[rects.length - 1];
      var top = lastR.bottom > window.innerHeight - 120; // the passage runs under the dock: dock at the top instead
      if (bar.classList.contains("is-on") && top !== bar.classList.contains("is-top")) bar.classList.remove("is-on");
      bar.classList.add("cite-bar--dock");
      bar.classList.toggle("is-top", top);
      bar.style.left = bar.style.top = "";
      void bar.offsetWidth; // start the slide from where the dock rests off screen
      bar.classList.add("is-on");
      return;
    }
    bar.classList.remove("cite-bar--dock", "is-top");
    var bw = bar.offsetWidth, bh = bar.offsetHeight;
    var firstR = rects[0], lastR2 = rects[rects.length - 1];
    var below = firstR.top < bh + 16;
    var anchorR = below ? lastR2 : firstR;
    var x = below ? anchorR.right - bw / 2 : anchorR.left + Math.min(anchorR.width, 240) / 2 - bw / 2;
    x = Math.max(8, Math.min(x, document.documentElement.clientWidth - bw - 8));
    var y = below ? anchorR.bottom + 10 : anchorR.top - bh - 10;
    bar.style.left = (x + window.scrollX) + "px";
    bar.style.top = (y + window.scrollY) + "px";
    bar.classList.add("is-on");
  }
  var placeTimer;
  document.addEventListener("selectionchange", function () {
    clearTimeout(placeTimer);
    placeTimer = setTimeout(placeBar, isTouch() ? 220 : 180);
  });
  window.addEventListener("resize", function () { if (bar.classList.contains("is-on")) placeBar(); });
  bar.addEventListener("mousedown", function (e) { e.preventDefault(); }); // keep the selection
  bar.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (!b || !current) return;
    var act = b.getAttribute("data-act");
    if (act === "whole") {
      var w = wholeRange(current);
      if (w) {
        var s0 = window.getSelection();
        s0.removeAllRanges();
        s0.addRange(w);
        current = w.cloneRange();
        b.hidden = true;
        tick();
      }
      return;
    }
    var q = readSelection(current);
    if (!q) return;
    var touch = isTouch();
    if (act === "copy") {
      var out = compose(q, prefs.style === "bibtex" ? "gbt" : prefs.style);
      copyText(out.text, out.html).then(function () { toast(T.copiedSrc, offerPlain(q)); tick(); }, failed);
    } else if (act === "link") {
      copyText(quoteUrl(q)).then(function () { toast(T.linkCopied); tick(); }, failed);
    } else if (act === "card") {
      openDialog(q);
    }
    hideBar();
    // on a phone the job is done: let the selection go, and the handles and the system menu with it
    if (touch) { var s1 = window.getSelection(); if (s1) s1.removeAllRanges(); }
  });

  /* ---------------------------------------------------------------- the dialog */
  // a centred dialog on a wide screen; a sheet from the foot of a phone screen, dragged down by its head to close
  var dlg, dlgQuote = null, cardUrl = null, cardBlob = null;
  var STYLES = [["gbt", "GB/T 7714"], ["apa", "APA"], ["mla", "MLA"], ["md", "Markdown"], ["bibtex", "BibTeX"]];

  function buildDialog() {
    dlg = document.createElement("dialog");
    dlg.className = "cite-dlg";
    dlg.setAttribute("aria-label", T.cite);
    dlg.innerHTML =
      '<div class="cite-dlg__inner">' +
        '<header class="cite-dlg__head"><span class="cite-dlg__grab" aria-hidden="true"></span><h2 class="cite-dlg__title" tabindex="-1" autofocus>' + T.cite + '</h2>' +
        '<button type="button" class="cite-dlg__x" data-close aria-label="' + T.close + '">×</button></header>' +
        '<section class="cite-card" hidden>' +
          '<div class="cite-card__stage is-empty"><img class="cite-card__img" alt=""></div>' +
          '<div class="cite-card__opts" role="group">' +
            '<button type="button" class="cite-chip" data-opt="q" aria-pressed="false">' + T.question + "</button>" +
            '<button type="button" class="cite-chip" data-opt="orig" aria-pressed="false">' + T.original + "</button>" +
            '<button type="button" class="cite-chip" data-opt="dark" aria-pressed="false">' + T.dark + "</button>" +
          "</div>" +
          '<div class="cite-card__acts">' +
            '<button type="button" class="cite-btn cite-btn--main" data-img="download">' + T.download + "</button>" +
            '<button type="button" class="cite-btn" data-img="copy">' + T.copyImg + "</button>" +
            '<button type="button" class="cite-btn" data-img="share" hidden>' + T.share + "</button>" +
          "</div>" +
        "</section>" +
        '<section class="cite-refs">' +
          '<p class="cite-dlg__pin" hidden><span data-pin-label></span><button type="button" class="cite-dlg__unpin" data-unpin>' + T.unpin + "</button></p>" +
          (D.proof === "draft" && T.draft ? '<p class="cite-dlg__proof">' + T.draft + "</p>" : "") +
          '<button type="button" class="cite-refs__toggle" aria-expanded="true">' + T.formats + "</button>" +
          STYLES.map(function (s) {
            return '<div class="cite-ref" data-style="' + s[0] + '"><div class="cite-ref__head"><span class="cite-ref__name">' + s[1] +
              '</span><button type="button" class="cite-ref__copy" data-copy-style="' + s[0] + '">' + T.copy + "</button></div>" +
              (s[0] === "bibtex" ? '<pre class="cite-ref__text"></pre>' : '<p class="cite-ref__text"></p>') + "</div>";
          }).join("") +
        "</section>" +
        '<label class="cite-dlg__pref"><input type="checkbox" data-pref="copy"> ' + T.autoCopy + "</label>" +
      "</div>";
    document.body.appendChild(dlg);
    dlg.addEventListener("click", function (e) {
      if (e.target === dlg || e.target.closest("[data-close]")) { closeDialog(); return; }
      var c = e.target.closest("[data-copy-style]");
      if (c) {
        var st = c.getAttribute("data-copy-style");
        var txt = dlg.querySelector('.cite-ref[data-style="' + st + '"] .cite-ref__text').textContent;
        copyText(txt).then(function () { c.textContent = T.copied; tick(); setTimeout(function () { c.textContent = T.copy; }, 1400); }, failed);
        if (st !== "bibtex") { prefs.style = st; savePrefs(); markStyle(); }
        return;
      }
      if (e.target.closest("[data-unpin]")) { unpin(); return; }
      var tg = e.target.closest(".cite-refs__toggle");
      if (tg) {
        var refs = dlg.querySelector(".cite-refs");
        var folded = refs.classList.toggle("is-folded");
        tg.setAttribute("aria-expanded", folded ? "false" : "true");
        return;
      }
      var o = e.target.closest("[data-opt]");
      if (o) { var k = o.getAttribute("data-opt"); prefs[k] = !prefs[k]; savePrefs(); renderCard(); return; }
      var im = e.target.closest("[data-img]");
      if (im) imageAction(im.getAttribute("data-img"));
    });
    dlg.querySelector("[data-pref='copy']").addEventListener("change", function (e) { prefs.copy = e.target.checked; savePrefs(); });
    dlg.addEventListener("cancel", function (e) { e.preventDefault(); closeDialog(); });
    dlg.addEventListener("close", function () {
      document.documentElement.classList.remove("cite-lock");
      if (cardUrl) { URL.revokeObjectURL(cardUrl); cardUrl = null; }
    });

    // drag the sheet down by its head to put it away
    var head = dlg.querySelector(".cite-dlg__head");
    var drag = null;
    head.addEventListener("pointerdown", function (e) {
      if (e.pointerType === "mouse" || !sheetMode() || e.target.closest("button")) return;
      drag = { y: e.clientY, t: Date.now(), dy: 0, id: e.pointerId };
      try { head.setPointerCapture(e.pointerId); } catch (err) {}
      dlg.style.transition = "none";
    });
    head.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var dy = e.clientY - drag.y;
      drag.dy = dy > 0 ? dy : dy / 4; // a little give upwards, none past it
      dlg.style.transform = "translateY(" + Math.max(-12, drag.dy) + "px)";
    });
    function endDrag() {
      if (!drag) return;
      var speed = drag.dy / Math.max(1, Date.now() - drag.t);
      var away = drag.dy > 96 || (drag.dy > 24 && speed > 0.55);
      drag = null;
      if (away) { closeDialog(true); return; }
      dlg.style.transition = "transform .22s cubic-bezier(.2,.9,.25,1)";
      dlg.style.transform = "";
    }
    head.addEventListener("pointerup", endDrag);
    head.addEventListener("pointercancel", endDrag);
  }
  function markStyle() {
    Array.prototype.forEach.call(dlg.querySelectorAll(".cite-ref"), function (r) {
      r.classList.toggle("is-default", r.getAttribute("data-style") === prefs.style);
    });
    syncCopyLabels();
  }
  // the quote's link, or the article's (at the pinned paragraph or page, if any)
  function fillRefs() {
    var q = dlgQuote;
    var url = q ? quoteUrl(q) : articleUrl();
    var at = q ? q.page : (pin ? pin.page : "");
    STYLES.forEach(function (s) {
      dlg.querySelector('.cite-ref[data-style="' + s[0] + '"] .cite-ref__text').textContent = ref(s[0], url, at);
    });
    var pl = dlg.querySelector(".cite-dlg__pin");
    pl.hidden = !!q || !pin;
    if (!q && pin) pl.querySelector("[data-pin-label]").textContent = T.citeAt + pin.label;
  }
  function openDialog(q) {
    if (!dlg) buildDialog();
    dlgQuote = q || null;
    fillRefs();
    markStyle();
    dlg.querySelector("[data-pref='copy']").checked = !!prefs.copy;
    dlg.querySelector(".cite-dlg__title").textContent = q ? T.card : T.cite;
    var card = dlg.querySelector(".cite-card");
    card.hidden = !q;
    dlg.classList.toggle("has-card", !!q);
    // on a phone the card comes first and the four styles wait behind one line
    var refs = dlg.querySelector(".cite-refs");
    var fold = !!q && sheetMode();
    refs.classList.toggle("is-folded", fold);
    dlg.querySelector(".cite-refs__toggle").setAttribute("aria-expanded", fold ? "false" : "true");
    dlg.classList.remove("is-closing");
    dlg.style.transform = dlg.style.transition = "";
    if (q) {
      dlg.querySelector("[data-opt='q']").hidden = !q.context;
      dlg.querySelector("[data-opt='orig']").hidden = !q.original;
      var stage = dlg.querySelector(".cite-card__stage");
      stage.classList.add("is-empty");
      dlg.querySelector(".cite-card__img").removeAttribute("src");
      renderCard();
    }
    document.documentElement.classList.add("cite-lock");
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    dlg.scrollTop = 0;
  }
  function closeDialog(fromDrag) {
    if (!dlg || !dlg.hasAttribute("open")) return;
    function done() {
      dlg.classList.remove("is-closing");
      dlg.style.transform = dlg.style.transition = "";
      if (dlg.close) dlg.close(); else { dlg.removeAttribute("open"); document.documentElement.classList.remove("cite-lock"); }
    }
    if (stillMotion()) { done(); return; }
    if (fromDrag) {
      dlg.style.transition = "transform .18s cubic-bezier(.4,0,1,1)";
      dlg.style.transform = "translateY(105%)";
    } else {
      dlg.classList.add("is-closing");
    }
    setTimeout(done, 180);
  }

  /* ---------------------------------------------------------------- the quote card */
  /*
    The card names its own faces rather than copying the page's: an era skin can put Japanese
    fonts first, and they have no 说 们 这, so a Chinese line comes out in two faces. A Chinese
    serif when one is installed; if none is, the sans - a Japanese Mincho is worse than no serif.
  */
  var SANS = JA ? '"Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic","YuGothic","Meiryo","Noto Sans JP","Noto Sans CJK JP",sans-serif'
                : '"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC","Source Han Sans SC",sans-serif';
  var SERIF_NAMES = JA ? ["Hiragino Mincho ProN", "Yu Mincho", "YuMincho", "Noto Serif JP", "Noto Serif CJK JP", "Source Han Serif JP"]
                       : ["Songti SC", "Noto Serif SC", "Source Han Serif SC", "Noto Serif CJK SC", "STSong", "SimSun"];
  var SERIF = null;
  function quoteFace(ctx) {
    if (SERIF === null) {
      var have = SERIF_NAMES.filter(function (n) { return hasFont(ctx, n); });
      SERIF = have.length ? have.map(function (n) { return '"' + n + '"'; }).join(",") + ",serif" : SANS;
    }
    return SERIF;
  }
  function hasFont(ctx, name) {
    var s = "mmmmmmmmmmlli1WQ@#";
    return ["monospace", "sans-serif", "serif"].some(function (b) {
      ctx.font = "72px " + b;
      var w0 = ctx.measureText(s).width;
      ctx.font = '72px "' + name + '", ' + b;
      return Math.abs(ctx.measureText(s).width - w0) > 0.5;
    });
  }
  var ORIG_FACE = /^en|^fr|^de|^es|^it/i.test(D.origLang || "")
    ? 'Georgia,"Times New Roman",serif'
    : '"Hiragino Mincho ProN","Yu Mincho","YuMincho","Noto Serif JP","Noto Serif CJK JP",serif';
  var NO_START = /^[、。，．,.;；:：!！?？)）\]］}｝」』】〉》〕”’…‥ー々〻ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ·・%％]/;
  var NO_END = /[（(\[［{｛「『【〈《〔“‘]+$/;
  var logoImg = null;

  function wrap(ctx, text, maxW) {
    var lines = [];
    String(text).split("\n").forEach(function (para, pi) {
      var toks = para.match(/[A-Za-z0-9À-ɏͰ-ϿЀ-ӿ][A-Za-z0-9À-ɏͰ-ϿЀ-ӿ'’\-_.:\/%&?=#~+]*|\s+|[\s\S]/g) || [];
      var line = "";
      toks.forEach(function (tok) {
        if (!line && /^\s+$/.test(tok)) return;
        if (ctx.measureText(line + tok).width <= maxW) { line += tok; return; }
        if (NO_START.test(tok) && line) { line += tok; return; } // hang the punctuation in the margin
        if (!line) { // one token wider than the line: break it by characters
          Array.prototype.forEach.call(tok, function (ch) {
            if (line && ctx.measureText(line + ch).width > maxW) { lines.push(line); line = ""; }
            line += ch;
          });
          return;
        }
        var m = line.match(NO_END);
        if (m && m[0].length < line.length) { lines.push(line.slice(0, -m[0].length).replace(/\s+$/, "")); line = m[0] + tok; }
        else { lines.push(line.replace(/\s+$/, "")); line = /^\s+$/.test(tok) ? "" : tok; }
      });
      if (line) lines.push(line.replace(/\s+$/, ""));
      if (pi >= 0) lines.push(null); // paragraph break marker
    });
    while (lines.length && lines[lines.length - 1] === null) lines.pop();
    return lines;
  }
  function clamp(ctx, lines, max) {
    var real = 0, out = [];
    for (var i = 0; i < lines.length; i++) {
      if (lines[i] !== null) real++;
      if (real > max) {
        var last = out.length - 1;
        while (last >= 0 && out[last] === null) { out.pop(); last--; }
        if (last >= 0) out[last] = out[last].replace(/[\s、，。,.]*.{0,2}$/, "") + "……";
        return { lines: out, cut: true };
      }
      out.push(lines[i]);
    }
    return { lines: out, cut: false };
  }

  function layoutCard(ctx, q, o) {
    var W = 1080, P = 84, IN = 36, ops = [], y = P;
    var C = o.dark
      ? { bg: "#14171c", ink: "#f1f2f4", soft: "#c3c8cf", faint: "#8b929c", rule: "#2c323b", sun: "#ff6a1f" }
      : { bg: "#fbfaf7", ink: "#14171c", soft: "#4b535e", faint: "#6b737e", rule: "#e2e5ea", sun: "#ff6a1f" };
    var tw = W - P * 2;
    function text(str, x, yy, font, color, align) { ops.push(["t", str, x, yy, font, color, align || "left"]); }
    function block(lines, x, font, size, lh, color) {
      ctx.font = font;
      lines.forEach(function (l) {
        if (l === null) { y += size * 0.55; return; }
        text(l, x, y + size, font, color);
        y += size * lh;
      });
    }
    ops.push(["bg", C.bg, W]);
    // the mark and the kicker: what this is, when, where
    ops.push(["r", P, y, 56, 6, C.sun]);
    y += 34;
    var fmt = document.querySelector(".ed-kicker .ed-format");
    var kick = [fmt ? clean(fmt.textContent) : "", dp[0] || "", outlet].filter(Boolean).join("  ·  ");
    ctx.font = "500 24px " + SANS;
    var kl = clamp(ctx, wrap(ctx, kick, tw), 1).lines;
    block(kl, P, "500 24px " + SANS, 24, 1.4, C.faint);
    y += 36;

    // the question it answered
    if (o.q && q.context) {
      var qf = "400 28px " + SANS;
      text((q.context.speaker || T.q).toUpperCase(), P, y + 22, "600 22px " + SANS, C.faint);
      y += 40;
      ctx.font = qf;
      block(clamp(ctx, wrap(ctx, q.context.text, tw), 4).lines, P, qf, 28, 1.6, C.soft);
      y += 34;
    }

    // the passage, at the size that fits
    var face = q.lang === "original" ? ORIG_FACE : quoteFace(ctx);
    var tt = turns(q, true);
    var LABEL = "600 23px " + SANS;
    function rowsAt(size) {
      var rows = [];
      ctx.font = "400 " + size + "px " + face;
      tt.forEach(function (t, i) {
        if (i > 0) rows.push(null);
        if (t.label) rows.push({ label: t.label });
        wrap(ctx, t.text, tw - IN).forEach(function (l) { rows.push(l === null ? null : { line: l }); });
      });
      return rows;
    }
    var sizes = [46, 40, 35, 31], qs, rows;
    for (var i = 0; i < sizes.length; i++) {
      qs = sizes[i];
      rows = rowsAt(qs);
      if (rows.filter(function (r) { return r && r.line; }).length <= [11, 14, 17, 24][i]) break;
    }
    var cut = false, n = 0, kept = [];
    for (var ri = 0; ri < rows.length; ri++) {
      if (rows[ri] && rows[ri].line && ++n > 24) { cut = true; break; }
      kept.push(rows[ri]);
    }
    while (kept.length && (!kept[kept.length - 1] || kept[kept.length - 1].label)) kept.pop();
    if (cut && kept.length) kept[kept.length - 1] = { line: kept[kept.length - 1].line.replace(/[\s、，。,.]*.{0,2}$/, "") + "……" };
    var cq = { cut: cut };
    var qTop = y, qFont = "400 " + qs + "px " + face;
    kept.forEach(function (r, ri) {
      if (r === null) { y += qs * 0.55; return; }
      if (r.label) { text(r.label, P + IN, y + 23 + (ri ? 6 : 0), LABEL, C.faint); y += 23 + 16 + (ri ? 6 : 0); return; }
      text(r.line, P + IN, y + qs, qFont, C.ink);
      y += qs * 1.62;
    });
    y += qs * 0.2;
    ops.push(["r", P, qTop + qs * 0.18, 5, y - qTop - qs * 0.3, C.sun]);

    // the original wording
    if (o.orig && q.original) {
      y += 30;
      text(q.originalPartial ? T.wholeTurn : T.original, P + IN, y + 20, "600 20px " + SANS, C.faint);
      y += 36;
      var of = "400 27px " + ORIG_FACE;
      ctx.font = of;
      block(clamp(ctx, wrap(ctx, q.original, tw - IN), 8).lines, P + IN, of, 27, 1.6, C.soft);
    }

    // who said it
    var who = quoteWho(q);
    y += 40;
    if (who.length) {
      var names = who.map(function (p) { return p.name; }).join(JA ? "・" : "、");
      ctx.font = "600 34px " + SANS;
      block(clamp(ctx, wrap(ctx, "—— " + names, tw), 2).lines, P, "600 34px " + SANS, 34, 1.4, C.ink);
      var roles = who.map(function (p) { return p.role; }).filter(Boolean);
      if (roles.length === 1 && who.length === 1) {
        ctx.font = "400 24px " + SANS;
        y += 2;
        block(clamp(ctx, wrap(ctx, roles[0], tw - 48), 2).lines, P + 48, "400 24px " + SANS, 24, 1.5, C.faint);
      }
    }
    if (cq.cut) { text(T.excerpt, W - P, y - 8, "500 22px " + SANS, C.faint, "right"); }

    // the reference
    y += 44;
    ops.push(["r", P, y, tw, 2, C.rule]);
    y += 36;
    ctx.font = "600 27px " + SANS;
    block(clamp(ctx, wrap(ctx, title, tw), 3).lines, P, "600 27px " + SANS, 27, 1.5, C.ink);
    y += 6;
    var src = [outletFull, dateZh() + (q.page ? T.sep + T.page(q.page) : "")].filter(Boolean).join(T.sep);
    var meta = (src ? T.origIn + " " + src : "") + (origTitle ? "\n" + T.origTitle + " " + origTitle : "");
    if (meta) {
      ctx.font = "400 22px " + SANS;
      block(clamp(ctx, wrap(ctx, meta, tw), 4).lines, P, "400 22px " + SANS, 22, 1.6, C.soft);
    }

    // the site and the address
    y += 40;
    var lx = P;
    if (logoImg) { ops.push(["img", logoImg, P, y, 52, 52]); lx = P + 68; }
    text(D.site + (JA || !translated ? "" : "  ·  " + T.trans), lx, y + 22, "700 24px " + SANS, C.ink);
    var shown;
    try { shown = decodeURI(quoteUrl(q)).replace(/^https?:\/\//, ""); } catch (e) { shown = quoteUrl(q).replace(/^https?:\/\//, ""); }
    ctx.font = "400 19px " + SANS;
    var ul = clamp(ctx, wrap(ctx, shown, W - lx - P), 2).lines;
    var uy = y + 32;
    ul.forEach(function (l) { if (l !== null) { text(l, lx, uy + 19, "400 19px " + SANS, C.faint); uy += 27; } });
    y = Math.max(y + 52, uy) + P - 10;
    return { ops: ops, W: W, H: Math.ceil(y) };
  }

  function drawCard(q, o) {
    var scale = 2;
    var probe = document.createElement("canvas").getContext("2d");
    var L = layoutCard(probe, q, o);
    var cv = document.createElement("canvas");
    cv.width = L.W * scale;
    cv.height = L.H * scale;
    var ctx = cv.getContext("2d");
    ctx.scale(scale, scale);
    ctx.textBaseline = "alphabetic";
    L.ops.forEach(function (op) {
      if (op[0] === "bg") { ctx.fillStyle = op[1]; ctx.fillRect(0, 0, L.W, L.H); }
      else if (op[0] === "r") { ctx.fillStyle = op[5]; ctx.fillRect(op[1], op[2], op[3], op[4]); }
      else if (op[0] === "img") { try { ctx.drawImage(op[1], op[2], op[3], op[4], op[5]); } catch (e) {} }
      else if (op[0] === "t") { ctx.font = op[4]; ctx.fillStyle = op[5]; ctx.textAlign = op[6]; ctx.fillText(op[1], op[2], op[3]); }
    });
    return cv;
  }

  function loadLogo() {
    if (logoImg !== null || !D.logo) return Promise.resolve();
    return new Promise(function (res) {
      var im = new Image();
      im.onload = function () { logoImg = im; res(); };
      im.onerror = function () { logoImg = false; res(); };
      im.src = D.logo;
    });
  }
  var renderSeq = 0;
  function renderCard() {
    if (!dlgQuote) return;
    var seq = ++renderSeq;
    dlg.querySelector(".cite-card__stage").classList.add("is-busy");
    ["q", "orig", "dark"].forEach(function (k) { dlg.querySelector("[data-opt='" + k + "']").setAttribute("aria-pressed", prefs[k] ? "true" : "false"); });
    var ready = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    Promise.all([ready, loadLogo()]).then(function () {
      if (seq !== renderSeq) return;
      var cv = drawCard(dlgQuote, { q: prefs.q, orig: prefs.orig, dark: prefs.dark });
      cv.toBlob(function (blob) {
        if (!blob || seq !== renderSeq) return;
        cardBlob = blob;
        if (cardUrl) URL.revokeObjectURL(cardUrl);
        cardUrl = URL.createObjectURL(blob);
        var img = dlg.querySelector(".cite-card__img");
        var stage = dlg.querySelector(".cite-card__stage");
        img.onload = function () { stage.classList.remove("is-empty", "is-busy"); };
        img.src = cardUrl;
        img.alt = quoteBody(dlgQuote).slice(0, 120);
        var sh = dlg.querySelector("[data-img='share']");
        var dl = dlg.querySelector("[data-img='download']");
        var file = fileOf(blob);
        var canShare = false;
        try { canShare = !!(navigator.canShare && navigator.share && navigator.canShare({ files: [file] })); } catch (e) {}
        sh.hidden = !canShare;
        dlg.querySelector("[data-img='copy']").hidden = !(navigator.clipboard && navigator.clipboard.write && window.ClipboardItem);
        // a phone saves a picture through the share sheet (to Photos); a download there lands in Files
        var shareFirst = canShare && isTouch();
        sh.classList.toggle("cite-btn--main", shareFirst);
        dl.classList.toggle("cite-btn--main", !shareFirst);
        dl.textContent = isTouch() ? T.save : T.download;
        var first = shareFirst ? sh : dl;
        if (first.parentNode.firstChild !== first) first.parentNode.insertBefore(first, first.parentNode.firstChild);
      }, "image/png");
    });
  }
  function fileName() {
    var base = (D.slug || "quote").toString().replace(/[^\w\-]+/g, "-").slice(0, 48);
    return "pokeamice-" + base + (dlgQuote && dlgQuote.anchor ? "-" + dlgQuote.anchor.replace("segment-", "s") : "") + ".png";
  }
  function fileOf(blob) { try { return new File([blob], fileName(), { type: "image/png" }); } catch (e) { return blob; } }
  function imageAction(kind) {
    if (!cardBlob) return;
    if (kind === "download") {
      var a = document.createElement("a");
      a.href = cardUrl;
      a.download = fileName();
      document.body.appendChild(a);
      a.click();
      a.remove();
    } else if (kind === "copy") {
      navigator.clipboard.write([new ClipboardItem({ "image/png": cardBlob })]).then(function () { toast(T.imgCopied); tick(); }, failed);
    } else if (kind === "share") {
      navigator.share({ files: [fileOf(cardBlob)], title: title, text: attribution(dlgQuote) + "\n" + quoteUrl(dlgQuote) }).catch(function () {});
    }
  }

  /* ---------------------------------------------------------------- where in the article: §N and the scan page */
  // A paragraph or a scan page the reader pointed at - a §N button, a link that arrived with #segment-N,
  // the scan reader's page - becomes where the article's own reference points, until the reader asks
  // for the whole article again. (Moved here from cite-feedback.js, 2026-12-14.)
  var pin = null;
  function scanLabel(i) { var l = D.pageLabels && D.pageLabels[i]; return l ? String(l) : ""; }
  function placeOf(hash) {
    var m = /^#segment-(\d+)$/.exec(hash || "");
    if (m) {
      var el = document.getElementById("segment-" + m[1]);
      var pi = el ? el.getAttribute("data-scan-page-index") : null;
      var has = pi !== null && pi !== "";
      return { hash: hash, label: "§" + m[1], page: has ? scanLabel(pi) : "", scan: has ? Number(pi) + 1 : 0 };
    }
    m = /^#scan-page-(\d+)$/.exec(hash || "") || /^#page=(\d+)$/.exec(hash || "");
    if (m) {
      var pg = scanLabel(Number(m[1]) - 1);
      return { hash: "#scan-page-" + m[1], label: pg ? T.page(pg) : T.scanPage(m[1]), page: pg, scan: 0 };
    }
    return null;
  }
  function articleUrl() { return D.url + (pin ? pin.hash : ""); }
  function setPin(p) {
    pin = p;
    Array.prototype.forEach.call(document.querySelectorAll(".is-seg-pinned"), function (el) { el.classList.remove("is-seg-pinned"); });
    if (p && /^#segment-/.test(p.hash)) { var el = document.getElementById(p.hash.slice(1)); if (el) el.classList.add("is-seg-pinned"); }
    syncCopyLabels();
    if (dlg && dlg.hasAttribute("open") && !dlgQuote) fillRefs();
  }
  function unpin() {
    setPin(null);
    if (/^#(segment-|scan-page-|page=)/.test(location.hash)) {
      try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
    }
  }

  // §N on every turn and paragraph: copies the paragraph's link and points the reference there
  (function paragraphLinks() {
    var blocks = Array.prototype.slice.call(document.querySelectorAll("[id^='segment-']"));
    // prose layouts have no turns: number the body's own paragraphs, 1-based, in reading order
    if (!blocks.length) {
      var prose = document.querySelector(".gf-director-post__content [data-gf-language-panel='zh']") ||
        document.querySelector(".gf-director-post__content") || document.querySelector(".gf-legacy-post__body") ||
        document.querySelector(".ed-prose") || document.querySelector(".original-article__content") ||
        document.querySelector(".page__content-body");
      if (prose) {
        var n = 0;
        Array.prototype.forEach.call(prose.children, function (c) {
          if (!/^(P|BLOCKQUOTE|PRE|TABLE|UL|OL)$/.test(c.tagName)) return;
          if (c.closest(".cf-panel, .lore, .article-references, .article-link-analysis, .resource-related, .resource-card, nav, aside")) return;
          if ((c.textContent || "").trim().length < 4) return;
          c.id = "segment-" + (++n);
          c.classList.add("prose-segment-block");
          blocks.push(c);
        });
        // the anchor did not exist when the page arrived: go to it now
        var arrived = /^#segment-(\d+)$/.exec(location.hash || "");
        var target = arrived && document.getElementById("segment-" + arrived[1]);
        if (target && target.classList.contains("prose-segment-block")) {
          setTimeout(function () { target.scrollIntoView({ block: "center", behavior: stillMotion() ? "auto" : "smooth" }); }, 60);
        }
      }
    }
    blocks.forEach(function (b) {
      var m = /^segment-(\d+)$/.exec(b.id);
      if (!m || /^(FIGURE|IMG)$/.test(b.tagName) || b.querySelector("[data-seg-copy]")) return;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ed-seg-copy";
      btn.setAttribute("data-seg-copy", m[1]);
      btn.setAttribute("aria-label", T.segLink(m[1]));
      btn.title = T.segLink(m[1]);
      btn.textContent = "§" + m[1];
      // beside the speaker's name where the turn shows one, else in the paragraph's corner
      var who = b.classList.contains("ed-turn--continuation") ? null :
        b.querySelector(".ed-turn__who, .tf-para__who, .parallel-speaker__badge, .sc-turn__who, .sc-text__label");
      if (who && who.offsetParent !== null) who.appendChild(btn);
      else { btn.classList.add("ed-seg-copy--corner"); b.classList.add("has-corner-seg-copy"); b.insertBefore(btn, b.firstChild); }
    });
  })();

  /* ---------------------------------------------------------------- errata: a prefilled GitHub issue */
  // where the reader last selected or clicked in the text, and what they selected: the report starts there
  var ISSUE = "https://github.com/Asimov2144/pokeamice/issues/new";
  var spot = null, snippet = "";
  function spotOf(node) {
    var el = node && (node.nodeType === 1 ? node : node.parentElement);
    var seg = el && el.closest ? el.closest("[id^='segment-']") : null;
    return seg ? placeOf("#" + seg.id) : null;
  }
  function noteSelection(range) {
    var s = spotOf(range.startContainer);
    if (s) spot = s;
    var t = clean(range.toString());
    if (t.length >= 2) snippet = t.length > 220 ? t.slice(0, 220) + "…" : t;
  }
  function where(p) {
    if (!p) return "";
    return p.label + (p.scan ? " / " + (p.page ? T.page(p.page) : T.scanPage(p.scan)) : "");
  }
  function errataBody() {
    var at = spot || pin;
    var proof = D.proof === "checked" ? "已校对" : D.proof === "draft" ? "初译待校" : (translated ? "未标注" : "站主原创");
    return [
      "### 档案信息",
      "- **篇名**：" + title,
      "- **档案标识**：`" + (D.id || D.stem || "未标注") + "`",
      "- **本站页面**：" + D.url + (at ? at.hash : ""),
      "- **原始出处**：" + (outletFull || "未标注") + (D.date ? "（" + D.date + "）" : "") + (D.srcUrl ? " · " + D.srcUrl : ""),
      "- **当前校对状态**：" + proof,
      "- **定位段落 / 页码**：" + (where(at) || "（请填写段落号 §N 或扫描页码）"),
      "",
      "### 指正类型",
      "- [ ] 译文措辞 / 专有名词译名指正",
      "- [ ] 原文转写 / 扫描 OCR 错漏",
      "- [ ] 元数据（受访人物、关联作品、日期、来源链接）更正",
      "",
      "### 具体说明",
      "**涉及原句**：" + (snippet ? "\n> " + snippet : ""),
      "",
      "**修改建议与参考依据**：",
      ""
    ].join("\n");
  }
  function issueUrl() {
    var at = where(spot || pin);
    var t = "[勘误] " + title + (at ? " (" + at + ")" : "") + (D.id ? " [" + D.id + "]" : "");
    return ISSUE + "?title=" + encodeURIComponent(t) + "&body=" + encodeURIComponent(errataBody());
  }
  // the link is filled in at the last moment, so it carries the latest selection
  function freshen(e) {
    var a = e.target && e.target.closest && e.target.closest("[data-errata-link]");
    if (a) a.href = issueUrl();
  }
  ["pointerdown", "focusin", "click"].forEach(function (t) { document.addEventListener(t, freshen, true); });
  document.addEventListener("click", function (e) {
    var t = e.target;
    if (!t || !t.closest || t.closest("a, button, summary, .cite-bar, .cite-dlg")) return;
    if (rootOf(t)) { var s = spotOf(t); if (s) spot = s; }
  });

  /* ---------------------------------------------------------------- the page's own controls */
  // header: 引用 · 报错; footer: 复制引用 (in the reader's style) · 引用格式 · 报错 · 复制勘误卡片
  function styleName(st) { for (var i = 0; i < STYLES.length; i++) if (STYLES[i][0] === st) return STYLES[i][1]; return STYLES[0][1]; }
  function defaultStyle() { return prefs.style === "bibtex" ? "gbt" : prefs.style; }
  function syncCopyLabels() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-cite-copy] small"), function (s) {
      s.textContent = styleName(defaultStyle()) + (pin ? " · " + pin.label : "");
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll("[data-cite-open], [data-cite-copy], [data-errata-copy]"), function (b) { b.hidden = false; });
  document.addEventListener("click", function (e) {
    var t = e.target && e.target.closest ? e.target : null;
    if (!t) return;
    if (t.closest("[data-cite-open]")) { e.preventDefault(); openDialog(null); return; }
    if (t.closest("[data-cite-copy]")) {
      copyText(ref(defaultStyle(), articleUrl(), pin ? pin.page : "")).then(function () { toast(T.refCopied); tick(); }, failed);
      return;
    }
    if (t.closest("[data-errata-copy]")) {
      copyText(errataBody()).then(function () { toast(T.errataCopied); tick(); }, failed);
      return;
    }
    var seg = t.closest("[data-seg-copy]");
    if (seg) {
      e.preventDefault();
      var num = seg.getAttribute("data-seg-copy"), hash = "#segment-" + num;
      setPin(placeOf(hash));
      spot = pin;
      try { history.replaceState(null, "", hash); } catch (x) {}
      copyText(D.url + hash).then(function () {
        seg.textContent = T.segCopied(num);
        seg.classList.add("is-copied");
        tick();
        setTimeout(function () { seg.textContent = "§" + num; seg.classList.remove("is-copied"); }, 1600);
      }, failed);
    }
  });
  window.addEventListener("hashchange", function () { var p = placeOf(location.hash); if (p) { spot = p; setPin(p); } });
  // the scan reader announces the page in view
  window.addEventListener("pokeamice:context-change", function (e) {
    var d = e && e.detail;
    if (!d || !d.hash) return;
    var p = placeOf(d.hash) || { hash: d.hash, label: d.label || "", page: "", scan: 0 };
    spot = p;
    if (d.pinCitation !== false) setPin(p);
  });
  (function arrived() { var p = placeOf(location.hash); if (p) { spot = p; pin = p; } })();
  syncCopyLabels();
})();

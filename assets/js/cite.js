/*
  Quote and cite an article page.

  Reads the record _includes/cite-data.html writes (#cite-data) and gives the page four things:
    - a long copy from the article carries its source: who said it, where and when it ran, and
      a reference in the reader's chosen style (GB/T 7714 by default), with a link to the turn;
    - a small bar over a selection: copy as a quotation, make a quote card, copy the link;
    - a "引用" dialog with the page's reference in GB/T 7714, APA, MLA, Markdown and BibTeX, one
      format at a time: the facts in the ink and the format's own words receding, the same facts
      moving to their new places when the format changes, and the link copied by clicking it;
    - links are short links (docs.pokeamice.com/s/<code>, _plugins/short_links.rb: #8 is §8, #p2
      is scan page 2) unless the reader turns them off in the dialog;
    - the quote card: a PNG drawn on a canvas - the article's cover, the speaker's portrait with
      the name and date, the passage with the pictures the selection ran over where they stand in
      it (picturesIn; the gallery's pictures included, see loadOpen), the question it answered, the
      original wording if wanted, the speaker, and the full reference - to save, copy or share;
      a passage is read as the page shows it (the "原文" view, a language tab), so the original can
      be quoted as readily as the translation, and is set in its own language's manner (WRITING);
      with "二维码" on, the short link as a QR code in its foot (qrMatrix, written here);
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
    question: "質問", original: "原文", dark: "ダーク", cover: "カバー", face: "顔写真", pics: "図版", url: "URL", autoCopy: "長い文をコピーするとき出典を付ける",
    shortPref: "短縮リンクを使う", qr: "QRコード", copyLink: "リンクをコピー",
    whole: "段落全体", onlyText: "出典なし", textCopied: "出典なしでコピーしました", formats: "引用形式", save: "保存",
    close: "閉じる", excerpt: "抜粋", q: "Q", wholeTurn: "原文（段落全体）", accessed: "閲覧",
    translation: "訳文", wholeTrans: "訳文（段落全体）",
    langs: { ja: "日本語", en: "英語", zh: "中国語", ko: "韓国語", fr: "フランス語", de: "ドイツ語", es: "スペイン語", it: "イタリア語", pt: "ポルトガル語", ru: "ロシア語" },
    origIn: "初出", origTitle: "原題", trans: "AI翻訳", sep: "、", colon: "：", page: function (p) { return "p." + p; },
    refCopied: "引用をコピーしました", errataCopied: "報告テンプレートをコピーしました", citeAt: "引用箇所：", unpin: "記事全体にする", draft: "",
    scanPage: function (n) { return "スキャン " + n + " 枚目"; }, segLink: function (n) { return "第 " + n + " 段落へのリンクをコピー（§" + n + "）"; },
    segCopied: function (n) { return "コピー済 §" + n; }
  } : {
    cite: "引用", copyQuote: "复制引文", card: "引文图", link: "链接",
    copyFail: "没能复制，请长按文字手动复制", copied: "已复制", copiedSrc: "已复制 · 附出处", linkCopied: "已复制链接",
    copy: "复制", download: "下载", copyImg: "复制图片", share: "分享", imgCopied: "已复制图片",
    question: "提问", original: "原文", dark: "深色", cover: "封面", face: "头像", pics: "配图", url: "网址", autoCopy: "复制长段文字时附上出处",
    shortPref: "用短链接", qr: "二维码", copyLink: "复制链接",
    whole: "整段", onlyText: "去掉出处", textCopied: "已复制 · 不带出处", formats: "引用格式", save: "保存图片",
    close: "关闭", excerpt: "节选", q: "问", wholeTurn: "原文 · 整段", accessed: "引用日期",
    translation: "译文", wholeTrans: "译文 · 整段",
    langs: { ja: "日文", en: "英文", zh: "中文", ko: "韩文", fr: "法文", de: "德文", es: "西班牙文", it: "意大利文", pt: "葡萄牙文", ru: "俄文" },
    origIn: "原载", origTitle: "原题", trans: "中译", sep: "，", colon: "：", page: function (p) { return "第 " + p + " 页"; },
    refCopied: "已复制引用", errataCopied: "已复制勘误卡片", citeAt: "引用位置：", unpin: "改为整篇", draft: "这篇是初译待校稿，引用前请核对原文。",
    scanPage: function (n) { return "扫描第 " + n + " 页"; }, segLink: function (n) { return "复制第 " + n + " 段的链接（§" + n + "）"; },
    segCopied: function (n) { return "已复制 §" + n; }
  };

  /* ---------------------------------------------------------------- settings */
  var KEY = "pa-cite";
  var prefs = { copy: true, style: "gbt", q: true, orig: false, dark: false, short: true, qr: false, url: true, cover: true, face: true, pics: true };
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
  // what somebody was when the entry came out: the entry's own words, else the dated record
  function roleAt(name) { return roleOf[name] || (D.roles || {})[name] || ""; }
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
  /*
    The language the facts are given in. A quotation of the translation - and the page's own
    reference - speaks as the page does: SAY is "". A quotation of the original speaks the
    original's language (speak): the people under the names the original gives them, the title it
    ran under, the publication's own name, no translator, and the reference's few words of its own
    in that language too. Names, posts and publications come from the page's record (cite-data.html:
    names / rolesIn / outletIn, filled from _data/cite_names.yml and the people library); where the
    record has none the page's wording stands.
  */
  var SAY = "";
  function speak(lang, fn) { var was = SAY; SAY = lang || ""; try { return fn(); } finally { SAY = was; } }
  // the column of the record a language reads: Japanese its own, every language in Latin letters the English
  function column(lang) { return lang === "ja" ? "ja" : !lang || /^(zh|ko)/.test(lang) ? "" : "en"; }
  function nameIn(name, lang) {
    var c = column(lang === undefined ? SAY : lang);
    return (c && D.names && D.names[c] && D.names[c][name]) || name;
  }
  // a post is given only in a language the record has it in: nothing is better than a Chinese title under an English name
  function roleIn(name, lang) {
    lang = lang === undefined ? SAY : lang;
    if (!lang) return roleAt(name);
    return ((D.rolesIn || {})[lang] || {})[name] || "";
  }
  function outletIn() {
    var c = column(SAY), o = c && D.outletIn && cleanOutlet(D.outletIn[c]);
    if (!o) return outletFull;
    return o + (issue && o.indexOf(issue) < 0 ? " " + issue : "");
  }
  // the reference's own words
  var WORDS = {
    zh: { origIn: "原载", origTitle: "原题", sep: "，", colon: "：", accessed: "引用日期", etal: ", 等", and: "、", by: "译", stop: "。", q: "问", excerpt: "节选", bib: "chinese",
      page: function (p) { return "第 " + p + " 页"; }, upTo: function (d) { return "不晚于 " + d; } },
    ja: { origIn: "初出", origTitle: "原題", sep: "、", colon: "：", accessed: "閲覧", etal: ", ほか", and: "・", by: "訳", stop: "", q: "Q", excerpt: "抜粋", bib: "japanese",
      page: function (p) { return "p." + p; }, upTo: function (d) { return d + " 以前"; } },
    en: { origIn: "First published in", origTitle: "Original title", sep: ", ", colon: ": ", accessed: "accessed", etal: ", et al.", and: ", ", by: "trans.", stop: ".", q: "Q", excerpt: "excerpt", bib: "english",
      page: function (p) { return "p. " + p; }, upTo: function (d) { return "by " + d; } }
  };
  var BIB = { fr: "french", de: "german", es: "spanish", it: "italian", pt: "portuguese", ko: "korean" };
  function words(lang) {
    lang = lang === undefined ? SAY : lang;
    return WORDS[lang === "ja" || lang === "zh" ? lang : lang ? "en" : JA ? "ja" : "zh"];
  }
  // the language a quotation speaks: the original's, when it is the original throughout
  function tongueOf(q) { return q && q.lang === "original" && q.parts[0].lang !== PAGE_LANG ? q.parts[0].lang : ""; }
  // the page-wide reference follows the view: the original view, or the original's own tab, cites the original
  function viewLang() {
    var orig = primary(D.origLang), root = document.querySelector("[data-parallel-translation]");
    if (!orig || orig === PAGE_LANG) return "";
    if (root && root.getAttribute("data-view") === "original") return orig;
    var tab = document.querySelector("[data-gf-language-panel]:not([hidden])");
    return tab && primary(tab.getAttribute("lang") || tab.getAttribute("data-gf-language-panel")) === orig ? orig : "";
  }
  function titleIn() { return SAY && origTitle ? origTitle : title; }
  function dateZh() { return D.dateApprox ? words().upTo(D.date) : D.date; }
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
  // While the dialog builds its display copy, each fact in a reference is marked with its role
  // (who, title, src, date, page, url, by, site, seen, orig, iv), so the display can set the facts
  // apart from the format's own words and move the same fact when the format changes. Copies are
  // built with MARK off and carry no marks.
  var MARK = false;
  function tk(role, s) { return MARK && s ? "\u0001" + role + "\u0002" + s + "\u0003" : s; }
  function nm(p) { return tk("who", nameIn(p.name)); }
  function namesGBT(list) {
    var n = list.map(nm);
    return n.length > 3 ? n.slice(0, 3).join(", ") + words().etal : n.join(", ");
  }
  function namesAPA(list) {
    var n = list.map(nm);
    if (n.length <= 1) return n.join("");
    if (n.length > 20) n = n.slice(0, 19).concat(["… " + n[n.length - 1]]);
    return n.slice(0, -1).join(", ") + ", & " + n[n.length - 1];
  }
  function namesMLA(list) {
    var n = list.map(nm);
    if (n.length === 1) return n[0];
    if (n.length === 2) return n[0] + ", and " + n[1];
    return n.length ? n[0] + ", et al" : "";
  }
  function endDot(s) { return /[.。!?！？]\u0003?$/.test(s) ? s : s + "."; }
  // GB/T 7714 gives the page quoted (引文页码) where a quotation has one, else the article's pages
  function origNote(atPage) {
    var bits = [], pg = atPage || pages, W = words(), out = outletIn();
    if (out) bits.push(W.origIn + ": " + tk("src", out) + ", " + tk("date", dateZh()) + (pg ? ": " + tk("page", pg) : ""));
    if (origTitle && !SAY) bits.push(W.origTitle + ": " + tk("orig", origTitle)); // an original is cited under that title already
    return bits.map(endDot).join(" ");
  }

  function ref(style, url, atPage) {
    var list = people;
    url = tk("url", url || link(""));
    var ti = tk("title", titleIn()), tr = tk("by", translator), site = tk("site", D.site);
    var W = words(), out = outletIn(), asTrans = translated && !SAY; // the words quoted are the original's: no translator to name
    if (style === "apa") {
      var a = namesAPA(list);
      var head = a ? endDot(a) + " (" + tk("date", dateAPA()) + "). " + ti : ti + ". (" + tk("date", dateAPA()) + ")";
      return head + (kindWord ? " [" + kindWord + "]" : "") + (asTrans ? " (" + tr + ", Trans.)" : "") + ". " + site + ". " + url +
        (out ? " (Original work published in " + tk("src", out) + ")" : "");
    }
    if (style === "mla") {
      var m = namesMLA(list);
      return (m ? endDot(m) + " " : "") + "“" + endDot(ti) + "” " +
        (kindWord === "Interview" && interviewer ? "Interview by " + endDot(tk("iv", nameIn(interviewer))) + " " : "") +
        (asTrans ? "Translated by " + tr + ", " : "") + site + ", " + url + ". " +
        (out ? "Originally published in " + tk("src", out) + ", " + tk("date", D.dateApprox ? "ca. " + dp[0] : dateMLA(dp[0], dp[1], dp[2])) + ". " : "") +
        "Accessed " + tk("seen", dateMLA(today.getFullYear(), today.getMonth() + 1, today.getDate())) + ".";
    }
    if (style === "bibtex") return bibtex(list, url);
    if (style === "md") {
      var who = list.map(nm).join(W.and);
      var pg = atPage ? W.page(atPage) : pages;
      var wide = W === WORDS.en ? [" (", ")"] : ["（", "）"];
      var src = out ? W.origIn + " " + tk("src", out) + wide[0] + tk("date", dateZh()) + (pg ? W.sep + tk("page", pg) : "") + wide[1] : tk("date", dateZh());
      var by = asTrans ? (JA ? tr : site + " " + T.trans) : site;
      return (who ? who + W.colon : "") + "[" + tk("title", titleIn().replace(/([\[\]])/g, "\\$1")) + "](" + url + ")" + W.sep + src + W.sep + by + W.sep + W.accessed + " " + tk("seen", todayISO) + W.stop;
    }
    // GB/T 7714-2015, electronic resource: 责任者. 题名[EB/OL]. 译者, 译. (发布日期)[引用日期]. 网址.
    var g = namesGBT(list);
    return (g ? g + ". " : "") + ti + "[EB/OL]. " + (asTrans ? tr + ", " + W.by + ". " : "") + "[" + tk("seen", todayISO) + "]. " + url + ". " + origNote(atPage);
  }

  function bibtex(list, url) {
    var key = "pokeamice:" + (D.date || "").replace(/-/g, "") + (D.slug ? "-" + String(D.slug).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 32) : "");
    var esc = function (s) { return String(s).replace(/([{}])/g, "\\$1"); };
    var note = [], W = words(), out = outletIn();
    if (out) note.push(W.origIn + W.colon + tk("src", out) + W.sep + tk("date", dateZh()) + (pages ? W.sep + tk("page", pages) : ""));
    if (origTitle && !SAY) note.push(W.origTitle + W.colon + tk("orig", origTitle));
    if (translated && !SAY) note.push(W.by + W.colon + tk("by", translator));
    if (D.proof === "draft" && !JA && !SAY) note.push("初译待校");
    var f = [
      ["author", list.map(function (p) { return "{" + tk("who", esc(nameIn(p.name))) + "}"; }).join(" and ")],
      ["title", "{" + tk("title", esc(titleIn())) + "}"],
      ["howpublished", tk("site", esc(D.site))],
      ["year", tk("date", String(dp[0] || ""))],
      ["month", D.dateApprox ? "" : tk("date", (MONTH[dp[1] - 1] || "").slice(0, 3).toLowerCase())],
      ["url", url],
      ["urldate", tk("seen", todayISO)],
      ["note", esc(note.join(W === WORDS.en ? "; " : "；"))],
      ["language", BIB[SAY] || W.bib]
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
  // a turn's two wordings
  var TRANS_CELL = ".ed-trans, .parallel-text__cell--translation", ORIG_CELL = ".ed-orig, .parallel-text__cell--original", CELLS = TRANS_CELL + ", " + ORIG_CELL;

  function rootOf(node) {
    var el = node && (node.nodeType === 1 ? node : node.parentElement);
    return el && el.closest ? el.closest(ROOT_SEL) : null;
  }
  // a fragment as text, one line per block, without the toggles, note marks and speaker labels
  function fragText(frag, keep) {
    Array.prototype.forEach.call(frag.querySelectorAll(NOISE + ", [" + OFF + "]"), function (n) { n.remove(); });
    var out = "";
    (function walk(n) {
      for (var c = n.firstChild; c; c = c.nextSibling) {
        if (c.nodeType === 3) out += c.nodeValue.replace(keep ? /[^\S\n]+/g : /\s+/g, " ");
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
  /*
    A selection takes in more than the reader sees. The "原文" view hides each turn's translation
    and leaves it in the document; a language tab hides the other languages' panels; a closed
    <details> keeps its text. A range dragged over two turns runs through all of it, so the words
    are read as the page shows them: what is not laid out is not part of the passage.
  */
  var OFF = "data-cite-off";
  function laidOut(el) {
    if (el.checkVisibility) return el.checkVisibility() || getComputedStyle(el).display === "contents";
    var up = el.parentElement;
    return getComputedStyle(el).display !== "none" && !(up && up.tagName === "DETAILS" && !up.open && el.tagName !== "SUMMARY");
  }
  // the outermost elements of el that the range touches and the page does not show
  function unseenIn(r, el) {
    var out = [];
    (function walk(n) {
      for (var c = n.firstElementChild; c; c = c.nextElementSibling) {
        if (!r.intersectsNode(c)) continue;
        if (laidOut(c)) walk(c); else out.push(c);
      }
    })(el);
    return out;
  }
  // a text typed line by line and shown so (white-space: pre-line - the staff blogs' originals): its
  // line ends are the text's own, not the file's
  function keepsLines(range, el) {
    var at = range.startContainer.nodeType === 1 ? range.startContainer : range.startContainer.parentElement;
    return /pre|break-spaces/.test(getComputedStyle(at && el.contains(at) ? at : el).whiteSpace);
  }
  // the text of r, all of it or only what is shown: the copy is taken with the hidden parts marked, and loses them
  function rangeText(r, el, seen) {
    var off = seen ? unseenIn(r, el) : [];
    off.forEach(function (n) { n.setAttribute(OFF, ""); });
    var frag = r.cloneContents();
    off.forEach(function (n) { n.removeAttribute(OFF); });
    return fragText(frag, keepsLines(r, el));
  }
  function clipText(range, el) {
    if (!range.intersectsNode(el) || !(el.checkVisibility ? el.checkVisibility() : el.getClientRects().length)) return "";
    var r = document.createRange();
    r.selectNodeContents(el);
    if (range.compareBoundaryPoints(Range.START_TO_START, r) > 0) r.setStart(range.startContainer, range.startOffset);
    if (range.compareBoundaryPoints(Range.END_TO_END, r) < 0) r.setEnd(range.endContainer, range.endOffset);
    if (r.collapsed) return "";
    return rangeText(r, el, true);
  }
  // a whole cell: every word of it, shown or not (the other language of a turn is usually folded away), unless `seen`
  function fullText(el, seen) { var r = document.createRange(); r.selectNodeContents(el); return rangeText(r, el, seen); }

  /*
    Which language a passage is in, and so how the card sets it. The page says it where it can -
    lang on a turn's original, on a language panel - and the characters say it where the page
    does not. A new language needs a line in WRITING (and a name in T.langs), nothing else.
  */
  var PAGE_LANG = primary(D.lang || document.documentElement.lang) || "zh";
  function primary(tag) {
    tag = String(tag || "").trim().toLowerCase();
    var named = { japanese: "ja", english: "en", chinese: "zh", korean: "ko", french: "fr", german: "de", spanish: "es", italian: "it", "日本語": "ja", "日文": "ja", "日语": "ja", "英文": "en", "英语": "en", "英語": "en", "中文": "zh" };
    return named[tag] || (/^[a-z]{2,3}(-|_|$)/.test(tag) ? tag.split(/[-_]/)[0] : "");
  }
  var KANA = /[\u3040-\u30ff]/, HANGUL = /[\uac00-\ud7af]/, HAN = /[\u3400-\u9fff]/, LETTERS = /[A-Za-z\u00c0-\u024f\u0370-\u03ff\u0400-\u04ff]/;
  // {lang: "ja", script: "ja" | "hans" | "hant" | "ko" | "latin"}
  // `hint`: the language the entry names for its original, when the passage is one
  function writingOf(cell, text, hint, sure) {
    var el = cell && cell.closest ? cell.closest("[lang]") : null;
    var tag = el && el !== document.documentElement && el !== document.body ? el.getAttribute("lang") : "";
    var lang = primary(tag), cjk = KANA.test(text) || HAN.test(text) || HANGUL.test(text);
    // a label the words contradict (an English credit in a Japanese column) gives way to the words
    if (lang && !sure && /^(ja|zh|ko)$/.test(lang) !== cjk && (cjk || LETTERS.test(text))) lang = "";
    if (!lang) {
      var h = primary(hint), mine = /^(ja|zh)$/.test(PAGE_LANG) ? PAGE_LANG : "ja";
      tag = "";
      if (KANA.test(text)) lang = "ja";
      else if (HANGUL.test(text)) lang = "ko";
      else if (HAN.test(text)) { lang = /^(ja|zh)$/.test(h) ? h : mine; tag = lang === h ? hint : document.documentElement.lang; } // Han alone: the entry's word for it, else the page's
      else if (LETTERS.test(text)) lang = h && !/^(ja|zh|ko)$/.test(h) ? h : "en";
      else lang = PAGE_LANG;
    }
    var script = lang === "ja" ? "ja" : lang === "ko" ? "ko" : lang !== "zh" ? "latin" : /hant|[-_](tw|hk|mo)\b/i.test(tag) ? "hant" : "hans";
    return { lang: lang, script: script };
  }
  function speakerOf(block) {
    var s = clean(block.getAttribute("data-speaker"));
    return s && !PSEUDO.test(s) ? s : "";
  }
  function isQuestion(block) { return block.classList.contains("ed-turn--question") || block.classList.contains("speaker-is-question"); }

  /*
    The pictures inside a passage (the quote card sets them where they stand in the text). A picture
    counts when the selection runs right over it - text, picture, text, or a selection dragged past
    a picture at either end - and the page is showing it. Not the article's opening picture (that is
    the card's cover), not a whole scanned page (the scan reader's plates), not an icon or an emoji.
  */
  var PIC_SKIP = ".ed-hero, .sc-plate, .sc-region__crop--plate, .cite-dlg, .cite-bar, .cf-panel, [aria-hidden='true'], [hidden]";
  var SCAN_PAGE = /\/scan-archive\/[^?#]*\/pages\//;
  var BODY_SEL = ROOT_SEL.replace(", .ed-article", ""); // the reading text itself: not the header's portraits, not the lists after it
  function holds(range, node) {
    var r = document.createRange();
    r.selectNode(node);
    return range.compareBoundaryPoints(Range.START_TO_START, r) <= 0 && range.compareBoundaryPoints(Range.END_TO_END, r) >= 0;
  }
  function picturesIn(range, scope) {
    var out = [];
    Array.prototype.forEach.call(scope.querySelectorAll("img"), function (im) {
      if (!range.intersectsNode(im) || !holds(range, im) || !im.closest(BODY_SEL) || im.closest(PIC_SKIP)) return;
      var src = im.currentSrc || im.src || "";
      if (!src || SCAN_PAGE.test(src) || !im.getClientRects().length) return;
      var box = im.getBoundingClientRect();
      if (im.complete && im.naturalWidth && (box.width < 60 || box.height < 40)) return; // drawn as an icon
      var fig = im.closest("figure"), capEl = fig && fig.querySelector("figcaption"), cap = "";
      if (capEl) {
        var c = capEl.cloneNode(true);
        Array.prototype.forEach.call(c.querySelectorAll(".ed-figcap-orig, " + NOISE), function (n) { n.remove(); });
        cap = clean(c.textContent);
      }
      out.push({ el: im, src: src, cap: cap, capEl: cap ? capEl : null, shared: !!cap && fig.querySelectorAll("img").length > 1, im: null });
    });
    return out;
  }
  // how many lines of the selected text of `cell` come before `node`
  function linesBefore(range, cell, node) {
    var r = document.createRange(), at = document.createRange();
    r.selectNodeContents(cell);
    if (range.compareBoundaryPoints(Range.START_TO_START, r) > 0) r.setStart(range.startContainer, range.startOffset);
    at.selectNode(node);
    if (r.compareBoundaryPoints(Range.START_TO_START, at) >= 0) return 0;
    r.setEnd(at.startContainer, at.startOffset);
    var t = fragText(r.cloneContents());
    return t ? t.split("\n").length : 0;
  }
  // Each part that has pictures gets a flow: [{text}, {pics}, {text}…]. A picture inside the part's
  // own text goes after the paragraph it sits in; one between two turns after the turn before it.
  // Its caption, where the text holds it as a line of its own, leaves the text and goes under the picture.
  function placePictures(range, parts, shots) {
    var plan = parts.map(function () { return { before: [], at: {}, drop: {}, after: [] }; });
    shots.forEach(function (s) {
      var k = -1, inside = false;
      parts.forEach(function (p, i) {
        if (inside) return;
        if (p.cell && p.cell.contains(s.el)) { k = i; inside = true; return; }
        var a = p.block || p.cell;
        if (a && (a.compareDocumentPosition(s.el) & Node.DOCUMENT_POSITION_FOLLOWING)) k = i;
      });
      if (k < 0) { plan[0].before.push(s); return; }
      if (!inside) { plan[k].after.push(s); return; }
      var cell = parts[k].cell, lines = parts[k].text.split("\n");
      var n = Math.min(linesBefore(range, cell, s.el), lines.length);
      (plan[k].at[n] = plan[k].at[n] || []).push(s);
      if (!s.capEl || !cell.contains(s.capEl) || !range.intersectsNode(s.capEl)) return;
      var from = linesBefore(range, cell, s.capEl), own = fullText(s.capEl).split("\n");
      var same = holds(range, s.capEl) && own.every(function (l, j) { return lines[from + j] === l; });
      if (same) own.forEach(function (l, j) { plan[k].drop[from + j] = true; });
      else s.cap = ""; // the text keeps what it has of the caption
    });
    parts.forEach(function (p, i) {
      var pl = plan[i];
      if (!pl.before.length && !pl.after.length && !Object.keys(pl.at).length) return;
      var flow = [], buf = [], lines = p.text.split("\n");
      function pics(list) {
        if (!list || !list.length) return;
        if (buf.length) { flow.push({ text: buf.join("\n") }); buf = []; }
        var last = flow[flow.length - 1];
        if (last && last.pics) last.pics = last.pics.concat(list); else flow.push({ pics: list.slice() });
      }
      pics(pl.before);
      if (flow.length) flow[0].lead = true; // ahead of the turn, not inside it: the card sets it above the speaker's name
      lines.forEach(function (l, j) { pics(pl.at[j]); if (!pl.drop[j]) buf.push(l); });
      pics(pl.at[lines.length]);
      if (buf.length) { flow.push({ text: buf.join("\n") }); buf = []; }
      pics(pl.after);
      p.flow = flow;
    });
  }

  // the passage, turn by turn: [{text, speaker, q, block}], plus where it is and what it answers
  var SENT_END = /[。！？!?…」』”）).]$/;
  function cuts(p, cell) {
    p.head = p.tail = false;
    if (!cell || !p.text) return p;
    var full = clean(fullText(cell, true)), t = clean(p.text), at = full.indexOf(t);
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
    if (blocks.length) {
      /*
        A turn holds its translation and its original, and the view decides which of them shows.
        The passage is what the reader took of what shows: turn by turn the translation, else the
        original - the "原文" view, or a turn whose original was unfolded and selected. A selection
        that begins and ends in originals (the right-hand column of the side-by-side view) is the
        original all the way, though it runs over the translations between them.
      */
      var ends = [range.startContainer, range.endContainer].map(function (n) { return (n.nodeType === 1 ? n : n.parentElement).closest(CELLS); });
      var side = ends[0] && ends[0].matches(ORIG_CELL) && ends[1] && ends[1].matches(ORIG_CELL) ? ORIG_CELL : TRANS_CELL;
      blocks.forEach(function (b) {
        // a numbered prose paragraph (see paragraphLinks) is its own cell, not a turn
        var prose = b.classList.contains("prose-segment-block"), cell = null, text = "";
        (prose ? [b] : [side, side === ORIG_CELL ? TRANS_CELL : ORIG_CELL]).some(function (c) {
          cell = prose ? c : b.querySelector(c);
          text = cell ? clipText(range, cell) : "";
          return text;
        });
        var orig = !!text && !prose && cell.matches(ORIG_CELL);
        parts.push(cuts({ text: text, speaker: speakerOf(b), q: isQuestion(b), block: b, cell: cell, orig: orig }, cell));
      });
      // turns that are neither (a scan's untranslated lines): as they stand
      if (!parts.some(function (p) { return p.text; })) {
        parts.forEach(function (p) { p.cell = p.block; p.text = clipText(range, p.block); p.orig = true; cuts(p, p.cell); });
      }
    } else {
      var t = clipText(range, root);
      if (t) parts.push(cuts({ text: t, speaker: "", q: false, block: null, cell: (range.startContainer.nodeType === 1 ? range.startContainer : range.startContainer.parentElement) || root, orig: false }, null));
    }
    parts = parts.filter(function (p) { return p.text; });
    if (!parts.length) return null;
    // the language of each part; a page with no turns shows its original in a panel of its own (the director's blog)
    var origLang = primary(D.origLang);
    parts.forEach(function (p) {
      // a translation is in the language its cell names, whatever a few words of it look like
      var w = writingOf(p.cell, p.text, p.orig ? D.origLang : "", !p.orig && !!p.block && p.cell.matches(TRANS_CELL));
      p.lang = w.lang;
      p.script = w.script;
      if (!p.orig && w.lang !== PAGE_LANG && (!origLang || origLang === w.lang)) p.orig = true;
      p.typed = keepsLines(range, p.cell);
      if (!p.block) p.cell = root;
    });
    // "translation": the page's own language throughout; "original": the original throughout; else "mixed"
    var lang = parts.every(function (p) { return p.lang === PAGE_LANG && !p.orig; }) ? "translation" : parts.every(function (p) { return p.orig; }) ? "original" : "mixed";
    // the pictures the selection runs over, each where it stands in the passage
    var shots = picturesIn(range, scope);
    if (shots.length) placePictures(range, parts, shots);

    var first = parts[0].block;
    var anchor = first ? first.id : "";
    var context = null;
    // the question this passage answers, if the passage does not already include it
    var firstAnswer = parts.filter(function (p) { return !p.q; })[0];
    if (firstAnswer && firstAnswer.block && !parts[0].q) {
      var chap = firstAnswer.block.closest(".ed-chapter");
      var qb = chap && chap.querySelector(".ed-turn--question");
      if (qb && qb !== firstAnswer.block && (qb.compareDocumentPosition(firstAnswer.block) & Node.DOCUMENT_POSITION_FOLLOWING)) {
        // in the language of the answer
        var qc = (firstAnswer.orig && qb.querySelector(".ed-orig")) || qb.querySelector(".ed-trans");
        var qt = qc ? fullText(qc) : "";
        var qw = qt ? writingOf(qc, qt, qc.matches(ORIG_CELL) ? D.origLang : "", !qc.matches(ORIG_CELL)) : null;
        if (qt) context = { text: qt, speaker: speakerOf(qb) || interviewer, script: qw.script, lang: qc.matches(ORIG_CELL) && qw.lang !== PAGE_LANG ? qw.lang : "" };
      }
    }
    // the printed page, where the scan says which one it is
    var page = "";
    if (first && first.hasAttribute("data-scan-page-index") && D.pageLabels) {
      var lab = D.pageLabels[first.getAttribute("data-scan-page-index")];
      if (lab) page = String(lab);
    }
    // the same turns in their other wording - the original of a translation, the translation of an
    // original (whole turns: a partial selection cannot be mapped)
    var original = "", partial = false, otherScript = "";
    if (lang !== "mixed") {
      var mine = lang === "original" ? ".ed-orig" : ".ed-trans", theirs = lang === "original" ? ".ed-trans" : ".ed-orig";
      parts.forEach(function (p) {
        if (!p.block) return;
        var oc = p.block.querySelector(theirs);
        if (!oc) return;
        var ot = fullText(oc);
        if (!ot) return;
        var tc = p.block.querySelector(mine);
        if (tc && clean(fullText(tc)) !== clean(p.text)) partial = true;
        original += (original ? "\n" : "") + ot;
        if (!otherScript) otherScript = writingOf(oc, ot, lang === "original" ? "" : D.origLang, lang === "original").script;
      });
    }
    var speakers = [];
    parts.forEach(function (p) { if (!p.q && p.speaker && speakers.indexOf(p.speaker) < 0) speakers.push(p.speaker); });
    return {
      parts: parts, speakers: speakers, anchor: anchor, context: context, page: page, lang: lang,
      original: original, originalPartial: partial, otherScript: otherScript, pics: shots,
      hasBlocks: blocks.some(function (b) { return !b.classList.contains("prose-segment-block"); })
    };
  }

  // marks: an ellipsis where the passage starts or stops inside a sentence (the card; a copy keeps the reader's own selection)
  // A typist's line ends inside a sentence (the director's blog in English is broken every eight
  // words or so) are run together again for the card: a line goes on into the next when the next
  // begins in lower case, or when it does not itself end a sentence.
  function rejoin(text) {
    return text.split("\n").reduce(function (out, l) {
      var prev = out[out.length - 1];
      if (prev !== undefined && (/^[a-z\u00df-\u00ff]/.test(l) || !/[.!?…:)\]”"’']$/.test(prev))) out[out.length - 1] = prev + " " + l;
      else out.push(l);
      return out;
    }, []).join("\n");
  }
  function turns(q, marks) {
    var multi = q.parts.some(function (p) { return p.q; }) || q.speakers.length > 1;
    var last = q.parts.length - 1, prev = null;
    return q.parts.map(function (p, i) {
      var who = p.q ? (p.speaker || interviewer || T.q) : p.speaker;
      var joined = marks && p.typed && (p.script === "latin" || p.script === "ko");
      var t = joined ? rejoin(p.text) : p.text;
      // with pictures in the part, the same text in the pieces the pictures part it into
      var flow = p.flow ? p.flow.map(function (f) { return f.pics ? f : { text: joined ? rejoin(f.text) : f.text }; }) : null;
      var words = flow ? flow.filter(function (f) { return !f.pics; }) : [];
      // six dots between Han characters; one ellipsis and a space between words
      var worded = p.script === "latin" || p.script === "ko", pre = worded ? "… " : "……", post = worded ? " …" : "……";
      if (marks && i === 0 && p.head) { t = pre + t; if (words.length) words[0].text = pre + words[0].text; }
      if (marks && i === last && p.tail) {
        t = t.replace(/[，、,;；:：\s]+$/, "") + post;
        if (words.length) words[words.length - 1].text = words[words.length - 1].text.replace(/[，、,;；:：\s]+$/, "") + post;
      }
      var label = multi && who && who !== prev ? who : "";
      prev = who;
      // `label` is the page's name for the speaker (the key to the portrait and the post); `shown` is
      // that name in the language of the turn
      var lang = p.orig && p.lang !== PAGE_LANG ? p.lang : "";
      var shown = !label ? "" : p.q && !p.speaker && !interviewer ? words(lang).q : nameIn(label, lang);
      return { label: label, shown: shown, lang: lang, text: t, flow: flow };
    });
  }
  // what the passage is, for the line beside the site's name: the site's translation, or the
  // original and the language it is in
  function wordingOf(q, both) {
    var out = [];
    q.parts.forEach(function (p) {
      var name = T.langs[p.lang] || "";
      var l = p.orig ? name + T.original : p.lang !== PAGE_LANG ? name : !JA && translated ? T.trans : "";
      if (l && out.indexOf(l) < 0) out.push(l);
    });
    // an original with the site's translation set under it
    if (both && q.lang === "original" && q.original && !JA && translated) out.push(T.trans);
    return out.join(" · ");
  }
  function quoteBody(q, marks) {
    return speak(tongueOf(q), function () {
      return turns(q, marks).map(function (t) { return (t.label ? t.shown + words(t.lang).colon : "") + t.text; }).join("\n\n");
    });
  }
  // who the passage is attributed to: the turns' speakers; narration is the outlet's; a page with no turns is its author's
  function quoteWho(q) {
    if (q.hasBlocks) return q.speakers.map(function (s) { return { name: s, role: roleIn(s) }; });
    return people.map(function (p) { return { name: p.name, role: SAY ? roleIn(p.name) : p.role || roleAt(p.name) }; });
  }
  // the address a reader shares: the short link (/s/<code>, _plugins/short_links.rb) unless they
  // asked for the full one; its page turns #8 into #segment-8 and #p2 into #scan-page-2
  function link(hash) {
    hash = hash || "";
    if (!prefs.short || !D.short) return D.url + hash;
    return D.short + hash.replace(/^#segment-(\d+)$/, "#$1").replace(/^#scan-page-(\d+)$/, "#p$1");
  }
  function quoteUrl(q) { return link(q.anchor ? "#" + q.anchor : ""); }
  function attribution(q) {
    return speak(tongueOf(q), function () {
      var W = words(), who = quoteWho(q).map(function (p) { return nameIn(p.name); }).join(W.and);
      var where = [outletIn() || D.site, dateZh()].filter(Boolean).join(W.sep) + (q.page ? W.sep + W.page(q.page) : "");
      return "——" + (who ? who + (where ? "｜" + where : "") : where);
    });
  }
  function compose(q, style) {
    var body = quoteBody(q);
    var url = quoteUrl(q);
    var line = attribution(q);
    var reference = speak(tongueOf(q), function () {
      return style === "link" ? titleIn() + " · " + D.site + "\n" + url : ref(style === "bibtex" ? "gbt" : style, url, q.page);
    });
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
    }
    // a modal dialog sits in the top layer: over it, the toast has to be inside it to be seen
    var host = dlg && dlg.hasAttribute("open") ? dlg : document.body;
    if (toastEl.parentNode !== host) host.appendChild(toastEl);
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
            '<button type="button" class="cite-chip" data-opt="face" aria-pressed="false" hidden>' + T.face + "</button>" +
            '<button type="button" class="cite-chip" data-opt="cover" aria-pressed="false" hidden>' + T.cover + "</button>" +
            '<button type="button" class="cite-chip" data-opt="pics" aria-pressed="false" hidden>' + T.pics + "</button>" +
            '<button type="button" class="cite-chip" data-opt="q" aria-pressed="false">' + T.question + "</button>" +
            '<button type="button" class="cite-chip" data-opt="orig" aria-pressed="false">' + T.original + "</button>" +
            '<button type="button" class="cite-chip" data-opt="dark" aria-pressed="false">' + T.dark + "</button>" +
            '<button type="button" class="cite-chip" data-opt="url" aria-pressed="false">' + T.url + "</button>" +
            '<button type="button" class="cite-chip" data-opt="qr" aria-pressed="false">' + T.qr + "</button>" +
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
          '<div class="cite-ref">' +
            '<div class="cite-ref__head"><div class="cite-fmt" role="tablist" aria-label="' + T.formats + '">' +
              STYLES.map(function (s) {
                return '<button type="button" role="tab" class="cite-fmt__tab" data-style="' + s[0] + '" aria-selected="false">' + s[1] + "</button>";
              }).join("") +
            '</div><button type="button" class="cite-ref__copy" data-copy-ref>' + T.copy + "</button></div>" +
            '<div class="cite-ref__text" role="tabpanel"></div>' +
          "</div>" +
        "</section>" +
        '<div class="cite-dlg__prefs">' +
          '<label class="cite-dlg__pref"' + (D.short ? "" : " hidden") + '><input type="checkbox" data-pref="short"> ' + T.shortPref + "</label>" +
          '<label class="cite-dlg__pref"><input type="checkbox" data-pref="copy"> ' + T.autoCopy + "</label>" +
        "</div>" +
      "</div>";
    document.body.appendChild(dlg);
    dlg.addEventListener("click", function (e) {
      if (e.target === dlg || e.target.closest("[data-close]")) { closeDialog(); return; }
      var tab = e.target.closest(".cite-fmt__tab");
      if (tab) { pickStyle(tab.getAttribute("data-style")); return; }
      var c = e.target.closest("[data-copy-ref]");
      if (c) {
        copyText(refPlain[prefs.style]).then(function () {
          c.textContent = T.copied; tick(); glow(dlg.querySelector(".cite-ref__text"));
          setTimeout(function () { c.textContent = T.copy; }, 1400);
        }, failed);
        return;
      }
      var lk = e.target.closest(".cite-tk--url");
      if (lk) { copyLink(lk); return; }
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
    dlg.querySelector("[data-pref='short']").addEventListener("change", function (e) {
      prefs.short = e.target.checked; savePrefs(); fillRefs("switch"); syncCopyLabels();
      if (dlgQuote) renderCard();
    });
    // the format tabs: arrow keys move between them
    dlg.querySelector(".cite-fmt").addEventListener("keydown", function (e) {
      var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (!d) return;
      e.preventDefault();
      var i = STYLES.findIndex(function (s) { return s[0] === prefs.style; });
      var next = STYLES[(i + d + STYLES.length) % STYLES.length][0];
      pickStyle(next);
      dlg.querySelector('.cite-fmt__tab[data-style="' + next + '"]').focus();
    });
    dlg.addEventListener("keydown", function (e) {
      var lk = e.target.closest && e.target.closest(".cite-tk--url");
      if (lk && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); copyLink(lk); }
    });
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
    Array.prototype.forEach.call(dlg.querySelectorAll(".cite-fmt__tab"), function (t) {
      t.setAttribute("aria-selected", t.getAttribute("data-style") === prefs.style ? "true" : "false");
    });
    syncCopyLabels();
  }
  function pickStyle(st) {
    if (st === prefs.style) return;
    prefs.style = st; savePrefs(); markStyle(); showRef("switch");
  }
  // the quote's link, or the article's (at the pinned paragraph or page, if any); every style is
  // built at once, plain for copying and marked for the display
  var refPlain = {}, refMarked = {};
  function fillRefs(how) {
    var q = dlgQuote;
    var url = q ? quoteUrl(q) : articleUrl();
    var at = q ? q.page : (pin ? pin.page : "");
    speak(q ? tongueOf(q) : viewLang(), function () {
      STYLES.forEach(function (s) {
        refPlain[s[0]] = ref(s[0], url, at);
        MARK = true;
        try { refMarked[s[0]] = ref(s[0], url, at); } finally { MARK = false; }
      });
    });
    var pl = dlg.querySelector(".cite-dlg__pin");
    pl.hidden = !!q || !pin;
    if (!q && pin) pl.querySelector("[data-pin-label]").textContent = T.citeAt + pin.label;
    if (dlg.hasAttribute("open") || how) showRef(how || "");
  }

  /*
    The display: the facts of the reference (people, title, source, date, link) in the ink, the
    format's own words and punctuation receding. Each fact is cut into units - a CJK character, a
    Latin word, a character of the link - keyed by role and position, so that when the format
    changes the same unit can travel from where it was to where the new format puts it; the
    format's words fade in after. On opening, the facts come in one role at a time.
  */
  var ORDER = ["who", "title", "iv", "by", "site", "src", "date", "page", "orig", "url", "seen"];
  var WHOLE = { date: 1, seen: 1, page: 1 };
  function richHTML(marked) {
    var out = "", count = {};
    var esc = function (t) { return t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); };
    marked.split("\u0001").forEach(function (part, i) {
      if (i === 0) { if (part) out += '<span class="cite-g">' + esc(part) + "</span>"; return; }
      var role = part.slice(0, part.indexOf("\u0002"));
      var body = part.slice(role.length + 1, part.indexOf("\u0003"));
      var rest = part.slice(part.indexOf("\u0003") + 1);
      var units = WHOLE[role] ? [body]
        : role === "url" ? body.replace(/^https?:\/\//, "\u0004$&\u0004").split(/\u0004/).reduce(function (a, seg, k) {
            return a.concat(k === 1 ? [seg] : seg.split("")); }, []).filter(Boolean)
        : body.match(/\s+|[\u2e80-\u9fff\uf900-\ufaff\u3000-\u303f\uff00-\uffef][，。、：；！？）」』】〉》,.;:!?)\]]*|[^\s\u2e80-\u9fff\uf900-\ufaff\u3000-\u303f\uff00-\uffef]+/g) || [];
      var html = units.map(function (u) {
        if (/^\s+$/.test(u)) return u;
        var n = count[role] = (count[role] || 0) + 1;
        return '<span class="cite-u" data-k="' + role + ":" + n + '">' + esc(u) + "</span>";
      }).join("");
      out += '<span class="cite-tk cite-tk--' + role + '"' +
        (role === "url" ? ' role="button" tabindex="0" title="' + T.copyLink + '"' : "") + ">" + html + "</span>";
      if (rest) out += '<span class="cite-g">' + esc(rest) + "</span>";
    });
    return out;
  }
  function showRef(how) {
    var box = dlg.querySelector(".cite-ref__text");
    var st = prefs.style;
    var moving = how === "switch" && !stillMotion() && dlg.hasAttribute("open");
    var before = {}, h0 = box.offsetHeight;
    if (moving) Array.prototype.forEach.call(box.querySelectorAll(".cite-u"), function (u) { before[u.getAttribute("data-k")] = u.getBoundingClientRect(); });
    box.innerHTML = richHTML(refMarked[st] || "");
    box.classList.toggle("is-bib", st === "bibtex");
    box.setAttribute("aria-label", (STYLES.find(function (s) { return s[0] === st; }) || [])[1] || "");
    if (stillMotion() || !box.animate) return;
    var units = Array.prototype.slice.call(box.querySelectorAll(".cite-u"));
    var glue = box.querySelectorAll(".cite-g");
    if (moving) {
      var h1 = box.offsetHeight;
      if (h0 && h1 !== h0) box.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: 360, easing: "cubic-bezier(.2,.8,.2,1)" });
      units.forEach(function (u, i) {
        var b = before[u.getAttribute("data-k")];
        if (!b) { u.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 220, delay: 220, fill: "backwards" }); return; }
        var a = u.getBoundingClientRect(), dx = b.left - a.left, dy = b.top - a.top;
        if (Math.abs(dx) + Math.abs(dy) < 1) return;
        u.animate([{ transform: "translate(" + dx + "px," + dy + "px)" }, { transform: "none" }],
          { duration: 460, delay: Math.min(i, 120) * 1.5, easing: "cubic-bezier(.2,.75,.15,1)", fill: "backwards" });
      });
      Array.prototype.forEach.call(glue, function (g) { g.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 220, delay: 300, fill: "backwards" }); });
    } else if (how === "open") {
      // one role after another: who said it, what it is, where and when, where to find it
      var seen = [];
      units.forEach(function (u) { var r = u.getAttribute("data-k").split(":")[0]; if (seen.indexOf(r) < 0) seen.push(r); });
      seen.sort(function (a, b) { return ORDER.indexOf(a) - ORDER.indexOf(b); });
      units.forEach(function (u) {
        var k = u.getAttribute("data-k").split(":"), step = seen.indexOf(k[0]);
        u.animate([{ opacity: 0, transform: "translateY(6px)" }, { opacity: 1, transform: "none" }],
          { duration: 320, delay: 140 + step * 75 + Math.min(+k[1], 40) * 4, easing: "cubic-bezier(.2,.8,.2,1)", fill: "backwards" });
      });
      Array.prototype.forEach.call(glue, function (g) { g.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 260, delay: 140 + seen.length * 75 + 120, fill: "backwards" }); });
    }
  }
  // what was copied lights up, start to end
  function glow(el) {
    if (stillMotion() || !el || !el.animate) return;
    Array.prototype.forEach.call(el.querySelectorAll(".cite-u, .cite-g"), function (u, i) {
      u.animate([{ backgroundColor: "rgba(59, 91, 219, 0.2)" }, { backgroundColor: "rgba(59, 91, 219, 0)" }],
        { duration: 650, delay: Math.min(i, 160) * 2.5, easing: "ease-out", fill: "backwards" });
    });
  }
  function copyLink(el) {
    copyText(el.textContent).then(function () { toast(T.linkCopied); tick(); glow(el); }, failed);
  }
  function openDialog(q) {
    if (!dlg) buildDialog();
    dlgQuote = q || null;
    fillRefs();
    markStyle();
    dlg.querySelector("[data-pref='copy']").checked = !!prefs.copy;
    dlg.querySelector("[data-pref='short']").checked = !!prefs.short;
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
      var other = dlg.querySelector("[data-opt='orig']"); // the same turns' other wording
      other.hidden = !q.original;
      other.textContent = q.lang === "original" ? T.translation : T.original;
      var stage = dlg.querySelector(".cite-card__stage");
      stage.classList.add("is-empty");
      dlg.querySelector(".cite-card__img").removeAttribute("src");
      renderCard();
    }
    document.documentElement.classList.add("cite-lock");
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    dlg.scrollTop = 0;
    showRef("open");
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

  /* ---------------------------------------------------------------- QR code */
  // the short link as a QR code, for the quote card and the dialog's stub. Written here so nothing is
  // loaded: byte mode, error correction level M, versions 1-10 (up to 213 bytes - a short link and its
  // fragment need version 3). ISO/IEC 18004: Reed-Solomon over GF(256); of the eight masks the one with
  // the lowest penalty (runs, 2x2 blocks, balance) is kept. qrMatrix(text) -> rows of booleans, or null.
  var qrMatrix = (function () {
    var ECC = [0, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26]; // codewords per block at level M
    var BLOCKS = [0, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5];
    var EXP = [], LOG = [];
    for (var i = 0, x = 1; i < 255; i++) { EXP[i] = x; LOG[x] = i; x <<= 1; if (x & 256) x ^= 0x11d; }
    for (i = 255; i < 512; i++) EXP[i] = EXP[i - 255];
    function mul(a, b) { return a && b ? EXP[LOG[a] + LOG[b]] : 0; }
    function divisor(deg) {
      var r = [];
      for (var i = 0; i < deg - 1; i++) r.push(0);
      r.push(1);
      for (var k = 0, root = 1; k < deg; k++) {
        for (var j = 0; j < r.length; j++) { r[j] = mul(r[j], root); if (j + 1 < r.length) r[j] ^= r[j + 1]; }
        root = mul(root, 2);
      }
      return r;
    }
    function remainder(data, div) {
      var r = div.map(function () { return 0; });
      data.forEach(function (b) {
        var f = b ^ r.shift();
        r.push(0);
        div.forEach(function (c, i) { r[i] ^= mul(c, f); });
      });
      return r;
    }
    function rawModules(v) {
      var r = (16 * v + 128) * v + 64;
      if (v >= 2) { var n = Math.floor(v / 7) + 2; r -= (25 * n - 10) * n - 55; if (v >= 7) r -= 36; }
      return r;
    }
    function dataWords(v) { return Math.floor(rawModules(v) / 8) - ECC[v] * BLOCKS[v]; }
    function alignment(v) {
      if (v === 1) return [];
      var n = Math.floor(v / 7) + 2, step = Math.ceil((v * 4 + 4) / (n * 2 - 2)) * 2, out = [6];
      for (var p = v * 4 + 10; out.length < n; p -= step) out.splice(1, 0, p);
      return out;
    }

    return function (text) {
      var bytes = Array.prototype.slice.call(new TextEncoder().encode(text));
      for (var v = 1; v <= 10 && 4 + (v < 10 ? 8 : 16) + bytes.length * 8 > dataWords(v) * 8; v++);
      if (v > 10) return null;

      // the data: mode, length, bytes, terminator, padding
      var bits = [];
      var put = function (val, n) { for (var i = n - 1; i >= 0; i--) bits.push((val >>> i) & 1); };
      var cap = dataWords(v) * 8;
      put(4, 4); put(bytes.length, v < 10 ? 8 : 16);
      bytes.forEach(function (b) { put(b, 8); });
      put(0, Math.min(4, cap - bits.length));
      put(0, (8 - bits.length % 8) % 8);
      for (var pad = 0xec; bits.length < cap; pad ^= 0xec ^ 0x11) put(pad, 8);
      var data = [];
      for (i = 0; i < bits.length; i += 8) { for (var b = 0, j = 0; j < 8; j++) b = (b << 1) | bits[i + j]; data.push(b); }

      // split into blocks, add each block's error correction, interleave
      var nb = BLOCKS[v], el = ECC[v], raw = Math.floor(rawModules(v) / 8);
      var nShort = nb - raw % nb, shortLen = Math.floor(raw / nb), div = divisor(el), blocks = [];
      for (i = 0, k = 0; i < nb; i++) {
        var dat = data.slice(k, k + shortLen - el + (i < nShort ? 0 : 1));
        k += dat.length;
        var ec = remainder(dat, div);
        if (i < nShort) dat.push(0);
        blocks.push(dat.concat(ec));
      }
      var words = [];
      for (i = 0; i < blocks[0].length; i++) {
        blocks.forEach(function (bl, j) { if (i !== shortLen - el || j >= nShort) words.push(bl[i]); });
      }

      // the function patterns
      var size = v * 4 + 17, m = [], fn = [];
      for (i = 0; i < size; i++) { m.push([]); fn.push([]); for (j = 0; j < size; j++) { m[i].push(false); fn[i].push(false); } }
      var set = function (x, y, on) { m[y][x] = on; fn[y][x] = true; };
      for (i = 0; i < size; i++) { set(6, i, i % 2 === 0); set(i, 6, i % 2 === 0); }
      [[3, 3], [size - 4, 3], [3, size - 4]].forEach(function (c) {
        for (var dy = -4; dy <= 4; dy++) for (var dx = -4; dx <= 4; dx++) {
          var d = Math.max(Math.abs(dx), Math.abs(dy)), xx = c[0] + dx, yy = c[1] + dy;
          if (xx >= 0 && xx < size && yy >= 0 && yy < size) set(xx, yy, d !== 2 && d !== 4);
        }
      });
      var ap = alignment(v), na = ap.length;
      for (i = 0; i < na; i++) for (j = 0; j < na; j++) {
        if ((i === 0 && j === 0) || (i === 0 && j === na - 1) || (i === na - 1 && j === 0)) continue;
        for (var dy = -2; dy <= 2; dy++) for (var dx = -2; dx <= 2; dx++) set(ap[i] + dx, ap[j] + dy, Math.max(Math.abs(dx), Math.abs(dy)) !== 1);
      }
      var format = function (mask) {
        var d = mask, r = d; // level M is 00
        for (var i = 0; i < 10; i++) r = (r << 1) ^ ((r >>> 9) * 0x537);
        var f = ((d << 10) | r) ^ 0x5412, bit = function (i) { return ((f >>> i) & 1) === 1; };
        for (i = 0; i <= 5; i++) set(8, i, bit(i));
        set(8, 7, bit(6)); set(8, 8, bit(7)); set(7, 8, bit(8));
        for (i = 9; i < 15; i++) set(14 - i, 8, bit(i));
        for (i = 0; i < 8; i++) set(size - 1 - i, 8, bit(i));
        for (i = 8; i < 15; i++) set(8, size - 15 + i, bit(i));
        set(8, size - 8, true);
      };
      format(0);
      if (v >= 7) {
        var r = v;
        for (i = 0; i < 12; i++) r = (r << 1) ^ ((r >>> 11) * 0x1f25);
        var vb = (v << 12) | r;
        for (i = 0; i < 18; i++) { var on = ((vb >>> i) & 1) === 1, a = size - 11 + i % 3, c = Math.floor(i / 3); set(a, c, on); set(c, a, on); }
      }

      // the codewords, in the zigzag
      for (var right = size - 1, n = 0; right >= 1; right -= 2) {
        if (right === 6) right = 5;
        for (var vert = 0; vert < size; vert++) for (j = 0; j < 2; j++) {
          var x = right - j, y = ((right + 1) & 2) === 0 ? size - 1 - vert : vert;
          if (!fn[y][x] && n < words.length * 8) { m[y][x] = ((words[n >>> 3] >>> (7 - (n & 7))) & 1) === 1; n++; }
        }
      }

      // the mask with the lowest penalty
      var flip = function (mask) {
        for (var y = 0; y < size; y++) for (var x = 0; x < size; x++) {
          var t = [(x + y) % 2, y % 2, x % 3, (x + y) % 3, (Math.floor(x / 3) + Math.floor(y / 2)) % 2,
            x * y % 2 + x * y % 3, (x * y % 2 + x * y % 3) % 2, ((x + y) % 2 + x * y % 3) % 2][mask];
          if (t === 0 && !fn[y][x]) m[y][x] = !m[y][x];
        }
      };
      var penalty = function () {
        var p = 0, dark = 0, y, x, run, prev;
        for (var pass = 0; pass < 2; pass++) for (y = 0; y < size; y++) {
          run = 0; prev = null;
          for (x = 0; x < size; x++) {
            var cell = pass ? m[x][y] : m[y][x];
            if (cell === prev) { run++; if (run === 5) p += 3; else if (run > 5) p++; } else { run = 1; prev = cell; }
          }
        }
        for (y = 0; y < size; y++) for (x = 0; x < size; x++) {
          if (m[y][x]) dark++;
          if (x < size - 1 && y < size - 1 && m[y][x] === m[y][x + 1] && m[y][x] === m[y + 1][x] && m[y][x] === m[y + 1][x + 1]) p += 3;
        }
        return p + 10 * Math.floor(Math.abs(dark * 20 - size * size * 10) / (size * size));
      };
      var best = 0, low = Infinity;
      for (var mk = 0; mk < 8; mk++) {
        flip(mk); format(mk);
        var pen = penalty();
        if (pen < low) { low = pen; best = mk; }
        flip(mk);
      }
      flip(best); format(best);
      return m;
    };
  })();

  /* ---------------------------------------------------------------- the quote card */
  /*
    The card names its own faces rather than copying the page's: an era skin can put Japanese
    fonts first, and they have no 说 们 这, so a Chinese line comes out in two faces. Sans
    throughout: the thin strokes of a Song or Mincho face break up when a card is shown at
    phone width. Only a Latin original keeps a serif.
  */
  var SANS_JA = '"Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic","YuGothic","Meiryo","Noto Sans JP","Noto Sans CJK JP",sans-serif';
  var SANS_SC = '"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC","Source Han Sans SC",sans-serif';
  var SANS = JA ? SANS_JA : SANS_SC; // the card's own words: names, dates, the source
  /*
    How a passage is set, by the language it is in (writingOf): the face, how far a paragraph
    stands in from the margin (two characters in Chinese, one in Japanese and Korean, none between
    words), the weight, and the marks around it - corner brackets among Han characters, since such
    a passage often holds “ ” of its own; “ ” around words. A language not listed here is set as
    `latin` is; give it a line of its own when it needs one.
  */
  var WRITING = {
    hans: { face: SANS_SC, em: 2, weight: "500", marks: ["「", "」"], inner: ["『", "』"] },
    hant: { face: '"PingFang TC","Hiragino Sans CNS","Microsoft JhengHei","Noto Sans TC","Noto Sans CJK TC","Source Han Sans TC",sans-serif', em: 2, weight: "500", marks: ["「", "」"], inner: ["『", "』"] },
    ja: { face: SANS_JA, em: 1, weight: "500", marks: ["「", "」"], inner: ["『", "』"] },
    ko: { face: '"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Noto Sans CJK KR",sans-serif', em: 1, weight: "500", marks: ["“", "”"], worded: true },
    latin: { face: 'Georgia,"Times New Roman",serif', em: 0, weight: "400", marks: ["“", "”"], worded: true }
  };
  var PAGE_WRITING = WRITING[JA ? "ja" : writingOf(null, "", "").script] || WRITING.hans;
  function setting(script) { return WRITING[script] || PAGE_WRITING; }
  var NO_START = /^[、。，．,.;；:：!！?？)）\]］}｝」』】〉》〕”’…‥ー々〻ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ·・%％]/;
  var NO_END = /[（(\[［{｛「『【〈《〔“‘]+$/;
  var logoImg = null;

  function wrap(ctx, text, maxW0, indent) {
    var lines = [];
    String(text).split("\n").forEach(function (para, pi) {
      var toks = para.match(/[A-Za-z0-9À-ɏͰ-ϿЀ-ӿ가-힯][A-Za-z0-9À-ɏͰ-ϿЀ-ӿ가-힯'’\-_.:\/%&?=#~+]*|\s+|[\s\S]/g) || [];
      var line = "", from = lines.length;
      function room() { return maxW0 - (indent && lines.length === from ? indent : 0); }
      toks.forEach(function (tok) {
        if (!line && /^\s+$/.test(tok)) return;
        if (ctx.measureText(line + tok).width <= room()) { line += tok; return; }
        if (NO_START.test(tok) && line) { line += tok; return; } // hang the punctuation in the margin
        if (!line) { // one token wider than the line: break it by characters
          Array.prototype.forEach.call(tok, function (ch) {
            if (line && ctx.measureText(line + ch).width > room()) { lines.push(line); line = ""; }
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

  /*
    The pictures. A card is recognised by its picture before a word of it is read, so each one stands
    with the fact it shows: a speaker's portrait beside the name (the portrait nearest the entry's
    year), the article's cover across the top, or whole beside the article's title, and the passage's
    own pictures where they stand in it. Portraits and covers only from this origin: a picture from
    another host, drawn as it is, would lock the canvas against export. The passage's pictures may
    also come from the gallery (loadOpen).
  */
  var pics = {};
  /*
    Hosts other than this one whose pictures may be drawn. The gallery's bucket answers a request
    that names its origin with Access-Control-Allow-Origin, but the CDN in front of it keeps the
    first answer it saw for an address, for a year: a page showing the picture asks without an
    origin, so the copy the CDN holds has no such header and a second, cross-origin request for
    the same address is refused. The CDN keys its copies by the whole address, so the card asks
    for the picture under an address of its own (?cite=1) that is only ever requested this way.
    Any other host: its pictures are left off the card.
  */
  var OPEN_HOSTS = ["gallery.pokeamice.com"];
  // fetched as data and drawn from a blob, which never locks the canvas
  function loadOpen(u) {
    var ask = u.origin + u.pathname + u.search + (u.search ? "&" : "?") + "cite=1";
    if (!pics[u.href]) pics[u.href] = fetch(ask, { mode: "cors", credentials: "omit" })
      .then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.blob(); })
      .then(function (b) {
        return new Promise(function (res) {
          var im = new Image(), at = URL.createObjectURL(b);
          im.onload = function () { res(im); };
          im.onerror = function () { URL.revokeObjectURL(at); res(null); };
          im.src = at;
        });
      }).catch(function () { return null; });
    return pics[u.href];
  }
  function loadPic(src, open) {
    if (!src) return Promise.resolve(null);
    var u;
    try { u = new URL(src, location.href); } catch (e) { return Promise.resolve(null); }
    if (u.origin !== location.origin) return open && OPEN_HOSTS.indexOf(u.hostname) >= 0 ? loadOpen(u) : Promise.resolve(null);
    if (!pics[u.href]) pics[u.href] = new Promise(function (res) {
      var im = new Image();
      im.onload = function () { im.paWide = ownStrip(im); res(im); };
      im.onerror = function () { res(null); };
      im.src = u.href;
    });
    return pics[u.href];
  }
  // Some portraits were cut from pages that set a red strip beside the photo. The card draws a strip
  // of its own, so the share of the width before theirs is measured and only that much is used.
  function ownStrip(im) {
    if (im.naturalWidth > 600 || Math.abs(im.naturalWidth / im.naturalHeight - 1) > 0.15) return 1;
    var n = 64, cv = document.createElement("canvas"), x, y, px, at = 0;
    cv.width = cv.height = n;
    try { x = cv.getContext("2d"); x.drawImage(im, 0, 0, n, n); px = x.getImageData(0, 0, n, n).data; } catch (e) { return 1; }
    function most(c, test) { for (var k = 0, r = 0; r < n; r++) { var i = (r * n + c) * 4; if (test(px[i], px[i + 1], px[i + 2])) k++; } return k > n * 0.88; }
    for (var c = Math.floor(n * 0.8); c < n && !at; c++) if (most(c, function (r, g, b) { return r > 140 && r - g > 60 && r - b > 60; })) at = c;
    if (!at) return 1;
    for (y = at; y > n * 0.7 && y > at - 8; y--) if (!most(y - 1, function (r, g, b) { return r > 200 && g > 170 && b > 170; }) && y < at - 1) break;
    return (y - 1) / n;
  }
  function faceSrc(name) {
    var f = D.faces || {}, bare = function (n) { return n.replace(/[\s·・]/g, ""); };
    if (f[name]) return f[name];
    for (var k in f) if (bare(nameRole(k).name) === bare(name)) return f[k];
    return "";
  }
  // wide enough for the band across the card, or big enough to stand beside the names
  function coverFit(im) {
    var w = im.naturalWidth, h = im.naturalHeight;
    if (w >= 560 && w / h >= 1.2) return "band";
    return Math.min(w, h) >= 200 ? "plate" : "";
  }
  var coverFound = null;
  function loadCover() {
    if (coverFound) return coverFound;
    var list = D.cover ? [D.cover] : [];
    Array.prototype.forEach.call(document.querySelectorAll(".ed-hero img, .ed-figure img, .gf-director-post__content img, .gf-legacy-post__body img, .original-article__content img"), function (im) {
      var src = im.getAttribute("src") || "";
      if (src && !/\.gif(\?|$)/i.test(src) && list.indexOf(src) < 0) list.push(src);
    });
    list = list.slice(0, 5);
    coverFound = list.reduce(function (p, src) {
      return p.then(function (found) { return found || loadPic(src).then(function (im) { return im && coverFit(im) ? im : null; }); });
    }, Promise.resolve(null));
    return coverFound;
  }
  // the people quoted, and whoever asks when the passage holds the questions too (岩田聪 in 社长问)
  function loadFaces(q) {
    var out = {}, names = quoteWho(q).map(function (p) { return p.name; });
    turns(q).forEach(function (t) { if (t.label && names.indexOf(t.label) < 0) names.push(t.label); });
    return Promise.all(names.slice(0, 12).map(function (n) {
      return loadPic(faceSrc(n)).then(function (im) { if (im) out[n] = im; });
    })).then(function () { return out; });
  }
  // The passage's own pictures: each shot gets its image, or none - a picture that will not load, comes
  // from a host that does not allow it, or is too small to be more than an ornament is simply not on
  // the card. Resolves to how many there are.
  var MAX_SHOTS = 9;
  function loadShots(q) {
    var list = (q.pics || []).slice(0, MAX_SHOTS);
    return Promise.all(list.map(function (s) {
      var late = new Promise(function (res) { setTimeout(function () { res(null); }, 8000); });
      return Promise.race([loadPic(s.src, true), late]).then(function (im) {
        s.im = im && Math.min(im.naturalWidth, im.naturalHeight) >= 96 ? im : null;
      });
    })).then(function () { return list.filter(function (s) { return s.im; }).length; });
  }

  // a paragraph whose last line holds a word or two is set a little narrower, in as many lines
  function wrapEven(ctx, str, w, indent, least) {
    var out = [];
    String(str).split("\n").forEach(function (para, k) {
      var first = wrap(ctx, para, w, indent), best = first;
      for (var f = 0.97; first.length > 1 && f > 0.8; f -= 0.03) {
        if (ctx.measureText(best[best.length - 1]).width >= (least || w * 0.3)) break;
        var next = wrap(ctx, para, w * f, indent);
        if (next.length > first.length) break;
        best = next;
      }
      if (k) out.push(null);
      out = out.concat(best);
    });
    while (out.length && out[out.length - 1] === null) out.pop();
    return out;
  }
  // The passage's punctuation, set as a printer would: an opening mark at the head of a line hangs
  // into the margin, and of two full-width marks side by side the first gives up its empty half.
  var OPEN = "《“‘「『（【〔", SHUT = "》”’」』）】〕，。、", ASIDE = JA ? "" : "；：！？";
  // `before` and `after` are the quotation marks around the passage, in a colour of their own.
  function setLine(ctx, ops, str, x, yy, font, size, color, before, after, markColor) {
    ctx.font = font;
    function full(ch) { return ctx.measureText(ch).width > size * 0.9; }
    if (before) ops.push(["t", before, x - ctx.measureText(before).width, yy, font, markColor, "left"]);
    else if (OPEN.indexOf(str[0]) >= 0 && full(str[0])) x -= size * 0.46;
    var run = "";
    for (var i = 0; i < str.length; i++) {
      run += str[i];
      var nx = str[i + 1];
      if (nx && (SHUT + ASIDE).indexOf(str[i]) >= 0 && (OPEN + SHUT + ASIDE).indexOf(nx) >= 0 && full(str[i])) {
        ops.push(["t", run, x, yy, font, color, "left"]);
        x += ctx.measureText(run).width - size * ("！？".indexOf(str[i]) >= 0 ? 0.34 : 0.46);
        run = "";
      }
    }
    if (run) ops.push(["t", run, x, yy, font, color, "left"]);
    if (after) {
      var last = str[str.length - 1];
      ops.push(["t", after, x + ctx.measureText(run).width - (SHUT.indexOf(last) >= 0 && full(last) ? size * 0.46 : 0), yy, font, markColor, "left"]);
    }
  }

  /*
    Three layers, each quieter than the one above it:
      1. the passage, on the paper: the largest thing on the card, then whoever said it;
      2. where it comes from, on a ground of its own: the article, its cover, the publication;
      3. the site, in one small line. The address and its QR code can be left out: some
         platforms hold back a picture that carries a link.
  */
  function layoutCard(ctx, q, o) { return speak(tongueOf(q), function () { return layCard(ctx, q, o); }); }
  // the card's own words - names, posts, the publication - in a face that has their characters:
  // a Japanese name in a Chinese face comes out in Chinese shapes
  function labelFace(script) { return script === "ja" || script === "hant" || script === "ko" ? setting(script).face : SANS; }
  function layCard(ctx, q, o) {
    var W = 1080, P = 84, ops = [], y = 92, tw = W - P * 2;
    var UI = SAY ? labelFace(q.parts[0].script) : SANS;
    var C = o.dark
      ? { bg: "#14171c", panel: "#1e232a", ink: "#f4f5f7", soft: "#b9bfc8", faint: "#8b929c", rule: "#323944", mark: "#ff8a4c" }
      : { bg: "#fdfcfa", panel: "#f0ede6", ink: "#14171c", soft: "#4b535e", faint: "#676e78", rule: "#dcd7cb", mark: "#e8590c" };
    function text(str, x, yy, font, color, align) { ops.push(["t", str, x, yy, font, color, align || "left"]); }
    function lines(str, font, w, max) { ctx.font = font; return clamp(ctx, wrap(ctx, str, w), max).lines; }
    // lines of one size from yy down; returns where they end
    function put(ls, x, yy, font, size, lh, color) {
      ls.forEach(function (l) {
        if (l === null) { yy += size * 0.55; return; }
        text(l, x, yy + size, font, color);
        yy += size * lh;
      });
      return yy;
    }
    // a picture filling w x h, cut evenly at the sides and mostly at the foot: faces are near the top
    function picture(im, x, yy, w, h) {
      var iw = im.naturalWidth * (im.paWide || 1), ih = im.naturalHeight, k = Math.max(w / iw, h / ih), sw = w / k, sh = h / k;
      ops.push(["pic", im, (iw - sw) / 2, (ih - sh) * 0.25, sw, sh, x, yy, w, h]);
    }
    // a portrait no larger than its file holds: the staff blog's writers have 50px icons
    function faceSize(im, most) { return Math.max(Math.min(72, most), Math.min(most, Math.min(im.naturalWidth, im.naturalHeight))); }
    // a portrait carries the colour of the quotation marks down its right side: these words, this
    // face. A hairline of the ground keeps the strip off the photo, as the magazines printed it.
    function portrait(im, x, yy, f) {
      var big = f > 80;
      picture(im, x, yy, f, f);
      ops.push(["r", x + f + (big ? 4 : 3), yy, big ? 7 : 4, f, C.mark]);
    }
    ops.push(["bg", C.bg, W]);

    var who = quoteWho(q), faces = o.face ? o.faces || {} : {};
    var tt = turns(q, true);
    var several = q.hasBlocks && tt.some(function (t) { return t.label; }); // names and faces stand at the turns

    /* 1. the passage: as large as its length allows */
    // a sans of medium weight: the hairlines of a Song face break up when the card is shown at phone width
    // each turn in the setting of its own language (WRITING): a passage can be the translation, the
    // original, or one after the other
    var sets = q.parts.map(function (p) { return setting(p.script); });
    var SIZES = [[66, 3], [58, 5], [50, 8], [44, 12], [38, 16], [34, 24]], qs, rows, n;
    function fontOf(k, asked) { return (asked ? "400" : sets[k].weight) + " " + qs + "px " + sets[k].face; }
    function marksFor(k, str) { var w = sets[k]; return w.inner && str.indexOf(w.marks[0]) >= 0 ? w.inner : w.marks; }
    // a translation whose face draws … on the baseline has it raised to the middle of the line
    var dotted = {};
    function dots(k) {
      var f = sets[k].face;
      if (q.parts[k].orig || sets[k].worded) return false;
      if (!(f in dotted)) { ctx.font = "500 50px " + f; dotted[f] = ctx.measureText("…").actualBoundingBoxAscent < 14 && ctx.measureText("⋯").actualBoundingBoxAscent > 14; }
      return dotted[f];
    }
    // one paragraph may be narrowed for a fuller last line; several have to share a right edge, so
    // there only a stray character or two is pulled down
    /*
      The passage's own pictures stand where the article has them: whole, never cut, as wide as the
      text allows and no more than half again their own size. Pictures that follow one another share
      a row at one height (up to three; four make two pairs). A caption, if the article gave one,
      goes under its picture in the small grey of the card.
    */
    var cover = o.cover, GUT = 16;
    if (o.shots && cover && (q.pics || []).some(function (s) { return s.im === cover; })) cover = null; // it is in the passage already
    var shown = o.shots ? (q.pics || []).filter(function (s) { return s.im; }).length : 0;
    function picRows(list) {
      var ims = list.filter(function (s) { return s.im; }), per = ims.length === 4 ? 2 : 3, out = [];
      for (var a = 0; a < ims.length; a += set.length) {
        // as many to a row as leaves them worth looking at: wide pictures side by side come out as slivers
        for (var take = Math.min(per, ims.length - a); take > 0; take--) {
          // a card with many pictures keeps each a little lower, or it runs to several screens
          var set = ims.slice(a, a + take), sum = 0, most = take > 1 ? 520 : shown > 2 ? 600 : 720;
          set.forEach(function (s) { sum += s.im.naturalWidth / s.im.naturalHeight; most = Math.min(most, s.im.naturalHeight * 1.5); });
          var h = Math.round(Math.min((tw - GUT * (take - 1)) / sum, most));
          if (take === 1 || h >= 220) break;
        }
        out.push({ h: h, cells: set.map(function (s) { return { s: s, w: Math.round(h * s.im.naturalWidth / s.im.naturalHeight) }; }) });
      }
      var one = ims.filter(function (s) { return s.shared && s.cap; })[0];
      if (one && out.length) out[out.length - 1].cap = one.cap; // one caption for the group
      return out;
    }
    // each turn as what follows what: words, pictures, words. Without pictures, the words as they were.
    var flows = tt.map(function (t) {
      var fl = o.shots && t.flow ? t.flow.map(function (f) { return f.pics ? { pics: picRows(f.pics), lead: f.lead } : f; })
        .filter(function (f) { return f.pics ? f.pics.length : f.text; }) : [];
      return fl.some(function (f) { return f.pics; }) ? fl : [{ text: t.text }];
    });
    var paras = flows.reduce(function (sum, fl) {
      return sum + fl.reduce(function (c, f) { return c + (f.pics ? 0 : f.text.split("\n").length); }, 0);
    }, 0) > 1;
    for (var i = several ? 2 : 0; i < SIZES.length; i++) {
      qs = SIZES[i][0];
      rows = [];
      n = 0;
      tt.forEach(function (t, k) {
        if (k > 0) rows.push(null);
        function shots(f) { f.pics.forEach(function (row) { rows.push({ pic: row }); n += 2; }); }
        var lead = flows[k][0].lead ? flows[k][0] : null;
        if (lead) shots(lead);
        if (t.label) rows.push({ label: t.label, shown: t.shown, lang: t.lang, k: k });
        var asked = q.parts[k].q, m = asked ? null : marksFor(k, t.text), from = rows.length, EM = sets[k].em, mid = dots(k);
        ctx.font = fontOf(k, asked);
        flows[k].forEach(function (f) {
          if (f === lead) return;
          if (f.pics) { shots(f); return; }
          var said = mid ? f.text.replace(/…/g, "⋯") : f.text, ls = wrapEven(ctx, said, tw, qs * EM, paras ? qs * 3.2 : 0);
          var stand = paras || ls.length > 1; // a line on its own has nothing to stand in from
          if (!stand) ls = wrapEven(ctx, said, tw);
          ls.forEach(function (l, at) {
            if (l === null) { rows.push(null); return; }
            rows.push({ line: l, q: asked, m: m, k: k, ind: stand && (!at || ls[at - 1] === null) });
            n++;
          });
        });
        var said = rows.slice(from).filter(function (r) { return r && r.line; });
        if (m && said.length) { said[0].before = m[0]; said[said.length - 1].after = m[1]; }
      });
      if (n <= SIZES[i][1]) break;
    }
    var cut = false, seen = 0, kept = [];
    for (var ri = 0; ri < rows.length; ri++) {
      if (rows[ri] && rows[ri].line && ++seen > 24) { cut = true; break; }
      kept.push(rows[ri]);
    }
    // nothing trails the last words of a passage that was cut short, a picture included
    while (kept.length && (!kept[kept.length - 1] || kept[kept.length - 1].label || (cut && kept[kept.length - 1].pic))) kept.pop();
    if (cut && kept.length) { var end = kept[kept.length - 1]; end.line = sets[end.k].worded ? end.line.replace(/[\s,.;:]*\S*$/, "") + " …" : end.line.replace(/[\s、，。,.]*.{0,2}$/, "") + (dots(end.k) ? "⋯⋯" : "……"); end.after = end.m && end.m[1]; }

    // a landscape cover opens the card, lower over a long passage
    var fit = cover ? coverFit(cover) : "", cw = 0, ch = 0;
    if (fit === "band") {
      var bh = Math.round(Math.min(W * cover.naturalHeight / cover.naturalWidth, n > 10 ? 420 : 540));
      picture(cover, 0, 0, W, bh);
      y = bh + 68;
    } else if (fit === "plate") {
      // any other cover stands whole beside the article's title
      var pk = Math.min(300 / cover.naturalWidth, (several || !who.length ? 240 : 380) / cover.naturalHeight, 1.5);
      cw = Math.round(cover.naturalWidth * pk);
      ch = Math.round(cover.naturalHeight * pk);
    }
    var beside = tw - (cw ? cw + 48 : 0); // the width left of the cover

    // the question it answered
    if (o.q && q.context) {
      var ASKED = "400 28px " + setting(q.context.script).face, cl = q.context.lang || "";
      text((q.context.speaker ? nameIn(q.context.speaker, cl) : words(cl).q).toUpperCase(), P, y + 22, "600 22px " + (cl ? labelFace(q.context.script) : SANS), C.faint);
      y = put(lines(q.context.text, ASKED, tw, 4), P, y + 36, ASKED, 28, 1.55, C.soft) + 36;
    }

    var lh = qs >= 54 ? 1.5 : 1.62, CAPTION = "400 22px " + SANS;
    kept.forEach(function (r, ri) {
      if (r === null) { y += qs * (kept[ri + 1] && kept[ri + 1].label ? 0.8 : 0.3); return; }
      if (r.pic) {
        var prev = kept[ri - 1], next = kept[ri + 1], x = P, under = 0, solo = r.pic.cells.length === 1;
        if (prev && prev.line) y += qs * 0.35; // as far from the words above as from the words below
        r.pic.cells.forEach(function (c) {
          ops.push(["pic", c.s.im, 0, 0, c.s.im.naturalWidth, c.s.im.naturalHeight, x, y, c.w, r.pic.h]);
          ops.push(["edge", x, y, c.w, r.pic.h, C.rule]);
          if (c.s.cap && !c.s.shared) {
            // beside other pictures a caption has its picture's width: one that will not fit there is left out
            ctx.font = CAPTION;
            var cl = clamp(ctx, wrap(ctx, c.s.cap, solo ? Math.max(c.w, Math.min(tw, 520)) : c.w), 2);
            if (solo || !cl.cut) {
              put(cl.lines, x, y + r.pic.h + 10, CAPTION, 22, 32 / 22, C.faint);
              under = Math.max(under, 10 + cl.lines.length * 32);
            }
          }
          x += c.w + GUT;
        });
        if (r.pic.cap) {
          var gl = lines(r.pic.cap, CAPTION, tw, 2);
          put(gl, P, y + r.pic.h + 10, CAPTION, 22, 32 / 22, C.faint);
          under = 10 + gl.length * 32;
        }
        y += r.pic.h + under + (next && next.pic ? GUT : ri < kept.length - 1 ? qs * 0.65 : 0);
        return;
      }
      if (r.label) {
        var f = faces[r.label], s = 64;
        if (f) portrait(f, P, y, s);
        var lf = r.lang ? labelFace(q.parts[r.k].script) : SANS;
        var tx = f ? P + s + 24 : P, ty = f ? y + s / 2 + 10 : y + 24, LABEL = "600 26px " + lf, WAS = "400 22px " + lf;
        text(r.shown, tx, ty, LABEL, f || q.speakers.indexOf(r.label) >= 0 ? C.soft : C.faint);
        ctx.font = LABEL;
        tx += ctx.measureText(r.shown).width + 18;
        var was = roleIn(r.label, r.lang);
        if (was) text(lines(was, WAS, W - P - tx, 1)[0] || "", tx, ty, WAS, C.faint);
        y += f ? s + 12 : 38;
        return;
      }
      setLine(ctx, ops, r.line, P + (r.ind ? qs * sets[r.k].em : 0), y + qs, fontOf(r.k, r.q), qs, r.q ? C.soft : C.ink, r.before, r.after, C.mark);
      y += qs * lh;
    });
    if (!(kept.length && kept[kept.length - 1].pic)) y -= qs * (lh - 1.2);
    if (cut) { text(words().excerpt, W - P, y + 26, "500 22px " + UI, C.faint, "right"); y += 30; }

    // the other wording: the original under a translation, the translation under an original
    if (o.orig && q.original) {
      var rev = q.lang === "original", OTHER = "400 27px " + setting(q.otherScript).face;
      y += 40;
      text(rev ? (q.originalPartial ? T.wholeTrans : T.translation) : (q.originalPartial ? T.wholeTurn : T.original), P, y + 20, "600 20px " + SANS, C.faint);
      y = put(lines(q.original, OTHER, tw, 8), P, y + 34, OTHER, 27, 1.6, C.soft);
    }

    // whoever said it
    var byTop = 0;
    if (!several && who.length) {
      byTop = y += 52;
      var ims = who.map(function (p) { return faces[p.name]; }), fw = 0, fh = 0;
      if (who.length <= 4 && ims.every(Boolean)) {
        var each = who.length === 1 ? 128 : 96;
        ims.forEach(function (im) { var f = faceSize(im, each); portrait(im, P + fw, y, f); fw += f + 14; fh = Math.max(fh, f); });
        fw += 16;
      }
      var one = who.length === 1, NAME = "600 " + (one ? 36 : 30) + "px " + UI, ROLE = "400 24px " + UI;
      var nl = lines(who.map(function (p) { return nameIn(p.name); }).join(words().and), NAME, beside - fw, 3);
      var rl = one && who[0].role ? lines(who[0].role, ROLE, beside - fw, 2) : [];
      var nh = nl.length * (one ? 48 : 42) + (rl.length ? 4 + rl.length * 34 : 0);
      var ny = put(nl, P + fw, y + Math.max(0, (fh - nh) / 2), NAME, one ? 36 : 30, one ? 48 / 36 : 1.4, C.ink);
      if (rl.length) put(rl, P + fw, ny + 4, ROLE, 24, 34 / 24, C.soft);
      y += Math.max(fh, nh);
    }

    /* 2. where it comes from */
    var panel = y + (byTop ? 48 : 64), ground = ["r", 0, panel, W, 0, C.panel];
    ops.push(ground);
    y = panel + 46;
    // an original is quoted under its own title and dated as its language dates: the site's title
    // for it goes to the small line where the original title otherwise stands
    var own = q.lang === "original", back = own && !!origTitle, was = own ? q.parts[0].script : JA ? "ja" : "hans";
    var TITLE = "600 28px " + (back ? setting(writingOf(null, origTitle, D.origLang).script).face : SANS), SRC = "400 23px " + UI, ORIG = "400 21px " + SANS;
    var tl = lines(back ? origTitle : title, TITLE, beside, 4);
    var sl = lines([outletIn(), q.page ? words().page(q.page) : ""].filter(Boolean).join(" · "), SRC, beside, 2);
    var ol = origTitle ? lines(back ? title : origTitle, ORIG, beside, 3) : [];
    var year = String(dp[0] || ""), rest = !dp[1] ? ""
      : was === "ja" ? "年" + dp[1] + "月" + dp[2] + "日" + (D.dateApprox ? "以前" : "")
      : was === "ko" ? "년 " + dp[1] + "월 " + dp[2] + "일" + (D.dateApprox ? " 이전" : "")
      : was === "latin" ? " " + MONTH[dp[1] - 1] + " " + dp[2] + (D.dateApprox ? " or earlier" : "")
      : " 年 " + dp[1] + " 月 " + dp[2] + " 日" + (D.dateApprox ? "以前" : "");
    var sh = 62 + tl.length * 41 + 8 + sl.length * 35 + (ol.length ? 2 + ol.length * 32 : 0);
    var sy = y;
    if (ch) {
      // a tall cover rises beside the name; one that would only just cross the edge stays inside
      var foot = Math.max(sh, ch), top = y;
      if (byTop) {
        foot = Math.max(sh, ch - (y - byTop));
        top = y + foot - ch;
        if (panel - top < 56) { foot = Math.max(sh, ch); top = y; }
      }
      picture(cover, W - P - cw, top, cw, ch);
      ops.push(["edge", W - P - cw, top, cw, ch, C.rule]); // a white page needs its edge on a pale card
      y += foot;
    } else y += sh;
    // the year first and largest: when it was said decides how it reads
    var YEAR = "700 46px " + SANS;
    text(year, P, sy + 38, YEAR, C.ink);
    ctx.font = YEAR;
    text(rest, P + ctx.measureText(year).width + (was === "ja" ? 6 : was === "latin" ? 4 : 0), sy + 38, SRC, C.soft);
    sy = put(tl, P, sy + 62, TITLE, 28, 41 / 28, C.ink) + 8;
    sy = put(sl, P, sy, SRC, 23, 35 / 23, C.soft);
    if (ol.length) put(ol, P, sy + 2, ORIG, 21, 32 / 21, C.faint);

    /* 3. the site */
    y += 36;
    ops.push(["r", P, y, tw, 2, C.rule]);
    y += 32;
    var LOGO = 72, lx = P, row = y, qm = o.qr ? qrMatrix(quoteUrl(q)) : null, qrS = qm ? 116 : 0, rh = Math.max(LOGO, qrS);
    if (logoImg) { ops.push(["img", logoImg, P, row + (rh - LOGO) / 2, LOGO, LOGO]); lx = P + LOGO + 20; }
    var NAMEF = "700 32px " + SANS, BYF = "400 21px " + SANS, under = [];
    if (o.url) {
      var shown;
      try { shown = decodeURI(quoteUrl(q)).replace(/^https?:\/\//, ""); } catch (e) { shown = quoteUrl(q).replace(/^https?:\/\//, ""); }
      under = lines(shown, BYF, W - P - lx - (qm ? qrS + 28 : 0), 2);
    }
    var bh2 = 40 + (under.length ? 4 + under.length * 28 : 0), by = row + Math.max(0, (rh - bh2) / 2);
    ctx.font = NAMEF;
    var nameW = ctx.measureText(D.site).width;
    text(D.site, lx, by + 31, NAMEF, C.ink);
    var wording = wordingOf(q, o.orig); // 中译, or 日文原文
    if (wording) text(wording, lx + nameW + 16, by + 30, BYF, C.faint);
    put(under, lx, by + 44, BYF, 21, 28 / 21, C.faint);
    if (qm) ops.push(["qr", qm, W - P - qrS, row + (rh - qrS) / 2, qrS]);
    y = row + Math.max(rh, bh2);
    y = Math.ceil(y + 44);
    ground[4] = y - panel;
    return { ops: ops, W: W, H: y };
  }

  function drawCard(q, o) {
    var probe = document.createElement("canvas").getContext("2d");
    var L = layoutCard(probe, q, o);
    // Safari on a phone draws nothing on a canvas over 16.7 million pixels
    var scale = Math.min(2, Math.sqrt(16e6 / (L.W * L.H)));
    var cv = document.createElement("canvas");
    cv.width = Math.floor(L.W * scale);
    cv.height = Math.floor(L.H * scale);
    var ctx = cv.getContext("2d");
    ctx.scale(scale, scale);
    ctx.textBaseline = "alphabetic";
    ctx.imageSmoothingQuality = "high";
    L.ops.forEach(function (op) {
      if (op[0] === "bg") { ctx.fillStyle = op[1]; ctx.fillRect(0, 0, L.W, L.H); }
      else if (op[0] === "r") { ctx.fillStyle = op[5]; ctx.fillRect(op[1], op[2], op[3], op[4]); }
      else if (op[0] === "edge") { ctx.strokeStyle = op[5]; ctx.lineWidth = 2; ctx.strokeRect(op[1], op[2], op[3], op[4]); }
      else if (op[0] === "pic") { try { ctx.drawImage(op[1], op[2], op[3], op[4], op[5], op[6], op[7], op[8], op[9]); } catch (e) {} }
      else if (op[0] === "img") { try { ctx.drawImage(op[1], op[2], op[3], op[4], op[5]); } catch (e) {} }
      else if (op[0] === "t") { ctx.font = op[4]; ctx.fillStyle = op[5]; ctx.textAlign = op[6]; ctx.fillText(op[1], op[2], op[3]); }
      else if (op[0] === "qr") {
        // dark on white whatever the card's colours, with a quiet zone: what every scanner reads
        var mx = op[1], n = mx.length, pad = 10, cell = (op[4] - pad * 2) / n;
        ctx.fillStyle = "#fff"; ctx.fillRect(op[2], op[3], op[4], op[4]);
        ctx.fillStyle = "#14171c";
        mx.forEach(function (row, yy) { row.forEach(function (on, xx) { if (on) ctx.fillRect(op[2] + pad + xx * cell, op[3] + pad + yy * cell, cell + 0.02, cell + 0.02); }); });
      }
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
  // Chrome leaves toBlob until the page is idle, up to 3 s after a pause, for about 0.1 s of work:
  // past a short wait, encode it here
  function encode(cv, cb) {
    var done = false;
    function finish(b) { if (!done) { done = true; cb(b); } }
    cv.toBlob(finish, "image/png");
    setTimeout(function () {
      if (done) return;
      try {
        var bin = atob(cv.toDataURL("image/png").split(",")[1]), bytes = new Uint8Array(bin.length);
        for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
        finish(new Blob([bytes], { type: "image/png" }));
      } catch (e) {}
    }, 350);
  }
  function renderCard() {
    if (!dlgQuote) return;
    var seq = ++renderSeq;
    dlg.querySelector(".cite-card__stage").classList.add("is-busy");
    ["q", "orig", "dark", "qr", "url", "cover", "face", "pics"].forEach(function (k) { dlg.querySelector("[data-opt='" + k + "']").setAttribute("aria-pressed", prefs[k] ? "true" : "false"); });
    var ready = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    Promise.all([ready, loadLogo(), loadCover(), loadFaces(dlgQuote), loadShots(dlgQuote)]).then(function (got) {
      if (seq !== renderSeq || !dlgQuote) return;
      dlg.querySelector("[data-opt='cover']").hidden = !got[2];
      dlg.querySelector("[data-opt='face']").hidden = !Object.keys(got[3]).length;
      dlg.querySelector("[data-opt='pics']").hidden = !got[4];
      var opts = { q: prefs.q, orig: prefs.orig, dark: prefs.dark, url: prefs.url, qr: prefs.qr && prefs.short && !!D.short,
        cover: prefs.cover ? got[2] : null, face: prefs.face, faces: got[3], shots: prefs.pics && got[4] > 0 };
      var cv = drawCard(dlgQuote, opts);
      // a picture that locked the canvas after all (its address led to another host): the card without them
      if (opts.shots) {
        try { cv.getContext("2d").getImageData(0, 0, 1, 1); } catch (e) { opts.shots = false; cv = drawCard(dlgQuote, opts); }
      }
      encode(cv, function (blob) {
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
      });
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
      // with the address off the card, the words sent beside it carry none either
      navigator.share({ files: [fileOf(cardBlob)], title: title, text: attribution(dlgQuote) + (prefs.url ? "\n" + quoteUrl(dlgQuote) : "") }).catch(function () {});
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
  function articleUrl() { return link(pin ? pin.hash : ""); }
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
      copyText(speak(viewLang(), function () { return ref(defaultStyle(), articleUrl(), pin ? pin.page : ""); })).then(function () { toast(T.refCopied); tick(); }, failed);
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
      copyText(link(hash)).then(function () {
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

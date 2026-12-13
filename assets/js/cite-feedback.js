/* Universal Article Citation Copy, §N Paragraph Permalink & Context-Aware GitHub Errata */
(function () {
  "use strict";
  if (window.__pokeamiceCiteFeedbackReady) return;
  window.__pokeamiceCiteFeedbackReady = true;

  var ISSUE_BASE = "https://github.com/Asimov2144/pokeamice/issues/new";

  function todayIso() {
    var d = new Date();
    var m = String(d.getMonth() + 1).padStart(2, "0");
    var day = String(d.getDate()).padStart(2, "0");
    return d.getFullYear() + "-" + m + "-" + day;
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () {
        return fallbackCopy(text);
      });
    }
    return Promise.resolve(fallbackCopy(text));
  }

  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (_) {}
    document.body.removeChild(ta);
  }

  function isVisibleElement(el) {
    if (!el) return false;
    if (el.hidden) return false;
    if (typeof window.getComputedStyle === "function") {
      var st = window.getComputedStyle(el);
      if (st && (st.display === "none" || st.visibility === "hidden")) return false;
    }
    return true;
  }

  function setupParagraphAnchors() {
    var existing = Array.prototype.slice.call(document.querySelectorAll('[id^="segment-"]'));

    // For prose/blog layouts that have no pre-existing #segment-N turns, assign stable 1-based #segment-N IDs
    if (!existing.length) {
      var proseContainer =
        document.querySelector('.gf-director-post__content [data-gf-language-panel="zh"]') ||
        document.querySelector(".gf-director-post__content") ||
        document.querySelector(".gf-legacy-post__body") ||
        document.querySelector(".ed-prose") ||
        document.querySelector(".original-article__content") ||
        document.querySelector(".page__content-body");

      if (proseContainer) {
        var idx = 0;
        Array.prototype.slice.call(proseContainer.children).forEach(function (child) {
          if (!child || !child.tagName) return;
          var tag = child.tagName.toUpperCase();
          if (["P", "BLOCKQUOTE", "PRE", "TABLE", "UL", "OL"].indexOf(tag) === -1) return;
          if (child.closest(".cf-panel, .lore, .article-references, .article-link-analysis, .resource-related, .resource-card, nav, aside")) return;
          var txt = (child.textContent || "").trim();
          if (txt.length < 4) return;
          idx += 1;
          child.id = "segment-" + idx;
          child.classList.add("prose-segment-block");
          existing.push(child);
        });

        // If the reader arrived with #segment-N on a prose post, scroll to the newly assigned anchor
        var initMatch = (window.location.hash || "").match(/^#segment-(\d+)$/);
        if (initMatch) {
          var targetProse = document.getElementById("segment-" + initMatch[1]);
          if (targetProse) {
            targetProse.classList.add("is-seg-pinned");
            setTimeout(function () {
              if (targetProse.scrollIntoView) targetProse.scrollIntoView({ behavior: "smooth", block: "center" });
            }, 60);
          }
        }
      }
    }

    existing.forEach(function (block) {
      var m = block.id && block.id.match(/^segment-(\d+)$/);
      if (!m) return;
      var tag = (block.tagName || "").toUpperCase();
      if (tag === "FIGURE" || tag === "IMG") return;
      if (block.querySelector("[data-seg-copy]")) return;

      var num = m[1];
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ed-seg-copy";
      btn.setAttribute("data-seg-copy", num);
      btn.setAttribute("aria-label", "复制第 " + num + " 段链接 (§" + num + ")");
      btn.setAttribute("title", "复制本段链接 (§" + num + ")");
      btn.textContent = "§" + num;

      // Never place inside a continuation .ed-turn__who or hidden .parallel-text__marker
      var host = null;
      if (!block.classList.contains("ed-turn--continuation")) {
        var candidate = block.querySelector(".ed-turn__who, .tf-para__who, .parallel-speaker__badge, .sc-turn__who, .sc-text__label");
        if (candidate && isVisibleElement(candidate)) {
          host = candidate;
        }
      }

      if (host) {
        host.appendChild(btn);
      } else {
        btn.classList.add("ed-seg-copy--corner");
        block.classList.add("has-corner-seg-copy");
        block.insertBefore(btn, block.firstChild);
      }
    });

    document.addEventListener("click", function (event) {
      var segBtn = event.target && event.target.closest ? event.target.closest("[data-seg-copy]") : null;
      if (!segBtn) return;
      event.preventDefault();
      event.stopPropagation();

      var num = segBtn.getAttribute("data-seg-copy");
      var hash = "#segment-" + num;
      var fullUrl = window.location.origin + window.location.pathname + hash;

      Array.prototype.slice.call(document.querySelectorAll(".is-seg-pinned")).forEach(function (el) {
        el.classList.remove("is-seg-pinned");
      });
      var block = document.getElementById("segment-" + num);
      if (block) block.classList.add("is-seg-pinned");

      try { window.history.replaceState(null, "", hash); } catch (_) {}
      window.dispatchEvent(new CustomEvent("pokeamice:context-change", {
        detail: { hash: hash, label: "§" + num, pinCitation: true }
      }));

      copyText(fullUrl).then(function () {
        segBtn.textContent = "已复制 §" + num;
        segBtn.classList.add("is-copied");
        setTimeout(function () {
          segBtn.textContent = "§" + num;
          segBtn.classList.remove("is-copied");
        }, 1600);
      });
    });
  }

  function initCitationAndErrata() {
    var panel = document.querySelector("[data-cf-root]");
    if (!panel) return;

    var meta = {
      id: panel.getAttribute("data-cf-id") || "",
      bibkey: panel.getAttribute("data-cf-bibkey") || "pokeamice_entry",
      title: panel.getAttribute("data-cf-title") || document.title,
      outlet: panel.getAttribute("data-cf-outlet") || "原始文献",
      ym: panel.getAttribute("data-cf-ym") || "",
      ymIso: panel.getAttribute("data-cf-ym-iso") || "",
      ymd: panel.getAttribute("data-cf-ymd") || "",
      year: panel.getAttribute("data-cf-year") || "",
      baseUrl: panel.getAttribute("data-cf-url") || (window.location.origin + window.location.pathname),
      origUrl: panel.getAttribute("data-cf-orig-url") || "",
      proof: panel.getAttribute("data-cf-proof") || "",
      isOriginalZh: panel.getAttribute("data-cf-original-zh") === "true"
    };

    // pinnedHash/pinnedLabel apply to BOTH Citation and Errata (set on URL hash arrival or explicit §N / page click)
    // hoverErrataHash/hoverErrataLabel/selectedSnippet enrich Errata without polluting whole-article citations
    var pinnedHash = "";
    var pinnedLabel = "";
    var errataHash = "";
    var errataLabel = "";
    var selectedSnippet = "";

    function detectHashContext() {
      var h = window.location.hash || "";
      var seg = h.match(/^#segment-(\d+)$/);
      if (seg) {
        pinnedHash = h;
        pinnedLabel = "§" + seg[1];
        errataHash = pinnedHash;
        errataLabel = pinnedLabel;
        return;
      }
      var sp = h.match(/^#scan-page-(\d+)$/) || h.match(/^#page=(\d+)$/);
      if (sp) {
        pinnedHash = "#scan-page-" + sp[1];
        pinnedLabel = "扫描第 " + sp[1] + " 页";
        errataHash = pinnedHash;
        errataLabel = pinnedLabel;
      }
    }

    function citeUrl() {
      return meta.baseUrl + (pinnedHash || "");
    }

    function issueTargetUrl() {
      return meta.baseUrl + (errataHash || pinnedHash || "");
    }

    function issueContextLabel() {
      return errataLabel || pinnedLabel || "";
    }

    function buildErrataBody() {
      var loc = issueContextLabel();
      var lines = [
        "### 档案信息",
        "- **篇名**：" + meta.title,
        "- **档案标识**：`" + (meta.id || "未标注") + "`",
        "- **本站页面**：" + issueTargetUrl(),
        "- **原始出处**：" + meta.outlet + (meta.ymd ? " (" + meta.ymd + ")" : "") + (meta.origUrl ? " · " + meta.origUrl : ""),
        "- **当前校对状态**：" + (meta.proof || (meta.isOriginalZh ? "站主原创" : "未标注")),
        "- **定位段落 / 页码**：" + (loc || "（请填写段落号 §N 或扫描页码）"),
        "",
        "### 指正类型",
        "- [ ] 译文措辞 / 专有名词译名指正",
        "- [ ] 原文转写 / 扫描 OCR 错漏",
        "- [ ] 元数据（受访人物、关联作品、日期、来源链接）更正",
        "",
        "### 具体说明",
        "**涉及原句**：" + (selectedSnippet ? ("\n> " + selectedSnippet) : ""),
        "",
        "**修改建议与参考依据**：",
        ""
      ];
      return lines.join("\n");
    }

    function formatCitation(kind) {
      if (kind === "errata") {
        return buildErrataBody();
      }
      var accessed = todayIso();
      var url = citeUrl();
      var locSuffix = pinnedLabel ? "（" + pinnedLabel + "）" : "";
      var draftNote = meta.proof === "初译待校" ? "（注：当前为初译待校稿，引用前请核对原文。）" : "";
      var creditPhrase = meta.isOriginalZh ? "Poke Amice Docs" : "Poke Amice Docs 中译";
      var originPhrase = meta.isOriginalZh
        ? (meta.outlet + (meta.ym ? "（" + meta.ym + "）" : ""))
        : ("原载" + meta.outlet + (meta.ym ? "（" + meta.ym + "）" : ""));

      if (kind === "md") {
        return "[" + meta.title + locSuffix + "](" + url + ")（" +
          (meta.isOriginalZh ? meta.outlet : ("原载 " + meta.outlet)) +
          (meta.ymIso ? "，" + meta.ymIso : "") + "，" + creditPhrase + "，访问于 " + accessed + "）" +
          (meta.proof === "初译待校" ? " *(初译待校)*" : "");
      }
      if (kind === "bib") {
        var noteParts = ["Accessed: " + accessed];
        if (pinnedLabel) noteParts.push("Section: " + pinnedLabel);
        if (meta.proof) noteParts.push("Status: " + meta.proof);
        var howPub = meta.isOriginalZh
          ? (meta.outlet + (meta.ymIso ? " (" + meta.ymIso + ")" : "") + "，Poke Amice Docs")
          : ("原载 " + meta.outlet + (meta.ymIso ? " (" + meta.ymIso + ")" : "") + "，Poke Amice Docs 中译");
        return "@misc{" + meta.bibkey + ",\n" +
          "  title = {" + meta.title + "},\n" +
          "  howpublished = {" + howPub + "},\n" +
          (meta.year ? "  year = {" + meta.year + "},\n" : "") +
          "  url = {" + url + "},\n" +
          "  note = {" + noteParts.join("; ") + "}\n" +
          "}";
      }
      return "〈" + meta.title + "〉" + locSuffix + "，" + originPhrase +
        "，" + creditPhrase + "，" + url + "，访问日期 " + accessed + "。" + draftNote;
    }

    function buildIssueUrl() {
      var loc = issueContextLabel();
      var issueTitle = "[勘误] " + meta.title + (loc ? " (" + loc + ")" : "") +
        (meta.id ? " [" + meta.id + "]" : "");
      return ISSUE_BASE + "?title=" + encodeURIComponent(issueTitle) + "&body=" + encodeURIComponent(buildErrataBody());
    }

    var previewEl = panel.querySelector("[data-cf-preview]");
    var ctxWrapEl = panel.querySelector("[data-cf-ctx-wrap]");
    var ctxEl = panel.querySelector("[data-cf-active-ctx]");
    var resetCtxBtn = panel.querySelector("[data-cf-reset-ctx]");
    var statusEl = panel.querySelector("[data-cf-status]");
    var toastEl = panel.querySelector("[data-cf-toast]");
    var detailsEl = panel.querySelector("[data-cf-details]");
    var quickLabelEl = panel.querySelector("[data-cf-quick-label]");

    function syncUi() {
      if (previewEl) previewEl.textContent = formatCitation("zh");
      if (ctxWrapEl && ctxEl) {
        ctxWrapEl.hidden = !pinnedLabel;
        ctxEl.textContent = pinnedLabel ? ("当前引用锚点：" + pinnedLabel) : "";
      }
      if (quickLabelEl) {
        quickLabelEl.textContent = pinnedLabel ? ("复制标准引用（" + pinnedLabel + "）") : "复制标准引用";
      }
      var issueHref = buildIssueUrl();
      Array.prototype.slice.call(document.querySelectorAll("[data-errata-link]")).forEach(function (a) {
        a.setAttribute("href", issueHref);
      });
      var loc = issueContextLabel();
      var errLabel = panel.querySelector("[data-errata-label]");
      if (errLabel) {
        errLabel.textContent = loc ? ("一键报错 / 指正（" + loc + "）↗") : "一键报错 / 译文指正 ↗";
      }
    }

    detectHashContext();
    syncUi();

    window.addEventListener("hashchange", function () {
      detectHashContext();
      syncUi();
    });

    window.addEventListener("pokeamice:context-change", function (e) {
      if (e && e.detail) {
        errataHash = e.detail.hash || "";
        errataLabel = e.detail.label || "";
        if (e.detail.pinCitation !== false) {
          pinnedHash = errataHash;
          pinnedLabel = errataLabel;
        }
        syncUi();
      }
    });

    if (resetCtxBtn) {
      resetCtxBtn.addEventListener("click", function () {
        pinnedHash = "";
        pinnedLabel = "";
        Array.prototype.slice.call(document.querySelectorAll(".is-seg-pinned")).forEach(function (el) {
          el.classList.remove("is-seg-pinned");
        });
        try { window.history.replaceState(null, "", window.location.pathname + window.location.search); } catch (_) {}
        syncUi();
      });
    }

    // Track paragraph interaction & text selection inside the article so One-Click Errata pre-fills exact §N and quote
    function captureReaderSelection(targetNode) {
      var segEl = targetNode && targetNode.closest ? targetNode.closest('[id^="segment-"]') : null;
      if (segEl) {
        var m = segEl.id.match(/^segment-(\d+)$/);
        if (m) {
          errataHash = "#segment-" + m[1];
          errataLabel = "§" + m[1];
          if ( segEl.getAttribute("data-scan-page-index") !== null ) {
            var pIdx = Number(segEl.getAttribute("data-scan-page-index"));
            if (!isNaN(pIdx)) errataLabel = "§" + m[1] + " / 扫描第 " + (pIdx + 1) + " 页";
          }
        }
      }
      if (typeof window.getSelection === "function") {
        var sel = window.getSelection();
        if (sel && !sel.isCollapsed && sel.anchorNode) {
          var anchorEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;
          var inSeg = anchorEl && anchorEl.closest ? anchorEl.closest('[id^="segment-"]') : null;
          if (inSeg) {
            var sm = inSeg.id.match(/^segment-(\d+)$/);
            if (sm) {
              errataHash = "#segment-" + sm[1];
              errataLabel = "§" + sm[1];
            }
            var rawSel = sel.toString().replace(/\s+/g, " ").trim();
            if (rawSel.length >= 2) {
              selectedSnippet = rawSel.length > 220 ? (rawSel.slice(0, 220) + "…") : rawSel;
            }
          }
        }
      }
      syncUi();
    }

    document.addEventListener("mouseup", function (e) {
      if (e.target && e.target.closest && e.target.closest(".cf-panel, .cf-inline-actions")) return;
      captureReaderSelection(e.target);
    });
    document.addEventListener("keyup", function (e) {
      captureReaderSelection(e.target);
    });

    // One-click standard citation copy buttons (both header inline and footer primary button)
    Array.prototype.slice.call(document.querySelectorAll("[data-cf-quick-copy]")).forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.preventDefault();
        var kind = btn.getAttribute("data-cf-quick-copy") || "zh";
        var text = formatCitation(kind);
        var origText = btn.textContent;
        var labelNode = btn.querySelector("[data-cf-quick-label]");
        var origInner = labelNode ? labelNode.textContent : origText;

        copyText(text).then(function () {
          btn.classList.add("is-copied");
          if (labelNode) {
            labelNode.textContent = "已复制标准引用 ✓";
          } else {
            btn.textContent = "已复制引用 ✓";
          }
          if (toastEl) toastEl.textContent = "已复制标准引用格式";
          setTimeout(function () {
            btn.classList.remove("is-copied");
            if (labelNode) {
              syncUi();
            } else {
              btn.textContent = origInner;
            }
            if (toastEl) toastEl.textContent = "";
          }, 2000);
        });
      });
    });

    Array.prototype.slice.call(document.querySelectorAll("[data-open-cite-panel]")).forEach(function (trigger) {
      trigger.addEventListener("click", function (e) {
        if (!detailsEl) return;
        e.preventDefault();
        detailsEl.setAttribute("open", "");
        panel.scrollIntoView({ behavior: "smooth", block: "center" });
        var firstBtn = detailsEl.querySelector("[data-cf-copy]");
        if (firstBtn) setTimeout(function () { firstBtn.focus({ preventScroll: true }); }, 260);
      });
    });

    Array.prototype.slice.call(panel.querySelectorAll("[data-cf-copy]")).forEach(function (btn) {
      btn.addEventListener("click", function () {
        var kind = btn.getAttribute("data-cf-copy") || "zh";
        var text = formatCitation(kind);
        var labelMap = { zh: "中文标准引用", md: "Markdown 引用", bib: "BibTeX", errata: "勘误反馈模板" };
        copyText(text).then(function () {
          if (statusEl) statusEl.textContent = "已复制" + (labelMap[kind] || "内容") + " ✓";
          btn.classList.add("is-copied");
          setTimeout(function () {
            btn.classList.remove("is-copied");
            if (statusEl) statusEl.textContent = "";
          }, 2200);
        });
      });
    });
  }

  function boot() {
    setupParagraphAnchors();
    initCitationAndErrata();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();

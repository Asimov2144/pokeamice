/* Timestamped Audio/Video Media Bar & Interactive Transcript Seeking */
(function () {
  var playerBox = document.querySelector("[data-media-player]");
  if (!playerBox) return;

  var provider = playerBox.getAttribute("data-media-provider") || "external";
  var baseUrl = playerBox.getAttribute("data-media-url") || "";
  var bvid = playerBox.getAttribute("data-media-bvid") || "";
  var html5Media = playerBox.querySelector("[data-media-html5]");
  var ytFrame = playerBox.querySelector("[data-media-youtube]");
  var biliFrame = playerBox.querySelector("[data-media-bilibili]");
  var stage = playerBox.querySelector("[data-media-stage]");
  var collapseBtn = playerBox.querySelector("[data-media-collapse]");
  var extLink = playerBox.querySelector("[data-media-ext-link]");

  function parseSeconds(raw) {
    if (raw == null) return null;
    var s = String(raw).trim().replace(/^#?t=/i, "");
    if (!s) return null;
    if (/^\d+(\.\d+)?s?$/i.test(s)) {
      return Math.max(0, Math.floor(parseFloat(s)));
    }
    var parts = s.split(":").map(function (p) { return parseInt(p, 10); });
    if (parts.some(function (n) { return isNaN(n); })) return null;
    if (parts.length === 2) return parts[0] * 60 + parts[1];
    if (parts.length === 3) return parts[0] * 3600 + parts[1] * 60 + parts[2];
    return null;
  }

  function formatTimestamp(sec) {
    var total = Math.max(0, Math.floor(sec || 0));
    var h = Math.floor(total / 3600);
    var m = Math.floor((total % 3600) / 60);
    var s = total % 60;
    var mm = (m < 10 ? "0" : "") + m;
    var ss = (s < 10 ? "0" : "") + s;
    return h > 0 ? (h + ":" + mm + ":" + ss) : (mm + ":" + ss);
  }

  function buildExternalDeepLink(url, sec) {
    if (!url || sec == null) return url;
    try {
      var u = new URL(url, window.location.origin);
      u.searchParams.set("t", String(sec));
      return u.toString();
    } catch (_) {
      return url;
    }
  }

  // Index all timestamped turns and chapter pills
  var turnNodes = Array.prototype.slice.call(document.querySelectorAll(".ed-turn[data-timestamp]")).map(function (el) {
    return {
      el: el,
      id: el.id,
      sec: parseSeconds(el.getAttribute("data-timestamp"))
    };
  }).filter(function (x) { return x.sec !== null; });
  turnNodes.sort(function (a, b) { return a.sec - b.sec; });

  var chapterBtns = Array.prototype.slice.call(playerBox.querySelectorAll(".ed-media__chapter[data-media-seek]")).map(function (btn) {
    return {
      btn: btn,
      sec: parseSeconds(btn.getAttribute("data-media-seek")),
      segId: btn.getAttribute("data-target-segment") || ""
    };
  }).filter(function (x) { return x.sec !== null; });

  function highlightAtSeconds(sec, explicitSegId) {
    var activeTurn = null;
    if (explicitSegId) {
      activeTurn = document.getElementById(explicitSegId);
    }
    if (!activeTurn && turnNodes.length) {
      for (var i = 0; i < turnNodes.length; i++) {
        if (turnNodes[i].sec <= sec + 1) activeTurn = turnNodes[i].el;
        else break;
      }
      if (!activeTurn) activeTurn = turnNodes[0].el;
    }

    document.querySelectorAll(".ed-turn.is-media-active").forEach(function (el) {
      if (el !== activeTurn) el.classList.remove("is-media-active");
    });
    if (activeTurn) activeTurn.classList.add("is-media-active");

    var activeChap = null;
    for (var j = 0; j < chapterBtns.length; j++) {
      if (chapterBtns[j].sec <= sec + 1) activeChap = chapterBtns[j].btn;
    }
    chapterBtns.forEach(function (c) {
      c.btn.classList.toggle("is-active", c.btn === activeChap);
    });

    if (extLink && baseUrl) {
      extLink.href = buildExternalDeepLink(baseUrl, sec);
    }
    return activeTurn;
  }

  function seekPlayer(sec, opts) {
    var options = opts || {};
    if (sec == null) return;

    // Expand collapsed stage when user actively seeks a video
    if (stage && stage.hidden && options.userInitiated) {
      stage.hidden = false;
      if (collapseBtn) {
        collapseBtn.setAttribute("aria-expanded", "true");
        collapseBtn.textContent = "收起画面";
      }
    }

    if (html5Media) {
      try {
        html5Media.currentTime = sec;
        if (options.autoplay !== false) {
          var p = html5Media.play();
          if (p && typeof p.catch === "function") p.catch(function () {});
        }
      } catch (_) {}
    } else if (ytFrame && ytFrame.contentWindow) {
      try {
        ytFrame.contentWindow.postMessage(JSON.stringify({
          event: "command",
          func: "seekTo",
          args: [sec, true]
        }), "https://www.youtube-nocookie.com");
        if (options.autoplay !== false) {
          ytFrame.contentWindow.postMessage(JSON.stringify({
            event: "command",
            func: "playVideo",
            args: []
          }), "https://www.youtube-nocookie.com");
        }
      } catch (_) {}
    } else if (biliFrame && bvid && options.userInitiated) {
      biliFrame.src = "https://player.bilibili.com/player.html?bvid=" + encodeURIComponent(bvid) + "&t=" + sec + "&autoplay=1";
    }

    var turn = highlightAtSeconds(sec, options.segmentId);
    if (options.scrollToTurn && turn) {
      turn.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });
    }
    if (options.updateHash) {
      try {
        history.replaceState(null, "", "#t=" + formatTimestamp(sec));
      } catch (_) {}
    }
  }

  if (collapseBtn && stage) {
    collapseBtn.addEventListener("click", function () {
      var nextHidden = !stage.hidden;
      stage.hidden = nextHidden;
      collapseBtn.setAttribute("aria-expanded", nextHidden ? "false" : "true");
      collapseBtn.textContent = nextHidden ? "展开画面" : "收起画面";
    });
  }

  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest("[data-media-seek]");
    if (!btn) return;
    ev.preventDefault();
    var sec = parseSeconds(btn.getAttribute("data-media-seek"));
    if (sec === null) return;
    var fromRail = !!btn.closest(".ed-media__chapters");
    var segId = btn.getAttribute("data-target-segment") || btn.getAttribute("data-segment-id") || "";
    seekPlayer(sec, {
      userInitiated: true,
      autoplay: true,
      scrollToTurn: fromRail,
      segmentId: segId,
      updateHash: true
    });
  });

  if (html5Media) {
    html5Media.addEventListener("timeupdate", function () {
      highlightAtSeconds(html5Media.currentTime || 0, "");
    });
  }

  // Deep-link boot: support #t=04:12, #t=252, or ?t=252
  (function initFromUrl() {
    var hash = window.location.hash || "";
    var sec = null;
    if (/^#t=/i.test(hash)) {
      sec = parseSeconds(hash.slice(3));
    } else {
      try {
        var q = new URLSearchParams(window.location.search).get("t");
        if (q) sec = parseSeconds(q);
      } catch (_) {}
    }
    if (sec !== null) {
      seekPlayer(sec, {
        userInitiated: false,
        autoplay: false,
        scrollToTurn: true,
        updateHash: false
      });
    }
  })();
})();

/* Development Atlas 区块的切换 + 内置三语（zh / en / ja）界面文本同步：
   93 份预渲染的 _includes/atlas/<game>.html 保持轻量无冗余，切换 EN / JA 时
   由脚本按字典就地替换标题、标签、按钮、状态条、关系说明与作品链接，切回 zh 恢复原样。 */
(function () {
  "use strict";
  document.querySelectorAll(".atlas__card").forEach(function (card) {
    card.querySelectorAll(".atlas__toggle button").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var set = btn.getAttribute("data-set"), val = btn.getAttribute("data-value");
        card.setAttribute("data-" + set, val);
        card.querySelectorAll('.atlas__toggle button[data-set="' + set + '"]').forEach(function (b) {
          var on = b === btn;
          b.classList.toggle("is-on", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        });
        card.querySelectorAll(".atlas__list").forEach(function (list) {
          var show = true;
          ["scope", "view"].forEach(function (k) {
            var want = card.getAttribute("data-" + k), has = list.getAttribute("data-" + k);
            if (want && has && want !== has) show = false;
          });
          list.hidden = !show;
        });
      });
    });
  });

  var atlas = document.querySelector(".atlas");
  if (!atlas) return;

  var DICT = {
    "团队画像": { en: "Development Atlas", ja: "チームプロフィール" },
    "团队规模": { en: "Team Snapshot", ja: "チーム規模" },
    "来源与去向": { en: "Staff Origins & Next Credits", ja: "経歴・次の参加作" },
    "参与者的时代": { en: "Experience Cohorts", ja: "参加世代コーホート" },
    "相关作品": { en: "Related Works", ja: "関連作品" },
    "文字版组织结构": { en: "Text Team Anatomy", ja: "テキスト版組織構造" },
    "署名": { en: "Credits", ja: "クレジット" },
    "人": { en: "People", ja: "人数" },
    "参与": { en: "Dev Team", ja: "開発参加" },
    "Lead 以上": { en: "Leads+", ja: "リード以上" },
    "Director 级": { en: "Directors", ja: "ディレクター級" },
    "团队": { en: "Teams", ja: "チーム数" },
    "参与者的主职类别": { en: "Primary discipline", ja: "参加者の主職種" },
    "领域（职名 / 组名里带的开发领域）": { en: "Development domains (from role / team names)", ja: "開発領域（役職・チーム名より）" },
    "参与者上一次署名的作品": { en: "Previous core credit", ja: "直前の本編クレジット" },
    "参与者此前署名过的作品（一人可计入多作）": { en: "Any prior core credit (multi-counted)", ja: "過去の全本編クレジット（重複計上）" },
    "参与者上一次署名的作品，含外传与其他公司的作品": { en: "Previous credit (including spin-offs)", ja: "直前のクレジット（外伝含む）" },
    "参与者此前署名过的作品（一人可计入多作），含外传与其他公司的作品": { en: "Any prior credit (including spin-offs)", ja: "過去の全クレジット（外伝含む）" },
    "参与者下一次核心作署名": { en: "Next core game credit", ja: "次の本編クレジット" },
    "核心作": { en: "Core", ja: "本編" },
    "含外传": { en: "Incl. spin-offs", ja: "外伝含む" },
    "最近一次": { en: "Most recent", ja: "直前作" },
    "任一前作": { en: "Any prior", ja: "過去全作" },
    "首次署名": { en: "First credit", ja: "初クレジット" },
    "本作首次": { en: "Debut on this title", ja: "本作が初参加" },
    "未见后续收录署名": { en: "No later archived credit", ja: "以降の収録クレジットなし" },
    "其他作品": { en: "Other games", ja: "その他の作品" },
    "其他领域": { en: "Other domains", ja: "その他の領域" },
    "未归类": { en: "Unclassified", ja: "未分類" },
    "总监/制作人": { en: "Direction / Prod.", ja: "ディレクター/制作" },
    "企划": { en: "Planning", ja: "企画" },
    "程序": { en: "Programming", ja: "プログラム" },
    "美术": { en: "Art", ja: "アート" },
    "音乐": { en: "Sound", ja: "サウンド" },
    "管理/协调": { en: "Management", ja: "管理/進行" },
    "调试": { en: "Debug", ja: "デバッグ" },
    "本地化/海外QA": { en: "Loc / QA", ja: "ローカライズ/QA" },
    "特别感谢": { en: "Special Thanks", ja: "スペシャルサンクス" },
    "其他": { en: "Other", ja: "その他" },
    "宝可梦资产": { en: "Pokémon Asset", ja: "ポケモンアセット" },
    "通信 / 网络": { en: "Network", ja: "通信・ネットワーク" },
    "地图 / 场景": { en: "Map & Field", ja: "マップ・フィールド" },
    "角色": { en: "Character", ja: "キャラクター" },
    "建模": { en: "Modeling", ja: "モデリング" },
    "管理 / 协调": { en: "Management", ja: "管理・進行" },
    "对战": { en: "Battle", ja: "バトル" },
    "测试 / QA": { en: "QA", ja: "QA・テスト" },
    "剧本 / 文本": { en: "Scenario & Text", ja: "シナリオ・テキスト" },
    "界面": { en: "UI", ja: "UI" },
    "动作": { en: "Motion", ja: "モーション" },
    "影像 / 演出": { en: "Movie", ja: "ムービー・演出" },
    "特效": { en: "VFX", ja: "エフェクト" },
    "事件": { en: "Event", ja: "イベント" },
    "概念 / 插画": { en: "Concept & Art", ja: "コンセプト・アート" },
    "音乐音效": { en: "Sound", ja: "サウンド" },
    "本地化": { en: "Localization", ja: "ローカライズ" },
    "宣传": { en: "Marketing & PR", ja: "宣伝・広報" },
    "工具 / 管线": { en: "Tools & Pipeline", ja: "ツール・パイプライン" },
    "图形技术": { en: "Graphics Tech", ja: "グラフィックス技術" },
    "官方事实": { en: "Official fact", ja: "公式事実" },
    "有档案": { en: "Documented", ja: "資料あり" },
    "名单可见": { en: "Visible in credits", ja: "クレジット確認" },
    "待证": { en: "Candidate", ja: "要検証" },
    "开发本体": { en: "Core Development", ja: "開発本体" },
    "外部协力": { en: "External Partners", ja: "外部協力" },
    "测试 / 调试": { en: "QA & Debug", ja: "QA・デバッグ" },
    "制作 / 协调": { en: "Production", ja: "制作・進行" },
    "宣传美术": { en: "Marketing Art", ja: "宣伝アート" },
    "日文对齐 ✓": { en: "JA aligned ✓", ja: "日本語照合 ✓" },
    "日文对齐 无": { en: "No JA roll", ja: "日本語未照合" },
    "结构 flat": { en: "Flat roll", ja: "構造 flat" },
    "结构 nested": { en: "Nested roll", ja: "構造 nested" },
    "组织归属 无": { en: "Org: none", ja: "所属表記なし" },
    "组织归属 有": { en: "Org: listed", ja: "所属表記あり" },
    "名单当结构证据读：这些是 credits 直接显示的现象，不是正式组织架构；没出现 ≠ 没参与，没有后续署名 ≠ 离职。": {
      en: "Reading credits as structural evidence: these patterns reflect the staff roll rather than an official org chart; absence does not prove non-involvement, and no later credit does not imply departure.",
      ja: "クレジットを構造データとして読み解いたものです。公式組織図ではなく、未記載＝不参加や以降の記載なし＝退職を意味しません。"
    },
    "关系是人工维护的（不按发售日推）；「共同参与」按作品家族算，DLC 归母作。": {
      en: "Relationships are curated manually rather than inferred from release dates; shared counts group DLC with its parent title.",
      ja: "関連付けは手動整理です（発売日順の自動推定ではありません）。共通参加数はDLCを本編に含めて集計しています。"
    },
    "这部作品的名单在来源里是平铺的（没有 Section / Team 层级，日文页也没有），这里按类别 → 领域归组显示区块，不假装有组织树。": {
      en: "This credits roll is flat in the source (no Section / Team hierarchy); blocks are grouped by discipline and domain without inventing an org tree.",
      ja: "本作のクレジットは原典で階層構造（Section / Team）を持たないため、職種→領域別に整理して表示しています。"
    },
    "Team Anatomy · 展开看全部区块与成员": {
      en: "Expand all sections & staff",
      ja: "Team Anatomy · 全セクションとメンバーを展開"
    }
  };
  var H4_DICT = {
    "← 前作": { en: "← Preceding", ja: "← 前作" },
    "→ 后作": { en: "→ Following", ja: "→ 次作" },
    "⇄ 并行企划": { en: "⇄ Parallel", ja: "⇄ 並行プロジェクト" },
    "↺ 原作": { en: "↺ Original", ja: "↺ 原作" },
    "↺ 复刻": { en: "↺ Remake", ja: "↺ リメイク" },
    "→ 谱系": { en: "→ Lineage", ja: "→ 系譜" }
  };
  var CTL_TEXT = {
    "范围": { en: "Scope ", ja: "範囲 " },
    "视图": { en: " View ", ja: " 表示 " },
    "首次署名范围": { en: "Debut scope ", ja: "初参加範囲 " },
    "数据": { en: "Data ", ja: "データ " }
  };

  var tracked = [];
  function track(sel) {
    atlas.querySelectorAll(sel).forEach(function (el) {
      var orig = el.textContent.trim();
      if (DICT[orig]) tracked.push({ el: el, orig: orig });
    });
  }
  track(".atlas__intro, .atlas__sub, .atlas__nums dt, .atlas__toggle button, .atlas__bar-label i, .atlas__bar-label b, .atlas__bar-label span, .atlas__bar-label, .atlas__chip, .atlas__flag, .atlas__note, .atlas__anatomy summary h3 small, .atlas__node > summary .atlas__name i, .atlas__leaf > summary > i, .atlas__leaf > summary > em");

  // Dynamic pattern flags & notes
  var dynNodes = [];
  atlas.querySelectorAll(".atlas__flag, .atlas__note, .atlas__rel-facts, .atlas__node > summary > small").forEach(function (el) {
    var orig = el.textContent.trim();
    if (DICT[orig]) return;
    if (/^lead 标记 \d+$/.test(orig) || /身份合并置信度低|分段见|共同参与|^\d+ 块$/.test(orig)) {
      dynNodes.push({ el: el, origHtml: el.innerHTML, origText: orig });
    }
  });

  // Inline label text nodes inside .atlas__ctl and .atlas__level
  var inlineTextNodes = [];
  atlas.querySelectorAll(".atlas__ctl, .atlas__level").forEach(function (el) {
    Array.prototype.forEach.call(el.childNodes, function (n) {
      if (n.nodeType === 3) {
        var trimmed = n.nodeValue.trim();
        if (CTL_TEXT[trimmed]) inlineTextNodes.push({ node: n, orig: n.nodeValue, key: trimmed });
      }
    });
  });

  var headNodes = [];
  atlas.querySelectorAll(".atlas__head h2, .atlas__card h3").forEach(function (h) {
    var n = h.firstChild;
    if (n && n.nodeType === 3) {
      var orig = n.nodeValue.trim();
      if (DICT[orig]) headNodes.push({ node: n, orig: orig });
    }
  });
  var h4Nodes = [];
  atlas.querySelectorAll(".atlas__related h4").forEach(function (h4) {
    var orig = h4.textContent.replace(/\s+/g, " ").trim();
    if (H4_DICT[orig]) h4Nodes.push({ el: h4, origHtml: h4.innerHTML, orig: orig });
  });
  var gameLinks = [];
  atlas.querySelectorAll('a[href^="/credits/"]').forEach(function (a) {
    var m = a.getAttribute("href").match(/^\/credits\/([^\/#?]+)\//);
    if (m && window.__paCreditsTitles && window.__paCreditsTitles[m[1]]) {
      gameLinks.push({ el: a, slug: m[1], orig: a.textContent });
    }
  });

  // Staff roll person links ("增田顺一 · Junichi Masuda" -> clean "Junichi Masuda" in EN mode)
  var rollLinks = [];
  document.querySelectorAll(".credits__name > a[href^='/people/']").forEach(function (a) {
    var t = a.textContent;
    var parts = t.split(" · ");
    if (parts.length === 2 && /[A-Za-z]/.test(parts[1])) {
      rollLinks.push({ el: a, orig: t, en: parts[1] });
    }
  });

  function translateDynamic(htmlStr, textStr, l) {
    if (l === "zh") return htmlStr;
    var m;
    if ((m = textStr.match(/^lead 标记 (\d+)$/))) {
      return l === "en" ? ("Leads: " + m[1]) : ("リード表記 " + m[1]);
    }
    if ((m = textStr.match(/^(\d+) 块$/))) {
      return l === "en" ? (m[1] + (m[1] === "1" ? " section" : " sections")) : (m[1] + " セクション");
    }
    if ((m = textStr.match(/^身份合并置信度低的参与者 (\d+) 人/))) {
      return l === "en"
        ? (m[1] + " contributors have low-confidence name matching (multiple kanji or manual split)—origin counts are most sensitive to them.")
        : ("名寄せ確度の低い参加者 " + m[1] + " 名（漢字揺れ・手動分割あり）— 経歴集計に影響しやすい層です。");
    }
    if (textStr.indexOf("分段见") === 0) {
      return l === "en"
        ? "Era cutoffs defined in <code>_data/credits_eras.yml</code>."
        : "年代区分は <code>_data/credits_eras.yml</code> に基づきます。";
    }
    if (textStr.indexOf("共同参与") >= 0) {
      if (l === "en") {
        return htmlStr
          .replace(/共同参与\s*/g, "Shared ")
          .replace(/本作\s*(\d+%)\s*的人来自它/g, "$1 of team from here")
          .replace(/本作\s*(\d+%)\s*的人继续参与/g, "$1 continued")
          .replace(/领导层留任\s*(\d+)/g, "$1 leads retained");
      }
      return htmlStr
        .replace(/共同参与\s*/g, "共通参加 ")
        .replace(/本作\s*(\d+%)\s*的人来自它/g, "本作の$1が前作から移行")
        .replace(/本作\s*(\d+%)\s*的人继续参与/g, "本作の$1が続投")
        .replace(/领导层留任\s*(\d+)/g, "リーダー残留 $1");
    }
    return htmlStr;
  }

  function applyLang() {
    var l = window.pokeamiceRefLang ? window.pokeamiceRefLang() : "zh";
    tracked.forEach(function (item) {
      if (item.el.children.length > 0) return;
      item.el.textContent = l === "zh" ? item.orig : ((DICT[item.orig] && DICT[item.orig][l]) || item.orig);
    });
    dynNodes.forEach(function (item) {
      item.el.innerHTML = translateDynamic(item.origHtml, item.origText, l);
    });
    inlineTextNodes.forEach(function (item) {
      item.node.nodeValue = l === "zh" ? item.orig : ((CTL_TEXT[item.key] && CTL_TEXT[item.key][l]) || item.orig);
    });
    headNodes.forEach(function (item) {
      item.node.nodeValue = (l === "zh" ? item.orig : ((DICT[item.orig] && DICT[item.orig][l]) || item.orig)) + " ";
    });
    h4Nodes.forEach(function (item) {
      if (l === "zh") item.el.innerHTML = item.origHtml;
      else item.el.textContent = (H4_DICT[item.orig] && H4_DICT[item.orig][l]) || item.orig;
    });
    gameLinks.forEach(function (item) {
      var m = window.__paCreditsTitles[item.slug];
      item.el.textContent = (m && m[l]) || item.orig;
    });
    rollLinks.forEach(function (item) {
      item.el.textContent = l === "en" ? item.en : item.orig;
    });
  }

  window.addEventListener("pokeamice:ref-lang", applyLang);
  applyLang();
})();

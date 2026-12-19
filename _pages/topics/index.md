---
layout: library
title: "专题考证与概念索引"
title_en: "Research Dossiers & Concept Atlas"
title_ja: "テーマ考証・概念索引"
crumb: "专题考证"
ref_lang: true
ref_here_en: "Research Dossiers"
ref_here_ja: "テーマ考証"
permalink: /topics/
description: "Poke Amice Docs 开发史专题考证：14 个经一手文献双语原话核验的研究专题、1989–2026 九大思想世代编年史，以及 11 维开发概念索引。"
---
{%- assign ts = site.data.topics_site -%}
{%- assign sum = ts.summary -%}
{%- assign ti = site.data.topics_i18n -%}
<div class="tp-hub" data-pagefind-body data-pagefind-filter="edition:zh">
  <header class="library__head tp-hero">
    <p class="library__eyebrow">{{ "Research Dossiers · 专题考证与概念索引" | tri: "Research Dossiers & Concept Atlas", "テーマ考証・開発概念インデックス" }}</p>
    <h1 class="library__title">{{ "专题考证" | tri: "Research Dossiers", "テーマ考証" }}</h1>
    <p class="library__lead rl-zh">围绕宝可梦系列三十余年开发史的核心命题，从站内一手访谈、杂志扫描与官方专栏中遴选实证文献，梳理为 <b>{{ sum.topics_count }}</b> 个专题考证档案与 <b>{{ sum.eras_count }}</b> 个世代的思想编年史。每条论据均附中英/中日双语原话与段落级深链（<code>§N</code>），并严格区分<b>史料事实</b>、<b>跨文献综合推论</b>与<b>证据边界</b>。</p>
    <p class="library__lead rl-en" lang="en">Curated research dossiers tracing three decades of Pokémon development across <b>{{ sum.topics_count }}</b> thematic dossiers and a <b>{{ sum.eras_count }}</b>-era intellectual chronology. Every citation anchors to verified primary-source quotes (with original Japanese/English text) and exact <code>§N</code> paragraph links, clearly separating factual records, cross-source synthesis, and evidential boundaries.</p>
    <p class="library__lead rl-ja" lang="ja">ポケモン開発史30余年の核心的テーマを、一次インタビュー・雑誌スキャン・公式コラムから検証した <b>{{ sum.topics_count }}</b> 本のテーマ考証と <b>{{ sum.eras_count }}</b> 世代の思想編年史として体系化。各論拠に原文引用と段落リンク（<code>§N</code>）を付し、史料事実・総合推論・証拠限界を明確に区分しています。</p>
    <p class="library__facts">
      <span><b>{{ sum.topics_count }}</b> {{ "个核验专题" | tri: "verified dossiers", "件の考証テーマ" }}</span> ·
      <span class="rl-zh"><b>{{ sum.article_entries_count }}</b> 条一手文献引证（覆盖 <b>{{ sum.unique_articles_count }}</b> 篇独立档案）</span><span class="rl-en" lang="en"><b>{{ sum.article_entries_count }}</b> primary citations (<b>{{ sum.unique_articles_count }}</b> unique documents)</span><span class="rl-ja" lang="ja"><b>{{ sum.article_entries_count }}</b> 件の一次引用（独立文献 <b>{{ sum.unique_articles_count }}</b> 本）</span> ·
      <span><b>{{ sum.cross_relations_count }}</b> {{ "组跨文献互证" | tri: "cross-source syntheses", "組の相互検証" }}</span> ·
      <span><b>{{ sum.concepts_count }}</b> {{ "项开发概念线索" | tri: "development concepts", "項目の開発概念" }}</span>
    </p>
    <nav class="tp-subnav" aria-label="本页区块与编年史入口" data-aria-en="Page sections and chronology" data-aria-ja="ページ内移動・編年史">
      <a class="tp-subnav__link is-primary" href="#dossiers"><i class="fas fa-book-open" aria-hidden="true"></i> <span class="rl-zh">{{ sum.topics_count }} 个考证专题</span><span class="rl-en" lang="en">{{ sum.topics_count }} Research Dossiers</span><span class="rl-ja" lang="ja">{{ sum.topics_count }} 件のテーマ考証</span></a>
      <a class="tp-subnav__link tp-subnav__link--accent" href="{{ '/topics/chronology/' | relative_url }}"><i class="fas fa-timeline" aria-hidden="true"></i> {{ "30 年思想编年史（1989–2026）→" | tri: "30-Year Intellectual Chronology (1989–2026) →", "30年開発思想編年史（1989–2026）→" }}</a>
      <a class="tp-subnav__link" href="#hubs"><i class="fas fa-diagram-project" aria-hidden="true"></i> {{ "跨专题枢纽文献" | tri: "Cross-Topic Anchors", "横断ハブ文献" }}（{{ sum.hub_articles_count }}）</a>
      <a class="tp-subnav__link" href="#concepts"><i class="fas fa-compass" aria-hidden="true"></i> {{ "11 维概念索引" | tri: "11-Facet Concept Atlas", "11軸コンセプト索引" }}（{{ sum.concepts_count }}）</a>
    </nav>
  </header>

  <section class="tp-chrono-callout" aria-label="30年开发思想编年史" data-aria-en="30-Year Intellectual Chronology" data-aria-ja="30年開発思想編年史">
    <div class="tp-chrono-callout__head">
      <div>
        <p class="tp-eyebrow">Intellectual Chronology · 1989–2026</p>
        <h2><a href="{{ '/topics/chronology/' | relative_url }}">{{ "宝可梦 30 年开发思想编年史（九大世代范式演进）" | tri: "30-Year Pokémon Intellectual Chronology (9 Generational Paradigms)", "ポケモン30年開発思想編年史（9つの世代パラダイム変遷）" }}</a></h2>
        <p class="rl-zh">按硬件约束、哲学范式、系统突破与辩证张力纵向串联从 Game Boy 通信线缆到无缝开放世界的三十年演进脉络，{{ ts.chronology.total_literature }} 处关键转折均锚定一手访谈原话。</p>
        <p class="rl-en" lang="en">Tracing three decades of hardware constraints, design philosophies, technical breakthroughs, and creative tensions—from Game Boy link cables to seamless open worlds—anchored by {{ ts.chronology.total_literature }} primary interview excerpts.</p>
        <p class="rl-ja" lang="ja">ゲームボーイの通信ケーブルからシームレスなオープンワールドまで、ハード制約・設計思想・技術革新の30年を縦断整理。{{ ts.chronology.total_literature }} 箇所の転換点を一次インタビュー原文で裏付けています。</p>
      </div>
      <a class="tp-btn tp-btn--primary" href="{{ '/topics/chronology/' | relative_url }}">{{ "阅读完整编年史 →" | tri: "Read Full Chronology →", "編年史を読む →" }}</a>
    </div>
    <ol class="tp-era-strip" aria-label="九大思想世代快速跳转" data-aria-en="Jump to any of the 9 eras" data-aria-ja="9つの時代へ移動">
      {%- for era in ts.chronology.eras -%}
      {%- assign ei = ti.eras[era.era_id] -%}
      <li>
        <a href="{{ '/topics/chronology/' | append: '#' | append: era.era_id | relative_url }}">
          <span class="tp-era-strip__id">{{ era.era_id }} · {{ era.timeframe }}</span>
          <strong>{{ era.era_short | escape | tri: ei.short_en, ei.short_ja }}</strong>
        </a>
      </li>
      {%- endfor -%}
    </ol>
  </section>

  <section class="tp-section" id="dossiers" aria-labelledby="dossiers-heading">
    <header class="tp-section__head">
      <div>
        <p class="tp-eyebrow">Verified Dossiers · {{ "实证专题" | tri: "Primary-Source Studies", "一次資料テーマ考証" }}</p>
        <h2 id="dossiers-heading">{{ "14 个开发史专题考证" | tri: "14 Development History Dossiers", "14の開発史テーマ考証" }}</h2>
      </div>
      <p class="tp-section__status" id="topicFacetStatus" aria-live="polite"><span class="rl-zh">显示全部 {{ sum.topics_count }} 个专题</span><span class="rl-en" lang="en">Showing all {{ sum.topics_count }} dossiers</span><span class="rl-ja" lang="ja">全 {{ sum.topics_count }} テーマを表示中</span></p>
    </header>

    <div class="tp-filter-bar" role="group" aria-label="按研究维度筛选专题" data-aria-en="Filter dossiers by facet" data-aria-ja="研究軸で絞り込み">
      <button type="button" class="tp-chip is-active" data-topic-facet-btn="all" aria-pressed="true">{{ "全部维度" | tri: "All Facets", "すべての軸" }} <b>{{ sum.topics_count }}</b></button>
      {%- for f in ts.facets -%}
      {%- assign fi = ti.facets[f.key] -%}
      <button type="button" class="tp-chip" data-topic-facet-btn="{{ f.key }}" aria-pressed="false">{{ f.label | escape | tri: fi.en, fi.ja }} <b>{{ f.topics_count }}</b></button>
      {%- endfor -%}
    </div>

    <div class="tp-grid" id="topicDossierGrid">
      {%- for tp in ts.topics -%}
      {%- assign t_i18n = ti.topics[tp.slug] -%}
      {%- assign f_i18n = ti.facets[tp.facet] -%}
      {%- assign t_en = t_i18n.en | default: tp.title_en | default: tp.title_zh -%}
      {%- assign t_ja = t_i18n.ja | default: tp.title_zh -%}
      <article class="tp-card" data-topic-facet="{{ tp.facet }}">
        <header class="tp-card__head">
          <span class="tp-tag tp-tag--facet"><i class="fas {{ tp.facet_icon }}" aria-hidden="true"></i> {{ tp.facet_label | escape | tri: f_i18n.en, f_i18n.ja }}</span>
          {%- if tp.year_span != "" -%}<span class="tp-card__years">{{ tp.year_span }}</span>{%- endif -%}
        </header>
        <h3 class="tp-card__title"><a href="{{ tp.url | relative_url }}">{{ tp.title_zh | escape | tri: t_en, t_ja }}</a></h3>
        {%- if tp.title_en != "" -%}<p class="tp-card__en rl-zh" lang="en">{{ tp.title_en }}</p>{%- endif -%}
        <p class="tp-card__en rl-en">{{ tp.title_zh }}</p>
        <p class="tp-card__en rl-ja" lang="en">{{ t_en }}</p>
        <p class="tp-card__question">{{ tp.core_question }}</p>
        {%- if tp.reader_path.size > 0 -%}
        <ol class="tp-card__steps" aria-label="导读路径预览" data-aria-en="Reading path preview" data-aria-ja="ガイド手順プレビュー">
          {%- for st in tp.reader_path limit: 2 -%}
          <li><span>0{{ st.step }}</span> {{ st.title }}</li>
          {%- endfor -%}
        </ol>
        {%- endif -%}
        <footer class="tp-card__foot">
          <span class="tp-card__meta"><b>{{ tp.articles_count }}</b> {{ "篇文献" | tri: "sources", "文献" }} · <b>{{ tp.steps_count }}</b> {{ "步导读" | tri: "steps", "手順" }} · <b>{{ tp.relations_count }}</b> {{ "组互证" | tri: "syntheses", "組の対照" }}</span>
          <a class="tp-card__cta" href="{{ tp.url | relative_url }}">{{ "进入考证 →" | tri: "Open Dossier →", "考証を見る →" }}</a>
        </footer>
      </article>
      {%- endfor -%}
    </div>
  </section>

  <section class="tp-section" id="hubs" aria-labelledby="hubs-heading">
    <header class="tp-section__head">
      <div>
        <p class="tp-eyebrow">Cross-Topic Anchors · {{ "枢纽史料" | tri: "Key Multi-Topic Sources", "横断ハブ史料" }}</p>
        <h2 id="hubs-heading">{{ "跨专题枢纽文献" | tri: "Cross-Topic Anchor Sources", "複数テーマを横断する重要文献" }}</h2>
        <p class="tp-section__sub rl-zh">同一篇核心访谈往往同时回答了世界观、硬件限制、命名与通信机制等多个维度的命题。以下 {{ ts.hub_articles.size }} 篇文献在多个专题中被交叉引证：</p>
        <p class="tp-section__sub rl-en" lang="en">Foundational interviews often illuminate hardware constraints, worldbuilding, naming, and connectivity at once. These {{ ts.hub_articles.size }} anchor documents are cross-cited across multiple dossiers:</p>
        <p class="tp-section__sub rl-ja" lang="ja">重要な一次インタビューは世界観・ハード制約・命名・通信など複数の論点にまたがります。以下 {{ ts.hub_articles.size }} 本は複数テーマで重複引用される中核文献です：</p>
      </div>
    </header>
    <div class="tp-hubs-list">
      {%- for h in ts.hub_articles limit: 12 -%}
      <article class="tp-hub-item">
        <div class="tp-hub-item__main">
          <span class="tp-hub-item__deg" title="贯穿 {{ h.degree }} 个考证专题" data-title-en="Cited across {{ h.degree }} dossiers" data-title-ja="{{ h.degree }} テーマで引用">{{ "贯穿" | tri: "Spans", "横断" }} <b>{{ h.degree }}</b> {{ "专题" | tri: "dossiers", "テーマ" }}</span>
          <a class="tp-hub-item__title" href="{{ h.url | relative_url }}">{{ h.title }}</a>
          <span class="tp-hub-item__meta">{{ h.date | slice: 0, 4 }}{% if h.outlet != "" %} · {{ h.outlet }}{% endif %} · <code>{{ h.source_id }}</code></span>
        </div>
        <div class="tp-hub-item__topics" aria-label="关联专题" data-aria-en="Linked dossiers" data-aria-ja="関連テーマ">
          {%- for lt in h.topics -%}
          {%- assign lt_slug = lt.url | split: "/topics/" | last | remove: "/" -%}
          {%- assign lt_i = ti.topics[lt_slug] -%}
          <a class="tp-mini-pill" href="{{ lt.url | relative_url }}">{{ lt.title | escape | tri: lt_i.en, lt_i.ja }}</a>
          {%- endfor -%}
        </div>
      </article>
      {%- endfor -%}
    </div>
  </section>

  <section class="tp-section" id="concepts" aria-labelledby="concepts-heading">
    <header class="tp-section__head">
      <div>
        <p class="tp-eyebrow">Concept Atlas · {{ "概念索引" | tri: "11-Facet Taxonomy", "11軸コンセプト索引" }}</p>
        <h2 id="concepts-heading">{{ "11 维开发概念索引" | tri: "11-Facet Development Concept Atlas", "11軸・開発コンセプト索引" }}</h2>
        <p class="tp-section__sub rl-zh">从全站一千五百余篇档案中归纳出的 {{ sum.concepts_count }} 项开发概念线索，按 11 个研究维度编排。已建有深度考证的概念直接连向对应专题页，其余可一键跳至代表文献或全文检索。</p>
        <p class="tp-section__sub rl-en" lang="en">{{ sum.concepts_count }} recurring development concepts distilled across the archive and organized into 11 facets. Curated concepts link directly to full dossiers; others jump to representative interviews or full-text search.</p>
        <p class="tp-section__sub rl-ja" lang="ja">全アーカイブから抽出した {{ sum.concepts_count }} 項目の開発コンセプトを 11 の研究軸で分類。考証済みテーマは詳細ページへ、その他は代表文献や全文検索へ直接アクセスできます。</p>
      </div>
      <div class="tp-concept-search">
        <label for="topicConceptFilter" class="screen-reader-text">{{ "筛选开发概念" | tri: "Filter development concepts", "開発コンセプトを絞り込み" }}</label>
        <input type="search" id="topicConceptFilter" placeholder="筛选概念、别名或说明（如：叫声、采风、通信）…" data-ph-en="Filter concepts, keywords, or IDs (e.g. sound, trade, ecology)…" data-ph-ja="概念名・キーワードで絞り込み（例：鳴き声、通信、取材）…" autocomplete="off">
        <span id="topicConceptStatus" class="tp-section__status" aria-live="polite"></span>
      </div>
    </header>

    <nav class="tp-facet-jumps" aria-label="概念维度跳转" data-aria-en="Jump to concept facet" data-aria-ja="研究軸へ移動">
      {%- for cf in ts.concept_facets -%}
      {%- assign cfi = ti.facets[cf.key] -%}
      <a href="#facet-{{ cf.key }}"><i class="fas {{ cf.icon }}" aria-hidden="true"></i> {{ cf.label | escape | tri: cfi.en, cfi.ja }} <b>{{ cf.concepts.size }}</b></a>
      {%- endfor -%}
    </nav>

    {%- for cf in ts.concept_facets -%}
    {%- assign cfi = ti.facets[cf.key] -%}
    <section class="tp-facet-block" id="facet-{{ cf.key }}" data-concept-group>
      <header class="tp-facet-block__head">
        <h3><i class="fas {{ cf.icon }}" aria-hidden="true"></i> {{ cf.label | escape | tri: cfi.en, cfi.ja }} <small class="rl-zh" lang="en">{{ cf.en }}</small><small class="rl-ja" lang="en">{{ cf.en }}</small></h3>
        {%- if cf.topics.size > 0 -%}
        <div class="tp-facet-block__topics">
          <span>{{ "本维精读专题：" | tri: "Curated dossiers: ", "関連テーマ考証：" }}</span>
          {%- for ft in cf.topics -%}
          {%- assign ft_slug = ft.url | split: "/topics/" | last | remove: "/" -%}
          {%- assign ft_i = ti.topics[ft_slug] -%}
          <a href="{{ ft.url | relative_url }}">{{ ft.title | escape | tri: ft_i.en, ft_i.ja }} →</a>
          {%- endfor -%}
        </div>
        {%- endif -%}
      </header>
      <div class="tp-concept-grid">
        {%- for c in cf.concepts -%}
        <article class="tp-concept-card{% if c.topics.size > 0 %} is-curated{% endif %}" id="concept-{{ c.id }}" data-concept-card data-concept-hay="{{ c.name | escape }} {{ c.id | escape }} {{ c.aliases | join: ' ' | escape }} {{ c.description | escape }}">
          <header class="tp-concept-card__head">
            <h4>{{ c.name }}</h4>
            <a class="tp-concept-card__count" href="{{ '/search/?q=' | append: c.search_q | uri_escape | relative_url }}" title="在检索中心搜索「{{ c.search_q | escape }}」" data-title-en="Search “{{ c.search_q | escape }}” in full-text search" data-title-ja="「{{ c.search_q | escape }}」を全文検索">{{ c.post_count }} {{ "篇" | tri: "docs", "件" }} →</a>
          </header>
          {%- if c.description != "" -%}<p class="tp-concept-card__desc">{{ c.description }}</p>{%- endif -%}
          {%- if c.topics.size > 0 -%}
          <p class="tp-concept-card__dossier">
            {%- for ct in c.topics -%}
            {%- assign ct_slug = ct.url | split: "/topics/" | last | remove: "/" -%}
            {%- assign ct_i = ti.topics[ct_slug] -%}
            <a href="{{ ct.url | relative_url }}"><i class="fas fa-certificate" aria-hidden="true"></i> {{ "专题考证：" | tri: "Dossier: ", "テーマ考証：" }}{{ ct.title | escape | tri: ct_i.en, ct_i.ja }}</a>
            {%- endfor -%}
          </p>
          {%- endif -%}
          {%- if c.sample_posts.size > 0 -%}
          <ul class="tp-concept-card__samples" aria-label="代表文献" data-aria-en="Sample sources" data-aria-ja="代表文献">
            {%- for sp in c.sample_posts -%}
            <li><a href="{{ sp.url | relative_url }}"><span>{{ sp.year }}</span> {{ sp.title | truncate: 34 }}</a></li>
            {%- endfor -%}
          </ul>
          {%- endif -%}
        </article>
        {%- endfor -%}
      </div>
    </section>
    {%- endfor -%}
  </section>
</div>

<script>
(function () {
  var getLang = function () { return typeof window.pokeamiceRefLang === "function" ? window.pokeamiceRefLang() : "zh"; };
  var btns = Array.prototype.slice.call(document.querySelectorAll("[data-topic-facet-btn]"));
  var cards = Array.prototype.slice.call(document.querySelectorAll("#topicDossierGrid [data-topic-facet]"));
  var status = document.getElementById("topicFacetStatus");
  var currentFacet = "all";
  function renderFacetStatus(shown) {
    if (!status) return;
    var L = getLang();
    if (L === "en") status.textContent = currentFacet === "all" ? ("Showing all " + shown + " dossiers") : (shown + " dossiers in this facet");
    else if (L === "ja") status.textContent = currentFacet === "all" ? ("全 " + shown + " テーマを表示中") : ("この軸のテーマ：" + shown + " 件");
    else status.textContent = currentFacet === "all" ? ("显示全部 " + shown + " 个专题") : ("当前维度共 " + shown + " 个专题");
  }
  btns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      currentFacet = btn.getAttribute("data-topic-facet-btn") || "all";
      var shown = 0;
      btns.forEach(function (b) {
        var active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-pressed", active ? "true" : "false");
      });
      cards.forEach(function (card) {
        var match = currentFacet === "all" || card.getAttribute("data-topic-facet") === currentFacet;
        card.hidden = !match;
        if (match) shown++;
      });
      renderFacetStatus(shown);
    });
  });

  var input = document.getElementById("topicConceptFilter");
  var cStatus = document.getElementById("topicConceptStatus");
  var cCards = Array.prototype.slice.call(document.querySelectorAll("[data-concept-card]"));
  var cGroups = Array.prototype.slice.call(document.querySelectorAll("[data-concept-group]"));
  var composing = false;
  function filterConcepts() {
    if (!input) return;
    var q = (input.value || "").toLowerCase().trim();
    var total = 0;
    cCards.forEach(function (c) {
      var hay = (c.getAttribute("data-concept-hay") || "").toLowerCase();
      var ok = !q || hay.indexOf(q) !== -1;
      c.hidden = !ok;
      if (ok) total++;
    });
    cGroups.forEach(function (g) {
      var hasVisible = g.querySelector("[data-concept-card]:not([hidden])") !== null;
      g.hidden = !hasVisible;
    });
    if (cStatus) {
      var L = getLang();
      if (!q) cStatus.textContent = "";
      else if (L === "en") cStatus.textContent = total + " concepts matched";
      else if (L === "ja") cStatus.textContent = total + " 件の概念が一致";
      else cStatus.textContent = "匹配 " + total + " 项概念";
    }
  }
  if (input) {
    input.addEventListener("compositionstart", function () { composing = true; });
    input.addEventListener("compositionend", function () { composing = false; filterConcepts(); });
    input.addEventListener("input", function () { if (!composing) filterConcepts(); });
  }
  window.addEventListener("pokeamice:ref-lang", function () {
    var shown = cards.filter(function (c) { return !c.hidden; }).length;
    renderFacetStatus(shown);
    filterConcepts();
  });
})();
</script>

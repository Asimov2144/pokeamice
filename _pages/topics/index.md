---
layout: library
title: "专题考证与概念索引"
crumb: "专题考证"
permalink: /topics/
description: "Poke Amice Docs 开发史专题考证：14 个经一手文献双语原话核验的研究专题、1989–2026 九大思想世代编年史，以及 11 维开发概念索引。"
---
{%- assign ts = site.data.topics_site -%}
{%- assign sum = ts.summary -%}
<div class="tp-hub" data-pagefind-body data-pagefind-filter="edition:zh">
  <header class="library__head tp-hero">
    <p class="library__eyebrow">Research Dossiers · 专题考证与概念索引</p>
    <h1 class="library__title">专题考证</h1>
    <p class="library__lead">围绕宝可梦系列三十余年开发史的核心命题，从站内一手访谈、杂志扫描与官方专栏中遴选实证文献，梳理为 <b>{{ sum.topics_count }}</b> 个专题考证档案与 <b>{{ sum.eras_count }}</b> 个世代的思想编年史。每条论据均附中英/中日双语原话与段落级深链（<code>§N</code>），并严格区分<b>史料事实</b>、<b>跨文献综合推论</b>与<b>证据边界</b>。</p>
    <p class="library__facts">
      <span><b>{{ sum.topics_count }}</b> 个核验专题</span> ·
      <span><b>{{ sum.article_entries_count }}</b> 条一手文献引证（覆盖 <b>{{ sum.unique_articles_count }}</b> 篇独立档案）</span> ·
      <span><b>{{ sum.cross_relations_count }}</b> 组跨文献互证</span> ·
      <span><b>{{ sum.concepts_count }}</b> 项开发概念线索</span>
    </p>
    <nav class="tp-subnav" aria-label="本页区块与编年史入口">
      <a class="tp-subnav__link is-primary" href="#dossiers"><i class="fas fa-book-open" aria-hidden="true"></i> {{ sum.topics_count }} 个考证专题</a>
      <a class="tp-subnav__link tp-subnav__link--accent" href="{{ '/topics/chronology/' | relative_url }}"><i class="fas fa-timeline" aria-hidden="true"></i> 30 年思想编年史（1989–2026）→</a>
      <a class="tp-subnav__link" href="#hubs"><i class="fas fa-diagram-project" aria-hidden="true"></i> 跨专题枢纽文献（{{ sum.hub_articles_count }}）</a>
      <a class="tp-subnav__link" href="#concepts"><i class="fas fa-compass" aria-hidden="true"></i> 11 维概念索引（{{ sum.concepts_count }}）</a>
    </nav>
  </header>

  <section class="tp-chrono-callout" aria-label="30年开发思想编年史">
    <div class="tp-chrono-callout__head">
      <div>
        <p class="tp-eyebrow">Intellectual Chronology · 1989–2026</p>
        <h2><a href="{{ '/topics/chronology/' | relative_url }}">宝可梦 30 年开发思想编年史（九大世代范式演进）</a></h2>
        <p>按硬件约束、哲学范式、系统突破与辩证张力纵向串联从 Game Boy 通信线缆到无缝开放世界的三十年演进脉络，{{ ts.chronology.total_literature }} 处关键转折均锚定一手访谈原话。</p>
      </div>
      <a class="tp-btn tp-btn--primary" href="{{ '/topics/chronology/' | relative_url }}">阅读完整编年史 →</a>
    </div>
    <ol class="tp-era-strip" aria-label="九大思想世代快速跳转">
      {%- for era in ts.chronology.eras -%}
      <li>
        <a href="{{ '/topics/chronology/' | append: '#' | append: era.era_id | relative_url }}">
          <span class="tp-era-strip__id">{{ era.era_id }} · {{ era.timeframe }}</span>
          <strong>{{ era.era_short }}</strong>
        </a>
      </li>
      {%- endfor -%}
    </ol>
  </section>

  <section class="tp-section" id="dossiers" aria-labelledby="dossiers-heading">
    <header class="tp-section__head">
      <div>
        <p class="tp-eyebrow">Verified Dossiers · 实证专题</p>
        <h2 id="dossiers-heading">14 个开发史专题考证</h2>
      </div>
      <p class="tp-section__status" id="topicFacetStatus" aria-live="polite">显示全部 {{ sum.topics_count }} 个专题</p>
    </header>

    <div class="tp-filter-bar" role="group" aria-label="按研究维度筛选专题">
      <button type="button" class="tp-chip is-active" data-topic-facet-btn="all" aria-pressed="true">全部维度 <b>{{ sum.topics_count }}</b></button>
      {%- for f in ts.facets -%}
      <button type="button" class="tp-chip" data-topic-facet-btn="{{ f.key }}" aria-pressed="false">{{ f.label }} <b>{{ f.topics_count }}</b></button>
      {%- endfor -%}
    </div>

    <div class="tp-grid" id="topicDossierGrid">
      {%- for tp in ts.topics -%}
      <article class="tp-card" data-topic-facet="{{ tp.facet }}">
        <header class="tp-card__head">
          <span class="tp-tag tp-tag--facet"><i class="fas {{ tp.facet_icon }}" aria-hidden="true"></i> {{ tp.facet_label }}</span>
          {%- if tp.year_span != "" -%}<span class="tp-card__years">{{ tp.year_span }}</span>{%- endif -%}
        </header>
        <h3 class="tp-card__title"><a href="{{ tp.url | relative_url }}">{{ tp.title_zh }}</a></h3>
        {%- if tp.title_en != "" -%}<p class="tp-card__en" lang="en">{{ tp.title_en }}</p>{%- endif -%}
        <p class="tp-card__question">{{ tp.core_question }}</p>
        {%- if tp.reader_path.size > 0 -%}
        <ol class="tp-card__steps" aria-label="导读路径预览">
          {%- for st in tp.reader_path limit: 2 -%}
          <li><span>0{{ st.step }}</span> {{ st.title }}</li>
          {%- endfor -%}
        </ol>
        {%- endif -%}
        <footer class="tp-card__foot">
          <span class="tp-card__meta"><b>{{ tp.articles_count }}</b> 篇文献 · <b>{{ tp.steps_count }}</b> 步导读 · <b>{{ tp.relations_count }}</b> 组互证</span>
          <a class="tp-card__cta" href="{{ tp.url | relative_url }}">进入考证 →</a>
        </footer>
      </article>
      {%- endfor -%}
    </div>
  </section>

  <section class="tp-section" id="hubs" aria-labelledby="hubs-heading">
    <header class="tp-section__head">
      <div>
        <p class="tp-eyebrow">Cross-Topic Anchors · 枢纽史料</p>
        <h2 id="hubs-heading">跨专题枢纽文献</h2>
        <p class="tp-section__sub">同一篇核心访谈往往同时回答了世界观、硬件限制、命名与通信机制等多个维度的命题。以下 {{ ts.hub_articles.size }} 篇文献在多个专题中被交叉引证：</p>
      </div>
    </header>
    <div class="tp-hubs-list">
      {%- for h in ts.hub_articles limit: 12 -%}
      <article class="tp-hub-item">
        <div class="tp-hub-item__main">
          <span class="tp-hub-item__deg" title="贯穿 {{ h.degree }} 个考证专题">贯穿 <b>{{ h.degree }}</b> 专题</span>
          <a class="tp-hub-item__title" href="{{ h.url | relative_url }}">{{ h.title }}</a>
          <span class="tp-hub-item__meta">{{ h.date | slice: 0, 4 }}{% if h.outlet != "" %} · {{ h.outlet }}{% endif %} · <code>{{ h.source_id }}</code></span>
        </div>
        <div class="tp-hub-item__topics" aria-label="关联专题">
          {%- for lt in h.topics -%}
          <a class="tp-mini-pill" href="{{ lt.url | relative_url }}">{{ lt.title }}</a>
          {%- endfor -%}
        </div>
      </article>
      {%- endfor -%}
    </div>
  </section>

  <section class="tp-section" id="concepts" aria-labelledby="concepts-heading">
    <header class="tp-section__head">
      <div>
        <p class="tp-eyebrow">Concept Atlas · 概念索引</p>
        <h2 id="concepts-heading">11 维开发概念索引</h2>
        <p class="tp-section__sub">从全站一千五百余篇档案中归纳出的 {{ sum.concepts_count }} 项开发概念线索，按 11 个研究维度编排。已建有深度考证的概念直接连向对应专题页，其余可一键跳至代表文献或全文检索。</p>
      </div>
      <div class="tp-concept-search">
        <label for="topicConceptFilter" class="screen-reader-text">筛选开发概念</label>
        <input type="search" id="topicConceptFilter" placeholder="筛选概念、别名或说明（如：叫声、采风、通信）…" autocomplete="off">
        <span id="topicConceptStatus" class="tp-section__status" aria-live="polite"></span>
      </div>
    </header>

    <nav class="tp-facet-jumps" aria-label="概念维度跳转">
      {%- for cf in ts.concept_facets -%}
      <a href="#facet-{{ cf.key }}"><i class="fas {{ cf.icon }}" aria-hidden="true"></i> {{ cf.label }} <b>{{ cf.concepts.size }}</b></a>
      {%- endfor -%}
    </nav>

    {%- for cf in ts.concept_facets -%}
    <section class="tp-facet-block" id="facet-{{ cf.key }}" data-concept-group>
      <header class="tp-facet-block__head">
        <h3><i class="fas {{ cf.icon }}" aria-hidden="true"></i> {{ cf.label }} <small lang="en">{{ cf.en }}</small></h3>
        {%- if cf.topics.size > 0 -%}
        <div class="tp-facet-block__topics">
          <span>本维精读专题：</span>
          {%- for ft in cf.topics -%}
          <a href="{{ ft.url | relative_url }}">{{ ft.title }} →</a>
          {%- endfor -%}
        </div>
        {%- endif -%}
      </header>
      <div class="tp-concept-grid">
        {%- for c in cf.concepts -%}
        <article class="tp-concept-card{% if c.topics.size > 0 %} is-curated{% endif %}" id="concept-{{ c.id }}" data-concept-card data-concept-hay="{{ c.name | escape }} {{ c.id | escape }} {{ c.aliases | join: ' ' | escape }} {{ c.description | escape }}">
          <header class="tp-concept-card__head">
            <h4>{{ c.name }}</h4>
            <a class="tp-concept-card__count" href="{{ '/search/?q=' | append: c.search_q | uri_escape | relative_url }}" title="在检索中心搜索「{{ c.search_q | escape }}」">{{ c.post_count }} 篇 →</a>
          </header>
          {%- if c.description != "" -%}<p class="tp-concept-card__desc">{{ c.description }}</p>{%- endif -%}
          {%- if c.topics.size > 0 -%}
          <p class="tp-concept-card__dossier">
            {%- for ct in c.topics -%}
            <a href="{{ ct.url | relative_url }}"><i class="fas fa-certificate" aria-hidden="true"></i> 专题考证：{{ ct.title }}</a>
            {%- endfor -%}
          </p>
          {%- endif -%}
          {%- if c.sample_posts.size > 0 -%}
          <ul class="tp-concept-card__samples" aria-label="代表文献">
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
  var btns = Array.prototype.slice.call(document.querySelectorAll("[data-topic-facet-btn]"));
  var cards = Array.prototype.slice.call(document.querySelectorAll("#topicDossierGrid [data-topic-facet]"));
  var status = document.getElementById("topicFacetStatus");
  btns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var target = btn.getAttribute("data-topic-facet-btn");
      var shown = 0;
      btns.forEach(function (b) {
        var active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-pressed", active ? "true" : "false");
      });
      cards.forEach(function (card) {
        var match = target === "all" || card.getAttribute("data-topic-facet") === target;
        card.hidden = !match;
        if (match) shown++;
      });
      if (status) {
        status.textContent = target === "all"
          ? "显示全部 " + shown + " 个专题"
          : "当前维度共 " + shown + " 个专题";
      }
    });
  });

  var input = document.getElementById("topicConceptFilter");
  var cStatus = document.getElementById("topicConceptStatus");
  var cCards = Array.prototype.slice.call(document.querySelectorAll("[data-concept-card]"));
  var cGroups = Array.prototype.slice.call(document.querySelectorAll("[data-concept-group]"));
  var composing = false;
  if (input) {
    function filterConcepts() {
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
        cStatus.textContent = q ? ("匹配 " + total + " 项概念") : "";
      }
    }
    input.addEventListener("compositionstart", function () { composing = true; });
    input.addEventListener("compositionend", function () { composing = false; filterConcepts(); });
    input.addEventListener("input", function () { if (!composing) filterConcepts(); });
  }
})();
</script>

---
layout: library
title: "宝可梦 30 年开发编年史"
crumb: "30年开发编年史"
permalink: /topics/chronology/
description: "1989–2026 宝可梦开发脉络九阶段编年表：硬件条件、设计重心、系统变化、开发取舍与一手双语原话摘录。"
---
{%- assign ch = site.data.topics_site.chronology -%}
<div class="tp-hub tp-chrono" data-pagefind-body data-pagefind-filter="edition:zh">
  <header class="library__head tp-hero">
    <p class="library__eyebrow">Development Chronology · 1989–2026</p>
    <h1 class="library__title">宝可梦 30 年开发编年史</h1>
    <p class="library__lead">从 1989 年《Capsule Monsters》企划书与 Game Boy 通信线缆起步，到近年无缝开放世界地图与即时动作玩法尝试：将三十余年开发历程划分为 <b>{{ ch.total_eras }}</b> 个阶段，梳理各阶段的<b>硬件条件、设计重心、技术做法、系统变化与开发取舍</b>，并以 <b>{{ ch.total_literature }}</b> 处经核验的一手双语原话对照具体访谈出处。</p>
    <div class="tp-toolbar">
      <a class="tp-btn" href="{{ '/topics/' | relative_url }}">← 返回专题考证总览</a>
      <button type="button" class="tp-btn" data-toggle-all-orig aria-pressed="false">全部展开原文引证</button>
    </div>
  </header>

  <nav class="tp-eranav" aria-label="按开发阶段跳转">
    {%- for era in ch.eras -%}
    <a class="tp-eranav__item" href="#{{ era.era_id }}">
      <span class="tp-eranav__code">{{ era.era_id }} · {{ era.timeframe }}</span>
      <strong>{{ era.era_short }}</strong>
    </a>
    {%- endfor -%}
  </nav>

  <div class="tp-eras">
    {%- for era in ch.eras -%}
    <section class="tp-era" id="{{ era.era_id }}" aria-labelledby="heading-{{ era.era_id }}">
      <header class="tp-era__head">
        <div class="tp-era__topline">
          <span class="tp-era__badge">{{ era.era_id }}</span>
          <span class="tp-era__time">{{ era.timeframe }}</span>
          <span class="tp-era__hw"><i class="fas fa-microchip" aria-hidden="true"></i> {{ era.primary_hardware }}</span>
        </div>
        <h2 class="tp-era__title" id="heading-{{ era.era_id }}">{{ era.era_name_zh }}</h2>
        {%- if era.era_name_en != "" -%}<p class="tp-era__en" lang="en">{{ era.era_name_en }}</p>{%- endif -%}
        {%- if era.representative_titles.size > 0 -%}
        <ul class="tp-era__works" aria-label="代表作品">
          {%- for w in era.representative_titles -%}
          <li>{{ w }}</li>
          {%- endfor -%}
        </ul>
        {%- endif -%}
      </header>

      <div class="tp-era__paradigm">
        <p class="tp-eyebrow">本阶段设计重心 · Design Focus</p>
        <p class="tp-era__paradigm-text">{{ era.philosophical_paradigm }}</p>
        <p class="tp-era__context"><b>开发背景：</b>{{ era.historical_context }}</p>
        {%- if era.key_figures_and_governance != "" -%}
        <p class="tp-era__figures"><b>主要主创与分工：</b>{{ era.key_figures_and_governance }}</p>
        {%- endif -%}
      </div>

      <div class="tp-era__cols">
        <div class="tp-era__box">
          <h3><i class="fas fa-code" aria-hidden="true"></i> 硬件条件与技术做法</h3>
          <ul>
            {%- for tb in era.technical_breakthroughs -%}
            <li>{{ tb }}</li>
            {%- endfor -%}
          </ul>
        </div>
        <div class="tp-era__box">
          <h3><i class="fas fa-chess-board" aria-hidden="true"></i> 系统与玩法变化</h3>
          <ul>
            {%- for gd in era.game_design_evolution -%}
            <li>{{ gd }}</li>
            {%- endfor -%}
          </ul>
        </div>
      </div>

      {%- if era.worldview_and_narrative != "" -%}
      <div class="tp-era__narrative">
        <h3><i class="fas fa-earth-asia" aria-hidden="true"></i> 舞台与叙事设定</h3>
        <p>{{ era.worldview_and_narrative }}</p>
      </div>
      {%- endif -%}

      {%- if era.dialectical_tensions.size > 0 -%}
      <div class="tp-era__tensions">
        <h3><i class="fas fa-scale-balanced" aria-hidden="true"></i> 开发中的取舍与矛盾</h3>
        <ul>
          {%- for dt in era.dialectical_tensions -%}
          <li>{{ dt }}</li>
          {%- endfor -%}
        </ul>
      </div>
      {%- endif -%}

      {%- if era.supporting_literature.size > 0 -%}
      <div class="tp-era__lit">
        <h3><i class="fas fa-quote-left" aria-hidden="true"></i> 代表文献与原话摘录（{{ era.supporting_literature.size }}）</h3>
        <div class="tp-sources">
          {%- for lit in era.supporting_literature -%}
          <article class="tp-source tp-source--compact">
            <header class="tp-source__head">
              <span class="tp-source__id">{{ lit.source_id }}</span>
              <span class="tp-tag">{{ lit.evidence_label }}</span>
              {%- if lit.proof_label != "" -%}<span class="tp-tag tp-tag--proof{% if lit.proof_label == '初译待校' %} is-draft{% endif %}">{{ lit.proof_label }}</span>{%- endif -%}
              <span class="tp-source__date">{{ lit.publication_date }}{% if lit.outlet != "" %} · {{ lit.outlet }}{% endif %}</span>
            </header>
            <h4 class="tp-source__title">
              {%- if lit.anchor_url != "" -%}
              <a href="{{ lit.anchor_url | relative_url }}">{{ lit.title }}</a>
              {%- else -%}
              <span>{{ lit.title }}</span>
              {%- endif -%}
            </h4>
            {%- if lit.citation_focus != "" -%}
            <p class="tp-source__summary"><span class="tp-badge tp-badge--fact">史料要点</span> {{ lit.citation_focus }}</p>
            {%- endif -%}
            {%- if lit.quote_zh != "" -%}
            <blockquote class="tp-quote">
              <p class="tp-quote__zh">{{ lit.quote_zh }}</p>
              {%- if lit.quote_orig != "" -%}
              <details class="tp-quote__orig" data-orig-details>
                <summary>查看原文引证（{{ lit.quote_lang | upcase }}）</summary>
                <p lang="{{ lit.quote_lang }}">{{ lit.quote_orig }}</p>
              </details>
              {%- endif -%}
            </blockquote>
            {%- endif -%}
            {%- if lit.anchor_url != "" -%}
            <footer class="tp-source__foot">
              <a class="tp-source__jump" href="{{ lit.anchor_url | relative_url }}">
                {%- if lit.segment_anchor -%}直达译文 §{{ lit.segment_anchor }}{% if lit.scan_page %}（扫描第 {{ lit.scan_page }} 页）{% endif %} →{%- else -%}阅读站内全文 →{%- endif -%}
              </a>
            </footer>
            {%- endif -%}
          </article>
          {%- endfor -%}
        </div>
      </div>
      {%- endif -%}

      {%- if era.cross_topic_resonances.size > 0 -%}
      <footer class="tp-era__resonances" aria-label="关联考证专题">
        <span class="tp-era__res-label">关联考证专题：</span>
        <div class="tp-era__res-list">
          {%- for res in era.cross_topic_resonances -%}
          <a class="tp-res-card" href="{{ res.topic_url | relative_url }}">
            <strong>{{ res.topic_title }} →</strong>
            <span>{{ res.summary }}</span>
          </a>
          {%- endfor -%}
        </div>
      </footer>
      {%- endif -%}
    </section>
    {%- endfor -%}
  </div>
</div>

<script>
(function () {
  var btn = document.querySelector("[data-toggle-all-orig]");
  if (!btn) return;
  btn.addEventListener("click", function () {
    var open = btn.getAttribute("aria-pressed") !== "true";
    btn.setAttribute("aria-pressed", open ? "true" : "false");
    btn.textContent = open ? "收起全部原文引证" : "全部展开原文引证";
    document.querySelectorAll("[data-orig-details]").forEach(function (d) {
      if (open) d.setAttribute("open", "");
      else d.removeAttribute("open");
    });
  });
})();
</script>

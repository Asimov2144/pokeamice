---
layout: library
title: "宝可梦 30 年开发编年史"
title_en: "30-Year Pokémon Development Chronology"
title_ja: "ポケモン30年開発編年史"
crumb: "30年开发编年史"
ref_lang: true
ref_section_en: "Research Dossiers"
ref_section_ja: "テーマ考証"
ref_section_url: "/topics/"
ref_here_en: "30-Year Chronology"
ref_here_ja: "30年開発編年史"
permalink: /topics/chronology/
description: "1989–2026 宝可梦开发脉络九阶段编年表：硬件条件、设计重心、系统变化、开发取舍与一手双语原话摘录。"
---
{%- assign ch = site.data.topics_site.chronology -%}
{%- assign ti = site.data.topics_i18n -%}
<div class="tp-hub tp-chrono" data-pagefind-body data-pagefind-filter="edition:zh">
  <header class="library__head tp-hero">
    <p class="library__eyebrow">Development Chronology · 1989–2026</p>
    <h1 class="library__title">{{ "宝可梦 30 年开发编年史" | tri: "30-Year Pokémon Development Chronology", "ポケモン30年開発編年史" }}</h1>
    <p class="library__lead rl-zh">从 1989 年《Capsule Monsters》企划书与 Game Boy 通信线缆起步，到近年无缝开放世界地图与即时动作玩法尝试：将三十余年开发历程划分为 <b>{{ ch.total_eras }}</b> 个阶段，梳理各阶段的<b>硬件条件、设计重心、技术做法、系统变化与开发取舍</b>，并以 <b>{{ ch.total_literature }}</b> 处经核验的一手双语原话对照具体访谈出处。</p>
    <p class="library__lead rl-en" lang="en">From the 1989 <i>Capsule Monsters</i> pitch and Game Boy link cable to seamless open-world maps and real-time action experiments: three decades of development mapped into <b>{{ ch.total_eras }}</b> stages covering hardware conditions, design focus, engineering methods, system changes, and trade-offs—anchored by <b>{{ ch.total_literature }}</b> verified primary quotes.</p>
    <p class="library__lead rl-ja" lang="ja">1989 年の『カプセルモンスターズ』企画書とゲームボーイの通信ケーブルから、シームレスなオープンワールドやアクション性の模索まで。30余年の開発史を <b>{{ ch.total_eras }}</b> 段階に分け、ハード条件・設計の軸・技術手法・システム変化と取捨選択を <b>{{ ch.total_literature }}</b> 件の一次原文と照合して整理しています。</p>
    <p class="ref-lang-note rl-en" lang="en">Analytical commentary is currently in Chinese; click “Expand all original quotes” below to inspect every original Japanese/English primary quote inline.</p>
    <p class="ref-lang-note rl-ja" lang="ja">解説文は中国語ベースですが、下のボタンからすべての一次資料の原文引用（日本語・英語）を一括展開して確認できます。</p>
    <div class="tp-toolbar">
      <a class="tp-btn" href="{{ '/topics/' | relative_url }}">{{ "← 返回专题考证总览" | tri: "← Back to Research Dossiers", "← テーマ考証一覧へ戻る" }}</a>
      <button type="button" class="tp-btn" data-toggle-all-orig aria-pressed="false">{{ "全部展开原文引证" | tri: "Expand all original quotes", "原文引用をすべて開く" }}</button>
    </div>
  </header>

  <nav class="tp-eranav" aria-label="按开发阶段跳转" data-aria-en="Jump by stage" data-aria-ja="段階別に移動">
    {%- for era in ch.eras -%}
    {%- assign ei = ti.eras[era.era_id] -%}
    <a class="tp-eranav__item" href="#{{ era.era_id }}">
      <span class="tp-eranav__code">{{ era.era_id }} · {{ era.timeframe }}</span>
      <strong>{{ era.era_short | escape | tri: ei.short_en, ei.short_ja }}</strong>
    </a>
    {%- endfor -%}
  </nav>

  <div class="tp-eras">
    {%- for era in ch.eras -%}
    {%- assign ei = ti.eras[era.era_id] -%}
    {%- assign era_en = era.era_name_en | default: era.era_name_zh -%}
    {%- assign era_ja = ei.name_ja | default: era.era_name_zh -%}
    <section class="tp-era" id="{{ era.era_id }}" aria-labelledby="heading-{{ era.era_id }}">
      <header class="tp-era__head">
        <div class="tp-era__topline">
          <span class="tp-era__badge">{{ era.era_id }}</span>
          <span class="tp-era__time">{{ era.timeframe }}</span>
          <span class="tp-era__hw"><i class="fas fa-microchip" aria-hidden="true"></i> {{ era.primary_hardware }}</span>
        </div>
        <h2 class="tp-era__title" id="heading-{{ era.era_id }}">{{ era.era_name_zh | escape | tri: era_en, era_ja }}</h2>
        {%- if era.era_name_en != "" -%}<p class="tp-era__en rl-zh" lang="en">{{ era.era_name_en }}</p>{%- endif -%}
        <p class="tp-era__en rl-en">{{ era.era_name_zh }}</p>
        {%- if era.era_name_en != "" -%}<p class="tp-era__en rl-ja" lang="en">{{ era.era_name_en }}</p>{%- endif -%}
        {%- if era.representative_titles.size > 0 -%}
        <ul class="tp-era__works" aria-label="代表作品" data-aria-en="Representative titles" data-aria-ja="代表タイトル">
          {%- for w in era.representative_titles -%}
          <li>{{ w }}</li>
          {%- endfor -%}
        </ul>
        {%- endif -%}
      </header>

      <div class="tp-era__paradigm">
        <p class="tp-eyebrow">{{ "本阶段设计重心 · Design Focus" | tri: "Design Focus", "この段階の設計方針" }}</p>
        <p class="tp-era__paradigm-text">{{ era.philosophical_paradigm }}</p>
        <p class="tp-era__context"><b>{{ "开发背景：" | tri: "Development Context: ", "開発背景：" }}</b>{{ era.historical_context }}</p>
        {%- if era.key_figures_and_governance != "" -%}
        <p class="tp-era__figures"><b>{{ "主要主创与分工：" | tri: "Key Creators & Roles: ", "主要クリエイター・分担：" }}</b>{{ era.key_figures_and_governance }}</p>
        {%- endif -%}
      </div>

      <div class="tp-era__cols">
        <div class="tp-era__box">
          <h3><i class="fas fa-code" aria-hidden="true"></i> {{ "硬件条件与技术做法" | tri: "Hardware & Technical Approaches", "ハード条件と技術手法" }}</h3>
          <ul>
            {%- for tb in era.technical_breakthroughs -%}
            <li>{{ tb }}</li>
            {%- endfor -%}
          </ul>
        </div>
        <div class="tp-era__box">
          <h3><i class="fas fa-chess-board" aria-hidden="true"></i> {{ "系统与玩法变化" | tri: "Systems & Gameplay Changes", "システムと遊びの変化" }}</h3>
          <ul>
            {%- for gd in era.game_design_evolution -%}
            <li>{{ gd }}</li>
            {%- endfor -%}
          </ul>
        </div>
      </div>

      {%- if era.worldview_and_narrative != "" -%}
      <div class="tp-era__narrative">
        <h3><i class="fas fa-earth-asia" aria-hidden="true"></i> {{ "舞台与叙事设定" | tri: "Setting & Narrative", "舞台と物語設定" }}</h3>
        <p>{{ era.worldview_and_narrative }}</p>
      </div>
      {%- endif -%}

      {%- if era.dialectical_tensions.size > 0 -%}
      <div class="tp-era__tensions">
        <h3><i class="fas fa-scale-balanced" aria-hidden="true"></i> {{ "开发中的取舍与矛盾" | tri: "Development Trade-offs & Tensions", "開発上の取捨選択と課題" }}</h3>
        <ul>
          {%- for dt in era.dialectical_tensions -%}
          <li>{{ dt }}</li>
          {%- endfor -%}
        </ul>
      </div>
      {%- endif -%}

      {%- if era.supporting_literature.size > 0 -%}
      <div class="tp-era__lit">
        <h3><i class="fas fa-quote-left" aria-hidden="true"></i> {{ "代表文献与原话摘录" | tri: "Representative Sources & Quotes", "代表文献と原文抜粋" }}（{{ era.supporting_literature.size }}）</h3>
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
            <p class="tp-source__summary"><span class="tp-badge tp-badge--fact">{{ "史料要点" | tri: "Key Point", "史料要点" }}</span> {{ lit.citation_focus }}</p>
            {%- endif -%}
            {%- if lit.quote_zh != "" -%}
            <blockquote class="tp-quote">
              <p class="tp-quote__zh">{{ lit.quote_zh }}</p>
              {%- if lit.quote_orig != "" -%}
              <details class="tp-quote__orig" data-orig-details>
                <summary>{{ "查看原文引证" | tri: "Show original quote", "原文引用を見る" }}（{{ lit.quote_lang | upcase }}）</summary>
                <p lang="{{ lit.quote_lang }}">{{ lit.quote_orig }}</p>
              </details>
              {%- endif -%}
            </blockquote>
            {%- endif -%}
            {%- if lit.anchor_url != "" -%}
            <footer class="tp-source__foot">
              <a class="tp-source__jump" href="{{ lit.anchor_url | relative_url }}">
                {%- if lit.segment_anchor -%}<span class="rl-zh">直达译文 §{{ lit.segment_anchor }}{% if lit.scan_page %}（扫描第 {{ lit.scan_page }} 页）{% endif %} →</span><span class="rl-en" lang="en">Jump to §{{ lit.segment_anchor }}{% if lit.scan_page %} (scan p.{{ lit.scan_page }}){% endif %} →</span><span class="rl-ja" lang="ja">§{{ lit.segment_anchor }} へ移動{% if lit.scan_page %}（スキャン p.{{ lit.scan_page }}）{% endif %} →</span>{%- else -%}{{ "阅读站内全文 →" | tri: "Read full entry →", "記事全文を読む →" }}{%- endif -%}
              </a>
            </footer>
            {%- endif -%}
          </article>
          {%- endfor -%}
        </div>
      </div>
      {%- endif -%}

      {%- if era.cross_topic_resonances.size > 0 -%}
      <footer class="tp-era__resonances" aria-label="关联考证专题" data-aria-en="Related dossiers" data-aria-ja="関連テーマ考証">
        <span class="tp-era__res-label">{{ "关联考证专题：" | tri: "Related Dossiers: ", "関連テーマ考証：" }}</span>
        <div class="tp-era__res-list">
          {%- for res in era.cross_topic_resonances -%}
          {%- assign res_slug = res.topic_url | split: "/topics/" | last | remove: "/" -%}
          {%- assign res_i = ti.topics[res_slug] -%}
          <a class="tp-res-card" href="{{ res.topic_url | relative_url }}">
            <strong>{{ res.topic_title | escape | tri: res_i.en, res_i.ja }} →</strong>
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
  var getLang = function () { return typeof window.pokeamiceRefLang === "function" ? window.pokeamiceRefLang() : "zh"; };
  function syncBtn() {
    var open = btn.getAttribute("aria-pressed") === "true";
    var L = getLang();
    if (L === "en") btn.textContent = open ? "Collapse all original quotes" : "Expand all original quotes";
    else if (L === "ja") btn.textContent = open ? "原文引用をすべて閉じる" : "原文引用をすべて開く";
    else btn.textContent = open ? "收起全部原文引证" : "全部展开原文引证";
  }
  btn.addEventListener("click", function () {
    var open = btn.getAttribute("aria-pressed") !== "true";
    btn.setAttribute("aria-pressed", open ? "true" : "false");
    syncBtn();
    document.querySelectorAll("[data-orig-details]").forEach(function (d) {
      if (open) d.setAttribute("open", "");
      else d.removeAttribute("open");
    });
  });
  window.addEventListener("pokeamice:ref-lang", syncBtn);
  syncBtn();
})();
</script>

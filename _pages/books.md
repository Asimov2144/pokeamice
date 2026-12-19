---
layout: timeline
title: "书刊档案"
permalink: /books/
search: false
description: "宝可梦开发史相关的书籍、官方图鉴、攻略本、MOOK、场刊以及全站纸本杂志分期档案与站内交叉索引。"
---
{%- comment -%}
Unified print bibliography and holdings archive (/books/):
  Part I  - Curated books, monographs, official guidebooks, artbooks, mooks, pamphlets
            (_data/books_catalog.yml -> tools/build-print-archive.py -> _data/print_archive.yml)
  Part II - Print magazine issue archive aggregating all magazine scan/text posts in _posts/
            with _data/wanted.yml leads, grouped by magazine and exact issue.
In-copyright standalone books are cataloged with public bibliographic metadata, chapter outlines,
verified external library/publisher links, and cross-referenced in-site interviews only.
{%- endcomment -%}
{%- assign PA = site.data.print_archive -%}
{%- assign ST = PA.stats -%}
<div class="tl tl--hub books-hub" data-books-hub>
  <header class="library__head tl-intro">
    <p class="library__eyebrow">Key docs · 书刊档案</p>
    <h1 class="library__title">书刊档案</h1>
    <p class="library__lead">按<strong>实体出版物</strong>整理宝可梦开发史文献：前半部分收录 <b>{{ ST.books_total }}</b> 部单行本著作、官方图鉴、攻略本与 MOOK 场刊的书目档案与全站交叉引用；后半部分把站内 <b>{{ ST.magazines_total }}</b> 类纸本杂志、共 <b>{{ ST.issues_total }}</b> 期（聚合 <b>{{ ST.mag_posts }}</b> 篇扫描与译文及原刊线索）按刊物与期号归并成一册总目录。</p>
    <div class="library__stats books-stats">
      <a class="bst-scan" href="#books"><i class="bk-dot" aria-hidden="true"></i>书籍与特刊 <b>{{ ST.books_total }}</b></a>
      <a class="bst-source" href="#shelf-monographs"><i class="bk-dot" aria-hidden="true"></i>著作与行业史 <b>{{ PA.shelves[0].n }}</b></a>
      <a class="bst-biblio" href="#magazines"><i class="bk-dot" aria-hidden="true"></i>纸本杂志 <b>{{ ST.magazines_total }} 刊 · {{ ST.issues_total }} 期</b></a>
      <a class="bst-wanted" href="{{ '/wanted/' | relative_url }}"><i class="bk-dot" aria-hidden="true"></i>原刊征集 <b>{{ ST.issues_wanted | plus: ST.issues_candidate }}</b></a>
    </div>
    <p class="books-policy"><strong>收录口径：</strong>仍在著作权保护期内的商业单行本（如田尻智《新ゲームデザイン》、富泽昭仁社史等）及国立国会图书馆（NDL）个人送信受限资料，本站仅整理公开书目、目录结构、官方/图书馆查阅入口与站内既有访谈的关联索引，不搬运全书正文或扫描页图。</p>
  </header>

  <section class="books-controls" aria-label="书刊筛选与快速跳转">
    <div class="books-controls__row">
      <div class="books-filter-group" role="group" aria-label="按载体筛选">
        <button type="button" class="bk-pill is-active" data-filter-kind="all" aria-pressed="true">全部载体</button>
        <button type="button" class="bk-pill" data-filter-kind="book" aria-pressed="false">只看书籍与特刊（{{ ST.books_total }}）</button>
        <button type="button" class="bk-pill" data-filter-kind="magazine" aria-pressed="false">只看纸本杂志（{{ ST.issues_total }} 期）</button>
      </div>
      <div class="books-filter-group" role="group" aria-label="按收录状态筛选">
        <button type="button" class="bk-pill is-active" data-filter-status="all" aria-pressed="true">全部状态</button>
        <button type="button" class="bk-pill" data-filter-status="scan" aria-pressed="false">站内已收扫描</button>
        <button type="button" class="bk-pill" data-filter-status="biblio" aria-pressed="false">书目与来源索引</button>
        <button type="button" class="bk-pill" data-filter-status="wanted" aria-pressed="false">待补原刊与线索</button>
      </div>
      <label class="books-search">
        <span class="sr-only">按书名、作者、ISBN、刊物或人物过滤</span>
        <input type="search" id="booksFilterInput" placeholder="过滤书名、ISBN、作者、杂志期号或人物…" autocomplete="off">
      </label>
    </div>
    <div class="books-controls__status">
      <span id="booksFilterCount" aria-live="polite">当前显示 {{ ST.books_total }} 部书籍与 {{ ST.issues_total }} 期杂志档案</span>
      <button type="button" class="books-reset" id="booksFilterReset" hidden>重置筛选</button>
    </div>

    <nav class="books-jumps" aria-label="按书架与杂志跳转">
      <div class="books-jumps__group">
        <span class="books-jumps__label">书籍书架</span>
        {%- for sh in PA.shelves %}
        <a href="#shelf-{{ sh.key }}">{{ sh.name }} <b>{{ sh.n }}</b></a>
        {%- endfor %}
      </div>
      <div class="books-jumps__group">
        <span class="books-jumps__label">纸本杂志</span>
        {%- for m in PA.magazines %}
        <a href="#mag-{{ m.key }}">{{ m.name }} <b>{{ m.n }}</b></a>
        {%- endfor %}
      </div>
    </nav>
  </section>

  <!-- ================= PART I: BOOKS, GUIDEBOOKS & MOOKS ================= -->
  <section class="books-part" id="books" aria-labelledby="books-part-title" data-part="book">
    <header class="books-part__head">
      <p class="books-part__eyebrow">Part I · Books, Guidebooks &amp; Mooks</p>
      <h2 id="books-part-title">书籍、攻略本与特刊档案</h2>
      <p>共 <b>{{ ST.books_total }}</b> 部：站内已收扫描 <b>{{ ST.books_scan }}</b> 部、书目来源档案 <b>{{ ST.books_source }}</b> 部、公开书目与关联索引 <b>{{ ST.books_biblio }}</b> 部、待补原刊 <b>{{ ST.books_wanted }}</b> 部，共关联 <b>{{ ST.book_direct_posts }}</b> 篇直收文章与 <b>{{ ST.book_mentions }}</b> 条跨篇引述。</p>
    </header>

    {%- for sh in PA.shelves %}
    <section class="tl-era books-shelf" id="shelf-{{ sh.key }}" data-section-kind="book">
      <header class="tl-era__head">
        <p class="tl-era__range">{{ sh.en }}</p>
        <h3 class="tl-era__title">{{ sh.name }}</h3>
        <p class="tl-era__sum"><b>{{ sh.n }}</b> 部{% if sh.scan_n > 0 %} · 已收扫描 {{ sh.scan_n }} 部{% endif %}</p>
        <p class="hub-note">{{ sh.blurb }}</p>
      </header>
      <div class="books-grid">
        {%- for bk in sh.books -%}
          {%- include book-card.html book=bk -%}
        {%- endfor -%}
      </div>
    </section>
    {%- endfor %}
  </section>

  <!-- ================= PART II: PRINT MAGAZINE ISSUE ARCHIVE ================= -->
  <section class="books-part" id="magazines" aria-labelledby="mags-part-title" data-part="magazine">
    <header class="books-part__head">
      <p class="books-part__eyebrow">Part II · Print Magazines by Issue</p>
      <h2 id="mags-part-title">纸本杂志分期档案</h2>
      <p>将站内全部纸本杂志扫描翻译与 <a href="{{ '/wanted/' | relative_url }}">原刊征集</a> 线索按「杂志 → 期号」合并整理：覆盖 <b>{{ ST.magazines_total }}</b> 类刊物、<b>{{ ST.issues_total }}</b> 期（已收原刊扫描 <b>{{ ST.issues_scan }}</b> 期、有文字译文缺原刊 <b>{{ ST.issues_text }}</b> 期、书目确认征集中 <b>{{ ST.issues_wanted }}</b> 期、专题待确认 <b>{{ ST.issues_candidate }}</b> 期），同一期内的多篇访谈与特集收在同一张期号卡片下。</p>
    </header>

    {%- for m in PA.magazines %}
    <section class="tl-era mag-board{% if forloop.index > 2 %} mag-board--deferred{% endif %}" id="mag-{{ m.key }}" data-section-kind="magazine">
      <header class="tl-era__head">
        <p class="tl-era__range">{{ m.region }}{% if m.from != "" %} · {{ m.from }}{% if m.to != m.from %}–{{ m.to }}{% endif %}{% endif %}</p>
        <h3 class="tl-era__title">{{ m.name }}</h3>
        <p class="tl-era__sum"><b>{{ m.n }}</b> 期 · 已收原刊 <b>{{ m.scan_n }}</b> 期{% if m.post_n > 0 %} · 站内文章 <b>{{ m.post_n }}</b> 篇{% endif %}</p>
        <p class="hub-note">{{ m.publisher }} — {{ m.note }}</p>
      </header>
      <div class="mag-issues">
        {%- for iss in m.issues -%}
          {%- case iss.status -%}
            {%- when "scan" -%}{%- assign mst_label = "已收录原刊" -%}{%- assign mst_group = "scan" -%}
            {%- when "text" -%}{%- assign mst_label = "有文字·缺原刊" -%}{%- assign mst_group = "wanted" -%}
            {%- when "candidate" -%}{%- assign mst_label = "专题待确认" -%}{%- assign mst_group = "wanted" -%}
            {%- else -%}{%- assign mst_label = "书目确认·征集中" -%}{%- assign mst_group = "wanted" -%}
          {%- endcase -%}
          {%- capture m_search -%}{{ m.name }} {{ iss.label }} {{ iss.date }} {{ iss.wanted_title }} {{ iss.people | join: " " }} {% for p in iss.posts %}{{ p.title }} {% endfor %}{%- endcapture -%}
          <article class="mag-issue mst-{{ iss.status }}" id="issue-{{ iss.key }}" data-item-kind="magazine" data-item-status="{{ mst_group }}" data-search="{{ m_search | downcase | escape }}">
            {%- if iss.cover -%}
            <img class="mag-issue__cover" src="{{ iss.cover | relative_url }}" alt="{{ m.name }} {{ iss.label }} 封面" width="60" loading="lazy" decoding="async">
            {%- endif -%}
            <header class="mag-issue__head">
              <p class="mag-issue__meta">
                <span class="bk-badge mst-{{ iss.status }}"><i class="bk-dot" aria-hidden="true"></i>{{ mst_label }}</span>
                {%- if iss.date != "" %}<time>{{ iss.date }}</time>{% endif -%}
                {%- if iss.pages %}<span class="mag-issue__pages">pp.{{ iss.pages | remove_first: "p." | remove_first: "P." | remove_first: "pp." }}</span>{% endif -%}
              </p>
              <h4 class="mag-issue__title">{{ iss.label }}</h4>
            </header>
            <div class="mag-issue__body">
              {%- if iss.posts.size > 0 -%}
              <ul class="mag-issue__posts">
                {%- for p in iss.posts %}
                <li>
                  <a href="{{ p.url | relative_url }}">
                    <span>{{ p.title }}</span>
                    {%- if p.pages %}<small>{{ p.pages }}</small>{% endif -%}
                  </a>
                </li>
                {%- endfor %}
              </ul>
              {%- elsif iss.wanted_title -%}
              <p class="mag-issue__lead">{{ iss.wanted_title }}</p>
              {%- endif -%}
              {%- if iss.people.size > 0 -%}
              <p class="mag-issue__people">
                {%- for n in iss.people -%}
                  {%- assign mp = n | person_identity -%}
                  {%- if mp -%}<a href="{{ mp.url | relative_url }}">{% include person-name.html person=n %}</a>{%- else -%}<span>{{ n | escape }}</span>{%- endif -%}
                  {%- unless forloop.last %}<i aria-hidden="true">·</i>{% endunless -%}
                {%- endfor -%}
              </p>
              {%- endif -%}
            </div>
            {%- if iss.wanted_need and iss.wanted_id -%}
            <footer class="mag-issue__foot">
              <a href="{{ '/wanted/#' | append: iss.wanted_id | relative_url }}">查看原刊征集详情 →</a>
            </footer>
            {%- endif -%}
          </article>
        {%- endfor -%}
      </div>
    </section>
    {%- endfor %}
  </section>

  <p class="books-empty" id="booksEmpty" hidden>没有符合当前筛选条件的书目或杂志期号，请清空关键词或切换筛选状态。</p>

  <p class="tl-foot">想看按媒体机构排列的网页与纸媒专访，去 <a href="{{ '/media/' | relative_url }}">媒体专访</a>；手上有缺失的实体杂志或攻略本，去 <a href="{{ '/wanted/' | relative_url }}">原刊征集</a>；查阅剑盾之后纸本访谈逐期调查，去 <a href="{{ '/keys/pokemon-post-swsh-print-interviews/' | relative_url }}">剑盾之后的实体访谈档案</a>。</p>
</div>
<script src="{{ '/assets/js/books-archive.js' | relative_url }}" defer></script>

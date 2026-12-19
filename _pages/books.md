---
layout: timeline
title: "书刊档案"
title_en: "Books & Print Archive"
title_ja: "書籍・雑誌アーカイブ"
ref_lang: true
ref_here_en: "Books & Print Archive"
ref_here_ja: "書籍・雑誌アーカイブ"
permalink: /books/
search: false
description: "宝可梦开发史相关的书籍、官方图鉴、攻略本、MOOK、场刊以及全站纸本杂志分期档案与站内交叉索引。"
---
{%- comment -%}
Unified print bibliography and holdings archive (/books/):
  Part I  - Curated books, monographs, official guidebooks, artbooks, mooks, pamphlets
  Part II - Print magazine issue archive grouped by magazine and exact issue.
Supports built-in zh / en / ja switching (_layouts/timeline.html).
{%- endcomment -%}
{%- assign PA = site.data.print_archive -%}
{%- assign ST = PA.stats -%}
<div class="tl tl--hub books-hub" data-books-hub>
  <header class="library__head tl-intro">
    <p class="library__eyebrow">{{ "Key docs · 书刊档案" | tri: "Key Docs · Print Bibliography", "主要資料・紙媒体アーカイブ" }}</p>
    <h1 class="library__title">{{ "书刊档案" | tri: "Books & Print Archive", "書籍・雑誌アーカイブ" }}</h1>
    <p class="library__lead rl-zh">按<strong>实体出版物</strong>整理宝可梦开发史文献：前半部分收录 <b>{{ ST.books_total }}</b> 部单行本著作、官方图鉴、攻略本与 MOOK 场刊的书目档案与全站交叉引用；后半部分把站内 <b>{{ ST.magazines_total }}</b> 类纸本杂志、共 <b>{{ ST.issues_total }}</b> 期（聚合 <b>{{ ST.mag_posts }}</b> 篇扫描与译文及原刊线索）按刊物与期号归并成一册总目录。</p>
    <p class="library__lead rl-en" lang="en">Print publications chronicling Pokémon’s development: Part I catalogs <b>{{ ST.books_total }}</b> books, official guidebooks, artbooks, and mooks with full cross-references across the archive; Part II organizes <b>{{ ST.magazines_total }}</b> print magazines across <b>{{ ST.issues_total }}</b> issues (<b>{{ ST.mag_posts }}</b> archived scans/articles plus print leads).</p>
    <p class="library__lead rl-ja" lang="ja">ポケモン開発史に関わる<strong>紙媒体出版物</strong>の総合目録。前半は単行本・公式図鑑・攻略本・アートブック・MOOK 計 <b>{{ ST.books_total }}</b> 冊の書誌・相互参照、後半は <b>{{ ST.magazines_total }}</b> 誌・計 <b>{{ ST.issues_total }}</b> 号の雑誌バックナンバー（収録記事 <b>{{ ST.mag_posts }}</b> 本＋原刊手掛かり）を号別にまとめています。</p>
    <div class="library__stats books-stats">
      <a class="bst-scan" href="#books"><i class="bk-dot" aria-hidden="true"></i>{{ "书籍与特刊" | tri: "Books & Mooks", "書籍・特刊" }} <b>{{ ST.books_total }}</b></a>
      <a class="bst-source" href="#shelf-monographs"><i class="bk-dot" aria-hidden="true"></i>{{ "著作与行业史" | tri: "Monographs & History", "著作・業界史" }} <b>{{ PA.shelves[0].n }}</b></a>
      <a class="bst-biblio" href="#magazines"><i class="bk-dot" aria-hidden="true"></i>{{ "纸本杂志" | tri: "Print Magazines", "紙媒体雑誌" }} <b><span class="rl-zh">{{ ST.magazines_total }} 刊 · {{ ST.issues_total }} 期</span><span class="rl-en" lang="en">{{ ST.magazines_total }} titles · {{ ST.issues_total }} issues</span><span class="rl-ja" lang="ja">{{ ST.magazines_total }} 誌・{{ ST.issues_total }} 号</span></b></a>
      <a class="bst-wanted" href="{{ '/wanted/' | relative_url }}"><i class="bk-dot" aria-hidden="true"></i>{{ "原刊征集" | tri: "Wanted Scans", "原刊募集" }} <b>{{ ST.issues_wanted | plus: ST.issues_candidate }}</b></a>
    </div>
    <p class="books-policy rl-zh"><strong>收录口径：</strong>仍在著作权保护期内的商业单行本（如田尻智《新ゲームデザイン》、富泽昭仁社史等）及国立国会图书馆（NDL）个人送信受限资料，本站仅整理公开书目、目录结构、官方/图书馆查阅入口与站内既有访谈的关联索引，不搬运全书正文或扫描页图。</p>
    <p class="books-policy rl-en" lang="en"><strong>Editorial policy:</strong> For in-copyright commercial books (such as Satoshi Tajiri’s <i>New Game Design</i> or Akihito Tomisawa’s company history) and restricted National Diet Library holdings, this archive catalogs only public bibliographic metadata, chapter outlines, official/library links, and cross-references—never full book scans or text.</p>
    <p class="books-policy rl-ja" lang="ja"><strong>収録方針：</strong>著作権保護期間中の商業単行本（田尻智『新ゲームデザイン』、富沢昭仁著の社史など）および国立国会図書館（NDL）制限資料については、公開書誌・目次構成・公式／図書館リンク・サイト内関連記事の索引のみを掲載し、本文や全頁スキャンは転載しません。</p>
  </header>

  <section class="books-controls" aria-label="书刊筛选与快速跳转" data-aria-en="Filter & jump" data-aria-ja="絞り込み・ジャンプ">
    <div class="books-controls__row">
      <div class="books-filter-group" role="group" aria-label="按载体筛选" data-aria-en="Filter by format" data-aria-ja="媒体で絞り込み">
        <button type="button" class="bk-pill is-active" data-filter-kind="all" aria-pressed="true">{{ "全部载体" | tri: "All Formats", "すべて" }}</button>
        <button type="button" class="bk-pill" data-filter-kind="book" aria-pressed="false">{{ "只看书籍与特刊" | tri: "Books & Mooks", "書籍・特刊のみ" }}（{{ ST.books_total }}）</button>
        <button type="button" class="bk-pill" data-filter-kind="magazine" aria-pressed="false"><span class="rl-zh">只看纸本杂志（{{ ST.issues_total }} 期）</span><span class="rl-en" lang="en">Magazines ({{ ST.issues_total }} issues)</span><span class="rl-ja" lang="ja">雑誌のみ（{{ ST.issues_total }} 号）</span></button>
      </div>
      <div class="books-filter-group" role="group" aria-label="按收录状态筛选" data-aria-en="Filter by archive status" data-aria-ja="収録状態で絞り込み">
        <button type="button" class="bk-pill is-active" data-filter-status="all" aria-pressed="true">{{ "全部状态" | tri: "All Statuses", "すべての状態" }}</button>
        <button type="button" class="bk-pill" data-filter-status="scan" aria-pressed="false">{{ "站内已收扫描" | tri: "Archived Scans", "スキャン収録済" }}</button>
        <button type="button" class="bk-pill" data-filter-status="biblio" aria-pressed="false">{{ "书目与来源索引" | tri: "Bibliography & Sources", "書誌・出典索引" }}</button>
        <button type="button" class="bk-pill" data-filter-status="wanted" aria-pressed="false">{{ "待补原刊与线索" | tri: "Wanted & Leads", "原刊未収・手掛かり" }}</button>
      </div>
      <label class="books-search">
        <span class="sr-only">{{ "按书名、作者、ISBN、刊物或人物过滤" | tri: "Filter by title, author, ISBN, magazine, or person", "書名・著者・ISBN・雑誌・人物で絞り込み" }}</span>
        <input type="search" id="booksFilterInput" placeholder="过滤书名、ISBN、作者、杂志期号或人物…" data-ph-en="Filter by title, ISBN, author, issue, or person…" data-ph-ja="書名・ISBN・著者・号数・人物で絞り込み…" autocomplete="off">
      </label>
    </div>
    <div class="books-controls__status">
      <span id="booksFilterCount" aria-live="polite"><span class="rl-zh">当前显示 {{ ST.books_total }} 部书籍与 {{ ST.issues_total }} 期杂志档案</span><span class="rl-en" lang="en">Showing {{ ST.books_total }} books &amp; {{ ST.issues_total }} magazine issues</span><span class="rl-ja" lang="ja">書籍 {{ ST.books_total }} 冊・雑誌 {{ ST.issues_total }} 号を表示中</span></span>
      <button type="button" class="books-reset" id="booksFilterReset" hidden>{{ "重置筛选" | tri: "Reset filters", "絞り込みを解除" }}</button>
    </div>

    <nav class="books-jumps" aria-label="按书架与杂志跳转" data-aria-en="Jump to shelf or magazine" data-aria-ja="書架・雑誌へ移動">
      <div class="books-jumps__group">
        <span class="books-jumps__label">{{ "书籍书架" | tri: "Book Shelves", "書籍書架" }}</span>
        {%- for sh in PA.shelves %}
        {%- case sh.key -%}{%- when "monographs" -%}{%- assign sh_ja = "開発思想・伝記・業界史" -%}{%- when "guidebooks" -%}{%- assign sh_ja = "公式図鑑・攻略本・画集" -%}{%- else -%}{%- assign sh_ja = "MOOK・パンフレット・サントラ冊子" -%}{%- endcase -%}
        <a href="#shelf-{{ sh.key }}">{{ sh.name | escape | tri: sh.en, sh_ja }} <b>{{ sh.n }}</b></a>
        {%- endfor %}
      </div>
      <div class="books-jumps__group">
        <span class="books-jumps__label">{{ "纸本杂志" | tri: "Print Magazines", "紙媒体雑誌" }}</span>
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
      <h2 id="books-part-title">{{ "书籍、攻略本与特刊档案" | tri: "Books, Guidebooks & Special Issues", "書籍・攻略本・特刊アーカイブ" }}</h2>
      <p class="rl-zh">共 <b>{{ ST.books_total }}</b> 部：站内已收扫描 <b>{{ ST.books_scan }}</b> 部、书目来源档案 <b>{{ ST.books_source }}</b> 部、公开书目与关联索引 <b>{{ ST.books_biblio }}</b> 部、待补原刊 <b>{{ ST.books_wanted }}</b> 部，共关联 <b>{{ ST.book_direct_posts }}</b> 篇直收文章与 <b>{{ ST.book_mentions }}</b> 条跨篇引述。</p>
      <p class="rl-en" lang="en"><b>{{ ST.books_total }}</b> publications total: <b>{{ ST.books_scan }}</b> with archived scans, <b>{{ ST.books_source }}</b> source dossiers, <b>{{ ST.books_biblio }}</b> bibliographic indexes, and <b>{{ ST.books_wanted }}</b> wanted editions—linking <b>{{ ST.book_direct_posts }}</b> direct entries and <b>{{ ST.book_mentions }}</b> cross-article mentions.</p>
      <p class="rl-ja" lang="ja">全 <b>{{ ST.books_total }}</b> 冊：スキャン収録済 <b>{{ ST.books_scan }}</b> 冊・出典アーカイブ <b>{{ ST.books_source }}</b> 冊・書誌索引 <b>{{ ST.books_biblio }}</b> 冊・原刊募集 <b>{{ ST.books_wanted }}</b> 冊（直結記事 <b>{{ ST.book_direct_posts }}</b> 本・横断言及 <b>{{ ST.book_mentions }}</b> 件）。</p>
    </header>

    {%- for sh in PA.shelves %}
    {%- case sh.key -%}{%- when "monographs" -%}{%- assign sh_ja = "開発思想・伝記・業界史" -%}{%- when "guidebooks" -%}{%- assign sh_ja = "公式図鑑・攻略本・画集" -%}{%- else -%}{%- assign sh_ja = "MOOK・パンフレット・サントラ冊子" -%}{%- endcase -%}
    <section class="tl-era books-shelf" id="shelf-{{ sh.key }}" data-section-kind="book">
      <header class="tl-era__head">
        <p class="tl-era__range">{{ sh.en }}</p>
        <h3 class="tl-era__title">{{ sh.name | escape | tri: sh.en, sh_ja }}</h3>
        <p class="tl-era__sum"><span class="rl-zh"><b>{{ sh.n }}</b> 部{% if sh.scan_n > 0 %} · 已收扫描 {{ sh.scan_n }} 部{% endif %}</span><span class="rl-en" lang="en"><b>{{ sh.n }}</b> titles{% if sh.scan_n > 0 %} · {{ sh.scan_n }} scanned{% endif %}</span><span class="rl-ja" lang="ja"><b>{{ sh.n }}</b> 冊{% if sh.scan_n > 0 %}・スキャン収録 {{ sh.scan_n }} 冊{% endif %}</span></p>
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
      <h2 id="mags-part-title">{{ "纸本杂志分期档案" | tri: "Print Magazines by Issue", "紙媒体雑誌・号別アーカイブ" }}</h2>
      <p class="rl-zh">将站内全部纸本杂志扫描翻译与 <a href="{{ '/wanted/' | relative_url }}">原刊征集</a> 线索按「杂志 → 期号」合并整理：覆盖 <b>{{ ST.magazines_total }}</b> 类刊物、<b>{{ ST.issues_total }}</b> 期（已收原刊扫描 <b>{{ ST.issues_scan }}</b> 期、有文字译文缺原刊 <b>{{ ST.issues_text }}</b> 期、书目确认征集中 <b>{{ ST.issues_wanted }}</b> 期、专题待确认 <b>{{ ST.issues_candidate }}</b> 期），同一期内的多篇访谈与特集收在同一张期号卡片下。</p>
      <p class="rl-en" lang="en">Consolidating every archived magazine scan and <a href="{{ '/wanted/' | relative_url }}">Wanted Prints</a> lead by publication and exact issue: <b>{{ ST.magazines_total }}</b> titles across <b>{{ ST.issues_total }}</b> issues (<b>{{ ST.issues_scan }}</b> scanned, <b>{{ ST.issues_text }}</b> text-only, <b>{{ ST.issues_wanted }}</b> confirmed wanted, <b>{{ ST.issues_candidate }}</b> candidate leads).</p>
      <p class="rl-ja" lang="ja">サイト内の雑誌スキャン記事と<a href="{{ '/wanted/' | relative_url }}">原刊募集</a>リストを「雑誌→号」単位で統合。<b>{{ ST.magazines_total }}</b> 誌・<b>{{ ST.issues_total }}</b> 号（原刊スキャン収録 <b>{{ ST.issues_scan }}</b> 号・本文のみ <b>{{ ST.issues_text }}</b> 号・募集中 <b>{{ ST.issues_wanted }}</b> 号・候補 <b>{{ ST.issues_candidate }}</b> 号）を網羅しています。</p>
    </header>

    {%- for m in PA.magazines %}
    {%- case m.region -%}{%- when "日本" -%}{%- assign mr_en = "Japan" -%}{%- assign mr_ja = "日本" -%}{%- when "海外" -%}{%- assign mr_en = "Overseas" -%}{%- assign mr_ja = "海外" -%}{%- else -%}{%- assign mr_en = "Other" -%}{%- assign mr_ja = "その他" -%}{%- endcase -%}
    <section class="tl-era mag-board{% if forloop.index > 2 %} mag-board--deferred{% endif %}" id="mag-{{ m.key }}" data-section-kind="magazine">
      <header class="tl-era__head">
        <p class="tl-era__range">{{ m.region | escape | tri: mr_en, mr_ja }}{% if m.from != "" %} · {{ m.from }}{% if m.to != m.from %}–{{ m.to }}{% endif %}{% endif %}</p>
        <h3 class="tl-era__title">{{ m.name }}</h3>
        <p class="tl-era__sum"><span class="rl-zh"><b>{{ m.n }}</b> 期 · 已收原刊 <b>{{ m.scan_n }}</b> 期{% if m.post_n > 0 %} · 站内文章 <b>{{ m.post_n }}</b> 篇{% endif %}</span><span class="rl-en" lang="en"><b>{{ m.n }}</b> issues · <b>{{ m.scan_n }}</b> scanned{% if m.post_n > 0 %} · <b>{{ m.post_n }}</b> entries{% endif %}</span><span class="rl-ja" lang="ja"><b>{{ m.n }}</b> 号・原刊収録 <b>{{ m.scan_n }}</b> 号{% if m.post_n > 0 %}・記事 <b>{{ m.post_n }}</b> 本{% endif %}</span></p>
        <p class="hub-note">{{ m.publisher }} — {{ m.note }}</p>
      </header>
      <div class="mag-issues">
        {%- for iss in m.issues -%}
          {%- case iss.status -%}
            {%- when "scan" -%}{%- assign mst_label = "已收录原刊" -%}{%- assign mst_en = "Scan Archived" -%}{%- assign mst_ja = "原刊収録済" -%}{%- assign mst_group = "scan" -%}
            {%- when "text" -%}{%- assign mst_label = "有文字·缺原刊" -%}{%- assign mst_en = "Text Only (No Scan)" -%}{%- assign mst_ja = "本文あり・原刊未収" -%}{%- assign mst_group = "wanted" -%}
            {%- when "candidate" -%}{%- assign mst_label = "专题待确认" -%}{%- assign mst_en = "Unverified Lead" -%}{%- assign mst_ja = "特集未確認" -%}{%- assign mst_group = "wanted" -%}
            {%- else -%}{%- assign mst_label = "书目确认·征集中" -%}{%- assign mst_en = "Confirmed · Wanted" -%}{%- assign mst_ja = "書誌確認・募集中" -%}{%- assign mst_group = "wanted" -%}
          {%- endcase -%}
          {%- capture m_search -%}{{ m.name }} {{ iss.label }} {{ iss.date }} {{ iss.wanted_title }} {{ iss.people | join: " " }} {% for p in iss.posts %}{{ p.title }} {% endfor %}{%- endcapture -%}
          <article class="mag-issue mst-{{ iss.status }}" id="issue-{{ iss.key }}" data-item-kind="magazine" data-item-status="{{ mst_group }}" data-search="{{ m_search | downcase | escape }}">
            {%- if iss.cover -%}
            <img class="mag-issue__cover" src="{{ iss.cover | relative_url }}" alt="{{ m.name }} {{ iss.label }}" width="60" loading="lazy" decoding="async">
            {%- endif -%}
            <header class="mag-issue__head">
              <p class="mag-issue__meta">
                <span class="bk-badge mst-{{ iss.status }}"><i class="bk-dot" aria-hidden="true"></i>{{ mst_label | tri: mst_en, mst_ja }}</span>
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
                  {%- if mp -%}<a href="{{ mp.url | relative_url }}"><span class="rl-zh">{% include person-name.html person=n %}</span><span class="rl-en" lang="en">{{ mp.name_en | default: mp.name | default: n | escape }}</span><span class="rl-ja" lang="ja">{{ mp.name_ja | default: mp.name | default: n | escape }}</span></a>{%- else -%}<span>{{ n | escape }}</span>{%- endif -%}
                  {%- unless forloop.last %}<i aria-hidden="true">·</i>{% endunless -%}
                {%- endfor -%}
              </p>
              {%- endif -%}
            </div>
            {%- if iss.wanted_need and iss.wanted_id -%}
            <footer class="mag-issue__foot">
              <a href="{{ '/wanted/#' | append: iss.wanted_id | relative_url }}">{{ "查看原刊征集详情 →" | tri: "View wanted print details →", "原刊募集の詳細を見る →" }}</a>
            </footer>
            {%- endif -%}
          </article>
        {%- endfor -%}
      </div>
    </section>
    {%- endfor %}
  </section>

  <p class="books-empty" id="booksEmpty" hidden>{{ "没有符合当前筛选条件的书目或杂志期号，请清空关键词或切换筛选状态。" | tri: "No books or magazine issues match the current filter. Clear the search box or reset filters.", "条件に一致する書籍・雑誌号がありません。キーワードを消去するか絞り込みを解除してください。" }}</p>

  <p class="tl-foot rl-zh">想看按媒体机构排列的网页与纸媒专访，去 <a href="{{ '/media/' | relative_url }}">媒体专访</a>；手上有缺失的实体杂志或攻略本，去 <a href="{{ '/wanted/' | relative_url }}">原刊征集</a>；查阅剑盾之后纸本访谈逐期调查，去 <a href="{{ '/keys/pokemon-post-swsh-print-interviews/' | relative_url }}">剑盾之后的实体访谈档案</a>。</p>
  <p class="tl-foot rl-en" lang="en">Browse web &amp; print interviews by outlet on <a href="{{ '/media/' | relative_url }}">Press Interviews</a>, check missing print leads on <a href="{{ '/wanted/' | relative_url }}">Wanted Prints</a>, or explore the post-Sword &amp; Shield print survey <a href="{{ '/keys/pokemon-post-swsh-print-interviews/' | relative_url }}">here</a>.</p>
  <p class="tl-foot rl-ja" lang="ja">媒体別のインタビューは<a href="{{ '/media/' | relative_url }}">メディア別インタビュー</a>、未収の紙媒体情報は<a href="{{ '/wanted/' | relative_url }}">原刊募集</a>、剣盾以降の紙面インタビュー調査は<a href="{{ '/keys/pokemon-post-swsh-print-interviews/' | relative_url }}">こちら</a>をご覧ください。</p>
</div>
<script src="{{ '/assets/js/books-archive.js' | relative_url }}" defer></script>

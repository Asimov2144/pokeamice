---
layout: timeline
title: "按游戏读"
title_en: "Browse by Game"
title_ja: "ゲーム別に読む"
ref_lang: true
ref_here_en: "By Game"
ref_here_ja: "ゲーム別に読む"
permalink: /games/
search: false
---
{%- comment -%}
The library by game: the works of the series in the order they came out, by generation, each with
how many documents talk about it, what kind, and three to read first. The numbers and the picks are
baked into _data/hubs.yml by tools/build-hubs.py. Supports built-in zh / en / ja switching.
{%- endcomment -%}
{% assign gm = site.data.hubs.games %}
<div class="tl tl--hub tl--games">
  <header class="library__head tl-intro">
    <p class="library__eyebrow">{{ "Key docs · 横切专题" | tri: "Key Docs · Cross-Cutting Hub", "主要資料・作品別ガイド" }}</p>
    <h1 class="library__title">{{ "按游戏读" | tri: "Browse by Game", "ゲーム別に読む" }}</h1>
    <p class="library__lead rl-zh">想知道某一作是怎么做出来的：<b>{{ gm.n }}</b> 部作品按发售顺序排开，每部列出谈到它的访谈、杂志扫描和文章的数量，再挑三篇先读。一篇文献可以同时谈几部作品，所以各作的数字加起来比 <b>{{ gm.docs }}</b> 大。</p>
    <p class="library__lead rl-en" lang="en">Want to know how a specific title was made? <b>{{ gm.n }}</b> works ordered chronologically by release, showing interview, magazine scan, and article counts plus three recommended reads per game (totals overlap across multi-game interviews beyond <b>{{ gm.docs }}</b> unique documents).</p>
    <p class="library__lead rl-ja" lang="ja">特定のタイトルがどう作られたのかを追うための作品別ガイド。全 <b>{{ gm.n }}</b> 作品を発売順に並べ、言及のあるインタビュー・雑誌スキャン・記事数とおすすめ3本をまとめています（複数作品を扱う記事があるため合計は <b>{{ gm.docs }}</b> 本を上回ります）。</p>
    <div class="tl-chips hub-top">
      <span class="tl-chips__label">{{ "谈得最多" | tri: "Most discussed", "言及が多い作品" }}</span>
      {% for t in gm.top %}{% assign tw = site.data.works | where: "name", t.name | first %}{% assign t_zh = t.name | remove_first: "宝可梦 " %}{% assign t_en = tw.name_en | default: t.name %}{% assign t_ja = tw.name_ja | default: t_en %}<a class="tl-game" href="#{{ t.id }}">{% if t.icon %}<img src="{{ t.icon | relative_url }}" alt="" width="20" height="20" loading="lazy">{% if t.icon2 %}<img src="{{ t.icon2 | relative_url }}" alt="" width="20" height="20" loading="lazy">{% endif %}{% endif %}<span>{{ t_zh | escape | tri: t_en, t_ja }}</span> <b>{{ t.docs }}</b></a>{% endfor %}
    </div>
  </header>

  <nav class="tl-eranav" aria-label="按世代跳转" data-aria-en="Jump by generation" data-aria-ja="世代別に移動">
    {% for g in gm.groups %}
    {%- case g.key -%}
      {%- when "g1" -%}{%- assign gl_en = "Generation I" -%}{%- assign gl_ja = "第1世代" -%}{%- assign gs_en = "Red, Green, Blue & Yellow" -%}{%- assign gs_ja = "赤・緑・青・ピカチュウ" -%}
      {%- when "g2" -%}{%- assign gl_en = "Generation II" -%}{%- assign gl_ja = "第2世代" -%}{%- assign gs_en = "Gold, Silver & Crystal" -%}{%- assign gs_ja = "金・銀・クリスタル" -%}
      {%- when "g3" -%}{%- assign gl_en = "Generation III" -%}{%- assign gl_ja = "第3世代" -%}{%- assign gs_en = "Ruby, Sapphire, Emerald & FRLG" -%}{%- assign gs_ja = "ルビー・サファイア・エメラルド・FRLG" -%}
      {%- when "g4" -%}{%- assign gl_en = "Generation IV" -%}{%- assign gl_ja = "第4世代" -%}{%- assign gs_en = "Diamond, Pearl, Platinum & HGSS" -%}{%- assign gs_ja = "ダイヤモンド・パール〜HGSS" -%}
      {%- when "g5" -%}{%- assign gl_en = "Generation V" -%}{%- assign gl_ja = "第5世代" -%}{%- assign gs_en = "Black, White & B2W2" -%}{%- assign gs_ja = "ブラック・ホワイト・B2W2" -%}
      {%- when "g6" -%}{%- assign gl_en = "Generation VI" -%}{%- assign gl_ja = "第6世代" -%}{%- assign gs_en = "X, Y & ORAS (3D Era)" -%}{%- assign gs_ja = "X・Y・ORAS（3D化）" -%}
      {%- when "g7" -%}{%- assign gl_en = "Generation VII" -%}{%- assign gl_ja = "第7世代" -%}{%- assign gs_en = "Sun, Moon, USUM & Let’s Go" -%}{%- assign gs_ja = "サン・ムーン・USUM・ピカブイ" -%}
      {%- when "g8" -%}{%- assign gl_en = "Generation VIII" -%}{%- assign gl_ja = "第8世代" -%}{%- assign gs_en = "Sword, Shield, BDSP & Legends: Arceus" -%}{%- assign gs_ja = "剣・盾・BDSP・レジェンズ アルセウス" -%}
      {%- when "g9" -%}{%- assign gl_en = "Generation IX" -%}{%- assign gl_ja = "第9世代" -%}{%- assign gs_en = "Scarlet, Violet & Legends: Z-A" -%}{%- assign gs_ja = "スカーレット・バイオレット・Z-A" -%}
      {%- when "mobile" -%}{%- assign gl_en = "Mobile & TCG" -%}{%- assign gl_ja = "スマホ・TCG" -%}{%- assign gs_en = "Pokémon GO, TCG, HOME, Sleep & Champions" -%}{%- assign gs_ja = "Pokémon GO・カード・HOME・Sleep・Champions" -%}
      {%- when "spin" -%}{%- assign gl_en = "Spin-offs" -%}{%- assign gl_ja = "外伝・スピンオフ" -%}{%- assign gs_en = "Mystery Dungeon, Stadium, Ranger, Pokkén, Pokopia & more" -%}{%- assign gs_ja = "不思議のダンジョン・スタジアム・レンジャー・ポッ拳・Pokopia 等" -%}
      {%- when "anime" -%}{%- assign gl_en = "Anime & Films" -%}{%- assign gl_ja = "アニメ・映画" -%}{%- assign gs_en = "TV Anime & Theatrical Movies" -%}{%- assign gs_ja = "TVアニメ・劇場版シリーズ" -%}
      {%- else -%}{%- assign gl_en = g.label -%}{%- assign gl_ja = g.label -%}{%- assign gs_en = g.sub -%}{%- assign gs_ja = g.sub -%}
    {%- endcase -%}
    <a href="#grp-{{ g.key }}"><b>{{ g.label | escape | tri: gl_en, gl_ja }}</b><span>{% if g.from %}{{ g.from }}{% if g.to != g.from %}–{{ g.to }}{% endif %} · {% endif %}{{ g.docs }} {{ "篇" | tri: "docs", "件" }}</span></a>{% endfor %}
  </nav>

  {% for g in gm.groups %}
  {%- case g.key -%}
    {%- when "g1" -%}{%- assign gl_en = "Generation I" -%}{%- assign gl_ja = "第1世代" -%}{%- assign gs_en = "Red, Green, Blue & Yellow" -%}{%- assign gs_ja = "赤・緑・青・ピカチュウ" -%}
    {%- when "g2" -%}{%- assign gl_en = "Generation II" -%}{%- assign gl_ja = "第2世代" -%}{%- assign gs_en = "Gold, Silver & Crystal" -%}{%- assign gs_ja = "金・銀・クリスタル" -%}
    {%- when "g3" -%}{%- assign gl_en = "Generation III" -%}{%- assign gl_ja = "第3世代" -%}{%- assign gs_en = "Ruby, Sapphire, Emerald & FRLG" -%}{%- assign gs_ja = "ルビー・サファイア・エメラルド・FRLG" -%}
    {%- when "g4" -%}{%- assign gl_en = "Generation IV" -%}{%- assign gl_ja = "第4世代" -%}{%- assign gs_en = "Diamond, Pearl, Platinum & HGSS" -%}{%- assign gs_ja = "ダイヤモンド・パール〜HGSS" -%}
    {%- when "g5" -%}{%- assign gl_en = "Generation V" -%}{%- assign gl_ja = "第5世代" -%}{%- assign gs_en = "Black, White & B2W2" -%}{%- assign gs_ja = "ブラック・ホワイト・B2W2" -%}
    {%- when "g6" -%}{%- assign gl_en = "Generation VI" -%}{%- assign gl_ja = "第6世代" -%}{%- assign gs_en = "X, Y & ORAS (3D Era)" -%}{%- assign gs_ja = "X・Y・ORAS（3D化）" -%}
    {%- when "g7" -%}{%- assign gl_en = "Generation VII" -%}{%- assign gl_ja = "第7世代" -%}{%- assign gs_en = "Sun, Moon, USUM & Let’s Go" -%}{%- assign gs_ja = "サン・ムーン・USUM・ピカブイ" -%}
    {%- when "g8" -%}{%- assign gl_en = "Generation VIII" -%}{%- assign gl_ja = "第8世代" -%}{%- assign gs_en = "Sword, Shield, BDSP & Legends: Arceus" -%}{%- assign gs_ja = "剣・盾・BDSP・レジェンズ アルセウス" -%}
    {%- when "g9" -%}{%- assign gl_en = "Generation IX" -%}{%- assign gl_ja = "第9世代" -%}{%- assign gs_en = "Scarlet, Violet & Legends: Z-A" -%}{%- assign gs_ja = "スカーレット・バイオレット・Z-A" -%}
    {%- when "mobile" -%}{%- assign gl_en = "Mobile & TCG" -%}{%- assign gl_ja = "スマホ・TCG" -%}{%- assign gs_en = "Pokémon GO, TCG, HOME, Sleep & Champions" -%}{%- assign gs_ja = "Pokémon GO・カード・HOME・Sleep・Champions" -%}
    {%- when "spin" -%}{%- assign gl_en = "Spin-offs" -%}{%- assign gl_ja = "外伝・スピンオフ" -%}{%- assign gs_en = "Mystery Dungeon, Stadium, Ranger, Pokkén, Pokopia & more" -%}{%- assign gs_ja = "不思議のダンジョン・スタジアム・レンジャー・ポッ拳・Pokopia 等" -%}
    {%- when "anime" -%}{%- assign gl_en = "Anime & Films" -%}{%- assign gl_ja = "アニメ・映画" -%}{%- assign gs_en = "TV Anime & Theatrical Movies" -%}{%- assign gs_ja = "TVアニメ・劇場版シリーズ" -%}
    {%- else -%}{%- assign gl_en = g.label -%}{%- assign gl_ja = g.label -%}{%- assign gs_en = g.sub -%}{%- assign gs_ja = g.sub -%}
  {%- endcase -%}
  <section class="tl-era" id="grp-{{ g.key }}">
    <header class="tl-era__head">
      {% if g.from %}<p class="tl-era__range">{{ g.from }}{% if g.to != g.from %} – {{ g.to }}{% endif %}</p>{% endif %}
      <h2 class="tl-era__title">{{ g.label | escape | tri: gl_en, gl_ja }}</h2>
      <p class="hub-note">{{ g.sub | escape | tri: gs_en, gs_ja }}</p>
      <p class="tl-era__sum"><b>{{ g.docs }}</b> {{ "篇文献" | tri: "documents", "件の文献" }}</p>
      {% if g.people.size > 0 %}
      <div class="tl-chips tl-era__people"><span class="tl-chips__label">{{ "谈得最多" | tri: "Top voices", "主な発言者" }}</span>{% for p in g.people %}{% assign pid = p.slug | person_identity %}<a class="tl-chip" href="{{ '/people/' | append: p.slug | append: '/' | relative_url }}"><span class="rl-zh">{% include person-name.html person=p.slug %}</span><span class="rl-en" lang="en">{{ pid.name_en | default: pid.name | default: p.slug | escape }}</span><span class="rl-ja" lang="ja">{{ pid.name_ja | default: pid.name | default: p.slug | escape }}</span> <b>{{ p.n }}</b></a>{% endfor %}</div>
      {% endif %}
    </header>
    <div class="hub-games">
      {% for c in g.games %}
      {%- assign cw = site.data.works | where: "name", c.name | first -%}
      {%- assign cg_m = nil -%}{%- if c.credits -%}{%- assign cg_m = site.data.credits_games | where: "slug", c.credits | first -%}{%- endif -%}
      {%- assign c_zh = c.name | remove_first: "宝可梦 " -%}
      {%- assign c_en = cw.name_en | default: cg_m.title | default: c.name -%}
      {%- assign c_ja = cw.name_ja | default: cg_m.title_ja | default: c_en -%}
      <article class="hub-game" id="{{ c.id }}"{% if c.color %} style="--hg-c: {{ c.color }}; --hg-c2: {{ c.color2 | default: c.color }}"{% endif %}>
        <header class="hub-game__head">
          <span class="hub-game__icons">{% if c.icon %}<img src="{{ c.icon | relative_url }}" alt="" width="40" height="40" loading="lazy">{% if c.icon2 %}<img src="{{ c.icon2 | relative_url }}" alt="" width="40" height="40" loading="lazy">{% endif %}{% else %}<i class="tl-game__dot"></i>{% endif %}</span>
          <div class="hub-game__title">
            <h3>{{ c_zh | escape | tri: c_en, c_ja }}</h3>
            <p>{% if c.year %}{{ c.year }} · {% endif %}<b>{{ c.docs }}</b> {{ "篇文献" | tri: "docs", "件" }}{% if c.span and c.span[0] != c.span[1] %} · {{ c.span[0] }}–{{ c.span[1] }}{% endif %}</p>
          </div>
        </header>
        <p class="hub-game__kinds">
          {% if c.kinds.interview > 0 %}<span class="is-interview"><i class="tl-dot"></i>{{ "访谈" | tri: "Interviews", "インタビュー" }} <b>{{ c.kinds.interview }}</b></span>{% endif %}
          {% if c.kinds.scan > 0 %}<span class="is-scan"><i class="tl-dot"></i>{{ "扫描" | tri: "Scans", "スキャン" }} <b>{{ c.kinds.scan }}</b></span>{% endif %}
          {% if c.kinds.topic > 0 %}<span class="is-topic"><i class="tl-dot"></i>{{ "专题" | tri: "Features", "特集" }} <b>{{ c.kinds.topic }}</b></span>{% endif %}
          {% if c.kinds.article > 0 %}<span class="is-article"><i class="tl-dot"></i>{{ "文章" | tri: "Articles", "記事" }} <b>{{ c.kinds.article }}</b></span>{% endif %}
          {% if c.blogs > 0 %}<span class="is-stream"><i class="tl-dot"></i>{{ "博客提到" | tri: "Blogs", "ブログ言及" }} <b>{{ c.blogs }}</b></span>{% endif %}
        </p>
        {% if c.picks.size > 0 %}
        <ol class="hub-game__picks">
          {% for pk in c.picks %}
          <li class="is-{{ pk.kind }}"><a href="{{ pk.url | relative_url }}"><small>{{ pk.date | slice: 0, 4 }}{% if pk.pub != "" %} · {{ pk.pub }}{% endif %}</small><span>{{ pk.title }}</span></a></li>
          {% endfor %}
        </ol>
        {% endif %}
        <footer class="hub-game__foot">
          <a href="{{ '/search/' | relative_url }}?work={{ c.name | url_encode }}"><span class="rl-zh">在检索里看全部 {{ c.docs | plus: c.blogs }} 篇 →</span><span class="rl-en" lang="en">View all {{ c.docs | plus: c.blogs }} in Search →</span><span class="rl-ja" lang="ja">全 {{ c.docs | plus: c.blogs }} 件を検索で見る →</span></a>
          {% if c.credits %}<a href="{{ '/credits/' | append: c.credits | append: '/' | relative_url }}">{{ "制作名单" | tri: "Staff Credits", "スタッフクレジット" }}</a>{% endif %}
        </footer>
      </article>
      {% endfor %}
    </div>
  </section>
  {% endfor %}

  <p class="tl-foot rl-zh">“文献”指访谈翻译、杂志扫描、官方专题和文章，不含 Game Freak 的博客。同一部电影在数据里有几个名字（例如《超梦的逆袭》），这里合在一起数。想看海外媒体怎么谈这些作品，去 <a href="{{ '/media/' | relative_url }}">媒体专访</a>。</p>
  <p class="tl-foot rl-en" lang="en">“Documents” include translated interviews, magazine scans, official features, and articles (Game Freak blog posts are counted separately). Alternate titles for the same film are merged here. To browse by publication, visit <a href="{{ '/media/' | relative_url }}">Press Interviews</a>.</p>
  <p class="tl-foot rl-ja" lang="ja">「文献」はインタビュー翻訳・雑誌スキャン・公式特集・記事を含み、ゲームフリークのブログは別集計としています。媒体別に探す場合は<a href="{{ '/media/' | relative_url }}">メディア別インタビュー</a>をご覧ください。</p>
</div>

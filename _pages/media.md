---
layout: timeline
title: "媒体专访"
title_en: "Press Interviews"
title_ja: "メディア別インタビュー"
ref_lang: true
ref_here_en: "Press Interviews"
ref_here_ja: "メディア別インタビュー"
permalink: /media/
search: false
description: "日本和海外的游戏媒体做的宝可梦主创访谈，每家大媒体一个板块：Nintendo DREAM、Fami通、任天堂 NOM、電撃、4Gamer、Game Informer、IGN、GameSpot、Polygon、Eurogamer 等。"
---
{%- comment -%}
The interviews that the press ran, Japanese and foreign, one board per outlet. Which post belongs to which
outlet is decided once in tools/build-hubs.py (JP_OUTLETS, OUTLETS) and baked into _data/hubs.yml (media).
/overseas/ is a redirect to #overseas. Supports built-in zh / en / ja switching.
{%- endcomment -%}
{%- assign md = site.data.hubs.media -%}
{%- assign sides = "japan,overseas" | split: "," -%}
<div class="tl tl--hub tl--media">
  <header class="library__head tl-intro">
    <p class="library__eyebrow">{{ "Key docs · 横切专题" | tri: "Key Docs · Cross-Cutting Hub", "主要資料・媒体別ガイド" }}</p>
    <h1 class="library__title">{{ "媒体专访" | tri: "Press Interviews", "メディア別インタビュー" }}</h1>
    <p class="library__lead rl-zh">游戏媒体做的宝可梦主创访谈：<b>{{ md.total }}</b> 篇，日本媒体 <b>{{ md.japan.n }}</b> 篇、海外媒体 <b>{{ md.overseas.n }}</b> 篇。每家大媒体一个板块，篇数少的几家合在每边最后一块。官方渠道（社长问、官网专题、招聘访谈）不在这里，在首页的专题图块里。</p>
    <p class="library__lead rl-en" lang="en">Press-conducted interviews with Pokémon creators: <b>{{ md.total }}</b> entries across Japanese press (<b>{{ md.japan.n }}</b>) and overseas press (<b>{{ md.overseas.n }}</b>), grouped into one board per major outlet. First-party channels (Iwata Asks, official site features, recruitment talks) live on the home shelf.</p>
    <p class="library__lead rl-ja" lang="ja">ゲーム・専門メディアによるポケモン開発者インタビュー計 <b>{{ md.total }}</b> 本（日本メディア <b>{{ md.japan.n }}</b> 本・海外メディア <b>{{ md.overseas.n }}</b> 本）を媒体別に整理。公式企画（社長が訊く・採用インタビュー等）はトップページの特集タイルに収録しています。</p>
    <div class="library__stats">
      <a class="is-interview" href="#japan"><i class="tl-dot"></i>{{ "日本媒体" | tri: "Japanese Press", "日本メディア" }} <b>{{ md.japan.n }}</b></a>
      <a class="is-interview" href="#overseas"><i class="tl-dot"></i>{{ "海外媒体" | tri: "Overseas Press", "海外メディア" }} <b>{{ md.overseas.n }}</b></a>
    </div>
  </header>

  <nav class="tl-bar media-bar" aria-label="跳到一家媒体" data-aria-en="Jump to outlet" data-aria-ja="媒体へ移動">
    {%- for side in sides -%}{%- assign sd = md[side] %}
    <div class="tl-filters">
      <span class="media-bar__label">{% if side == "japan" %}{{ "日本" | tri: "Japan", "日本" }}{% else %}{{ "海外" | tri: "Overseas", "海外" }}{% endif %}</span>
      {% for b in sd.boards %}<a href="#o-{{ b.key }}">{{ b.name }}<b>{{ b.n }}</b></a>{% endfor %}
      {% if sd.rest.n > 0 %}<a href="#o-{{ side }}-rest">{{ "其他" | tri: "Other", "その他" }}<b>{{ sd.rest.n }}</b></a>{% endif %}
    </div>
    {%- endfor %}
  </nav>

  {% for side in sides %}{% assign sd = md[side] %}
  <section class="media-side" id="{{ side }}">
    <h2 class="media-side__title">{% if side == "japan" %}{{ "日本媒体" | tri: "Japanese Press", "日本メディア" }}{% else %}{{ "海外媒体" | tri: "Overseas Press", "海外メディア" }}{% endif %} <small><span class="rl-zh">{{ sd.n }} 篇 · {{ sd.outlets }} 家 · {{ sd.from }}–{{ sd.to }}</span><span class="rl-en" lang="en">{{ sd.n }} interviews · {{ sd.outlets }} outlets · {{ sd.from }}–{{ sd.to }}</span><span class="rl-ja" lang="ja">{{ sd.n }} 本・{{ sd.outlets }} 媒体・{{ sd.from }}–{{ sd.to }}</span></small></h2>
    {% for b in sd.boards %}
    <section class="tl-era hub-board" id="o-{{ b.key }}">
      <header class="tl-era__head">
        <p class="tl-era__range">{{ b.from }}{% if b.to != b.from %} – {{ b.to }}{% endif %}</p>
        <h3 class="tl-era__title">{{ b.name }}</h3>
        <p class="tl-era__sum"><b>{{ b.n }}</b> {{ "篇" | tri: "interviews", "本" }}</p>
        {% if b.blurb != "" %}<p class="hub-note">{{ b.blurb }}</p>{% endif %}
      </header>
      <div class="tl-picks hub-picks">
        {% for it in b.items %}{% include hub-pick.html it=it %}{% endfor %}
      </div>
    </section>
    {% endfor %}
    {% if sd.rest.n > 0 %}
    <section class="tl-era hub-board" id="o-{{ side }}-rest">
      <header class="tl-era__head">
        <p class="tl-era__range">&nbsp;</p>
        <h3 class="tl-era__title">{% if side == "japan" %}{{ "其他日本媒体" | tri: "Other Japanese Outlets", "その他の日本メディア" }}{% else %}{{ "其他海外媒体" | tri: "Other Overseas Outlets", "その他の海外メディア" }}{% endif %}</h3>
        <p class="tl-era__sum"><b>{{ sd.rest.n }}</b> {{ "篇" | tri: "interviews", "本" }} · {{ sd.rest.outlets.size }} {{ "家" | tri: "outlets", "媒体" }}</p>
        <div class="tl-chips">{% for o in sd.rest.outlets %}<span class="tl-chip">{{ o.name }} <b>{{ o.n }}</b></span>{% endfor %}</div>
      </header>
      <div class="tl-picks hub-picks">
        {% for it in sd.rest.items %}{% include hub-pick.html it=it %}{% endfor %}
      </div>
    </section>
    {% endif %}
  </section>
  {% endfor %}

  <p class="tl-foot rl-zh">只收媒体自己做的采访。英文粉丝站 GlitterBerri 转译的日本杂志不算海外媒体；想按作品看，去<a href="{{ '/games/' | relative_url }}">按游戏读</a>，想按年份看，去<a href="{{ '/timeline/' | relative_url }}">资料时间线</a>。</p>
  <p class="tl-foot rl-en" lang="en">Includes only original press interviews (fan re-translations of Japanese magazines stay under their Japanese publications). You can also browse <a href="{{ '/games/' | relative_url }}">by game</a> or <a href="{{ '/timeline/' | relative_url }}">by year on the Timeline</a>.</p>
  <p class="tl-foot rl-ja" lang="ja">各メディア独自の取材記事のみを掲載しています。作品別に見る場合は<a href="{{ '/games/' | relative_url }}">ゲーム別に読む</a>、年代順に見る場合は<a href="{{ '/timeline/' | relative_url }}">資料年表</a>をご覧ください。</p>
</div>

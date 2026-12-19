/* the sample's own small catalogue: facets, search, outlet, sort, shuffle, masonry (catalogue.js does this on the site) */
(function () {
  var list = document.getElementById("list"), all = [].slice.call(list.children), order = all.slice(), pick = {}, shown = 36;
  var $ = function (s) { return document.getElementById(s); };
  function masonry() {
    var cols = getComputedStyle(list).gridTemplateColumns.split(" ").length;
    list.classList.toggle("is-masonry", cols > 1);
    all.forEach(function (c) { c.style.gridRowEnd = ""; });
    if (cols > 1) [].forEach.call(list.children, function (c) { c.style.gridRowEnd = "span " + Math.ceil((c.getBoundingClientRect().height + 8) / 4); });
  }
  function has(c, k, v) { return (c.getAttribute("data-" + k) || "").split("|").indexOf(v) >= 0; }
  function draw() {
    var q = $("q").value.trim().toLowerCase(), src = $("src").value;
    var hit = order.filter(function (c) {
      return Object.keys(pick).every(function (k) { return !pick[k] || has(c, k, pick[k]); }) && (!src || has(c, "src", src)) &&
        (!q || (c.textContent + " " + c.getAttribute("data-work")).toLowerCase().indexOf(q) >= 0);
    });
    list.textContent = "";
    hit.slice(0, shown).forEach(function (c) { list.appendChild(c); });
    $("more").hidden = hit.length <= shown;
    $("st").textContent = LH.status.replace("{n}", Math.min(shown, hit.length)).replace("{t}", hit.length);
    [].forEach.call(document.querySelectorAll("[data-dim]"), function (b) { var on = pick[b.dataset.dim] === b.dataset.value; b.setAttribute("aria-pressed", on); b.classList.toggle("is-active", on); });
    [].forEach.call(document.querySelectorAll("[data-val]"), function (s) { var v = pick[s.dataset.val]; var b = v && document.querySelector('[data-dim="' + s.dataset.val + '"][data-value="' + CSS.escape(v) + '"]'); s.textContent = v ? (b && b.dataset.dim !== "year" ? (b.querySelector("span") || b.firstChild).textContent.trim() : v) : ""; });
    masonry();
  }
  function sort() {
    var m = +$("sort").value, d = function (c) { return c.querySelector(".search-result-card__facts span").textContent; };
    order = all.slice();
    if (m) order.sort(function (a, b) { return m === 3 ? a.querySelector("h2").textContent.localeCompare(b.querySelector("h2").textContent) : (m === 1 ? -1 : 1) * d(a).localeCompare(d(b)); });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("button"), a = e.target.closest('a[href="#"]'), l = e.target.closest(".lang-sw a");
    if (l && l.lang !== "zh-CN") { e.preventDefault(); location.href = location.href.replace(/(en|ja)\.html.*$/, l.lang + ".html"); return; }
    if (a) e.preventDefault();
    if (!b) return;
    if (b.classList.contains("greedy-nav__toggle")) { b.classList.toggle("close"); document.querySelector(".hidden-links").classList.toggle("hidden"); }
    else if (b.dataset.dim) { pick[b.dataset.dim] = pick[b.dataset.dim] === b.dataset.value ? "" : b.dataset.value; if (b.closest("details")) b.closest("details").open = false; shown = 36; draw(); }
    else if ("shuffle" in b.dataset) { order.sort(function () { return Math.random() - 0.5; }); draw(); }
    else if ("clear" in b.dataset) { pick = {}; $("q").value = ""; $("src").value = ""; sort(); draw(); }
    else if (b.id === "more") { shown += 36; draw(); }
  });
  $("q").addEventListener("input", draw); $("src").addEventListener("change", draw);
  $("sort").addEventListener("change", function () { sort(); draw(); });
  window.addEventListener("resize", masonry); list.addEventListener("load", masonry, true); document.fonts.ready.then(masonry);
  if (innerWidth <= 900) document.querySelector(".front__rail-fold").open = false;
  draw();
})();

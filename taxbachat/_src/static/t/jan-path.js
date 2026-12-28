/* Round 98 (G4, G5, G6): shared by march-tax-saver, tds-rest-of-year-calculator and proof-gap-rescue, the three pages that
   answer the January payslip question. Two jobs, no sums:
   1. TB.jan.show(on): <div class="jp-if" data-if="a|b"> shows when one of its words is in `on`, or when a box inside already
      holds something (a link, a saved visit), so no figure is ever counted out of sight. data-en marks a block written in
      English only: a page in another language hides it unless it holds a figure, and shows every other block, as before.
   2. TB.jan.carry(fn): figures for the next page. They go through this tab's sessionStorage, not the address, so they are
      never sent anywhere; on arrival they are read once, removed, and handed to tools.js as if they came from a shared link
      (shown with its "not saved" note; the visitor's own saved figures stay as they are).
   Load before the page's own script: arrival must happen before TB.tool reads the address. */
(function () {
  var D = document, K = "tb-jan-carry", form = D.getElementById("tf"), make = null, last = null;
  var EN = !TB.lang || TB.lang === "en", SLUGS = ["march-tax-saver", "tds-rest-of-year-calculator", "proof-gap-rescue"];

  // Arrival. Only a hand-over made in this tab in the last minute, for this page, and never over a link's own figures.
  try {
    var raw = sessionStorage.getItem(K), o = raw && JSON.parse(raw);
    if (raw) sessionStorage.removeItem(K);
    if (o && form && o.slug === form.getAttribute("data-tool") && Date.now() - o.at < 60000 && !location.search && o.v)
      history.replaceState(null, "", location.pathname + "?" + new URLSearchParams(o.v).toString() + location.hash);
  } catch (e) {}

  function typed(el) {
    if (el.type === "checkbox") return el.checked !== el.defaultChecked;
    if (el.classList.contains("seg")) { var d = el.querySelector("[data-default]") || el.querySelector("button"); return d.getAttribute("aria-pressed") !== "true"; }
    return el.value !== el.defaultValue;
  }
  function holds(box) { return [].some.call(box.querySelectorAll("input,.seg[data-seg]"), typed); }
  function show(on) {
    form.querySelectorAll(".jp-if").forEach(function (d) {
      var want = !EN && d.hasAttribute("data-en") ? false : !EN && !d.closest("[data-en]") ||
        d.getAttribute("data-if").split("|").some(function (w) { return on.indexOf(w) >= 0; });
      d.hidden = !want && !holds(d);
    });
  }
  function url(slug) { return TB.base + (EN || slug === "proof-gap-rescue" ? "" : TB.lang + "/") + slug + "/"; }
  function slugOf(a) { var m = /\/([^\/]+)\/$/.exec(a.getAttribute("href") || ""); return m && SLUGS.indexOf(m[1]) >= 0 ? m[1] : ""; }

  D.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-jan], #tnext a"), s = a && slugOf(a), v, own;
    if (!s || !make || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    try {
      // A plain "What next" link never hides figures the visitor saved on that page; a link that says it carries figures does carry them.
      own = !a.hasAttribute("data-jan") && localStorage.getItem("tb-t-" + s);
      v = own ? null : make(s);
      Object.keys(v || {}).forEach(function (k) { if (v[k] == null || v[k] === "" || v[k] === false) delete v[k]; else v[k] = v[k] === true ? "1" : String(v[k]); });
      if (v && Object.keys(v).length) sessionStorage.setItem(K, JSON.stringify({ slug: s, v: v, at: Date.now() }));
    } catch (x) {}
  });

  TB.jan = {
    en: EN, show: show, url: url, holds: holds,
    carry: function (fn) { make = function (slug) { return last ? fn(slug, last.v, last.r) : null; }; },
    keep: function (r, v) { last = { r: r, v: v }; }
  };
})();

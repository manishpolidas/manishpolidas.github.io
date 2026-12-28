/* Phone result bar. On a calculator that opts in (rbar=True in its tool dict; build.py puts data-rbar on its .calc and
   loads this file before the calculator's own script), a screen 600px wide or less gets a small bar at the bottom that
   repeats the headline result (the .verdict in the result panel) while that headline is below the screen, with a
   "See result" link that scrolls to it.
   - Shown only once there is a result: the headline's text when this file runs (the server-written empty text) means none.
   - IntersectionObserver on the headline, with the bar's height taken off the bottom of the viewport.
   - position:fixed, so nothing on the page moves; while it shows, html gets .rbar-on, whose scroll-padding-bottom keeps
     a focused field clear of the bar, and a focused field that still ends up under it is scrolled clear.
   - No aria-live: the result panel already announces the result, and the bar only repeats it.
   - Styles: the "Phone result bar" block in site.css (hidden when printing, no slide under reduced motion). */
(function () {
  var D = document, calc = D.querySelector(".calc[data-rbar]");
  if (!calc || !("IntersectionObserver" in window) || !window.matchMedia) return;
  var out = calc.querySelector(".out"), v = out && out.querySelector(".verdict");
  if (!v) return;
  var root = D.documentElement, TB = window.TB || { t: function (x) { return x; } };
  var norm = function (s) { return String(s || "").replace(/\s+/g, " ").trim(); };
  var empty = norm(v.textContent);
  var narrow = window.matchMedia("(max-width: 600px)");
  if (!out.id) out.id = "rbar-out";
  if (!out.hasAttribute("tabindex")) out.setAttribute("tabindex", "-1");

  var bar = D.createElement("div");
  bar.className = "rbar"; bar.id = "rbar";
  bar.setAttribute("aria-label", TB.t("Result"));   // a translated page: assets/i18n.js translates both on its first walk
  bar.setAttribute("role", "region");
  var txt = D.createElement("p"); txt.className = "rbar-t";
  var a = D.createElement("a"); a.className = "rbar-a"; a.href = "#" + out.id;
  a.textContent = TB.t("See result");
  bar.appendChild(txt); bar.appendChild(a);
  D.body.appendChild(bar);

  var below = false, shown = false;
  function sync() {
    var t = norm(v.textContent);
    if (txt.textContent !== t) txt.textContent = t;
    var on = narrow.matches && below && !!t && t !== empty;
    if (on === shown) return;
    shown = on;
    bar.classList.toggle("on", on);
    // no tabindex attribute while shown: site.css's [tabindex] focus rule would outrank the bar's own light ring
    if (on) a.removeAttribute("tabindex"); else a.tabIndex = -1;
    bar.setAttribute("aria-hidden", on ? "false" : "true");
    root.classList.toggle("rbar-on", on);
    if (on) root.style.setProperty("--rbar-h", bar.offsetHeight + "px");
  }

  // The bar covers the bottom of the screen, so the headline counts as on screen only above the bar.
  var io;
  function watch() {
    if (io) io.disconnect();
    var h = Math.max(bar.offsetHeight, 56);
    io = new IntersectionObserver(function (es) {
      var e = es[es.length - 1];
      below = !e.isIntersecting && e.boundingClientRect.top > 0;
      sync();
    }, { rootMargin: "0px 0px -" + h + "px 0px" });
    io.observe(v);
  }
  watch();
  new MutationObserver(sync).observe(v, { childList: true, characterData: true, subtree: true });
  if (narrow.addEventListener) narrow.addEventListener("change", sync); else narrow.addListener(sync);

  a.addEventListener("click", function (e) {
    e.preventDefault();
    var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    out.scrollIntoView({ behavior: still ? "auto" : "smooth", block: "start" });
    try { out.focus({ preventScroll: true }); } catch (x) { out.focus(); }
  });

  // A field that gets focus under the bar is moved clear of it (scroll-padding-bottom covers most cases already).
  D.addEventListener("focusin", function (e) {
    // round 96: not the panel itself ("See result" focuses it): when its top already shows, this would scroll past the headline
    if (!shown || bar.contains(e.target) || e.target === out) return;
    requestAnimationFrame(function () {
      if (!shown) return;
      var r = e.target.getBoundingClientRect(), top = bar.getBoundingClientRect().top;
      if (r.bottom > top - 8 && r.top < window.innerHeight) window.scrollBy(0, r.bottom - top + 16);
    });
  });
})();

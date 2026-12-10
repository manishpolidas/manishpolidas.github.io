/* Chit fund tax guide: the last taker's gain in a chit, and the tax on it. Browser only; uses TB.tax. */
(function () {
  window.TB = window.TB || {};
  var C = TB.chit = TB.chit || {};
  /* Last taker: pays (pot/n - dividend) for n-1 months and pot/n in the last month; receives pot. */
  C.gain = function (pot, n, disc, commPct) {
    if (!(pot > 0) || !(n > 1) || !(disc > 0)) return { div: 0, paid: 0, gain: 0, comm: 0 };
    var comm = pot * commPct / 100;
    var div = Math.max(0, (disc - comm) / n);
    var paid = (n - 1) * (pot / n - div) + pot / n;
    return { div: div, comm: comm, paid: paid, gain: pot - paid };
  };
  C.cap = function (pot) { return Math.round(pot * 7) / 100; };
  C.extraTax = function (gain, other) {
    var a = TB.tax.compute({ regime: "new", year: "2026-27", age: 30, other: other, std: 0 });
    var b = TB.tax.compute({ regime: "new", year: "2026-27", age: 30, other: other + gain, std: 0 });
    return b.total - a.total;
  };
  var el = function (id) { return document.getElementById(id); };
  var num = function (id) { var e = el(id); return e ? (TB.tax.parse(e.value, { dec: true }) || 0) : 0; };
  function run() {
    var out = el("cg-out");
    if (!out) return;
    var pot = num("cg-pot"), n = Math.round(num("cg-n")), disc = num("cg-disc"), cm = num("cg-comm"), inc = num("cg-inc");
    if (!pot || n < 2 || !disc) { out.textContent = "Enter the chit to see the last taker’s gain and the tax on it."; return; }
    var g = C.gain(pot, n, disc, cm), x = C.extraTax(g.gain, inc), m = TB.inr;
    var h = "The last taker gains <em>" + m(Math.round(g.gain)) + "</em> over " + m(Math.round(g.paid)) + " paid. If reported as other income, the extra tax is about <em>" + m(Math.round(x)) + "</em>.";
    if (cm > 7) h += " A commission above 7% is over the legal cap of " + m(C.cap(pot)) + ".";
    if (disc < g.comm) h += " The discount is below the commission, so there is no dividend.";
    out.innerHTML = h;
  }
  document.addEventListener("input", function (e) { if (e.target && /^cg-/.test(e.target.id || "")) run(); });
  document.addEventListener("DOMContentLoaded", run);
})();

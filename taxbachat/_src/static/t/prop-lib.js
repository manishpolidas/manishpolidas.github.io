/* Shared sums for the property and gold calculators and the capital gains exemption planner (TB.prop).

   TB.prop.CII                  Cost Inflation Index by the year a tax year starts (2001 is 2001-02), from cii.js
   TB.prop.fy(iso)              the tax year a date falls in, as its first year (2026-03-31 is 2025)
   TB.prop.yearName(fy)         2026 -> "2026-27"
   TB.prop.valid(iso)           a usable YYYY-MM-DD date
   TB.prop.addMonths(iso, n)    a date n months on, clamped to the month end
   TB.prop.longer(from, to, m)  true if `to` is more than m months after `from`
   TB.prop.day(iso)             "5 March 2026"
   TB.prop.extra(base, add)     the extra tax a gain causes: compute() with it, less compute() without it
   TB.prop.income(v)            the inputs every one of these pages shares, as a TB.tax.compute argument
   TB.prop.add(slug, cfg)       register a calculator as TB.calc[slug]; wire the form only on its own page, so another
                                page (home-sale-net-proceeds-calculator) can load the script and call the same sums

   The Cost Inflation Index comes from cii.js (TB.CII), which pages load before this. Tax itself comes from
   TB.tax.compute. */
(function () {
  var P = (TB.prop = {});
  var T = TB.T;
  P.CII = TB.CII;
  P.LATEST = TB.CII_LATEST;
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  P.valid = function (s) { return /^\d{4}-\d{2}-\d{2}$/.test(s || "") && (function (m) { var t = new Date(Date.UTC(+m[0], +m[1] - 1, +m[2])); return t.getUTCMonth() === +m[1] - 1 && t.getUTCDate() === +m[2]; })(String(s).split("-")); };
  P.fy = function (iso) { var y = +iso.slice(0, 4), m = +iso.slice(5, 7); return m >= 4 ? y : y - 1; };
  P.yearName = function (fy) { return fy + "-" + String(fy + 1).slice(2); };
  var pad = function (n) { return (n < 10 ? "0" : "") + n; };
  P.addMonths = function (iso, n) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7) - 1 + n, d = +iso.slice(8, 10);
    y += Math.floor(m / 12); m = ((m % 12) + 12) % 12;
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return y + "-" + pad(m + 1) + "-" + pad(Math.min(d, last));
  };
  P.longer = function (from, to, months) { return to > P.addMonths(from, months); };
  P.day = function (iso) { return +iso.slice(8, 10) + " " + MONTHS[+iso.slice(5, 7) - 1] + " " + iso.slice(0, 4); };

  var pos = function (x) { return Math.max(0, +x || 0); };
  P.pos = pos;
  P.income = function (v, year) {
    return { regime: v.regime === "old" ? "old" : "new", year: year, age: v.age, resident: v.res !== "nr",
      salary: pos(v.salary), other: pos(v.other), dedOld: pos(v.ded) };
  };
  // base is a compute() argument; add holds the gain keys (other, ltcg112, ltcg112idx, ltcg112a, stcg111a).
  P.extra = function (base, add) {
    var a = {}, b = {}, k;
    for (k in base) { a[k] = base[k]; b[k] = base[k]; }
    for (k in add) { if (k === "other") b.other = pos(base.other) + pos(add.other); else b[k] = pos(add[k]); }
    var without = TB.tax.compute(a), withIt = TB.tax.compute(b);
    return { without: without, withIt: withIt, tax: withIt.total - without.total };
  };

  P.add = function (slug, cfg) {
    TB.calc[slug] = cfg.calc;
    var f = document.getElementById("tf");
    if (f && f.getAttribute("data-tool") === slug) TB.tool(cfg);
  };

  P.link = function (slug, text) { return '<a href="/taxbachat/' + slug + '/">' + text + "</a>"; };
  P.M = function (n) { return T.money(n); };
})();

/* Shared sums for the property and gold calculators and the capital gains exemption planner (TB.prop).

   TB.prop.CII                  Cost Inflation Index by the year a tax year starts (2001 is 2001-02)
   TB.prop.fy(iso)              the tax year a date falls in, as its first year (2026-03-31 is 2025)
   TB.prop.yearName(fy)         2026 -> "2026-27"
   TB.prop.valid(iso)           a usable YYYY-MM-DD date
   TB.prop.addMonths(iso, n)    a date n months on, clamped to the month end
   TB.prop.longer(from, to, m)  true if `to` is more than m months after `from`
   TB.prop.day(iso)             "5 March 2026"
   TB.prop.extra(base, add)     the extra tax a gain causes: compute() with it, less compute() without it
   TB.prop.income(v)            the inputs every one of these pages shares, as a TB.tax.compute argument

   Cost Inflation Index: notified under section 48 of the Income-tax Act, 1961 and, from 1 April 2026, section 72(8)
   of the Income-tax Act, 2025. 2025-26 is 376 (notification 70/2025), 2026-27 is 384 (notification 85/2026, S.O.
   3889(E), 15 July 2026). The rest is the long-standing table. Tax itself comes from TB.tax.compute. */
(function () {
  var P = (TB.prop = {});
  var T = TB.T;
  P.CII = { 2001: 100, 2002: 105, 2003: 109, 2004: 113, 2005: 117, 2006: 122, 2007: 129, 2008: 137, 2009: 148, 2010: 167,
    2011: 184, 2012: 200, 2013: 220, 2014: 240, 2015: 254, 2016: 264, 2017: 272, 2018: 280, 2019: 289, 2020: 301,
    2021: 317, 2022: 331, 2023: 348, 2024: 363, 2025: 376, 2026: 384 };
  P.LATEST = 2026;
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

  P.link = function (slug, text) { return '<a href="/taxbachat/' + slug + '/">' + text + "</a>"; };
  P.M = function (n) { return T.money(n); };
})();

/* NRIs and abroad: helpers shared by the four cross-border calculators (nrt-ftc, nrt-fa, nrt-tds, nrt-rep).
   Every page in this set loads all four scripts, so each calculator is reachable as TB.calc[slug] on any of them
   (tests/nri_tax.json checks all four from one page). A script wires the form only on its own page. */
(function () {
  var TB = window.TB;
  var N = (TB.nrt = TB.nrt || {});
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];

  // Register a calculator; hand it to TB.tool only when this page's form is its own.
  N.add = function (slug, cfg) {
    TB.calc[slug] = cfg.calc;
    var f = document.getElementById("tf");
    if (f && f.getAttribute("data-tool") === slug) TB.tool(cfg);
  };

  // Rows the user added (ui.rep), read from the values themselves rather than the page, so a calculator gives the
  // same answer wherever it runs: fields named id_1, id_2 ... come back as [{id: value, _i: 1}, ...] in row order.
  N.rows = function (v, ids) {
    var seen = {};
    Object.keys(v || {}).forEach(function (k) {
      var m = /^([A-Za-z0-9-]+)_(\d+)$/.exec(k);
      if (m && ids.indexOf(m[1]) >= 0) seen[+m[2]] = 1;
    });
    return Object.keys(seen).map(Number).sort(function (a, b) { return a - b; }).map(function (i) {
      var o = { _i: i };
      ids.forEach(function (id) { o[id] = v[id + "_" + i]; });
      return o;
    });
  };
  N.num = function (x) {
    if (typeof x === "number") return isFinite(x) ? x : 0;
    return x == null || x === "" ? 0 : TB.tax.parse(x, { dec: true });
  };
  N.amt = function (x) { return Math.max(0, N.num(x)); };
  N.txt = function (x) { return x == null ? "" : String(x).replace(/\s+/g, " ").trim(); };
  N.usd = function (n) { return "US$" + Math.round(n).toLocaleString("en-US"); };
  N.rate = function (x) { return (Math.round(x * 10000) / 100).toFixed(2).replace(/\.?0+$/, "") + "%"; };

  // Dates as UTC midnights, so time zones never move a deadline.
  N.date = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    return m ? new Date(Date.UTC(+m[1], +m[2] - 1, +m[3])) : null;
  };
  N.words = function (d) { return d.getUTCDate() + " " + MONTHS[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  N.iso = function (d) { return d.toISOString().slice(0, 10); };
  N.monthEnd = function (d) { return new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)); };
  N.days = function (d, n) { return new Date(d.getTime() + n * 864e5); };
  N.ymd = function (y, m, d) { return new Date(Date.UTC(y, m - 1, d)); };
})();

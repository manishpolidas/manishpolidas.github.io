/* Planning calculators (retirement, goals, emergency fund, life cover, inflation, FD vs debt fund): shared sums.
   Each calculator's own script calls TB.goal.reg(slug, calc, hooks). The calc is registered in TB.calc on any
   page that loads the script, but only the page whose form matches the slug is wired up, so tests can load
   every planning calculator on one page and check them all. */
(function () {
  var TB = window.TB;
  var G = (TB.goal = TB.goal || {});
  G.calcs = G.calcs || {};
  TB.calc = TB.calc || {};

  G.reg = function (slug, calc, hooks) {
    G.calcs[slug] = calc;
    TB.calc[slug] = calc;
    var f = document.getElementById("tf");
    if (!f || f.getAttribute("data-tool") !== slug) return;
    var cfg = { calc: calc };
    Object.keys(hooks || {}).forEach(function (k) { cfg[k] = hooks[k]; });
    TB.tool(cfg);
  };

  // A typed value, or the default when the field was left blank.
  G.pick = function (v, k, def) { return v._given && v._given[k] ? +v[k] || 0 : def; };
  // A typed percentage as a fraction ("7.1" -> 0.071), or the default fraction.
  G.pct = function (v, k, def) { return v._given && v._given[k] ? (+v[k] || 0) / 100 : def; };
  G.amt = function (v, k) { return Math.max(0, +v[k] || 0); };
  G.round = function (x) { return Math.round(x); };

  // Money a year grows to: pv × (1 + r)^n.
  G.fv = function (pv, r, n) { return pv * Math.pow(1 + r, n); };
  // The monthly rate that compounds to r in a year.
  G.mrate = function (r) { return Math.pow(1 + r, 1 / 12) - 1; };
  // What ₹1 a month, paid at the start of each month for n years, grows to at r a year.
  G.sipFactor = function (r, n) {
    var N = Math.round(n * 12), j = G.mrate(r);
    if (N <= 0) return 0;
    return j === 0 ? N : (Math.pow(1 + j, N) - 1) / j * (1 + j);
  };
  // What ₹1 a year, paid at the start of each year for n whole years, grows to at r a year.
  G.yearlyFactor = function (r, n) {
    n = Math.max(0, Math.round(n));
    return r === 0 ? n : (Math.pow(1 + r, n) - 1) / r * (1 + r);
  };
  // What you need today to pay ₹1 now and an amount rising by g every year after it, for m years in all,
  // while the money not yet spent earns r: the sum of ((1 + g) / (1 + r))^k for k = 0 to m - 1.
  G.payFactor = function (r, g, m) {
    if (m <= 0) return 0;
    var q = (1 + g) / (1 + r);
    return Math.abs(q - 1) < 1e-12 ? m : (1 - Math.pow(q, m)) / (1 - q);
  };

  G.yrs = function (n) {
    var w = Math.round(n * 10) / 10;
    return (w === Math.round(w) ? String(Math.round(w)) : w.toFixed(1)) + (w === 1 ? " year" : " years");
  };
  // 0.071 -> "7.1%", 0.0825 -> "8.25%", 0.06 -> "6%".
  G.p = function (x) { return (Math.round(x * 10000) / 100).toFixed(2).replace(/\.?0+$/, "") + "%"; };
  G.big = function (n) { return Math.abs(n) >= 1e7 ? TB.T.lakh(n) : TB.T.money(n); };
  // A cover or target rounded up to the next ₹5 lakh, the steps policies are usually sold in.
  G.up5 = function (n) { return n > 0 ? Math.ceil(n / 5e5 - 1e-9) * 5e5 : 0; };

  // For tests: run a calculator with only the given inputs, as if the other fields were left blank.
  G.run = function (slug, input) {
    var v = { _given: {} };
    Object.keys(input || {}).forEach(function (k) {
      v[k] = input[k];
      v._given[k] = input[k] !== "" && input[k] != null;
    });
    return G.calcs[slug](v);
  };
  var strip = function (s) {
    return String(s).replace(/<[^>]+>/g, "").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
  };
  // Same rules as tests/run.js: numbers within tol (default ₹1), "~text" must appear, anything else equal.
  G.check = function (slug, input, expect, tol) {
    if (!G.calcs[slug]) return "calculator " + slug + " isn't loaded on this page";
    var r, bad = [];
    try { r = G.run(slug, input); } catch (e) { return String(e && e.stack || e); }
    Object.keys(expect || {}).forEach(function (p) {
      var want = expect[p], ok;
      var got = p.split(".").reduce(function (x, k) { return x == null ? undefined : x[k]; }, r);
      if (typeof want === "number") ok = typeof got === "number" && Math.abs(got - want) <= (tol == null ? 1 : tol);
      else if (typeof want === "string" && want[0] === "~") ok = got != null && strip(typeof got === "string" ? got : JSON.stringify(got)).indexOf(want.slice(1)) >= 0;
      else ok = JSON.stringify(got) === JSON.stringify(want);
      if (!ok) bad.push(p + ": wanted " + JSON.stringify(want) + ", got " + JSON.stringify(typeof got === "string" ? strip(got) : got));
    });
    return bad.length ? bad.join("; ") : true;
  };
})();

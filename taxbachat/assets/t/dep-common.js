/* Shared deposit sums (TB.dep), loaded before static/t/dep-return.js (FD, RD and post office deposit return) and
   static/t/fd-rd.js (FD and RD calculator), so the two pages give the same maturity, RD value, TDS and tax figures.
   The bank TDS limits come from the page's data (tools/fd_rd.py bank_tds(), which reads the TDS rate finder's rows
   int-bank and int-bank-senior in tools/tds_tcs.py); the 80TTB cap is TB.tax.L.ttb; tax goes through TB.tax.compute. */
(function () {
  var D = (TB.dep = {});

  // TDS as the TDS rate finder rounds it: to the paisa, then to the rupee.
  D.tdsOf = function (base, rate) { return Math.round(Math.round(base * rate * 100) / 100); };

  // Value after t years of a lump sum compounded n times a year (fractional power for a part period).
  D.grow = function (P, r, n, t) { return P * Math.pow(1 + r / n, n * t); };

  // Growth factor of one rupee over t years, the way banks commonly work out a fixed deposit: whole compounding periods
  // compounded, the broken period left over at simple interest. n = 0 means simple interest throughout.
  D.fdFactor = function (r, n, t) {
    if (t <= 0) return 1;
    if (!n) return 1 + r * t;
    var k = Math.floor(n * t + 1e-9);
    return Math.pow(1 + r / n, k) * (1 + r * Math.max(0, t - k / n));
  };

  // RD: instalment R at the start of each month for N months (months 0 .. N-1), compounded n times a year with a
  // fractional power (the usual bank RD formula; n = 0 is simple interest). Value at x months from the first instalment,
  // counting only instalments made before x.
  D.rdAt = function (R, r, n, N, x) {
    var s = 0, last = Math.min(N, Math.ceil(x - 1e-9));
    for (var j = 0; j < last; j++) {
      var t = (x - j) / 12;
      s += R * (n ? Math.pow(1 + r / n, n * t) : 1 + r * t);
    }
    return s;
  };
  // Value at the end of m months of m instalments, compounded quarterly (what dep-return.js has always shown).
  D.rdValue = function (R, r, m) { return D.rdAt(R, r, 4, m, m); };

  // Monthly IRR of flows -R at months 0..N-1 and +F at N, by bisection; returned as a yearly rate.
  D.rdYield = function (R, N, F) {
    var lo = -0.5, hi = 1, f = function (x) {
      var s = 0; for (var j = 0; j < N; j++) s -= R * Math.pow(1 + x, N - j); return s + F;
    };
    for (var k = 0; k < 80; k++) { var mid = (lo + hi) / 2; if (f(mid) > 0) hi = mid; else lo = mid; }
    return Math.pow(1 + (lo + hi) / 2, 12) - 1;
  };

  // Bank TDS on interest: { limit, rate, row } for an age band and PAN status, from the page data's "tds" rows.
  D.tdsRule = function (senior, noPan) {
    var d = (TB.T.data() || {}).tds || {}, row = d[senior ? "int-bank-senior" : "int-bank"] || {};
    return { limit: row.thr, rate: noPan ? row.np : row.rate, row: row };
  };

  // Tax on interest i: the tax with it less the tax without it, for base (TB.tax.compute options with other = the rest of
  // the income). In the old regime a senior citizen's deposit interest gets the 80TTB deduction (now section 153(2)(b)).
  D.taxer = function (base, senior) {
    var old = base.regime === "old", inc = base.other || 0, cache = {};
    var without = TB.tax.compute(Object.assign({}, base, { dedOld: 0, dedNew: 0 }));
    return function (i) {
      i = Math.round(i); if (i <= 0) return 0;
      if (cache[i] != null) return cache[i];
      var ded = old && senior ? Math.min(TB.tax.L.ttb, i) : 0;
      var w = TB.tax.compute(Object.assign({}, base, { other: inc + i, dedOld: ded, dedNew: 0 }));
      return (cache[i] = Math.max(0, w.total - without.total));
    };
  };
  // The total tax for the year, interest included: nil means a Form 121 declaration (old 15G/15H) can stop TDS.
  D.totalWith = function (base, senior, i) {
    var ded = base.regime === "old" && senior ? Math.min(TB.tax.L.ttb, Math.max(0, i)) : 0;
    return TB.tax.compute(Object.assign({}, base, { other: (base.other || 0) + Math.max(0, Math.round(i)), dedOld: ded, dedNew: 0 })).total;
  };
})();

/* How retirement money grows, shared by retirement-corpus-calculator, epf-calculator, nps-calculator and
   pro-retirement-plan, so the same EPF or NPS money grows to the same sum on every page.
   EPF: the EPFO rule. Interest is worked on the balance month by month, so each month's money earns from the month
   after it goes in, and the year's interest is added at the end of the year, in whole rupees.
   NPS: a market-linked fund. A twelfth of the year's money goes in at the end of each month and grows month by month
   at the rate that compounds to the yearly return. */
(function () {
  var TB = window.TB, G = (TB.grow = TB.grow || {});

  // One EPF year (or the first k months of one): opening balance b, m put in each month, interest r a year.
  // Month-end balances are b, b + m, ..., b + (k - 1) m; for 12 months the contributions add 0 + 1 + ... + 11 = 66
  // months of interest, so April's money earns 11 months and March's none in its first year.
  G.epfYear = function (b, m, r, k) {
    k = k == null ? 12 : k;
    var int = Math.round(r / 12 * (k * b + m * k * (k - 1) / 2));
    return { int: int, close: b + k * m + int };
  };
  // EPF after a number of months, m put in each month.
  G.epf = function (b, m, r, months) {
    var N = Math.max(0, Math.round(months));
    for (var t = 0; t < N; t += 12) b = G.epfYear(b, m, r, Math.min(12, N - t)).close;
    return b;
  };

  // The monthly rate that compounds to r a year.
  G.mrate = function (r) { return Math.pow(1 + r, 1 / 12) - 1; };
  // What ₹1 put into NPS at the end of each month for k months grows to.
  G.npsFactor = function (r, k) {
    k = k == null ? 12 : k;
    var i = G.mrate(r);
    return Math.abs(i) < 1e-12 ? k : (Math.pow(1 + i, k) - 1) / i;
  };
  // One NPS year: opening balance b, a year's contributions y spread over the 12 month ends.
  G.npsYear = function (b, y, r) { return b * (1 + r) + y / 12 * G.npsFactor(r, 12); };
  // NPS after a number of months, m put in at each month's end.
  G.nps = function (b, m, r, months) {
    var N = Math.max(0, Math.round(months));
    return b * Math.pow(1 + G.mrate(r), N) + m * G.npsFactor(r, N);
  };
})();

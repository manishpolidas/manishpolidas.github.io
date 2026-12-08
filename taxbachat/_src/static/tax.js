/* TaxBachat: income tax for tax year 2026-27, resident individuals. Shared by the calculator and the simulator. */
(function () {
  var TB = window.TB;

  var NEW = [[4e5, 0], [8e5, 0.05], [12e5, 0.1], [16e5, 0.15], [20e5, 0.2], [24e5, 0.25], [Infinity, 0.3]];
  function OLD(age) {
    if (age >= 80) return [[5e5, 0], [10e5, 0.2], [Infinity, 0.3]];
    return [[age >= 60 ? 3e5 : 2.5e5, 0], [5e5, 0.05], [10e5, 0.2], [Infinity, 0.3]];
  }
  function slabTax(inc, slabs) {
    var tax = 0, prev = 0;
    for (var i = 0; i < slabs.length; i++) {
      var top = slabs[i][0], r = slabs[i][1];
      if (inc > prev) tax += (Math.min(inc, top) - prev) * r;
      prev = top;
    }
    return tax;
  }
  // Tax before surcharge and cess, after the rebate (section 87A, now 156): nil up to ₹12 lakh in the new
  // regime with marginal relief above it, and up to ₹12,500 off up to ₹5 lakh in the old.
  function baseTax(inc, regime, age) {
    var tax = slabTax(inc, regime === "new" ? NEW : OLD(age));
    if (regime === "new") tax = inc <= 12e5 ? 0 : Math.min(tax, inc - 12e5);
    else if (inc <= 5e5) tax = Math.max(0, tax - 12500);
    return tax;
  }
  function sRate(inc, regime) {
    if (inc > 5e7 && regime === "old") return 0.37;
    if (inc > 2e7) return 0.25;
    if (inc > 1e7) return 0.15;
    if (inc > 5e6) return 0.1;
    return 0;
  }
  // Total tax on taxable income: surcharge with marginal relief, then 4% cess.
  function total(inc, regime, age) {
    inc = Math.max(0, inc);
    var t = baseTax(inc, regime, age) * (1 + sRate(inc, regime));
    var lines = regime === "new" ? [5e6, 1e7, 2e7] : [5e6, 1e7, 2e7, 5e7];
    var th = lines.filter(function (x) { return inc > x; }).pop();
    if (th) t = Math.min(t, baseTax(th, regime, age) * (1 + sRate(th, regime)) + (inc - th));
    return Math.round(t * 1.04);
  }
  // "15l", "15 lakh", "1.2 cr", "15,00,000" or "75k" to rupees.
  function num(v) {
    if (v == null) return 0;
    var s = String(v).toLowerCase().replace(/[₹,\s]/g, "");
    var m = /^([\d.]+)(cr|crore|crores|l|lakh|lakhs|lac|lacs|k)?$/.exec(s);
    if (!m) return 0;
    var n = parseFloat(m[1]) || 0, u = m[2] || "";
    if (u[0] === "c") n *= 1e7;
    else if (u[0] === "l") n *= 1e5;
    else if (u === "k") n *= 1e3;
    return Math.round(n);
  }
  TB.tax = { total: total, num: num };
  TB.totalTax = total;
})();

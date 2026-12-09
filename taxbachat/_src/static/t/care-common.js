/* Shared by the family-care calculators (care-*.js, built from tools/family_care.py).
   TB.care.both     tax in each regime for the same income, with old-regime deductions only (the new regime has none of these)
   TB.care.save     tax saved in the old regime by a deduction, at a given slab income */
(function () {
  var C = (TB.care = {});
  C.name = function (rg) { return rg === "old" ? "old regime" : "new regime"; };
  // Both regimes: o is the input for TB.tax.compute; dedOld is the old-regime deductions.
  C.both = function (o, dedOld) {
    var n = TB.tax.compute(Object.assign({}, o, { regime: "new" }));
    var d = TB.tax.compute(Object.assign({}, o, { regime: "old", dedOld: dedOld || 0 }));
    return { "new": n, old: d, best: d.total < n.total ? "old" : "new", low: Math.min(n.total, d.total) };
  };
  // Old-regime tax on slab income `inc` with and without a deduction.
  C.save = function (inc, ded, age) {
    var o = { regime: "old", other: inc, std: 0, age: age };
    var a = TB.tax.compute(o).total, b = TB.tax.compute(Object.assign({}, o, { dedOld: ded })).total;
    return { before: a, after: b, saved: a - b };
  };
})();

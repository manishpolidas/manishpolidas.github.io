/* Shared by the breakeven finder and the March tax saver: tax in each regime on top of TB.tax, and the legal caps. */
(function () {
  var L = TB.tax.L;
  var QW = {
    // Tax for a salary in a regime with a given amount of deductions (beyond the standard deduction).
    tax: function (regime, sal, age, ded) {
      var o = { regime: regime, salary: sal, age: age };
      if (regime === "old") o.dedOld = ded; else o.dedNew = ded;
      return TB.tax.compute(o).total;
    },
    // Smallest whole-rupee amount of old-regime deductions at which the old regime costs no more than the new,
    // found by bisection. newDed is any deduction the new regime allows (employer NPS).
    // Returns {nil: true} when the new regime has no tax, else {d, newT, oldT}.
    breakeven: function (sal, age, newDed) {
      var newT = QW.tax("new", sal, age, newDed || 0);
      if (newT <= 0) return { none: true, nil: true, newT: newT, d: 0 };
      var t0 = QW.tax("old", sal, age, 0);
      if (t0 <= newT) return { d: 0, newT: newT, oldT: t0 };
      var lo = 0, hi = Math.max(1, sal - L.stdOld);
      while (hi - lo > 1) {
        var mid = Math.floor((lo + hi) / 2);
        if (QW.tax("old", sal, age, mid) <= newT) hi = mid; else lo = mid;
      }
      // A rupee short of a round figure (7,99,999) is a slab-edge artefact: show the round figure, which also costs no more.
      if ((hi + 1) % 500 === 0 && QW.tax("old", sal, age, hi + 1) <= newT) hi += 1;
      return { d: hi, newT: newT, oldT: QW.tax("old", sal, age, hi) };
    },
    // Tax-free HRA: the least of HRA received, rent over 10% of basic, and 50% (8 big cities) or 40% of basic.
    hra: function (basic, rentYear, metro, received) {
      var pct = metro ? 0.5 : 0.4, got = received != null ? received : basic * pct;
      return Math.max(0, Math.round(Math.min(got, rentYear - 0.1 * basic, basic * pct)));
    },
    d80Self: function (age) { return age >= 60 ? L.d80Senior : L.d80; },
    d80Par: function (senior) { return senior ? L.d80Senior : L.d80; },
    DEADLINE: "2027-03-31"
  };
  TB.qw = QW;
})();

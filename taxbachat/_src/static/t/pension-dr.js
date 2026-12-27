/* Central government pension with dearness relief (tools/pay_commission.py). DR is a % of the basic pension including the additional pension
   for age (PIB, PRID 2069682). The additional pension is "20% to 100%" after 80 (PRID 1556641): the visitor types the rate. */
(function () {
  var M = TB.T.money, D = TB.DA, B = TB.biz, AGE = 80, LEAST = 20, MOST = 100, MAX_MONTHS = 60;
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var num = function (x) { return (+x).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var ask = function (s) { return { empty: true, emptySub: s }; };

  TB.tool({
    calc: function (v) {
      var g = function (k) { return v._given ? !!v._given[k] : v[k] != null; };
      var basic = n0(v.basic), cut = n0(v.cut), age = n0(v.age), ex = n0(v.extra), dr = n0(v.dr), old = n0(v.old), fam = v.who === "family";
      if (!basic) return ask("Enter your basic pension for one month.");
      if (cut >= basic) return ask("Enter a lump-sum cut that is smaller than the basic pension.");
      if (!g("dr")) return ask("Enter the DR rate now, in %.");
      if (dr > 200 || old > 200) return ask("Enter a DR of 200% or less.");
      if (ex && age < AGE) return ask("Enter an age of 80 or more to add the extra pension, or clear the extra.");
      if (ex && (ex < LEAST || ex > MOST)) return ask("Enter an extra pension between 20% and 100%.");
      var s = B.day(v.start) == null ? null : D.idx(v.start), p = B.day(v.paid) == null ? null : D.idx(v.paid);
      if (p != null && s == null) return ask("Choose the date the new DR counts from.");
      if (p != null && !g("old")) return ask("Enter the DR rate before the change, in %.");
      if (p != null && p < s) return ask("Choose a first month that is not before the new DR starts.");
      if (p != null && p - s > MAX_MONTHS) return ask("Choose dates that are at most five years apart.");

      var add = basic * ex / 100, base = basic + add, relief = base * dr / 100, month = base + relief - cut;
      var rise = g("old") ? base * (dr - old) / 100 : 0, n = p == null ? 0 : p - s, arr = Math.max(0, rise * n);
      var W = [["Basic pension", "Before any cut", M(basic)]];
      if (add) W.push(["Extra pension for age", num(ex) + "% of basic", M(add)]);
      W.push(["Dearness relief", num(dr) + "% of " + M(base), M(relief)]);
      if (cut) W.push(["Less cut for the lump sum", "", M(cut)]);
      W.push(["Pension a month", "", M(month)]);
      if (rise > 0) W.push(["Rise from the new DR", "(" + num(dr) + "% − " + num(old) + "%) of " + M(base), M(rise)]);
      if (n) W.push(["Arrears", M(rise) + " × " + n + (n === 1 ? " month" : " months"), M(arr)]);

      var rows = [["Basic pension" + (add ? " with the extra" : ""), M(base)], ["Dearness relief at " + num(dr) + "%", M(relief)], cut ? ["Cut for the lump sum", M(-cut)] : null,
        ["Pension a month", M(month)], rise > 0 ? ["Rise from the new DR, a month", M(rise)] : null,
        n && arr ? ["Arrears, " + D.words(s) + (n > 1 ? " to " + D.words(p - 1) : ""), M(arr)] : null, ["Pension for 12 months", M(month * 12)]].filter(Boolean);
      var tax = null, hint = [];
      if (!fam) {
        var o = { regime: v.rg === "old" ? "old" : "new", year: TB.tax.YEAR, age: age, salary: month * 12, other: n0(v.inc), dedOld: n0(v.ded), dedNew: 0 };
        tax = TB.tax.compute(o).total;
        rows.push(["Tax for the year", M(tax)]);
        W.push(["Tax for " + TB.tax.YEAR, (v.rg === "old" ? "Old" : "New") + " regime, on 12 months’ pension" + (n0(v.inc) ? " and " + M(n0(v.inc)) + " other income" : ""), M(tax)]);
      }
      if (age >= AGE && !ex) hint.push("You are 80 or older, so an extra pension of at least 20% may be due. Find the rate in your pension order or ask your bank, and add it.");
      if (p == null) hint.push("Add the month you first got the new DR to see your arrears.");
      else if (!n) hint.push("The new DR was paid from its first month, so there are no arrears.");
      else if (rise <= 0) hint.push("The DR now is not higher than the DR before, so there are no arrears.");

      return {
        verdict: "Your pension: <em>" + M(month) + "</em> a month",
        sub: "That includes " + M(relief) + " of dearness relief at " + num(dr) + "%." + (arr ? " Arrears for " + n + (n === 1 ? " month" : " months") + ": " + M(arr) + "." : ""),
        rows: rows, work: W, hint: hint.join(" "),
        notes: [cut ? "DR is worked on the pension before the lump-sum cut. Check this on your pension slip." : "", "Medical allowance is not included.",
          tax != null ? "The tax takes 12 months at this pension. Arrears of an earlier year, if any, are extra." : "Tax on a family pension is worked out in another way."].filter(Boolean),
        next: fam ? "<a href=\"../family-pension-tax-calculator/\">Work out the tax on a family pension</a>." : "",
        csv: [["Item", "Figure"]].concat(rows),
        share: "I checked my pension with dearness relief on TaxBachat. Nothing leaves the browser.",
        n: { month: Math.round(month), relief: Math.round(relief), base: Math.round(base), rise: Math.round(rise), arr: Math.round(arr), months: n, tax: tax == null ? -1 : Math.round(tax) }
      };
    }
  });
})();

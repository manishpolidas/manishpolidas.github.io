/* Rent arrears and unpaid rent recovered later (section 23 of the Income-tax Act, 2025; 25A of the 1961 Act): income
   from house property of the tax year it is received, less a flat share (23(3); the rate comes from the page data,
   tools/rent_arrears.py RATES), even if the landlord no longer owns the property (23(2)). The extra tax is
   TB.tax.compute with and without the taxed part, in each regime. */
(function () {
  var T = TB.T, M = T.money;
  var D = (T.data() || {}).r || {};
  var RATE = D.ded;

  TB.tool({
    followYear: true,
    calc: function (v) {
      if (!(RATE > 0)) return { empty: true, emptySub: "The rates did not load. Reload the page.", n: { taxable: 0 } };
      var arr = v.arr || 0, unr = v.unr || 0;
      if (arr < 0 || unr < 0) return { empty: true, emptySub: "The amount can’t be below zero.", n: { taxable: 0 } };
      var got = arr + unr;
      if (got <= 0) return { empty: true, emptySub: "Enter the arrears or the unpaid rent you got to see the tax.", n: { taxable: 0 } };
      var year = TB.tax.YEARS.indexOf(v.year) >= 0 ? v.year : TB.tax.YEAR;
      var off = Math.round(got * RATE), taxable = got - off, pc = Math.round(RATE * 100) + "%";
      var base = { year: year, age: v.age || 0, resident: v.res !== "nr", salary: v.salary || 0, other: v.other || 0, dedOld: v.ded || 0, dedNew: 0 };
      var R = {};
      ["new", "old"].forEach(function (g) {
        var b = Object.assign({}, base, { regime: g });
        var t0 = TB.tax.compute(b), t1 = TB.tax.compute(Object.assign({}, b, { hp: taxable }));
        R[g] = { without: t0.total, with: t1.total, extra: t1.total - t0.total };
      });
      var best = R.old.with < R["new"].with ? "old" : "new", gap = Math.abs(R.old.with - R["new"].with);

      var verdict = "Taxed as income from house property: <em>" + M(taxable) + "</em>";
      var sub = M(got) + " received in tax year " + year + ", less " + pc + " (section 23(3)). Extra tax: " +
        M(R["new"].extra) + " in the new regime, " + M(R.old.extra) + " in the old regime.";
      var hint = gap ? "With this rent, your tax for the year is lower in the " + best + " regime, by " + M(gap) + "."
        : "With this rent, your tax for the year is the same in both regimes.";

      var notes = [];
      notes.push("Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + pc + "." +
        (year < "2026-27" ? " For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961." : ""));
      if (v.own === "no") notes.push("You no longer own the property, but the amount is still your income (section 23(2)).");
      notes.push("Nothing else comes off this amount: not loan interest, not municipal tax.");
      if (unr > 0) notes.push("Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.");

      var work = [["Received", "Arrears and unpaid rent recovered", got],
        ["Less " + pc, "Section 23(3), no bills needed", -off],
        ["Taxed as income from house property", "Added to your income for tax year " + year, taxable],
        ["Extra tax, new regime", "Tax with it " + M(R["new"].with) + ", without it " + M(R["new"].without), R["new"].extra],
        ["Extra tax, old regime", "Tax with it " + M(R.old.with) + ", without it " + M(R.old.without), R.old.extra]];

      return {
        verdict: verdict, sub: sub, hint: hint,
        rows: [arr ? ["Arrears of rent received", arr] : null, unr ? ["Unpaid rent recovered", unr] : null,
          ["Less " + pc, -off], ["Taxed as income from house property", taxable],
          ["Extra tax, new regime", R["new"].extra], ["Extra tax, old regime", R.old.extra]],
        table: { head: ["Tax for the year", "New regime", "Old regime"],
          rows: [{ cells: ["Without this rent", R["new"].without, R.old.without] }, { cells: ["With this rent", R["new"].with, R.old.with] },
            { cls: "hi", cells: ["Extra tax", R["new"].extra, R.old.extra] }] },
        work: work, notes: notes,
        n: { got: got, off: off, taxable: taxable, newExtra: R["new"].extra, oldExtra: R.old.extra, newWith: R["new"].with, oldWith: R.old.with },
        text: "Rent received late " + M(got) + " in tax year " + year + ": " + M(taxable) + " taxed after " + pc + ". Extra tax " +
          M(R["new"].extra) + " (new regime), " + M(R.old.extra) + " (old regime).",
        csv: [["Item", "Amount"], ["Arrears of rent received", arr], ["Unpaid rent recovered", unr], ["Less " + pc, -off],
          ["Taxed as income from house property", taxable], ["Extra tax, new regime", R["new"].extra], ["Extra tax, old regime", R.old.extra]]
      };
    }
  });
})();

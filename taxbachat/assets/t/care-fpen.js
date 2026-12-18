/* Family pension tax: the deduction of a third or a fixed cap (₹15,000 old regime, ₹25,000 new regime), tax in both
   regimes, a comparison with a pension you receive yourself (salary, standard deduction), commuted pension
   exemptions, and gallantry and disability pensions that are exempt. */
(function () {
  var T = TB.T, M = T.money, R = Math.round;

  TB.tool({
    calc: function (v) {
      var fp = v.fp, age = v.age || 0;
      if (!fp && !v.comm) return { empty: true, emptySub: "Enter the family pension you receive in a year, or a commuted lump sum." };
      var kind = v.kind || "fam";
      var exempt = kind !== "fam";
      var thirdA = fp / 3;
      var dOld = exempt ? 0 : Math.min(thirdA, 15000), dNew = exempt ? 0 : Math.min(thirdA, 25000);
      var taxableOld = exempt ? 0 : fp - dOld, taxableNew = exempt ? 0 : fp - dNew;

      // Commuted pension: exempt in full for government employees; otherwise a third (with gratuity) or half of the full value.
      var comm = v.comm || 0, commEx = 0, full = 0, pctAssumed = false;
      if (comm) {
        if (v.ctype === "govt") commEx = comm;
        else {
          // Share left blank: 100% is assumed, as on pro-retirement-plan. It gives the smallest tax-free part; the page says so.
          var frac = v.ctype === "grat" ? 1 / 3 : 1 / 2, pc = Math.min(100, Math.max(1, v.cpct || 100)) / 100;
          pctAssumed = !(v.cpct > 0);
          full = comm / pc; commEx = Math.min(comm, full * frac);
        }
      }
      var commTax = comm - commEx;

      var other = v.oth + commTax;
      var ob = { other: other, age: age };
      var withOld = TB.tax.compute(Object.assign({}, ob, { regime: "old", other: other + taxableOld, dedOld: v.ded }));
      var withNew = TB.tax.compute(Object.assign({}, ob, { regime: "new", other: other + taxableNew }));
      var woOld = TB.tax.compute(Object.assign({}, ob, { regime: "old", dedOld: v.ded }));
      var woNew = TB.tax.compute(Object.assign({}, ob, { regime: "new" }));
      var costOld = withOld.total - woOld.total, costNew = withNew.total - woNew.total;
      var best = withOld.total < withNew.total ? "old" : "new";
      var pick = best === "old" ? withOld : withNew;

      // The same money as your own pension is salary: the standard deduction of ₹50,000 / ₹75,000, at most the pension.
      var ownOld = TB.tax.compute(Object.assign({}, ob, { regime: "old", salary: fp, dedOld: v.ded }));
      var ownNew = TB.tax.compute(Object.assign({}, ob, { regime: "new", salary: fp }));
      var ownBest = Math.min(ownOld.total, ownNew.total);

      var verdict;
      var commOnly = !fp && comm;
      if (commOnly) verdict = "Taxable part of the commuted pension: <em>" + M(R(commTax)) + "</em>";
      else if (exempt) verdict = "This pension is exempt: <em>₹0</em> tax on it";
      else verdict = "Taxable family pension: <em>" + M(taxableNew) + "</em> in the new regime, " + M(taxableOld) + " in the old";
      var sub = commOnly ? "No regular family pension was entered, so the family pension deduction does not come into it. " + (commTax ? M(R(commTax)) + " of the lump sum is added to your income; the rest, " + M(R(commEx)) + ", is exempt." : "The whole lump sum, " + M(R(commEx)) + ", is exempt.") : exempt ? "A gallantry award pension, or a disability pension of an armed forces member invalided out because of service, is fully exempt. Show it as exempt in your return." :
        "You deduct " + M(dNew) + " in the new regime (a third of " + M(fp) + " is " + M(R(thirdA)) + ", capped at ₹25,000) and " + M(dOld) + " in the old (capped at ₹15,000).";
      var hints = [];
      if (!exempt && fp) hints.push("<b>Not salary.</b> A family pension goes under income from other sources, so the ₹50,000 and ₹75,000 standard deduction does not apply to it. The deduction is a third or the cap, whichever is less.");
      if (!exempt && fp && ownBest < pick.total) hints.push("The same amount paid to an employee as their own pension would be salary and cost " + M(ownBest) + " in tax, so the family pension deduction is the smaller one here.");
      if (comm) hints.push("<b>Commuted pension.</b> " + (v.ctype === "govt" ? "For a government employee the whole lump sum is exempt." : "Full value of the pension: " + M(R(full)) + ". Exempt share: " + (v.ctype === "grat" ? "a third (you also got gratuity)" : "half (no gratuity)") + " of that, " + M(R(commEx)) + "." + (pctAssumed ? " You did not enter the share commuted, so 100% is assumed, which gives the smallest tax-free part. Enter your share (often 33 or 50) for the exact figure." : "")) + " The monthly pension left after commuting is still taxed.");
      if (!pick.total && (fp || comm)) hints.push("Your tax is nil. Ask the bank or pension office to stop TDS on the pension by a Form 121 declaration if you expect no tax for the year.");

      var work = [["Family pension received", "", fp]];
      if (exempt) work.push(["Exempt pension", kind === "gal" ? "Gallantry award pension or family pension" : "Disability pension for service-related disability", -fp]);
      else {
        work.push(["A third of the pension", M(fp) + " ÷ 3", R(thirdA)]);
        work.push(["New regime deduction", "The smaller of a third and ₹25,000", -dNew]);
        work.push(["Old regime deduction", "The smaller of a third and ₹15,000", -dOld]);
        work.push(["Taxable in the new regime", "", taxableNew]);
        work.push(["Taxable in the old regime", "", taxableOld]);
      }
      if (comm) {
        work.push(["Commuted lump sum", "", comm]);
        work.push(["Exempt part", v.ctype === "govt" ? "All of it, for government employees" : "Share of the full value, at most the lump sum", -R(commEx)]);
        work.push(["Taxable part", "", R(commTax)]);
      }
      if (v.oth) work.push(["Your other income", "", v.oth]);
      work.push(["Tax in the new regime", "With the pension; without it " + M(woNew.total), withNew.total]);
      work.push(["Tax in the old regime", "With the pension; without it " + M(woOld.total), withOld.total]);
      work.push(["Tax caused by the pension", "In the " + TB.care.name(best), pick.total - (best === "old" ? woOld.total : woNew.total)]);

      return {
        verdict: verdict, sub: sub,
        cmp: [
          { label: "New regime tax", value: withNew.total, win: best === "new", rows: [["Taxable pension", taxableNew], ["Added by the pension", costNew]] },
          { label: "Old regime tax", value: withOld.total, win: best === "old", rows: [["Taxable pension", taxableOld], ["Added by the pension", costOld]] }
        ],
        rows: [["Family pension", fp], ["Deduction, new regime", -dNew], ["Deduction, old regime", -dOld], ["As your own pension, cheaper regime", ownBest]],
        hint: hints.join(" "), work: work,
        notes: ["Family pension is what the family gets after an employee’s death, paid regularly. Arrears paid in one go can use the section 89 relief (now section 157).",
          "Whether a commuted family pension is exempt is a question for your pension office or a chartered accountant; the exemptions here are for an employee’s own commuted pension."],
        n: { dNew: dNew, dOld: dOld, taxableNew: taxableNew, taxableOld: taxableOld, taxNew: withNew.total, taxOld: withOld.total, costNew: costNew, costOld: costOld,
          commEx: R(commEx), commTax: R(commTax), own: ownBest, tax: pick.total },
        share: "My family pension is taxable at " + M(taxableNew) + " in the new regime after a deduction of " + M(dNew) + ".",
        csv: [["Item", "New regime", "Old regime"], ["Family pension", fp, fp], ["Deduction", dNew, dOld], ["Taxable", taxableNew, taxableOld], ["Tax", withNew.total, withOld.total]]
      };
    }
  });
})();

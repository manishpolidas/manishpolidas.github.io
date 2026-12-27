/* Parents tax planner: what you and your parents save together by 80D for their insurance and uninsured senior bills,
   80DDB for specified diseases, 80DD for a dependant with a disability, and by investing in their names
   (a gift to a parent is not clubbed; their own slab and senior benefits apply). Each idea alone, then all together. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L;

  TB.tool({
    calc: function (v) {
      if (!v.salary && !v.other) return { empty: true, emptySub: "Enter your gross salary or other income so your tax can be worked out." };
      var page = +v.page || 0, sr = page >= 60;
      var d80d = sr ? Math.min(L.d80Senior, v.pprem + v.pbills) : Math.min(L.d80, v.pprem);
      var ddbTop = Math.min(v.ddb || 0, sr ? 100000 : 40000), ddbBack = +v.ddbr || 0;
      var d80ddb = Math.max(0, ddbTop - ddbBack); // 128(3): the deduction itself is reduced by what was reimbursed
      var d80dd = v.dis === "80" ? 125000 : v.dis === "40" ? 75000 : 0;
      var inc = v.gift * v.rate / 100;
      var me = function (extraDed, extraInc) {
        return TB.care.both({ salary: v.salary, other: v.other + extraInc, age: v.age }, v.ded + extraDed);
      };
      var par = function (add) {
        var bi = v.pint + add;
        return TB.care.both({ salary: v.ppen, other: bi, age: page }, page >= 60 ? Math.min(L.ttb, bi) : 0);
      };
      var base = me(0, inc), pBase = par(0);
      var ideas = [
        ["Health insurance and bills for your parents (80D)", d80d, base.low - me(d80d, inc).low],
        ["Treatment of a specified disease (80DDB)", d80ddb, base.low - me(d80ddb, inc).low],
        ["A parent with a disability (80DD)", d80dd, base.low - me(d80dd, inc).low]
      ];
      var giftSave = 0, giftParentExtra = 0;
      if (v.gift && inc) {
        var after = par(inc);
        giftParentExtra = after.low - pBase.low;
        giftSave = (base.low - me(0, 0).low) - giftParentExtra;
      }
      var dAll = d80d + d80ddb + d80dd;
      var youAfter = me(dAll, 0);
      var total = (base.low - youAfter.low) + (v.gift && inc ? -giftParentExtra : 0);
      var any = dAll || inc;
      if (!any && v.pbills && !sr) return { empty: true, emptySub: "Medical bills count under 80D only for a parent 60 or older with no health insurance. Enter the parent’s age if they are, or a premium you pay for them." };
      if (!any && ddbTop) return { empty: true, emptySub: "Enter another way to support your parents: the insurance or employer payout is as much as the 80DDB deduction, so nothing is left of it." };
      if (!any) return { empty: true, emptySub: "Enter at least one way to support your parents: their insurance premium, medical bills, a disease treatment, a disability, or money to invest in their name." };

      var rows = ideas.filter(function (x) { return x[1]; }).map(function (x) { return [x[0] + ": deduction " + M(R(x[1])), x[2]]; });
      if (v.gift && inc) rows.push(["Investing " + M(v.gift) + " in your parent’s name: you stop paying tax on " + M(R(inc)) + " of interest", giftSave]);
      var oldWins = youAfter.best === "old";
      var hints = [];
      if (dAll && base.best === "new" && !oldWins) hints.push("<b>The new regime still wins for you.</b> The deductions above are old-regime only, so on your income they save nothing. Compare the two regimes with the <a href=\"../old-vs-new/\">old vs new regime calculator</a> before changing anything.");
      if (v.gift && inc) hints.push("<b>Investing in your parent’s name.</b> The interest of " + M(R(inc)) + " is taxed in your parent’s hands: " + (giftParentExtra ? "they pay " + M(giftParentExtra) + " more" : "they pay no extra tax") + ". A gift to a parent is tax-free and is not added back to your income. The money is legally theirs.");
      if (v.dis && page && !d80dd) hints.push("");
      if (ddbTop && !d80ddb) hints.push("<b>Nothing is left under 80DDB.</b> The insurance or employer payout is as much as the deduction or more.");
      if (v.pbills && !sr) hints.push("<b>Medical bills are left out.</b> They count under 80D only for a parent 60 or older with no health insurance; enter the parent’s age if they are.");
      hints.push("For rent paid to a parent for HRA, see the <a href=\"../rent-to-parents-calculator/\">rent to parents calculator</a>; it is not counted here.");

      var work = [
        ["Parent’s age group", sr ? "60 or older: " + M(L.d80Senior) + " limit for 80D, ₹1 lakh for 80DDB" : "Under 60: " + M(L.d80) + " limit for 80D, ₹40,000 for 80DDB", ""],
        ["80D for your parents", sr ? "Premium and bills of an uninsured senior, up to " + M(L.d80Senior) : "Premium up to " + M(L.d80), R(d80d)],
        ["80DDB", "Spent, up to the limit" + (ddbBack ? ", less " + M(R(ddbBack)) + " reimbursed" : ""), R(d80ddb)],
        ["80DD", v.dis === "80" ? "₹1.25 lakh for 80% or more" : v.dis === "40" ? "₹75,000 for 40% to 79%" : "None", d80dd],
        ["Total extra deduction", "Old regime only", R(dAll)],
        ["Your tax before", "Cheaper regime" + (inc ? ", with " + M(R(inc)) + " of interest in your hands" : ""), base.low],
        ["Your tax after", "Cheaper regime", youAfter.low]
      ];
      if (v.gift && inc) {
        work.push(["Your parent’s tax before", "Cheaper regime", pBase.low]);
        work.push(["Your parent’s tax after the interest", "Cheaper regime, with 80TTB at 60 or more in the old regime", par(inc).low]);
      }
      work.push(["Family saving", "", R(total)]);

      return {
        verdict: total > 0 ? "Your family saves <em>" + M(R(total)) + "</em> a year" : total < 0 ? "This costs your family <em>" + M(R(-total)) + "</em> more a year" : "No tax saved yet",
        sub: "Each idea on its own is shown below; together they overlap, so the total is not simply their sum.",
        rows: rows.concat([["Total, all together", R(total)]]),
        hint: hints.filter(Boolean).join("<br>"), work: work,
        notes: ["Assumes you and your parents are residents and each picks the cheaper regime. 80D, 80DDB and 80DD apply only if you are in the old regime.",
          "Gifts from you to a parent are exempt and are not clubbed with your income. Clubbing applies to a spouse or minor child, not a parent."],
        n: { d80d: R(d80d), d80ddb: R(d80ddb), d80dd: d80dd, s80d: ideas[0][2], s80ddb: ideas[1][2], s80dd: ideas[2][2], gift: R(giftSave), pExtra: giftParentExtra, total: R(total), base: base.low, after: youAfter.low },
        share: "Supporting my parents could save our family " + M(R(total)) + " a year in tax.",
        csv: [["Idea", "Saving"]].concat(rows.map(function (r) { return [T.strip(r[0]), r[1]]; }), [["Total", R(total)]])
      };
    }
  });
})();

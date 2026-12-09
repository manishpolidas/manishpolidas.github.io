/* Rent to parents: your HRA exemption on rent paid to a parent who owns the home, against the tax your parent
   pays on that rent as income from house property (after municipal tax and the 30% deduction), each of you in
   your cheaper regime. Uses TB.allow from allow-common.js. */
(function () {
  var T = TB.T, A = TB.allow, R = Math.round, M = T.money;

  TB.tool({
    calc: function (v) {
      var sal = v.basic + v.da;
      if (!v.rent && !v.hra && !sal) return { empty: true, emptySub: "Enter your basic pay, your HRA and the rent you would pay your parent." };
      if (!v.rent) return { empty: true, emptySub: "Enter the rent you would pay your parent for the year." };
      if (!v.hra) return { empty: true, emptySub: "Enter the HRA in your salary. With no HRA, rent to a parent can still count for 80GG: see the HRA calculator." };
      if (!sal) return { empty: true, emptySub: "Enter your basic pay: the HRA limits are worked out on basic pay and DA." };
      if (!v.salary) return { empty: true, emptySub: "Enter your gross salary, so your tax can be worked out in each regime." };
      if (v.salary < sal + v.hra) return { empty: true, emptySub: "Your gross salary is less than your basic pay, DA and HRA together. Gross salary includes all three: check the figures." };
      if (v.ptax > v.rent) return { empty: true, emptySub: "The property tax is more than the rent. Enter only the property tax for the part of the home you rent." };

      var h = A.hra(sal, v.hra, v.rent, v.city), ex = R(h.ex);
      var me = { salary: v.salary, other: v.other, age: v.age };
      var before = A.both(me, v.ded, 0);
      var withO = TB.tax.compute(Object.assign({}, me, { regime: "old", salary: v.salary - ex, dedOld: v.ded }));
      var myNo = before.low, myW = Math.min(withO.total, before["new"].total), save = myNo - myW;
      var myBest = withO.total < before["new"].total ? "old" : "new";

      var av = Math.max(0, v.rent - v.ptax), std = R(av * 0.3), hp = av - std;
      var page = +v.page || 0, par = { salary: v.ppen, other: v.pint, age: page };
      var pNo = A.both(par, v.pded, 0), pW = A.both(Object.assign({ hp: hp }, par), v.pded, 0);
      var extra = pW.low - pNo.low, fam = save - extra;

      var verdict = fam >= 0 ? "Your family saves <em>" + M(fam) + "</em> a year" : "This costs your family <em>" + M(-fam) + "</em> a year more";
      var sub = "You save " + M(save) + " in tax; your parent pays " + M(extra) + " more on the rent. The rent itself stays in the family.";

      var hint = "";
      if (!ex) hint = "<b>No HRA exemption.</b> The rent is not more than 10% of your basic pay and DA (" + M(R(0.1 * sal)) + "), so none of your HRA becomes tax-free.";
      else if (!save && withO.total >= before["new"].total) hint = "<b>The new regime still wins for you.</b> Even with " + M(ex) + " of tax-free HRA, your old-regime tax (" + M(withO.total) + ") is more than your new-regime tax (" + M(before["new"].total) + "). HRA counts only in the old regime, so the rent saves you nothing.";
      else if (!extra) hint = "<b>Your parent pays no tax on it.</b> After the 30% deduction, " + M(hp) + " is added to their income and their tax stays at " + M(pW.low) + ".";
      else hint = "<b>Your parent’s rate matters.</b> Your parent pays about " + T.pct(extra / Math.max(1, hp), 1) + " on the rent after the 30% deduction; you save about " + T.pct(save / Math.max(1, ex), 1) + " on your exemption.";
      if (v.rent > 100000) hint += " Your rent is over ₹1 lakh a year: give your employer your parent’s name, address and PAN in Form No. 124 (it replaced Form 12BB), which also asks whether the landlord is a relative.";

      var notes = ["Your parent must own the home, the rent must really move from your bank account to theirs each month, and your parent must show it as income from house property in their return. The department can match your claim with their return.",
        "HRA counts only in the old regime; your parent can be in either regime. We assume each of you picks the cheaper one."];
      if (v.rent > 600000) notes.push("Rent above ₹50,000 a month means you have to deduct TDS from it and deposit it: see the <a href=\"../tds-rate-finder/\">TDS rate finder</a>.");

      return {
        verdict: verdict,
        sub: sub,
        cmp: [
          { label: "You save", value: save, win: save > 0 },
          { label: "Your parent pays", value: extra },
          { label: "Family, net", value: fam, win: fam > 0 }
        ],
        rows: [["Your tax-free HRA", ex], ["Your tax without it", myNo], ["Your tax with it (" + A.name(myBest) + ")", myW],
          ["Rent your parent declares, after property tax", av], ["Less 30% for repairs", -std], ["Added to your parent’s income", hp],
          ["Your parent’s tax before", pNo.low], ["Your parent’s tax after (" + A.name(pW.best) + ")", pW.low]],
        hint: hint,
        work: [
          ["Your salary for HRA", "Basic pay plus DA", sal],
          ["Limit 1: HRA you get", "", R(h.a)],
          ["Limit 2: rent minus 10% of salary", M(v.rent) + " − " + M(R(0.1 * sal)), R(h.b)],
          ["Limit 3: " + A.pct(v.city) + " of salary", A.where(v.city), R(h.c)],
          ["Your tax-free HRA", "The least of the three", ex],
          ["Your tax without the rent", "Cheaper of old " + M(before.old.total) + " and new " + M(before["new"].total), myNo],
          ["Your tax with it", "Cheaper of old " + M(withO.total) + " and new " + M(before["new"].total), myW],
          ["You save", "", save],
          ["Rent less property tax", M(v.rent) + " − " + M(v.ptax), av],
          ["Less 30% standard deduction", "For repairs, whatever is spent", -std],
          ["Your parent’s income from the house", "", hp],
          ["Your parent’s tax before", "Cheaper of old " + M(pNo.old.total) + " and new " + M(pNo["new"].total), pNo.low],
          ["Your parent’s tax after", "Cheaper of old " + M(pW.old.total) + " and new " + M(pW["new"].total), pW.low],
          ["Family saving", "Your saving minus your parent’s extra tax", fam]
        ],
        notes: notes,
        n: { ex: ex, save: save, extra: extra, fam: fam, hp: hp, av: av, myNo: myNo, myW: myW, pNo: pNo.low, pW: pW.low },
        share: fam >= 0 ? "Paying rent to my parent saves our family " + M(fam) + " a year in tax." : "Paying rent to my parent would cost our family " + M(-fam) + " a year more in tax.",
        csv: [["Item", "Amount"], ["Rent a year", v.rent], ["Your tax-free HRA", ex], ["Your tax without it", myNo], ["Your tax with it", myW],
          ["Your parent's income from the house", hp], ["Your parent's tax before", pNo.low], ["Your parent's tax after", pW.low], ["Family saving", fam]]
      };
    }
  });
})();

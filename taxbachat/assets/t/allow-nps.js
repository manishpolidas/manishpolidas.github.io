/* Employer NPS calculator: the deduction for your employer's NPS contribution (section 80CCD(2), now section
   124(1) and (2) of the Income-tax Act, 2025): 14% of basic pay and DA in the new regime, 10% in the old (14% for
   government employers). The ₹7.5 lakh yearly cap on employer EPF, NPS and superannuation (section 17(1)(h)),
   with the returns on the excess taxed too (section 17(1)(i), rule 16). Tax saved, take-home and the pension
   pot at 60. */
(function () {
  var T = TB.T, A = TB.allow, R = Math.round, M = T.money, CAP = 750000;

  // A pot built from monthly contributions that start at c a year and rise by g each year, earning r a year.
  function pot(c, years, r, g) {
    var tot = 0, paid = 0, mr = Math.pow(1 + r, 1 / 12) - 1, m = c / 12;
    for (var y = 0; y < years; y++) {
      for (var k = 0; k < 12; k++) { tot = tot * (1 + mr) + m; paid += m; }
      m *= 1 + g;
    }
    return { pot: tot, paid: paid };
  }

  function one(v, rg, S, ret) {
    var gov = v.emp === "govt", rate = rg === "new" || gov ? 0.14 : 0.1, lim = R(rate * S);
    var C = v._given.pct ? R(v.pct / 100 * S) : lim, D = Math.min(C, lim), over = C - D;
    var T0 = v.epfer + v.saf, T1 = T0 + C, X0 = Math.max(0, T0 - CAP), X1 = Math.max(0, T1 - CAP);
    var acc0 = R(X0 / 2 * ret), acc1 = R(X1 / 2 * ret);
    var o = { regime: rg, other: v.other, age: v.age };
    var t0 = TB.tax.compute(Object.assign({}, o, { salary: v.salary + X0 + acc0, dedOld: v.ded }));
    var t1 = TB.tax.compute(Object.assign({}, o, { salary: v.salary + X1 + acc1, dedOld: v.ded + D, dedNew: D }));
    return { rg: rg, rate: rate, lim: lim, C: C, D: D, over: over, T1: T1, X0: X0, X1: X1, acc0: acc0, acc1: acc1,
      t0: t0.total, t1: t1.total, saved: t0.total - t1.total, take: t0.total - t1.total - C };
  }

  TB.tool({
    calc: function (v) {
      var S = v.basic + v.da;
      if (!S) return { empty: true, emptySub: "Enter your basic pay: the NPS limit is a share of basic pay and DA." };
      if (!v.salary) return { empty: true, emptySub: "Enter your gross salary, so the tax can be worked out." };
      if (v.salary < S) return { empty: true, emptySub: "Your gross salary is less than your basic pay and DA. Gross salary includes both: check the figures." };
      if (v._given.pct && !(v.pct >= 0 && v.pct <= 100)) return { empty: true, emptySub: "Enter the contribution as a percentage of basic pay and DA, from 0 to 100." };
      var ret = v._given.ret ? v.ret / 100 : 0.09, g = v._given.grow ? v.grow / 100 : 0.05;
      if (ret > 0.3 || g > 0.3) return { empty: true, emptySub: "Returns or pay rises above 30% a year aren’t realistic: lower them." };
      var rg = v.regime === "old" ? "old" : "new";
      var me = one(v, rg, S, ret), other = one(v, rg === "new" ? "old" : "new", S, ret);
      if (me.C > v.salary) return { empty: true, emptySub: "That contribution is more than your whole salary. Lower the percentage." };

      var years = v._given.age && v.age > 0 && v.age < 60 ? 60 - v.age : 0, P = years ? pot(me.C, years, ret, g) : null;
      var costs = me.saved < 0, savedLab = costs ? "Extra tax a year" : "Tax saved a year", savedVal = Math.abs(me.saved);
      var verdict = costs ? "Employer NPS adds <em>" + M(-me.saved) + "</em> to your tax a year" : "Employer NPS saves you <em>" + M(me.saved) + "</em> in tax a year";
      var sub = "Your employer puts in " + M(me.C) + " (" + T.pct(me.C / S, 1) + " of basic pay and DA); you can deduct up to " + M(me.lim) + " in the " + A.name(rg) + ". " +
        "If it comes out of your salary, your take-home falls by " + M(-me.take) + " a year, " + M(R(-me.take / 12)) + " a month, while " + M(me.C) + " goes into your pension.";
      if (me.take >= 0) sub = "Your employer puts in " + M(me.C) + "; the tax saved covers it, so your take-home doesn’t fall.";

      var hint = "";
      if (me.X1) hint = "<b>Over the ₹7.5 lakh cap.</b> Your employer’s EPF, NPS and superannuation come to " + M(me.T1) + " a year; the " + M(me.X1) + " above ₹7.5 lakh is taxed as a perk, and so are the returns on it each year (about " + M(me.acc1) + " this year at " + T.pct(ret, 1) + ", growing as the excess builds up).";
      else hint = "<b>Room under the ₹7.5 lakh cap:</b> " + M(CAP - me.T1) + ". Your employer’s EPF, NPS and superannuation together stay under it, so none of it is taxed as a perk.";
      if (me.over) hint += " " + M(me.over) + " of the NPS is above the " + T.pct(me.rate) + " limit and is taxed as salary" + (rg === "old" && v.emp !== "govt" ? "; in the new regime the limit is 14%." : ".");
      if (costs) hint = "<b>It adds tax instead of saving it.</b> What is taxed as a perk or as salary is more than the deduction. " + hint;

      var work = [
        ["Salary for the NPS limit", "Basic pay plus DA", S],
        ["Deduction limit", T.pct(me.rate) + " of it in the " + A.name(rg) + (rg === "old" ? (v.emp === "govt" ? ", for a government employer" : ", for a private employer") : ""), me.lim],
        ["Employer’s contribution", v._given.pct ? T.pct(v.pct / 100, 1) + " of basic pay and DA" : "Up to the limit", me.C],
        ["Deducted", "The lower of the two", me.D]
      ];
      if (me.over) work.push(["Taxed as salary", "The part above the limit", me.over]);
      work.push(["Employer’s EPF, NPS and superannuation", M(v.epfer) + " + " + M(me.C) + " + " + M(v.saf), me.T1]);
      if (me.X1) work.push(["Above ₹7.5 lakh, taxed as a perk", "", me.X1], ["Returns on the excess, taxed this year", "Half a year at " + T.pct(ret, 1) + " (rule 16), an estimate", me.acc1]);
      work.push(["Tax without employer NPS", "The same money paid as salary", me.t0], ["Tax with it", "", me.t1], [costs ? "Extra tax" : "Tax saved", costs ? "Tax with it minus tax without" : "", savedVal],
        ["Change in take-home", "Tax saved minus the contribution", me.take]);
      if (P) work.push(["Pension pot at 60", years + " years of contributions rising " + T.pct(g, 1) + " a year, earning " + T.pct(ret, 1), R(P.pot)]);

      var lab = function (x) { return (x.rg === "new" ? "New regime" : "Old regime") + ", up to " + T.pct(x.rate); };
      var cmp = (rg === "new" ? [me, other] : [other, me]).map(function (x) {
        return { label: lab(x), value: x.saved < 0 ? M(-x.saved) + " more tax" : x.saved, win: x.t1 < (x === me ? other.t1 : me.t1),
          rows: [["Contribution", x.C], ["Tax with it", x.t1], ["Take-home change", x.take]] };
      });
      var notes = ["This assumes your employer moves the contribution out of your salary, as most corporate NPS plans do. If it is paid on top of your salary, your take-home doesn’t fall at all.",
        "The pot is before tax and inflation, at the return you chose. At 60 part of it can come out as a lump sum, tax-free up to 60% of the pot; PFRDA’s rules set how much must buy an annuity, and the pension from it is taxed."];
      if (me.over && me.X1) notes.push("When the NPS is above the deductible limit and the total is also above ₹7.5 lakh, this adds both, as the two rules read. Ask your employer how its payroll treats it.");

      return {
        verdict: verdict, sub: sub, cmp: cmp,
        rows: [["Employer’s NPS a year", me.C], ["Deducted from your income", me.D], [savedLab, savedVal], ["Take-home change a year", me.take],
          me.X1 ? ["Taxed as a perk, above ₹7.5 lakh", me.X1] : null, me.acc1 ? ["Returns on the excess, taxed (estimate)", me.acc1] : null,
          P ? ["Pension pot at 60 from this", R(P.pot)] : null, P ? ["Of which contributions", R(P.paid)] : null],
        hint: hint, work: work, notes: notes,
        n: { lim: me.lim, C: me.C, D: me.D, over: me.over, total: me.T1, X: me.X1, acc: me.acc1, t0: me.t0, t1: me.t1, saved: me.saved,
          take: me.take, otherSaved: other.saved, pot: P ? R(P.pot) : 0, paid: P ? R(P.paid) : 0, years: years },
        share: costs ? "My employer’s NPS contribution adds " + M(-me.saved) + " to my tax a year." : "My employer’s NPS contribution saves me " + M(me.saved) + " in tax a year.",
        csv: [["Item", "New regime", "Old regime"]].concat((function () {
          var n = me.rg === "new" ? me : other, o = me.rg === "new" ? other : me;
          return [["Deduction limit", n.lim, o.lim], ["Contribution", n.C, o.C], ["Deducted", n.D, o.D], ["Tax without", n.t0, o.t0],
            ["Tax with", n.t1, o.t1], ["Tax saved", n.saved, o.saved], ["Take-home change", n.take, o.take]];
        })())
      };
    }
  });
})();

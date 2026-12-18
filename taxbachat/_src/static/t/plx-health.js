/* Health insurance cover calculator: a rule-of-thumb target cover for the family and for parents, the gap after
   existing cover, a base and super top-up split, and the 80D deduction and old-regime tax it saves. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, P = window.PLX;
  var TIER = { metro: 1000000, big: 750000, other: 500000 };
  var TIERN = { metro: "a metro", big: "a large city", other: "a smaller city or town" };
  var ageMult = function (a) { return a >= 60 ? 1.3 : a >= 45 ? 1.15 : 1; };
  var ageWhy = function (a) { return a >= 60 ? "×1.30: oldest person is 60 or older" : a >= 45 ? "×1.15: oldest person is 45 to 59" : "×1.00: oldest person is under 45"; };

  TB.tool({
    calc: function (v) {
      var fam = P.ages(v.ages), par = v.parents ? P.ages(v.pages) : [];
      if (!fam.length) return { empty: true, emptySub: "Enter the ages of the people you cover, you first, for example 35, 33, 5." };
      var tier = TIER[v.tier] ? v.tier : "metro";
      var infl = Math.min(1, P.pick(v, "infl", 10) / 100), yrs = Math.min(60, Math.max(0, +v.years || 0));   // 60 years at most: beyond that the growth figure is meaningless
      var base = TIER[tier], bill = v.bill || 0;
      var stay = Math.max(base, bill);
      var grow = Math.pow(1 + infl, yrs);
      var oldest = Math.max.apply(null, fam), poldest = par.length ? Math.max.apply(null, par) : 0;
      var cond = v.cond ? 1.25 : 1, pcond = v.pcond ? 1.25 : 1;
      var T1 = stay * grow * ageMult(oldest) * cond;
      var T2 = v.parents ? stay * grow * ageMult(poldest || 60) * pcond : 0;

      var plan = function (target, pers, emp) {
        var have = pers + emp, gap = Math.max(0, target - have), gapSafe = Math.max(0, target - pers);
        var baseTarget = Math.min(target, 500000);
        var addBase = Math.max(0, baseTarget - pers);
        var top = P.up(Math.max(0, target - Math.max(pers, baseTarget) - emp), 500000);
        return { have: have, gap: gap, gapSafe: gapSafe, addBase: addBase, top: top, ded: Math.max(pers, baseTarget) };
      };
      var A = plan(T1, v.pers, v.emp), B = v.parents ? plan(T2, v.ppers, 0) : null;

      // 80D, old regime: one limit for you, your spouse and children together, and one for parents together.
      var senior = (fam[0] >= 60) || (fam.length > 1 && fam[1] >= 60);
      var psenior = par.some(function (a) { return a >= 60; });
      var LT = TB.tax.L, limS = senior ? LT.d80Senior : LT.d80, limP = psenior ? LT.d80Senior : LT.d80;
      var dS = Math.min(limS, v.prem), dP = v.parents ? Math.min(limP, v.pprem) : 0, D = dS + dP;
      var tax = null;
      if (v.inc && D) {
        var t0 = TB.tax.compute({ regime: "old", age: fam[0], other: v.inc, std: 0 });
        var t1 = TB.tax.compute({ regime: "old", age: fam[0], other: Math.max(0, v.inc - D), std: 0 });
        tax = { before: t0.total, after: t1.total, saved: t0.total - t1.total };
      }

      var verdict = "Aim for about <em>" + T.lakh(R(T1)) + "</em> of cover for your family";
      var sub = A.gap ? "You are about " + T.lakh(R(A.gap)) + " short while your employer cover lasts, and " + T.lakh(R(A.gapSafe)) + " short without it." :
        (A.gapSafe ? "Your cover meets the target, but " + T.lakh(R(A.gapSafe)) + " of it depends on employer cover that ends if you leave the job." : "Your cover meets the target.");
      var rows = [
        ["Target cover, you and family", R(T1)], ["Cover you have: personal", v.pers], ["Cover you have: employer group", v.emp],
        ["Gap with employer cover", R(A.gap)], ["Gap without employer cover", R(A.gapSafe)],
        A.addBase ? ["Add to your base policy", R(A.addBase)] : null,
        A.top ? ["Super top-up to add", A.top] : null
      ];
      if (B) rows.push(["Target cover, parents", R(T2)], ["Parents’ existing cover", v.ppers], ["Gap, parents", R(B.gap)], B.top ? ["Super top-up for parents", B.top] : null);
      var work = [
        ["Cost of one serious hospital stay today", v.bill > base ? "Your recent bill of " + M(v.bill) + ", higher than the " + M(base) + " placeholder for " + TIERN[tier] : "Placeholder for " + TIERN[tier] + ", an estimate you can replace with a recent bill", stay],
        ["Grown for " + yrs + " years at " + T.pct(infl, 1), "Medical inflation is an estimate: × " + grow.toFixed(4), R(stay * grow)],
        ["Age adjustment", ageWhy(oldest), R(stay * grow * ageMult(oldest))]
      ];
      if (v.cond) work.push(["Pre-existing condition", "×1.25: more claims are likely, and waiting periods apply", R(T1)]);
      work.push(["Target cover, you and family", "", R(T1)], ["Less cover you have", M(v.pers) + " personal + " + M(v.emp) + " employer", -A.have], ["Gap", "", R(A.gap)]);
      if (A.addBase || A.top) work.push(["Suggested split", "Base up to ₹5 lakh in your own name (" + M(R(A.addBase)) + " more), then a super top-up with a deductible of " + M(R(A.ded)) + " for the rest, in steps of ₹5 lakh", A.top]);
      if (B) work.push(["Parents: target", "Same sum, with the parents’ age and condition adjustments", R(T2)], ["Parents: gap", "After " + M(v.ppers) + " of cover", R(B.gap)]);
      if (v.prem || v.pprem) {
        work.push(["80D limit, you and family", senior ? "₹50,000: you or your spouse is 60 or older" : "₹25,000", limS], ["80D counted, you and family", "Smaller of premium and limit", dS]);
        if (v.parents) work.push(["80D limit, parents", psenior ? "₹50,000: a parent is 60 or older" : "₹25,000", limP], ["80D counted, parents", "Smaller of premium and limit", dP]);
        if (tax) work.push(["Tax saved in the old regime", "Old-regime tax on " + M(v.inc) + " is " + M(tax.before) + "; after " + M(D) + " it is " + M(tax.after), tax.saved]);
      }
      var notes = ["The target is a planning rule of thumb, not an insurer’s or IRDAI’s figure. Premiums are left out because no official premium table exists to quote."];
      if (!v.inc && D) notes.push("Enter your old-regime taxable income to see the tax saved.");
      var hint = (v.emp && !v.pers) ? "<b>Employer cover is not yours.</b> It ends when you leave or retire. Keep a personal policy of at least ₹5 lakh alongside it." : "";
      return {
        verdict: verdict, sub: sub, rows: rows, work: work, notes: notes, hint: hint,
        html: D ? "<p class=\"sp\">80D deduction on the premiums you entered: <b>" + M(D) + "</b>" + (tax ? ", saving about <b>" + M(tax.saved) + "</b> in the old regime." : ".") + " The new regime has no health insurance deduction.</p>" : "",
        n: { target: R(T1), targetPar: R(T2), gap: R(A.gap), gapSafe: R(A.gapSafe), addBase: R(A.addBase), top: A.top, deductible: R(A.ded), gapPar: B ? R(B.gap) : 0, topPar: B ? B.top : 0, d80: D, saved: tax ? tax.saved : 0, limS: limS, limP: limP }
      };
    }
  });
})();

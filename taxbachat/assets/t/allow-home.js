/* Home loan tax calculator: interest (section 24(b), now section 22 of the Income-tax Act, 2025), principal and
   stamp duty in 80C (now section 123), pre-construction interest in five parts, a let-out home's loss (set off up
   to ₹2 lakh in the old regime, section 109; carried forward 8 years, section 110; neither in the new regime,
   section 202), a joint loan, and the first-home deductions 80EE and 80EEA (now sections 130 and 131).
   Both regimes side by side. Uses TB.allow from allow-common.js. */
(function () {
  var T = TB.T, A = TB.allow, R = Math.round, M = T.money, L = TB.tax.L;
  var STEP = { "2026": 1, "2025": 2, "2024": 3, "2023": 4, "2022": 5 };

  TB.tool({
    render: function (r, v) {
      A.toggle(v);
      // round-105 H9: the other old-regime boxes are folded, so say when none is filled in. English on every page.
      var p = document.getElementById("hl-tip"), g = v._given || {}, on = !r.empty && !!v.salary && v.pos !== "no" && !g.hrax && !g.epf && !g.c80 && !g.dedx;
      if (p) {
        p.hidden = !on;
        p.textContent = on ? "The old-regime tax here counts no EPF, HRA or other deductions yet. Add yours in the section above: EPF shares the 80C limit with the principal, so the saving can change." : "";
      }
    },
    calc: function (v) {
      var let_ = v.use === "let", fix = v.purpose === "fix", notYet = v.pos === "no";
      var s = v._given.share ? v.share / 100 : 1;
      if (v._given.share && !(v.share > 0 && v.share <= 100)) return { empty: true, emptySub: "Your share should be more than 0% and at most 100%." };
      if (!v.home && !v.prin && !v.pre && !(let_ && v.rentin)) return { empty: true, emptySub: "Enter the interest and principal you pay this year, from your lender’s certificate." };
      if (let_ && v.mtax > v.rentin && v.rentin) return { empty: true, emptySub: "The property tax is more than the rent. Check the two figures." };

      var I = v.home * s, P = v.prin * s, step = STEP[v.pos] || 0, pre5 = step && v.pre ? v.pre * s / 5 : 0;
      var cap = fix || v.late ? L.home24bLow : L.home24b;
      if (notYet) { I = 0; pre5 = 0; }

      // Income from the house in each case.
      var av = let_ ? Math.max(0, (v.rentin - v.mtax) * s) : 0, std = R(av * 0.3), nav = av - std;
      var dedCur = 0, dedPre = 0, lostI = 0, lostPre = 0, hpOld, hpNew, hpBase = nav;
      if (let_) {
        dedCur = I; dedPre = pre5;
        hpOld = hpNew = R(nav - I - pre5);
      } else {
        dedCur = Math.min(I, cap); dedPre = Math.min(pre5, cap - dedCur);
        lostI = I - dedCur; lostPre = pre5 - dedPre;
        hpOld = -R(dedCur + dedPre); hpNew = 0; hpBase = 0;
      }
      var setoff = hpOld < 0 ? Math.min(-hpOld, L.hpLoss) : 0, cf = hpOld < 0 ? Math.max(0, -hpOld - L.hpLoss) : 0;
      var newLost = let_ && hpNew < 0 ? -hpNew : 0;

      // 80EE (section 130) or 80EEA (section 131): interest left over after section 22, for a bought home.
      var e80 = !let_ && !fix && !notYet ? (v.first === "ee" ? 50000 : v.first === "eea" ? 150000 : 0) : 0;
      var extra80 = R(Math.min(e80, lostI));

      // 80C (section 123): principal and stamp duty for buying or building, once the home is finished.
      var pIn = !fix && !notYet ? P + v.stamp : 0;
      var base80 = Math.min(L.c80, v.epf + v.c80), c80use = R(Math.min(Math.max(0, L.c80 - v.epf - v.c80), pIn));
      var salOld = Math.max(0, v.salary - v.hrax), inc = { other: v.other, age: v.age };
      var oB = TB.tax.compute(Object.assign({ regime: "old", salary: salOld, hp: hpBase, dedOld: base80 + v.dedx }, inc));
      var oW = TB.tax.compute(Object.assign({ regime: "old", salary: salOld, hp: hpOld, dedOld: base80 + c80use + v.dedx + extra80 }, inc));
      var nB = TB.tax.compute(Object.assign({ regime: "new", salary: v.salary, hp: hpBase }, inc));
      var nW = TB.tax.compute(Object.assign({ regime: "new", salary: v.salary, hp: hpNew }, inc));
      var oSave = oB.total - oW.total, nSave = nB.total - nW.total;
      var lowB = Math.min(oB.total, nB.total), lowW = Math.min(oW.total, nW.total), save = lowB - lowW;
      var best = oW.total < nW.total ? "old" : "new", diff = Math.abs(oW.total - nW.total);
      var dedOldAll = R(dedCur + dedPre), noInc = !v.salary && !v.other && !av;

      var verdict, sub;
      if (notYet) {
        verdict = "Nothing to deduct until the home is finished: <em>" + M(0) + "</em>";
        sub = "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.";
      } else if (noInc) {
        verdict = "You can deduct <em>" + M(dedOldAll + c80use + extra80) + "</em> in the old regime";
        sub = "Add your salary or other income to see what that saves in tax, and which regime is cheaper.";
      } else {
        verdict = "Your home loan saves <em>" + M(save) + "</em> in tax this year";
        sub = "Old regime: " + M(oW.total) + " (" + M(oSave) + " less than without the loan). New regime: " + M(nW.total) +
          (let_ ? " (" + M(nSave) + " less)" : ", where a home you live in gets nothing") + ". The " + A.name(best) + " is cheaper" + (diff ? " by " + M(diff) : "") + ".";
      }

      var hint = "";
      if (notYet) hint = "<b>Keep every interest certificate.</b> Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.";
      else if (!let_ && lostI + lostPre - extra80 > 0) hint = "<b>" + M(R(lostI + lostPre - extra80)) + " of interest gets no deduction.</b> A home you live in is capped at " + M(cap) + " a year in the old regime" + (cap === L.home24bLow ? " because the loan is for repairs or the home was finished more than five years after the year you borrowed" : "") + (extra80 ? ", after 80EE or 80EEA" : "") + ". Letting the home out would make all the interest count against the rent.";
      else if (let_ && cf) hint = "<b>" + M(cf) + " of the loss carries forward.</b> In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years. In the new regime the whole loss of " + M(newLost) + " is lost.";
      else if (let_ && newLost) hint = "<b>The new regime can’t use the loss.</b> Your " + M(newLost) + " loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward. In the old regime all of it comes off this year.";
      else if (!let_ && best === "new" && !noInc) hint = "<b>The new regime is still cheaper.</b> A home you live in gives nothing in the new regime, yet the old regime costs you " + M(diff) + " more even with the loan. Interest and principal help only if your old-regime deductions add up to more.";
      if (v.hrax && !let_) hint += (hint ? " " : "") + "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.";

      var rows = [
        s < 1 ? ["Your share of the interest", R(I)] : null,
        let_ ? ["Rent after property tax", av] : null,
        let_ ? ["Less 30% for repairs", -std] : null,
        ["Interest deducted, old regime", R(dedCur)],
        pre5 ? ["Pre-construction interest, part " + step + " of 5", R(dedPre)] : null,
        !let_ && lostI + lostPre ? ["Interest above the limit", R(lostI + lostPre)] : null,
        extra80 ? [(v.first === "ee" ? "80EE" : "80EEA") + " on interest above the limit", extra80] : null,
        c80use || pIn ? ["Principal and stamp duty in 80C", c80use] : null,
        let_ ? ["Income or loss from the house", hpOld] : null,
        cf ? ["Loss carried forward, old regime", cf] : null,
        newLost ? ["Loss lost in the new regime", newLost] : null,
        ["Old regime tax", oW.total], ["New regime tax", nW.total]
      ];
      if (s < 1) rows.push(["Your co-owner’s share: interest", R(v.home - I)], ["Your co-owner’s share: principal", R(v.prin - P)]);

      var work = [];
      if (s < 1) work.push(["Your share", T.pct(s, 1) + " of the interest " + M(v.home) + " and principal " + M(v.prin), R(I + P)]);
      if (let_) work.push(["Rent less property tax", M(R(v.rentin * s)) + " − " + M(R(v.mtax * s)), av], ["Less 30% standard deduction", "Whatever you spend on repairs", -std],
        ["Less interest", "In full, in both regimes", -R(I)]);
      else work.push(["Interest", "Capped at " + M(cap) + " for a home you live in, old regime only", R(dedCur)]);
      if (pre5) work.push(["Pre-construction interest", M(R(v.pre * s)) + " ÷ 5, part " + step + " of 5" + (let_ ? "" : ", inside the same cap"), let_ ? -R(pre5) : R(dedPre)]);
      work.push([let_ ? "Income from the house" : "Loss from the house, old regime", let_ ? "Negative is a loss" : "", hpOld]);
      if (setoff) work.push(["Set off against other income, old regime", "Up to " + T.lakh(L.hpLoss) + " a year", -setoff]);
      if (cf) work.push(["Carried forward, old regime", "Against house income for up to 8 years", cf]);
      if (extra80) work.push([v.first === "ee" ? "80EE" : "80EEA", "Interest above the limit, up to " + M(e80), extra80]);
      work.push(["80C room left", M(L.c80) + " less EPF " + M(v.epf) + " and other 80C " + M(v.c80), Math.max(0, L.c80 - v.epf - v.c80)],
        ["Principal and stamp duty used", M(R(pIn)) + " paid", c80use],
        ["Old regime tax without the loan", "", oB.total], ["Old regime tax with it", "", oW.total],
        ["New regime tax without the loan", "", nB.total], ["New regime tax with it", let_ ? "Interest comes off the rent; a loss isn’t set off" : "Nothing for a home you live in", nW.total],
        ["Saved", "Cheaper regime without the loan minus cheaper regime with it", save]);

      var notes = ["The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.",
        "To use the old regime you must file your return by the due date, 31 July for most salaried people."];
      if (s < 1) notes.push("Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own " + T.lakh(L.home24b) + " and " + T.lakh(L.c80) + " limits.");
      if (v.first && v.first !== "no") notes.push(v.first === "ee" ? "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then." :
        "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.");

      return {
        verdict: verdict, sub: sub,
        cmp: notYet ? null : [
          { label: "Old regime", value: oW.total, win: best === "old", rows: [["Interest deducted", dedOldAll], ["Principal in 80C", c80use], extra80 ? ["80EE or 80EEA", extra80] : null, ["Saved by the loan", oSave]].filter(Boolean) },
          { label: "New regime", value: nW.total, win: best === "new", rows: let_ ? [["Interest deducted", R(I + pre5)], ["Loss not used", newLost], ["Saved by the loan", nSave]] : [["Interest deducted", 0], ["Principal", 0], ["Saved by the loan", nSave]] }
        ],
        rows: rows, hint: hint, work: work, notes: notes,
        n: { save: save, oSave: oSave, nSave: nSave, oldTax: oW.total, newTax: nW.total, oldBase: oB.total, newBase: nB.total,
          ded: dedOldAll, pre5: R(pre5), lost: R(lostI + lostPre), c80: c80use, extra80: extra80, hp: hpOld, setoff: setoff, cf: cf, newLost: newLost,
          coI: R(v.home - I), coP: R(v.prin - P) },
        share: notYet ? "My home isn’t finished yet, so nothing is deductible this year." : "My home loan saves me " + M(save) + " in tax this year.",
        csv: [["Item", "Old regime", "New regime"], ["Interest deducted", dedOldAll, let_ ? R(I + pre5) : 0], ["Principal in 80C", c80use, 0],
          ["80EE or 80EEA", extra80, 0], ["Tax without the loan", oB.total, nB.total], ["Tax with the loan", oW.total, nW.total], ["Saved", oSave, nSave]]
      };
    }
  });
})();

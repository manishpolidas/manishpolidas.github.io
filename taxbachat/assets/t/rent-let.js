/* Rental income tax calculator: a let-out home under the Income-tax Act, 2025 (sections 20 to 24, 109, 110, 202).
   Annual value (the higher of expected and actual rent, with vacancy relief), municipal tax, 30%, interest,
   co-owner share, the loss rule in each regime, TDS by the tenant (section 393), and total tax through TB.tax. */
(function () {
  var T = TB.T, R = Math.round, M = T.money, TL = TB.tax.L;
  var LIMIT = 50000;

  var tdsAsked = false;   // round-105 H26
  var cfg = {
    render: function (r) {   // round-105 H26: "Your tenant" is folded; open it when the rent passes the TDS limit. It can be shut again.
      var on = !r.empty && r.n.tds > 0, e = document.querySelector('#tf [data-seg="tenant"]'), d = e && e.closest("details");
      if (on && !tdsAsked && d) d.open = true;
      tdsAsked = on;
    },
    calc: function (v) {
      var gv = function (k) { return v._given[k]; };
      var s = gv("share") ? v.share / 100 : 1;
      if (gv("share") && !(v.share > 0 && v.share <= 100)) return { empty: true, emptySub: "Your share should be more than 0% and at most 100%." };
      var months = gv("months") ? v.months : 12;
      if (months < 0 || months > 12) return { empty: true, emptySub: "Months let out should be between 0 and 12." };
      if (!v.rent && !v.exp && !v.int && !v.mtax && !v.pre && !v.bf) return { empty: true, emptySub: "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house." };
      var gross = v.rent * months;
      if (v.unreal > gross) return { empty: true, emptySub: "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures." };
      var A = gross - v.unreal;                       // actual rent received or receivable (21(1)(b), 21(4))
      var vac = months < 12;
      var E = gv("exp") ? v.exp * 12 : (vac ? v.rent * 12 : A);   // rent it could fetch (21(1)(a))
      var relief = vac && A < E;                      // vacancy relief (21(2))
      var AV = relief ? A : Math.max(E, A);
      var AVs = AV * s, mt = Math.min(v.mtax * s, AVs);
      var NAV = Math.max(0, AVs - mt), std = R(NAV * 0.3);
      var I = v.int * s, step = +v.prey || 0, pre5 = step && v.pre ? v.pre * s / 5 : 0;
      var inc = R(NAV - std - I - pre5), bfUsed = 0, bfLeft = v.bf;
      if (v.bf && inc > 0) { bfUsed = Math.min(v.bf, inc); bfLeft = v.bf - bfUsed; inc -= bfUsed; }
      var loss = inc < 0 ? -inc : 0;
      // Set off only what the other income can absorb (sections 109, 110): old-regime salary after the standard deduction, plus other income.
      var absorb = Math.max(0, (+v.salary || 0) - TL.stdOld) + Math.max(0, +v.other || 0);
      var setoff = Math.min(loss, TL.hpLoss, absorb), cfNow = loss - setoff;
      var other = { salary: v.salary, other: v.other, age: v.age };
      var oB = TB.tax.compute(Object.assign({ regime: "old", hp: 0, dedOld: v.ded }, other));
      var oW = TB.tax.compute(Object.assign({ regime: "old", hp: inc, dedOld: v.ded }, other));
      var nB = TB.tax.compute(Object.assign({ regime: "new", hp: 0 }, other));
      var nW = TB.tax.compute(Object.assign({ regime: "new", hp: inc }, other));
      var oAdd = oW.total - oB.total, nAdd = nW.total - nB.total;
      var best = oW.total < nW.total ? "old" : "new", diff = Math.abs(oW.total - nW.total);
      var noOther = !v.salary && !v.other;

      // TDS the tenant may cut: 2% from an individual or HUF tenant, 10% from a company, firm or audited tenant.
      var co = v.tenant === "co", rate = co ? 0.1 : 0.02;
      var tdsOn = v.rent > LIMIT, tds = tdsOn ? R(gross * rate) : 0;

      var verdict, sub;
      if (inc > 0) verdict = "Your income from this house: <em>" + M(inc) + "</em>";
      else if (inc < 0) verdict = "Your loss from this house: <em>" + M(loss) + "</em>";
      else verdict = "Nothing is taxed on this house: <em>" + M(0) + "</em>";
      if (noOther) sub = "Add your salary or other income to see the tax it adds. The house shows " + (inc < 0 ? "a loss of " + M(loss) : "income of " + M(inc)) + " after the 30% deduction and interest.";
      else if (inc < 0)   // a loss lowers tax only in the old regime, up to ₹2 lakh (section 109); the new regime does not set it off
        sub = (oAdd < 0 ? "It cuts your tax in the old regime by " + M(-oAdd) + ", as up to ₹2 lakh of the loss comes off your other income"
          : "It doesn’t lower your tax in the old regime, which is " + M(oW.total) + " with or without the loss") +
          ". In the new regime the loss can’t reduce your other income, so your tax there is unchanged. You pay "
          + M(Math.min(oW.total, nW.total)) + " in all in the " + best + " regime" + (diff ? ", " + M(diff) + " less than in the other" : "") + ".";
      else sub = "It adds " + M(oAdd) + " to your tax in the old regime and " + M(nAdd) + " in the new. You pay " + M(Math.min(oW.total, nW.total)) + " in all in the " + best + " regime" + (diff ? ", " + M(diff) + " less than in the other" : "") + ".";

      var hint = "";
      if (loss) {
        hint = "<b>A loss of " + M(loss) + ".</b> Old regime: " + M(setoff) + " comes off your other income this year" + (cfNow ? " and " + M(cfNow) + " carries forward for 8 years, against house property income only" : "") +
          ". New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward.";
      } else if (relief) hint = "<b>Vacancy relief.</b> The home stood empty for " + (12 - months) + " months and the rent fell below what it could fetch, so the annual value is the " + M(R(A)) + " you received, not the " + M(R(E)) + " it could earn.";
      else if (A < E) hint = "<b>The annual value is the higher figure.</b> The home could fetch " + M(R(E)) + ", more than the " + M(R(A)) + " you got, and vacancy relief applies only if the home was empty for part of the year.";
      if (tdsOn) hint += (hint ? " " : "") + "<b>Your tenant should cut tax.</b> Rent above ₹50,000 a month: about " + M(tds) + " at " + (co ? "10%" : "2%") + ", which you claim as credit in your return.";

      var rows = [
        ["Annual value" + (s < 1 ? ", your share" : ""), R(AVs)],
        mt ? ["Less property tax you paid", -R(mt)] : null,
        ["Less 30% standard deduction", -std],
        I ? ["Less home-loan interest", -R(I)] : null,
        pre5 ? ["Less pre-construction interest, part " + step + " of 5", -R(pre5)] : null,
        bfUsed ? ["Less loss brought forward", -bfUsed] : null,
        loss ? ["Loss from house property", loss] : ["Income or loss from house property", inc],
        loss ? ["Set off against other income, old regime", setoff] : null,
        cfNow ? ["Carried forward, old regime", cfNow] : null,
        bfLeft ? ["Earlier loss still to carry forward", bfLeft] : null,
        ["Old regime tax", oW.total], ["New regime tax", nW.total],
        tdsOn ? ["TDS your tenant may cut", tds] : null
      ];

      var work = [["Rent for the year", M(v.rent) + " × " + months + " months", R(gross)]];
      if (v.unreal) work.push(["Less rent you couldn’t recover", "Left out if the tenant defaulted and you took the steps the rules ask", -R(v.unreal)]);
      if (gv("exp") || vac) work.push(["Rent it could fetch", gv("exp") ? M(v.exp) + " × 12" : M(v.rent) + " × 12", R(E)]);
      work.push(["Annual value", relief ? "Empty part of the year and the rent is lower, so the rent received" : "The higher of the rent it could fetch and the rent received", R(AV)]);
      if (s < 1) work.push(["Your share", T.pct(s, 1) + " of the annual value", R(AVs)]);
      if (mt) work.push(["Less property tax paid", "Tax you paid to the local body in the year" + (s < 1 ? ", your share" : ""), -R(mt)]);
      work.push(["Net annual value", "", R(NAV)], ["Less 30%", "A flat allowance for repairs; no bills needed", -std]);
      if (I) work.push(["Less interest", "In full for a let-out home" + (s < 1 ? ", your share" : ""), -R(I)]);
      if (pre5) work.push(["Less pre-construction interest", M(R(v.pre * s)) + " ÷ 5", -R(pre5)]);
      if (bfUsed) work.push(["Less loss brought forward", "Set off against house property income only", -bfUsed]);
      work.push(["Income or loss from house property", "A minus sign is a loss", inc]);
      if (loss) work.push(["Set off this year, old regime", "Up to ₹2 lakh against other income (section 109)", -setoff]);
      if (cfNow) work.push(["Carried forward", "Up to 8 years, against house property income (section 110)", cfNow]);
      work.push(["Old regime tax without the house", "", oB.total], ["Old regime tax with it", "", oW.total],
        ["New regime tax without the house", "", nB.total], ["New regime tax with it", loss ? "A loss can’t reduce other income" : "", nW.total]);
      if (tdsOn) work.push(["TDS", M(R(gross)) + " × " + (co ? "10%" : "2%") + "; the rent is more than ₹50,000 a month", tds]);

      var notes = ["Rent from a shop or office you own is house property income too, unless you run a business from it yourself.",
        "To use the old regime a salaried person must file by the due date.",
        "Co-owners each report their own share, if the deed shows the shares and each paid from their own money."];
      if (loss) notes.push("<span lang=\"en-IN\">Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.</span>");
      if (bfUsed) notes.push("<span lang=\"en-IN\"><b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.</span>");
      // round-83: the stricter reading of "owing to such vacancy", as on vacancy-and-unpaid-rent (vacancy-unpaid.js)
      if (relief && gv("exp") && v.rent * 12 - v.unreal < E) notes.push("<span lang=\"en-IN\"><b>Another reading.</b> Section 21(2) gives the relief when the rent is lower “owing to such vacancy”. Your rent would be below " + M(R(E)) + " even with no empty months, so an officer could say vacancy isn’t the reason and use " + M(R(E)) + " as the annual value. This page uses the rent you got; the <a href=\"" + TB.base + "vacancy-and-unpaid-rent-checker/\">vacancy and unpaid rent checker</a> shows both.</span>");
      if (tdsOn) notes.push("TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.");

      return {
        verdict: verdict, sub: sub,
        cmp: [
          { label: "Old regime", value: oW.total, win: best === "old", rows: [oAdd < 0 ? ["House saves", -oAdd] : ["House adds", oAdd], ["Loss set off", setoff]] },
          { label: "New regime", value: nW.total, win: best === "new", rows: [["House adds", nAdd], ["Loss used", 0]] }
        ],
        rows: rows, hint: hint, work: work, notes: notes,
        n: { av: R(AV), avShare: R(AVs), nav: R(NAV), std: std, hp: inc, loss: loss, setoff: setoff, cf: cfNow, bfLeft: bfLeft,
          oldTax: oW.total, newTax: nW.total, oldBase: oB.total, newBase: nB.total, oldAdd: oAdd, newAdd: nAdd, tds: tds, pre5: R(pre5) },
        share: "My income from a let-out house this year is " + M(inc) + " after the 30% deduction and interest.",
        csv: [["Item", "Amount"], ["Annual value (your share)", R(AVs)], ["Property tax", -R(mt)], ["30% deduction", -std], ["Interest", -R(I + pre5)],
          ["Income or loss from house property", inc], ["Old regime tax", oW.total], ["New regime tax", nW.total]]
      };
    }
  };
  // Other pages load this script for TB.calc only (coowner-rent.js, vacancy-unpaid.js); the form is run on its own page.
  var SLUG = "rental-income-tax-calculator", f = document.getElementById("tf");
  TB.calc[SLUG] = cfg.calc;
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool(cfg);
})();

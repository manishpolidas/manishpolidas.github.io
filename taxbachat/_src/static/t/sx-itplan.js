/* IT employee tax planner: fixed pay, bonus, RSU vests, ESOP exercise, PF, employer NPS, HRA, home loan, 80C, 80D and other income
   brought together. Tax in both regimes through TB.tax, the monthly TDS, what RSU and ESOP add, the ₹7.5 lakh cap on employer
   contributions and a ranked list of next steps. */
(function () {
  var T = TB.T, R = Math.round, M = T.money, CAP = 750000, L = TB.tax.L;
  var link = function (slug, text) { return "<a href=\"" + TB.base + slug + "/\">" + text + "</a>"; };

  // 80D (section 126) limits: you and family 25,000 (50,000 if you are 60 or older); parents 25,000 (50,000 if a parent is 60 or older).
  var selfLim = function (v) { return v.age >= 60 ? L.d80Senior : L.d80; };
  var parLim = function (v) { return v.parsen === "yes" ? L.d80Senior : L.d80; };

  // A typed basic pay is used as typed, 0 included (then no HRA is exempt); only a blank field is taken as 40% of fixed pay.
  var basicGiven = function (v) { return v._given ? !!v._given.basic : !!v.basic; };

  // One regime's tax for a set of pay parts. p: fixed, bonus, rsu, esop; o: changes to the inputs (nps, c80, d80, nps1b, rentOn).
  function run(v, rg, p, o) {
    o = o || {};
    var basic = basicGiven(v) ? v.basic : R(0.4 * v.fixed), nps = o.nps != null ? o.nps : v.enps;
    var over = Math.max(0, v.epfer + nps - CAP);
    var gross = p.fixed + p.bonus + p.rsu + p.esop + over;
    var lim = R((rg === "new" ? L.enpsNew : L.enpsOld) * basic), npsD = Math.min(nps, lim);
    var hra = 0;
    if (rg === "old" && v.hra && v.rent) {
      var half = (v.city === "metro" ? 0.5 : 0.4) * basic;
      hra = Math.max(0, Math.min(v.hra, v.rent - 0.1 * basic, half));
    }
    if (rg === "old" && o.hraUpper) hra = Math.min(v.hra, (v.city === "metro" ? 0.5 : 0.4) * basic);
    // Your own NPS (o.nps1b, the suggestion below): TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts
    // under 80CCD(1), up to 10% of basic, inside the 80C limit.
    var own = TB.tax.npsOwn(o.nps1b || 0, L.enpsOld * basic, v.epf + v.c80 + (o.c80 || 0)), c80 = own.c80;
    var d80 = Math.min(selfLim(v), v.d80 + (o.d80 || 0)) + Math.min(parLim(v), v.d80p || 0);
    var dedOld = npsD + c80 + d80 + own.b1;
    var t = TB.tax.compute({ regime: rg, age: v.age, salary: gross - hra, hp: -Math.min(v.home, L.hpLoss), other: v.other, dedOld: dedOld, dedNew: npsD });
    return { t: t, tax: t.total, hra: hra, npsD: npsD, lim: lim, over: over, gross: gross, c80: c80, d80: d80, basic: basic, dedOld: dedOld };
  }

  TB.tool({
    calc: function (v) {
      if (!v.fixed) return { empty: true, emptySub: "Enter your fixed pay for the year (gross salary before bonus and stock) to start." };
      if (v.basic > v.fixed) return { empty: true, emptySub: "Your basic pay is more than your fixed pay. Basic pay is part of fixed pay: check the figures." };
      if (v.hra > v.fixed) return { empty: true, emptySub: "Your HRA is more than your fixed pay. Check the figures." };
      if (v.epf > v.fixed || v.epfer > v.fixed) return { empty: true, emptySub: "Your provident fund is more than your fixed pay. Enter a year’s total, not a lifetime balance." };
      var P = { fixed: v.fixed, bonus: v.bonus, rsu: v.rsu, esop: v.esop }, P0 = { fixed: v.fixed, bonus: 0, rsu: 0, esop: 0 };
      var n = run(v, "new", P), o = run(v, "old", P);
      var best = o.tax < n.tax ? "old" : "new", B = best === "old" ? o : n, W = best === "old" ? n : o;
      var diff = W.tax - B.tax, name = function (r) { return r === "new" ? "new regime" : "old regime"; };
      var basicAssumed = !basicGiven(v);

      // TDS: tax on fixed pay alone is spread over 12 months; each extra part adds its own tax in the month it lands.
      var tFix = run(v, best, P0).tax;
      var tB = run(v, best, { fixed: v.fixed, bonus: v.bonus, rsu: 0, esop: 0 }).tax;
      var tR = run(v, best, { fixed: v.fixed, bonus: v.bonus, rsu: v.rsu, esop: 0 }).tax;
      var addB = tB - tFix, addR = tR - tB, addE = B.tax - tR;

      // Ranked next steps, each worked in the cheaper regime.
      var acts = [];
      var save = function (x) { return Math.max(0, B.tax - x.tax); };
      if (diff > 0) acts.push({ s: diff, t: "Tell payroll to use the " + name(best) + " this year. It saves " + M(diff) + " over the " + name(best === "new" ? "old" : "new") + ".", l: link("old-vs-new", "Old vs new regime") });
      var rate = best === "new" ? L.enpsNew : L.enpsOld, room = Math.max(0, Math.min(R(rate * B.basic) - v.enps, CAP - v.epfer - v.enps));
      if (room > 0) acts.push({ s: save(run(v, best, P, { nps: v.enps + room })), t: "Ask your employer to pay " + M(room) + " more into NPS, up to " + T.pct(rate) + " of basic pay. The contribution comes out of your take-home, so the saving is tax only.", l: link("employer-nps-calculator", "Employer NPS calculator") + " or " + link("salary-structure-optimiser", "salary structure optimiser") });
      if (best === "old") {
        var r80 = Math.max(0, L.c80 - B.c80);
        if (r80) acts.push({ s: save(run(v, best, P, { c80: r80 })), t: "Put " + M(r80) + " more into 80C (PPF, ELSS, life insurance premium, tuition fees). Your PF already uses " + M(Math.min(v.epf, L.c80)) + " of the " + M(L.c80) + " limit.", l: link("missing-tax-benefits", "Missing tax benefits") });
        if (v.d80 < selfLim(v)) acts.push({ s: save(run(v, best, P, { d80: selfLim(v) - v.d80 })), t: "Buy or top up health insurance: premiums up to " + M(selfLim(v)) + " for you and family (80D) are deductible; parents’ premiums have their own limit.", l: link("health-insurance-80d-calculator", "Health insurance 80D calculator") });
        acts.push({ s: save(run(v, best, P, { nps1b: L.nps1b })), t: "Add " + M(L.nps1b) + " of your own NPS contribution (80CCD(1B)): old regime only, over and above 80C.", l: link("nps-calculator", "NPS calculator") });
        if (v.hra && !v.rent) acts.push({ s: save(run(v, best, P, { hraUpper: true })), t: "You get HRA but typed no rent. If you pay rent, give payroll the receipts and the landlord’s PAN; the saving is the most it could be.", l: link("hra-calculator", "HRA calculator") });
        if (!v.home) acts.push({ s: 0, t: "Home loan? Interest up to ₹2 lakh on a home you live in comes off income in the old regime.", l: link("home-loan-tax-calculator", "Home loan tax calculator") });
      } else if (v.rent || v.home || v.c80 || v.d80 || v.d80p) {
        acts.push({ s: 0, t: "Your rent, home-loan interest and 80C/80D amounts don’t count in the new regime. They would need to add up to more than the gap shown above to make the old regime win.", l: link("old-vs-new", "Old vs new regime") });
      }
      if (v.rsu) acts.push({ s: 0, t: "Your RSUs add " + M(addR) + " of tax. Check the value at vest, the shares your employer sells for TDS, and any foreign tax.", l: link("rsu-tax-calculator", "RSU tax calculator") });
      if (v.esop) acts.push({ s: 0, t: "Your ESOP exercise adds " + M(addE) + " of tax. Time the exercise across years if you can: the perquisite is taxed like salary.", l: link("esop-tax-calculator", "ESOP tax calculator") });
      if (v.bonus) acts.push({ s: 0, t: "Your bonus adds " + M(addB) + " of tax. See the TDS in the bonus month.", l: link("bonus-tax-calculator", "Bonus tax calculator") });
      if (v.home && best === "old") acts.push({ s: 0, t: "Check the home-loan interest limit and whether you can claim the principal in 80C.", l: link("home-loan-tax-calculator", "Home loan tax calculator") });
      acts.sort(function (a, b) { return b.s - a.s; });
      var top = acts.filter(function (a) { return a.s > 0; })[0];

      var capTot = v.epfer + v.enps, capOver = Math.max(0, capTot - CAP);
      var cmp = [n, o].map(function (x, i) {
        var rg = i ? "old" : "new";
        return { label: rg === "new" ? "New regime" : "Old regime", value: x.tax, win: rg === best, bar: Math.max(n.tax, o.tax) ? x.tax / Math.max(n.tax, o.tax) : 0,
          rows: [["Taxable income", x.t.ti], ["Tax a month, evenly", R(x.tax / 12)]] };
      });

      var work = [["Fixed pay", "Gross salary before bonus and stock", v.fixed]];
      if (v.bonus) work.push(["Variable bonus", "Taxed as salary", v.bonus]);
      if (v.rsu) work.push(["RSU vests", "Market value on the vest dates, taxed as salary", v.rsu]);
      if (v.esop) work.push(["ESOP exercise perquisite", "Market value on exercise less the price you paid, taxed as salary", v.esop]);
      if (capOver) work.push(["Employer PF and NPS above ₹7.5 lakh", "Taxed as a perk; the interest on the excess is not counted here", capOver]);
      work.push(["Total salary", "Before the standard deduction", B.gross]);
      B.t.lines.forEach(function (l) { if (l[0] !== "Standard deduction" || true) work.push([l[0], "", l[1]]); });
      if (best === "old" && B.hra) work.splice(work.length - B.t.lines.length, 0, ["Less HRA exemption", "Least of HRA, rent over 10% of basic, and " + (v.city === "metro" ? "50%" : "40%") + " of basic", -B.hra]);
      work.push(["Total tax in the " + name(best), "", B.tax]);

      var notes = ["TDS is an estimate: your employer works from the declarations you gave and may spread the extra tax differently. Stock TDS is usually taken by selling shares at vest."];
      if (basicAssumed) notes.push("You left basic pay blank, so it is taken as 40% of fixed pay (" + M(B.basic) + ") for HRA and the NPS limit. Type the figure from your payslip.");
      if (capOver) notes.push("Employer PF, NPS and superannuation above ₹7.5 lakh a year are taxed as a perk, with tax on the returns on the excess; the returns are left out here.");

      return {
        verdict: diff ? "The " + name(best) + " is cheaper by <em>" + M(diff) + "</em>" : "Both regimes cost the same: <em>" + M(B.tax) + "</em>",
        sub: "Your tax for " + TB.year() + " is " + M(B.tax) + " in the " + name(best) + (diff ? " against " + M(W.tax) + " in the " + name(best === "new" ? "old" : "new") : "") + ". Your employer should deduct about " + M(R(tFix / 12)) + " a month on fixed pay" + (addB + addR + addE > 0 ? ", plus " + M(addB + addR + addE) + " at the bonus, vest and exercise" : "") + ".",
        cmp: cmp,
        rows: [["Tax in the " + name(best), B.tax], ["TDS a month on fixed pay", R(tFix / 12)], v.bonus ? ["Extra tax on the bonus", addB] : null, v.rsu ? ["Extra tax on RSU vests", addR] : null, v.esop ? ["Extra tax on the ESOP exercise", addE] : null,
          ["Employer PF and NPS against the ₹7.5 lakh cap", capTot], capOver ? ["Above the cap, taxed", capOver] : ["Room under the cap", CAP - capTot]],
        html: "<h3 class=\"sx-h\">Next steps, biggest saving first</h3><ol class=\"sx-acts\">" + acts.map(function (a) {
          return "<li><b>" + (a.s ? "Saves " + M(a.s) + "." : "Check.") + "</b> " + a.t + " <span class=\"sx-l\">" + a.l + "</span></li>"; }).join("") + "</ol>",
        hint: capOver ? "<b>Over the ₹7.5 lakh cap.</b> Your employer puts " + M(capTot) + " into PF and NPS; " + M(capOver) + " is taxed as a perk." : "",
        work: work, notes: notes,
        n: { newTax: n.tax, oldTax: o.tax, best: best === "old" ? 1 : 0, diff: diff, tdsMonth: R(tFix / 12), addB: addB, addR: addR, addE: addE, capOver: capOver, hra: o.hra, topSave: top ? top.s : 0, nActs: acts.length },
        share: "My tax for " + TB.year() + ": " + M(B.tax) + " in the " + name(best) + ".",
        csv: [["Item", "Amount"], ["New regime tax", n.tax], ["Old regime tax", o.tax], ["Better regime", best], ["TDS a month on fixed pay", R(tFix / 12)]]
      };
    }
  });
})();

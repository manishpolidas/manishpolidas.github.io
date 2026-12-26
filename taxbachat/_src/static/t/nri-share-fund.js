/* NRI tax on Indian shares and mutual funds (round 64): the year's gains by type, other Indian income and the TDS, for
   an individual who is non-resident for the year. Losses are set off as TB.eq.net does (sections 108 and 111); the
   tax is TB.tax.compute with resident: false, so the unused basic exemption is not taken off the gains (sections
   196(2), 197(2) and 198(3) are for "an individual or a Hindu undivided family, being a resident") and there is no
   rebate (section 156, "an individual resident in India"). The same income is worked out for a resident to show
   the difference. The TDS estimate follows the Finance Act, 2026, First Schedule, Part II, item 1(b)(i) for a
   non-resident Indian: section 196 gains at the 20% rate, section 197 and 198 gains at 12.5% (198 only over the
   yearly exemption), other income at the top slab rate; surcharge by the Part II table (10% over ₹50 lakh, 15% over
   ₹1 crore, capped at 15% on these gains; 25% on other income over ₹2 crore, 37% over ₹5 crore outside the new
   regime); then cess. Rates and the exemption come from static/tax.js through TB.eq (eq-common.js). */
(function () {
  var T = TB.T, Q = TB.eq, money = T.money;
  var YEAR = TB.tax.YEAR, CESS = TB.tax.L.cess;
  var TOP = (function () { var s = TB.tax.slabsFor("new", 30, true, YEAR); return s[s.length - 1].rate; })();

  // Part II surcharge on TDS for an individual: amt counts every income paid, oth only the income that is not a
  // section 196, 197 or 198 gain.
  function surTDS(amt, oth, regime) {
    var cg = amt > 1e7 ? 0.15 : amt > 5e6 ? 0.1 : 0;
    var o = oth > 5e7 && regime === "old" ? 0.37 : oth > 2e7 ? 0.25 : cg;
    return { cg: cg, oth: o };
  }

  function taxFor(v, b, res) {
    return TB.tax.compute({ regime: v.regime === "old" ? "old" : "new", age: 0, resident: res, year: YEAR, std: 0,
      other: (v.oth > 0 ? v.oth : 0) + (b.stSlab || 0), stcg111a: b.st111a || 0, ltcg112a: b.lt112a || 0, ltcg112: b.lt112 || 0 });
  }

  TB.tool({
    calc: function (v) {
      var gv = v._given || {}, any = ["st", "lt", "lto", "sts", "oth", "tds", "adv"].some(function (k) { return gv[k]; });
      if (!any) return { empty: true };
      var regime = v.regime === "old" ? "old" : "new";
      var g = { st111a: v.st || 0, stSlab: v.sts || 0, lt112a: v.lt || 0, lt112: v.lto || 0 };
      var bf = { stl: Q.pos(v.bf_st), ltl: Q.pos(v.bf_lt) };
      var slab = TB.tax.marginal({ regime: regime, age: 0, resident: false, year: YEAR, std: 0, other: Q.pos(v.oth) }, 10000);
      var n = Q.net(g, bf, slab), b = n.b, cf = n.cfST + n.cfLT;
      var t = taxFor(v, b, false), r = taxFor(v, b, true);
      var free = Math.min(b.lt112a, Q.EXEMPT), gains = b.st111a + b.stSlab + b.lt112a + b.lt112;
      var paid = Q.pos(v.tds) + Q.pos(v.adv), hasPaid = !!(gv.tds || gv.adv), bal = t.total - paid;

      // What the payers would usually deduct on the gains entered (before set-off: a payer does not see the year).
      var p = { st: Q.pos(v.st), lt: Q.pos(v.lt), lto: Q.pos(v.lto), sts: Q.pos(v.sts) };
      var s = surTDS(p.st + p.lt + p.lto + p.sts, p.sts, regime);
      var est = Math.round(((p.st * Q.SP.stcg111a + Math.max(0, p.lt - Q.EXEMPT) * Q.SP.ltcg112a + p.lto * Q.SP.ltcg112) * (1 + s.cg)
        + p.sts * TOP * (1 + s.oth)) * (1 + CESS));

      var verdict, sub;
      if (!hasPaid) {
        verdict = "Your tax as a non-resident: <em>" + money(t.total) + "</em>";
        sub = "Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.";
      } else {
        verdict = bal < 0 ? "TDS refund due: <em>" + money(-bal) + "</em>" : bal > 0 ? "Tax still to pay: <em>" + money(bal) + "</em>"
          : "<em>Your TDS covers your tax exactly</em>";
        sub = "Tax as a non-resident: " + money(t.total) + ". TDS and tax paid: " + money(paid) + ".";
      }

      var rows = [
        b.st111a ? ["Short-term gains, listed shares and equity funds", b.st111a] : null,
        b.stSlab ? ["Short-term gains at slab rates", b.stSlab] : null,
        b.lt112a ? ["Long-term gains, listed shares and equity funds", b.lt112a] : null,
        b.lt112a ? ["Of which tax-free", -free] : null,
        b.lt112 ? ["Other long-term gains", b.lt112] : null,
        v.oth > 0 ? ["Other Indian income", v.oth] : null,
        ["Tax as a non-resident", t.total],
        hasPaid ? ["TDS and tax paid", paid] : null,
        hasPaid && bal < 0 ? ["Refund due", -bal] : null,
        hasPaid && bal > 0 ? ["Balance to pay", bal] : null,
        ["A resident with the same income would pay", r.total],
        est > 0 ? ["TDS on these gains at the Part II rates (estimate)", est] : null
      ];

      var hint = [];
      if (r.shortfallUsed > 0) hint.push("No basic exemption against your gains: a resident with the same income would have " + money(r.shortfallUsed) + " of the unused basic exemption taken off these gains (sections 196(2), 197(2) and 198(3) are for “an individual or a Hindu undivided family, being a resident”).");
      if (r.rebate > 0) hint.push("No rebate: a resident would get " + money(r.rebate) + " off under section 156, which is for “an individual resident in India”.");
      if (!hasPaid && est > 0) hint.push("At the Part II rates a broker or fund house would usually deduct about " + money(est) + " on these gains. Form 168 (old Form 26AS) shows what was actually deducted.");
      if (hasPaid && bal < 0) hint.push("The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).");
      if (hasPaid && bal > 0) hint.push("Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.");
      if (cf > 0) hint.push("Losses left over: " + money(cf) + ", to carry forward if you file your return by the due date.");

      var work = [];
      if (n.usedST || n.usedLT) work.push(["Losses set off", "A short-term loss meets any gain, a long-term loss only long-term gains", -(n.usedST + n.usedLT)]);
      work.push(["Income taxed at slab rates", "Other Indian income and short-term gains at slab rates", t.normal]);
      work.push(["Tax at slab rates", "No rebate for a non-resident", t.slabTax]);
      if (b.lt112a) work.push(["Tax-free long-term gains", "The first " + money(Q.EXEMPT) + " of long-term gains on listed shares and equity funds (section 198)", -free]);
      if (gains - b.stSlab > 0) work.push(["Tax at special rates", "Short-term gains at " + Q.pc(Q.SP.stcg111a) + ", long-term at " + Q.pc(Q.SP.ltcg112a) + ", with no basic exemption against them", t.specialTax]);
      if (t.surcharge - t.relief > 0) work.push(["Surcharge", "On a larger income, capped on these gains", t.surcharge - t.relief]);
      work.push(["Health and education cess", "On the tax and surcharge", t.cess]);
      work.push(["Tax as a non-resident", "", t.total]);
      if (hasPaid) {
        work.push(["Less TDS and tax paid", "", -paid]);
        work.push([bal < 0 ? "Refund due" : "Balance to pay", "", Math.abs(bal)]);
      }

      return {
        verdict: verdict, sub: sub, rows: rows, hint: hint.join("<br>"), work: work,
        notes: ["Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming."],
        n: { tax: t.total, res: r.total, diff: t.total - r.total, paid: paid, bal: bal, est: est, used: r.shortfallUsed,
          rebate: r.rebate, free: free, cf: cf, sur: t.surcharge - t.relief, st: b.st111a, lt: b.lt112a, lto: b.lt112, sts: b.stSlab },
        share: "My tax as a non-resident on Indian shares and funds for " + YEAR + ": " + money(t.total) + ". TDS and tax paid: " + money(paid) + "."
      };
    }
  });
})();

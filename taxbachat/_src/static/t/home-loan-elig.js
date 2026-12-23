/* Home loan eligibility: the EMI your income can carry under a lender's EMI-to-income limit (FOIR), the loan that
   allows, the loan your own contribution allows under a loan-to-value (LTV) limit, and the home price the smaller
   of the two supports. The FOIR sums (TB.loan.foir, TB.loan.pv) and the EMI (TB.loan.emi) are in loan-lib.js, shared
   with the vehicle loan eligibility and EMI calculators. Pure: no storage, no requests. */
(function () {
  var T = TB.T, L = TB.loan, M = T.money, R = Math.round;

  // Reserve Bank of India upper limits on loan-to-value for housing loans to individuals, by loan size: paragraph 111
  // of the RBI (Commercial Banks – Credit Facilities) Directions, 2025 and paragraph 58 of the RBI (Housing Finance
  // Companies) Directions, 2025 (both as updated on 1 October 2026). Used only when the user leaves the LTV box blank;
  // a lender can fund less. [loan up to, LTV %]
  var RBI_LTV = [[3000000, 90], [7500000, 80], [Infinity, 75]];
  var rbiCap = function (loan) {
    for (var k = 0; k < RBI_LTV.length; k++) if (loan <= RBI_LTV[k][0]) return RBI_LTV[k][1];
    return RBI_LTV[RBI_LTV.length - 1][1];
  };
  // The largest loan own money D allows when price = loan + D and loan ≤ cap% of price: loan ≤ D × cap ÷ (100 − cap).
  // With RBI's slabs the cap falls as the loan grows, so take the best slab whose answer lies inside it.
  var ltvLoan = function (D, cap) {
    if (!(D > 0)) return 0;
    if (cap != null) return cap >= 100 ? Infinity : (D * cap) / (100 - cap);
    var best = 0, low = 0;
    RBI_LTV.forEach(function (s) {
      var x = Math.min(s[0], (D * s[1]) / (100 - s[1]));
      if (x > low) best = Math.max(best, x);
      low = s[0];
    });
    return best;
  };
  var lk = function (n) { return n >= 1e5 ? T.lakh(n) : M(n); };
  var pc = function (x) { return +(+x).toFixed(2) + "%"; };

  TB.tool({
    calc: function (v) {
      var inc = Math.max(0, v.inc || 0) + Math.max(0, v.co || 0);
      if (!(inc > 0)) return { empty: true, emptySub: "Enter your net monthly income: what reaches your account each month after tax and deductions." };
      var foir = v._given.foir ? v.foir : 50;
      if (!(foir > 0) || foir > 100) return { empty: true, emptySub: "Enter the share of income your lender lets you commit to EMIs, from 1 to 100 per cent." };
      if (!v._given.rate || !(v.rate >= 0)) return { empty: true, emptySub: "Enter the interest rate on your offer, in per cent a year." };
      var rate = v.rate;
      if (rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 8.5." };
      if (!(v.ten > 0)) return { empty: true, emptySub: "Enter the tenure: how long you would repay the loan." };
      var n = Math.round(v.unit === "m" ? v.ten : v.ten * 12);
      if (n < 1) return { empty: true, emptySub: "Enter a tenure of at least 1 month." };
      if (n > 480) return { empty: true, emptySub: "Enter a tenure of 40 years (480 months) or less." };
      var own = v._given.ltv;
      if (own && (!(v.ltv > 0) || v.ltv > 100)) return { empty: true, emptySub: "Enter the share of the price your lender funds, from 1 to 100 per cent, or leave it blank." };
      var dp = Math.max(0, v.dp || 0), ex = Math.max(0, v.emis || 0);

      var fo = L.foir({ inc: inc, foir: foir, emis: ex, pct: rate, n: n });
      var lv = ltvLoan(dp, own ? v.ltv : null);
      var loan = Math.min(fo.maxLoan, lv), bind = fo.maxLoan <= lv ? "foir" : "ltv";
      var price = loan + dp, emi = L.emi(loan, rate, n), capUsed = own ? v.ltv : rbiCap(loan);
      var share = price > 0 ? (loan / price) * 100 : 0;
      var ltvText = own ? v.ltv + "% (yours)" : capUsed + "% (RBI’s upper limit for a loan of this size)";
      var lvShow = lv === Infinity ? "No limit at 100%" : lv;

      var work = [["Income counted", v.co > 0 ? M(v.inc) + " yours + " + M(v.co) + " co-applicant" : "Your net monthly income", inc],
        ["Most the lender allows in EMIs", foir + "% of that income", fo.room],
        ["Largest new EMI", M(fo.room) + " − " + M(ex) + " existing EMIs", fo.maxEmi],
        ["Loan that EMI repays", "EMI × (1 − (1 + r)<sup>−n</sup>) ÷ r, at " + rate + "% ÷ 12 over " + n + " months", fo.maxLoan],
        ["Loan your own money allows", dp > 0 ? (lv === Infinity ? "A 100% share needs no money of your own" :
          "Own contribution × LTV ÷ (100 − LTV): " + M(dp) + " at " + (own ? v.ltv : capUsed) + "%") : "No own contribution entered", lvShow],
        ["Largest loan", "The smaller of the two", loan],
        ["Largest home price", "Loan + your own contribution of " + M(dp), price],
        ["EMI on that loan", "EMI = loan × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1)", emi]];

      var r;
      if (fo.maxEmi <= 0) {
        r = { verdict: "No room for a new EMI at <em>" + foir + "%</em>",
          sub: "Your existing EMIs of " + M(ex) + " already use up the " + M(fo.room) + " a month that a " + foir + "% limit allows." +
            (dp > 0 ? " Your own money of " + lk(dp) + " is all you could spend on a home." : "") };
      } else if (!(dp > 0) && !(lv > 0)) {
        r = { verdict: "Your income supports a loan of about <em>" + lk(fo.maxLoan) + "</em>",
          sub: "But a lender funds only part of the price: enter your own contribution to see the home price that loan buys." };
      } else {
        r = { verdict: "You could borrow about <em>" + lk(loan) + "</em>",
          sub: "For a home priced up to about " + lk(price) + " with " + lk(dp) + " of your own, at an EMI of " + M(emi) + " over " +
            L.span(n) + ". " + (bind === "foir" ? "Your income (the EMI limit) sets the loan." : "Your own contribution (the loan-to-value limit) sets the loan.") };
      }
      r.cmp = [
        { label: "What your income allows", value: fo.maxLoan, win: bind === "foir",
          rows: [["Largest EMI", fo.maxEmi], ["EMI-to-income limit", foir + "%"]] },
        { label: "What your own money allows", value: lvShow, win: bind === "ltv",
          rows: [["Own contribution", dp], ["Loan-to-value", own ? v.ltv + "%" : "RBI upper limit by loan size"]] }
      ];
      r.rows = [["Largest EMI your income allows", fo.maxEmi], ["Largest loan", loan], ["Largest home price", price],
        ["EMI on that loan", emi], ["Loan as a share of the price", price > 0 ? pc(share) : "None"],
        ["The limit that binds", bind === "foir" ? "Income (EMI-to-income limit)" : "Own contribution (loan-to-value " + ltvText + ")"]];
      r.work = work;
      r.hint = "The EMI-to-income limit (often called FOIR) of " + foir + "% is a typical lender assumption, not a rule: lenders set their own, often by income, and you can change it.";
      r.notes = [
        own ? "The loan-to-value share is the one you entered. Lenders may fund less than the RBI upper limits." :
          "With the loan-to-value box blank, the Reserve Bank of India’s upper limits for housing loans to individuals are used: up to 90% for a loan up to ₹30 lakh, 80% above ₹30 lakh up to ₹75 lakh, and 75% above ₹75 lakh. They are ceilings, not what a lender must give; many fund less, so enter your lender’s figure if you have it.",
        "Your own contribution has to cover stamp duty, registration and other charges as well: a bank does not count them in the price it lends against (except for homes costing ₹10 lakh or less). Keep them aside before you enter the amount.",
        "This is an estimate, not a sanction: a lender also looks at your credit history, job, age at the end of the loan and the property, and may count only part of some incomes."];
      r.n = { income: R(inc), room: R(fo.room), maxEmi: R(fo.maxEmi), foirLoan: R(fo.maxLoan), ltvLoan: lv === Infinity ? -1 : R(lv),
        maxLoan: R(loan), maxPrice: R(price), emi: R(emi), months: n, ltv: capUsed, binding: bind === "foir" ? 1 : 2 };
      r.csv = [["Item", "Value"], ["Net monthly income counted", R(inc)], ["Existing EMIs", R(ex)], ["EMI-to-income limit %", foir],
        ["Rate % a year", rate], ["Months", n], ["Own contribution", R(dp)], ["Loan-to-value %", capUsed],
        ["Largest EMI", R(fo.maxEmi)], ["Loan the income allows", R(fo.maxLoan)], ["Loan the own contribution allows", lv === Infinity ? "No limit" : R(lv)],
        ["Largest loan", R(loan)], ["Largest home price", R(price)], ["EMI on that loan", R(emi)]];
      r.share = "Based on my income, a home loan could be about " + lk(loan) + ", for a home up to about " + lk(price) + ".";
      return r;
    }
  });
})();

/* Vehicle loan eligibility: the EMI your income can carry (lender's EMI-to-income limit), the loan and vehicle price
   that allows, and a rule-of-thumb check on whether buying it is sensible. Sums in veh-b-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vehb, M = T.money, R = Math.round;
  var PH = { rate: function (d) { return d.rate; }, ten: function (d) { return d.ten / 12; }, ltv: function (d) { return d.ltv; } };

  TB.tool({
    render: function (r, v, ctx) { V.wire(ctx, V.defaults(v.vt), PH); },
    calc: function (v) {
      var d = V.defaults(v.vt);
      var inc = (v.inc || 0) + (v.co || 0);
      if (!(inc > 0)) return { empty: true, emptySub: "Enter your net monthly income: what reaches your account each month after tax and deductions." };
      var foir = v._given.foir ? v.foir : 50;
      if (!(foir > 0) || foir > 100) return { empty: true, emptySub: "Enter the share of income your lender lets you commit to EMIs, from 1 to 100 per cent." };
      var m = V.months(v, d), n = m.n;
      if (n < 1) return { empty: true, emptySub: "Enter a tenure of at least 1 month." };
      if (n > 120) return { empty: true, emptySub: "Enter a tenure of 10 years (120 months) or less." };
      var rate = v._given.rate ? v.rate : d.rate;
      if (rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9.5." };
      var ltv = v._given.ltv ? v.ltv : d.ltv;
      if (!(ltv > 0) || ltv > 100) return { empty: true, emptySub: "Enter the share of the price your lender funds, from 1 to 100 per cent." };
      var dp = v.dp || 0, ex = v.emis || 0;
      var fo = L.foir({ inc: inc, foir: foir, emis: ex, pct: rate, n: n });   // shared with home-loan-eligibility-calculator
      var room = fo.room, maxEmi = fo.maxEmi, maxLoan = fo.maxLoan;
      var p1 = maxLoan + dp, p2 = maxLoan / (ltv / 100), maxPrice = Math.max(p1, p2);
      var needDp = maxPrice - maxLoan;

      // The rule of thumb (20/4/10 by default): down payment, tenure and the share of income. All three editable.
      var rdp = v._given.rdp ? v.rdp : 20, rten = v._given.rten ? v.rten : 4, rcap = v._given.rcap ? v.rcap : 10;
      var capEmi = (inc * rcap) / 100, rn = Math.min(n, Math.round(rten * 12));
      var ruleLoan = V.pv(capEmi, rate, rn), rulePrice = ruleLoan / (1 - rdp / 100);

      var work = [["Income counted", v.co > 0 ? M(v.inc) + " yours + " + M(v.co) + " co-applicant" : "Your net monthly income", inc],
        ["Most the lender allows in EMIs", foir + "% of that income", room],
        ["Left after existing EMIs", M(room) + " − " + M(ex), maxEmi],
        ["Monthly rate and EMIs", rate + "% ÷ 12, over " + n + " months", n]];
      if (maxEmi > 0) work.push(["Largest loan", "The loan whose EMI is that amount: EMI × (1 − (1 + r)<sup>−n</sup>) ÷ r", maxLoan],
        ["Largest vehicle price", "The larger of loan + your down payment (" + M(dp) + ") and loan ÷ the lender’s " + ltv + "% funding share", maxPrice],
        ["Down payment that price needs", "Price − loan", needDp]);
      work.push(["Rule of thumb: EMI cap", rcap + "% of " + M(inc), capEmi],
        ["Rule of thumb: loan", "That EMI over " + L.span(rn), ruleLoan], ["Rule of thumb: price", "Loan ÷ (1 − " + rdp + "% down payment)", rulePrice]);

      var chk = null, rows = [];
      if (v.price > 0) {
        var loan = Math.max(0, Math.min(v.price - dp, (v.price * ltv) / 100)), e = loan > 0 ? L.emi(loan, rate, n) : 0, dpShare = ((v.price - loan) / v.price) * 100;
        var ok1 = e <= maxEmi + 0.5, ok2 = dpShare >= rdp - 1e-9, ok3 = n <= Math.round(rten * 12), ok4 = e <= capEmi + 0.5;
        var mk = function (ok) { return ok ? "Within" : "Over"; };
        chk = { price: v.price, loan: loan, emi: e, ok: [ok1, ok2, ok3, ok4] };
        rows = [["Vehicle price you have in mind", v.price], ["Loan it needs (after your down payment and the lender’s share)", loan >= 0.5 ? loan : "None: your down payment covers the price"], ["EMI on it", e],
          ["Lender’s limit (" + foir + "% of income)", mk(ok1) + " the limit: " + M(e) + " against " + M(maxEmi) + " of room"],
          ["Rule of thumb: down payment " + rdp + "% or more", (ok2 ? "Yes" : "No") + ": " + +dpShare.toFixed(1) + "%"],
          ["Rule of thumb: tenure " + rten + " years or less", (ok3 ? "Yes" : "No") + ": " + L.span(n)],
          ["Rule of thumb: EMI " + rcap + "% of income or less", (ok4 ? "Yes" : "No") + ": " + +((e / inc) * 100).toFixed(1) + "%"]];
        work.push(["Your price", "EMI on " + M(loan) + " over " + n + " months", e]);
      }

      var r;
      if (maxEmi <= 0) {
        r = { verdict: "No room for a new EMI at <em>" + foir + "%</em>",
          sub: "Your existing EMIs of " + M(ex) + " already use up the " + M(room) + " a month that a " + foir + "% limit allows. Lenders differ: check yours." };
      } else {
        r = { verdict: "You could borrow about <em>" + V.lk(maxLoan) + "</em>",
          sub: "An EMI of up to " + M(maxEmi) + " a month at " + V.rt(rate) + " over " + L.span(n) + " supports a vehicle priced up to about " + V.lk(maxPrice) + "." };
      }
      r.cmp = [
        { label: "What the lender’s limit allows", value: maxEmi > 0 ? maxPrice : 0, win: false,
          rows: [["Largest EMI", maxEmi], ["Largest loan", maxLoan], ["Down payment needed", needDp]] },
        { label: "What the rule of thumb suggests", value: rulePrice, win: rulePrice < maxPrice,
          rows: [["Largest EMI (" + rcap + "% of income)", capEmi], ["Loan over " + L.span(rn), ruleLoan], ["Down payment (" + rdp + "%)", rulePrice - ruleLoan]] }
      ];
      r.rows = rows.length ? rows : null;
      if (!r.rows) delete r.rows;
      r.hint = "The “" + rdp + "/" + rten + "/" + rcap + "” idea is a rule of thumb, not a lender’s test: put at least " + rdp + "% down, borrow for no more than " + rten + " years, and keep vehicle costs under " + rcap + "% of income. It is only a guideline; here it is applied to the EMI alone, and you can change all three numbers.";
      r.work = work;
      r.notes = ["The EMI-to-income limit (often called FOIR), the loan-to-value share, the rate and the income a lender counts are the lender’s own: check your loan agreement or sanction letter. The numbers left blank use examples for the kind of vehicle, not current offers.",
        "A lender also looks at your credit history, job and age, and may count only part of some incomes. This is an estimate, not a sanction. To see the EMI on a price, use the <a href=\"" + TB.base + "vehicle-loan-emi-calculator/\">vehicle loan EMI calculator</a>."];
      r.n = { income: R(inc), room: R(room), maxEmi: R(maxEmi), maxLoan: R(maxLoan), maxPrice: maxEmi > 0 ? R(maxPrice) : 0, needDp: R(needDp),
        capEmi: R(capEmi), ruleLoan: R(ruleLoan), rulePrice: R(rulePrice), months: n };
      if (chk) { r.n.chkLoan = R(chk.loan); r.n.chkEmi = R(chk.emi); r.n.ok = chk.ok.map(function (b) { return b ? 1 : 0; }).join(""); }
      r.csv = [["Item", "Value"], ["Net monthly income counted", R(inc)], ["Existing EMIs", R(ex)], ["EMI-to-income limit %", foir], ["Rate % a year", rate], ["Months", n],
        ["Largest EMI", R(maxEmi)], ["Largest loan", R(maxLoan)], ["Largest vehicle price", maxEmi > 0 ? R(maxPrice) : 0], ["Rule-of-thumb price", R(rulePrice)]];
      r.share = "Based on my income, a vehicle loan could be about " + V.lk(maxLoan) + ", for a vehicle up to about " + V.lk(maxPrice) + ".";
      return r;
    }
  });
})();

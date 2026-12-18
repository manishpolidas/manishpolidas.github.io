/* Vehicle loan EMI calculator: on-road price, down payment, what the lender funds, the processing fee, the EMI,
   the real cost of borrowing and the full schedule. Sums in loan-lib.js and veh-b-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vehb, M = T.money, R = Math.round;
  var PH = { rate: function (d) { return d.rate; }, ten: function (d) { return d.ten / 12; }, ltv: function (d) { return d.ltv; } };

  TB.tool({
    render: function (r, v, ctx) { V.wire(ctx, V.defaults(v.vt), PH); },
    calc: function (v) {
      var d = V.defaults(v.vt);
      if (!(v.ex > 0)) return { empty: true, emptySub: "Enter the ex-showroom price. If you only know the final on-road price, enter it here and leave the other prices blank." };
      var parts = [["Ex-showroom price", v.ex], ["Registration and road tax", v.rto], ["Insurance", v.ins], ["Accessories", v.acc],
        ["Extended warranty", v.war], ["Other charges", v.oth]];
      var onroad = 0;
      parts.forEach(function (p) { onroad += p[1] || 0; });
      var pctDp = v.dpu === "pct";
      if (pctDp && v.dp > 100) return { empty: true, emptySub: "A down payment can’t be more than 100% of the price." };
      var dp = pctDp ? (onroad * v.dp) / 100 : v.dp;
      if (dp >= onroad) return { empty: true, emptySub: "Your down payment covers the whole price, so there is no loan to work out." };
      var ltv = v._given.ltv ? v.ltv : d.ltv;
      if (ltv > 100) return { empty: true, emptySub: "Loan-to-value can’t be more than 100%." };
      if (!(ltv > 0)) return { empty: true, emptySub: "Enter the share of the price your lender funds, such as 85, or leave it blank." };
      var basis = v.ltvon === "ex" ? v.ex : onroad, cap = (basis * ltv) / 100;
      var want = onroad - dp, loan = Math.min(want, cap), topUp = want - loan;
      var m = V.months(v, d), n = m.n;
      if (n < 1) return { empty: true, emptySub: "Enter a tenure of at least 1 month." };
      if (n > 120) return { empty: true, emptySub: "Enter a tenure of 10 years (120 months) or less." };
      var rate = v._given.rate ? v.rate : d.rate;
      if (rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9.5." };
      if (R(loan) < 1) return { empty: true, emptySub: "The loan works out to less than ₹1: check the prices, the down payment and the share your lender funds." };
      if (v.pfu !== "amt" && v.pf > 100) return { empty: true, emptySub: "Enter the processing fee as a percentage of the loan, from 0 to 100, such as 1." };
      var fee = v.pfu === "amt" ? v.pf : (loan * v.pf) / 100, how = v.pfm === "add" ? "add" : v.pfm === "sep" ? "sep" : "ded";
      if (how === "ded" && fee >= loan) return { empty: true, emptySub: "A processing fee deducted from the loan can’t be as large as the loan (" + M(loan) + ")." };
      var P = how === "add" ? loan + fee : loan, net = how === "add" ? loan : loan - fee;
      var s = L.schedule({ P: P, pct: rate, n: n });
      var apr = V.solveRate(net, s.emi, n), interest = s.interest;
      var upfront = onroad - loan + (how === "add" ? 0 : fee), borrowCost = interest + fee, total = upfront + s.paid;
      var groups = L.years(s.rows, "");

      var i = rate / 1200, f = Math.pow(1 + i, n), work = [];
      parts.forEach(function (p) { if (p[1] > 0) work.push([p[0], "Added to the on-road price", p[1]]); });
      work.push(["On-road price", "Everything above added up", onroad],
        ["Down payment", pctDp ? v.dp + "% of the on-road price" : "What you pay yourself", dp],
        ["Most the lender funds", ltv + "% of the " + (v.ltvon === "ex" ? "ex-showroom" : "on-road") + " price (your lender’s limit)", cap],
        ["Loan", "The smaller of price − down payment and that limit" + (topUp > 0.5 ? "; you cover the " + M(topUp) + " above it" : ""), loan]);
      if (fee > 0) work.push(["Processing fee", v.pfu === "amt" ? "As entered" : v.pf + "% of the loan", fee],
        ["Amount the EMI is worked on", how === "add" ? "Loan + fee" : "The loan", P]);
      work.push(["Monthly rate", rate + "% a year ÷ 12", +(rate / 12).toFixed(4) + "%"], ["Number of EMIs", m.given ? (v.unit === "m" ? n + " months" : v.ten + " years × 12") : "The example tenure, " + n + " months", String(n)]);
      if (i) work.push(["Growth factor", "(1 + monthly rate) multiplied by itself once for each EMI", f.toFixed(4)],
        ["EMI", "Amount × monthly rate × factor ÷ (factor − 1)", s.emi]);
      else work.push(["EMI", "At 0% the EMI is the amount ÷ the number of EMIs", s.emi]);
      work.push(["Interest", "All the EMIs (" + M(s.emi) + " × " + n + ") − " + M(P), interest]);
      if (fee > 0) work.push(["Cost of borrowing", "Interest + processing fee", borrowCost],
        ["Effective rate", "The yearly rate at which " + M(net) + " received is repaid by " + n + " EMIs of " + M(s.emi) + " (found by trial)", V.rt(apr)]);

      var scen = function (dr, dn) {
        var r2 = Math.max(0, rate + dr), n2 = Math.min(120, Math.max(1, n + dn)), q = L.schedule({ P: P, pct: r2, n: n2 });
        return { r: r2, n: n2, emi: q.emi, int: q.interest };
      };
      var chips = [["Rate −1%", -1, 0, "rate"], ["Rate +1%", 1, 0, "rate"], ["12 months shorter", 0, -12, "ten"], ["12 months longer", 0, 12, "ten"]]
        .filter(function (c) { return c[3] === "rate" ? (c[1] > 0 || rate >= 1) : (c[2] > 0 ? n + 12 <= 120 : n - 12 >= 1); })
        .map(function (c) {
          var q = scen(c[1], c[2]), dI = R(q.int) - R(interest);   // whole rupees, so a fraction never shows as "−₹0"
          return { f: c[3], v: c[3] === "rate" ? +q.r.toFixed(2) : +(v.unit === "m" ? q.n : q.n / 12).toFixed(2), label: c[0],
            sub: "EMI " + M(q.emi) + ", interest " + (dI >= 0 ? "+" : "−") + M(Math.abs(dI)) + " vs now" };
        });

      var r = {
        verdict: "Your EMI: <em>" + M(s.emi) + "</em>",
        sub: "On a " + V.lk(P) + " loan at " + V.rt(rate) + " for " + L.span(n) + ", you pay " + V.lk(interest) + " of interest" + (fee > 0 ? " and " + M(fee) + " as a fee" : "") +
          (m.given && v._given.rate ? "." : ". Rate or tenure not typed, so the example for this kind of vehicle is used: change it to match your offer."),
        rows: [["On-road price", onroad], ["Down payment", dp], topUp > 0.5 ? ["You also pay, above the lender’s limit", topUp] : null,
          ["Loan from the lender", loan], fee > 0 ? ["Processing fee", fee] : null, fee > 0 ? ["Amount the EMI is worked on", P] : null,
          ["EMI", s.emi], ["Tenure", n + " EMIs (" + L.span(n) + ")"], ["Interest in your first EMI", s.rows[0].interest],
          ["Total interest", interest], ["Total of all EMIs", s.paid],
          ["Cost of borrowing (interest and fee)", borrowCost], fee > 0 ? ["Effective rate with the fee", V.rt(apr) + " a year"] : null,
          ["Paid from your pocket on day one", upfront], ["Total you pay for the vehicle", total]],
        html: T.bars([["Loan repaid", P, P / (P + interest)], ["Interest", interest, interest / (P + interest), "acc"]]) + V.splitChart(groups) + V.chips(chips),
        table: V.schedTable(s.rows, ""),
        work: work,
        hint: how === "ded" && fee > 0 ? "The fee is deducted, so you receive " + M(net) + " but repay on " + M(P) + ": that is why the effective rate above is higher than " + V.rt(rate) + "." :
          how === "add" && fee > 0 ? "The fee is added to the loan, so you pay interest on it too." : null,
        notes: ["Loan-to-value, processing fee, charges for paying early and the tenure are your lender’s terms: check your loan agreement. The rate, tenure and loan-to-value shown when you leave them blank are only examples for the kind of vehicle you chose, not what any lender offers now.",
          "Registration, road tax and GST differ by state and vehicle, so enter what your dealer’s quote shows. Using the vehicle for business? See the <a href=\"" + TB.base + "car-loan-tax-calculator/\">car loan tax calculator</a>. Electric vehicle? See the <a href=\"" + TB.base + "ev-tax-benefit-calculator/\">EV tax benefit calculator</a>. For the same loan with a prepayment or a rate change, use the <a href=\"" + TB.base + "emi-calculator/\">EMI calculator</a>."],
        csv: V.schedCsv(s.rows, ""),
        n: { emi: R(s.emi), onroad: R(onroad), dp: R(dp), loan: R(loan), P: R(P), topUp: R(topUp), fee: R(fee), net: R(net), interest: R(interest), paid: R(s.paid),
          borrow: R(borrowCost), apr: +apr.toFixed(2), upfront: R(upfront), total: R(total), months: s.months, first: R(s.rows[0].interest),
          chipRateUp: R(scen(1, 0).emi), chipLong: R(scen(0, 12).emi), chipInt: R(scen(0, 12).int) },
        share: "My vehicle loan: " + V.lk(P) + " at " + V.rt(rate) + " for " + L.span(n) + " is an EMI of " + M(s.emi) + "."
      };
      r.rows = r.rows.filter(Boolean);
      if (!r.hint) delete r.hint;
      return r;
    }
  });
})();

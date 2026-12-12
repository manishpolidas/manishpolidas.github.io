/* Chit bid decision: take the pot now at this month's discount, or wait? Implied rates for each, against a loan rate. */
(function () {
  var T = TB.T, C = TB.chit;

  TB.tool({
    calc: function (v) {
      var V = v.chit, n = Math.round(v.members || 0), m = Math.round(v.month || 0);
      if (!V) return { empty: true, emptySub: "Enter the chit value to start." };
      if (n < 2 || n > 100) return { empty: true, emptySub: "Members (and months) must be between 2 and 100." };
      if (m < 1 || m >= n) return { empty: true, emptySub: "The current month must be between 1 and " + (n - 1) + ". In the last month there is nothing to wait for." };
      var c = Math.max(0, v.comm || 0) / 100, d = Math.max(v.disc || 0, 0) / 100, dl = Math.max(v.last || 0, 0) / 100;
      if (c >= 0.5 || d >= 1 || dl >= 1) return { empty: true, emptySub: "Check the percents: the commission and discounts are percents of the chit value, such as 5 or 20." };
      var e = Math.max(d, c), el = Math.max(dl, c), k = n - m, S = V / n;
      var div = v._given.div ? v.div : (e - c) * V / n;
      var inst = Math.max(0, S - div);
      var cash = V * (1 - e), later = V * (1 - el);
      var loan = (v.loanr || 0) / 100;

      // Whole-chit rates, if you have paid something so far: the earlier instalments are spread evenly over months 1 to m-1.
      var paid = v.paid || 0, pre = [], i, A = null, B = null, rA = null, rB = null, aa = null, ab = null;
      if (paid > 0 && m > 1) {
        for (i = 1; i < m; i++) pre.push(-paid / (m - 1));
        A = pre.concat([cash - inst]); B = pre.concat([-inst]);
        for (i = 1; i <= k; i++) { A.push(-inst); B.push(-inst + (i === k ? later : 0)); }
        rA = C.irr(A); rB = C.irr(B);
        aa = rA == null ? null : C.annual(rA); ab = rB == null ? null : C.annual(rB);
      }
      // waiting costs the gap between the two receipts: cash now vs later at the end
      var inc = Math.pow(later / cash, 1 / k) - 1, ai = C.annual(inc);
      var cheaper = ai < loan;
      var extra = later - cash;

      var verdict = "Taking the pot now costs you about <em>" + C.srate(ai) + " a year</em> compared with waiting";
      var sub = "You get " + T.money(cash) + " now instead of " + T.money(later) + " in month " + n + ", " + k + " month" + (k > 1 ? "s" : "") + " later. " +
        (loan ? "Your loan costs " + T.pct(loan, 1) + " a year, so the chit is the " + (cheaper ? "cheaper" : "dearer") + " way to get cash now." : "");
      var cmp = [
        { label: "Take it now", value: T.money(cash), rows: [["Discount", T.pct(e, 1)], ["Still to pay", T.money(inst * k)], ["Rate over the whole chit", paid > 0 && m > 1 ? (aa == null ? noRate : C.srate(aa)) : "enter what you paid"]], win: cheaper && !!loan },
        { label: "Wait to month " + n, value: T.money(later), rows: [["Last-month discount", T.pct(el, 1)], ["Still to pay", T.money(inst * k)], ["Rate over the whole chit", paid > 0 && m > 1 ? (ab == null ? noRate : C.srate(ab)) : "enter what you paid"]], win: !cheaper && !!loan },
        { label: "Your loan", value: loan ? T.pct(loan, 1) : "—", rows: [["Cost of waiting vs now", C.srate(ai)]] }];

      // Instalments paid so far cannot exceed the chit instalment for each earlier month.
      var paidHigh = paid > 0 && m > 1 && paid > S * (m - 1) + 0.5;
      var noRate = "no single rate fits (you pay in more than you receive)";
      var guide = cheaper ?
        "If you need the cash now, the chit costs less than your loan by " + T.pct(loan - ai, 1) + " a year. If you don’t need it, waiting earns the gap between the two receipts." :
        "If you need the cash now, your loan is the cheaper source by " + T.pct(ai - loan, 1) + " a year. Waiting costs you nothing extra and keeps the larger pot.";
      return {
        verdict: verdict, sub: sub, cmp: cmp,
        hint: (paidHigh ? "<b>Check “paid so far”.</b> " + T.money(paid) + " over " + (m - 1) + " earlier month" + (m > 2 ? "s" : "") + " is more than the chit instalments of " + T.money(S * (m - 1)) + " for those months, so the whole-chit rates below may mislead. " : "") + guide + " Information, not advice: this ignores the risk that the foreman or other members default, and the chance that a lower bid comes later.",
        rows: [["Chit value", V], ["Instalment this chit", S], ["Dividend you expect each month", div], ["Instalment after dividend", inst],
          ["Instalments still to pay", inst * k], ["Paid so far", v.paid || 0], ["Paid in all, this month’s instalment included", paid + inst * (k + 1)],
          ["Extra you give up by taking it now", extra]],
        work: [["Pot now", "Chit value less " + T.pct(e, 1) + " discount (the commission is the minimum)", cash],
          ["Pot in month " + n, "Chit value less " + T.pct(el, 1) + " discount", later],
          ["Cost of waiting, a month", "(pot later ÷ pot now) to the power 1/" + k + ", less 1", inc],
          ["Cost a year", "(1 + monthly) to the power 12, less 1", ai]].map(function (r, j) { return j >= 2 ? [r[0], r[1], T.pct(r[2], 2)] : r; }),
        notes: ["Each remaining instalment is " + T.money(S) + " less a dividend of " + T.money(div) + (v._given.div ? " that you entered." : " worked out from this month’s discount and the commission, assumed to repeat every month.") +
          " Dividends usually shrink as bids fall, so the real figure may differ.",
          "The “rate over the whole chit” uses the instalments you have paid so far, assumed to be even over months 1 to " + (m - 1) + ", and the instalments still to come. A positive rate is a cost if you take the pot early and a return if you take it late."],
        n: { cash: cash, later: later, inst: inst, div: div, rA: rA, rB: rB, annualA: aa, annualB: ab, inc: inc, ai: ai, cheaper: cheaper ? 1 : 0, extra: extra, k: k },
        csv: [["Item", "Value"], ["Pot if you take it now", Math.round(cash)], ["Pot in last month", Math.round(later)], ["Remaining instalments", k],
          ["Instalment after dividend", Math.round(inst * 100) / 100], ["Cost of taking now vs waiting, annual", ai], ["Rate over whole chit if taken now, annual", aa == null ? "" : aa],
          ["Rate over whole chit if you wait, annual", ab == null ? "" : ab], ["Loan rate, annual", loan]]
      };
    }
  });
})();

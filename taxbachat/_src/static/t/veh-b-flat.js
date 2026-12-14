/* Flat rate against reducing rate: convert one into the other, show the EMI and interest each way, and the yearly
   rate once the processing fee and upfront charges are counted. Sums in veh-b-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vehb, M = T.money, R = Math.round;

  TB.tool({
    calc: function (v) {
      if (!(v.amt > 0)) return { empty: true, emptySub: "Enter the loan amount." };
      if (!v._given.rate) return { empty: true, emptySub: "Enter the rate: the flat rate your dealer quoted, or the reducing rate your lender quoted." };
      if (!(v.ten > 0)) return { empty: true, emptySub: "Enter the tenure: how many years (or months) you have to repay." };
      var n = Math.round(v.unit === "m" ? v.ten : v.ten * 12), P = v.amt, rev = v.mode === "red";
      if (n < 1) return { empty: true, emptySub: "That tenure is under a month: enter at least 1 month." };
      if (n > 120) return { empty: true, emptySub: "Enter a tenure of 10 years (120 months) or less." };
      if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 7." };
      var yrs = n / 12, flat, red, emi, tot;
      if (!rev) {
        flat = v.rate; tot = P * (v.rate / 100) * yrs; emi = (P + tot) / n; red = V.solveRate(P, emi, n);
      } else {
        red = v.rate; emi = L.emi(P, red, n); tot = emi * n - P; flat = (tot / (P * yrs)) * 100;
      }
      var s = L.schedule({ P: P, pct: red, n: n });
      var fee = v.pfu === "amt" ? v.pf : (P * v.pf) / 100, oth = v.oth || 0, net = P - fee - oth;
      if (net <= 0) return { empty: true, emptySub: "The fees and charges are as large as the loan. Check the amounts." };
      var apr = V.solveRate(net, emi, n), effy = V.eff(apr);
      // What you would pay if the quoted number were read as a reducing rate (the usual misunderstanding).
      var same = L.schedule({ P: P, pct: v.rate, n: n }), other = same.interest;
      var groups = L.years(s.rows, "");

      var work = rev ? [["Monthly rate", v.rate + "% ÷ 12", +(v.rate / 12).toFixed(4) + "%"], ["EMI", "Standard formula, on the reducing balance", emi],
        ["Total interest", M(emi) + " × " + n + " − " + M(P), tot], ["Equivalent flat rate", "Interest ÷ (loan × years): " + M(tot) + " ÷ (" + M(P) + " × " + +yrs.toFixed(2) + ")", V.rt(flat)]] :
        [["Interest at a flat rate", M(P) + " × " + v.rate + "% × " + +yrs.toFixed(2) + " years", tot], ["EMI", "(loan + interest) ÷ " + n + " months", emi],
          ["Equivalent reducing rate", "The yearly rate at which " + n + " EMIs of " + M(emi) + " repay " + M(P) + ", found by trial (bisection)", V.rt(red, 3)]];
      work.push(["Checked", "A reducing loan at " + V.rt(red, 3) + " has this same EMI: " + M(L.emi(P, red, n)), L.emi(P, red, n)]);
      if (fee + oth > 0) work.push(["Cash you actually receive", M(P) + " − fee " + M(fee) + " − other charges " + M(oth), net],
        ["Yearly rate with fees (APR)", "The rate at which " + M(net) + " is repaid by the same " + n + " EMIs", V.rt(apr, 2)]);
      work.push(["Effective yearly rate", "(1 + monthly rate)<sup>12</sup> − 1, with interest compounding monthly", V.rt(effy)]);

      var r = {
        verdict: rev ? "That is a flat rate of <em>" + V.rt(flat) + "</em>" : "That is a reducing rate of <em>" + V.rt(red) + "</em>",
        sub: (rev ? "A reducing rate of " + V.rt(red) + " on " + V.lk(P) + " for " + L.span(n) + " costs " + V.lk(tot) + " of interest, the same as a flat rate of " + V.rt(flat) + "."
          : "A flat rate of " + V.rt(flat) + " on " + V.lk(P) + " for " + L.span(n) + " costs " + V.lk(tot) + " of interest. On a reducing balance that is " + V.rt(red) + " a year.") +
          (fee + oth > 0 ? " With the fee and charges the yearly rate is " + V.rt(apr) + "." : ""),
        cmp: rev ? [{ label: "Reducing rate " + V.rt(red), value: tot, rows: [["EMI", emi], ["Total interest", tot], ["Total paid", P + tot]] },
          { label: "Same interest as flat " + V.rt(flat), value: tot, rows: [["EMI", emi], ["Total interest", tot], ["Total paid", P + tot]] }] :
          [{ label: "As quoted: flat " + V.rt(flat), value: tot, rows: [["EMI", emi], ["Total interest", tot], ["Total paid", P + tot]] },
            { label: "If " + V.rt(v.rate) + " were a reducing rate", value: other, win: true, rows: [["EMI", same.emi], ["Total interest", other], ["Total paid", P + other]] }],
        rows: [["EMI", emi], ["Total interest", tot], ["Total paid in EMIs", emi * n], ["Flat rate", V.rt(flat) + " a year"], ["Reducing rate", V.rt(red, 2) + " a year"],
          ["Effective yearly rate", V.rt(effy)], fee + oth > 0 ? ["Fee and upfront charges", fee + oth] : null,
          fee + oth > 0 ? ["Yearly rate including them (APR)", V.rt(apr) + " a year"] : null],
        html: T.bars([["Borrowed", P, P / (P + tot)], ["Interest", tot, tot / (P + tot), "acc"]]) + V.splitChart(groups),
        table: V.schedTable(s.rows, ""),
        work: work,
        notes: ["Dealers often quote a flat rate, where interest is worked on the full loan for the whole tenure. You repay a little each month, so the balance falls and the true yearly cost is much higher than the flat number: often close to double for a multi-year loan.",
          "The year-by-year table is the reducing-balance view of this loan: how much of each EMI is principal and how much interest. The fee, upfront charges and tenure are your lender’s terms: check your loan agreement."],
        csv: V.schedCsv(s.rows, ""),
        n: { emi: R(emi), interest: R(tot), flat: +flat.toFixed(3), red: +red.toFixed(3), apr: +apr.toFixed(3), effy: +effy.toFixed(2), net: R(net), fee: R(fee + oth),
          other: R(other), otherEmi: R(same.emi), paid: R(emi * n), months: n, last: R(s.rows[s.rows.length - 1].close) },
        share: (rev ? "A " + V.rt(red) + " reducing rate is a " + V.rt(flat) + " flat rate" : "A " + V.rt(flat) + " flat rate is a " + V.rt(red) + " reducing rate") + " on a " + V.lk(P) + " vehicle loan."
      };
      r.rows = r.rows.filter(Boolean);
      return r;
    }
  });
})();

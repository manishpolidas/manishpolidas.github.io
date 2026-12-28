/* Foreign shares tax calculator: shares and ETFs bought abroad under the Liberalised Remittance Scheme. Held more than 24
   months is long-term (12.5%, no indexation), else slab rates. Cost and sale value are converted at the rates you enter
   (SBI TTBR). Dividends with foreign tax withheld get a credit limited to the Indian tax on them. TCS on the money
   sent is a credit against the year's tax. Tax comes from TB.tax.compute via TB.gle. */
(function () {
  var T = TB.T, G = TB.gle, M = G.M, pos = G.pos;
  var TCS = { inv: 0.2, edu: 0.02, loan: 0 };
  var rate = function (r) { return Math.round(r * 1000) / 1000; };

  TB.tool({
    calc: function (v) {
      var n = pos(v.n), bp = pos(v.bp), br = pos(v.br), sp = pos(v.sp), sr = pos(v.sr), dv = pos(v.dv), dt = pos(v.dt), dr = pos(v.dr) || sr || br;
      var lrs = pos(v.lrs), prior = pos(v.prior), purpose = TCS[v.purpose] != null ? v.purpose : "inv";
      var sale = !!(n && sp), b = G.base(v);
      if (!sale && !dv && !lrs) return { empty: true, emptySub: "Enter the shares you sold (number, buy price and sale price in dollars, with the exchange rates), your dividends, or money you sent abroad." };
      if (dv && !(pos(v.dr) || sr || br)) return { empty: true, emptySub: "For the dividends, enter the exchange rate (rupees per dollar) when they were paid. Without it the tax can’t be worked out." };
      var cost = 0, sell = 0, gain = 0, lt = null, add = {}, ltOn = "", work = [], hint = "", notes = [], bd = G.date(v.bd), sd = G.date(v.sd);
      if (sale) {
        if (!bp || !br || !sr) return { empty: true, emptySub: "For the sale, enter the buy price, and the exchange rate (rupees per dollar) for the buy date and for the sale." };
        if (!bd || !sd) return { empty: true, emptySub: "Enter the buy date and the sale date: they decide short-term or long-term." };
        if (sd < bd) return { empty: true, emptySub: "The sale date is before the buy date. Check both dates." };
        cost = n * bp * br + pos(v.bfee); sell = n * sp * sr - pos(v.sfee);
        gain = sell - cost; lt = G.longTerm(bd, sd, 24); ltOn = G.words(G.iso(G.ltFrom(bd, 24)));
        if (gain > 0) add = lt ? { ltcg112: gain } : { other: gain };
      }
      var fy = sd ? G.fy(G.iso(sd)) : "2026-27";
      var tD = dv ? G.extra(b, { div: dv * dr }, fy) : 0;
      var tAll = G.tax(b, Object.assign({ div: dv * dr }, add), fy).total, tDiv = G.tax(b, { div: dv * dr }, fy).total;
      var tCg = tAll - tDiv;
      var ftTax = dt * dr, fc = dv ? G.ftcDiv(b, add, dv * dr, ftTax, fy) : { india: 0, credit: 0, avg: 0 }, ftc = fc.credit, lostFtc = ftTax - ftc;
      var tcsRate = TCS[purpose], tcsBase = Math.max(0, Math.min(lrs, prior + lrs - 1e6)), tcs = Math.round(tcsBase * tcsRate);
      var tax = tD + tCg - ftc, net = tax - tcs;

      if (sale) {
        work.push(["Cost in rupees", n + " shares × " + bp + " × ₹" + rate(br) + (pos(v.bfee) ? " plus " + M(pos(v.bfee)) + " fees" : ""), cost]);
        work.push(["Sale value in rupees", n + " shares × " + sp + " × ₹" + rate(sr) + (pos(v.sfee) ? " less " + M(pos(v.sfee)) + " fees" : ""), sell]);
        work.push([gain >= 0 ? "Capital gain" : "Capital loss", lt ? "Long-term: held more than 24 months" : "Short-term: held 24 months or less. Long-term from " + ltOn, gain]);
        work.push(["Tax on the gain", lt ? "12.5%, no indexation, no ₹1.25 lakh exemption (that is for listed Indian shares)" : "Added to your income and taxed at your slab rate", tCg]);
        if (gain > 0 && !lt) {
          var tl = G.extra(b, { ltcg112: gain }, fy);
          if (tl < tCg) hint = "<b>Waiting pays.</b> Sold on or after " + ltOn + " at the same price and exchange rate, the gain would be long-term and the tax " + M(tl) + " instead of " + M(tCg) + ".";
        }
        if (gain < 0) hint = "<b>A loss.</b> A short-term loss can be set off against any capital gain; a long-term loss only against long-term gains. Unused loss carries forward eight years if you file on time.";
      }
      if (dv) {
        work.push(["Dividends in rupees", dv + " × ₹" + rate(dr), dv * dr]);
        work.push(["Indian tax on the dividends", "What they add to your tax at slab rates", tD]);
        work.push(["Foreign tax withheld", dt + " × ₹" + rate(dr) + " = " + M(ftTax), ftTax]);
        work.push(["Foreign tax credit you can claim", "The lower of the foreign tax and the Indian tax on that income at your average rate, " +
          (fc.avg * 100).toFixed(2) + "% × " + M(dv * dr) + " = " + M(fc.india), -ftc]);
      }
      if (lrs) work.push(["TCS when you sent the money", tcsRate ? (tcsRate * 100) + "% of " + M(tcsBase) + ", the part of this year’s remittances above ₹10 lakh" : "Nil: funded by a loan, or under the ₹10 lakh limit", tcs]);
      work.push(["Total tax on the gain and dividends", "After the foreign tax credit", tax]);
      if (tcs) work.push(["Less TCS credit", "Shown in Form 26AS; set against your tax or refunded", -tcs]);
      work.push([net >= 0 ? "Left to pay" : "Refund", "", Math.abs(net)]);

      if (lostFtc > 0) notes.push("Foreign tax of " + M(lostFtc) + " is more than the Indian tax on those dividends, so that part gets no credit. It can’t be carried forward.");
      if (dv && dt) notes.push("Rule 76(7)(a) of the Income-tax Rules, 2026 (old rule 128) caps the credit at “the tax payable under the Act on such income”. It doesn’t say how to work that out; this takes your average rate of Indian tax on income at slab rates times the dividends, as section 160 does for countries with no treaty and as the foreign tax credit calculator does. That is often less than what the dividends add to your tax. Check with a CA if the amount matters.");
      notes.push("File the foreign tax credit statement (Form 67; Form 44 replaces it from tax year 2026-27, rule 76) with the Indian tax on the same income, and list the shares in Schedule FA for the calendar year 2026 (January to December), along with Schedules FSI and TR for foreign income and tax relief.");
      notes.push("Rates: use the State Bank of India’s telegraphic transfer buying rate. For the sale it is the rate on the last day of the month before the month of sale, and for dividends the last day of the month before the month of the dividend (rule 206 of the Income-tax Rules, 2026). The rule does not give a separate date for the cost, so the rate for the buy date is used.");
      notes.push("The tax year is taken from the sale date you enter, not from the year picker in the header.");
      notes.push("Taken as a resident, with the same other income in every year. NRIs and RNORs are taxed differently.");
      var verdict = sale ? (tCg > 0 || tD > 0 ? "Tax on your foreign shares: <em>" + M(tax) + "</em>" : (gain < 0 ? "A loss of <em>" + M(-gain) + "</em>: no tax" : "No tax on your foreign shares")) : dv ? "Tax on your dividends: <em>" + M(tax) + "</em>" : (tcs > 0 ? "TCS on your remittances: <em>" + M(tcs) + "</em>, credited against your tax" : "No TCS on your remittances");
      var sub = sale ? (gain < 0 ? "A " + (lt ? "long-term" : "short-term") + " loss of " + M(-gain) + ", so no tax on the sale" : "A " + (lt ? "long-term" : "short-term") + " gain of " + M(gain) + (lt ? " at 12.5%" : " at your slab rate")) + (tcs ? ". You also paid " + M(tcs) + " TCS, which is credited against this." : ".") : "";
      return {
        verdict: verdict, sub: sub, hint: hint,
        rows: [sale ? ["Capital gain", gain] : null, sale ? ["Tax on the gain", tCg] : null, dv ? ["Tax on dividends", tD] : null, ftc ? ["Foreign tax credit", -ftc] : null,
          ["Total tax", tax], tcs ? ["TCS credit", -tcs] : null, lrs || sale ? [net >= 0 ? "Left to pay" : "Refund", Math.abs(net)] : null],
        work: work, notes: notes,
        n: { cost: cost, sell: sell, gain: gain, lt: lt ? 1 : 0, taxGain: tCg, taxDiv: tD, ftc: ftc, divIndia: fc.india, tcs: tcs, total: tax, net: net, lostFtc: lostFtc },
        share: "My foreign shares tax for 2026-27: " + M(tax) + ".",
        csv: [["Item", "Amount"], ["Cost", cost], ["Sale value", sell], ["Gain", gain], ["Tax on gain", tCg], ["Tax on dividends", tD], ["Foreign tax credit", -ftc], ["TCS credit", -tcs], ["Net", net]]
      };
    }
  });
})();

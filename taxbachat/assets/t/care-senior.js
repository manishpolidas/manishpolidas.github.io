/* Senior citizen tax: pension (salary, with the standard deduction), bank interest (80TTB up to ₹50,000, old regime),
   SCSS and other interest, annuities and rent, in both regimes, plus advance tax, TDS and the 75+ no-return rule. */
(function () {
  var T = TB.T, M = T.money, R = Math.round;

  // ---- BEGIN round-107 H24: income from 1 April next year, by t/next-year.js. With v.nyr not "next" the answer is this page's usual one.
  var N = TB.nextYear, end = +N.NY.slice(0, 4) + 1;
  function later(v) { return v.nyr === "next" ? N.at("Pension and interest from April " + (end - 1) + " count in tax year " + N.NY + ".") : null; }
  // ---- END round-107 H24

  TB.tool({
    render: function (r, v) {   // round-107 H24
      var X = later(v), tip = document.getElementById("nyrt");
      if (tip) tip.hidden = !X;
      N.paint(r, X);
    },
    calc: function (v) {
      var age = v.age || 0, nx = later(v), L = nx ? nx.L : TB.tax.L;   // round-107 H24
      if (!v.pen && !v.bint && !v.scss && !v.ann && !v.rent) return { empty: true, emptySub: "Enter your pension, interest or rent for the year." };
      if (!age && nx) return { empty: true, emptySub: N.mark("Enter your age on 31 March " + end + ". The old regime’s higher tax-free limit starts at 60 and again at 80.") };
      if (!age) return { empty: true, emptySub: "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80." };
      if (age < 60) return { empty: true, emptySub: "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers." };
      if (age > 120) return { empty: true, emptySub: "Check the age: it should be your age in years." };
      var res = v.res !== "nr";
      var hp = v.rent * 0.7; // rent less the 30% deduction
      var other = v.bint + v.scss + v.ann;
      // 80TTB covers deposits with a bank, co-operative bank or post office: SCSS (a post office or bank deposit) counts,
      // within the one cap with the other deposit interest
      var ttb = res ? Math.min(L.ttb, v.bint + v.scss) : 0;
      var base = { salary: v.pen, hp: hp, other: other, age: age, resident: res };
      if (nx) base.year = nx.year;   // round-107 H24
      var nw = TB.tax.compute(Object.assign({}, base, { regime: "new" }));
      var od = TB.tax.compute(Object.assign({}, base, { regime: "old", dedOld: v.ded + ttb }));
      var best = od.total < nw.total ? "old" : "new", pick = best === "old" ? od : nw, diff = Math.abs(od.total - nw.total);
      var band = age >= 80 ? "80 or older" : "60 to 79";
      var exOld = !res ? 250000 : age >= 80 ? 500000 : 300000;
      if (nx) exOld = TB.tax.slabsFor("old", age, res, nx.year)[0].to;   // round-107 H24

      var verdict = pick.total ? "Your tax: <em>" + M(pick.total) + "</em> in the " + TB.care.name(best) : "No tax: <em>₹0</em> in the " + TB.care.name(best);
      if (nx) verdict = nx.wrap(verdict);
      var sub = od.total === nw.total ? "Both regimes give the same tax." : "The " + TB.care.name(best) + " is cheaper by " + M(diff) + ".";

      var hints = [];
      if (!res) hints.push("<b>Non-resident.</b> There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at " + T.lakh(exOld) + ".");
      else if (ttb) hints.push("<b>80TTB.</b> " + M(ttb) + " of your bank, co-operative bank and post office deposit interest is deductible in the old regime" + (v.scss ? ", SCSS interest included" : "") + ". Annuities and other income are not counted.");
      var tdsNote = "";
      if (v.bint > 100000) tdsNote = "If all your deposit interest of " + M(v.bint) + " is with one bank, that bank deducts TDS at 10% on it (" + M(R(v.bint * 0.1)) + ") because it is over ₹1 lakh, unless you give Form 121. Interest with several banks is counted bank by bank.";
      else if (v.bint) tdsNote = "No TDS on your deposit interest of " + M(v.bint) + " while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank.";
      if (tdsNote) hints.push("<b>TDS.</b> " + tdsNote);
      if (tdsNote && nx) hints.push(N.mark("The TDS and advance tax limits here are those of " + N.YR + ". Check them again after the Budget."));   // round-107 H24
      if (res && !pick.total && (v.bint || v.scss || v.ann)) hints.push("<b>Form 121.</b> Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.");
      var adv = !v.biz && res;
      if (adv) hints.push("<b>No advance tax.</b> You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.");
      else if (pick.total >= 10000) hints.push("<b>Advance tax applies.</b> " + (v.biz ? "With business or professional income the senior exemption is lost, so" : "As a non-resident,") + " pay tax in instalments if the tax left after TDS is ₹10,000 or more.");

      var only = !v.scss && !v.ann && !v.rent && !v.biz;
      var p194 = age >= 75 && res && only && v.same && (v.pen > 0 || v.bint > 0) ? 1 : 0;
      var noRet = "";
      if (age >= 75 && res) {
        if (p194) noRet = "<b>You may not need to file a return.</b> At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.";
        else noRet = "<b>The no-return rule for age 75 and over does not apply yet.</b> It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. " + (v.same ? "" : "Tick the box if your pension and interest are with one bank.");
      }
      if (noRet) hints.push(noRet);

      var work = [];
      work.push(["Pension from a former employer", "Taxed as salary", v.pen]);
      if (v.pen) work.push(["Standard deduction on it", M(L.stdNew) + " in the new regime, " + M(L.stdOld) + " in the old, at most the pension", -(nw.std)]);
      if (v.bint) work.push(["Bank, co-operative and post office deposit interest", "", v.bint]);
      if (v.scss) work.push(["SCSS interest", "Taxable; counts for 80TTB with your deposit interest", v.scss]);
      if (v.ann) work.push(["Annuity and other income", "No standard deduction", v.ann]);
      if (v.rent) work.push(["Rent after the 30% deduction", M(v.rent) + " × 70%", R(hp)]);
      work.push(["New regime: income taxed at slab rates", "Nil up to " + T.lakh(TB.tax.slabsFor("new", 0, true, nx ? nx.year : undefined)[0].to) + "; rebate makes income up to " + T.lakh(TB.tax.rebateFor(nx ? nx.year : undefined).upto) + " tax-free", R(nw.ti)]);
      work.push(["New regime: tax with cess", "", nw.total]);
      work.push(["Old regime: income before deductions", "", R(od.gross)]);
      if (ttb) work.push(["Less 80TTB", "Up to " + M(L.ttb) + " of deposit and SCSS interest", -ttb]);
      if (v.ded) work.push(["Less other old-regime deductions", "80C, 80D and the like", -Math.min(v.ded, od.gross)]);
      work.push(["Old regime: income taxed at slab rates", "Nil up to " + M(exOld) + " for your age", R(od.ti)]);
      work.push(["Old regime: tax with cess", "", od.total]);
      work.push(["The cheaper regime", TB.care.name(best), pick.total]);

      return {
        verdict: verdict, sub: sub,
        cmp: [
          { label: "New regime", value: nw.total, win: best === "new", rows: [["Taxable income", R(nw.ti)]] },
          { label: "Old regime", value: od.total, win: best === "old", rows: [["Taxable income", R(od.ti)], ["80TTB", ttb]] }
        ],
        rows: [["Income taxed at slab rates", R(pick.ti)], ["Rebate", -pick.rebate], ["Cess, " + T.pct(L.cess), pick.cess], ["Total tax", pick.total]],
        hint: hints.join("<br>"),
        work: work,
        notes: ["Age " + age + " puts you in the " + band + " group: in the old regime the first " + M(exOld) + " of income is tax-free" + (res ? "." : " only for residents, so non-residents start at " + T.lakh(exOld) + "."),
          "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions."],
        n: { nw: nw.total, od: od.total, tax: pick.total, ttb: ttb, nwTi: R(nw.ti), odTi: R(od.ti), p194: p194, adv: adv ? 0 : 1, exOld: exOld },
        share: "My tax as a senior citizen for " + (nx ? nx.label + nx.plain : "2026-27") + ": " + M(pick.total) + " in the " + TB.care.name(best) + ".",
        csv: (nx ? [["Tax year " + nx.label + nx.plain, "", ""]] : []).concat([["Item", "New regime", "Old regime"], ["Taxable income", R(nw.ti), R(od.ti)], ["Tax with cess", nw.total, od.total]])
      };
    }
  });
})();

/* RBI Floating Rate Savings Bonds, 2020 (Taxable): half-yearly interest at the NSC rate plus 0.35%, taxed at your slab,
   seven-year tenure, premature redemption for senior citizens, and the yearly income after tax against a bank FD. */
(function () {
  var T = TB.T, D = T.data() || {};
  var RATE = D.rate || 8.05, TDS = D.tds || 0.10, MINI = D.min || 1000, YEARS = D.tenure || 7;

  // Tax on `extra` of interest added to the person's other income.
  function taxOn(v, extra) {
    if (!v.salary || !extra) return 0;
    var o = { regime: v.regime === "old" ? "old" : "new", age: v.age || 30, salary: v.salary };
    var a = TB.tax.compute(Object.assign({}, o, { other: extra })).total, b = TB.tax.compute(o).total;
    return Math.max(0, a - b);
  }
  // Years' lock-in for a senior citizen by age on the day of redemption.
  function lock(age) { return age >= 80 ? 4 : age >= 70 ? 5 : age >= 60 ? 6 : 0; }

  TB.tool({
    calc: function (v) {
      var amt = v.amt || 0, H = Math.round(v.years || 0);
      var c = v._given.coupon ? v.coupon : RATE, f = v._given.fd ? v.fd : (D.fd || 7);
      if (!amt) return { empty: true, emptySub: "Enter the amount you will put in, from ₹1,000 in multiples of ₹1,000." };
      if (amt < MINI) return { empty: true, emptySub: "The least you can put in is ₹1,000." };
      if (amt % MINI) return { empty: true, emptySub: "The bonds come in multiples of ₹1,000. Try " + T.money(Math.floor(amt / MINI) * MINI) + " or " + T.money(Math.ceil(amt / MINI) * MINI) + "." };
      if (H < 1 || H > YEARS) return { empty: true, emptySub: "Enter how many years you will hold the bonds, from 1 to " + YEARS + "." };
      if (c <= 0 || c > 15) return { empty: true, emptySub: "Check the coupon: it is " + RATE + "% a year for " + (D.rate_for || "this half-year") + "." };
      var age = v.age || 0, lk = lock(age), early = H < YEARS;
      if (early && !lk) return { empty: true, emptySub: "Only senior citizens can redeem early, and only from age 60. Others hold the bonds for all " + YEARS + " years: enter " + YEARS + ", or enter your age if you are 60 or over." };
      if (early && H < lk) return { empty: true, emptySub: "At " + age + " the lock-in is " + lk + " years. Enter " + lk + " or more years to redeem early." };

      var yr = Math.round(amt * c / 100), half = amt * c / 200;
      var tds = Math.round(yr * TDS), tx = Math.round(taxOn(v, yr)), post = yr - tx;
      var fdi = Math.round(amt * f / 100), fdx = Math.round(taxOn(v, fdi)), fdp = fdi - fdx;
      var pen = early ? Math.round(half * 0.5) : 0;
      var totalInt = yr * H, totalTax = tx * H, totalPost = post * H - pen;
      var rate = v.salary && yr ? tx / yr : 0;

      var rows = [], csv = [["Year", "Interest on 1 January", "Interest on 1 July", "Yearly interest", "TDS at 10%", "Tax at your slab", "Interest after tax", "Same money in a bank FD, after tax"]];
      for (var y = 1; y <= H; y++) {
        var last = y === H && early;
        var inc = last ? post - pen : post;
        rows.push({ cls: y === H ? "hi" : "", cells: ["Year " + y, Math.round(half), Math.round(half) - (last ? pen : 0), yr - (last ? pen : 0), tds, tx, inc, fdp] });
        csv.push([y, Math.round(half), Math.round(half) - (last ? pen : 0), yr - (last ? pen : 0), tds, tx, inc, fdp]);
      }
      var bondTot = totalPost, fdTot = fdp * H;
      var cmp = [
        { label: "RBI bond at " + c + "%", value: post, win: post >= fdp, bar: Math.min(1, post / Math.max(post, fdp)), rows: [["Interest a year", yr], ["Tax at your slab", -tx], ["TDS already cut", tds]] },
        { label: "Bank FD at " + f + "%", value: fdp, win: fdp > post, bar: Math.min(1, fdp / Math.max(post, fdp)), rows: [["Interest a year", fdi], ["Tax at your slab", -fdx], ["Bank FD, per year", fdp]] }
      ];
      var hint = "";
      if (!v.salary) hint = "<b>Add your salary</b> under “Your tax” to see the tax on this interest at your slab. Until then the tax shown is nil.";
      else if (tx < tds) hint = "<b>TDS is more than your tax.</b> The bank or post office cuts " + T.money(tds) + " a year, but your tax on it is " + T.money(tx) + ". You can claim the difference back when you file your return" + (tx === 0 ? " (or give Form 15G or 15H if your total income is below the taxable limit)" : "") + ".";
      else if (tx > tds) hint = "<b>Pay the rest yourself.</b> TDS covers " + T.money(tds) + " of the " + T.money(tx) + " tax a year; you pay the " + T.money(tx - tds) + " balance as advance tax or with your return.";

      var work = [
        ["Coupon", "NSC rate plus 0.35%, reset on 1 January and 1 July", c + "%"],
        ["Interest each half-year", T.money(amt) + " × " + c + "% ÷ 2", Math.round(half)],
        ["Interest a year", "Two payments, on 1 January and 1 July", yr],
        ["TDS deducted", "10% of the interest, paid to the government for you", -tds],
        ["Tax at your slab", v.salary ? "Your tax with this interest, less your tax without it" : "Add your salary to work this out", -tx],
        ["Interest after tax, a year", "", post]
      ];
      if (early) work.push(["Penalty for redeeming early", "Half of the last six months’ interest is kept back", -pen]);
      work.push(["Total after tax over " + H + " years", early ? "Yearly after-tax interest × " + H + " less the penalty; your " + T.money(amt) + " comes back too" : "Yearly after-tax interest × " + H + "; your " + T.money(amt) + " comes back at the end", bondTot]);

      return {
        verdict: "You get <em>" + T.money(post) + "</em> a year after tax",
        sub: T.money(yr) + " of interest a year (" + T.money(Math.round(half)) + " every six months) on " + T.money(amt) + ", with " + T.money(tx) + " of tax" + (rate ? " at about " + T.pct(rate, 1) + " of the interest" : "") + ". A bank FD at " + f + "% gives " + T.money(fdp) + (fdp > post ? ", more" : ", less") + ".",
        cmp: cmp,
        rows: [["Interest, " + H + " years", totalInt], ["Tax at your slab", -totalTax], early ? ["Penalty for early exit", -pen] : null, ["Interest after tax", bondTot], ["Principal back", amt], early ? ["Lock-in at your age", lk + " years"] : null],
        table: { head: ["Year", "1 January", "1 July", "Interest", "TDS", "Tax", "After tax", "Bank FD after tax"], rows: rows },
        hint: hint,
        notes: ["The coupon is reset every six months, so later payments will differ from " + c + "%; this page keeps " + c + "% for every period. The bond is for resident individuals and HUFs, not NRIs.",
          "Interest is paid half-yearly with no compounding. The bank FD is assumed to pay out its interest too, so the two are like for like."],
        work: work,
        n: { yearly: yr, half: Math.round(half), tds: tds, tax: tx, post: post, fdPost: fdp, penalty: pen, total: bondTot, lock: lk, totalInt: totalInt },
        share: "RBI floating rate bonds: " + T.money(amt) + " gives " + T.money(post) + " a year after tax at my slab.",
        csv: csv
      };
    }
  });
})();

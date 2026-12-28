/* Gratuity calculator: the legal amount, eligibility, the tax-free part and the tax on the rest. */
(function () {
  var T = TB.T, LV = TB.leave, CEIL = LV.CAP.gratuity;

  // ---- BEGIN round-88 gratuity-calculator (pro rata)
  // Code on Social Security, 2020, section 53: no five-year wait when a fixed term expires or on death (1), and "the employer
  // shall pay gratuity on pro rata basis" (2). How to count part years is this site's reading: years, months and days served.
  // English on every language page. o: how, s (service), wages (after the 50% rule), shown (the page's own amount).
  function proRata(o) {
    var yrs = LV.decimal(o.s), full = o.wages * 15 / 26 * yrs, amt = Math.round(Math.min(full, CEIL)), fixed = o.how === "fixed", under = o.s.y < 1;
    var p = [(fixed ? "The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked." :
      "If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked. For disablement it does not say this.") +
      " Counting " + LV.words(o.s) + " exactly: " + T.money(o.wages) + " × 15 ÷ 26 × " + yrs.toFixed(2) + " years = " + T.money(full) + (full > CEIL ? ", held to the " + T.money(CEIL) + " ceiling" : "") + "."];
    if (Math.abs(amt - o.shown) > 1) p.push("The main result on this page shows " + T.money(o.shown) + ", because it counts whole years only.");
    if (fixed && under) p.push("<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.");
    if (fixed) p.push("This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.");
    p.push("The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.");
    return { amt: amt, html: '<div lang="en-IN"><h3>By exact time served: about ' + T.money(amt) + "</h3><ul class=\"bullets\">" + p.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>" };
  }
  // ---- END round-88 gratuity-calculator

  TB.tool({
    render: function (r, v) {   // round-104 H11
      LV.ease([].concat(v.how === "working" || v.sector === "govt" ? ["recv"] : [], v.sector === "not" ? ["avg10"] : []),
        r.n && r.n.eligible && v.sector === "cov" && v.rule50 && !v.total ? "Is basic pay less than half of your total pay? Then the law can give you more. Add your total pay in “DA and total pay” above." :
        r.n && r.n.taxable > 0 && !v.sal ? "The tax here counts this as your only pay in the year. Add your other salary in the section above for the right tax." : "");
    },
    calc: function (v) {
      if (v.how === "working") {
        // The guide says only: "Gratuity paid while you are still in the job is taxed." No exemption, no 5-year test, no ceiling.
        if (!v.recv) return { empty: true, emptySub: "Enter the gratuity you were paid while still in the job, under What you actually received." };
        var txw = LV.extraTax(v, v.recv);
        return {
          verdict: "All <em>" + T.money(v.recv) + "</em> of this gratuity is taxable",
          sub: "Gratuity paid while you are still in the job gets no tax-free part. It is added to your salary, costing about " + T.money(txw.tax) + " in tax.",
          rows: [["Gratuity paid", v.recv], ["Tax-free", 0], ["Taxable", v.recv], ["Extra tax this year", txw.tax], ["You keep", v.recv - txw.tax]],
          hint: "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.",
          work: [["Gratuity paid", "As you entered it", v.recv], ["Tax-free part", "None while you are still in the job", 0],
            ["Extra tax", "Tax with the gratuity less tax without it, cess included", txw.tax], ["Taxable part", "All of it, added to your salary", v.recv]],
          notes: ["“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.",
            "The tax is the difference in your 2026-27 tax with and without it, at " + (v.regime === "old" ? "old" : "new") + " regime rates. Your employer may deduct TDS differently."],
          n: { gratuity: Math.round(v.recv), legal: 0, exempt: 0, taxable: Math.round(v.recv), tax: txw.tax, eligible: 0, taxFormula: 0 },
          share: "My gratuity paid while still in the job is " + T.money(v.recv) + ", all of it taxable."
        };
      }
      var s = LV.service(v.joined, v.left);
      if (!v.joined || !v.left) return { empty: true, emptySub: !v.joined ? "Enter the date you joined and your last working day." : "Now enter your last working day to see your gratuity." };
      if (!s) return { empty: true, emptySub: "Your last working day must be on or after the day you joined." };
      var sector = v.sector || "cov", how = v.how || "norm";
      var yrsR = LV.rounded(s), yrsC = s.y;
      var basicDa = (v.basic || 0) + (v.da || 0);
      var need = how === "death" ? 0 : how === "fixed" ? 1 : 5;
      var eligible = how === "death" || (s.y > need || (s.y === need));
      if (sector === "govt") {
        if (!v.recv) return { empty: true, emptySub: "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out." };
        return {
          verdict: "Your gratuity of <em>" + T.money(v.recv) + "</em> is fully tax-free",
          sub: "Government employees pay no tax on gratuity, under both regimes.",
          rows: [["Gratuity received", v.recv], ["Tax-free", v.recv], ["Taxable", 0]],
          work: [["Gratuity received", "As you entered it", v.recv], ["Tax on it", "", 0], ["Tax-free", "All of it for government staff", v.recv]],
          n: { gratuity: v.recv, exempt: v.recv, taxable: 0, tax: 0, years: yrsC, yearsRounded: yrsR }
        };
      }
      if (!basicDa && !(sector === "not" && v.avg10)) return { empty: true, emptySub: "Enter your monthly basic pay." };

      var legal = 0, wages = basicDa, floorUsed = false, taxFormula = 0, formulaText;
      if (sector === "cov") {
        if (v.rule50 && v.total && v.total * 0.5 > basicDa) { wages = v.total * 0.5; floorUsed = true; }
        legal = wages * 15 / 26 * yrsR;
        taxFormula = basicDa * 15 / 26 * yrsR;
        formulaText = "monthly wages × 15 ÷ 26 × " + yrsR + " years";
      } else {
        var avg = v.avg10 || basicDa;
        legal = avg * 15 / 30 * yrsC;
        taxFormula = legal;
        wages = avg;
        formulaText = "average monthly salary × 15 ÷ 30 × " + yrsC + " completed years";
      }
      var capped = sector === "cov" ? Math.min(legal, CEIL) : legal;
      var due = eligible ? capped : 0;
      var recv = v.recv > 0 ? v.recv : due;
      if (!eligible && !v.recv) recv = 0;
      var room = Math.max(0, CEIL - (v.prior || 0));
      var exempt = Math.min(room, taxFormula, recv);
      if (!eligible && recv > 0 && sector === "cov") exempt = Math.min(exempt, recv); // paid by choice
      var taxable = Math.max(0, recv - exempt);
      var tx = LV.extraTax(v, taxable);

      var work = [["Your service", "From " + v.joined + " to " + v.left + ", counting the last day", LV.words(s)],
        ["Years counted", sector === "cov" ? "A part year over six months counts as a full year" : "Completed years only", (sector === "cov" ? yrsR : yrsC) + " years"]];
      if (sector === "cov") {
        work.push(["Monthly wages", floorUsed ? "Basic and DA " + T.money(basicDa) + " is under half of your total pay, so wages are 50% of " + T.money(v.total) : "Basic pay plus DA", wages]);
      } else {
        work.push(["Average monthly salary", "Last 10 months’ basic and DA", wages]);
      }
      work.push(["Gratuity by the formula", formulaText, legal]);
      if (sector === "cov" && legal > CEIL) work.push(["Ceiling", "The legal ceiling is ₹20 lakh", -(legal - CEIL)]);
      if (!eligible) work.push(["You have not qualified yet", "You need " + need + " years of service for this kind of exit", -capped]);
      work.push(["Gratuity paid", v.recv > 0 ? "The amount you entered" : "As above", recv]);
      work.push(["Limit for tax-free", "₹20 lakh over your career" + (v.prior ? ", less " + T.money(v.prior) + " used earlier" : ""), room]);
      work.push(["Tax-free formula amount", sector === "cov" ? "15 ÷ 26 × basic and DA × years" : "15 ÷ 30 × average salary × completed years", taxFormula]);
      work.push(["Tax-free part", "The least of the limit, the formula amount and the amount paid", exempt]);
      work.push(["Taxable part", "Added to your salary", taxable]);
      work.push(["Extra tax", "Tax with the gratuity less tax without it, cess included", tx.tax]);
      work.push(["Your gratuity", "Tax-free part plus taxable part", exempt + taxable]);   // the headline figure

      var verdict, sub;
      if (!eligible && !recv) {
        var left = need - s.y;
        verdict = "No gratuity is due yet";
        sub = "You have " + LV.words(s) + " of service and need " + need + " years for this kind of exit. At your last day the formula would give " + T.money(capped) + ". " +
          (how === "norm" && s.y === need - 1 && s.m >= 6 ? "You are close; ask HR whether they count your service as five years." : "");
      } else {
        verdict = "Your gratuity: <em>" + T.money(recv) + "</em>";
        sub = (taxable ? T.money(exempt) + " is tax-free and " + T.money(taxable) + " is taxed, costing about " + T.money(tx.tax) + " in tax." : "All of it is tax-free.") +
          " Service counted: " + LV.words(s) + ".";
      }
      var hint = "";
      if (floorUsed) hint = "<b>The 50% rule.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + T.money(wages) +
        ". The tax-free part still counts basic and DA only (" + T.money(basicDa) + "), so " + T.money(Math.max(0, legal - taxFormula)) + " of the gratuity is taxable.";
      else if (sector === "cov" && legal > CEIL) hint = "<b>Ceiling.</b> The formula gives " + T.money(legal) + ", but gratuity under the law is limited to ₹20 lakh. Anything your employer pays above that is by choice, and taxed.";
      else if (how === "fixed" && eligible) hint = "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.";
      var pr = sector === "cov" && (how === "fixed" || how === "death") ? proRata({ how: how, s: s, wages: wages, shown: Math.round(due) }) : null; // round-88
      return {
        verdict: verdict, sub: sub, html: pr ? pr.html : "",
        rows: [["Gratuity paid", recv], ["Tax-free", exempt], ["Taxable", taxable], ["Extra tax this year", tx.tax],
          ["You keep", recv - tx.tax]],
        hint: hint, work: work,
        notes: ["The tax is the difference in your 2026-27 tax with and without the taxable part, at " + (v.regime === "old" ? "old" : "new") + " regime rates. Your employer may deduct TDS differently."],
        n: { gratuity: Math.round(recv), legal: Math.round(capped), exempt: Math.round(exempt), taxable: Math.round(taxable), tax: tx.tax,
          years: yrsC, yearsRounded: yrsR, wages: Math.round(wages), eligible: eligible ? 1 : 0, taxFormula: Math.round(taxFormula), proRata: pr ? pr.amt : 0 },
        share: "My gratuity works out at " + T.money(recv) + ", of which " + T.money(exempt) + " is tax-free."
      };
    }
  });
})();

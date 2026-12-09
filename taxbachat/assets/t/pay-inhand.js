/* In-hand salary calculator: annual CTC to monthly take-home, in both regimes. The sums are in pay-core.js. */
(function () {
  var T = TB.T, P = TB.pay, M = T.money;

  TB.tool({
    calc: function (v) {
      if (!v.ctc) return { empty: true, emptySub: "Enter your yearly CTC (cost to company) to see what reaches your bank account." };
      var o = P.opts(v);
      o.varT = v.varT; o.varPct = v._given.varPct ? v.varPct : 100; o.ceil = v.ceil || P.CEIL;
      var s = P.run(o);
      if (s.err) return { empty: true, emptySub: s.err };
      var rg = v.regime === "old" ? "old" : "new", other = rg === "new" ? "old" : "new";
      var R = s.rg[rg], Q = s.rg[other], nm = { "new": "new regime", old: "old regime" };
      var tdsM = R.taxFixed / 12, eeM = s.eePf / 12, ptM = s.pt.annual / 12;
      var grossM = s.gross / 12, inM = R.monthly;

      var rows = [
        ["Basic pay", s.basic / 12, s.basic],
        ["House rent allowance (HRA)", s.hra / 12, s.hra],
        ["Special allowance", s.special / 12, s.special],
        { cls: "hi", cells: ["Gross monthly pay", grossM, s.gross] },
        ["Less your PF, " + T.pct(P.PF) + " of " + (v.pf === "cap" ? "the wage ceiling" : "basic"), -eeM, -s.eePf],
        ["Less professional tax" + (s.pt.name ? ", " + s.pt.name : ""), -ptM, -s.pt.annual],
        ["Less income tax cut by your employer (TDS)", -tdsM, -R.taxFixed],
        { cls: "hi", cells: ["In your bank account", inM, inM * 12] }
      ];

      var cmp = ["new", "old"].map(function (k) {
        var x = s.rg[k];
        return { label: (k === "new" ? "New regime" : "Old regime") + (k === s.best ? " (lower tax)" : ""), value: x.monthly, win: k === s.best,
          rows: [["Tax a year", x.taxAll], ["Tax cut each month", x.taxFixed / 12], ["In hand a year", x.yearly]] };
      });

      var work = [
        ["Your CTC", "The total your employer says it spends on you in a year", s.ctc]
      ];
      if (s.varT) work.push(["Less variable pay", "Paid separately, so kept out of the monthly figure", -s.varT]);
      if (s.inPf) work.push(["Less employer PF", T.pct(P.PF) + " of " + (v.pf === "cap" ? "the wage ceiling of " + M(o.ceil) + " a month" : "basic pay") + ": " + M(s.pfWage) + " a year of wages. It goes to your PF account, not to you.", -s.inPf]);
      if (s.inGr) work.push(["Less gratuity provision", "4.81% of basic pay, set aside for the day you leave after 5 years", -s.inGr]);
      work.push(["Fixed pay you receive each year", "Basic + HRA + special allowance", s.gross]);
      work.push(["Less your own PF", T.pct(P.PF) + " of the same wages", -s.eePf]);
      if (s.pt.annual) work.push(["Less professional tax", s.pt.name + ": the state’s slab for " + M(s.gross / 12) + " a month", -s.pt.annual]);
      var tx = R.fixed;
      work.push(["Tax: salary taxed under the " + nm[rg], "Fixed pay " + M(s.gross) + (rg === "old" && s.hraEx ? ", less HRA exemption " + M(s.hraEx) : "") + ", standard deduction " + M(tx.std) + (rg === "old" && tx.ded ? ", deductions " + M(tx.ded) : "") + ", taxable income " + M(tx.ti), "" ]);
      (tx.lines || []).filter(function (l) { return /tax|rebate|surcharge|cess|relief/i.test(l[0]) && !/^Income|^Total income/.test(l[0]); }).forEach(function (l) {
        work.push([l[0], "", l[1]]);
      });
      work.push(["Tax each month", "Your employer spreads the year’s tax evenly over 12 months", tdsM]);
      work.push(["In hand each month", "(Fixed pay − your PF − professional tax − tax) ÷ 12", inM]);

      var parts = [];
      if (s.varT) parts.push("Variable pay of " + M(s.varPaid) + " comes on top when it is paid: about " + M(R.varNet) + " after the extra tax.");
      var hint = "";
      if (s.pt.kind === "ask") hint = v.state ? "<b>Professional tax.</b> We have not built " + TB.esc(s.pt.name) + "’s slab, so it is left out. Type your payslip’s figure under ‘Professional tax’ to include it." : "<b>Choose your state</b> so professional tax can come off. Until then it is left out.";
      else if (s.pt.kind === "slab" && !s.pt.ok) hint = "<b>Professional tax.</b> " + TB.esc(s.pt.name) + "’s slab is taken from published tables we could not match to the state’s own notification. Compare with your payslip, or type your figure.";
      if (s.excess) hint += " <b>Employer PF above ₹7.5 lakh</b> a year is taxed as salary: " + M(s.excess) + " is added to your income.";
      if (rg === "old" && Q.yearly > R.yearly) hint += " The new regime would leave you " + M(s.diff) + " a year better off.";
      if (rg === "new" && Q.yearly > R.yearly) hint += " The old regime would leave you " + M(s.diff) + " a year better off with the deductions you entered.";

      var notes = [
        "Employer PF " + (s.inPf ? "(" + M(s.inPf) + " a year) " : "") + "and gratuity (" + M(s.grat) + " a year) are part of your CTC but not your pay: they build up in your PF account and your gratuity.",
        "Monthly tax is your year’s tax ÷ 12. Employers may cut more in some months, and professional tax can be ₹300 in February in some states. Your payslip is the final word."
      ];
      if (v.pf === "cap") notes.push("PF is worked on a ceiling of " + M(o.ceil) + " a month, so your employer’s 12% is at most " + M(o.ceil * 12 * 0.12 / 12) + " a month.");

      return {
        verdict: "You take home about <em>" + M(inM) + "</em> a month",
        sub: M(R.yearly) + " a year in hand after tax, PF and professional tax in the " + nm[rg] + (s.varT ? ", counting " + M(s.varPaid) + " of variable pay before tax" : "") + ". " + parts.join(" "),
        cmp: cmp,
        table: { head: ["", "A month", "A year"], rows: rows },
        html: '<details class="opt2"><summary>Professional tax in every state at ' + M(s.gross / 12) + ' a month</summary>' + P.ptTable(s.gross / 12, v.woman) + "</details>",
        hint: hint,
        work: work,
        notes: notes,
        n: { gross: s.gross, basic: s.basic, hra: s.hra, special: s.special, erPf: s.erPf, eePf: s.eePf, grat: s.grat, pt: s.pt.annual,
          taxNew: s.rg["new"].taxFixed, taxOld: s.rg.old.taxFixed, inhand: Math.round(inM), inhandYear: Math.round(R.yearly),
          inhandNew: Math.round(s.rg["new"].monthly), inhandOld: Math.round(s.rg.old.monthly), hraEx: s.hraEx, taxAllNew: s.rg["new"].taxAll, varNet: Math.round(R.varNet) },
        share: "My in-hand salary on a CTC of " + M(s.ctc) + ": about " + M(inM) + " a month.",
        csv: [["Item", "A month", "A year"]].concat(rows.map(function (r) { var c = r.cells || r; return [c[0], Math.round(c[1]), Math.round(c[2])]; }))
      };
    }
  });
})();

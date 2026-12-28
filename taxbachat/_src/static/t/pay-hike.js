/* Salary hike calculator: what a raise adds to take-home after PF, professional tax and income tax, in both regimes,
   and whether it crosses the Rs 12 lakh rebate line. The sums are in pay-core.js. */
(function () {
  var T = TB.T, P = TB.pay, M = T.money;

  // ---- BEGIN round-94 F23, round-99 G15: new in-hand pay, its real rise, and TDS a month for a hike from April 2027.
  // Three states, by themselves: before the February 2027 Budget; after it, while the BUDGET block of static/tax.js is still
  // empty; and with that block filled, when the new pay is worked again on the 2027-28 rates (o2.year = "next"), marked as
  // proposed until the block says enacted. The main answer always stays on the picked year's rates.
  function april(A, B, yr, rg, o2) {
    var X = TB.tax.NEXT, N = X ? P.run(Object.assign({}, o2, { year: "next" })).rg[rg] : B, prop = !!X && X.status === "proposed";
    var d = A.monthly > 0 ? N.monthly / A.monthly - 1 : null, was = Math.round(A.taxAll / 12), now = Math.round(N.taxAll / 12);
    var tax = function (x) { return x ? M(x) : "nil"; };
    return [
      ["New in-hand pay" + (X ? " from April 2027" : "") + ": " + M(N.monthly) + " a month. ", "Now it is " + M(A.monthly) + (d === null ? "." : ", so that is " + T.pct(Math.abs(d), 1) + (d < 0 ? " less." : " more."))],
      ["TDS from April 2027: " + (now ? "about " + M(now) + " a month. " : "nil. "), now === was ? "That is the same as at your current pay." : "At your current pay it is " + tax(was) + ", so TDS goes " + (now > was ? "up" : "down") + " by about " + M(Math.abs(now - was)) + " a month."],
      X ? ["Worked on " + (prop ? "the proposed " : "") + X.year + " rates. ", (prop ? "They are not law yet: Parliament can change them, and your TDS with them. " : "") + "Your current pay, and the rest of this answer, use " + yr + " rates."]
        : ["Worked on " + yr + " rates. ", TB.daysLeft("2027-02-01") > 0 ? "The rates for 2027-28 are not known until the February 2027 Budget, so this TDS can change."
          : "This page does not have the 2027-28 rates yet. If the February 2027 Budget changed them, your TDS will differ."]
    ];
  }
  function paint(r, v) {
    // Only the hike box in use is shown; the other one keeps what was typed and was never counted.
    [["pct", v.mode !== "ctc"], ["newCtc", v.mode === "ctc"]].forEach(function (x) { var e = document.getElementById(x[0]); if (e) e.closest(".fld").hidden = !x[1]; });
    var s = document.getElementById("tsub");
    if (!s || r.empty || !r.april) return;
    var box = document.createElement("span");
    box.className = "hk27"; box.lang = "en-IN";
    r.april.forEach(function (l) { var p = document.createElement("span"), b = document.createElement("b"); b.textContent = l[0]; p.appendChild(b); p.appendChild(document.createTextNode(l[1])); box.appendChild(p); });
    s.appendChild(box);
  }
  // ---- END round-94 F23

  TB.tool({
    render: paint,   // round-94 F23
    calc: function (v) {
      if (!v.ctc) return { empty: true, emptySub: "Enter your current yearly CTC." };
      var byCtc = v.mode === "ctc";
      var newC = byCtc ? v.newCtc : Math.round(v.ctc * (1 + (v.pct || 0) / 100));
      if (byCtc && !v.newCtc) return { empty: true, emptySub: "Enter the new CTC you have been offered." };
      if (!byCtc && !v.pct) return { empty: true, emptySub: "Enter the hike as a percentage, or switch to ‘New CTC’." };
      if (newC === v.ctc) return { empty: true, emptySub: "The new CTC is the same as your current one, so nothing changes." };
      var o = P.opts(v), o2 = P.opts(v);
      o.basic = 0; o2.basic = 0; o2.ctc = newC;
      var a = P.run(o), b = P.run(o2);
      if (a.err) return { empty: true, emptySub: "Current CTC: " + a.err };
      if (b.err) return { empty: true, emptySub: "New CTC: " + b.err };
      var rg = v.regime === "old" ? "old" : "new", nm = rg === "new" ? "new regime" : "old regime";
      var A = a.rg[rg], B = b.rg[rg], up = newC > v.ctc, word = up ? "extra" : "less";
      var dCtc = newC - v.ctc, dGross = b.gross - a.gross;
      var dMonth = B.monthly - A.monthly, dYear = B.yearly - A.yearly, dTax = B.taxAll - A.taxAll;
      var dPf = b.eePf - a.eePf, dPt = b.pt.annual - a.pt.annual;
      var eff = dGross ? dTax / dGross : 0, keep = dCtc ? dYear / dCtc : 0;
      var hikePct = (newC / v.ctc - 1);

      var hint = "", ti0 = A.ti, ti1 = B.ti, upto = TB.tax.rebateFor(TB.year()).upto, end = TB.tax.reliefEnd(TB.year()), U = T.lakh(upto);
      if (rg === "new") {
        if (ti0 <= upto && ti1 <= upto) hint = "<b>Still under the " + U + " line.</b> Taxable income stays at or below " + U + " (" + T.lakh(ti1) + " after the " + (up ? "hike" : "change") + "), so the rebate keeps your tax at nil.";
        else if (ti0 <= upto && ti1 > upto) hint = "<b>This crosses the " + U + " line.</b> Your taxable income goes from " + T.lakh(ti0) + " to " + T.lakh(ti1) + ". Above " + U + " the rebate fades out through marginal relief: your tax is capped at the income above the line" + (B.fixed.rebate && ti1 < end ? ", so almost all of the part over " + U + " goes in tax for now" : "") + ".";
        else if (ti0 > upto && A.fixed.rebate && ti0 < end) hint = "<b>You are in the marginal relief stretch</b> just above " + U + ", where most of each extra rupee goes in tax. The effect fades out by about " + T.lakh(Math.floor(end / 1e4) * 1e4) + " of taxable income.";
        else if (ti0 > upto && ti1 <= upto) hint = "<b>This takes you under the " + U + " line.</b> Your taxable income falls from " + T.lakh(ti0) + " to " + T.lakh(ti1) + ", so the rebate brings the tax to nil.";
      }
      if (!hint && dTax > 0) hint = "<b>Tax on the " + word + " pay.</b> Taxable income goes from " + T.lakh(ti0) + " to " + T.lakh(ti1) + ". The extra pay is taxed at " + T.pct(eff, 1) + " on average.";
      if (b.pt.annual !== a.pt.annual && b.pt.kind === "slab") hint += " Professional tax also moves, from " + M(a.pt.annual) + " to " + M(b.pt.annual) + " a year.";
      if (a.pt.kind === "ask") hint += " <b>Choose your state</b> for professional tax; it is left out for now.";

      var cmp = ["new", "old"].map(function (k) {
        var x = a.rg[k], y = b.rg[k], dm = y.monthly - x.monthly, ot = k === "new" ? "old" : "new";
        return { label: (k === "new" ? "New regime" : "Old regime"), value: dm, win: dm > b.rg[ot].monthly - a.rg[ot].monthly + 0.5,
          rows: [["Tax a year", M(x.taxAll) + " to " + M(y.taxAll)], ["In hand a month", M(x.monthly) + " to " + M(y.monthly)]] };
      });

      var rows = [
        ["CTC", v.ctc, newC, dCtc],
        ["Fixed pay you receive", a.gross, b.gross, dGross],
        ["Your PF", -a.eePf, -b.eePf, -dPf],
        ["Professional tax", -a.pt.annual, -b.pt.annual, -dPt],
        ["Income tax, " + nm, -A.taxAll, -B.taxAll, -dTax],
        { cls: "hi", cells: ["In hand a year", A.yearly, B.yearly, dYear] },
        { cls: "hi", cells: ["In hand a month", A.monthly, B.monthly, dMonth] }
      ];
      var work = [
        ["The change in CTC", T.pct(hikePct, 1) + (up ? " hike" : " cut") + ": " + M(v.ctc) + " to " + M(newC), dCtc],
        ["Fixed pay you receive", "CTC less employer PF, gratuity at 4.81% of basic; basic is " + T.pct((o.basicPct > 0 ? o.basicPct : 50) / 100) + " of CTC", dGross],
        ["Your PF changes by", T.pct(P.PF) + " of basic pay" + (v.pf === "cap" ? " up to the wage ceiling" : ""), -dPf]
      ];
      if (dPt) work.push(["Professional tax changes by", a.pt.name, -dPt]);
      work.push(["Tax before the change", "Taxable income " + M(ti0), A.taxAll], ["Tax after the change", "Taxable income " + M(ti1), B.taxAll],
        ["Tax on the " + word + " pay", "The difference", dTax],
        ["Take-home " + word + " each year", "Extra pay less PF, professional tax and tax", dYear],
        ["Take-home " + word + " each month", "A twelfth of that, on fixed pay (tax spread evenly)", dMonth]);

      return {
        verdict: (up ? "You take home <em>" + M(dMonth) + "</em> more a month" : "You take home <em>" + M(-dMonth) + "</em> less a month"),
        sub: "A " + T.pct(Math.abs(hikePct), 1) + (up ? " hike" : " cut") + " from " + T.lakh(v.ctc) + " to " + T.lakh(newC) + " CTC leaves you " + M(Math.abs(dYear)) + " " + (up ? "better" : "worse") + " off a year in the " + nm +
          ": about ₹" + Math.round(keep * 100) + " of every ₹100 of " + (up ? "hike" : "cut") + " in CTC reaches your bank account.",
        april: april(A, B, TB.year(), rg, o2),   // round-94 F23
        cmp: cmp,
        table: { head: ["A year", "Now", "After", "Change"], rows: rows },
        rows: [["Tax on the " + word + " pay", dTax], ["Tax as a share of the " + word + " pay", T.pct(eff, 1)], ["Taken by PF and professional tax", dPf + dPt]],
        hint: hint, work: work,
        notes: ["The hike is assumed to be all fixed pay, with basic pay, HRA share and PF treated the same before and after. Variable pay is left out. Tax is spread evenly over twelve months.",
          "Part of the hike goes to your employer’s PF and gratuity, which are in your CTC but not in your pay."],
        n: { newCtc: newC, dCtc: dCtc, dGross: dGross, dMonth: Math.round(dMonth * 100) / 100, dYear: Math.round(dYear), dTax: dTax, taxBefore: A.taxAll, taxAfter: B.taxAll,
          eff: Math.round(eff * 10000) / 10000, keep: Math.round(keep * 1000) / 1000, ti0: ti0, ti1: ti1, dPf: dPf,
          dMonthNew: Math.round((b.rg["new"].monthly - a.rg["new"].monthly) * 100) / 100, dMonthOld: Math.round((b.rg.old.monthly - a.rg.old.monthly) * 100) / 100 },
        share: "A " + T.pct(Math.abs(hikePct), 1) + " hike adds about " + M(dMonth) + " a month to my take-home.",
        csv: [["", "Now", "After", "Change"]].concat(rows.map(function (r) { var c = r.cells || r; return c.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }))
      };
    }
  });
})();

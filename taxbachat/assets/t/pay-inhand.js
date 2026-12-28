/* In-hand salary calculator: annual CTC to monthly take-home, in both regimes. The sums are in pay-core.js. */
(function () {
  var T = TB.T, P = TB.pay, M = T.money;
  var r2 = function (x) { return Math.round(x * 100) / 100; };

  // ---- BEGIN round-87: a month with unpaid leave, or the month you joined (English on every language page)
  var DAYS = [30, 31, 30, 31, 31, 30, 31, 30, 31, 31, 28, 31];   // April 2026 to March 2027
  /* Fixed pay, PF and tax for one short month. Pay falls by days not paid / days in the month. The year's tax comes from
     the shared engine on the year's reduced pay. Leave: the months before took a twelfth of the full year's tax each and
     the rest is spread evenly from this month to March. Joined: the tax on pay from the joining month to March, spread evenly. */
  function shortMonth(v, o, s, rg) {
    var g = v._given || {}, join = v.lopK === "join", days = v.lopD || 0;
    if (!(days > 0) && !(join && g.lopD)) return null;
    if (v.lopM === "" || v.lopM == null) return { ask: "Choose the month to see its pay." };
    var m = +v.lopM, D = v.lopB === "30" ? 30 : v.lopB === "26" ? 26 : DAYS[m];
    if (days > D) return { ask: "Enter " + D + " days or fewer: that is how many days this month’s pay is divided by." };
    if (join && days === D) return { ask: "Enter fewer days: these leave no paid day in the month you joined." };
    var f = (D - days) / D, gm = s.gross / 12, bm = s.basic / 12, left = 12 - m;
    var cap = o.pfCapped ? o.ceil : Infinity, pfU = Math.min(bm, cap) * P.PF, pfM = Math.min(bm * f, cap) * P.PF;
    var tab = (T.data() || {}).pt || {}, ptU = s.pt.annual / 12, ptM = ptU;
    if (f === 0) ptM = 0;
    else if (s.pt.kind === "slab" && tab[o.state] && tab[o.state].k === "m") ptM = P.pt(o.state, gm * f, { woman: o.woman }).annual / 12;
    var full = join ? left - 1 : 11;                       // full months paid in the tax year
    var yr = gm * (full + f), pfY = pfU * full + pfM, ptY = ptU * full + ptM;
    var hraEx = s.hraEx / 12 * full + P.hra(bm * f, s.hra / 12 * f, (o.rent || 0) / 12, o.metro);
    var ded = rg === "old" ? Math.min(TB.tax.L.c80, pfY + (o.other80c || 0)) + ptY + (o.dedOther || 0) : 0;
    var taxU = s.rg[rg].taxFixed, taxY = P.taxOf(rg, yr, o, ded, hraEx, Math.max(0, pfY - TB.tax.L.retireCap)).total;
    var before = join ? 0 : taxU / 12 * m;
    var due = Math.max(0, (taxY - before) / left), tds = Math.min(due, Math.max(0, gm * f - pfM - ptM));
    var net = gm * f - pfM - ptM - tds;
    return { join: join, m: m, D: D, days: days, f: f, gross: gm * f, cut: gm * (1 - f), pf: pfM, pt: ptM, tds: tds, due: due, net: net, yr: yr, taxY: taxY,
      later: left > 1 ? gm - pfU - ptU - (join ? taxY / left : Math.max(0, taxY - before - tds) / (left - 1)) : null, back: Math.max(0, before - taxY), before: before, left: left };
  }
  function shortHtml(x, s, R) {
    if (x.ask) return "<p><b>One short month.</b> " + x.ask + "</p>";
    var name = P.MONTHS[x.m] + (x.m < 9 ? " 2026" : " 2027"), row = function (a, b, c) { return [a, b, c]; };
    var n = (+x.days).toLocaleString("en-IN", { maximumFractionDigits: 2 }), dw = n + " day" + (x.days === 1 ? "" : "s");
    var h = "<h3>" + name + ": about " + M(x.net) + " in your bank account</h3><p>" + (x.join ? "The month you joined, with " + dw + " before you started" : dw + " of unpaid leave")
      + ": " + M(x.cut) + " less pay before cuts, and " + M(Math.abs(R.monthly - x.net)) + (x.net > R.monthly ? " more" : " less") + " in hand than the usual month above.</p>";
    h += T.table({ head: ["", "Usual month", name], rows: [
      row("Fixed pay", s.gross / 12, x.gross), row("Less your PF", -s.eePf / 12, -x.pf), row("Less professional tax", -s.pt.annual / 12, -x.pt),
      row("Less income tax (TDS)", -R.taxFixed / 12, -x.tds), { cls: "hi", cells: ["In your bank account", R.monthly, x.net] }] });
    h += '<details class="opt2"><summary>How this month is worked out</summary><ul class="bullets"><li>Fixed pay: ' + M(s.gross / 12) + " ÷ " + x.D + " × " + (x.D - x.days).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + " days = " + M(x.gross) + ".</li>"
      + "<li>PF is " + T.pct(P.PF) + " of the basic pay earned this month, up to the wage ceiling if you chose that.</li>"
      + "<li>Tax for the year on " + M(x.yr) + " of pay: " + M(x.taxY) + ". " + (x.join ? "" : x.before ? "Less " + M(x.before) + " already cut in the months before. " : "")
      + (x.left > 1 ? "Spread evenly over the " + x.left + " months to March" : "This is the last month of the tax year") + ": " + M(x.due) + ".</li></ul></details>";
    var p = [];
    if (x.due - x.tds > 1) p.push("This month’s pay can’t cover all its tax: " + M(x.due - x.tds) + (x.left > 1 ? " moves to later months." : " is left to pay with your return."));
    if (x.back > 1) p.push("The months before already took " + M(x.back) + " more than the year’s tax now. If your employer doesn’t return it by March, claim it in your return.");
    if (x.later != null) p.push("Each later month up to March: about " + M(x.later) + " in hand.");
    if (x.join) p.push("This counts only this job’s pay from " + name + ". If you had pay from another job since April, more tax may be due: give that employer’s figures to the new one.");
    p.push("An estimate. Your employer may divide by a different number of days, cut tax unevenly, or make the leave cut a month later.");
    return h + "<p>" + p.join(" ") + "</p>";
  }
  // ---- END round-87

  // ---- BEGIN round 116 J18: the usual month's figures, for the boxes of the payslip checker. "sample=1" makes that page say
  // "Sample numbers — replace with yours", as they are our estimate and not the payslip. The net pay box is left for the visitor.
  function slip(v, o, s, rg) {
    var m = function (x) { return Math.round(x / 12); }, gross = m(s.gross), basic = m(s.basic), hra = m(s.hra);
    // Professional tax in an ordinary month: a state with a bigger February cut (200 × 11 + 300) shows the smaller one.
    var tab = ((T.data() || {}).pt || {})[o.state], pt = m(s.pt.annual);
    if (tab && tab.k === "m") tab.s.forEach(function (r) { if (r[2] != null && r[1] * 11 + r[2] === s.pt.annual) pt = r[1]; });
    var q = { basic: basic, hra: hra, special: gross - basic - hra, pf: m(s.eePf), pt: pt, tds: m(s.rg[rg].taxFixed), regime: rg,
      state: v.state || "", city: v.city === "other" ? "other" : "metro", rent: Math.round(o.rent || 0) };
    if (rg === "old") q.ded = Math.max(0, Math.round(s.c80 - Math.min(TB.tax.L.c80, s.eePf) + (o.dedOther || 0)));
    return "#?" + Object.keys(q).filter(function (k) { return q[k]; }).map(function (k) { return k + "=" + encodeURIComponent(q[k]); }).join("&") + "&sample=1";
  }
  // ---- END round 116 J18

  TB.tool({
    render: function (r) {   // round 116 J18: the "What next" link carries them (build.py points it at the page in the visitor's language)
      var a = document.querySelector('#tnext a[href*="/payslip-checker/"]');
      if (a) a.setAttribute("href", a.getAttribute("href").split("#")[0] + (r.slip || ""));
    },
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

      var out = {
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
      out.slip = slip(v, o, s, rg);   // round 116 J18
      // ---- BEGIN round-87: one short month, only when its days are typed
      var x = shortMonth(v, o, s, rg);
      if (x) {
        out.html = '<div lang="en-IN">' + shortHtml(x, s, R) + "</div>" + out.html;
        if (!x.ask) {
          var mn = P.MONTHS[x.m];
          out.n.lopNet = r2(x.net); out.n.lopGross = r2(x.gross); out.n.lopPf = r2(x.pf); out.n.lopPt = r2(x.pt); out.n.lopTds = r2(x.tds); out.n.lopTax = x.taxY;
          if (x.later != null) out.n.lopLater = r2(x.later);
          out.csv = out.csv.concat([["", "", ""], [mn + ": fixed pay", Math.round(x.gross), ""], [mn + ": your PF", -Math.round(x.pf), ""], [mn + ": professional tax", -Math.round(x.pt), ""],
            [mn + ": income tax (TDS)", -Math.round(x.tds), ""], [mn + ": in your bank account", Math.round(x.net), ""]]);
          out.next = '<span lang="en-IN">Is the cut fair? <a href="' + TB.base + 'overtime-and-per-day-salary-calculator/">Check it against the limit in the law</a>.</span>';
        }
      }
      // ---- END round-87
      return out;
    }
  });
})();

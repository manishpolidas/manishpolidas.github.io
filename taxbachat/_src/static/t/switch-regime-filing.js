/* Change tax regime when filing (tools/switch_regime_filing.py). Tax in both regimes through TB.tax.both; refund = TDS − tax.
   Section 202(4)(b) of the Income-tax Act, 2025: with no business income the old regime is chosen in the return, filed on time. */
(function () {
  var TB = window.TB, T = TB.T, L = TB.tax.L, D = T.data() || {};
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var REG = { "new": "new regime", old: "old regime" };
  var link = function (s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; };

  TB.tool({
    calc: function (v) {
      var sal = n0(v.sal), age = n0(v.age), emp = v.emp === "old" ? "old" : "new", notes = [], cut = [];
      if (!sal) return { empty: true, emptySub: "Enter your salary for the year." };
      if (v.biz === "yes") return {
        verdict: "With business income, <em>different rules</em> apply",
        sub: "Your choice carries on to later years, and you can come back to the new regime only once. This page is for people with no such income.",
        rows: [["Business, freelance or F&O income", "Yes"], ["The rule", "Section 202(4)(a): stricter than for salary alone"]],
        next: link("business-regime-switch-checker", "Use the business regime switch checker") + ".", n: { state: "biz" }
      };
      var cap = function (name, x, lim) { x = n0(x); if (x > lim) { cut.push(name + " to " + T.money(lim)); return lim; } return x; };
      var hra = Math.min(n0(v.hra), sal), c80 = cap("80C savings", v.c80, L.c80), nps = cap("your own NPS", v.nps, L.nps1b), hl = cap("home-loan interest", v.hl, L.home24b);
      var d80 = n0(v.d80), more = n0(v.more), enps = Math.min(n0(v.enps), sal), old = hra + c80 + nps + d80 + more;
      var b = TB.tax.both({ year: D.year, age: age, salary: sal, other: n0(v.oth), hp: hl ? -hl : 0, dedOld: old + enps, dedNew: enps });
      var tn = b["new"].total, to = b.old.total, save = Math.abs(tn - to), cheap = to < tn ? "old" : "new";
      var passed = TB.daysLeft(D.iso) < 0, late = v.when === "late" || passed;
      var use = late ? "new" : cheap, tax = use === "old" ? to : tn, given = !!(v._given ? v._given.tds : v.tds != null && v.tds !== ""), tds = n0(v.tds);
      var bal = Math.round(tds - tax), other = emp === "old" ? to : tn, sw = use !== emp && (save > 0 || late), state, verdict, sub;
      var back = !given ? "" : bal > 0 ? " Refund: about " + T.money(bal) + "." : bal < 0 ? " Tax still to pay: about " + T.money(-bal) + "." : " The tax cut already matches.";

      if (late && cheap === "old") {
        state = "lost";
        verdict = "Filing late means the <em>new regime</em>";
        sub = "The old regime would have cost " + T.money(save) + " less, but it needs a return filed by " + D.due + "." + back;
      } else if (!save) {
        state = "same";
        verdict = "Both regimes cost <em>the same</em>";
        sub = "There is nothing to gain by switching." + back;
      } else if (sw) {
        state = "switch";
        verdict = "Yes, switch: the " + REG[cheap] + " saves <em>" + T.money(save) + "</em>";
        sub = (cheap === "old" ? "Pick the old regime in a return filed by " + D.due + "." : "Pick the new regime in your return.") + back;
      } else {
        state = "stay";
        verdict = "Stay in the <em>" + REG[emp] + "</em>: it costs " + T.money(save) + " less";
        sub = "Your employer used the cheaper one, so there is nothing to change." + back;
      }

      var rows = [["Employer used", REG[emp]], ["Tax in the new regime", T.money(tn)], ["Tax in the old regime", T.money(to)], ["Your return will use", REG[use]]];
      if (given) rows.push(["Tax already cut", T.money(tds)], [bal >= 0 ? "Refund" : "Tax to pay before you file", T.money(Math.abs(bal))]);
      rows.push(["Last date to pick the old regime", D.due + (passed ? " (passed)" : "")]);

      var P = [];
      if (use === "old") {
        if (hra) P.push("Rent receipts, agreement, bank proof of rent and the landlord’s PAN; tickets for travel allowance.");
        if (c80) P.push("PF on your payslip, and receipts for PPF, insurance, school fees and the rest.");
        if (d80) P.push("Health insurance premium certificate.");
        if (hl) P.push("The bank’s home-loan interest certificate for the year.");
        if (nps) P.push("NPS statement showing your own payment.");
        if (more) P.push("Papers for each other deduction.");
      }
      if (cut.length) notes.push("Cut to the yearly limit: " + cut.join("; ") + ".");
      if (!old && !hl) notes.push("You entered no old-regime deductions. Add any you can prove, or the new regime will nearly always look cheaper.");
      if (d80 > 2 * L.d80Senior) notes.push("Health insurance looks high. The most anyone can claim is " + T.money(2 * L.d80Senior) + " in a year; check the figure.");
      if (given && Math.abs(tds - other) > 0.1 * Math.max(1, other) && Math.abs(tds - other) > 5000) notes.push("The tax cut is not close to what we get for your employer’s regime (" + T.money(other) + "). Check the salary and TDS, or the deductions your employer allowed.");
      if (given && bal < 0) notes.push("Pay before you file. Interest may be added if a large part of the year’s tax was unpaid.");
      if (passed) notes.push("The due date has passed. If you already filed on time, ask a tax professional whether a revised return can help.");
      var S = [];
      if (use === "old") S.push("File by " + D.due + ". Do not leave it to the last evening.", "Say no to the new regime in the first part of the return, then enter your deductions.");
      else S.push(late && cheap === "old" ? "File soon: a late fee and interest can grow." : "Keep the new regime in the return: it is the one already chosen.");
      if (given && bal < 0) S.push("Pay the " + T.money(-bal) + " first, then file.");
      S.push("Next April, tell your employer which regime you want.");
      return {
        verdict: verdict, sub: sub, rows: rows, notes: notes,
        cmp: ["new", "old"].map(function (r) { return { label: r === "new" ? "New regime" : "Old regime", value: b[r].total, win: save > 0 && cheap === r, rows: [["Taxed income", b[r].ti], ["Tax with cess", b[r].total]] }; }),
        work: [["New regime", "Taxed income " + T.money(b["new"].ti), tn], ["Old regime", "Taxed income " + T.money(b.old.ti), to], ["Difference", "The cheaper one saves", save]],
        next: "<p><b>What to do</b></p><ul class=\"sr-l\"><li>" + S.join("</li><li>") + "</li></ul>" + (P.length ? "<p><b>Papers to keep</b></p><ul class=\"sr-l\"><li>" + P.join("</li><li>") + "</li></ul>" : ""),
        csv: [["Item", "Value"]].concat(rows), n: { state: state, taxNew: tn, taxOld: to, save: save, bal: given ? bal : null, late: late ? 1 : 0, proofs: P.length }
      };
    }
  });
})();

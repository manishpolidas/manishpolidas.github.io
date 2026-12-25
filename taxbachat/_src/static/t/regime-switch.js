/* Business regime switch checker: the tax in both regimes through TB.tax.both, and what section 202(4)(a) of the
   Income-tax Act, 2025 still allows a person with business or professional income: leave the new regime (the option
   carries on to later years), come back to it only once, and after that never leave again while there is business
   income. The choice is made in the return filed by the due date (rule 136 of the Income-tax Rules, 2026). Due
   dates come from the page data (config.DEADLINES and the tax calendar). */
(function () {
  var T = TB.T;
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var REG = { "new": "new regime", old: "old regime" };

  // The least old-regime deductions (same home-loan interest) at which the old regime costs less; null if never.
  function breakEven(o, top) {
    var wins = function (d) { var x = TB.tax.both(Object.assign({}, o, { dedOld: d })); return x.old.total < x["new"].total; };
    if (!wins(top)) return null;
    var lo = 0, hi = top;
    if (wins(0)) return 0;
    while (hi - lo > 1) { var m = Math.floor((lo + hi) / 2); if (wins(m)) hi = m; else lo = m; }
    return hi;
  }

  TB.tool({
    calc: function (v) {
      var D = T.data() || {}, due = D.due || {}, year = D.year || "2026-27";
      var biz = n0(v.biz), sal = n0(v.sal), oth = n0(v.oth), ded = n0(v.ded), hl = n0(v.hl), age = +v.age || 0;
      if (!biz && !sal && !oth) return { empty: true, emptySub: "Enter your business or professional profit for " + year + " to start." };
      var o = { year: year, age: age, salary: sal, other: biz + oth, dedOld: ded, hp: hl ? -hl : 0 };
      var b = TB.tax.both(o), tn = b["new"].total, to = b.old.total, save = Math.abs(tn - to);
      var cheap = to < tn ? "old" : "new";
      var be = breakEven(o, biz + sal + oth), beR = be == null ? null : Math.ceil(be / 1000) * 1000;   // shown rounded up to ₹1,000
      var hist = v.hist || "never", isBiz = biz > 0;
      var d = !isBiz ? due.nobiz : (v.audit === "yes" ? due.audit : due.noaudit);
      var left = d && d.iso ? TB.daysLeft(d.iso) : 0, passed = left < 0;
      var hints = [], notes = [], rows = [];
      var verdict, sub, canOut, canBack, state;

      var cmp = ["new", "old"].map(function (rg) {
        var t = b[rg];
        return { label: REG[rg].replace(/^./, function (c) { return c.toUpperCase(); }), value: t.total, win: cheap === rg && save > 0,
          rows: [["Taxable income", t.ti], ["Tax with cess", t.total]] };
      });

      var dueText = d ? d.long + (d.usual ? " (the usual date for audit cases; confirm it when you file)" : "") : "the due date";
      var when = passed ? "The due date for " + year + " returns, " + dueText + ", has passed."
        : "In your " + year + " return, filed by " + dueText + ".";

      if (!isBiz) {
        state = "nobiz"; canOut = "Every year"; canBack = "Every year";
        verdict = save > 0 ? "The " + REG[cheap] + " costs <em>" + T.money(save) + "</em> less" : "Both regimes cost the same";
        sub = "With no business or professional income you choose a regime every year, so nothing here binds you. This checker is about business income.";
        hints.push("<b>No business income.</b> Pick the cheaper regime in your return each year (section 202(4)(b)). " +
          (passed ? "A late return is taxed in the new regime." : "File by " + dueText + " to keep the choice; a late return is taxed in the new regime."));
        if (hist === "back") notes.push("You came back to the new regime earlier: in a year with no business income you can still choose each year (section 202(4)(a)(iv)). If business income starts again, the old regime is closed again.");
      } else if (hist === "back") {
        state = "locked"; canOut = "No, while you have business income"; canBack = "Already used";
        verdict = "You stay in the <em>new regime</em>";
        sub = cheap === "old" && save > 0 ? "The old regime would cost " + T.money(save) + " less, but you have used your one chance to come back to the new regime, so it is closed to you while you have business income."
          : "You have used your one chance to come back, and the new regime is also the cheaper one at your figures.";
        hints.push("<b>The old regime is closed.</b> After coming back, a person with business income is “never” again eligible to leave, unless they stop having business or professional income (section 202(4)(a)(iv)).");
      } else if (hist === "out") {
        state = "out"; canOut = "Already out: it carries on"; canBack = "Yes, once";
        if (cheap === "old" || save === 0) {
          verdict = save > 0 ? "Staying in the old regime saves <em>" + T.money(save) + "</em>" : "Both regimes cost the same: <em>staying out</em> changes nothing";
          sub = "Your earlier opt-out carries on to " + year + " by itself (section 202(4)(a)(ii)). Nothing to file beyond your return.";
        } else {
          verdict = "Coming back to the new regime saves <em>" + T.money(save) + "</em>";
          sub = "You can come back once. After that, the old regime is closed to you for as long as you have business income.";
          hints.push("<b>This uses your one chance.</b> Coming back is allowed “only once” (section 202(4)(a)(iii)). " +
            (be != null ? "The old regime would win again if your old-regime deductions rose to about " + T.money(beR) + ", but you could not go back to it." : "At your income the old regime does not win at any level of deductions."));
          if (passed) hints.push("<b>The due date has passed.</b> Rule 136 of the Income-tax Rules, 2026 has the option withdrawn in the return under section 263(1); as we read it, a late return can’t carry it, so your old-regime option carries on for " + year + ".");
        }
      } else {
        state = hist === "unsure" ? "unsure" : "never"; canOut = "Yes"; canBack = "Yes, once, after you leave";
        if (cheap === "new" || save === 0) {
          verdict = save > 0 ? "Stay in the new regime: it costs <em>" + T.money(save) + "</em> less" : "Both regimes cost the same: <em>stay in the new regime</em>";
          sub = "The new regime applies by itself, with nothing to file. Opting out stays open to you in later years.";
        } else {
          verdict = "The old regime saves <em>" + T.money(save) + "</em>, and you can still opt out";
          sub = "If you opt out, the old regime applies to " + year + " and every later year until you come back, and you can come back only once.";
          hints.push("<b>Think beyond this year.</b> The option, once exercised, “shall apply to subsequent tax years” (section 202(4)(a)(ii)). " +
            (be != null ? "The old regime wins only while your old-regime deductions stay at about " + T.money(beR) + " or more. " : "") +
            "If they fall later (a home loan paid off, say), coming back uses your one chance, and the old regime is then closed while you have business income.");
          if (passed) hints.push("<b>Too late for " + year + ".</b> The option has to be exercised on or before the due date (section 202(4)(a)(i)), so a late return is taxed in the new regime.");
        }
        if (hist === "unsure") hints.push("<b>Not sure what you chose before?</b> Look at your past returns, and the forms you filed on the e-filing portal: an opt-out under the 1961 Act was a Form 10-IEA. An opt-out still in force carries on under the 2025 Act (section 536(2)(f)). This result assumes you never opted out.");
      }

      if (isBiz && state !== "locked") {
        var act = state === "out" ? (cheap === "new" && save > 0 ? "come back" : "stay out") : (cheap === "old" && save > 0 ? "opt out" : "stay in");
        if (act === "opt out" || act === "come back")
          rows.push(["How", "Choose it in the regime question of your return (ITR-3, or ITR-4 on a presumptive scheme). Rule 136 of the Income-tax Rules, 2026: no separate form; Form 10-IEA was the 1961 Act’s form."]);
      }
      rows.unshift(["Leave the new regime this year?", canOut], ["Come back to the new regime later?", canBack]);
      rows.push([state === "locked" ? "Return due" : "Deadline to choose", when]);
      if (be != null && isBiz) rows.push(["Old regime wins at deductions of", "About " + T.money(beR) + " or more"]);
      else if (isBiz) rows.push(["Old regime wins at deductions of", "Never, at this income"]);

      notes.push("Section 202(4)(a) of the Income-tax Act, 2025 (Gazette page 228); the Finance Act, 2026 did not change it. A chartered accountant can check a choice that is hard to undo.");
      if (v.audit === "yes" && d && d.usual) notes.push("The audit-case date is the usual one in our tax calendar, not yet confirmed for " + year + ".");

      var work = [["New regime", "Taxable income " + T.money(b["new"].ti) + ", slab tax, rebate and cess", tn],
                  ["Old regime", "Taxable income " + T.money(b.old.ti) + " after deductions and home-loan interest", to],
                  ["Difference", "The cheaper regime saves", save]];

      return {
        verdict: verdict, sub: sub, cmp: cmp, rows: rows, hint: hints.join("<br><br>") || undefined, work: work, notes: notes,
        n: { taxNew: tn, taxOld: to, save: save, best: cheap === "old" ? 1 : 0, breakEven: be == null ? -1 : be,
             canOut: state === "locked" ? 0 : 1, locked: state === "locked" ? 1 : 0, biz: isBiz ? 1 : 0, passed: passed ? 1 : 0 },
        csv: [["Item", "Amount"], ["New regime tax", tn], ["Old regime tax", to], ["Saving", save],
              ["Leave the new regime this year?", canOut], ["Come back later?", canBack], ["Deadline to choose", when]]
      };
    }
  });
})();

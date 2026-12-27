/* Tax after a death: the final return. Income up to the date of death goes in the person's final return, filed by the
   legal heir (Income-tax Act, 2025, section 302); salary due before the death goes there too (section 15(1)(a)).
   Interest and rent after the death belong to the estate, taxed in the executor's hands (section 312), or, with no
   executor, usually to the heirs on their shares (hedged on the page). Family pension is the receiver's own income
   (section 93(1)(d)). Tax on the final return through TB.tax.both; rent after municipal tax less 30% (section 22(1)(a)).
   Due dates come from the page data (tools/tax_after_death.py reads tools/tax_calendar.py). */
(function () {
  var T = TB.T, M = T.money, R = Math.round;
  var FROM = "2026-04-01", TO = "2027-03-31", HP_STD = 0.3;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };

  TB.tool({
    calc: function (v) {
      var D = T.data() || {};
      if (!v.dod) return { empty: true, emptySub: "Enter the date of death to start." };
      if (!valid(v.dod)) return { empty: true, emptySub: "Check the date of death." };
      if (v.dod < FROM || v.dod > TO)
        return { empty: true, emptySub: "This page is for a death between 1 April 2026 and 31 March 2027, tax year 2026-27. For an earlier year, see the guide to a belated return." };
      var before = v.sb + v.pb + v.ib + v.rb, after = v.ia + v.ra, fp = v.pa;
      if (!before && !after && !fp) return { empty: true, emptySub: "Enter the income up to the date of death, and after it if there was any." };
      if (v.db && !before) return { empty: true, emptySub: "Deductions need some income up to the date of death." };

      var day = fmt(v.dod), exe = v.exe || "ns";
      var hp = R(v.rb * (1 - HP_STD));
      var o = { salary: v.sb + v.pb, hp: hp, other: v.ib, age: v.age || 0, dedOld: v.db };
      var b = TB.tax.both(o), tN = b["new"].total, tO = b.old.total;
      var tax = tN, best = "new";
      if (tO < tN) { tax = tO; best = "old"; }
      var bal = tax - v.tb, pay = Math.max(0, bal), refund = Math.max(0, -bal);

      var where = exe === "yes" ? "The estate’s return, filed by the executor"
        : exe === "no" ? "Each heir’s own return, on their share (usual reading)"
        : "The estate’s return if there is an executor; otherwise each heir’s, on their share";
      var rows = [
        { cls: "hi", cells: ["Salary up to " + day, v.sb, "Final return"] },
        { cls: "hi", cells: ["Own pension up to " + day, v.pb, "Final return"] },
        { cls: "hi", cells: ["Interest up to " + day, v.ib, "Final return"] },
        { cls: "hi", cells: ["Rent up to " + day, v.rb, "Final return"] },
        { cells: ["Interest after " + day, v.ia, where] },
        { cells: ["Rent after " + day, v.ra, where] },
        { cells: ["Family pension", v.pa, "The return of the family member who gets it"] }
      ].filter(function (r) { return r.cells[1]; });

      var verdict = before
        ? (pay ? "Tax still to pay on the final return: <em>" + M(pay) + "</em>"
          : refund ? "Refund due on the final return: <em>" + M(refund) + "</em>"
          : "Tax on the final return: <em>" + M(tax) + "</em>, all covered by TDS")
        : "No income for the final return: <em>" + M(0) + "</em>";
      var sub = before
        ? "Tax " + M(tax) + " (" + (best === "new" ? "new regime" : "old regime, if the heir chooses it in the return") + "), less TDS of " + M(v.tb) + "."
        : "The income you entered all belongs to the estate, the heirs or the family pension.";

      var cmp = before ? [
        { label: "New regime (the default)", value: tN, rows: [["Taxable income", b["new"].ti]], win: best === "new" },
        { label: "Old regime", value: tO, rows: [["Taxable income", b.old.ti]], win: best === "old" }
      ] : null;

      var work = [];
      if (before) {
        if (v.sb + v.pb) work.push(["Salary and own pension", "Up to " + day, v.sb + v.pb]);
        if (v.rb) work.push(["Rent less 30%", M(v.rb) + " less " + M(v.rb - hp) + " (section 22(1)(a))", hp]);
        if (v.ib) work.push(["Interest", "Up to " + day, v.ib]);
        (b[best].lines || []).forEach(function (l) { work.push([l[0], best === "new" ? "New regime" : "Old regime", l[1]]); });
        work.push(["Tax on the final return", "The lower of the two regimes", tax]);
        if (v.tb) work.push(["Less TDS before the death", "From Form 26AS or the AIS", -v.tb]);
        work.push([pay ? "Still to pay" : "Refund", "", pay || refund]);
      }

      var ck = '<h3>Your steps, one at a time</h3><ol class="hd-ck">'
        + "<li>Register as the legal heir on the e-filing portal: Authorised Partners, Register as representative assessee, Deceased (legal heir). Keep the PAN card, death certificate and proof of being the legal heir ready.</li>"
        + "<li>Collect the person’s Form 26AS and AIS, and Form 16 (Form 130 from tax year 2026-27) from the employer if there was a salary.</li>"
        + (pay ? "<li>Pay the " + M(pay) + " from the estate’s money before filing.</li>" : "")
        + "<li>File the final return for tax year 2026-27 by " + TB.esc(D.dueText || "") + ", and e-verify it within 30 days.</li>"
        + (after ? "<li>For the interest and rent after " + day + ": " + (exe === "yes" ? "the executor registers the estate (Estate of Deceased on the portal) and files its return."
          : "each heir reports their share in their own return, unless an executor manages the estate.") + "</li>" : "")
        + (fp ? "<li>The family pension goes in the return of the person who gets it.</li>" : "")
        + "</ol>";

      var notes = [
        "Section 302(4) limits what the legal heir owes to what the estate can pay. The heir becomes personally liable only if they sell, give away or pledge the estate’s assets while the tax is unpaid, and then only up to their value.",
        "The old regime is open to the heir only if they choose it in the return by " + TB.esc(D.dueText || "the due date") + "; otherwise the new regime applies."
      ];
      if (v.ta) notes.push("TDS of " + M(v.ta) + " on income after the death is not set against the final return here. It may show against the person’s PAN: ask the bank or tenant to report it under the PAN of whoever is taxed on the income (rule 203(2)), or ask a chartered accountant how to claim it.");
      if (v.rb || v.ra) notes.push("Rent is taken as received after municipal tax, with no home-loan interest.");

      var next = "<p>" + link("family-pension-tax-calculator", "Tax on the family pension") + " · " + link("which-itr-form", "Which ITR form?")
        + " · " + link("family-return-tracker", "Track the returns") + "</p>";

      return {
        verdict: verdict, sub: sub, cmp: cmp,
        table: { head: ["Income", "Amount", "Goes in"], rows: rows },
        html: ck,
        work: work.length ? work : null,
        notes: notes,
        next: next,
        n: { tax: tax, taxNew: tN, taxOld: tO, pay: pay, refund: refund, finalIncome: before, estate: after, familyPension: fp, hp: hp,
             best: best === "new" ? 0 : 1 },
        csv: [["Income", "Amount", "Goes in"]].concat(rows.map(function (r) { return r.cells; }))
          .concat([["Tax on the final return", tax, best === "new" ? "New regime" : "Old regime"], ["TDS before the death", v.tb, ""],
                   [pay ? "Still to pay" : "Refund", pay || refund, ""]])
      };
    }
  });
})();

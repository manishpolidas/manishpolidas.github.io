/* Can you give Form 121 (old Form 15G or 15H), under section 393(6) of the Income-tax Act, 2025 and Rule 211 of the
   Income-tax Rules, 2026? Nil estimated tax is the test; the payer's own TDS limit shows whether you need it at all. */
(function () {
  var T = TB.T;
  // TDS limits a year, per payer: [limit under 60, limit 60 or over, what it is]
  var KINDS = {
    bank: [50000, 100000, "interest from a bank or post office"],
    epf: [50000, 50000, "an EPF withdrawal", true], // TDS at ₹50,000 or more (section 392(7)), not only above it
    oint: [10000, 10000, "interest from a company or other payer"],
    div: [10000, 10000, "dividend or mutual fund income"],
    rent: [600000, 600000, "rent paid by a business"],
    ins: [20000, 20000, "insurance commission"],
    other: [0, 0, "this payment"]
  };

  TB.tool({
    calc: function (v) {
      if (!v.inc && !v.pamt) return { empty: true, emptySub: "Enter your estimated taxable income for the year." };
      var senior = v.age === "s60" || v.age === "s80", k = KINDS[v.kind] || KINDS.other;
      var limit = senior ? k[1] : k[0];
      var reasons = [], cautions = [];
      var ok = true;
      if (v.res === "nr") { ok = false; reasons.push("Non-residents can’t give Form 121. The payer deducts tax at the rate for non-residents."); }
      if (v.who === "oth") { ok = false; reasons.push("Only individuals and HUFs can give it. Companies and firms can’t."); }
      var regime = v.regime === "old" ? "old" : "new";
      var cg = Math.min(v.cg || 0, v.inc || 0);
      var t = TB.tax.compute({ regime: regime, age: v.age === "s80" ? 80 : senior ? 65 : 30, resident: v.res !== "nr", other: Math.max(0, (v.inc || 0) - cg), std: 0, ltcg112: cg });
      var nil = t.total === 0;
      if (ok && !nil) { ok = false; reasons.push("Your estimated tax is " + T.money(t.total) + ", not nil. Form 121 is only for people whose tax for the year will be nil."); }
      if (ok && cg > 0) cautions.push("Part of your income is taxed at special rates, and the rebate doesn’t cover that. Check your tax with a chartered accountant before you sign.");
      var exempt = TB.tax.slabsFor(regime, v.age === "s80" ? 80 : senior ? 60 : 0, true, t.year)[0].to;
      if (ok && !senior && v.pamt > exempt) cautions.push("The old Form 15G also required income covered by the form to be within the basic exemption limit (" + T.money(exempt) + " here). Check the current form before you sign.");
      var needs = !!v.pamt && (k[3] ? v.pamt >= limit : v.pamt > limit);
      if (ok && v.pamt && !needs && limit) {
        cautions.push("This payer deducts no TDS below " + T.money(limit) + " a year, so you may not need the form for this payer at all.");
        // Hedged as on the TDS rate finder (VERIFY rows 38 and 41).
        if (v.kind === "rent") cautions.push("The official limit is worded as ₹50,000 for a month or part of a month: a month above ₹50,000 may need TDS even if the year is below " + T.money(limit) + ". This is not confirmed, so check with the payer.");
        if (v.kind === "div") cautions.push("For dividends from a company, the " + T.money(limit) + " limit is not yet confirmed from an official text (one summary says there is no limit), so check with the company.");
      }
      var verdict = ok ? "Yes, you can give Form 121" : "No, you can’t give Form 121";
      var work = [["Estimated taxable income", "", v.inc || 0], ["Tax on it, " + (regime === "new" ? "new" : "old") + " regime, after rebate", "Rebate makes tax nil in the new regime up to " + T.lakh(TB.tax.rebateFor(t.year).upto), t.total],
        ["Test: is the tax nil?", "", nil ? "Yes" : "No"]];
      if (v.pamt) work.push(["TDS limit for " + k[2], senior ? "Senior citizen limit" : "Limit under 60", limit]);
      var html = "";
      if (reasons.length) html += "<p class=\"tds-no\">" + reasons.join(" ") + "</p>";
      var next = ok ? ["Fill Form 121 with your PAN, the estimated income and the payer’s details.", "Give it to each bank or payer before the income is paid or credited. Ask for the acknowledgement.",
        "Do it again every tax year. If your income rises so that tax is due, tell the payer and pay the tax in your return."] :
        ["Let TDS be cut, and claim it in your return: see the TDS rate finder.", "If your tax will be lower than the TDS, you can also apply for a lower deduction certificate (Form 128)."];
      html += "<ol>" + next.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>";
      return {
        verdict: verdict,
        sub: ok ? "Your estimated tax for the year is nil. Form 121 replaces the old Form 15G (under 60) and Form 15H (60 and over)." : "See why below.",
        html: html,
        hint: cautions.length ? cautions.join(" ") : "",
        work: work,
        notes: ["A false declaration can lead to penalty and prosecution. Interest and income are still taxable and must be reported in your return."],
        n: { ok: ok ? 1 : 0, tax: t.total, limit: limit, needs: needs ? 1 : 0 }
      };
    }
  });
})();

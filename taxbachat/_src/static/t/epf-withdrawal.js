/* EPF withdrawal tax: tax-free after five years or a forced exit; else taxable parts, TDS (rate, limit, no-PAN rate from
   the TDS rate finder's row) and a rough extra tax via TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var D = T.data() || {}, RATE = D.rate || 0.10, THR = D.thr || 50000, NP = D.np || 0.20;
  var pc = function (x) { return Math.round(x * 100) + "%"; };

  TB.tool({
    calc: function (v) {
      var ee = Math.max(0, v.ee || 0), er = Math.max(0, v.er || 0);
      var inte = Math.max(0, v.inte || 0), intr = Math.max(0, v.intr || 0), split = inte + intr > 0;
      var intt = split ? inte + intr : Math.max(0, v.int || 0);
      if (!split && intt > 0) {
        var sh = ee + er > 0 ? ee / (ee + er) : 1;
        inte = Math.round(intt * sh); intr = intt - inte;
      }
      var total = ee + er + intt, yrs = Math.max(0, v.yrs || 0);
      if (total <= 0) return { empty: true, emptySub: "Enter what you are withdrawing to see the result.", n: { total: 0, tds: 0, extraTax: 0, taxable: 0 } };
      var five = yrs >= 5, forced = v.why === "forced", free = five || forced;
      var pan = v.pan !== "n", f15 = v.f15 === "y", regime = v.regime === "old" ? "old" : "new";

      var salPart = 0, eePart = 0, othPart = 0;
      if (!free) { salPart = er + intr; eePart = Math.min(Math.max(0, v.c80 || 0), ee); othPart = inte; }
      var taxable = salPart + eePart + othPart;

      var sal = Math.max(0, v.sal || 0), oth = Math.max(0, v.oth || 0), yr = TB.year();
      var base = TB.tax.compute({ regime: regime, year: yr, salary: sal, other: oth }).total;
      var withW = TB.tax.compute({ regime: regime, year: yr, salary: sal + salPart + eePart, other: oth + othPart }).total;
      var extra = Math.max(0, Math.round(withW - base)), nilTax = withW <= 0;

      var tds = 0, rate = 0, why = "", avoid = 0, notes = [];
      if (free) { why = five ? "Five years of continuous service: no TDS" : "Exit beyond your control: no TDS"; avoid = 1; }
      else if (total <= THR) { why = "Payout is " + M(THR) + " or less: no TDS" + (total === THR ? " (at exactly " + M(THR) + " this is not certain: the older rule cut TDS from " + M(THR) + ", so check with your employer or EPFO)" : ""); avoid = 1; }
      else if (f15 && pan) {
        why = "Form 121 given: no TDS"; avoid = 1;
        if (!nilTax) notes.push("<b>Careful:</b> on these figures your tax for the year is not nil, so Form 121 should not be given. A false declaration can be penalised.");
      } else {
        rate = pan ? RATE : NP; tds = Math.round(total * rate);
        why = pc(rate) + " of the whole payout" + (pan ? "" : " (no PAN on record)");
        if (f15 && !pan) notes.push("Form 121 is usually not accepted without a PAN, so TDS is shown at the higher rate.");
      }

      var verdict, sub;
      if (free) {
        verdict = "Tax-free: <em>" + M(0) + "</em> tax";
        sub = (five ? "Five years or more of continuous service" : "The job ended for a reason beyond your control") + ", so the whole " + M(total) + " is tax-free and no TDS is cut.";
      } else {
        verdict = "TDS: <em>" + M(tds) + "</em>";
        sub = "Less than five years of service, so part of the withdrawal is taxable (about " + M(taxable) + "). Extra tax for the year: about <b>" + M(extra) + "</b>.";
      }

      if (!free) {
        if (tds > 0) {
          var ways = ["the payout were " + M(THR) + " or less"];
          if (nilTax) ways.push("you gave Form 121 (your tax for the year looks nil)");
          ways.push("you waited until your service, with transferred accounts, reached five years (moving the PF to a new employer is a transfer, not a withdrawal)");
          notes.push("No TDS would be cut if " + ways.join(", or ") + ".");
          notes.push("Claim the TDS of " + M(tds) + " in your return: it counts against your tax, and any excess comes back as a refund. It shows in your AIS and Form 26AS.");
        }
        notes.push("The split of the taxable part (employer's share and its interest as salary; your own share only up to the 80C you claimed; interest on your own share as other income) is as usually applied. Check with a CA.");
        notes.push("Strictly, tax before five years may be worked out for each earlier year as if the fund had never been recognised. This is a rough estimate for the year of withdrawal only.");
      } else notes.push("Even when it is tax-free, show the withdrawal as exempt income in your return if the form asks for it.");
      if (!pan) notes.push("Link your PAN to your UAN before you claim, or TDS is cut at " + pc(NP) + " instead of " + pc(RATE) + ".");
      notes.push("See the " + a("form-15g-15h-checker", "Form 121 checker") + ", the " + a("tds-rate-finder", "TDS rate finder") + ", the " + a("full-and-final-settlement-calculator", "full and final settlement calculator") + " and the " + a("epf-calculator", "EPF calculator") + ".");

      var tbl = { head: ["Part", "Amount", "Taxable"],
        rows: [["Your own contributions", ee, eePart], ["Employer's contributions", er, free ? 0 : er],
          ["Interest on your contributions", inte, othPart], ["Interest on employer's contributions", intr, free ? 0 : intr]]
          .map(function (r) { return { cls: r[2] ? "hi" : "", cells: r }; }),
        foot: ["Total", total, taxable] };

      return {
        verdict: verdict, sub: sub, table: tbl,
        rows: [["Withdrawal", total], ["Taxable part", taxable], ["TDS that would be cut", tds], ["Extra tax for the year (estimate)", extra]],
        work: [["Service", five ? "Five years or more (with transferred accounts)" : "Under five years", yrs],
          ["Taxable as salary", free ? "None: tax-free" : "Employer's share and its interest (as usually applied)", salPart + eePart],
          ["Taxable as other income", free ? "None: tax-free" : "Interest on your own share (as usually applied)", othPart],
          ["TDS", why, tds],
          ["Extra tax", "Tax with the taxable part less tax without it, " + (regime === "old" ? "old" : "new") + " regime", extra]],
        notes: notes,
        hint: "Information, not advice. The EPFO's settlement and your Form 26AS decide the real figures.",
        n: { total: total, taxable: taxable, salPart: salPart, eePart: eePart, othPart: othPart, tds: tds, rate: rate,
          extraTax: extra, taxFree: free ? 1 : 0, avoid: avoid },
        text: "EPF withdrawal " + M(total) + ": " + (free ? "tax-free, no TDS." : "taxable part " + M(taxable) + ", TDS " + M(tds) + ", extra tax about " + M(extra) + "."),
        csv: [["Part", "Amount", "Taxable"], ["Your own contributions", ee, eePart], ["Employer's contributions", er, free ? 0 : er],
          ["Interest on your contributions", inte, othPart], ["Interest on employer's contributions", intr, free ? 0 : intr],
          ["Total", total, taxable], [], ["TDS", tds], ["Extra tax (estimate)", extra]]
      };
    }
  });
})();

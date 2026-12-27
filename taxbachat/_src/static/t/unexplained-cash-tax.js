/* Tax on unexplained money (sections 102 to 106, taxed under section 195 of the Income-tax Act, 2025): 30% plus a 25%
   surcharge and cess, and the 200% misreporting penalty (or the 120% route under section 440) when it was not reported.
   Rates are in tools/unexplained_cash.py (RULE, with their citations); cess is TB.tax.L.cess. */
(function () {
  var T = TB.T, M = T.money;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var SEC = { dep: "102 or 103", inv: "103", asset: "104", spend: "105", credit: "102" };
  var NAME = { dep: "Cash or a deposit", inv: "An investment", asset: "An asset", spend: "Spending", credit: "A credit in the books" };
  var r0 = function (x) { return Math.round(x); };
  var pc = function (x) { return Math.round(x * 100) + "%"; };

  TB.tool({
    calc: function (v) {
      var R = T.data().rule, CESS = TB.tax.L.cess;
      var amt = Math.max(0, v.amt || 0), kind = SEC[v.kind] ? v.kind : "dep", rep = v.rep === "yes";
      if (!amt) return { empty: true, emptySub: "Enter the amount to see the tax.", n: { tax: 0, sur: 0, cess: 0, total: 0, penalty: 0, imm: 0, worst: 0 } };

      var base = r0(amt * R.rate), sur = r0(amt * R.rate * R.sur), cess = r0(amt * R.rate * (1 + R.sur) * CESS);
      var total = r0(amt * R.rate * (1 + R.sur) * (1 + CESS));
      var pen = rep ? 0 : r0(total * R.pen), imm = rep ? 0 : r0(total * R.imm);
      var worst = total + pen;

      var verdict = "Tax on this amount: <em>" + M(total) + "</em>";
      var sub = rep
        ? "About " + pc(total / amt) + " of " + M(amt) + ". You reported it, so the misreporting penalty for income added by the officer does not apply to it."
        : "If the officer adds it, a penalty of up to <b>" + M(pen) + "</b> can follow, so up to " + M(worst) + " in all before interest.";

      var rows = [["Amount treated as income", amt], ["Tax at " + pc(R.rate) + " (section 195)", base], ["Surcharge at " + pc(R.sur) + " of the tax", sur],
        ["Cess at " + pc(CESS), cess], ["Total tax", total]];
      if (!rep) rows.push(["Penalty for misreporting, " + pc(R.pen) + " of the tax", pen], ["Tax and penalty", worst],
        ["Or, under section 440: additional tax of " + pc(R.imm) + " instead of the penalty", imm]);

      var work = [["Income", "Section " + SEC[kind] + " of the Income-tax Act, 2025; charged under section 195 (section 107)", amt],
        ["Tax", pc(R.rate) + " flat, no deduction, set-off or basic exemption (section 195(2))", base],
        ["Surcharge", pc(R.sur) + " of the tax, whatever the income (Finance Act, 2026, section 3(4)(b), Sl. No. 8)", sur],
        ["Cess", pc(CESS) + " of tax and surcharge", cess],
        ["Total tax", "Tax + surcharge + cess", total]];
      if (!rep) {
        work.push(["Penalty", pc(R.pen) + " of the tax on the income (section 439(10); misreporting under section 439(11)(g))", pen]);
        work.push(["Section 440 route", pc(R.imm) + " of the tax as additional income-tax, in place of the penalty, if the conditions are met", imm]);
      }

      var notes = ["<span lang=\"en-IN\"><b>Is the money from 2025-26 or an earlier year?</b> These figures are not for it. Those years stay under the 1961 Act (section 536(2)), where section 115BBE taxed it at 60%, not 30%, before surcharge and cess, and the penalty rules differ too.</span>"];
      if (rep) notes.push("Income you reported yourself is under section 195(1)(a). Section 443, which had a 10% penalty on this income, was removed by the Finance Act, 2026. Interest for paying tax late can still apply.");
      else {
        notes.push("Since the Finance Act, 2026, income under section 195(1)(b) (not in your return, added in an assessment) is a case of misreporting: section 439(11)(g). The penalty is 200% of the tax payable on it.");
        notes.push("Section 440 (as substituted by the Finance Act, 2026): the penalty can be waived, with immunity from prosecution, if the tax and interest are paid by the date in the demand notice, additional income-tax of 120% of the tax is paid instead of the penalty, and no appeal is filed.");
        notes.push("Income on which extra tax is paid in an updated return filed after a notice under section 280 is not the basis of a penalty (section 439(13A)). See the " + a("updated-return-calculator", "updated return calculator") + ".");
      }
      notes.push("The penalty here is worked out on the tax including surcharge and cess; the exact base is set by section 439(12) and the order. Interest is not worked out.");
      notes.push("If the source can be shown (savings, a loan, a sale, a gift), these sections do not apply and the money is taxed, if at all, under the normal rules. Keep the records.");
      notes.push("This depends on the facts. A chartered accountant or tax lawyer can check your records and the notice before you reply: see the " + a("notice-explainer", "notice explainer") + ".");

      return {
        verdict: verdict, sub: sub, rows: rows, work: work, notes: notes,
        hint: "Information, not advice. The figures assume the whole amount is treated as unexplained; an explained part is not taxed this way.",
        n: { amt: amt, tax: base, sur: sur, cess: cess, total: total, penalty: pen, imm: imm, worst: worst },
        text: NAME[kind] + " of " + M(amt) + " treated as unexplained income: tax with surcharge and cess " + M(total) + (rep ? "." : "; penalty up to " + M(pen) + "."),
        csv: [["Item", "Amount"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();

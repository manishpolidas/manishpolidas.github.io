/* Tax on lottery, game show, horse race and online game winnings: flat 30% plus 4% cess, TDS per win, balance to pay. */
(function () {
  var T = TB.T, M = T.money;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var NAME = { lot: "Lottery", show: "Game show, quiz or card game", horse: "Horse race", online: "Online game" };
  var RATE = 0.30, CESS = 0.04, LIMIT = 10000;
  var r0 = function (x) { return Math.round(x); };

  TB.tool({
    calc: function (v) {
      var ty = NAME[v.ty] ? v.ty : "lot", online = ty === "online";
      var rows = [], total = 0, tdsExp = 0, net = 0;
      if (online) {
        net = Math.max(0, (v.wd || 0) + (v.cl || 0) - (v.dep || 0) - (v.op || 0));
        total = net; tdsExp = r0(net * RATE);
        if (net > 0) rows.push({ label: "Net winnings for the year", amt: net, tds: tdsExp });
      } else {
        T.list(v, "w").forEach(function (r, k) {
          var amt = r.am || 0;
          if (amt <= 0) return;
          var tds = amt > LIMIT ? r0(amt * RATE) : 0;
          rows.push({ label: "Win " + (rows.length + 1), amt: amt, tds: tds });
          total += amt; tdsExp += tds;
        });
      }
      var paid = v.tds || 0;
      if (total <= 0) {
        var sub = online && ((v.wd || 0) || (v.dep || 0) || (v.cl || 0) || (v.op || 0))
          ? "On these figures the net winnings are nil, so there is no tax on winnings. Check the formula in the rules." : "Add what you won to see the tax.";
        return { empty: true, emptySub: sub, n: { total: 0, tax: 0, tds: 0, balance: 0 } };
      }
      var base = r0(total * RATE), cess = r0(total * RATE * CESS), tax = r0(total * RATE * (1 + CESS));
      var bal = tax - paid;

      var verdict = "Tax on winnings: <em>" + M(tax) + "</em>";
      var subl = bal > 0 ? "After the TDS of " + M(paid) + ", about <b>" + M(bal) + "</b> is still to pay. Advance tax may be due: see the " + a("advance-tax-calculator", "advance tax calculator") + "."
        : bal < 0 ? "TDS deducted is " + M(-bal) + " more than the tax, so that much can be claimed back in your return."
        : "The TDS deducted covers the tax.";

      var tbl = { head: ["Winning", "Amount", "TDS expected"],
        rows: rows.map(function (r) { return { cls: r.tds ? "hi" : "", cells: [r.label, r.amt, r.tds ? r.tds : "None"] }; }),
        foot: ["Total", total, tdsExp] };
      var notes = [];
      if (!online) notes.push("TDS is expected only on a single win above " + M(LIMIT) + ". A win of " + M(LIMIT) + " or less has none, but it is still taxable.");
      else notes.push("For online games TDS has no limit and is on the net winnings, at withdrawal or at the end of the year. The exact formula is in the rules.");
      if (online) notes.push("Most real-money online games are no longer allowed in India under the Promotion and Regulation of Online Gaming Act, 2025. This option is for winnings already received or from allowed platforms: check the current rules.");
      if (v.kind) notes.push("For a prize in kind, count its value as the amount won. The giver has to collect the TDS before handing it over.");
      notes.push("Surcharge may apply on very large wins and is not worked out here. No deduction, basic exemption, rebate or set-off of losses reduces this tax.");
      notes.push("Show the winnings in your return even when TDS was cut, and match them with your AIS: " + a("ais-matcher", "AIS matcher") + ". See also the " + a("tds-rate-finder", "TDS rate finder") + " and the " + a("crypto-tax-calculator", "crypto tax calculator") + ".");

      return {
        verdict: verdict, sub: subl, table: tbl,
        rows: [["Taxable winnings", total], ["Tax at 30%", base], ["Cess at 4%", cess], ["Total tax", tax],
          ["TDS deducted", paid], [bal >= 0 ? "Still to pay" : "Refund from TDS", Math.abs(bal)]],
        work: [["Winnings", online ? "Withdrawals + closing balance - deposits - opening balance, not below 0" : "All wins added", total],
          ["Tax at 30%", "Flat rate, no basic exemption, deduction or set-off of losses", base],
          ["Cess", "4% of the tax", cess],
          ["Total tax", "Tax plus cess (surcharge not worked out)", tax],
          ["TDS expected", online ? "30% of the net winnings" : "30% on each single win above " + M(LIMIT), tdsExp],
          ["TDS deducted", "As you entered", paid],
          [bal >= 0 ? "Still to pay" : "Refund", "Tax less TDS deducted", Math.abs(bal)]],
        notes: notes,
        hint: "Information, not advice. Check each figure against the payer's TDS certificate and your AIS.",
        n: { total: total, base: base, cess: cess, tax: tax, tdsExpected: tdsExp, tds: paid, balance: bal, wins: rows.length },
        text: NAME[ty] + " winnings " + M(total) + "; tax with cess " + M(tax) + "; TDS deducted " + M(paid) + "; " + (bal >= 0 ? "to pay " : "refund ") + M(Math.abs(bal)) + ".",
        csv: [["Winning", "Amount", "TDS expected"]].concat(rows.map(function (r) { return [r.label, r.amt, r.tds]; }))
          .concat([["Total", total, tdsExp], [], ["Tax at 30%", base], ["Cess at 4%", cess], ["Total tax", tax], ["TDS deducted", paid],
            [bal >= 0 ? "To pay" : "Refund", Math.abs(bal)]])
      };
    }
  });
})();

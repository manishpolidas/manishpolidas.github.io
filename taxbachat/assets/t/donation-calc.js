/* Donations deduction: section 133 (old 80G), 135 (old 80GGA) and 137 (old 80GGC) of the Income-tax Act, 2025.
   133(1)(a): 100%; 133(1)(b): 50%. 133(2): the sums in (1)(a)(xxiii)-(xxiv) and (1)(b)(ii)-(vi) count only up to 10% of
   adjusted gross total income (133(7)(a): GTI less exempt income and the other Chapter VIII deductions). 133(4): money only.
   133(5) and 135(2)(b): nothing for a cash donation over 2,000. 135(2)(a): nothing with business income. 137: nothing in
   cash. 122(2): all deductions together no more than GTI. 202(2)(a)(xii): none of it in the new regime. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, CASH = 2000;
  // rate: share deducted; lim: under the 10% limit; sec: section of the 2025 Act (old number)
  var TYPES = {
    full: { label: "100% fund", rate: 1, lim: false, sec: "133(1)(a) (80G)" },
    fullfp: { label: "Family planning", rate: 1, lim: true, sec: "133(1)(a)(xxiii) (80G)" },
    drought: { label: "PM’s Drought Relief Fund", rate: 0.5, lim: false, sec: "133(1)(b)(i) (80G)" },
    half: { label: "Registered charity", rate: 0.5, lim: true, sec: "133(1)(b)(ii) (80G)" },
    halfgov: { label: "Government, local body or notified place", rate: 0.5, lim: true, sec: "133(1)(b) (80G)" },
    research: { label: "Research body", rate: 1, lim: false, sec: "135 (80GGA)" },
    party: { label: "Political party or electoral trust", rate: 1, lim: false, sec: "137 (80GGC)" }
  };
  var MODES = { bank: "Bank or UPI", cash: "Cash", kind: "In kind" };

  TB.tool({
    calc: function (v) {
      var rows = T.list(v, "d").filter(function (d) { return (+d.am || 0) > 0; });
      if (!rows.length) return { empty: true, emptySub: "Add a donation: who you gave to, how much and how you paid." };
      if (!v._given.gti) return { empty: true, emptySub: "Enter your gross total income: the 10% limit and the tax saved depend on it." };

      var old = v.reg !== "new", gti = Math.max(0, +v.gti || 0), oded = Math.max(0, +v.oded || 0), biz = !!v.biz;
      var full = 0, drought = 0, research = 0, party = 0, lim100 = 0, lim50 = 0;
      var cashOut = 0, kindOut = 0, bizOut = 0, given = 0, table = [];
      rows.forEach(function (d) {
        var t = TYPES[d.ty] || TYPES.half, am = +d.am || 0, md = MODES[d.md] ? d.md : "bank", why = "";
        given += am;
        if (md === "kind") why = "Gifts in kind don’t count";
        else if (md === "cash" && d.ty === "party") why = "Cash to a party gets nothing";
        else if (md === "cash" && am > CASH) why = "Cash over ₹2,000 gets nothing";
        else if (d.ty === "research" && biz) why = "Not allowed with business income";
        if (why) {
          if (md === "kind") kindOut += am; else if (md === "cash") cashOut += am; else bizOut += am;
        } else if (d.ty === "full") full += am;
        else if (d.ty === "drought") drought += am;
        else if (d.ty === "research") research += am;
        else if (d.ty === "party") party += am;
        else if (t.rate === 1) lim100 += am;
        else lim50 += am;
        table.push([t.label, MODES[md], am, why || (Math.round(t.rate * 100) + "%" + (t.lim ? ", 10% limit" : "")), why ? 0 : am]);
      });

      // Adjusted gross total income: GTI less the other Chapter VIII deductions, research and party gifts included.
      var agti = Math.max(0, gti - oded - research - party), cap = R(agti * 0.1);
      var q100 = Math.min(lim100, cap), q50 = Math.min(lim50, cap - q100);
      var over = lim100 + lim50 - q100 - q50, lostLim = (lim100 - q100) + 0.5 * (lim50 - q50);
      var raw = full + 0.5 * drought + research + party + q100 + 0.5 * q50;
      var room = Math.max(0, gti - oded), total = R(Math.min(raw, room)), lostGti = R(raw) - total;
      var ded = old ? total : 0;

      var age = +v.age || 40;
      var t0 = TB.tax.compute({ regime: "old", age: age, other: gti, ded: oded });
      var t1 = TB.tax.compute({ regime: "old", age: age, other: gti, ded: oded + total });
      var saved = Math.max(0, t0.total - t1.total);

      var verdict, sub, hints = [];
      if (!old) {
        verdict = "The new regime gives you no deduction for these";
        sub = "In the old regime they would be worth <em>" + M(total) + "</em> and save about " + M(saved) + " in tax.";
      } else {
        verdict = "Your deduction: <em>" + M(total) + "</em>";
        sub = gti ? "That saves you about " + M(saved) + " in tax (old regime)." : "With no income there is nothing to deduct from.";
      }
      if (over > 0) hints.push(M(over) + " of what you gave is above the 10% limit of " + M(cap) + " and is ignored, costing " + M(R(lostLim)) + " of deduction.");
      if (cashOut) hints.push(M(cashOut) + " paid in cash gets nothing.");
      if (kindOut) hints.push(M(kindOut) + " given in kind gets nothing: only money counts.");
      if (bizOut) hints.push(M(bizOut) + " to research bodies gets nothing because you have business income.");
      if (lostGti > 0) hints.push("Your deductions can’t be more than your gross total income, so " + M(lostGti) + " is lost.");
      if (old && total && !saved) hints.push("Your income is too low for the deduction to cut your tax.");

      var work = [
        ["Given in all", rows.length + (rows.length === 1 ? " donation" : " donations"), given],
        cashOut + kindOut + bizOut ? ["Doesn’t count", "Cash, in kind or research with business income", -(cashOut + kindOut + bizOut)] : null,
        full ? ["100% funds, no limit", "Section 133(1)(a)", full] : null,
        drought ? ["PM’s Drought Relief Fund", "50% of " + M(drought) + ", no limit", R(0.5 * drought)] : null,
        research ? ["Research bodies", "Section 135, 100%, no limit", research] : null,
        party ? ["Political parties", "Section 137, 100%, no limit", party] : null
      ];
      if (lim100 + lim50) {
        work.push(["Adjusted gross total income", M(gti) + " less " + M(oded) + " other deductions" + (research + party ? " and " + M(research + party) + " research and party gifts" : ""), agti]);
        work.push(["10% limit", "10% of " + M(agti), cap]);
        if (lim100) work.push(["Family planning that counts", M(lim100) + " given, uses the limit first, 100%", q100]);
        if (lim50) work.push(["Charities that count", M(lim50) + " given, " + M(q50) + " within the limit, 50%", R(0.5 * q50)]);
      }
      if (lostGti > 0) work.push(["Cut to your income", "Section 122(2)", -lostGti]);
      work.push(["Deduction", old ? "Old regime" : "None in the new regime", ded]);
      work.push(["Tax without it", "Old regime on " + M(Math.max(0, gti - oded)), t0.total]);
      work.push(["Tax with it", "Old regime on " + M(Math.max(0, gti - oded - total)), t1.total]);
      work.push(["Tax saved", old ? "" : "If you chose the old regime", saved]);

      return {
        verdict: verdict, sub: sub,
        hint: hints.length ? "<b>Check this.</b> " + hints.map(TB.esc).join(" ") : "",
        rows: [["Given", given], ["Counts, before the 50% share", given - cashOut - kindOut - bizOut - over],
               ["Deduction", ded], ["Tax saved", old ? saved : 0]],
        table: { head: ["Given to", "Paid", "Amount", "Rule", "Eligible"], rows: table },
        work: work.filter(Boolean),
        notes: ["Old regime only. A charity or research gift counts only if the body reports it under your PAN; keep its certificate (Form 114 or Form 16 of the 2026 Rules) and proof of payment.",
                "Where both 100% and 50% gifts fall under the 10% limit, the Act does not say which uses it first; this lets the 100% gifts go first."],
        n: { given: given, ded: ded, total: total, saved: old ? saved : 0, worth: saved, agti: agti, cap: cap, over: over,
             lostLim: R(lostLim), cash: cashOut, kind: kindOut, biz: bizOut, lostGti: lostGti, tax0: t0.total, tax1: t1.total },
        share: "My donations deduction: " + M(ded) + (old && saved ? ", saving " + M(saved) + " in tax." : "."),
        csv: [["Given to", "Paid", "Amount", "Rule", "Eligible"]].concat(table)
             .concat([["Deduction", "", "", "", ded], ["Tax saved", "", "", "", old ? saved : 0]])
      };
    }
  });
})();

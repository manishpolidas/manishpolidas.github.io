/* Dividend tax calculator: dividends and fund IDCW taxed at slab rates, TDS above ₹10,000 from each payer,
   no deduction for interest from 2026-27, residents and non-residents, and Form 121. Tax year 2026-27. */
(function () {
  var T = TB.T, Q = TB.eq;
  var YEAR = TB.tax.YEAR, LIMIT = 10000;
  var KIND = { co: "Indian company", mf: "Mutual fund IDCW", fo: "Foreign company" };

  TB.tool({
    calc: function (v) {
      var nr = v.res === "nr", rows = [], notes = [];
      T.list(v, "d").forEach(function (r, k) {
        if (!v._given["am_" + r._i] && !v._given["td_" + r._i]) return;
        if (!(r.am > 0)) { notes.push("Payer " + (k + 1) + " is not counted yet: add the dividend received."); return; }
        var ky = KIND[r.ky] ? r.ky : "co";
        rows.push({ n: k + 1, name: (r.nm || "").trim(), ky: ky, am: r.am, given: v._given["td_" + r._i], td: r.td || 0 });
      });
      if (!rows.length) return { empty: true, emptySub: notes.length ? notes[0] : "Add each company or fund that paid you: the dividend received this year." };

      var D = 0, Din = 0;
      rows.forEach(function (x) {
        x.counted = !(nr && x.ky === "fo");
        if (x.counted) D += x.am;
        if (x.ky !== "fo") Din += x.am;
        // what the payer should deduct
        if (nr) x.exp = x.ky === "fo" ? 0 : Math.round(x.am * 0.2 * 1.04);
        else x.exp = v.f121 || x.ky === "fo" || x.am <= LIMIT ? 0 : Math.round(x.am * 0.1);
        x.cred = x.given ? x.td : x.exp;
      });
      var expected = Q.sum(rows.map(function (x) { return x.exp; })), credit = Q.sum(rows.map(function (x) { return x.cred; }));
      var zeros = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 };
      YEAR = TB.year ? TB.year() : TB.tax.YEAR;
      var tax, rate = null, verdict, sub = [], work = [], hint = [], cmp = null, treaty = 0, f121 = 0, taxNoDiv = 0;
      var oldRule = Math.min(v.ie || 0, D * 0.2);

      if (nr) {
        treaty = v.tr > 0 && v.tr < 20 ? v.tr / 100 : 0;
        rate = treaty || 0.2;
        tax = Math.round(D * rate * 1.04);
        var atTds = Math.round(D * 0.2 * 1.04);
        verdict = "Tax on your Indian dividends: <em>" + T.money(tax) + "</em>";
        sub.push("As a non-resident you pay " + T.pct(rate, 1) + " on dividends from Indian companies and funds, plus 4% cess, whatever your other income. No deduction is allowed against them.");
        if (treaty) hint.push("<b>Treaty rate.</b> The lower treaty rate applies only if you give the payer a tax residency certificate and Form 41 (rule 75 of the Income-tax Rules, 2026) and meet the treaty’s conditions, such as being the beneficial owner. Without them the payer deducts " + T.money(atTds) + " (20% plus cess) and you claim the difference as a refund in your return.");
        else hint.push("If your country has a tax treaty with India it may cut the rate on dividends: enter the treaty rate above. Treaty rates differ by country and by how much of the company you own, so read the dividends article of the treaty.");
        hint.push("A non-resident whose only income in India is such dividends, with tax deducted at the full 20%, need not file a return (section 207(8) of the Income-tax Act, 2025). File if tax was deducted at more than you owe and you want the refund.");
        work.push(["Dividends from Indian companies and funds", "Foreign company dividends are not Indian income for a non-resident", D]);
        work.push(["Tax rate", treaty ? "The treaty rate you entered, which is lower than the 20% in the Act" : "20% under section 207 of the Income-tax Act, 2025", ""]);
        work.push(["Tax", T.money(D) + " × " + T.pct(rate, 1) + " = " + T.money(D * rate) + ", plus 4% cess", tax]);
        work.push(["Tax deducted at source", "20% plus cess unless the payer applied the treaty rate", credit]);
        work.push([credit > tax ? "Refund to claim" : "Still to pay", "", Math.abs(tax - credit)]);
      } else {
        var base = Q.tax(v, zeros, YEAR, { div: 0 }), withDiv = Q.tax(v, zeros, YEAR, { div: D });
        tax = withDiv.total - base.total;
        taxNoDiv = base.total;
        rate = D ? tax / D : 0;
        verdict = tax > 0 ? "Tax on your dividends: <em>" + T.money(tax) + "</em>" : "<em>No tax</em> on your dividends";
        sub.push(tax > 0 ? "That is " + T.pct(rate, 1) + " of " + T.money(D) + ", because dividends are added to your income and taxed at your slab rate, with surcharge on them capped at 15%." :
          "Your income with the dividends stays within the basic exemption or the rebate.");
        // Form 121
        var slabs = TB.tax.slabsFor(v.regime === "old" ? "old" : "new", v.age, true, YEAR), basic = slabs[0].rate === 0 ? slabs[0].to : 0;
        var interest = v.it || 0, senior = (v.age || 0) >= 60;
        if (withDiv.total === 0 && (senior || Din + interest <= basic)) { f121 = 1; }
        if (f121 && !v.f121 && expected > 0) hint.push("<b>You may be able to stop the TDS.</b> Your tax for the year looks nil, so you can give each payer Form 121 (which replaced Forms 15G and 15H) at the start of the year. " + (senior ? "At 60 or over there is no cap on the income it covers." : "Below 60, the dividend, interest and similar income it covers must also be within the basic exemption of " + T.money(basic) + ".") + " From 1 April 2027 securities held in demat can use one declaration to the depository.");
        else if (!f121 && withDiv.total === 0 && !senior && expected > 0) hint.push("<b>Your tax is nil, but Form 121 is not open to you:</b> below 60 the dividend and interest it covers must not exceed the basic exemption of " + T.money(basic) + ". The TDS is refunded when you file.");
        if (D > 0 && (v.ie || 0) > 0) hint.push("<b>Interest on a loan to buy these shares or units is not deductible.</b> Until tax year 2025-26 interest up to 20% of the dividend was allowed (" + T.money(oldRule) + " here); from 2026-27 nothing is (section 93(2) of the Income-tax Act, 2025, as amended by the Finance Act, 2026).");
        if (v.regime === "old") hint.push("Old regime: dividends are taxed on top of your income, and there is no separate deduction for them. The 80TTA and 80TTB limits are for savings and deposit interest, not dividends.");
        work.push(["Dividends and IDCW", rows.length + (rows.length === 1 ? " payer" : " payers") + ", all taxed as income from other sources", D]);
        work.push(["Your tax without them", "Other income of " + T.money(v.inc || 0) + " in the " + (v.regime === "old" ? "old" : "new") + " regime", taxNoDiv]);
        work.push(["Your tax with them", "Slabs, rebate, surcharge capped at 15% on the dividend part, and 4% cess, from the same engine as the slab calculator", withDiv.total]);
        work.push(["Extra tax on the dividends", "", tax]);
        work.push(["TDS already deducted", rows.some(function (x) { return x.given; }) ? "The amounts you entered, and 10% above ₹10,000 for payers where you left it blank" : "10% from each company or fund that paid you more than ₹10,000 in the year", credit]);
        work.push([credit > tax ? "Refund when you file" : "Still to pay", "Through advance tax or self-assessment tax", Math.abs(tax - credit)]);
        cmp = null;
      }
      var balance = tax - credit;
      var table = { head: ["Payer", "Kind", "Dividend", "TDS due", "TDS you entered"], rows: rows.map(function (x) {
        return { cls: x.counted ? "" : "mu", cells: [x.name ? TB.esc(x.name) : "Payer " + x.n, KIND[x.ky], x.am, x.exp, x.given ? x.td : "-"] };
      }), foot: ["Total", "", Q.sum(rows.map(function (x) { return x.am; })), expected, Q.sum(rows.map(function (x) { return x.given ? x.td : 0; })) || "-"] };
      if (!nr) {
        rows.forEach(function (x) {
          if (x.ky !== "fo" && x.am <= LIMIT && !v.f121) hint.push("<b>" + (x.name ? TB.esc(x.name) : "Payer " + x.n) + ":</b> " + T.money(x.am) + " is at or under ₹10,000, so no TDS is deducted. It is still taxable and shows in your AIS.");
        });
        if (rows.some(function (x) { return x.ky === "fo"; })) hint.push("Dividends from foreign companies have no Indian TDS, are taxed at slab rates here, and may carry foreign tax you can claim as a credit. See the <a href=\"/taxbachat/foreign-tax-credit-calculator/\">foreign tax credit calculator</a> and the <a href=\"/taxbachat/foreign-shares-tax-calculator/\">foreign shares tax calculator</a>.");
      } else if (rows.some(function (x) { return x.ky === "fo"; })) hint.push("Dividends from foreign companies are not counted: they are not income earned in India.");
      notes.forEach(function (x) { hint.push(x); });

      var rowsOut = [["Dividends and IDCW counted", D], ["Tax on them", tax], ["TDS already deducted", credit], [balance > 0 ? "Still to pay" : "Refund due", Math.abs(balance)]];
      if (!nr) rowsOut.splice(1, 0, ["Your tax without them", taxNoDiv], ["Your tax with them", taxNoDiv + tax]);
      var csv = [["Payer", "Kind", "Dividend", "TDS due", "TDS you entered"]].concat(rows.map(function (x) { return [x.name || "Payer " + x.n, KIND[x.ky], x.am, x.exp, x.given ? x.td : ""]; }),
        [["Tax on the dividends", "", "", "", Math.round(tax)]]);
      return {
        verdict: verdict, sub: sub.join(" "), table: table, rows: rowsOut, hint: hint.join("<br>"), work: work, csv: csv,
        notes: ["TDS is 10% from an Indian company or fund paying you more than ₹10,000 in the year, counted for each payer separately (section 393 of the Income-tax Act, 2025). It is 20% if you have not given your PAN. Tax year " + YEAR + "."],
        n: { div: D, tax: tax, tds: expected, credit: credit, balance: balance, oldRule: oldRule, f121: f121, rate: rate, noDiv: taxNoDiv },
        share: "Tax on my dividends for " + YEAR + ": " + T.money(tax) + " on " + T.money(D) + "."
      };
    }
  });
})();

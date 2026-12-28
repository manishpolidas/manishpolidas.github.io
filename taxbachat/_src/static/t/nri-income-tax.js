/* NRI income tax for the whole year (tools/nri_income_tax.py). Tax from TB.tax.compute with resident=false for a
   non-resident: no rebate (section 156(1), "an individual resident in India"; old 87A) and no unused basic exemption
   against gains (sections 196(2), 197, 198(3): "being a resident"; old 111A, 112, 112A). An RNOR is resident.
   House property: annual value less municipal tax, less TB.tax.NR_TDS.hpStd (section 22(1)(a)), less loan interest.
   No figure is typed here. */
(function () {
  var T = TB.T, M = T.money, SLUG = "nri-income-tax-calculator", HP = TB.tax.NR_TDS.hpStd;

  function calc(v) {
    var st = v.st === "rnor" ? "rnor" : v.st === "res" ? "res" : "nr", reg = v.reg === "old" ? "old" : "new";
    var nav = Math.max(0, (v.rent || 0) - (v.mtax || 0)), hp = Math.round(nav * (1 - HP)) - (v.hint || 0);
    var inc = (v.sal || 0) + (v.rent || 0) + (v.int || 0) + (v.div || 0) + (v.oth || 0) + (v.stcg || 0) + (v.ltcgs || 0) + (v.ltcgo || 0);
    if (!(inc > 0)) return { empty: true, emptySub: "Enter your income in India to see the tax for the year." };
    if (st === "res") return { verdict: "Use the income tax calculator", sub: "A resident is taxed on income from anywhere: the income tax calculator works that out, with the rebate.",
      next: "<div class=\"nx\"><p><a href=\"" + TB.base + "income-tax-calculator/\">Income tax calculator</a></p></div>" };
    // Section 207(1) Table Sl. No. 1: a non-resident's dividends at 20%, put in the 20% bucket (stcg111a) and shown on their own row.
    var res = st === "rnor", div = v.div || 0;
    var o = { regime: reg, resident: res, age: res ? (v.age || 0) : 0, salary: v.sal || 0, hp: hp,
      other: (v.int || 0) + (v.oth || 0), div: res ? div : 0, stcg111a: (v.stcg || 0) + (res ? 0 : div), ltcg112a: v.ltcgs || 0, ltcg112: v.ltcgo || 0,
      dedOld: v.ded || 0, dedNew: 0 };
    var t = TB.tax.compute(o), alt = TB.tax.compute(Object.assign({}, o, { regime: reg === "new" ? "old" : "new" }));
    var asRes = res ? t : TB.tax.compute(Object.assign({}, o, { resident: true, age: v.age || 0, div: div, stcg111a: v.stcg || 0 }));
    var paid = (v.tds || 0) + (v.adv || 0), bal = t.total - paid, cost = t.total - asRes.total;

    var lines = t.lines.slice();
    if (!res && div) lines = lines.reduce(function (a, x) {
      if (/^Short-term gains on listed shares/.test(x[0])) { a.push(["Dividends, 20%", div]); if (v.stcg) a.push([x[0], v.stcg]); } else a.push(x);
      return a;
    }, []);

    var r = {
      verdict: bal > 0 ? "Tax still to pay: <em>" + M(bal) + "</em>" : bal < 0 ? "Refund due: <em>" + M(-bal) + "</em>" : "Your TDS covers the tax exactly",
      sub: "Tax for the year " + M(t.total) + " in the " + reg + " regime" + (paid ? ", against " + M(paid) + " already paid" : "") + ".",
      rows: lines,
      n: { total: t.total, bal: bal, refund: Math.max(0, -bal), due: Math.max(0, bal), alt: alt.total, cost: cost, hp: t.hp, ti: Math.round(t.ti), rebate: t.rebate }
    };
    if (paid) r.rows.push(["TDS and tax paid", -paid], [bal >= 0 ? "Balance to pay" : "Refund", Math.abs(bal)]);

    var h = "";
    if (!res && cost > 0) h += "<p>Being non-resident costs you <b>" + M(cost) + "</b> here: a resident with the same income would get the rebate under section 156 (old 87A)" + (div ? ", pay slab rates on dividends" : "") + " or set the unused basic exemption against gains.</p>";
    if (alt.total < t.total) h += "<p>The " + (reg === "new" ? "old" : "new") + " regime would cost <b>" + M(alt.total) + "</b>, " + M(t.total - alt.total) + " less. You choose the regime in your return.</p>";
    if (bal > 0) h += "<p>Pay the balance as self-assessment tax before you file; advance tax interest may apply if it is large.</p>";
    if (bal < 0) h += "<p>The refund comes only after you file a return and verify it.</p>";
    r.html = h;
    r.work = [["Status", res ? "RNOR: resident, so the rebate is allowed" : "Non-resident: no rebate, no basic exemption against gains", ""],
      ["House property", "Rent less municipal tax, less " + Math.round(HP * 100) + "%, less loan interest", t.hp],
      ["Total income", "After the standard deduction and deductions", Math.round(t.ti)],
      ["Tax", "Slabs, special rates, surcharge and cess", t.total]];

    var nx = ["Not sure of your status? Check it on the <a href=\"" + TB.base + "residential-status-calculator/\">residential status calculator</a>."];
    if (v.stcg || v.ltcgs) nx.push("Gains on shares and funds in detail: <a href=\"" + TB.base + "nri-share-fund-tax-calculator/\">NRI tax on shares and mutual funds</a>.");
    if (!res && (v.int || div || v.ltcgs || v.ltcgo)) nx.push("Investment income only? Compare the <a href=\"" + TB.base + "nri-special-regime-compare/\">NRI special regime</a>.");
    r.next = "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"ni-n\">" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    r.notes = ["Information, not advice. Section 156 and sections 196 to 198 of the Income-tax Act, 2025; no tax treaty applied."];
    r.share = "I worked out my tax in India as an NRI.";
    r.csv = [["Item", "Amount"]].concat(r.rows);
    return r;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

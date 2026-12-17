/* Foreign tax credit calculator. Credit for tax paid abroad, source by source and country by country (Rule 76 of the
   Income-tax Rules, 2026, old Rule 128): the lower of the foreign tax and the Indian tax on that income. The Indian
   tax on an income is the average rate of tax on income at slab rates times that income (12.5% plus surcharge, capped
   at 15%, and cess on long-term gains). Also the section 158 (old 89A) choice for retirement accounts in Canada, the
   US and the UK, which moves the Indian tax on their growth to the year you withdraw. */
(function () {
  var TB = window.TB, T = TB.T, N = TB.nrt;
  // kind: [label, head of income in Schedule FSI, how India taxes it]
  var KIND = {
    div: ["Dividends", "Other sources", "slab"],
    "int": ["Interest", "Other sources", "slab"],
    sal: ["Salary for work abroad", "Salary", "sal"],
    rent: ["Rent", "House property", "slab"],
    ret: ["Pension or retirement withdrawal", "Other sources", "slab"],
    stcg: ["Short-term capital gain", "Capital gains", "slab"],
    ltcg: ["Long-term capital gain", "Capital gains", "ltcg"],
    oth: ["Other income", "Other sources", "slab"]
  };
  var NOTIFIED = { us: "the US", uk: "the UK", ca: "Canada" };
  var FORM44 = "File the foreign tax credit form on the e-filing portal: Form 67 for tax year 2025-26 and earlier. " +
    "Form 44 is reported to replace it from tax year 2026-27 (unconfirmed), with a reported deadline of 31 March 2028, " +
    "the return filed by its due date or as a belated return. Keep proof of the foreign tax.";

  function notTaxed(st, ra) {
    var nr = st === "nr";
    return {
      verdict: "No foreign tax credit to claim",
      sub: nr ? "As a non-resident you’re taxed in India only on income earned or received in India, so income earned " +
        "abroad stays out of your Indian return." :
        "While you’re RNOR, income earned and received abroad generally stays out of Indian tax, so there’s nothing to " +
        "set foreign tax against.",
      hint: nr ? "<b>Paying tax in India on Indian income?</b> Claim relief for it in the country you live in. With a " +
        "tax residency certificate, a treaty can also lower the Indian tax on your interest and dividends." :
        "<b>The exception:</b> income from a business controlled in India, or a profession set up here, is taxed even " +
        "while you’re RNOR. If you paid tax abroad on such income, ask a CA about credit.",
      notes: [ra ? "Growth in a foreign retirement account isn’t taxed in India while you’re " + (nr ? "non-resident" : "RNOR") +
        ". If you later choose section 158 (old 89A), that growth isn’t taxed again when you withdraw (Rule 74(2))." :
        "Your status depends on your days in India, so check it again each year."],
      n: { credit: 0, tax: 0, pay: 0, ftax: 0 },
      share: "No foreign tax credit to claim for " + TB.year() + "."
    };
  }

  function calc(v) {
    var st = v.st === "rnor" || v.st === "nr" ? v.st : "ror";
    var rg = v.regime === "old" ? "old" : "new";
    var all = N.rows(v, ["ctry", "kind", "amt", "ftax", "dtaa", "cap"]).map(function (r) {
      return { i: r._i, ctry: N.txt(r.ctry), kind: KIND[r.kind] ? r.kind : "div", amt: N.amt(r.amt), ftax: N.amt(r.ftax),
        treaty: r.dtaa !== "n", cap: Math.min(100, N.amt(r.cap)) };
    });
    var rows = all.filter(function (r) { return r.amt > 0; });
    var orphan = all.some(function (r) { return !r.amt && r.ftax > 0; });
    var ra = N.amt(v.ra), rac = v.rac || "us", ok89 = !!NOTIFIED[rac], opted = !!v.rao && ok89;
    if (!rows.length && !ra) {
      return { empty: true, emptySub: orphan ? "Enter the income each foreign tax was paid on, in rupees." :
        "Add each foreign income and the tax paid on it abroad, in rupees." };
    }
    if (st !== "ror") return notTaxed(st, ra);

    var sal = N.amt(v.sal), oth = N.amt(v.oth), ded = N.amt(v.ded), age = N.amt(v.age);
    var fSal = 0, fSlab = 0, fL = 0;
    rows.forEach(function (r) {
      var c = KIND[r.kind][2];
      if (c === "sal") fSal += r.amt; else if (c === "ltcg") fL += r.amt; else fSlab += r.amt;
    });
    var raIn = ra && !opted ? ra : 0;
    var o = { regime: rg, age: age, salary: sal + fSal, other: oth + fSlab + raIn, ltcg112: fL, dedOld: ded, dedNew: 0 };
    var t = TB.tax.compute(o);

    // Split the year's tax between long-term gains (12.5%, surcharge capped at 15%, cess) and income at slab rates.
    var tL = Math.min(t.total, Math.round((t.specialBy.ltcg112 || 0) * (1 + Math.min(t.surRate, 0.15)) * 1.04));
    var tS = t.total - tL;
    var avg = t.normal > 0 ? tS / t.normal : 0;
    var stdShare = o.salary > 0 ? t.std / o.salary : 0;
    var slabIndia = 0;
    rows.forEach(function (r) {
      var c = KIND[r.kind][2];
      r.inc = c === "sal" ? r.amt * (1 - stdShare) : r.amt;
      r.india = c === "ltcg" ? (fL ? tL * r.amt / fL : 0) : r.inc * avg;
      if (c !== "ltcg") slabIndia += r.india;
    });
    // Deductions can leave less slab income than the foreign income: the Indian tax on it can't pass the tax itself.
    var squeeze = slabIndia > tS + 0.5 ? tS / slabIndia : 1;
    var credit = 0, ftaxAll = 0, indiaAll = 0, incAll = 0, overCap = 0, overIndia = 0, byC = {}, order = [];
    rows.forEach(function (r) {
      if (KIND[r.kind][2] !== "ltcg") r.india *= squeeze;
      r.india = Math.round(r.india);
      r.allowed = r.cap > 0 ? Math.min(r.ftax, Math.round(r.amt * r.cap / 100)) : r.ftax;
      r.credit = Math.min(r.allowed, r.india);
      credit += r.credit; ftaxAll += r.ftax; indiaAll += r.india; incAll += r.amt;
      overCap += r.ftax - r.allowed; overIndia += r.allowed - r.credit;
      var c = (r.ctry || "Country not named").toLowerCase();
      if (!byC[c]) { byC[c] = { name: r.ctry || "Country not named", inc: 0, ftax: 0, credit: 0 }; order.push(c); }
      byC[c].inc += r.amt; byC[c].ftax += r.ftax; byC[c].credit += r.credit;
    });
    credit = Math.min(credit, t.total);
    var pay = t.total - credit;

    // The retirement account: the tax on its growth this year, paid now or put off to the year you withdraw.
    var raTax = 0;
    if (ra) {
      var t2 = TB.tax.compute(Object.assign({}, o, { other: opted ? o.other + ra : o.other - ra }));
      raTax = Math.abs(t2.total - t.total);
    }

    var name = function (r) { return TB.esc(r.ctry || "Country not named"); };
    var work = t.lines.map(function (l) { return [l[0], "", l[1]]; });
    if (rows.length) {
      work.push(["Average rate on income at slab rates", T.money(tS) + " of tax ÷ " + T.money(t.normal) + " of income" +
        (squeeze < 1 ? ", then scaled down so it can’t pass your tax" : ""), N.rate(avg * squeeze)]);
      if (fL) work.push(["Tax on long-term gains", "12.5% plus surcharge and 4% cess on " + T.money(fL), tL]);
    }
    rows.forEach(function (r) {
      var how = (KIND[r.kind][2] === "ltcg" ? "Its share of the tax on long-term gains, " + T.money(r.india) :
        "Indian tax " + T.money(r.inc) + (r.inc !== r.amt ? " (after its share of the standard deduction)" : "") +
        " × " + N.rate(avg * squeeze) + " = " + T.money(r.india)) + "; tax abroad " + T.money(r.ftax) +
        (r.allowed < r.ftax ? ", of which the treaty allows " + T.money(r.allowed) : "") + ". Credit: the lower.";
      work.push([KIND[r.kind][0] + " from " + name(r), how, r.credit]);
    });
    if (rows.length) work.push(["Foreign tax credit", "Added up, and no more than your tax", -credit], ["Tax to pay in India", "", pay]);
    if (ra) work.push(["Retirement account growth", opted ? "Left out this year: taxed when you withdraw" :
      "Taxed this year as other income", opted ? 0 : ra]);

    var hint = "";
    if (rows.length && !t.total) hint = "<b>Your Indian tax is nil,</b> so there’s nothing to set the foreign tax against. " +
      "India doesn’t refund it.";
    else if (overCap) hint = "<b>" + T.money(overCap) + " was taken above the treaty limit.</b> India won’t credit it: claim " +
      "it back from the country that took it, usually by filing a return there.";
    else if (overIndia) hint = "<b>" + T.money(overIndia) + " of foreign tax is more than India’s tax on the same income.</b> " +
      "It isn’t credited, refunded or carried forward in India.";
    else if (ra && ok89 && !opted && raTax) hint = "<b>Choosing section 158 (old 89A) would put off " + T.money(raTax) +
      " of tax this year.</b> File Form 40 (old Form 10-EE) by your return’s due date.";
    else if (rows.length && credit) hint = "<b>All the foreign tax is credited.</b> India’s tax on the same income is at " +
      "least as much.";

    var notes = [];
    if (rows.length) {
      notes.push(FORM44);
      notes.push(ftaxAll >= 1e5 ? "Your foreign tax is ₹1 lakh or more, so a chartered accountant must verify the form (reported under Rule 76(16) for Form 44)." :
        "Your foreign tax is under ₹1 lakh, so as reported you can file it without a chartered accountant’s verification.");
      if (rows.some(function (r) { return !r.treaty; })) notes.push("Income from a country with no tax treaty gets " +
        "relief under section 160 (old section 91), worked out the same way.");
      notes.push("Convert foreign tax at SBI’s telegraphic transfer buying rate on the last day of the month before the " +
        "month it was paid or withheld.");
    }
    if (ra) notes.push(!ok89 ? "Section 158 (old 89A) relief is only for accounts in notified countries: Form 40 lists " +
      "Canada, the US and the UK. Check whether your account’s country has since been notified." :
      opted ? "You’ve chosen section 158: the account’s growth is taxed in India when you withdraw, in step with " +
        NOTIFIED[rac] + ", so the tax there can be credited then. The choice can’t be withdrawn." :
        "Accounts opened while you were non-resident in India and living in " + NOTIFIED[rac] + " can be taxed on " +
        "withdrawal instead (section 158, old 89A).");

    var verdict, sub;
    if (rows.length) {
      verdict = "Your foreign tax credit: <em>" + T.money(credit) + "</em>";
      sub = "Indian tax on your income of " + T.money(t.ti) + " is " + T.money(t.total) + " before the credit. You pay " +
        T.money(pay) + " in India after it.";
    } else {
      verdict = opted ? "Tax put off until you withdraw: <em>" + T.money(raTax) + "</em>" :
        ok89 ? "Taxing it on withdrawal would put off <em>" + T.money(raTax) + "</em> this year" :
          "Tax on this year’s growth: <em>" + T.money(raTax) + "</em>";
      sub = "Your tax for the year is " + T.money(t.total) + (opted ? ", without the account’s growth." : ", counting the account’s growth.");
    }
    var countries = order.length > 1 ? T.table({ head: ["Country, for Schedule TR", "Income", "Tax abroad", "Credit"],
      rows: order.map(function (c) { return [TB.esc(byC[c].name), byC[c].inc, byC[c].ftax, byC[c].credit]; }) }) : "";
    var csv = [["Country", "Head of income", "Income", "Income from outside India", "Tax paid outside India",
      "Tax payable on it in India", "Tax relief (the lower)", "Relief under"]].concat(rows.map(function (r) {
      return [r.ctry, KIND[r.kind][1], KIND[r.kind][0], r.amt, r.ftax, r.india, r.credit,
        r.treaty ? "Section 159 (old 90), treaty" : "Section 160 (old 91), no treaty"];
    }), [["Total", "", "", incAll, ftaxAll, indiaAll, credit, ""]]);

    return {
      verdict: verdict,
      sub: sub,
      cmp: rows.length ? [{ label: "Tax paid abroad", value: ftaxAll }, { label: "Credit in India", value: credit, win: true },
        { label: "Indian tax after credit", value: pay }] : null,
      table: rows.length ? { head: ["Income", "Country", "Amount", "Tax abroad", "Indian tax on it", "Credit"],
        rows: rows.map(function (r) { return [KIND[r.kind][0], name(r), r.amt, r.ftax, r.india, r.credit]; }),
        foot: ["Total", "", incAll, ftaxAll, indiaAll, credit] } : null,
      html: countries,
      rows: [["Indian tax before the credit", t.total], rows.length ? ["Average rate on income at slab rates", N.rate(avg * squeeze)] : null,
        overCap ? ["Taken above the treaty limit", overCap] : null, overIndia ? ["Foreign tax above India’s", overIndia] : null,
        ra ? [opted ? "Tax put off on the retirement account" : "Tax this year on the retirement account", raTax] : null],
      hint: hint,
      work: work,
      notes: notes,
      n: { credit: credit, tax: t.total, pay: pay, ftax: ftaxAll, india: indiaAll, lost: ftaxAll - credit, overCap: overCap,
        overIndia: overIndia, avg: Math.round(avg * squeeze * 1e4) / 1e4, raTax: raTax, ca: ftaxAll >= 1e5 ? 1 : 0,
        rows: rows.length, countries: order.length },
      share: rows.length ? "My foreign tax credit for " + TB.year() + ": " + T.money(credit) + " on " + T.money(ftaxAll) + " of tax paid abroad." :
        "Foreign retirement account: " + T.money(raTax) + " of tax " + (opted ? "put off" : "this year") + ".",
      csv: rows.length ? csv : null
    };
  }

  N.add("foreign-tax-credit-calculator", { calc: calc });
})();

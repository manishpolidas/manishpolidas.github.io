/* Overseas property sale calculator: a house, flat or plot abroad, sold by a resident or a returned NRI. No tax sums of
   its own: it calls the calculators of two other pages, whose scripts this page loads (see tools/overseas_property.py):
     TB.calc["property-capital-gains-calculator"]   the gain and the tax, with the 23 July 2024 indexation choice
     TB.calc["capital-gains-exemption-calculator"]  the tax left after a new house in India or section 85 bonds
   Then: whether the gain is in Indian income at all (section 5: RNOR and non-resident years), and the credit for the
   foreign tax, the lower of it and the Indian tax on the gain (rule 76(7)(a)). */
(function () {
  var T = TB.T, P = TB.prop, M = T.money;
  var SALE = "property-capital-gains-calculator", EX = "capital-gains-exemption-calculator";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var link = function (slug, text) { return P.link(slug, text); };
  // Rule 76(16)(b) of the Income-tax Rules, 2026: Form 44 is verified by an accountant where the foreign tax for the
  // year equals or exceeds ₹1,00,000 (the same line as static/t/nrt-ftc.js).
  var CA_LINE = 1e5;

  function copy(v, extra) {
    var o = {}, k;
    for (k in v) o[k] = v[k];
    o._given = {};
    for (k in (v._given || {})) o._given[k] = v._given[k];
    for (k in extra) { o[k] = extra[k]; o._given[k] = extra[k] !== "" && extra[k] != null; }
    return o;
  }

  function exempt(vs, v, gain, rate, net) {
    return TB.calc[EX](copy(vs, { gain: gain, rate: rate, asset: v.asset === "land" ? "land" : "house", net: net,
      newhouse: pos(v.newhouse), bonds: pos(v.bonds), cgas: 0, owned: v.owned ? "2" : "0", two: false }));
  }

  function calc(v) {
    var st = v.st === "rnor" ? "rnor" : v.st === "nr" ? "nr" : "ror", inInd = v.inind === "yes";
    // The property page's view of the form: no Indian stamp duty value, no Indian TDS, bought (not inherited).
    var vs = copy(v, { res: st === "nr" ? "nr" : "res", stamp: 0, tds: 0, acq: "buy", fmv01: 0, stamp01: 0,
      salary: pos(v.salary), other: pos(v.other), ded: pos(v.ded) });
    var s = TB.calc[SALE](vs);
    if (!s || s.empty) return { empty: true, emptySub: s && s.emptySub ? s.emptySub.replace(/ to see the tax\.$/, " to see the Indian tax.") : "Enter the purchase and sale to see the Indian tax." };

    var lt = s.n.lt === 1, gainFlat = s.n.gain, method = s.n.method;
    var gain = method === "idx" ? pos(s.n.gainIdx) : gainFlat;
    var taxed = st === "ror" || inInd;   // section 5(1)(c) and 5(2): a gain arising abroad, RNOR or non-resident
    var ftax = pos(v.ftax), hout = pos(v.hout), inv = pos(v.newhouse) + pos(v.bonds);
    var form = P.fy(v.sdate) >= 2026 ? "Form 44" : "Form 67";
    var termTxt = lt ? "long-term" : "short-term";

    // ---- Not in Indian income: an RNOR or non-resident year, the money kept abroad.
    if (!taxed) {
      var why = st === "rnor"
        ? "You were RNOR: a gain that arises outside India is taxed only if it comes from a business controlled in or a profession set up in India (section 5(1)(c))."
        : "You were non-resident: only income received in India or arising in India is taxed (section 5(2)).";
      var notesN = [
        "<b>Keep the money abroad until it is yours.</b> Money received in India is taxed even in an RNOR or non-resident year (sections 5(1)(a) and 5(2)(a)). Whether paying the sale price straight into an Indian account makes the gain received in India is not spelt out for a sale abroad: check with a chartered accountant.",
        "Check your status for the year of the sale with the " + link("rnor-calculator", "RNOR calculator") + ". In a year you are resident and ordinarily resident, the same sale is taxed in India with credit for the foreign tax.",
        "RNORs and non-residents do not fill Schedule FA: see the " + link("schedule-fa-helper", "Schedule FA helper") + ".",
        "Information, not advice."
      ];
      return {
        verdict: "Not taxed in India: <em>" + M(0) + "</em>",
        sub: why,
        rows: [[(gainFlat < 0 ? "Loss" : "Gain") + " in rupees, " + termTxt, Math.abs(gainFlat)], ["Indian tax on it", 0], ["Tax paid abroad", ftax]],
        work: [["Gain", "Sale price less cost, improvements and selling costs, in rupees", gainFlat],
          ["In Indian income?", st === "rnor" ? "No: RNOR, gain arising outside India, not received in India" : "No: non-resident, gain arising outside India, not received in India", 0]],
        notes: notesN,
        n: { taxed: 0, gain: Math.round(gainFlat), lt: lt ? 1 : 0, taxNoEx: 0, tax: 0, exempt: 0, credit: 0, pay: 0, unused: ftax, ca: 0 },
        share: "My property sale abroad: not taxed in India (" + (st === "rnor" ? "RNOR" : "non-resident") + " year).",
        text: "Property sale abroad: gain " + M(gainFlat) + ", not taxed in India (" + (st === "rnor" ? "RNOR" : "non-resident") + " year, money kept abroad)."
      };
    }

    // ---- Taxed in India: the gain, the exemption, the credit.
    var taxNoEx = pos(s.n.tax), tax = taxNoEx, ex = null, net0 = pos(s.n.consideration) - pos(v.tcost);
    if (inv && lt && s.n.gain > 0) {
      ex = exempt(vs, v, s.n.gain, "flat", net0);
      if (s.n.taxIdx != null && s.n.gainIdx > 0) {
        var ei = exempt(vs, v, s.n.gainIdx, "idx", net0);
        if (!ei.empty && (ex.empty || ei.n.tax < ex.n.tax)) ex = ei;
      }
      if (ex.empty) ex = null;
      else tax = Math.min(taxNoEx, pos(ex.n.tax));
    }
    var useEx = !!ex && tax < taxNoEx;
    var exAmt = useEx ? pos(ex.n.exempt) : 0;
    if (useEx) gain = pos(ex.n.gain);
    var credit = Math.min(ftax, tax), pay = tax - credit, unused = ftax - credit;
    // What the exemption is worth once the credit is counted: the Indian tax left without it, less with it.
    var payNoEx = taxNoEx - Math.min(ftax, taxNoEx), exWorth = payNoEx - pay;

    var rows = [[(gain < 0 ? "Loss" : "Gain") + " in rupees, " + termTxt + (method === "idx" ? ", with indexation" : ""), Math.abs(Math.round(gain))]];
    if (exAmt) rows.push(["Exempt: new house in India or bonds", exAmt]);
    rows.push(["Indian tax on the gain, with cess", tax]);
    if (ftax) rows.push(["Credit for the tax paid abroad", credit]);
    rows.push(["Indian tax left to pay on the sale", pay]);
    if (unused) rows.push(["Foreign tax not credited", unused]);

    var work = (s.work || []).slice();
    if (useEx) {
      work.push(["Exemption", (ex.n.e54 ? "Section 54 (now 82), a new house in India" : ex.n.e54f ? "Section 54F (now 86), a new house in India" : "") + (ex.n.e54ec ? ((ex.n.e54 || ex.n.e54f) ? ", and " : "") + "54EC (now 85) bonds" : ""), -exAmt]);
      work.push(["Indian tax after the exemption", "Extra tax on your income with the gain left, with cess", tax]);
    }
    if (ftax) {
      work.push(["Credit for the foreign tax", "The lower of the tax paid abroad (" + M(ftax) + ") and the Indian tax on the gain (" + M(tax) + "), rule 76(7)(a)", -credit]);
      work.push(["Indian tax left on the sale", "", pay]);
    }

    var notes = [];
    if (st !== "ror") notes.push("<b>Taxed because the money came into India.</b> In an " + (st === "rnor" ? "RNOR" : "non-resident") + " year a gain arising abroad is taxed only if it is received in India (sections 5(1)(a) and 5(2)(a)). Whether paying the price straight into an Indian account counts is not spelt out for a sale abroad: check with a chartered accountant. The figures assume it does.");
    if (hout) notes.push("<b>A house outside India does not count.</b> Sections 82 and 86 need “one residential house in India”, so the " + M(hout) + " you put into a house abroad saves no Indian tax.");
    if (inv && !lt) notes.push("Your reinvestment does not cut the tax: the gain is short-term (held 24 months or less).");
    if (useEx && ftax && exWorth < taxNoEx - tax)
      notes.push("<b>The exemption is worth less than it looks.</b> It cuts the Indian tax from " + M(taxNoEx) + " to " + M(tax) + ", but the foreign tax credit would have covered " + M(Math.min(ftax, taxNoEx)) + " of it anyway, so it saves you " + M(exWorth) + " in all.");
    if (ftax && credit < ftax) notes.push("Foreign tax of " + M(unused) + " is more than the Indian tax on the gain. India does not refund it or carry it forward (rule 76(7)(a)).");
    if (ftax) {
      notes.push("<b>" + form + ".</b> " + (form === "Form 44" ? "Form 44 replaces Form 67 from tax year 2026-27 (rule 76(10)(a) of the Income-tax Rules, 2026). File it within twelve months from the end of the tax year, by " + P.day((P.fy(v.sdate) + 2) + "-03-31") + ", with a return filed on time or late (rule 76(12)), with the foreign tax authority’s certificate or your own signed statement and proof of payment." : "For tax year 2025-26 and earlier the claim is made with Form 67 under the old rules: see the " + link("foreign-tax-credit-calculator", "foreign tax credit calculator") + "."));
      if (form === "Form 44") notes.push(ftax >= CA_LINE ? "Your foreign tax is ₹1 lakh or more, so a chartered accountant must verify Form 44 (rule 76(16)). Add any other foreign tax for the year to check." : "Your foreign tax on this sale is under ₹1 lakh, so Form 44 needs a chartered accountant’s verification only if all your foreign tax for the year reaches ₹1 lakh (rule 76(16)).");
    }
    if (v.dtaa === "n" && ftax) notes.push("<b>No treaty.</b> Section 160 (old 91) gives relief at India’s average rate on your whole income or the other country’s rate, whichever is lower. That can be less than the credit shown here, which is the rule 76 figure. Check with a chartered accountant.");
    if (lt && st === "ror" && s.n.taxIdx != null) notes.push("Indexation is applied to a property abroad because section 197(3) covers “land or building, or both” acquired before 23 July 2024 without naming a place. That is our reading.");
    notes.push("Amounts are taken in rupees as you entered them. Rule 206 converts a capital gain at SBI’s telegraphic transfer buying rate on the last day of the month before the sale; how the cost is converted is not in the rule. See the " + link("foreign-income-rupee-converter", "foreign income rupee converter") + ".");
    if (st === "ror") notes.push("Schedule FA asks for foreign assets held at any time in the calendar year, so the property is likely still reported for the year you sell it: see the " + link("schedule-fa-helper", "Schedule FA helper") + ".");
    notes.push("Every tax figure is from the " + link(SALE, "property capital gains calculator") + (inv ? " and the " + link(EX, "capital gains exemption calculator") : "") + ". Information, not advice.");

    var verdict = s.n.method === "none" ? s.verdict : "Indian tax on the sale: <em>" + M(pay) + "</em>";
    var sub = s.n.method === "none" ? s.sub : "A " + termTxt + " gain of " + M(Math.round(gain)) + (exAmt ? " after " + M(exAmt) + " exempt" : "") + ", Indian tax " + M(tax) + (ftax ? ", less " + M(credit) + " credit for the tax paid abroad." : ".");

    return {
      verdict: verdict,
      sub: sub,
      cmp: s.cmp,
      rows: rows,
      work: work,
      notes: notes,
      n: { taxed: 1, gain: Math.round(gain), lt: lt ? 1 : 0, idx: method === "idx" ? 1 : 0, taxNoEx: taxNoEx, tax: tax,
        exempt: exAmt, credit: credit, pay: pay, unused: unused, exWorth: exWorth, ca: form === "Form 44" && ftax >= CA_LINE ? 1 : 0 },
      share: "Tax in India on my property sale abroad: " + M(pay) + " after foreign tax credit.",
      text: "Property sale abroad: gain " + M(Math.round(gain)) + ", Indian tax " + M(tax) + ", foreign tax credit " + M(credit) + ", left to pay " + M(pay) + "."
    };
  }

  TB.tool({ calc: calc });
})();

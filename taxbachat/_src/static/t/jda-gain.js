/* Joint development agreement calculator (tools/jda_gain.py): section 67(14) to (16), section 73(1) Table serial 20
   and section 393(1) Table serial 3(ii) of the Income-tax Act, 2025. No gain or tax sums of its own: the deemed sale
   price (stamp duty value of the share on the certificate date, plus the cash) goes to the property capital gains
   calculator (t/prop-sale.js, loaded by this page), with the land's cost and the certificate date as the sale date. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, SALE = "property-capital-gains-calculator", SLUG = "joint-development-agreement-calculator";
  // Section 393(1), Table serial 3(ii) (Gazette page 399): TDS on consideration, not in kind, under the agreement in
  // section 67(14): "Rate: 10%", threshold nil.
  var TDS_PCT = 10;
  var pos = function (x) { return Math.max(0, +x || 0); };
  var link = function (slug, text) { return P.link(slug, text); };
  var ul = function (a) { return "<ul>" + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var g = v._given || {};
    var sdv = pos(v.sdv), cash = pos(v.cash), full = sdv + cash, tds = Math.round(cash * TDS_PCT / 100);
    var nx = [];
    if (v.who === "other") {
      return { verdict: "Section 67(14) is only for individuals and HUFs",
        sub: "For a firm, LLP or company the completion-certificate timing doesn’t apply: the gain is generally taxed in the year of the transfer under the agreement. Talk to a chartered accountant.",
        rows: [["Builder’s TDS on the cash, " + TDS_PCT + "%", tds]], n: { rule: 0, tds: tds },
        next: "<div class=\"nx\"><p><b>Next steps</b></p>" + ul(["Read the " + link("joint-development-agreement", "joint development agreement guide") + "."]) + "</div>",
        notes: ["Information, not advice. Section 67(14) and (15) of the Income-tax Act, 2025 (old 45(5A))."] };
    }
    if (v.early === "yes") {
      return { verdict: "Sold before the certificate: section 67(14) doesn’t apply",
        sub: "You transferred your share on or before the completion certificate, so the gain is taxed in the tax year of that sale, on the normal sale price (section 67(16)).",
        rows: [["Builder’s TDS on the cash, " + TDS_PCT + "%", tds]], n: { rule: 0, tds: tds },
        next: "<div class=\"nx\"><p><b>Next steps</b></p>" + ul(["Work out that sale on the " + link(SALE, "property capital gains calculator") + ", with the land’s cost and the price you got for your share."]) + "</div>",
        notes: ["Information, not advice. Section 67(16) of the Income-tax Act, 2025."] };
    }
    if (!P.valid(v.pdate) || !(v.pcost > 0) || !P.valid(v.adate) || !(full > 0))
      return { empty: true, emptySub: "Enter the land’s cost, the agreement date and the value of your share to see the tax." };
    if (v.adate < v.pdate) return { empty: true, emptySub: "The agreement date is before you bought the land. Check both dates." };

    var END = (P.LATEST + 1) + "-03-31", issued = P.valid(v.cdate), sd = issued ? v.cdate : END, est = !issued;
    if (issued && v.cdate < v.adate) return { empty: true, emptySub: "The completion certificate is dated before the agreement. Check both dates." };
    if (issued && v.cdate > END) { sd = END; est = true; }
    var vo = { pdate: v.pdate, pcost: pos(v.pcost), sdate: sd, sprice: full, stamp: 0, tcost: pos(v.tcost), acq: "buy",
      fmv01: pos(v.fmv01), stamp01: pos(v.stamp01), res: v.res === "nr" ? "nr" : "res", regime: v.regime === "old" ? "old" : "new",
      salary: pos(v.salary), other: pos(v.other), ded: 0, age: 0, tds: 0, _given: {} };
    for (var k in vo) vo._given[k] = vo[k] !== "" && vo[k] != null && vo[k] !== 0;
    var s = TB.calc[SALE](vo);
    if (!s || s.empty) return { empty: true, emptySub: s && s.emptySub ? s.emptySub.replace("sales", "completion certificates").replace("the sale date", "the certificate date") : "Enter the land’s cost, the agreement date and the value of your share to see the tax." };

    var tax = pos(s.n.tax), lt = s.n.lt === 1, gain = s.n.method === "idx" ? s.n.gainIdx : s.n.gain;
    var yr = P.yearName(P.fy(issued ? v.cdate : END)), due = tax - tds;
    var ltAgr = P.longer(v.pdate, v.adate, 24);

    var o = { n: { rule: 1, full: full, gain: Math.round(gain), tax: tax, tds: tds, due: due, flatCost: full, lt: lt ? 1 : 0, est: est ? 1 : 0, year: yr } };
    o.verdict = est ? "Estimated tax when the certificate comes: <em>" + M(tax) + "</em>" : "Tax for " + yr + ": <em>" + M(tax) + "</em>";
    o.sub = (est ? (issued ? "The certificate falls after tax year " + P.yearName(P.LATEST) + ", so this uses this year’s rates; the rates then may differ. " : "Nothing is taxed until the completion certificate is issued. This estimate uses this year’s rates. ") : "Taxed in the year of the completion certificate, not the year you signed. ") +
      (gain > 0 ? "A " + (lt ? "long-term" : "short-term") + " gain of " + M(Math.round(gain)) + (s.n.method === "idx" ? ", with indexation (the lower tax)." : lt ? ", taxed at 12.5%." : ", taxed at your slab rates.") : "No gain.");
    o.rows = [["Stamp duty value of your share", sdv], ["Money from the builder", cash], ["Deemed sale price", full],
      [gain < 0 ? "Loss" : (lt ? "Long-term" : "Short-term") + " gain", Math.round(gain)], ["Tax on the gain, with cess", tax],
      ["Builder’s TDS on the money, " + TDS_PCT + "%", tds], due >= 0 ? ["Left to pay after TDS", due] : ["Refund after TDS", -due],
      ["Cost of your flats for a later sale", full]];
    o.work = [["Deemed sale price", "Section 67(14)(b): stamp duty value of your share on the certificate date, plus the money received", full]]
      .concat((s.work || []).filter(function (w) { return !/^Sale price/.test(String(w[0])); }))
      .concat([["Builder’s TDS", "Section 393(1), Table serial 3(ii): " + TDS_PCT + "% of the money, not the flats, with no threshold", tds],
        ["Cost of the flats", "Section 73(1), Table serial 20: the same deemed sale price", full]]);

    var notes = [];
    if (lt && !ltAgr) notes.push("<b>Check the holding period.</b> You had held the land 24 months or less when the agreement was registered. This counts to the certificate date, as the property calculator does; which date the law counts from for a development agreement isn’t spelt out in section 67(14). Ask a chartered accountant.");
    if (tds) notes.push("The TDS was deducted when the builder paid you, perhaps years before the certificate. Check it in your AIS and ask a chartered accountant which year’s return claims it.");
    if (s.n.method === "idx") notes.push("You bought the land before 23 July 2024, so the lower of 12.5% and 20% with indexation is used, as on the " + link(SALE, "property capital gains calculator") + ".");
    notes.push("The tax is the extra tax the gain adds to your other income, with cess. No exemption is applied.");
    notes.push("Information, not advice. Section 67(14) to (16), section 73(1) and section 393(1) of the Income-tax Act, 2025; the gain and tax are the property capital gains calculator’s.");
    o.notes = notes;

    nx.push("Keep the registered agreement, the completion certificate and the stamp duty value of your share on its date.");
    if (lt && gain > 0) nx.push("A new house or section 54EC bonds (now 85) can cut the tax: see the " + link("capital-gains-exemption-calculator", "capital gains exemption calculator") + ".");
    nx.push("Selling a flat later? Its cost is " + M(full) + ": use the " + link(SALE, "property capital gains calculator") + ".");
    nx.push("Read the " + link("joint-development-agreement", "joint development agreement guide") + ".");
    o.next = "<div class=\"nx\"><p><b>Next steps</b></p>" + ul(nx) + "</div>";
    o.share = "Land given to a builder: tax " + M(tax) + " in the completion certificate year.";
    o.csv = [["Item", "Amount"]].concat(o.rows);
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

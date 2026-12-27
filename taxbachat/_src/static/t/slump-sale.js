/* Slump sale calculator (tools/slump_sale.py): section 77 of the Income-tax Act, 2025 (old 50B) and rules 53 and 54 of
   the Income-tax Rules, 2026. Net worth (section 77(5)) is the cost; the deemed sale price is the higher of the rule 53
   value of the assets (FMV1 = A+B+C+D-L, only if entered) and what is received (FMV2: money plus other things);
   long-term if held more than 36 months (section 77(2)). Tax: a proprietor's from TB.tax.compute through
   TB.prop.extra; a firm's or company's from TB.tax.ENTITY on the gain alone, long-term gains at TB.tax.SPECIAL's
   12.5% (ltcg112). No rate is typed here. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, E = TB.tax.ENTITY, SLUG = "slump-sale-calculator";
  var LT = TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0].rate;
  var pos = function (x) { return Math.max(0, +x || 0); };
  var pc = function (r) { return Math.round(r * 1000) / 10 + "%"; };
  var ul = function (a) { return "<ul>" + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };

  // An entity's tax on x at rate r: surcharge by the highest line passed, marginal relief at each line above 0, cess.
  function entTax(x, r, sur) {
    if (!(x > 0)) return 0;
    var at = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = x * r * (1 + at(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, l[0] * r * (1 + at(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  function calc(v) {
    var g = v._given || {};
    if (!P.valid(v.bdate) || !P.valid(v.sdate) || !(pos(v.price) + pos(v.nonmon) > 0))
      return { empty: true, emptySub: "Enter the dates, the price and the net worth to see the gain." };
    if (v.sdate < v.bdate) return { empty: true, emptySub: "The sale date is before the business was started or bought. Check both dates." };
    if (P.yearName(P.fy(v.sdate)) !== TB.tax.YEAR)
      return { empty: true, emptySub: "Enter a sale date in tax year " + TB.tax.YEAR + ": this works out that year’s tax." };

    var wdv = pos(v.wdv), book = pos(v.book), liab = pos(v.liab), nw = wdv + book - liab, cost = Math.max(0, nw);
    var fmv2 = pos(v.price) + pos(v.nonmon), has1 = g.fa || g.fb || g.fc || g.fd;
    var fmv1 = has1 ? pos(v.fa) + pos(v.fb) + pos(v.fc) + pos(v.fd) - liab : 0;
    var full = has1 ? Math.max(fmv1, fmv2) : fmv2, exp = pos(v.exp);
    var gain = Math.round(full - cost - exp), lt = P.longer(v.bdate, v.sdate, 36), G = Math.max(0, gain);

    // Tax on the same gain for each seller.
    var base = { regime: v.regime === "old" ? "old" : "new", year: TB.tax.YEAR, resident: true, salary: pos(v.salary), other: pos(v.other) };
    var tInd = G ? P.extra(base, lt ? { ltcg112: G } : { other: G }).tax : 0;
    var tFirm = entTax(G, lt ? LT : E.firm.rate, E.firm.sur);
    var c200 = v.corate === "s200", ce = c200 ? E.company200 : E.company;
    var tCo = entTax(G, lt ? LT : ce.rate, ce.sur);
    var ent = v.ent === "firm" ? "firm" : v.ent === "co" ? "co" : "ind";
    var tax = { ind: tInd, firm: tFirm, co: tCo }[ent];
    var who = { ind: "the proprietor", firm: "the firm", co: "the company" }[ent];

    var o = { n: { networth: nw, cost: cost, fmv1: Math.round(fmv1), fmv2: fmv2, full: full, gain: gain, lt: lt ? 1 : 0, tax: tax, taxInd: tInd, taxFirm: tFirm, taxCo: tCo } };
    o.verdict = gain > 0 ? "Tax on the slump sale: <em>" + M(tax) + "</em>" : gain === 0 ? "No gain on the slump sale" : "A loss of <em>" + M(-gain) + "</em> on the slump sale";
    o.sub = gain > 0 ? "A " + (lt ? "long-term gain, held more than 36 months, taxed at " + pc(LT) : "short-term gain, held 36 months or less, taxed at " + (ent === "ind" ? "your slab rates" : "the " + (ent === "firm" ? "firm’s" : "company’s") + " normal rate")) + ", for " + who + ", with " + (ent === "ind" ? "cess." : "surcharge and cess.")
      : "A " + (lt ? "long-term" : "short-term") + " capital loss can be set off against capital gains and carried forward if the return is filed on time.";
    o.rows = [["Net worth (the cost)", nw], ["Price received (FMV2)", fmv2]];
    if (has1) o.rows.push(["Rule 53 value of the assets (FMV1)", Math.round(fmv1)]);
    o.rows.push(["Deemed sale price", full]);
    if (exp) o.rows.push(["Costs of the sale", exp]);
    o.rows.push([gain < 0 ? "Loss" : (lt ? "Long-term" : "Short-term") + " gain", gain]);
    o.rows.push(["Tax for " + who + ", with cess", tax]);

    o.work = [["Depreciable assets", "Written-down value of the blocks (section 77(5)(b)(i))", wdv], ["Other assets", "Book value, revaluation ignored", book],
      ["Liabilities", "As in the books", -liab], ["Net worth", nw < 0 ? "Negative: the cost is taken as nil" : "Deemed cost (section 77(3)(a))", nw]];
    if (has1) o.work.push(["FMV1", "Rule 53(2): A + B + C + D, less the liabilities", Math.round(fmv1)]);
    o.work.push(["FMV2", "Rule 53(3): money plus the value of anything else received", fmv2]);
    o.work.push(["Deemed sale price", has1 ? "The higher of FMV1 and FMV2 (rule 53(1))" : "FMV2; enter the rule 53 values to compare with FMV1", full]);
    o.work.push(["Gain", "Deemed sale price less the cost" + (exp ? " and the costs of the sale" : "") + "; no indexation", gain]);

    o.table = { head: ["Seller", "Rate on this gain", "Tax, with cess"], rows: [
      { cells: ["Proprietor or HUF" + (ent === "ind" ? " (you)" : ""), lt ? pc(LT) + ", plus slab tax on other income" : "Slab rates", tInd] },
      { cells: ["Firm or LLP" + (ent === "firm" ? " (you)" : ""), pc(lt ? LT : E.firm.rate), tFirm] },
      { cells: ["Company" + (ent === "co" ? " (you)" : "") + (c200 ? ", section 200" : ""), pc(lt ? LT : ce.rate), tCo] }] };

    var notes = [];
    if (nw < 0) notes.push("<b>Negative net worth.</b> The cost is taken as nil. Courts have differed on whether a negative net worth adds to the gain: ask a chartered accountant.");
    if (has1 && fmv1 > fmv2) notes.push("<b>The rule 53 value is higher than the price.</b> " + M(Math.round(fmv1)) + " is taxed as the sale price, not the " + M(fmv2) + " you get.");
    if (!has1) notes.push("Rule 53 makes the sale price the higher of the asset value (FMV1) and what you get (FMV2). Enter the optional rule 53 values to check FMV1.");
    if (!lt) notes.push("Held 36 months or less before the sale, so the gain is short-term (section 77(2)).");
    notes.push("The firm and company figures are on the gain alone, as if it were their only income. A company’s normal rate here is " + pc(E.company.rate) + " (turnover up to ₹400 crore); a larger one pays " + pc(E.company.rateBig) + ".");
    notes.push("Information, not advice. Section 77 of the Income-tax Act, 2025 and rules 53 and 54 of the Income-tax Rules, 2026.");
    o.notes = notes;

    o.next = "<div class=\"nx\"><p><b>Next steps</b></p>" + ul([
      "Get a chartered accountant’s report in Form No. 28 (rule 54) certifying the net worth, by one month before your return is due.",
      "Report the gain in the capital gains schedule of the return, and pay advance tax on it in the instalments after the sale: see the " + P.link("advance-tax-calculator", "advance tax calculator") + ".",
      "Selling the assets one by one instead? See the " + P.link("business-asset-sale-calculator", "business asset sale calculator") + "."]) + "</div>";
    o.share = "Slump sale: gain " + M(gain) + ", tax " + M(tax) + ".";
    o.csv = [["Item", "Amount"]].concat(o.rows).concat(o.table.rows.map(function (r) { return [r.cells[0] + " tax", r.cells[2]]; }));
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

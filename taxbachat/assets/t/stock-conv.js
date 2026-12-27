/* Stock conversion gain calculator (tools/stock_conversion.py). Income-tax Act, 2025, section 67(6) (Gazette page
   105, the old 45(2)): a capital asset converted into stock-in-trade is taxed in the tax year the stock is sold, with
   the fair market value on the conversion date as the full value for section 72 (page 117). Section 197 (pages 221
   to 222): 12.5%, or for a resident individual or HUF with land or a building acquired before 23 July 2024 the lower
   of that and 20% with indexation. Business income = sale price - FMV - selling costs, at slab rates. Part sales take
   the same share of the gain (hedged on the page). Tax through TB.prop.extra (prop-lib.js). */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, SLUG = "stock-conversion-gain-calculator";
  var CUT = "2024-07-23", TAXED = { 2025: 1, 2026: 1 };

  function calc(v) {
    var need = [];
    if (!P.valid(v.pdate)) need.push("the date you bought it");
    if (!(v.pcost > 0)) need.push("what you paid");
    if (!P.valid(v.cdate)) need.push("the date of conversion");
    if (!(v.fmv > 0)) need.push("the value on conversion");
    if (!P.valid(v.sdate)) need.push("the date of sale");
    if (!(v.sprice > 0)) need.push("the sale price");
    if (need.length) return { empty: true, emptySub: "Enter " + need.join(", ") + "." };
    if (v.cdate < v.pdate) return { empty: true, emptySub: "The conversion is dated before the purchase. Check both dates." };
    if (v.sdate < v.cdate) return { empty: true, emptySub: "The sale is dated before the conversion. Check both dates." };
    var cfy = P.fy(v.cdate), sfy = P.fy(v.sdate);
    if (sfy > P.LATEST) return { empty: true, emptySub: "This page covers sales up to 31 March 2027." };
    var g = v._given || {}, pct = g.pct && v.pct > 0 ? Math.min(100, v.pct) : 100, sh = pct / 100;
    var land = v.atype !== "other", res = v.res !== "nr", lt = P.longer(v.pdate, v.cdate, 24);
    var sell = v.scost > 0 ? v.scost : 0, fmv = v.fmv * sh, cost = v.pcost * sh;
    var cg = fmv - cost, biz = v.sprice - fmv - sell;
    var bfy = Math.max(2001, P.fy(v.pdate)), idxOk = land && res && lt && v.pdate < CUT;
    var cgIdx = idxOk ? fmv - cost * P.CII[cfy] / P.CII[bfy] : cg;

    var tax = null, how = "", taxNote = "";
    var cgT = Math.max(0, cg), bizT = Math.max(0, biz);
    if (TAXED[sfy] && (sfy === 2026 || v.cdate >= CUT || !lt)) {
      var base = P.income(v, P.yearName(sfy));
      var add = lt ? { other: bizT, ltcg112: cgT } : { other: bizT + cgT };
      var e = P.extra(base, add);
      tax = e.tax; how = lt ? "12.5% on the gain" : "slab rates on both";
      if (idxOk) {
        var eI = P.extra(base, { other: bizT, ltcg112idx: Math.max(0, cgIdx) });
        if (eI.tax < tax) { tax = eI.tax; how = "20% with indexation on the gain"; }
      }
    } else taxNote = "Tax for " + P.yearName(sfy) + " is not worked out here: this page uses the rates for 2025-26 (long-term gains on conversions from 23 July 2024) and 2026-27 only.";

    var notes = [];
    if (taxNote) notes.push(taxNote);
    if (pct < 100) notes.push("Only " + pct + "% of the converted asset is sold, so " + pct + "% of its cost and value on conversion are used. Splitting in proportion is a common way, not one the Act spells out.");
    if (biz < 0) notes.push("The business side is a loss of " + M(Math.round(-biz)) + ". This page does not set it off against the gain or other income; whether and how it can be is for your return.");
    if (cg < 0) notes.push("The value on conversion is below the cost: a capital loss of " + M(Math.round(-cg)) + ", which can only be set off against capital gains.");
    if (!lt) notes.push("Held 24 months or less before the conversion, so the gain is short-term and taxed at slab rates.");
    if (idxOk) notes.push("Indexation uses the Cost Inflation Index for " + P.yearName(cfy) + ", the year of conversion, the date of transfer under section 67(6).");
    notes.push("The holding period is counted to the date of conversion, the transfer. Keep the valuer’s report and the entry that moved the asset into your stock.");

    var table = { head: ["Head", "Worked out as", "Amount", "Tax year"], rows: [
      { cls: "hi", cells: ["Capital gains, " + (lt ? "long-term" : "short-term"), "Value on conversion " + M(Math.round(fmv)) + " less cost " + M(Math.round(cost)), M(Math.round(cg)), P.yearName(sfy)] },
      { cls: "hi", cells: ["Business income", "Sale price " + M(v.sprice) + " less value on conversion" + (sell ? " and selling costs " + M(sell) : ""), M(Math.round(biz)), P.yearName(sfy)] }
    ] };
    if (idxOk) table.rows.splice(1, 0, { cls: "", cells: ["Capital gains with indexation", "Cost × " + P.CII[cfy] + " ÷ " + P.CII[bfy], M(Math.round(cgIdx)), P.yearName(sfy)] });

    var nx = [["capital-gain-type-finder", "Is the gain long-term or short-term?"]];
    if (land) nx.push(["reinvestment-deadline-tracker", "Reinvest the gain: track the dates"]);
    nx.push(["advance-tax-calculator", "Advance tax for the year of sale"]);
    return {
      verdict: "Capital gain <em>" + M(Math.round(cg)) + "</em> and business income <em>" + M(Math.round(biz)) + "</em>",
      sub: "Both are taxed in " + P.yearName(sfy) + ", the year of sale" + (tax != null ? ". Extra tax: " + M(tax) + " (" + how + ")." : "."),
      table: table, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li><a href=\"../" + x[0] + "/\">" + x[1] + "</a></li>"; }).join("") + "</ul></div>",
      work: [["Held to conversion", lt ? "More than 24 months: long-term" : "24 months or less: short-term", ""],
        ["Value on conversion", pct < 100 ? pct + "% of " + M(v.fmv) : "Taken as the sale price for the gain", Math.round(fmv)],
        ["Less cost", pct < 100 ? pct + "% of " + M(v.pcost) : "", -Math.round(cost)],
        ["Capital gain", "", Math.round(cg)],
        ["Sale price", "", v.sprice], ["Less value on conversion", "", -Math.round(fmv)]]
        .concat(sell ? [["Less selling costs", "", -sell]] : []).concat([["Business income", "", Math.round(biz)]]),
      n: { cg: Math.round(cg), cgIdx: Math.round(cgIdx), biz: Math.round(biz), lt: lt ? 1 : 0, tax: tax == null ? -1 : tax, year: P.yearName(sfy), idx: how.indexOf("indexation") > -1 ? 1 : 0 },
      text: "Converted into stock: capital gain " + M(Math.round(cg)) + ", business income " + M(Math.round(biz)) + ", taxed in " + P.yearName(sfy) + (tax != null ? "; extra tax " + M(tax) : "") + ".",
      csv: [["Head", "Amount", "Tax year"], ["Capital gain", Math.round(cg), P.yearName(sfy)], ["Business income", Math.round(biz), P.yearName(sfy)], ["Extra tax", tax == null ? "" : tax, ""]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

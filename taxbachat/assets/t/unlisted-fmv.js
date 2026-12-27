/* Unlisted share fair value calculator (tools/unlisted_share_fmv.py). Income-tax Rules, 2026, rule 57 Table item 4
   (unquoted equity shares, for sections 26(2)(j), 72 and 92): FMV = (A + B + C + D - L) x PV / PE. Income-tax Act,
   2025, section 92(2)(m)(iii) (Gazette page 139, old 56(2)(x)): the gap of FMV over the price is income if the
   year's total gap on property other than land and buildings exceeds TB.tax.L.giftFree; then the whole gap is taxed.
   Section 92(3): relatives, marriage, will or inheritance are left out. Section 73(1) Table item 17 (page 121): cost
   = the value taken into account. Tax through TB.prop.extra (prop-lib.js). */
(function () {
  var P = TB.prop, M = P.M, pos = P.pos, SLUG = "unlisted-share-fmv-calculator", LIM = TB.tax.L.giftFree;
  var TAXED = { 2025: 1, 2026: 1 };
  var rs = function (x) { return "₹" + (Math.round(x * 100) / 100).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };

  function calc(v) {
    var need = [];
    if (!(v.shares > 0)) need.push("the number of shares");
    if (!(v.pvps > 0)) need.push("the paid-up value a share");
    if (!(v.ta > 0)) need.push("the total assets");
    if (!(v.puec > 0)) need.push("the paid-up equity capital");
    if (need.length) return { empty: true, emptySub: "Enter " + need.join(", ") + "." };
    var given = v._given || {};
    var ipbv = pos(v.ipbv), shbv = pos(v.shbv), jwbv = pos(v.jwbv), itp = pos(v.itp), dexp = pos(v.dexp);
    var A = v.ta - ipbv - shbv - jwbv - itp - dexp;
    if (A < 0) return { empty: true, emptySub: "The book values you left out are more than the total assets. Check the asset lines." };
    var B = pos(v.jw), Cv = pos(v.shfmv), D = pos(v.sdv);
    var tl = given.tl && v.tl > 0 ? v.tl : v.ta, rsv = +v.rsv || 0, lx = pos(v.lx);
    var L = tl - v.puec - rsv - lx;
    var net = A + B + Cv + D - L, PV = v.shares * v.pvps;
    var per = net / v.puec * v.pvps, fmv = Math.max(0, Math.round(net * PV / v.puec));
    var price = pos(v.price), gap = Math.max(0, fmv - price), og = pos(v.og), agg = gap + og;
    var rel = v.src === "rel", taxed = !rel && agg > LIM, taxable = taxed ? agg : 0;

    var fy = P.valid(v.rdate) ? P.fy(v.rdate) : 2026, yn = P.yearName(fy), tax = null;
    if (taxed && TAXED[fy]) tax = P.extra(P.income(v, yn), { other: taxable }).tax;

    var notes = [];
    if (L < 0) notes.push("L works out below nil (" + M(Math.round(L)) + "): check the liabilities total, the paid-up capital and the reserves, which should add up to the liabilities side.");
    if (net <= 0) notes.push("The net assets are nil or less, so the shares are taken as worth nothing by this formula.");
    if (rel) notes.push("From a relative, on your marriage, or under a will or inheritance: not taxed under section 92(2)(m) (section 92(3)). Your cost for a later sale is generally the giver’s cost; see the inherited or gifted asset cost finder.");
    else if (!taxed && agg > 0) notes.push("The gap for the year, " + M(agg) + ", is not more than " + M(LIM) + ", so nothing is taxed under section 92(2)(m).");
    if (taxed && og) notes.push("The year’s total gap includes " + M(og) + " on other property you entered; only " + M(gap) + " is on these shares.");
    if (taxed && !TAXED[fy]) notes.push("Tax for " + yn + " is not worked out here: this page uses the rates for 2025-26 and 2026-27 only.");
    if (!P.valid(v.rdate)) notes.push("No date entered: the tax is worked out for 2026-27.");
    if (!given.tl) notes.push("Liabilities side taken as equal to total assets, as a balance sheet balances.");
    notes.push("The rule asks for the company’s audited balance sheet drawn up on the date you received the shares (rule 56). If you use the latest one before that date, say so to your adviser.");
    notes.push("Some receipts are left out by rule 58 and section 92(3)(g), such as shares under a Tribunal-approved resolution plan or in an amalgamation; this page does not test them.");

    var cost = taxed ? fmv : price;
    var nx = "<div class=\"nx\"><p><b>Next steps</b></p><ul>" +
      (rel ? "<li><a href=\"../inherited-gifted-asset-cost-finder/\">The cost and holding date you carry over from the giver</a></li>" : "") +
      "<li><a href=\"../share-capital-gains-calculator/\">Tax when you later sell shares</a></li>" +
      (taxed ? "<li><a href=\"../advance-tax-calculator/\">Advance tax on the extra income</a></li>" : "") + "</ul></div>";
    return {
      verdict: "Fair market value <em>" + rs(Math.max(0, per)) + "</em> a share",
      sub: v.shares.toLocaleString("en-IN") + " shares worth " + M(fmv) + (price ? ", for which you paid " + M(price) : ", received free") + ". " +
        (taxed ? "Taxable as income from other sources in " + yn + ": " + M(taxable) + (tax != null ? "; extra tax about " + M(tax) + "." : ".") : "Nothing taxed under section 92(2)(m)."),
      table: { head: ["Part of the formula", "Worked out as", "Amount"], rows: [
        { cls: "", cells: ["A: book assets", "Total assets less land, shares, jewellery and art, tax paid and non-assets", M(Math.round(A))] },
        { cls: "", cells: ["B: jewellery and art", "Valuer’s price", M(B)] },
        { cls: "", cells: ["C: shares and securities", "Fair market value", M(Cv)] },
        { cls: "", cells: ["D: land and buildings", "Stamp duty value", M(D)] },
        { cls: "", cells: ["L: liabilities", "Liabilities side " + M(tl) + " less paid-up equity, reserves and amounts left out", M(Math.round(L))] },
        { cls: "hi", cells: ["A + B + C + D − L", "Net, shared by paid-up value " + M(PV) + " of " + M(v.puec), M(Math.round(net))] },
        { cls: "hi", cells: ["Your shares", v.shares.toLocaleString("en-IN") + " × " + rs(Math.max(0, per)), M(fmv)] }
      ] },
      notes: notes, next: nx,
      work: [["Fair market value of your shares", "", fmv], ["Less what you paid", "", -price], ["Gap on these shares", "", gap]]
        .concat(og ? [["Other gaps this year", "", og]] : []).concat([["Taxable under section 92(2)(m)", rel ? "From a relative or exempt occasion" : (taxed ? "Over " + M(LIM) + ": all of it" : "Not over " + M(LIM)), taxable],
          ["Your cost for a later sale", taxed ? "The value taxed" : "What you paid", cost]]),
      n: { per: Math.round(Math.max(0, per) * 100) / 100, fmv: fmv, gap: gap, taxable: taxable, tax: tax == null ? -1 : tax, cost: cost, A: Math.round(A), L: Math.round(L), year: yn },
      text: "Unlisted shares: fair market value " + rs(Math.max(0, per)) + " a share, " + M(fmv) + " in all; taxable gap " + M(taxable) + (tax != null ? ", extra tax " + M(tax) : "") + ".",
      csv: [["Item", "Amount"], ["A", Math.round(A)], ["B", B], ["C", Cv], ["D", D], ["L", Math.round(L)], ["Value a share", Math.round(Math.max(0, per) * 100) / 100], ["Value of your shares", fmv], ["Paid", price], ["Taxable", taxable], ["Extra tax", tax == null ? "" : tax]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

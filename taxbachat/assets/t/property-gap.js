/* Property deal value gap checker: land or building sold below its stamp duty value (circle rate).
   Seller: section 78(1)(b) (old 50C) or 53(2) for stock (old 43CA): the stamp duty value is the sale price if it is more
   than (100 + margin_pct)% of the price. Buyer: section 92(2)(m)(ii)(B) (old 56(2)(x)): the whole gap is income if it is
   more than the higher of `floor` and pct_buyer% of the price. Agreement-date value: sections 78(1)(a), 53(3)-(4), 92(4)(a).
   The tolerances come from the page data (tools/property_gap.py GAP_RULES). The buyer's extra tax is TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money;
  var CAP = 1e15;   // beyond this, figures lose precision; ask for a real amount

  function extraTax(regime, inc, add) {
    var a = TB.tax.compute({ regime: regime, other: inc + add, salary: 0 });
    var b = TB.tax.compute({ regime: regime, other: inc, salary: 0 });
    return Math.max(0, Math.round(a.total - b.total));
  }

  // Registered as TB.calc["property-deal-value-gap-checker"]; the form is wired only on its own page, so the property
  // buyer checklist can load this script and use the same tests.
  var cfg = {
    calc: function (v) {
      var D = T.data() || {}, PCT = D.margin_pct, FLOOR = D.floor, BPCT = D.pct_buyer;
      var price = v.price > 0 ? v.price : 0, reg = v.sdvreg > 0 ? v.sdvreg : 0, agr = v.sdvagr > 0 ? v.sdvagr : 0;
      if (!price) return { empty: true, emptySub: "Enter the agreed price to start." };
      if (!reg) return { empty: true, emptySub: "Enter the stamp duty value on the registration date." };
      if (price > CAP || reg > CAP || agr > CAP) return { empty: true, emptySub: "That amount is too large to work with. Check the figures." };
      var seller = v.side !== "buyer", stock = v.held === "stock";

      // Which stamp duty value applies.
      var useAgr = !!(v.early && v.bank && agr), sdv = useAgr ? agr : reg;
      var notes = [];
      if (v.early && v.bank && !agr) notes.push("You ticked both agreement boxes: enter the stamp duty value on the agreement date to use it.");
      if (agr && !useAgr) notes.push("The agreement-date value is not used: that needs the agreement signed before registration <b>and</b> part of the price paid by account-payee cheque, draft or bank transfer on or before the agreement date.");
      var which = useAgr ? "on the agreement date" : "on the registration date";
      var gap = Math.max(0, sdv - price);
      var work = [["Stamp duty value used", useAgr ? "On the agreement date: signed earlier, part paid through a bank" : "On the registration date", sdv],
                  ["Agreed price", "", price]];
      var n = { sdv: sdv, agr: useAgr ? 1 : 0, gap: gap };

      if (seller) {
        // More than (100 + PCT)% of the price, worked in whole rupees x 100 to avoid rounding at the edge.
        var limit = price * (100 + PCT) / 100, deemed = sdv * 100 > price * (100 + PCT);
        var full = deemed ? sdv : price, safe = Math.ceil(sdv * 100 / (100 + PCT));
        var sec = stock ? "section 53 (the old 43CA)" : "section 78 (the old 50C)";
        n.deemed = deemed ? 1 : 0; n.full = full; n.limit = Math.round(limit); n.safe = safe; n.extra = full - price;
        work.push([(100 + PCT) + "% of the price", "The price plus " + PCT + "%", Math.round(limit)]);
        work.push([stock ? "Sale value for business profit" : "Sale value for capital gains",
                   deemed ? "Stamp duty value is above " + (100 + PCT) + "% of the price, so it counts in full" : "Stamp duty value is within " + (100 + PCT) + "% of the price, so the price counts", full]);
        var r = {
          n: n, work: work, notes: notes,
          rows: [["Agreed price", price], ["Stamp duty value " + which, sdv], [(100 + PCT) + "% of the price", Math.round(limit)],
                 [stock ? "Sale value for your business profit" : "Sale value for capital gains", full],
                 deemed ? ["Added to your sale value", full - price] : null,
                 ["Lowest price that keeps the deal within the margin", safe]]
        };
        if (deemed) {
          r.verdict = "Your sale value is the stamp duty value: <em>" + M(sdv) + "</em>";
          r.sub = "It is more than " + (100 + PCT) + "% of your " + M(price) + " price, so " + M(sdv - price) + " more is counted under " + sec + ".";
          r.hint = "<b>Disagree with the value?</b> If the stamp duty value is above the market value, you can ask the officer to refer it to a Valuation Officer (section 78(2)). If the officer’s value is higher, the stamp duty value still applies.";
        } else {
          r.verdict = "Your agreed price counts: <em>" + M(price) + "</em>";
          r.sub = sdv > price ? "The stamp duty value of " + M(sdv) + " is within " + (100 + PCT) + "% of the price, so " + sec + " does not change it."
                              : "The stamp duty value is not above the price, so " + sec + " does not apply.";
        }
        if (!stock) notes.push("Work out the gain on this sale value with the <a href=\"/taxbachat/property-capital-gains-calculator/\">property capital gains calculator</a>.");
        else notes.push("For a builder or dealer the sale value goes into business profit, not capital gains.");
        if (useAgr && agr > reg) notes.push("The agreement-date value is higher than the registration-date value here. Section 78(1)(a) says the agreement-date value “may be taken”; whether the seller can keep the lower one is not settled on this page, so ask a chartered accountant.");
        return r;
      }

      // Buyer.
      var thr = Math.max(FLOOR, price * BPCT / 100), taxed = !v.rel && gap > thr, inc = taxed ? gap : 0;
      n.thr = Math.round(thr); n.taxed = taxed ? 1 : 0; n.income = inc; n.cost = taxed ? sdv : price;
      work.push(["Gap", "Stamp duty value less the price", gap]);
      work.push(["Threshold", "The higher of " + M(FLOOR) + " and " + BPCT + "% of the price", Math.round(thr)]);
      var rows = [["Agreed price", price], ["Stamp duty value " + which, sdv], ["Gap", gap], ["Threshold", Math.round(thr)],
                  ["Income from other sources", inc]];
      var out = { n: n, work: work, notes: notes, rows: rows };
      if (v.rel) {
        out.verdict = "Nothing to declare: <em>a purchase from a relative is outside the rule</em>";
        out.sub = "Section 92(3) keeps property from a relative, on marriage or by will or inheritance out of section 92(2)(m).";
        n.cost = price;
        return out;
      }
      if (!taxed) {
        out.verdict = gap > 0 ? "Nothing to declare: the gap of <em>" + M(gap) + "</em> is within the limit" : "Nothing to declare: <em>no gap</em>";
        out.sub = gap > 0 ? "It is not more than " + M(Math.round(thr)) + ", the higher of " + M(FLOOR) + " and " + BPCT + "% of the price." : "The stamp duty value is not above the price you paid.";
        work.push(["Income from other sources", "Gap not more than the threshold", 0]);
        return out;
      }
      work.push(["Income from other sources", "The whole gap, because it is more than the threshold", inc]);
      var tax = extraTax(v.regime === "old" ? "old" : "new", v.inc > 0 && v.inc <= CAP ? v.inc : 0, inc);
      n.tax = tax;
      rows.push(["Estimated extra tax, with cess", tax]);
      work.push(["Estimated extra tax", "Tax on your other income with the gap, less tax without it, " + (v.regime === "old" ? "old" : "new") + " regime", tax]);
      out.verdict = "Income to declare: <em>" + M(inc) + "</em>";
      out.sub = "The whole gap is income from other sources under section 92(2)(m) (the old 56(2)(x)), because it is more than " + M(Math.round(thr)) + ".";
      out.hint = "<b>Your cost goes up too.</b> When you sell this property later, its cost is the " + M(sdv) + " taxed here, not the " + M(price) + " you paid (section 73(1), Table, serial number 17).";
      notes.push("The extra tax is an estimate at slab rates for someone under 60, from the other income you entered.");
      return out;
    }
  };
  TB.calc["property-deal-value-gap-checker"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "property-deal-value-gap-checker") TB.tool(cfg);
})();

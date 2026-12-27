/* Private company shares sold below value (tools/unquoted_floor.py): Income-tax Act, 2025, section 79 (the fair market value
   counts as the seller's price, for section 72) and section 92(2)(m)(iii) (the buyer's gap is income if the year's gaps are over
   TB.tax.L.giftFree). Section 73(1) Table item 17: the buyer's later cost. Tax: TB.prop.extra (prop-lib.js, TB.tax.compute). */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, pos = P.pos, LIM = TB.tax.L.giftFree, CAP = 1e13;

  P.add("unquoted-share-sale-value-floor", {
    calc: function (v) {
      var given = v._given || {}, need = [], fail = function (s) { return { empty: true, emptySub: s }; };
      if (!(v.shares > 0)) need.push("the number of shares");
      if (!(v.fvps > 0)) need.push("the fair market value of one share");
      if (!(v.price > 0)) need.push("the price for all the shares");
      if (!P.valid(v.bdate)) need.push("the date you got the shares");
      if (!P.valid(v.sdate)) need.push("the date of the sale");
      if (!(v.cost > 0) && !given.cost) need.push("what they cost you (0 if nothing)");
      if (need.length) return fail("Enter " + need.join(", ") + "." + (v.shares > 0 && !(v.price > 0) ? " Giving shares away for nothing is a gift, not a sale." : ""));
      if (v.sdate < v.bdate) return fail("Enter a sale date after the date you got the shares.");
      if (P.yearName(P.fy(v.sdate)) !== TB.tax.YEAR) return fail("Enter a sale date in tax year " + TB.tax.YEAR + ". This page uses that year’s rates.");
      var price = Math.round(v.price), fmv = Math.round(v.shares * v.fvps), cost = Math.round(pos(v.cost)), sell = Math.round(pos(v.tcost));
      if (Math.max(price, fmv, cost, sell) > CAP) return fail("Enter smaller amounts. One of these is too large to work with.");

      // Seller: section 79
      var floor = fmv > price, full = floor ? fmv : price, lt = P.longer(v.bdate, v.sdate, 24);
      var gain = full - cost - sell, gain0 = price - cost - sell, base = P.income(v, TB.tax.YEAR);
      var taxOn = function (g) { return g > 0 ? P.extra(base, lt ? { ltcg112: g } : { other: g }).tax : 0; };
      var sTax = taxOn(gain), sTax0 = taxOn(gain0), sExtra = sTax - sTax0;

      // Buyer: section 92(2)(m)(iii); the test is on the year's total gap
      var who = v.buyer || "oth", rel = who === "sp" || who === "rel", ent = who === "ent";
      var gap = Math.max(0, fmv - price), og = pos(v.og), hit = !rel && gap > 0 && gap + og > LIM;
      var before = og > LIM ? og : 0, inc = hit ? gap + og - before : 0, bTax = 0;
      if (hit && !ent) bTax = P.extra(P.income({ salary: v.bsal, other: pos(v.binc) + before, regime: v.breg, ded: v.bded }, TB.tax.YEAR), { other: inc }).tax;
      var bCost = hit ? fmv : price, both = sTax + bTax, safe = Math.max(0, fmv - Math.max(0, LIM - og));

      var gl = function (g) { return g < 0 ? "a loss of " + M(-g) : "a gain of " + M(g); };
      var verdict, sub, hint = [], notes = [], todo = [];
      if (!floor) {
        verdict = "Your price counts: tax of <em>" + M(sTax) + "</em>";
        sub = "The price is not below the fair market value, so neither rule applies. You have " + gl(gain) + ".";
      } else {
        verdict = "You are taxed as if you got <em>" + M(fmv) + "</em>";
        sub = "Your price is " + M(gap) + " below the fair market value. Seller’s tax: " + M(sTax) + ". " +
          (rel ? "The buyer is a relative, so the buyer pays none on the gap." : !hit ? "The buyer’s gap is within " + M(LIM) + ", so the buyer pays none on it." : ent ? "The buyer also has income of " + M(inc) + "." : "Buyer’s tax: " + M(bTax) + ".");
        if (hit) hint.push("<b>The same gap counts twice.</b> It raises your gain and it is also the buyer’s income. At a price of " + M(Math.ceil(safe)) + " or more, the buyer has no income from this sale, but your gain is still worked out on " + M(fmv) + ".");
        else if (rel) hint.push("<b>A relative is let off, you are not.</b> The exception for relatives is only in the buyer’s rule.");
      }
      if (who === "sp") notes.push("Shares sold too cheaply to a husband, wife or son’s wife: later income from them can be added to yours (section 99(1)). A minor child’s income is generally added to a parent’s.");
      if (ent && hit) notes.push("Tax for a firm, LLP or company buyer is not worked out here, only its income.");
      if (inc > gap) notes.push("The buyer’s other gaps of " + M(og) + " were tax-free until this purchase took the year’s total over " + M(LIM) + ". They are now income too.");
      if (gain < 0) notes.push("A " + (lt ? "long-term loss can be set off only against long-term gains" : "short-term loss can be set off against any capital gain") + ". It is not used in the tax here.");
      if (v.res === "nr") notes.push("You are a non-resident: the buyer may have to deduct TDS, and shares bought in foreign currency have their own way of working out the gain. A tax treaty may also matter.");
      if (v.bdate < "2001-04-01") notes.push("For shares you got before 1 April 2001, you may be able to use their value on that date as the cost. Enter that value if it is higher.");

      var how = lt ? "Long-term, held over 24 months" : "Short-term, held 24 months or less";
      var rows = [["Price that counts for the seller", full], [gain < 0 ? "Seller’s loss" : "Seller’s gain", Math.abs(gain)], ["Seller’s tax", sTax], ["Of that, tax because of the value rule", sExtra], ["Buyer’s income from the gap", inc]];
      if (!ent) rows.push(["Buyer’s tax", bTax], ["Both taxes together", both]);
      rows.push(["Buyer’s cost for a later sale", bCost]);
      var head = ["", "On your price", "By the rules"];
      var trows = [["Seller’s price", M(price), M(full)], ["Seller’s gain or loss", (gain0 < 0 ? "Loss of " : "") + M(Math.abs(gain0)), (gain < 0 ? "Loss of " : "") + M(Math.abs(gain))], ["Seller’s tax", M(sTax0), M(sTax)],
        ["Buyer’s income", M(0), M(inc)], ["Buyer’s tax", M(0), ent && hit ? "Not worked out" : M(bTax)]].map(function (c) { return { cls: "", cells: c }; });
      var work = [["Fair market value", v.shares.toLocaleString("en-IN") + " shares × the value of one", fmv], ["Price that counts", floor ? "The fair market value, as it is higher (section 79)" : "Your price, as it is not lower", full], ["Cost", "What you paid", -cost]];
      if (sell) work.push(["Selling costs", "", -sell]);
      work.push([gain < 0 ? "Seller’s loss" : "Seller’s gain", how, gain], ["Seller’s tax", lt ? "Long-term rate, with cess" : "At slab rates, with cess", sTax],
        ["Buyer’s gap", "Fair market value less the price", gap], ["Buyer’s income", rel ? "A relative: not taxed (section 92(3))" : hit ? "The year’s gaps are over " + M(LIM) + ", so all of it" : "Not over " + M(LIM) + " for the year", inc]);
      if (!ent) work.push(["Buyer’s tax", "At slab rates, with cess", bTax]);

      if (floor) todo.push("Use " + M(fmv) + " as the sale value in your capital gains schedule, not the price you got.");
      if (hit) todo.push("Tell the buyer to show " + M(inc) + " as income from other sources, and to plan advance tax for it.");
      if (hit) todo.push("The buyer should keep the working: the cost for a later sale is " + M(bCost) + ".");
      todo.push("Keep the valuation, the company’s balance sheet, the share transfer form and the bank entry.");
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: trows }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { fmv: fmv, full: full, gain: gain, lt: lt ? 1 : 0, tax: sTax, tax0: sTax0, extra: sExtra, gap: gap, inc: inc, btax: bTax, both: both, bcost: bCost },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: [["Item", "Value"]].concat(rows, [head], trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();

/* Crypto gift and swap checker (tools/crypto_gift_swap.py). Two charges kept apart. (1) A virtual digital asset received
   free is "property" (Income-tax Act, 2025, section 92(5)(f)(x)): from a non-relative, the whole aggregate value is income
   from other sources once all such property passes TB.tax.L.giftFree. (2) A swap or a sale is a transfer: value got less
   cost, each on its own, at the flat rate in section 194(1) (Table: Sl. No. 4); losses are dropped. Cost of a taxed gift is the
   value taxed (section 73, Sl. No. 17), of an exempt one the giver's cost (Sl. No. 1). Tax comes from TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money, LIM = TB.tax.L.giftFree, YEAR = TB.tax.YEAR, SLUG = "crypto-gift-and-swap-checker";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var EV = { gift: "Gift received", swap: "Swap", sell: "Sale for money" };

  function calc(v) {
    var given = v._given || {}, none = { giftTaxed: 0, gains: 0, losses: 0, total: 0 };
    var ev = T.list(v, "ev").map(function (r) {
      return { no: r._i, k: EV[r.et] ? r.et : "gift", who: r.ew || "fr", val: pos(r.ev), cost: pos(r.ec), had: !!given["ec_" + r._i] };
    }).filter(function (r) { return r.val || (r.k !== "gift" && r.cost); });
    if (!ev.length) return { empty: true, emptySub: "Enter the value in rupees of the coin you were given, or got in a swap.", n: none };
    var bad = ev.filter(function (r) { return !r.val; })[0];
    if (bad) return { empty: true, emptySub: "Enter the value of what you got in the swap or sale, in rupees on that day.", n: none };

    var oth = pos(v.oth), gifts = 0, exempt = 0, gains = 0, losses = 0, got = 0, nocost = 0;
    ev.forEach(function (r) {
      if (r.k === "gift") { if (r.who === "fr") gifts += r.val; else exempt += r.val; return; }
      r.d = r.val - r.cost; got += r.val;
      if (!r.had) nocost++;
      if (r.d > 0) gains += r.d; else losses -= r.d;
    });
    var over = gifts > 0 && gifts + oth > LIM, giftTaxed = over ? gifts : 0, othTaxed = over ? oth : 0;

    var base = { regime: v.reg === "old" ? "old" : "new", year: YEAR, other: pos(v.inc), std: 0 };
    var tax = function (more, vda) { return TB.tax.compute(Object.assign({}, base, { other: base.other + more, vda: vda })).total; };
    var t0 = tax(0, 0), t1 = tax(giftTaxed + othTaxed, 0), t2 = tax(giftTaxed + othTaxed, gains), tGift = t1 - t0, tVda = t2 - t1, total = t2 - t0;
    var flat = Math.round(gains * RATE * (1 + TB.tax.L.cess));
    var thr = v.thr === "biz" ? 10000 : 50000, est = got > thr ? Math.round(got / 100) : 0, tds = given.tds ? pos(v.tds) : est;

    var rows = [], work = [];
    ev.forEach(function (r, i) {
      var nm = (i + 1) + ". " + EV[r.k];
      if (r.k === "gift") {
        var tx = r.who === "fr" && over;
        rows.push({ cls: tx ? "hi" : "", cells: [nm, "Other sources", tx ? r.val : 0, tx ? M(r.val) : "Giver’s cost"] });
        work.push([nm, r.who === "fr" ? (over ? "From a non-relative, and the year’s total is over " + M(LIM) + ": all of it is taxed" : "From a non-relative, but the year’s total is " + M(gifts + oth) + ", not over " + M(LIM))
          : r.who === "rel" ? "From a relative: exempt" : r.who === "wed" ? "On your marriage: exempt" : "Will or inheritance: exempt", tx ? r.val : 0]);
      } else {
        rows.push({ cls: r.d > 0 ? "hi" : "mu", cells: [nm, "Flat rate", Math.max(0, r.d), r.k === "swap" ? M(r.val) : "Not needed"] });
        work.push([nm, "Got " + M(r.val) + " less cost " + M(r.cost) + (r.d < 0 ? ": a loss, not used" : ""), r.d]);
      }
    });
    if (othTaxed) work.push(["Other free gifts from non-relatives", "Same yearly total, so taxed too", othTaxed]);
    if (giftTaxed) work.push(["Tax on the gifts", "At your slab rates", tGift]);
    if (gains) work.push(["Tax on the swaps and sales", "Flat " + Math.round(RATE * 100) + "%, with surcharge and cess", tVda]);

    var hint = [], notes = [];
    if (losses) hint.push("<b>" + M(losses) + " of loss is not used.</b> A crypto loss cannot reduce another crypto gain, the gift income or anything else, and does not carry forward.");
    if (nocost) hint.push("<b>No cost entered for " + (nocost === 1 ? "one swap or sale" : nocost + " swaps or sales") + ".</b> The page took it as nil, so the whole value is taxed. For a gifted coin, use the value already taxed, or the giver’s cost if the gift was not taxed.");
    if (gifts && !over) hint.push("<b>Room left: " + M(LIM - gifts - oth) + ".</b> One more rupee than that this year, in crypto, shares, gold or art from non-relatives, makes the whole total taxable.");
    if (tVda > flat + 2) notes.push("The gain costs more than the flat rate here because it also lifts your total income past the limit for the rebate or into a surcharge band.");
    if (got) notes.push(given.tds ? "TDS is the figure you entered. Match it with Form 26AS or your AIS."
      : est ? "TDS is a rough 1% of what you got in swaps and sales. The limit is tested for each payer, so the real figure can differ. Use your AIS."
        : "Swaps and sales are within " + M(thr) + ", so TDS may not have been cut. The gain is taxed all the same.");
    if (ev.some(function (r) { return r.k === "swap"; })) notes.push("In a swap with no cash, each side gives up a coin, so each has a transfer to work out. Tax at source has to be paid before the coin is released; an exchange usually handles it.");
    if (gifts || exempt) notes.push("No TDS is due on a true gift: nothing is paid for it.");

    var parts = [];
    if (giftTaxed) parts.push(M(tGift) + " on the gift" + (othTaxed ? "s, other property included" : "") + ", as income from other sources");
    if (gains) parts.push(M(tVda) + " on a gain of " + M(gains) + ", at the flat crypto rate");
    var nx = [["crypto-tax-calculator", "Many trades, staking or mining? The crypto tax calculator"]];
    if (gifts || exempt) nx.unshift(["gift-year-meter", "Other gifts this year? Keep a running total"]);
    if (total - tds > 0) nx.push(["advance-tax-calculator", "Check whether advance tax is due"]);
    var net = total - tds, head = ["Event", "Taxed as", "Income", "New cost"];
    return {
      verdict: total ? "<em>" + M(total) + "</em> of tax on these events" : giftTaxed || gains ? "Taxable, but <em>no more tax</em> on this income" : "<em>No tax</em> on these events",
      sub: parts.length ? parts.join("; ") + "." : losses && !gifts && !exempt ? "You made a loss. It brings no tax, and no relief either." : "The gift is not taxed when you get it. A later swap or sale is.",
      table: { head: head, rows: rows },
      rows: [["Gift income", giftTaxed + othTaxed], ["Tax on it, slab rates", tGift], ["Crypto gains", gains], ["Tax on them, flat rate", tVda], ["Total extra tax", total]].concat(tds ? [["TDS credit", -tds], [net >= 0 ? "Left to pay" : "Refund or set against other tax", Math.abs(net)]] : []),
      hint: hint.join("<br>"), work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li><a href=\"../" + x[0] + "/\">" + x[1] + "</a></li>"; }).join("") + "</ul></div>",
      n: { giftTaxed: giftTaxed, othTaxed: othTaxed, exempt: exempt, gains: gains, losses: losses, tGift: tGift, tVda: tVda, total: total, tds: tds, net: net },
      text: "Crypto gifts and swaps in " + YEAR + ": " + M(total) + " of tax (" + M(tGift) + " on gifts, " + M(tVda) + " on gains).",
      csv: [head].concat(rows.map(function (r) { return r.cells; }), [[], ["Tax on gifts", "", tGift], ["Tax on gains", "", tVda], ["Total", "", total]])
    };
  }
  var RATE = TB.tax.SPECIAL.filter(function (s) { return s.key === "vda" || s[0] === "vda"; }).map(function (s) { return s.rate || s[1]; })[0];
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

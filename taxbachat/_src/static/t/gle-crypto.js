/* Crypto tax calculator: gains on virtual digital assets are taxed at a flat 30% (115BBH in the 1961 Act) with only
   the cost of buying deducted; a loss on one trade cannot be set off against anything, not even another crypto gain,
   and is not carried forward. Income from staking, mining and airdrops, and big gifts from non-relatives, are taxed at
   slab rates. 1% TDS on transfers is a credit. Tax itself comes from TB.tax.compute via TB.gle. */
(function () {
  var T = TB.T, G = TB.gle, M = G.M;
  var GIFT_LIMIT = 50000;

  // round-96 F40: the first question is written in English only, so a page in another language shows every box, as before.
  var ASK = /^en/i.test(document.documentElement.lang || "en");
  var WANT = { gift: "Enter the value of the crypto you were given, on the day you got it.", earn: "Enter the value of what you earned, on the day you got it.",
    swap: "Enter what you paid for the old coin, and what the new coin was worth on the day of the swap." };

  TB.tool({
    render: function (r, v) {
      if (ASK) G.only(v.did, { gift: ["gifts", "salary"], earn: ["stake", "salary"] });
      else { var a = document.getElementById("ge-ask"); if (a) a.hidden = true; }
    },
    calc: function (v) {
      var rows = [], sells = 0, gains = 0, losses = 0, costs = 0, sfees = 0;
      T.list(v, "trades").forEach(function (r) {
        var buy = G.pos(r.buy), sell = G.pos(r.sell), bf = G.pos(r.bfee), sf = G.pos(r.sfee);
        if (!buy && !sell) return;
        var cost = buy + bf, d = sell - cost;
        rows.push({ name: String(r.asset || "").trim() || "Trade " + r._i, buy: buy, sell: sell, bf: bf, sf: sf, cost: cost, d: d });
        sells += sell; costs += cost; sfees += sf;
        if (d > 0) gains += d; else losses -= d;
      });
      var stake = G.pos(v.stake), gifts = G.pos(v.gifts);
      var giftTax = gifts > GIFT_LIMIT ? gifts : 0;
      var recv = stake + giftTax;
      if (!rows.length && !recv) {
        return { empty: true, emptySub: gifts && !stake ? "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax." :
          ASK && WANT[v.did] ? WANT[v.did] : "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income." };
      }
      var b = G.base(v);
      var t0 = G.tax(b, {}).total, tV = G.tax(b, { vda: gains }).total, tAll = G.tax(b, { vda: gains, other: recv }).total;
      var vdaTax = tV - t0, recvTax = tAll - tV, total = tAll - t0;
      // What the same trades would cost if a loss could be set off against a gain (it can't): shown to explain the rule.
      var netOk = Math.max(0, gains - losses), ifSetOff = G.tax(b, { vda: netOk }).total - t0;
      var wasted = gains && losses ? vdaTax - ifSetOff : 0;
      var thr = +v.thr === 10000 ? 10000 : 50000;
      var tdsEst = sells > thr ? Math.round(sells * 0.01) : 0;
      var given = v._given && v._given.tds, tds = given ? G.pos(v.tds) : tdsEst;
      var net = total - tds;

      var work = [];
      rows.forEach(function (r) {
        work.push([r.name + ": sold for " + M(r.sell) + " less cost " + M(r.cost), r.bf ? "Cost is what you paid " + M(r.buy) + " plus " + M(r.bf) + " fee on buying" : "Cost is what you paid. Nothing else is deducted",
          r.d]);
      });
      work.push(["Gains that are taxed", "Every trade that made money, added up. A trade that lost counts as nil", gains]);
      if (losses) work.push(["Losses ignored", "They can’t be set off against any gain or carried forward", -losses]);
      work.push(["Tax on the gains at 30%", "Flat rate, no slab, no exemption, no rebate", vdaTax]);
      if (recvTax) work.push(["Tax on staking, mining, airdrops and gifts", "Added to your other income and taxed at your slab rate", recvTax]);
      work.push(["Total extra tax", "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)", total]);
      if (tds) work.push([given ? "Less TDS deducted (from your statement)" : "Less 1% TDS (estimated)", given ? "As shown in Form 26AS or your AIS" : "1% of what you sold for, once sales cross " + M(thr) + " a year", -tds]);
      work.push([net >= 0 ? "Left to pay" : "Refund due", "", Math.abs(net)]);

      var hint = "";
      if (gains && losses) hint = "<b>Losses don’t offset gains.</b> You pay 30% on " + M(gains) + " of gains although you lost " + M(losses) +
        " on other trades. If losses could be set off you would pay " + M(ifSetOff) + "; the rule costs you " + M(wasted) + ".";
      else if (losses && !gains) hint = "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.";
      var notes = ["Fees you paid on selling, " + (sfees ? M(sfees) + " here, " : "") + "are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.",
        "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough."];
      if (gifts && !giftTax) notes.push("Gifts of " + M(gifts) + " in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax. Crypto counts as other property: add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit. Gifts from relatives are never taxed.");
      var verdict = !rows.length ? "Tax on your crypto income: <em>" + M(total) + "</em>" : total ? "Tax on your crypto: <em>" + M(total) + "</em>" : "No tax on your crypto this year";
      return {
        verdict: verdict,
        sub: rows.length ? "Taxed gains of " + M(gains) + " at 30%" + (recv ? ", plus " + M(recv) + " of staking, mining, airdrops or gifts at your slab rate" : "") + ". " +
          (tds ? (net >= 0 ? "After TDS of " + M(tds) + " you pay " + M(net) + "." : "TDS of " + M(tds) + " is more than the tax: expect a refund of " + M(-net) + ".") : "") : "Taxed at your slab rate, not 30%.",
        table: rows.length ? { head: ["Trade", "Cost", "Sold for", "Gain or loss", "Tax at 30%"], rows: rows.map(function (r) {
          return { cls: r.d < 0 ? "mu" : "", cells: [r.name, r.cost, r.sell, r.d, r.d > 0 ? Math.round(r.d * 0.3) : 0] };
        }), foot: ["Taxed gains", costs, sells, gains, Math.round(gains * 0.3)] } : null,
        rows: [["Tax on gains", vdaTax], recvTax ? ["Tax on staking, mining, airdrops, gifts", recvTax] : null, ["Total extra tax", total],
          tds ? ["TDS credit", -tds] : null, [net >= 0 ? "Left to pay" : "Refund", Math.abs(net)]],
        hint: hint, work: work, notes: notes,
        n: { gains: gains, losses: losses, vdaTax: vdaTax, recv: recv, recvTax: recvTax, total: total, tds: tds, net: net, sells: sells, wasted: wasted },
        share: "My crypto tax for 2026-27: " + M(total) + " (30% on " + M(gains) + " of gains).",
        csv: [["Trade", "Cost", "Sold for", "Gain or loss"]].concat(rows.map(function (r) { return [r.name, r.cost, r.sell, r.d]; }))
      };
    }
  });
})();

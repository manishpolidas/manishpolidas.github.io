/* Share buyback tax calculator: money from a listed company's buyback, taxed as a capital gain from 2026-27,
   with the ₹1.25 lakh exemption shared with other gains, and a comparison with selling the same shares on the market. */
(function () {
  var T = TB.T, Q = TB.eq;
  var START = "2026-04-01";   // buybacks from this date are capital gains (section 69 of the Income-tax Act, 2025, as substituted)

  // Tax on a gain: long-term at the 112A rate over what is left of the yearly exemption, short-term at the 111A rate,
  // then cess. Rates, exemption and cess from tax.js (Q.SP, Q.EXEMPT, TB.tax.L.cess).
  var CESS = TB.tax.L.cess;
  function taxOn(gain, long, othLT) {
    var free = 0, taxable = 0, rate = long ? Q.SP.ltcg112a : Q.SP.stcg111a;
    if (gain > 0) {
      if (long) { free = Math.min(gain, Math.max(0, Q.EXEMPT - Q.pos(othLT))); taxable = gain - free; }
      else taxable = gain;
    }
    var base = taxable * rate, cess = base * CESS;
    return { gain: gain, free: free, taxable: taxable, rate: rate, base: base, cess: cess, tax: Math.round(base + cess) };
  }

  TB.tool({
    calc: function (v) {
      var T0 = v.promo;
      if (T0) {
        return { verdict: "Promoter rules are different", sub: "The Finance Act, 2026 has extra rules for promoters who tender shares in a buyback. " +
          "On top of the normal tax on the gain, a promoter that is a domestic company pays 2% on short-term and 9.5% on long-term gains; any other promoter pays 10% and 17.5% (section 69(2)). No figure is worked out here: check with a chartered accountant.",
          rows: [], work: [], notes: [], n: { promoter: 1 } };
      }
      if (!Q.valid(v.bd)) return { empty: true, emptySub: "Enter the date of the buyback, the shares and the prices." };
      if (Q.before(v.bd, START)) return { empty: true, emptySub: "Earlier buybacks were taxed differently; this calculator is for 2026-27 onwards (buybacks from 1 April 2026). Please check the rules for the year of your buyback." };
      if (!Q.valid(v.pd)) return { empty: true, emptySub: "Enter the date you bought the shares, to see whether the gain is short or long term." };
      if (!(v.tn > 0)) return { empty: true, emptySub: "Enter the number of shares you tendered." };
      if (!v._given.bpx) return { empty: true, emptySub: "Enter the buyback price a share." };
      if (!v._given.cps) return { empty: true, emptySub: "Enter what each share cost you. 0 for bonus shares." };
      if (Q.day(v.bd) < Q.day(v.pd)) return { empty: true, emptySub: "The buyback date is before the purchase date. Check the two dates." };
      var acc = v._given.ac ? v.ac : v.tn;
      if (acc > v.tn) return { empty: true, emptySub: "The shares accepted cannot be more than the shares tendered." };
      if (!(acc > 0)) return { empty: true, emptySub: "No shares were accepted, so there is no buyback money and no tax." };

      var long = Q.isLong(v.pd, v.bd, 12), held = Q.held(v.pd, v.bd);
      var proceeds = acc * v.bpx, cost = acc * v.cps, gain = proceeds - cost;
      var t = taxOn(gain, long, v.oth_lt), net = proceeds - t.tax;
      var left = v.tn - acc, label = long ? "Long-term, " + Q.pc(Q.SP.ltcg112a) + " over " + Q.exL() : "Short-term, " + Q.pc(Q.SP.stcg111a);

      var verdict, sub = [];
      if (gain < 0) {
        verdict = "A capital loss of <em>" + T.money(-gain) + "</em>, so no tax";
        sub.push(long ? "A long-term loss meets only long-term gains, and carries forward for 8 years if you file your return by the due date."
          : "A short-term loss can meet any capital gain, and carries forward for 8 years if you file your return by the due date.");
      } else if (t.tax > 0) {
        verdict = "Tax on this buyback: <em>" + T.money(t.tax) + "</em>";
        sub.push("That is " + T.pct(t.tax / gain, 1) + " of the " + T.money(gain) + " you gained.");
      } else {
        verdict = "<em>No tax</em> on this buyback";
        sub.push(gain === 0 ? "The buyback price equals your cost." : "A long-term gain within the " + Q.exL() + " a year that is tax-free for listed shares and equity funds.");
      }
      sub.push("Held " + held + ": " + (long ? "long-term" : "short-term") + ".");
      if (left > 0) sub.push(left + " of your tendered shares were not accepted and stay with you.");
      sub = sub.join(" ");

      var rows = [["Money received from the buyback", proceeds], ["What these shares cost you", -cost], ["Gain or loss", gain]];
      if (t.free) rows.push(["Of which tax-free, up to " + Q.exL() + " a year", -t.free]);
      rows.push(["Tax with " + Q.pc(CESS) + " cess", t.tax], ["Net money in your hand", net]);

      var work = [
        ["Money received", acc + " accepted shares × " + T.money(v.bpx), proceeds],
        ["Cost", acc + " × " + T.money(v.cps), -cost],
        ["Gain or loss", "Held " + held + " from " + Q.words(v.pd) + " to " + Q.words(v.bd) + ": " + (long ? "long-term (more than 12 months)" : "short-term (12 months or less)"), gain]
      ];
      if (gain > 0 && long) work.push(["Tax-free part", "The " + T.money(Q.EXEMPT) + " a year for long-term gains on listed shares and equity funds is shared with " + T.money(Q.pos(v.oth_lt)) + " of other gains you entered", -t.free]);
      if (gain > 0) work.push(["Tax at " + Q.rate(t.rate), T.money(t.taxable) + " × " + Q.rate(t.rate), t.base], ["Cess at " + Q.pc(CESS), "On the tax", t.cess]);
      work.push(["Net money", "Money received less tax", net]);

      var hint = [], n = { gain: gain, long: long ? 1 : 0, tax: t.tax, net: net, free: t.free, taxable: t.taxable, loss: gain < 0 ? -gain : 0, left: left };
      var out = { verdict: verdict, sub: sub, rows: rows, work: work, n: n };

      if (v.mk > 0) {
        var fee = v.fee || 0, mproceeds = acc * v.mk - fee, mgain = mproceeds - cost;
        var m = taxOn(mgain, long, v.oth_lt), mnet = mproceeds - m.tax, diff = net - mnet;
        out.table = { head: ["", "Tender in the buyback", "Sell on the market"],
          rows: [["Price a share", T.money(v.bpx), T.money(v.mk)], ["Money before tax", T.money(proceeds), T.money(mproceeds)],
            ["Gain or loss", T.money(gain), T.money(mgain)], ["Tax with cess", T.money(t.tax), T.money(m.tax)]],
          foot: ["Net money in your hand", T.money(net), T.money(mnet)] };
        hint.push(Math.abs(diff) < 1 ? "<b>The two come to the same money.</b>" :
          "<b>" + (diff > 0 ? "The buyback" : "A market sale") + " leaves " + T.money(Math.abs(diff)) + " more</b> on these " + acc + " shares, going by the prices you entered. Market prices move, and a buyback may take only part of what you tender.");
        work.push(["Sell on the market instead", acc + " × " + T.money(v.mk) + (fee ? " less " + T.money(fee) + " brokerage" : "") + ", the same cost and holding period; tax " + T.money(m.tax), mnet]);
        n.mgain = mgain; n.mtax = m.tax; n.mnet = mnet; n.diff = diff;
      }
      if (gain < 0) hint.push("A loss can lower tax on other gains: see the tax-loss harvesting calculator linked below.");
      if (hint.length) out.hint = hint.join("<br>");
      out.notes = ["Surcharge and the unused basic exemption are not included; they matter only at high or very low incomes. STT and other charges on the buyback are not deducted. Rates as on this site for 2026-27: " + Q.pc(Q.SP.stcg111a) + " short-term, " + Q.pc(Q.SP.ltcg112a) + " long-term over " + Q.exL() + " a year."];
      out.csv = [["Shares accepted", "Buyback price", "Cost a share", "Held", "Gain or loss", "Tax", "Net money"],
        [acc, v.bpx, v.cps, held, Math.round(gain), t.tax, Math.round(net)]];
      out.share = "Tax on my share buyback: " + T.money(t.tax) + " on a " + (gain < 0 ? "loss" : "gain") + " of " + T.money(Math.abs(gain)) + ".";
      return out;
    }
  });
})();

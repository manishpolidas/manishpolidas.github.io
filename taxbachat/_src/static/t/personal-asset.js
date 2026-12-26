/* Personal asset sale checker. Income-tax Act, 2025 (Gazette text):
   section 2(22): a capital asset is "property of any kind held by an assessee, whether or not connected with his business
   or profession" but "does not include— (i) any stock-in-trade ... (ii) personal effects"; Explanation (B): personal
   effects are "any movable property (including wearing apparel and furniture) held for personal use by the assessee or any
   family member dependent on him", but exclude jewellery (ornaments of gold, silver, platinum or other precious metal;
   precious or semi-precious stones, even set in furniture, utensils or clothes), archaeological collections, drawings,
   paintings, sculptures and any work of art.
   section 2(101)(a): short-term if held "for not more than twenty-four months"; 2(101)(c)(B)(I): the previous owner's
   period counts for an asset received under section 73(1) Table item 1 (gift, will, inheritance).
   section 73(1) Table item 1: previous owner's cost plus improvements; item 17: for a gift taxed under 92(2)(m), the value
   taxed. section 90(9)(a)-(b): held before 1 April 2001, cost or the fair market value on that date, at your option.
   Tax: the extra tax the gain adds (TB.prop.extra over TB.tax.compute); long-term at the ltcg112 rate of TB.tax.SPECIAL
   (section 197), short-term at slab rates. Needs cii.js and prop-lib.js. See tools/personal_asset_sale.py. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, D = T.data() || { items: [] };
  var I = {};
  D.items.forEach(function (x) { I[x.id] = x; });
  var Y2001 = "2001-04-01", FIRST = 2026, LT_MONTHS = 24;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var rate112 = (TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0] || {}).rate;
  var pct = function (r) { return (Math.round(r * 1000) / 10) + "%"; };

  // Whole months from a to b (ISO dates), counting a month only once its day is reached.
  function months(a0, b0) {
    var n = (+b0.slice(0, 4) - +a0.slice(0, 4)) * 12 + (+b0.slice(5, 7) - +a0.slice(5, 7));
    if (b0 < P.addMonths(a0, n)) n--;
    return Math.max(0, n);
  }
  function held(m) {
    var y = Math.floor(m / 12), r = m % 12;
    return (y ? y + (y === 1 ? " year" : " years") : "") + (y && r ? " " : "") + (r || !y ? r + (r === 1 ? " month" : " months") : "");
  }

  // Is it a capital asset? Returns { cap, kind, why, note, route }.
  function classify(v) {
    var it = I[v.item] || I.other || { id: "other", name: "the item", cls: "pe" }, use = v.use || "personal";
    var r = { item: it, use: use, cap: true, kind: "cap", why: "", notes: [] };
    if (use === "stock") {
      r.cap = false; r.kind = "stock";
      r.why = "Stock in trade is not a capital asset (section 2(22)(i)). The profit on selling it is business income, taxed with your other business profit, not as a capital gain.";
      return r;
    }
    if (use === "biz") {
      r.why = "Something used in your business or profession is not held for personal use, so it is not a personal effect; a capital asset is property held “whether or not connected with” your business (section 2(22)(a)).";
      if (v.dep) { r.kind = "dep"; r.why += " You claimed depreciation on it, so it is part of a block of assets and the depreciation rules decide the gain."; }
      return r;
    }
    if (it.cls === "jw") {
      r.why = it.id === "art" ? "Drawings, paintings, sculptures and any work of art are not personal effects, even if they hang in your home (section 2(22), Explanation (B))."
        : it.id === "arch" ? "Archaeological collections are not personal effects, even if kept at home (section 2(22), Explanation (B))."
        : it.id === "stone" ? "Precious and semi-precious stones are jewellery, even when set in furniture, utensils or clothes, and jewellery is not a personal effect (section 2(22), Explanation (B))."
        : "Ornaments of gold, silver, platinum or another precious metal are jewellery, with or without stones, and jewellery is not a personal effect even if you wear it (section 2(22), Explanation (B)).";
      return r;
    }
    if (it.cls === "bul") {
      r.why = "Coins and bars are not on the Act’s jewellery list, but they escape tax only if held for personal use, which is hard to show for bullion. This page treats them as a capital asset.";
      r.notes.push("Coins and bars: a grey area. Ask a chartered accountant if you think yours were held for personal use.");
      return r;
    }
    if (use === "invest") {
      r.why = "Personal effects are things held for personal use. Something kept as an investment or collection, and not used, is a capital asset (section 2(22)).";
      r.notes.push("Whether something was held for personal use is a question of fact. Keep anything that shows how it was used.");
      return r;
    }
    r.cap = false; r.kind = "pe";
    r.why = "Movable things held for personal use by you or a family member who depends on you are personal effects, and personal effects are not capital assets (section 2(22)(ii) and Explanation (B)).";
    if (it.id === "silver") r.notes.push("Silver articles that are not ornaments are personal effects on the Act’s words when used at home, but a large collection may be questioned. Any precious stones set in them are jewellery: their gain is taxed. Enter the stones alone as diamonds or stones to see it.");
    else r.notes.push("If precious or semi-precious stones are set in it or sewn into it, the stones are jewellery and their gain is taxed. Enter the stones alone as diamonds or stones to see it.");
    return r;
  }

  TB.tool({
    calc: function (v) {
      var c = classify(v), name = c.item.name.charAt(0).toLowerCase() + c.item.name.slice(1);
      if (!c.cap) {
        var out = {
          n: { cap: 0, stock: c.kind === "stock" ? 1 : 0, tax: 0 },
          notes: c.notes.slice()
        };
        if (c.kind === "stock") {
          out.verdict = "<em>Not a capital gain</em>: business income";
          out.sub = c.why;
          out.next = "<p class=\"nx\"><b>Next:</b> work out the tax on the year’s profit with the " + a("income-tax-calculator", "income tax calculator") + ".</p>";
        } else {
          out.verdict = "<em>Not a capital asset</em>: no capital gains tax on this sale";
          out.sub = c.why;
          out.notes.unshift("A loss on it does not count either: it cannot be set off or carried forward.");
          if (v.price > 0) out.rows = [["What you got", v.price], ["Capital gains tax on it", 0]];
        }
        out.work = [["Is it property you hold?", "Yes: " + name, ""], ["Is it a personal effect or stock in trade?", c.why, ""]];
        out.hint = "Information, not advice. The answer rests on how you said you held it.";
        out.text = T.strip(out.verdict) + ". " + c.why;
        return out;
      }
      if (c.kind === "dep") {
        return {
          verdict: "<em>A business asset</em>: the depreciation rules decide the gain",
          sub: c.why,
          n: { cap: 1, dep: 1, tax: 0 },
          next: "<p class=\"nx\"><b>Next:</b> use the " + a("business-asset-sale-calculator", "business asset sale calculator") + " for the block of assets.</p>",
          text: "A business asset you depreciated: the block-of-assets rules decide the gain."
        };
      }

      var need = [];
      if (!P.valid(v.bdate)) need.push(v.acq === "gift" ? "the date the previous owner got it" : v.acq === "taxed" ? "the date you received it" : "the date you bought it");
      if (!(v.cost > 0) && !(v.fmv01 > 0)) need.push(v.acq === "gift" ? "the previous owner’s cost" : v.acq === "taxed" ? "the value that was taxed" : "what it cost");
      if (!P.valid(v.sdate)) need.push("the date you sold it");
      if (!(v.price > 0)) need.push("what you got");
      if (need.length) return { empty: true, emptySub: "A capital asset: the gain is taxed. " + c.why + " Enter " + need.join(", ") + " to see the gain and tax." };
      if (v.sdate < v.bdate) return { empty: true, emptySub: "The sale date is before the date it was bought. Check both dates." };
      var sfy = P.fy(v.sdate);
      if (sfy < FIRST) return { empty: true, emptySub: "This page covers sales from 1 April 2026 (tax year 2026-27, under the Income-tax Act, 2025). For an earlier sale of gold or jewellery, see the gold tax calculator." };
      if (sfy > P.LATEST) return { empty: true, emptySub: "This page covers sales up to 31 March " + (P.LATEST + 1) + "." };
      var year = P.yearName(sfy);

      var paid = P.pos(v.cost), cost = paid, used01 = false, imp = P.pos(v.imp), sell = P.pos(v.scost);
      if (v.acq !== "taxed" && v.bdate < Y2001 && v.fmv01 > cost) { cost = v.fmv01; used01 = true; }
      var gain = v.price - cost - imp - sell;
      var m = months(v.bdate, v.sdate), lt = P.longer(v.bdate, v.sdate, LT_MONTHS);
      var holdTxt = "Held " + held(m) + (v.acq === "gift" ? ", counting the previous owner’s time" : "") + ": " + (lt ? "more than 24 months, so long-term" : "24 months or less, so short-term") + " (section 2(101)).";
      var notes = c.notes.slice();
      if (v.acq === "gift") notes.push("Gift, will or inheritance: the previous owner’s cost and holding period are yours (section 73(1), Table item 1, and section 2(101)(c)). If their cost can’t be found, the value on the day they got it is used.");
      if (v.acq === "taxed") notes.push("A gift taxed as your income when you got it: your cost is the value taxed (section 73(1), Table item 17), and the holding period here runs from the day you received it.");
      if (v.bdate < Y2001 && v.acq !== "taxed" && !used01) notes.push("Owned before 1 April 2001? Its value on that date can replace the cost if higher (section 90(9)): enter it in the 2001 box. Only improvements from that date count.");
      var work = [["Capital asset?", c.why, ""], ["What you got", "", v.price],
        [used01 ? "Cost: the 1 April 2001 value" : "Cost", used01 ? "Higher than the cost of " + M(paid) : v.acq === "gift" ? "The previous owner’s cost" : v.acq === "taxed" ? "The value taxed when you got it" : "What you paid", -cost]];
      if (imp) work.push(["Improvements", "", -imp]);
      if (sell) work.push(["Costs of selling", "", -sell]);
      work.push([gain < 0 ? "Loss" : "Gain", holdTxt, gain]);
      var out = { n: { cap: 1, gain: Math.round(gain), cost: cost, lt: lt ? 1 : 0, months: m, tax: 0 }, notes: notes };
      if (gain <= 0) {
        out.verdict = gain === 0 ? "A capital asset, but <em>no gain</em>: no tax" : "A capital asset with a <em>" + (lt ? "long-term" : "short-term") + " loss of " + M(-gain) + "</em>";
        out.sub = gain < 0 ? "A " + (lt ? "long-term loss can be set off against long-term gains only" : "short-term loss can be set off against any capital gain") + ", and carried forward 8 years if your return is filed on time." : holdTxt;
        out.work = work;
        out.rows = [["What you got", v.price], ["Cost and charges", cost + imp + sell], [gain < 0 ? "Loss" : "Gain", gain]];
        out.text = T.strip(out.verdict) + ".";
        return out;
      }
      var e = P.extra(P.income(v, year), lt ? { ltcg112: gain } : { other: gain }), tax = e.tax;
      out.n.tax = tax;
      out.verdict = "Taxed: <em>" + M(tax) + "</em> extra tax on a " + (lt ? "long-term" : "short-term") + " gain of " + M(gain);
      out.sub = c.why + " " + holdTxt + (lt ? " Taxed at " + pct(rate112) + " with no indexation (section 197)." : " Taxed at your slab rates.");
      work.push([lt ? "Tax at " + pct(rate112) : "Tax at slab rates", "Tax on your income with the gain, less tax without it, with cess", tax]);
      out.work = work;
      out.rows = [["What you got", v.price], ["Cost and charges", cost + imp + sell], [lt ? "Long-term gain" : "Short-term gain", gain], ["Extra tax, with cess", tax]];
      notes.push("The tax shown is the extra tax this sale adds to your other income in tax year " + year + ", with cess. Pay it as advance tax if it is due.");
      if (lt) notes.push("Investing the sale money in a house can save the tax on a long-term gain (section 86, old 54F): see the " + a("capital-gains-exemption-calculator", "capital gains exemption calculator") + ".");
      out.next = "<p class=\"nx\"><b>Next:</b> " + a("advance-tax-calculator", "advance tax on the gain") + " · " + a("capital-gain-type-finder", "check the holding period") + "</p>";
      out.share = "Tax on selling " + name + ": " + M(tax) + ".";
      out.text = T.strip(out.verdict) + ". " + holdTxt;
      return out;
    }
  });
})();

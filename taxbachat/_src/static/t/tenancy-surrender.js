/* Tenancy surrender compensation calculator. Income-tax Act, 2025 (Gazette text):
   section 2(109): "transfer" includes "(a) the sale, exchange or relinquishment of the asset; or (b) the
   extinguishment of any rights therein". section 67(1): taxed in "the tax year in which the transfer took place".
   section 72(1): full value less "expenditure incurred wholly and exclusively in connection with such transfer" and the
   cost of acquisition and of any improvement. section 90(3): "cost of acquisition" of "tenancy rights" means "(a) the
   purchase price, if acquisition of such asset by the assessee is by purchase from the previous owner; and (b) the
   purchase price for the previous owner, in the case covered in section 73 (Table: Sl. No. 1), where such asset was
   acquired by purchase by the previous owner ...; and (c) nil, in any other case." section 90(1)(a): cost of improvement
   of "any other right" is nil (read as reaching tenancy rights; hedged). section 2(101)(a): short-term if held "for not
   more than twenty-four months"; 2(101)(c)(B)(I): the previous owner's period is included. section 197(1): long-term at
   the ltcg112 rate of TB.tax.SPECIAL; 197(3) indexation is only for land or building, so none here. section 86 (old 54F):
   pointer only. Needs cii.js and prop-lib.js. See tools/tenancy_surrender.py. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money;
  var Y2001 = "2001-04-01", FIRST = 2026, LT_MONTHS = 24;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var rate112 = (TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0] || {}).rate;
  var pct = function (r) { return (Math.round(r * 1000) / 10) + "%"; };

  function months(a0, b0) {
    var n = (+b0.slice(0, 4) - +a0.slice(0, 4)) * 12 + (+b0.slice(5, 7) - +a0.slice(5, 7));
    if (b0 < P.addMonths(a0, n)) n--;
    return Math.max(0, n);
  }
  function held(m) {
    var y = Math.floor(m / 12), r = m % 12;
    return (y ? y + (y === 1 ? " year" : " years") : "") + (y && r ? " " : "") + (r || !y ? r + (r === 1 ? " month" : " months") : "");
  }

  // The cost section 90(3) allows. Returns { cost, why, rule }.
  function costOf(v) {
    var price = P.pos(v.price);
    if (v.acq === "nil") return { cost: 0, rule: "(c)", why: "You paid nothing for the tenancy, so its cost is “nil, in any other case” (section 90(3)(c)). Rent and a refundable deposit are not a price for it." };
    if (v.acq === "inh") {
      if (v.prev === "nil") return { cost: 0, rule: "(c)", why: "You got it by gift, will or inheritance and the previous tenant paid nothing for it, so the cost is nil (section 90(3)(c))." };
      return { cost: price, rule: "(b)", why: "You got it by gift, will or inheritance, so the cost is the purchase price the previous tenant paid (section 90(3)(b))." };
    }
    return { cost: price, rule: "(a)", why: "You bought the tenancy, so its cost is the purchase price (section 90(3)(a))." };
  }

  TB.tool({
    calc: function (v) {
      var inh = v.acq === "inh", paid = v.acq === "buy" || (inh && v.prev !== "nil");
      var need = [];
      if (!P.valid(v.sdate)) need.push("the date you give it up");
      if (!(v.amt > 0)) need.push("the money you receive");
      if (!P.valid(v.tdate)) need.push(inh ? "the date the previous tenant got it" : "the date the tenancy started");
      if (paid && !(v.price > 0)) need.push(inh ? "what the previous tenant paid for it" : "what you paid for it");
      if (need.length) return { empty: true, emptySub: "Giving up a tenancy for money is a transfer (section 2(109)). Enter " + need.join(", ") + " to see the gain and tax." };
      if (v.sdate < v.tdate) return { empty: true, emptySub: "The date you give it up is before the tenancy started. Check both dates." };
      var fy = P.fy(v.sdate), year = P.yearName(fy);
      if (fy < FIRST) return { empty: true, emptySub: "Taxed in tax year " + year + ", the year of the surrender. That year is under the Income-tax Act, 1961; this page works out the tax only for a surrender from 1 April 2026." };
      if (fy > P.LATEST) return { empty: true, emptySub: "Taxed in tax year " + year + ", the year of the surrender (section 67(1)). This page works out the tax only for a surrender up to 31 March " + (P.LATEST + 1) + "." };

      var c = costOf(v), cost = c.cost, exp = P.pos(v.exp), full = v.amt, gain = full - exp - cost;
      var m = months(v.tdate, v.sdate), lt = P.longer(v.tdate, v.sdate, LT_MONTHS), res = v.res !== "nr";
      var holdTxt = "Held " + held(m) + (inh ? ", counting the previous tenant’s time" : "") + ": " + (lt ? "more than 24 months, so long-term" : "24 months or less, so short-term") + " (section 2(101)).";
      var notes = ["Taxed in tax year " + year + ", the year you give up the tenancy (section 67(1)). The Act does not say which day a surrender happens: this page uses the date you entered. Check it if it is near the 24-month line or 31 March."];
      if (v.acq === "buy") notes.push("Paid to the old tenant, the price is a “purchase from the previous owner”. Pagdi paid to the landlord to get the tenancy is counted here the same way, but the Act does not say so in terms: ask a chartered accountant before you rely on it. Keep the receipt or agreement that shows the payment.");
      if (inh) notes.push("Gift, will or inheritance: the previous tenant’s cost and time count as yours. For a chain of gifts and inheritances, the " + a("inherited-gifted-asset-cost-finder", "inherited or gifted asset cost finder") + " finds whose cost and date to use.");
      if (v.tdate < Y2001) notes.push("Held since before 1 April 2001: the option to use the value on that date (section 90(9)) is for “any other capital asset”, and this page reads section 90(3) as fixing the cost of tenancy rights instead, so the 2001 value is not used.");
      notes.push("Nothing is added for doing up the premises: section 90(1)(a) puts the cost of improvement of “any other right” at nil, and this page reads that as covering tenancy rights.");
      if (!res) notes.push("As a non-resident, the person paying you may have to deduct tax at source. This page does not work that out.");

      var work = [["Is it a transfer?", "Yes: giving up a tenancy is the “relinquishment” of an asset or the “extinguishment of any rights therein” (section 2(109)).", ""],
        ["Money received", "Leave out the refund of your own deposit", full]];
      if (exp) work.push(["Expenses on the surrender", "Spent wholly on the surrender (section 72(1)(a))", -exp]);
      work.push(["Cost of the tenancy" + (cost ? "" : ": nil"), c.why, -cost]);
      work.push([gain < 0 ? "Loss" : "Gain", holdTxt, gain]);
      var out = { n: { cost: cost, gain: Math.round(gain), lt: lt ? 1 : 0, months: m, fy: fy, tax: 0 }, notes: notes };

      if (gain <= 0) {
        out.verdict = gain === 0 ? "<em>No gain</em>: no tax on the surrender" : "A <em>" + (lt ? "long-term" : "short-term") + " loss of " + M(-gain) + "</em>";
        out.sub = c.why + " " + holdTxt + (gain < 0 ? " A " + (lt ? "long-term loss can be set off against long-term gains only" : "short-term loss can be set off against any capital gain") + ", and carried forward 8 years if your return is filed on time." : "");
        if (gain < 0) out.next = "<p class=\"nx\"><b>Next:</b> keep track of it in the " + a("loss-carry-forward-register", "loss carry-forward register") + ".</p>";
        out.work = work;
        out.rows = [["Money received", full], ["Expenses and cost", exp + cost], [gain < 0 ? "Loss" : "Gain", gain]];
        out.hint = "Information, not advice.";
        out.text = T.strip(out.verdict) + ".";
        return out;
      }

      var base = P.income(v, year), tax;
      if (!lt) {
        tax = P.extra(base, { other: gain }).tax;
        work.push(["Tax at slab rates", "Tax on your income with the gain, less tax without it, with cess", tax]);
      } else {
        tax = P.extra(base, { ltcg112: gain }).tax;
        work.push(["Tax at " + pct(rate112), "No indexation: the 20% choice in section 197(3) is for land or buildings. Tax on your income with the gain, less tax without it, with cess", tax]);
      }
      out.n.tax = tax;
      if (v.plan === "house") {
        notes.push(lt ? "Buying or building a house: section 86 (the old 54F) can exempt the gain on “any long-term capital asset, not being a residential house” if the money goes into one house in India within its time limits. Whether a tenancy right of a flat counts as a residential house is not settled by the Act’s text, so this page does not take the exemption off. Try the " + a("capital-gains-exemption-calculator", "capital gains exemption planner") + " and ask a chartered accountant."
          : "Buying a house does not help here: section 86 (the old 54F) is for long-term gains, and this one is short-term.");
      }
      notes.push("The tax shown is the extra tax the gain adds to your other income in tax year " + year + ", with cess. Pay it as advance tax if it is due.");
      out.verdict = "Taxed in " + year + ": <em>" + M(tax) + "</em> extra tax on a " + (lt ? "long-term" : "short-term") + " gain of " + M(gain);
      out.sub = c.why + " " + holdTxt + (lt ? " Taxed at " + pct(rate112) + " (section 197), with no indexation." : " Taxed at your slab rates.");
      out.work = work;
      out.rows = [["Money received", full], ["Expenses", exp], ["Cost allowed", cost], [lt ? "Long-term gain" : "Short-term gain", gain], ["Extra tax, with cess", tax]];
      out.next = "<p class=\"nx\"><b>Next:</b> " + (lt ? a("capital-gains-exemption-calculator", "save the tax by buying a house") + " · " : "") + a("advance-tax-calculator", "advance tax on the gain") + "</p>";
      out.hint = "Information, not advice.";
      out.share = "Tax on giving up a tenancy: " + M(tax) + " in " + year + ".";
      out.text = T.strip(out.verdict) + ". " + holdTxt;
      return out;
    }
  });
})();

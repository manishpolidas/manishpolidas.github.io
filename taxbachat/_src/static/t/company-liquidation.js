/* Company liquidation shareholder calculator. Income-tax Act, 2025 (Gazette text), section 68(2): a shareholder who, "on
   the liquidation of a company, receives any money or other assets" is chargeable under "Capital gains" on "the money so
   received or the market value of the other assets on the date of distribution, as reduced by the amount assessed as
   dividend within the meaning of section 2(40)(c)", and that sum is the full value of the consideration (section 72).
   Section 2(40)(c): a distribution on liquidation is a dividend "to the extent to which the distribution is attributable
   to the accumulated profits of the company immediately before its liquidation"; exclusion (i): not for shares issued for
   full cash whose holder may not share in surplus assets. Section 2(101)(c)(A): the period after the company goes into
   liquidation is left out of the holding; (a)/(b): 24 months, 12 for listed securities. No STT on a liquidator's payment,
   so sections 196 and 198 do not apply: short-term at slab rates, long-term at 12.5% (TB.tax.SPECIAL ltcg112, section
   197). Tax: the extra tax at slab rates (TB.prop.extra, static/t/prop-lib.js). Sources and hedges:
   tools/company_liquidation.py. Needs cii.js and prop-lib.js. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, X = TB.tax;
  var LT = (X.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0] || {}).rate;
  var YEAR = "2026-27", FROM = "2026-04-01", TO = "2027-03-31";
  var pc = function (x) { return Math.round(x * 1000) / 10 + "%"; };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  // Whole months from one date to another (the day of the month counts: 1 June to 31 May is 11 months).
  function months(from, to) {
    var n = 0;
    while (n < 1200 && P.addMonths(from, n + 1) <= to) n++;
    return n;
  }
  function held(m) {
    var y = Math.floor(m / 12), r = m % 12;
    return (y ? y + (y === 1 ? " year" : " years") : "") + (y && r ? " " : "") + (r || !y ? r + (r === 1 ? " month" : " months") : "");
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      var cash = P.pos(v.cash), mv = P.pos(v.mv), got = cash + mv, cost = P.pos(v.cost);
      var listed = v.lst === "lst", lim = listed ? 12 : 24;
      if (!(got > 0)) return { empty: true, emptySub: "Enter the money or the market value of the assets you got from the liquidator." };
      if (!P.valid(v.dd)) return { empty: true, emptySub: "Enter the date of distribution." };
      if (!v.pref && !g.acc) return { empty: true, emptySub: "Enter the part of it from the company’s accumulated profits (0 if none). The liquidator can tell you." };
      if (!g.cost) return { empty: true, emptySub: "Enter what you paid for the shares." };
      if (!P.valid(v.pd)) return { empty: true, emptySub: "Enter the date you bought the shares." };
      if (v.pd > v.dd) return { empty: true, emptySub: "The date you bought the shares is after the distribution. Check the dates." };
      var ld = P.valid(v.ld) ? v.ld : "";
      if (ld && ld > v.dd) return { empty: true, emptySub: "The company goes into liquidation before it distributes its assets. Check the dates." };

      var work = [], notes = [];
      // 1. The dividend part: section 2(40)(c), up to the accumulated profits; none under exclusion (i).
      var acc = P.pos(v.acc), div = v.pref ? 0 : Math.min(got, acc);
      work.push(["Money received", "", cash]);
      if (mv) work.push(["Market value of other assets", "On the date of distribution", mv]);
      work.push(["Total received", "", got]);
      if (v.pref) work.push(["Dividend part", "None: preference shares with no right to surplus assets (section 2(40), exclusion (i))", 0]);
      else work.push(["Dividend part", "From accumulated profits up to the date of liquidation (section 2(40)(c))" + (acc > got ? ", up to what you got" : ""), div]);

      // 2. The capital gain: section 68(2) and 72(1).
      var cons = got - div, gain = cons - cost;
      work.push(["Sale price for the capital gain", "Total less the dividend part (section 68(2))", cons]);
      work.push(["Less: cost of the shares", "", -cost]);
      work.push([gain < 0 ? "Capital loss" : "Capital gain", "", gain]);

      // 3. Short-term or long-term: the holding ends on the date of liquidation (section 2(101)(c)(A)).
      var end = ld || v.dd;
      if (end < v.pd) end = v.pd;
      var m = months(v.pd, end), isLT = P.longer(v.pd, end, lim);
      work.push(["Held for", (ld ? "From purchase to the date of liquidation; later time left out (section 2(101)(c)(A))" : "From purchase to the distribution: enter the date of liquidation to leave out the time after it") + "; long-term after " + lim + " months", held(m)]);
      if (!ld) notes.push("Enter the date the company went into liquidation: time after it does not count towards the holding (section 2(101)(c)(A)). Without it the page counts to the date of distribution, which may make a short-term gain look long-term.");
      if (ld && ld < v.pd) notes.push("You bought the shares after the company went into liquidation, so the time you held them counts as nil: any gain is short-term.");

      // 4. Tax: the dividend and a short-term gain at slab rates; a long-term gain at 12.5% (section 197).
      var base = P.income(v, YEAR);
      var divTax = div > 0 ? P.extra(base, { other: div }).tax : 0, cgTax = 0, tax = divTax;
      if (gain > 0) {
        var all = P.extra(base, isLT ? { other: div, ltcg112: gain } : { other: div + gain });
        tax = all.tax; cgTax = tax - divTax;
      }
      if (div > 0) work.push(["Tax on the dividend part", "At your slab rates, with cess and any surcharge", divTax]);
      if (gain > 0) work.push(["Tax on the capital gain", isLT ? "Long-term, at " + pc(LT) + " (section 197), with cess" : "Short-term, at your slab rates, with cess", cgTax]);

      var inYear = v.dd >= FROM && v.dd <= TO;
      if (!inYear) notes.push("The distribution is outside tax year " + YEAR + ". The tax is worked with " + YEAR + " rates; check the rates for the year you were paid.");
      if (gain < 0) notes.push("The capital loss of " + M(-gain) + " can’t be set off against your salary, the dividend or other income (section 109(2)). It can be set off against " + (isLT ? "long-term capital gains only" : "any capital gain") + " this year, and carried forward for eight tax years if you file your return on time (section 111). " + a("loss-carry-forward-register", "Keep a loss register") + ".");
      if (div > 0) notes.push("No deduction, not even interest on money borrowed to buy the shares, is allowed against dividend income from tax year 2026-27 (section 93(2) as substituted by the Finance Act, 2026). Whether the liquidator must deduct dividend TDS on this part is not confirmed here; check your Form 26AS.");
      if (mv) notes.push("The market value of " + M(mv) + " becomes your cost for the assets you received, for when you sell them (section 90(9)(c)).");
      if (listed) notes.push("Listed shares use the 12-month test only if they are still listed when you are paid. A company is often delisted once it is wound up; if so, check whether the 24-month test applies.");
      notes.push("If the liquidator pays in more than one round, how the dividend part and your cost are split between rounds is not worked out here. The page treats the distribution as one.");
      if (v.res === "nr") notes.push("Non-resident: a special dividend rate, a tax treaty, or the foreign-currency working for shares of an Indian company (section 72(6)) may apply. This page uses slab rates.");
      notes.push("Information, not advice. Sections 68 and 2(40)(c) of the Income-tax Act, 2025; the dividend part is your figure from the liquidator.");

      var n = { got: got, div: div, cons: cons, gain: gain, lt: gain > 0 && isLT ? 1 : 0, months: m, divTax: divTax, cgTax: cgTax, tax: tax };
      var kind = gain > 0 ? (isLT ? "long-term capital gain" : "short-term capital gain") : gain < 0 ? (isLT ? "long-term capital loss" : "short-term capital loss") : "no capital gain";
      var verdict = (div > 0 ? "Dividend <em>" + M(div) + "</em>, " : "") +
        (gain === 0 ? "<em>no capital gain</em>" : kind + " <em>" + M(Math.abs(gain)) + "</em>") +
        (tax > 0 ? ": tax <em>" + M(tax) + "</em>" : "");
      var sub = "Of the " + M(got) + " you got, " + (div > 0 ? M(div) + " comes from the company’s accumulated profits and is a dividend, taxed at your slab rates. The other " + M(cons) : "none is a dividend" + (v.pref ? " (preference shares with no right to surplus)" : "") + ". All " + M(cons)) +
        " is the sale price for your shares; less their cost of " + M(cost) + ", that is a " + kind + (gain === 0 ? "" : " of " + M(Math.abs(gain))) + ".";
      var rows = [["Received", got], ["Dividend part", div], [gain < 0 ? "Capital loss" : "Capital gain", gain]];
      if (div > 0) rows.push(["Tax on the dividend", divTax]);
      if (gain > 0) rows.push(["Tax on the gain", cgTax]);
      rows.push(["Extra tax in all, with cess", tax]);
      return {
        verdict: verdict, sub: sub, n: n, rows: rows, work: work, notes: notes,
        next: "<p class=\"nx\"><b>Next:</b> " + a("advance-tax-calculator", "advance tax on it") + " · " + a("dividend-tax-calculator", "your other dividends") + "</p>",
        share: "Company liquidation: dividend " + M(div) + ", " + kind + (gain === 0 ? "" : " " + M(Math.abs(gain))) + ", tax " + M(tax) + ".",
        text: "Dividend " + M(div) + ", " + kind + (gain === 0 ? "" : " " + M(Math.abs(gain))) + ", extra tax " + M(tax) + ".",
        csv: [["Item", "Amount"]].concat(work.filter(function (w) { return typeof w[2] === "number"; }).map(function (w) { return [w[0], w[2]]; }))
      };
    }
  });
})();

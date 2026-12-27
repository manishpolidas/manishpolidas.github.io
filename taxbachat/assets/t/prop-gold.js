/* Gold tax calculator: physical gold and jewellery, digital gold, gold ETFs, gold funds and Sovereign Gold Bonds,
   for sales from 23 July 2024 to 31 March 2027. Tax comes from TB.tax.compute through TB.prop.extra. Needs prop-lib.js. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M;
  var CUT = "2024-07-23", Y2001 = "2001-04-01", NEWSGB = "2026-04-01";
  // kind: [name, months for long-term, is a bond]
  var KIND = {
    phys: ["Physical gold or jewellery", 24, false], dig: ["Digital gold", 24, false], etf: ["Gold ETF", 12, false],
    mf: ["Gold mutual fund or fund of funds", 24, false], sgbm: ["Sovereign Gold Bond held from issue to maturity", 12, true],
    sgbr: ["Sovereign Gold Bond redeemed early through the RBI", 12, true], sgbx: ["Sovereign Gold Bond sold on the stock exchange", 12, true],
    sgbb: ["Sovereign Gold Bond bought on the exchange, redeemed through the RBI", 12, true]
  };

  // round-88 (D48): what a jeweller may pay for old gold. Worth = grams x rate for pure gold x purity; less the jeweller's
  // deduction. Every figure is the visitor's. With the weight and the rate blank, the tax result is exactly as before.
  function jeweller(v) {
    var g = +v.jgram || 0, rate = +v.jrate || 0, t = +v.jpur || 0, d = +v.jded || 0;
    if (!(g > 0) && !(rate > 0)) return null;
    if (!(g > 0)) return { bad: "Enter the weight in grams to see what a jeweller may pay." };
    if (!(rate > 0)) return { bad: "Enter today’s price of 1 gram of pure gold to see what a jeweller may pay." };
    if (t < 0 || t > 100) return { bad: "Enter the purity test result as a percentage, 100 or less." };
    if (d < 0 || d >= 100) return { bad: "Enter the jeweller’s deduction as a percentage below 100." };
    var car = +v.jcar || 22, part = t ? t / 100 : car / 24, worth = Math.round(g * rate * part), cut = Math.round(worth * d / 100);
    return { worth: worth, cut: cut, pay: worth - cut, d: d,
      work: [["Worth of the gold", g + " g × " + M(rate) + " × " + (t ? t + "% pure" : car + " ÷ 24"), worth], ["Jeweller’s deduction", d + "%", -cut], ["What the jeweller may pay", "", worth - cut]] };
  }
  function withJeweller(v) {
    var J = v.kind === "phys" || !KIND[v.kind] ? jeweller(v) : null, own = v.proceeds > 0, r, tail;
    if (!J) return tax(v);
    if (J.bad) {
      r = tax(v);
      if (r.empty) return own ? r : { empty: true, emptySub: J.bad };
      r.notes.push(J.bad);
      return r;
    }
    r = tax(own ? v : Object.assign({}, v, { proceeds: J.pay }));
    if (r.empty) {
      // No dates or cost yet: the jeweller's price alone is still an answer. A wrong date is still shown as the problem.
      if (P.valid(v.bdate) && P.valid(v.sdate) && v.cost > 0) return r;
      return { verdict: "A jeweller may pay you about <em>" + M(J.pay) + "</em>", sub: "This is before any tax. " + r.emptySub.replace(", what you got", ""),
        rows: [["Worth of the gold", J.worth], ["Jeweller’s deduction", J.cut], ["What you may get", J.pay]], work: J.work, notes: [ASK],
        n: { jworth: J.worth, jcut: J.cut, jpay: J.pay } };
    }
    r.n.jworth = J.worth; r.n.jcut = J.cut; r.n.jpay = J.pay; r.n.jleft = (own ? v.proceeds : J.pay) - (v.scost || 0) - r.n.tax;
    if (own) {
      tail = v.proceeds - J.pay;
      r.rows.push(["A jeweller may pay (estimate)", J.pay]);
      r.notes.push(Math.abs(tail) < 1 ? "What you got matches the jeweller estimate." : "What you got is " + M(Math.abs(tail)) + (tail < 0 ? " less" : " more") + " than the jeweller estimate of " + M(J.pay) + ". The tax above is on what you got.");
    } else {
      r.sub = "A jeweller may pay about " + M(J.pay) + ". " + r.sub;
      r.rows = r.rows.map(function (x) { return x && (x[0] === "What you got" || x[0] === "Proceeds") ? ["A jeweller may pay (estimate)", x[1]] : x; });
      r.work = J.work.concat(r.work.slice(1));
      r.notes.push("“What you got” is blank, so the tax is worked out on the jeweller estimate. Enter the real amount once you have it.");
    }
    r.rows.push(["Left after this tax", r.n.jleft]);
    r.notes.push(ASK);
    return r;
  }
  var ASK = "The jeweller decides the price. Ask for the weight, the purity test, the rate and each deduction in writing before you agree.";

  function tax(v) {
    var k = KIND[v.kind] ? v.kind : "phys", K = KIND[k], bond = K[2];
    var need = [];
    if (!P.valid(v.bdate)) need.push("the date you bought it");
    if (!(v.cost > 0)) need.push("what you paid");
    if (!P.valid(v.sdate)) need.push("the date you sold or redeemed it");
    if (!(v.proceeds > 0)) need.push("what you got");
    if (need.length) return { empty: true, emptySub: "Enter " + need.join(", ") + " to see the tax." };
    if (v.sdate < v.bdate) return { empty: true, emptySub: "The sale date is before the purchase date. Check both dates." };
    if (v.sdate < CUT) return { empty: true, emptySub: "This calculator is for sales on or after 23 July 2024, when the current rates began. Before that the rules differed for gold funds and long-term gold." };
    var sfy = P.fy(v.sdate);
    if (sfy > P.LATEST) return { empty: true, emptySub: "This calculator covers sales up to 31 March 2027 (tax year 2026-27)." };
    var year = P.yearName(sfy), nw = v.sdate >= NEWSGB;

    var gst = v.gst || 0, extra = v.mkg || 0, sell = v.scost || 0;
    var cost = v.cost + gst + extra, usedFmv = false;
    if (!bond && v.bdate < Y2001 && v.fmv01 > cost) { cost = v.fmv01; usedFmv = true; }
    var gain = v.proceeds - cost - sell;
    var lt = P.longer(v.bdate, v.sdate, K[1]);
    var specMf = k === "mf" && v.bdate >= "2023-04-01" && v.sdate < "2025-04-01";
    if (specMf) lt = false;
    var base = P.income(v, year), intr = bond ? (v.intr || 0) : 0;
    base.other += intr;
    var work = [["What you got", "", v.proceeds],
      [usedFmv ? "Cost: the 1 April 2001 value" : "Cost", usedFmv ? "Higher than what you paid" : "Price" + (gst ? " plus GST" : "") + (extra ? " plus making charges and other costs" : ""), -cost]];
    if (sell) work.push(["Selling costs", "Brokerage, exit load or charges", -sell]);
    work.push([gain < 0 ? "Loss" : "Gain", "", gain]);
    var notes = [];
    if (v.inh) notes.push("For inherited or gifted gold, enter the previous owner’s cost and purchase date: their cost and holding period count as yours.");
    if (intr) notes.push("The interest of " + M(intr) + " is taxed at your slab rate every year, whatever happens at maturity. It is in your other income here.");
    if (!bond && v.bdate < Y2001 && !usedFmv) notes.push("Bought before 1 April 2001? Its value on that date can replace what you paid: enter it in the 2001 box.");
    var holdTxt = specMf ? "a fund bought from 1 April 2023 and sold before 1 April 2025 is taxed at slab rates whatever the holding (check the fund’s equity share with the fund house), so short-term" : lt ? "held more than " + K[1] + " months, so long-term" : "held " + K[1] + " months or less, so short-term";
    var out = { n: { gain: Math.round(gain), cost: cost, lt: lt ? 1 : 0, tax: 0, exempt: 0 }, notes: notes };

    // Bonds redeemed through the RBI: tax-free only for an original subscriber at maturity, from 1 April 2026.
    var exempt = (k === "sgbm") || (!nw && (k === "sgbr" || k === "sgbb"));
    if (exempt) {
      out.verdict = "Tax-free: <em>" + M(0) + "</em> tax on this gain of " + M(Math.max(0, gain));
      out.sub = nw ? "Redeemed at maturity by the person who subscribed at issue and held throughout, so the gain is exempt." : "Redeemed through the RBI before 1 April 2026, when an individual’s gain was exempt.";
      out.work = work.concat([["Tax on the gain", "Exempt", 0]]);
      out.rows = [["Gain", gain], ["Tax on the gain", 0], intr ? ["Interest, taxed at slab rate", intr] : null];
      if (nw) notes.push("This holds for an individual who subscribed at the original issue and kept the bond to maturity. Bought on the exchange, or redeemed early, it would be taxed: see the other bond options.");
      out.n.exempt = 1;
      return out;
    }
    var why = "";
    if (bond && nw && (k === "sgbr" || k === "sgbb")) why = k === "sgbr" ? "Redeemed early through the RBI: from 1 April 2026 only a full-term original subscriber is exempt." : "Bought on the exchange: from 1 April 2026 only a person who subscribed at the issue is exempt.";
    if (gain <= 0) {
      out.verdict = gain === 0 ? "No tax: no gain" : "No tax: a loss of <em>" + M(-gain) + "</em>";
      out.sub = gain < 0 ? "A " + (lt ? "long-term loss can be set off against long-term gains only" : "short-term loss against any capital gain") + ", and carried forward 8 years if your return is filed on time." : "";
      out.work = work; out.rows = [["Proceeds", v.proceeds], ["Cost and charges", cost + sell], [gain < 0 ? "Loss" : "Gain", gain]];
      out.hint = why ? why : "";
      return out;
    }
    var e = lt ? P.extra(base, { ltcg112: gain }) : P.extra(base, { other: gain }), tax = e.tax;
    out.n.tax = tax;
    out.verdict = "Tax on this gold: <em>" + M(tax) + "</em>";
    out.sub = (lt ? "A long-term gain of " : "A short-term gain of ") + M(gain) + ", " + holdTxt + ", taxed " + (lt ? "at 12.5%, with no indexation." : "at your slab rates.");
    out.rows = [["What you got", v.proceeds], ["Cost and charges", cost + sell], [lt ? "Long-term gain" : "Short-term gain", gain], ["Extra tax, with cess", tax]];
    work.push([lt ? "Tax at 12.5%" : "Tax at slab rates", "Tax on your income with the gain, less tax without it, with cess", tax]);
    out.work = work;
    out.hint = why ? "<b>Taxed.</b> " + why : "";
    if (k === "dig") notes.push("Digital gold is not regulated by SEBI. It is generally treated like physical gold for tax; keep the seller’s statements, and see a chartered accountant if your platform does something unusual.");
    if (k === "mf") notes.push("A gold mutual fund or fund of funds is long-term after 24 months. A gold ETF, which trades on the exchange, after 12.");
    notes.push("Tax shown is the extra tax this sale adds to your other income, with cess. GST you paid on the purchase is part of the cost.");
    out.share = "Tax on my gold sale: " + M(tax) + ".";
    return out;
  }

  TB.tool({ calc: withJeweller });
})();

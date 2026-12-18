/* NRE vs NRO vs FCNR(B): what each earns after tax in India and where you live. */
(function () {
  var N = TB.nri, T = TB.T;
  var SLUG = "nre-nro-calculator";
  // Treaty ceiling on interest (Article 11), for interest a bank pays an individual. Check the treaty before relying on it.
  var TREATY = { us: 15, uk: 15, ae: 12.5, sg: 15, ca: 15, au: 15 };
  var NAME = { us: "United States", uk: "United Kingdom", ae: "UAE", sg: "Singapore", ca: "Canada", au: "Australia", other: "your country" };
  // TDS on NRO interest: the top slab (30%) plus 4% cess, from tax.js; surcharge only above ₹50 lakh of income.
  var DOMESTIC_TDS = Math.round(TB.tax.slabsFor("new", 30, true, TB.tax.YEAR).pop().rate * (1 + TB.tax.L.cess) * 1e6) / 1e6;

  function calc(v) {
    var amt = N.num(v.amt);
    if (amt <= 0) return { empty: true, emptySub: "Enter the amount you would keep in the account." };
    var rnre = N.num(v.rnre), rnro = N.num(v.rnro), rf = N.num(v.rfcnr), fx = N.num(v.fx), hr = N.num(v.hrate);
    if (rnre < 0 || rnro < 0 || rf < 0 || rnre > 30 || rnro > 30 || rf > 30) return { empty: true, emptySub: "Interest rates must be between 0% and 30%." };
    if (!rnre && !rnro && !rf) return { empty: true, emptySub: "Enter at least one interest rate: NRE, NRO or FCNR(B)." };
    if (hr < 0 || hr > 60) return { empty: true, emptySub: "Your tax rate on interest where you live must be between 0% and 60%." };
    var c = TREATY[v.country] ? v.country : "other";
    var tr = N.num(v.trate) > 0 ? N.num(v.trate) : (TREATY[c] || 0);
    var useTreaty = v.trc === "y" && tr > 0;
    var other = N.num(v.other), reg = v.regime === "old" ? "old" : "new";
    var homeName = NAME[c];

    function opt(label, rate, kind) {
      var I = amt * rate / 100, indiaTds = 0, indiaTax = 0, slab = 0, treaty = 0;
      if (kind === "nro") {
        var t1 = TB.tax.compute({ regime: reg, year: "2026-27", resident: false, other: other }).total;
        var t2 = TB.tax.compute({ regime: reg, year: "2026-27", resident: false, other: other + I }).total;
        slab = Math.max(0, t2 - t1);
        treaty = I * tr / 100;
        indiaTds = useTreaty ? treaty : I * DOMESTIC_TDS;
        indiaTax = useTreaty ? Math.min(slab, treaty) : slab;
      }
      var home = I * hr / 100;
      var tax = Math.max(indiaTax, home); // India’s tax is credited against the tax at home on the same interest
      var net = I - tax;
      var y = amt ? net / amt : 0;
      var yf = kind === "fcnr" ? y : (1 + y) / (1 + fx / 100) - 1;
      return { label: label, rate: rate, I: I, tds: indiaTds, indiaTax: indiaTax, slab: slab, treaty: treaty, home: home, tax: tax, net: net, y: y, yf: yf };
    }
    var a = opt("NRE", rnre, "nre"), b = opt("NRO", rnro, "nro"), d = opt("FCNR(B)", rf, "fcnr");
    var all = [a, b, d].filter(function (o) { return o.rate > 0; });
    var best = all.slice().sort(function (x, y) { return y.yf - x.yf; })[0];
    var pc = function (x) { return N.rate(x); };
    var cmp = all.map(function (o) {
      var rowsC = [["Interest before tax", o.I], ["Tax withheld in India (TDS)", o.tds], ["Indian tax after you file", o.indiaTax], ["Extra tax where you live", Math.max(0, o.tax - o.indiaTax)], ["You keep", o.net]];
      return { label: o.label, value: pc(o.y), rows: rowsC, win: o === best };
    });
    var verdict = "<em>" + best.label + "</em> leaves you the most: " + pc(best.yf) + " a year after tax" + (fx ? ", with the rupee falling " + fx + "% a year" : "");
    var sub = "On " + T.money(amt) + " that is " + T.money(best.net) + " of interest kept" + (best.label === "FCNR(B)" ? ", in foreign currency, with no rupee risk." : ".");
    var hint = "";
    if (b.rate > 0) {
      hint = "<b>NRO interest is taxed in India.</b> The bank withholds " + (useTreaty ? pc(tr / 100) + " (treaty rate)" : "30% plus cess, about 31.2%") + ": " + T.money(b.tds) + ". " +
        (b.slab < b.tds && !useTreaty ? "Your tax at slab rates is " + T.money(b.slab) + ", so filing a return can bring back " + T.money(b.tds - b.slab) + ". " : "") +
        (!useTreaty && tr > 0 ? "With a tax residency certificate and Form 10F the treaty rate of " + pc(tr / 100) + " (" + T.money(b.treaty) + ") can apply instead." : "");
    }
    if (hr === 0 && c !== "ae") hint += (hint ? " " : "") + "You left your tax rate where you live at 0%. If " + homeName + " taxes this interest, enter your rate.";
    var work = [["Deposit", "", amt]];
    all.forEach(function (o) {
      work.push([o.label + " interest", pc(o.rate / 100) + " of " + T.money(amt), o.I]);
      if (o.label === "NRO") {
        work.push(["NRO: Indian tax at slab rates on this interest", "With your other Indian income of " + T.money(other) + ", as a non-resident", o.slab]);
        if (useTreaty) work.push(["NRO: treaty cap", pc(tr / 100) + " of the interest; you pay the lower of this and slab tax", o.treaty]);
      }
      work.push([o.label + " tax paid (the higher of India’s and your home country’s, as India’s tax is credited)", "", o.tax], [o.label + " you keep", "", o.net]);
    });
    return {
      verdict: verdict, sub: sub, hint: hint, cmp: cmp,
      work: work,
      notes: ["Tax-free in India: NRE and FCNR(B) while you are a non-resident. Send abroad: NRE and FCNR(B) freely; NRO up to US$1 million a year. When you move back: NRE becomes a resident account, FCNR(B) can run to maturity.", "Treaty rates are the Article 11 ceilings for interest a bank pays you. Check your country’s treaty and your bank’s rule on cess before relying on them.",
        "Tax at home is your own rate, with Indian tax credited against it. A country that taxes only money you bring in, or not at all, may charge less."],
      n: { nre: Math.round(a.y * 1e6) / 1e4, nro: Math.round(b.y * 1e6) / 1e4, fcnr: Math.round(d.y * 1e6) / 1e4, tds: Math.round(b.tds), slab: Math.round(b.slab), nroTax: Math.round(b.indiaTax), treaty: Math.round(b.treaty), nroNet: Math.round(b.net), nreNet: Math.round(a.net) },
      csv: [["Account", "Rate %", "Interest", "Tax", "You keep"]].concat(all.map(function (o) { return [o.label, o.rate, Math.round(o.I), Math.round(o.tax), Math.round(o.net)]; }))
    };
  }
  N.add(SLUG, { calc: calc });
})();

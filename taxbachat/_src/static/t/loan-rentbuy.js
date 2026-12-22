/* Rent vs buy calculator: net worth year by year if you buy with a loan, or rent and invest the difference.
   Month by month: whoever spends less that month invests the rest. Tax each year from TB.tax, in whichever regime
   costs less for each path: home-loan interest and principal (old regime), the HRA exemption a renter keeps
   (old regime), capital gains on selling, and 80C given back if you sell within about five years. */
(function () {
  var T = TB.T, L = TB.loan, CAP = TB.tax.L.home24b;
  var rt = function (x) { return +(+x * 100).toFixed(2) + "%"; };
  var lk = function (n) { return Math.abs(n) >= 1e5 ? T.lakh(n) : T.val(Math.round(n)); };

  function taxes(t, y, intY, prinY, rentY, stamp) {
    var C80 = TB.tax.L.c80;
    var c80 = Math.min(C80, t.c80);
    var hraEx = t.hra > 0 && t.basic > 0 ? Math.max(0, Math.min(t.hra, rentY - 0.1 * t.basic, (t.metro ? 0.5 : 0.4) * t.basic)) : 0;
    var nw = TB.tax.compute({ regime: "new", salary: t.salary }).total;
    var rOld = TB.tax.compute({ regime: "old", salary: t.salary - hraEx, ded: c80 + t.oded }).total;
    var home80 = prinY + (y === 1 ? stamp : 0), c80b = Math.min(C80, t.c80 + home80);
    var bIn = { regime: "old", salary: t.salary, hp: -Math.min(intY, CAP), ded: c80b + t.oded };
    var bOld = TB.tax.compute(bIn).total;
    return { rent: Math.min(nw, rOld), buy: Math.min(nw, bOld), rentOld: rOld < nw, buyOld: bOld < nw, hraEx: hraEx,
      home80: c80b - c80, intDed: Math.min(intY, CAP), bIn: bIn, nw: nw };
  }

  // Extra tax in the year you sell: the gain (12.5% after 2 years, slab rates before), plus 80C given back.
  function saleTax(t, tx, y, gain, rev) {
    var g = Math.max(0, gain);
    if (!g && !rev) return 0;
    var add = function (inp) {
      var x = Object.assign({}, inp);
      x.other = (x.other || 0) + rev + (y >= 3 ? 0 : g);
      if (y >= 3) x.ltcg112 = g;
      return TB.tax.compute(x).total;
    };
    return Math.max(0, Math.min(add(tx.bIn), add({ regime: "new", salary: t.salary })) - tx.buy);
  }

  function sim(o) {
    var loan = Math.max(0, o.price - o.down), n = Math.round(o.ten * 12);
    var sch = loan > 0 ? L.schedule({ P: loan, pct: o.rate, n: n }) : { rows: [], emi: 0, interest: 0 };
    var stamp = o.price * o.stamp, j = Math.pow(1 + o.ret, 1 / 12) - 1;
    var pb = 0, pr = o.down + stamp, addB = 0, addR = 0, rev = 0, out = [];
    out.push({ y: 0, value: o.price, sellCost: o.price * o.sell, bal: loan, tax: 0, pb: 0, pr: pr,
      nwB: o.price * (1 - o.sell) - loan, nwR: pr });
    for (var y = 1; y <= o.H; y++) {
      var grow = Math.pow(1 + o.rise, y - 1), rentM = o.rent * grow, maintY = o.maint * grow;
      var intY = 0, prinY = 0, payY = 0, bal = 0;
      for (var k = 12 * (y - 1); k < 12 * y; k++) {
        var r = sch.rows[k];
        if (r) { intY += r.interest; prinY += r.principal; payY += r.emi; bal = r.close; }
      }
      var tx = o.tax ? taxes(o.tax, y, intY, prinY, rentM * 12, stamp) : null;
      var dTax = tx ? tx.buy - tx.rent : 0;
      for (k = 12 * (y - 1); k < 12 * y; k++) {
        var row = sch.rows[k], d = (row ? row.emi : 0) + maintY / 12 + dTax / 12 - rentM;
        pb *= 1 + j; pr *= 1 + j;
        if (d > 0) { pr += d; addR += d; } else { pb -= d; addB -= d; }
      }
      if (tx && tx.buyOld && y <= 5) rev += tx.home80;
      var value = o.price * Math.pow(1 + o.app, y), sellCost = value * o.sell;
      var gain = value - sellCost - o.price - stamp;
      var st = tx ? saleTax(o.tax, tx, y, gain, y <= 5 ? rev : 0) : 0;
      out.push({ y: y, rentY: rentM * 12, maintY: maintY, intY: intY, prinY: prinY, payY: payY, tx: tx, value: value,
        sellCost: sellCost, gain: gain, bal: bal, tax: st, pb: pb, pr: pr, addR: addR, addB: addB,
        nwB: value - sellCost - bal - st + pb, nwR: pr });
    }
    // Buying pulls ahead the year after it was last behind.
    var last = -1;
    for (var i = 1; i < out.length; i++) if (out[i].nwB < out[i].nwR) last = i;
    var be = last === -1 ? 1 : last === o.H ? 0 : last + 1;
    return { years: out, loan: loan, n: n, sch: sch, stamp: stamp, be: be };
  }

  function draw(r) {
    var el = document.getElementById("loan-ch");
    if (!el || !r || !r.chart) return;
    L.chart(el, r.chart);
  }

  TB.tool({
    calc: function (v) {
      if (!v.price) return { empty: true, emptySub: "Enter the home’s price, your down payment and the rent for a similar home." };
      if (!v.rent) return { empty: true, emptySub: "Enter the monthly rent for a similar home, to compare with buying." };
      if (v.down > v.price) return { empty: true, emptySub: "The down payment can’t be more than the price." };
      var loan = v.price - v.down;
      if (loan > 0 && !v.ten) return { empty: true, emptySub: "Enter the loan’s tenure in years (or a down payment equal to the price, for no loan)." };
      if (loan > 0 && !v._given.rate) return { empty: true, emptySub: "Enter the loan’s interest rate, such as 8.5." };
      if (v.rate > 50 || v.ten > 40) return { empty: true, emptySub: "Check the loan: a rate in per cent (such as 8.5) and a tenure of 40 years or less." };
      var dflt = function (k, d) { return v._given[k] ? v[k] : d; };
      var H = Math.round(dflt("yrs", 20));
      if (H < 1 || H > 40) return { empty: true, emptySub: "Compare over 1 to 40 years." };
      var o = { price: v.price, down: v.down, stamp: dflt("stamp", 7) / 100, maint: v.maint || 0, rate: v.rate || 0, ten: v.ten || 0,
        rent: v.rent, rise: dflt("rise", 5) / 100, app: dflt("app", 5) / 100, ret: dflt("ret", 8) / 100, sell: dflt("sell", 2) / 100, H: H,
        tax: v.salary > 0 ? { salary: v.salary, basic: v.basic || 0, hra: v.hra || 0, metro: v.city === "metro", c80: v.c80 || 0, oded: v.oded || 0 } : null };
      var s = sim(o), Y = s.years, end = Y[H], first = Y[1], diff = end.nwB - end.nwR;
      var lo = sim(Object.assign({}, o, { app: o.app - 0.01 })).be, hi = sim(Object.assign({}, o, { app: o.app + 0.01 })).be;
      var beWords = function (b) { return b === 0 ? "it doesn’t catch up within " + H + " years" : b === 1 ? "it is ahead from the first year" : "it pulls ahead in year " + b; };

      var verdict = Math.abs(diff) < 1 ? "Buying and renting come out <em>even</em> after " + H + " years" :
        (diff > 0 ? "Buying" : "Renting and investing") + " leaves you <em>" + T.money(Math.abs(diff)) + "</em> better off after " + H + (H === 1 ? " year" : " years");
      var sub = (s.be === 0 ? "Buying doesn’t catch up within " + H + " years." : s.be === 1 ? "Buying is ahead from the first year." :
        "Buying pulls ahead in year " + s.be + " and stays ahead.") + " Buying needs " + lk(v.down + s.stamp) + " up front and " +
        T.money(s.sch.emi + o.maint / 12) + " a month to start; renting costs " + T.money(v.rent) + " a month.";
      if (!o.tax) sub += " Add your salary to include tax.";

      var rows = [
        ["Loan", s.loan],
        s.loan ? ["EMI", s.sch.emi] : null,
        ["Cash you need up front<small>Down payment plus " + rt(o.stamp) + " stamp duty and registration</small>", v.down + s.stamp],
        s.loan ? ["Interest over the loan", s.sch.interest] : null
      ];
      var t1 = first.tx;
      if (t1) {
        var saved1 = t1.rent - t1.buy;
        rows.push([saved1 >= 0 ? "Tax buying saves in year 1" : "Extra tax from buying in year 1", Math.abs(saved1)]);
        if (t1.hraEx) rows.push(["HRA exemption you give up in year 1<small>Counts only if renting in the old regime is cheaper</small>", t1.hraEx]);
        rows.push(["Tax if you sell after " + H + (H === 1 ? " year" : " years"), end.tax]);
      }

      var head = ["Year", "Home value", "Loan left", "Buy: net worth", "Rent: net worth", "Buy minus rent"];
      var trows = Y.slice(1).map(function (x) {
        return { cls: x.y === s.be && s.be > 1 ? "hi" : "", cells: [String(x.y), x.value, x.bal, x.nwB, x.nwR, x.nwB - x.nwR] };
      });

      var work = [
        ["Loan", T.money(v.price) + " price − " + T.money(v.down) + " down payment", s.loan],
        s.loan ? ["EMI", rt(o.rate / 100) + " for " + L.span(s.n) + ", on the reducing balance", s.sch.emi] : null,
        ["Cash up front", "Down payment + " + rt(o.stamp) + " stamp duty and registration (" + T.money(s.stamp) + "); if you rent, this is invested instead", v.down + s.stamp],
        ["Year 1 if you buy", "EMIs " + T.money(first.payY) + " + maintenance and property tax " + T.money(first.maintY) +
          (t1 ? (t1.rent >= t1.buy ? " − tax saved " : " + extra tax ") + T.money(Math.abs(t1.rent - t1.buy)) : ""), first.payY + first.maintY + (t1 ? t1.buy - t1.rent : 0)],
        ["Year 1 if you rent", "Rent " + T.money(v.rent) + " × 12", first.rentY],
        ["The difference is invested", "Each month, whoever spends less invests the rest at " + rt(o.ret) + " a year after tax. Rent and maintenance rise " + rt(o.rise) + " a year.", ""],
        ["After " + H + " years if you buy", "Home " + T.money(end.value) + " − selling costs " + T.money(end.sellCost) + " − loan left " + T.money(end.bal) +
          (o.tax ? " − tax on the sale " + T.money(end.tax) : "") + " + investments " + T.money(end.pb), end.nwB],
        ["After " + H + " years if you rent", "Investments: " + T.money(v.down + s.stamp) + " at the start plus " + T.money(end.addR) + " added over the years, with growth", end.nwR]
      ].filter(Boolean);

      var notes = [
        "Price rises, rent rises and returns are assumptions, not forecasts. Change them to see how much the answer depends on them.",
        "A ready home you move into now. We treat each 12 months as a tax year and keep your salary at today’s level, so the tax is in today’s slabs."
      ];
      if (o.tax) {
        notes.push("Each year we use whichever regime costs less, for buying and for renting separately: a salaried person can switch every year when filing.",
          "Selling after more than 2 years: 12.5% on the gain (section 112, now 197), without indexation; before that, your slab rate. Put the gain into another home and section 54 (now 82) can exempt it.",
          "Selling within about 5 years: the principal and stamp duty claimed under 80C (now 123) are added back to your income that year.");
      } else notes.push("Add your salary to include tax: the home-loan deductions, the HRA exemption a renter keeps, and the tax when you sell. Without it the comparison is before income tax.");
      notes.push("Left out: a renter’s deposit and moving costs, a buyer’s interiors, insurance and repairs beyond maintenance, and what security or the freedom to move is worth to you.");

      // Growth at a 0% return is a float crumb either side of 0; under half a rupee shows as ₹0, not −₹0.
      var growth = end.nwR - v.down - s.stamp - end.addR; if (Math.abs(growth) < 0.5) growth = 0;
      var label = "Net worth by year if you buy and if you rent and invest. After " + H + " years: buying " + T.lakh(end.nwB) + ", renting " + T.lakh(end.nwR) + ".";
      return {
        verdict: verdict,
        sub: sub,
        cmp: [
          { label: "Buy: net worth after " + H + (H === 1 ? " year" : " years"), value: end.nwB, win: diff > 0,
            rows: [["Home, less selling costs", end.value - end.sellCost], ["Loan left", end.bal ? -end.bal : 0], o.tax ? ["Tax on the sale", -end.tax] : null, ["Investments", end.pb]].filter(Boolean) },
          { label: "Rent and invest: net worth", value: end.nwR, win: diff < 0,
            rows: [["Invested at the start", v.down + s.stamp], ["Added over the years", end.addR], ["Growth", growth]] }
        ],
        html: '<div class="loan-ch"><p class="loan-lg"><span><i></i>Buy</span><span><i class="r"></i>Rent and invest</span></p><div id="loan-ch"></div></div>' + T.table({ head: head, rows: trows }),
        rows: rows,
        hint: "<b>Prices matter most.</b> If the home gains " + rt(o.app - 0.01) + " a year, " + beWords(lo) + "; at " + rt(o.app + 0.01) + ", " + beWords(hi) + ".",
        work: work,
        notes: notes,
        chart: { series: [{ name: "Buy", cls: "b", pts: Y.map(function (x) { return [x.y, x.nwB]; }) },
          { name: "Rent", cls: "r", pts: Y.map(function (x) { return [x.y, x.nwR]; }) }],
          mark: s.be > 1 ? { x: s.be, text: "Buying ahead from year " + s.be } : null, label: label, xText: function (x) { return x === 0 ? "Now" : "Year " + x; } },
        n: { loan: Math.round(s.loan), emi: Math.round(s.sch.emi), up: Math.round(v.down + s.stamp), nwB: Math.round(end.nwB), nwR: Math.round(end.nwR),
          diff: Math.round(diff), be: s.be, beLo: lo, beHi: hi, tax1: t1 ? Math.round(t1.rent - t1.buy) : 0, hra1: t1 ? Math.round(t1.hraEx) : 0,
          saleTax: Math.round(end.tax), value: Math.round(end.value) },
        share: (diff >= 0 ? "Buying" : "Renting and investing") + " comes out " + T.money(Math.abs(diff)) + " ahead after " + H + " years in my rent vs buy sums.",
        csv: [head].concat(trows.map(function (x) { return x.cells.map(function (c) { return typeof c === "number" ? Math.round(c) : c; }); }))
      };
    },
    render: function (r) { draw(r); },
    init: function (ctx) {
      var t;
      window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(function () { draw(ctx.last); }, 150); });
    }
  });
})();

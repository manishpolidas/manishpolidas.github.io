/* Total cost of owning a vehicle for N years: the fall in value, loan interest, insurance, fuel, upkeep, tyres and
   parking or tolls, year by year; the cost a month and a km; and what is left as resale value.
   Total = (on-road price - resale value) + interest and fee + running costs = cash paid out + loan still owed - resale. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vo;
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  // Rupees with paise, Indian grouping, never e+ notation (toFixed switches to it at 1e21).
  var km2 = function (x) { return "₹" + (+x).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var EGK = { car: "1,000", two: "600", comm: "3,000", used: "800" };

  TB.tool({
    calc: function (v) {
      var kind = V.kind(v);
      var gst = v.gst || 0, cess = v.cess || 0, road = v.road || 0, reg = v.reg || 0;
      var onroad = v.onroad > 0 ? v.onroad : v.price * (1 + (gst + cess) / 100) + v.price * road / 100 + (v.price > 0 ? reg : 0);
      if (!(onroad > 0)) return { empty: true, emptySub: "Enter the price before taxes, or the on-road price if you know it." };
      var N = v._given.yrs ? Math.round(v.yrs) : 5;
      if (N < 1 || N > 15) return { empty: true, emptySub: "Enter the years you will keep it, from 1 to 15." };
      if (!(v.km > 0)) return { empty: true, emptySub: "Enter the kilometres you drive in a month, such as 1,000." };
      if (v.down > onroad) return { empty: true, emptySub: "The down payment can’t be more than the on-road price (" + T.money(onroad) + ")." };
      var badD = V.ratesBad(v, ["d1", "d2", "d3"]);
      if (badD) return { empty: true, emptySub: badD };
      var rates = V.rates(v, kind, ["d1", "d2", "d3"]);
      var P = onroad - v.down, loanOn = P > 0 && v._given.rate, ten = v._given.ten ? v.ten : kind.ten, s = null;
      if (loanOn) {
        if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9.5." };
        if (!(ten > 0) || Math.round(ten * 12) > 120) return { empty: true, emptySub: "Enter a tenure of 10 years or less." };
        s = L.schedule({ P: P, pct: v.rate, n: Math.round(ten * 12) });
      }
      var fee = loanOn ? P * (v.fee || 0) / 100 : 0;
      var kmYr = v.km * 12, haveFuel = v.eff > 0 && v.fuel > 0;
      var tyreY = v.tyre > 0 && v.life > 0 ? kmYr / v.life * v.tyre : 0;
      var rows = [], tot = { dep: 0, int: 0, ins: 0, fuel: 0, maint: 0, tyre: 0, park: 0, total: 0 }, value = onroad;
      for (var y = 1; y <= N; y++) {
        var nv = onroad * V.retain(rates, y), r = { y: y };
        r.dep = value - nv; value = nv;
        r.int = (y === 1 ? fee : 0);
        for (var k = 12 * (y - 1); k < 12 * y && s && k < s.rows.length; k++) r.int += s.rows[k].interest;
        r.ins = (v.ins || 0) * Math.pow(1 - (v.insdec || 0) / 100, y - 1);
        r.fuel = haveFuel ? kmYr / v.eff * v.fuel * Math.pow(1 + (v.fuelup || 0) / 100, y - 1) : 0;
        r.maint = (v.maint || 0) * Math.pow(1 + (v.maintup || 0) / 100, y - 1);
        r.tyre = tyreY; r.park = (v.park || 0) * 12;
        r.total = r.dep + r.int + r.ins + r.fuel + r.maint + r.tyre + r.park;
        r.value = value;
        ["dep", "int", "ins", "fuel", "maint", "tyre", "park", "total"].forEach(function (c) { tot[c] += r[c]; });
        rows.push(r);
      }
      var resale = value, bal = s && s.rows.length > 12 * N ? s.rows[12 * N - 1].close : 0;
      var paidEmis = 0; if (s) for (var j = 0; j < Math.min(12 * N, s.rows.length); j++) paidEmis += s.rows[j].emi;
      var run = tot.ins + tot.fuel + tot.maint + tot.tyre + tot.park;
      var cashOut = v.down + paidEmis + fee + run;
      var perMonth = tot.total / (12 * N), perKm = tot.total / (kmYr * N);

      var parts = [
        { label: "Fall in value", value: tot.dep }, { label: "Loan interest and fee", value: tot.int }, { label: "Insurance", value: tot.ins },
        { label: "Fuel or charging", value: tot.fuel }, { label: "Upkeep", value: tot.maint }, { label: "Tyres", value: tot.tyre },
        { label: "Parking and tolls", value: tot.park }
      ].filter(function (p) { return p.value > 0.5; });
      var big = parts.slice().sort(function (a, b) { return b.value - a.value; })[0];
      var verdict = "Owning it for " + V.yrs(N) + " costs about <em>" + T.money(tot.total) + "</em>: " + T.money(perMonth) + " a month, " + km2(perKm) + " a km";
      var sub = "You would still have a vehicle worth about " + T.money(resale) + " at the end (an estimate)" + (bal > 0 ? ", with " + T.money(bal) + " of the loan still owed" : "") + ". The biggest part is " + big.label.toLowerCase() + ", " + Math.round(big.value / tot.total * 100) + "% of the total.";

      var head = ["Year", "Fall in value", "Interest and fee", "Insurance", "Fuel", "Upkeep", "Tyres", "Parking, tolls", "Total", "Value at year end"];
      var tr = rows.map(function (r) { return ["Year " + r.y, r.dep, r.int, r.ins, r.fuel, r.maint, r.tyre, r.park, r.total, r.value]; });
      var foot = ["Total", tot.dep, tot.int, tot.ins, tot.fuel, tot.maint, tot.tyre, tot.park, tot.total, ""];
      var mx = Math.max.apply(null, parts.map(function (p) { return p.value; }));
      var html = '<div class="vo-split">' + V.donut(parts, "Where the cost goes: " + parts.map(function (p) { return p.label + " " + Math.round(p.value / tot.total * 100) + "%"; }).join(", ")) + V.legend(parts) + "</div>" +
        '<div class="vo-bars">' + T.bars(parts.map(function (p, i) { return [p.label, p.value, p.value / mx, i === 0 && p === big ? "win" : "mu"]; })) + "</div>";
      var rowsBox = [
        ["Total cost over " + V.yrs(N), tot.total], ["Cost a month", perMonth], ["Cost a km, ₹", km2(perKm)],
        ["Cash you pay out in " + V.yrs(N), cashOut], loanOn ? ["Loan still owed at the end", bal] : null, ["Resale value at the end", resale]
      ].filter(Boolean);
      var hint = "<b>Used for business or a profession?</b> The work share of the interest, depreciation and running costs can be a business expense, which lowers what the vehicle costs after tax. This page counts none of it: see the " +
        V.link("car-loan-tax-calculator", "car loan tax calculator") + " for the deductible share. For an electric vehicle, compare fuels in the " + V.link("ev-vs-petrol-cost-calculator", "EV against petrol calculator") + ".";
      var work = [
        ["On-road price", v.onroad > 0 ? "The on-road price you entered" : T.money(v.price) + " before taxes + GST and cess (" + rt(gst + cess) + ") + road tax (" + rt(road) + " of the price) + registration and other " + T.money(reg), onroad],
        ["Resale value", "On-road price × the fall in value each year (" + rates.map(rt).join(", ") + " for year 1, year 2 and each later year; " + (v._given.d1 || v._given.d2 || v._given.d3 ? "yours where you typed them, else the example for a " + kind.name : "examples for a " + kind.name + ", not forecasts") + ")", resale],
        ["Fall in value", "On-road price − resale value", tot.dep]
      ];
      if (loanOn) {
        work.push(["EMI", rt(v.rate) + " a year on " + T.money(P) + " for " + L.span(s.months) + ", interest monthly on the reducing balance", s.emi]);
        work.push(["Interest and fee", "The interest in the first " + V.yrs(N) + " of EMIs" + (fee ? " + the processing fee of " + T.money(fee) : ""), tot.int]);
      }
      if (haveFuel) work.push(["Fuel or charging", T.money(kmYr).replace("₹", "") + " km a year ÷ " + v.eff + " km per unit × ₹" + v.fuel + (v.fuelup ? ", rising " + rt(v.fuelup) + " a year" : ""), tot.fuel]);
      work.push(["Insurance, upkeep, tyres, parking", "Each yearly figure you entered, with the declines and rises you set", tot.ins + tot.maint + tot.tyre + tot.park]);
      work.push(["Total cost", "Fall in value + interest and fee + running costs. It also equals what you pay out" + (bal > 0 ? ", plus the loan still owed," : "") + " less the resale value", tot.total]);
      var notes = [
        "GST, cess and road tax differ by state, vehicle and year, and some vehicles pay no road tax. The examples are not quotes: enter your own, or the on-road price from the dealer’s quote.",
        "Foreclosure charges, processing fees and the loan-to-value a lender allows depend on the lender: check your loan agreement.",
        "Depreciation rates are examples. Real resale depends on make, condition, kilometres and the market, so treat the end value as an estimate.",
        haveFuel ? "" : "Fuel is not counted: enter the efficiency and fuel price to include it.",
        "A guide, not advice. Interest is worked monthly on the reducing balance; your lender’s rounding can differ by a few rupees."
      ].filter(Boolean);
      var csv = [head].concat(tr.map(function (r) { return r.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }),
        [foot.map(function (x) { return typeof x === "number" ? Math.round(x) : x; })]);
      var n = { total: Math.round(tot.total), month: Math.round(perMonth), km: +perKm.toFixed(3), onroad: Math.round(onroad), resale: Math.round(resale), dep: Math.round(tot.dep),
        interest: Math.round(tot.int), ins: Math.round(tot.ins), fuel: Math.round(tot.fuel), maint: Math.round(tot.maint), tyre: Math.round(tot.tyre), park: Math.round(tot.park),
        cash: Math.round(cashOut), bal: Math.round(bal), emi: s ? Math.round(s.emi) : 0, y1: Math.round(rows[0].total) };
      return {
        verdict: verdict, sub: sub, rows: rowsBox, table: { head: head, rows: tr, foot: foot }, html: html, hint: hint, work: work, notes: notes, n: n, csv: csv,
        share: "Owning my " + kind.name + " for " + V.yrs(N) + " costs about " + T.money(tot.total) + ", " + T.money(perMonth) + " a month."
      };
    },
    render: function (r, v) {
      var k = V.kind(v);
      V.eg({ ten: String(k.ten), rate: k.rate, km: EGK[v.type] || EGK.car, d1: String(k.dep[0]), d2: String(k.dep[1]), d3: String(k.dep[2]) });
    }
  });
})();

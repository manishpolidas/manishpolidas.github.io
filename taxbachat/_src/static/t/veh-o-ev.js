/* EV, petrol, diesel or CNG: two to four ways to power the same kind of vehicle, compared on cost per km, monthly running
   cost, break-even and 5, 8 and 10 years of ownership. Net cost over t years = the fall in value + loan interest + running
   costs. EMI and interest come from loan-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vo;
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  var F = [
    { k: "e", name: "Electric", unit: "km/kWh" },
    { k: "p", name: "Petrol", unit: "km/l" },
    { k: "d", name: "Diesel", unit: "km/l" },
    { k: "c", name: "CNG", unit: "km/kg" }
  ];
  // Example values for the grey hints only; the sums use what you type (or, for resale, the type's example fall in value).
  var EX = {
    car: { e: ["15,00,000", "6", "8,000", "40,000", "45", "15,000"], p: ["12,00,000", "15", "15,000", "35,000", "50"],
      d: ["14,00,000", "18", "17,000", "38,000", "48"], c: ["13,00,000", "22", "15,000", "35,000", "48"], fuel: { e_home: "8", e_pub: "18", p_fuel: "100", d_fuel: "90", c_fuel: "80" }, km: "1,000" },
    two: { e: ["1,20,000", "30", "1,500", "3,000", "40", "3,000"], p: ["90,000", "45", "3,000", "3,500", "45"],
      d: ["", "", "", "", ""], c: ["", "", "", "", ""], fuel: { e_home: "8", e_pub: "18", p_fuel: "100", d_fuel: "90", c_fuel: "80" }, km: "600" },
    comm: { e: ["12,00,000", "4", "12,000", "30,000", "40", "20,000"], p: ["8,00,000", "12", "20,000", "30,000", "45"],
      d: ["9,00,000", "14", "22,000", "32,000", "45"], c: ["8,50,000", "18", "20,000", "30,000", "45"], fuel: { e_home: "8", e_pub: "18", p_fuel: "100", d_fuel: "90", c_fuel: "80" }, km: "3,000" }
  };

  TB.tool({
    calc: function (v) {
      var ty = EX[v.type] ? v.type : "car", kind = V.TYPES[ty];
      var on = F.filter(function (f) { return v["on_" + f.k]; });
      if (on.length < 2) return { empty: true, emptySub: "Choose two to four kinds of vehicle to compare." };
      if (!(v.km > 0)) return { empty: true, emptySub: "Enter the kilometres you drive in a month, such as 1,000." };
      var kmYr = v.km * 12, lp = v._given.lpct ? v.lpct : 0;
      if (lp < 0 || lp > 100) return { empty: true, emptySub: "The loan is a share of the price: enter 0 to 100." };
      var rate = v.rate, ten = v._given.ten ? v.ten : kind.ten;
      if (lp > 0) {
        if (!v._given.rate) return { empty: true, emptySub: "Enter the loan’s interest rate, such as 9.5, or leave the loan share blank for no loan." };
        if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9.5." };
        if (!(ten > 0) || Math.round(ten * 12) > 120) return { empty: true, emptySub: "Enter a tenure of 10 years or less." };
      }
      var dep = kind.dep, ret5def = V.retain(dep, 5), cars = [], i;
      for (i = 0; i < on.length; i++) {
        var f = on[i], k = f.k, g = function (id) { return v[k + "_" + id]; };
        if (!(g("price") > 0)) return { empty: true, emptySub: "Enter the price of the " + f.name.toLowerCase() + " vehicle." };
        if (!(g("eff") > 0)) return { empty: true, emptySub: "Enter the " + f.name.toLowerCase() + " vehicle’s efficiency in " + f.unit + "." };
        var fp;
        if (k === "e") {
          if (!(v.e_home > 0)) return { empty: true, emptySub: "Enter the price of a unit of electricity at home, in ₹ a kWh." };
          var sh = v._given.e_share ? Math.min(100, Math.max(0, v.e_share)) : 100;
          if (sh < 100 && !(v.e_pub > 0)) return { empty: true, emptySub: "Enter the price of a unit at a public charger, or set the home share to 100." };
          fp = (v.e_home * sh + (v.e_pub || 0) * (100 - sh)) / 100;
        } else {
          fp = v[k + "_fuel"];
          if (!(fp > 0)) return { empty: true, emptySub: "Enter the " + f.name.toLowerCase() + " price, in ₹ a " + (k === "c" ? "kg" : "litre") + "." };
        }
        var sub = k === "e" ? (v.e_sub || 0) : 0, net = Math.max(0, g("price") - sub), loan = net * lp / 100;
        // The share kept after t years: the yearly example rates for the kind (as on the total cost of ownership page),
        // or, when you enter what is left after 5 years, that share spread evenly over each year.
        var typed = !!g("res"), res5 = typed ? Math.min(100, g("res")) / 100 : ret5def, ann = Math.pow(res5, 1 / 5);
        var kept = typed ? (function (a) { return function (t) { return Math.pow(a, t); }; })(ann) : function (t) { return V.retain(dep, t); };
        var fuelKm = fp / g("eff"), batt = k === "e" ? (v.e_batt || 0) : 0;
        var run = fuelKm * kmYr + (g("maint") || 0) + (g("ins") || 0) + batt;
        var sch = loan > 0 ? L.schedule({ P: loan, pct: rate, n: Math.round(ten * 12) }) : { rows: [], emi: 0, interest: 0 };
        cars.push({ f: f, net: net, loan: loan, down: net - loan, kept: kept, typed: typed, fp: fp, fuelKm: fuelKm, run: run, batt: batt, sub: sub, sch: sch,
          price: g("price"), res5: res5 });
      }
      var intTo = function (c, m) { var s = 0; for (var j = 0; j < Math.min(m, c.sch.rows.length); j++) s += c.sch.rows[j].interest; return s; };
      var cost = function (c, m) { return c.net * (1 - c.kept(m / 12)) + intTo(c, m) + c.run * m / 12; };
      var YS = [5, 8, 10];
      cars.forEach(function (c) {
        c.t = YS.map(function (y) { return cost(c, 12 * y); });
        c.cpk5 = c.t[0] / (kmYr * 5);
        c.runMonth = c.run / 12;
        c.runKm = c.run / kmYr;
      });
      var ref = cars[0];   // the electric vehicle if ticked (it is first), else the first one ticked
      cars.forEach(function (c) {
        if (c === ref) return;
        var d = function (m) { return cost(ref, m) - cost(c, m); };
        if (d(1) <= 0) { c.be = { start: true }; return; }
        for (var m = 2; m <= 180; m++) {
          if (d(m) <= 0) {
            var d0 = d(m - 1), d1 = d(m), mm = m - 1 + d0 / (d0 - d1);
            c.be = { months: mm, km: mm / 12 * kmYr }; return;
          }
        }
        c.be = { never: true };
      });

      var best = function (j) { return cars.slice().sort(function (a, b) { return a.t[j] - b.t[j]; })[0]; };
      var b5 = best(0), b8 = best(1), b10 = best(2);
      var verdict = "Over 8 years, the <em>" + b8.f.name.toLowerCase() + "</em> vehicle costs the least to own: " + T.money(b8.t[1]) + " in all";
      var km8 = (kmYr * 8).toLocaleString("en-IN");
      var sub = (b5 === b8 && b8 === b10 ? "It is also the cheapest over 5 and over 10 years. " :
        "The cheapest over 5 years is " + b5.f.name.toLowerCase() + " and over 10 years " + b10.f.name.toLowerCase() + ". ") +
        "That is " + km8 + " km of driving at " + v.km.toLocaleString("en-IN") + " km a month, counting the fall in value, loan interest and running costs. Prices and efficiency are your inputs, and resale is a guess.";

      var head = [""].concat(cars.map(function (c) { return c.f.name; }));
      var row = function (label, fn, cls) { var r = [label].concat(cars.map(fn)); return cls ? { cls: cls, cells: r } : r; };
      var d2 = function (x) { return "₹" + (Math.round(x * 100) / 100).toFixed(2); };
      var yrs = function (m) { return m / 12 < 1 ? Math.round(m) + " months" : (Math.round(m / 12 * 10) / 10) + " years"; };
      var tr = [
        row("Price you pay, after any subsidy", function (c) { return c.net; }),
        row("Fuel or electricity, a km", function (c) { return d2(c.fuelKm); }),
        row("Running cost, a month", function (c) { return c.runMonth; }),
        row("Running cost, a km", function (c) { return d2(c.runKm); }),
        row("EMI, a month", function (c) { return c.loan > 0 ? c.sch.emi : "No loan"; }),
        row("All-in cost, a km (5 years)", function (c) { return d2(c.cpk5); }),
        row("Total cost, 5 years", function (c) { return c.t[0]; }, "hi"),
        row("Total cost, 8 years", function (c) { return c.t[1]; }, "hi"),
        row("Total cost, 10 years", function (c) { return c.t[2]; }, "hi"),
        row("Break-even against the " + ref.f.name.toLowerCase(), function (c) {
          if (c === ref) return "—";
          return c.be.start ? "Cheaper from day one" : c.be.never ? "Not in 15 years" : yrs(c.be.months) + ", " + Math.round(c.be.km / 100) * 100 + " km";
        })
      ];
      var mx = Math.max.apply(null, cars.map(function (c) { return c.t[1]; }));
      var html = "<h3 class=\"vo-h\">Total cost over 8 years</h3>" + T.bars(cars.map(function (c) {
        return [c.f.name, c.t[1], c.t[1] / mx, c === b8 ? "win" : "mu"];
      }));
      var hint = "", ev = cars.filter(function (c) { return c.f.k === "e"; })[0];
      if (ev) hint = "<b>Tax on an EV loan.</b> Section 80EEB (now 132) covers loan interest only on EV loans sanctioned from 1 April 2019 to 31 March 2023, and only in the old regime. A loan you take now does not qualify, so nothing is counted here. See the " +
        V.link("ev-tax-benefit-calculator", "EV tax benefit calculator") + ". State subsidies and road-tax waivers change often: enter what you will actually get in the EV subsidy field.";
      var work = [["Kilometres", v.km.toLocaleString("en-IN") + " a month × 12 = " + kmYr.toLocaleString("en-IN") + " a year", ""]];
      cars.forEach(function (c) {
        var n = c.f.name;
        work.push([n + ": fuel a km", (c.f.k === "e" ? "Blended price of " + d2(c.fp) + " a kWh (home and public charging)" : "Price " + d2(c.fp) + " a " + (c.f.k === "c" ? "kg" : "litre")) + " ÷ " + c.f.unit, d2(c.fuelKm)]);
        work.push([n + ": running cost a year", "Fuel for " + kmYr.toLocaleString("en-IN") + " km + upkeep + insurance" + (c.batt ? " + battery reserve" : ""), c.run]);
        work.push([n + ": value kept after 5 years", rt(c.res5 * 100) + " of the price" + (c.typed ? ", as you entered; we shrink it by the same share each year" :
          " (the example for this kind of vehicle): it loses " + dep[0] + "% in year 1, " + dep[1] + "% in year 2 and " + dep[2] + "% of what is left each later year"), c.net * c.res5]);
        if (c.loan > 0) work.push([n + ": EMI", rt(rate) + " a year on " + T.money(c.loan) + " (" + rt(lp) + " of the price) for " + L.span(Math.round(ten * 12)), c.sch.emi]);
      });
      work.push(["Total cost over t years", "Price after subsidy × (1 − share kept after t years) + loan interest paid in those years + running cost × t. The down payment is not added: the fall in value already counts the money tied up in the vehicle", ""]);
      work.push(["Break-even", "The first month when the " + ref.f.name.toLowerCase() + " has cost no more than the other, by the total cost above, checked month by month for up to 15 years", ""]);
      var notes = [
        "Battery replacement: warranty terms and battery prices vary by maker and change over time. The yearly reserve is your estimate; leave it blank to ignore it.",
        "Subsidies, road-tax waivers and registration charges vary by state and vehicle. Enter only what you expect to receive. Interest is worked monthly on the reducing balance.",
        "Fuel and electricity prices are inputs and will change. Public charging is dearer than home charging: the home share sets the blend.",
        "A guide to compare options, not advice. For a vehicle used in business, see the " + V.link("car-loan-tax-calculator", "car loan tax calculator") + "; for all costs of one vehicle, the " + V.link("vehicle-total-cost-of-ownership", "vehicle total cost of ownership calculator") + "."
      ];
      var csv = [head].concat(tr.map(function (r) { var c = Array.isArray(r) ? r : r.cells; return c.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }));
      var n = { cars: cars.length, best8: b8.f.k };
      cars.forEach(function (c) {
        var k = c.f.k;
        n[k + "_cpk"] = +c.fuelKm.toFixed(3); n[k + "_run"] = Math.round(c.runMonth); n[k + "_emi"] = Math.round(c.sch.emi);
        n[k + "_t5"] = Math.round(c.t[0]); n[k + "_t8"] = Math.round(c.t[1]); n[k + "_t10"] = Math.round(c.t[2]); n[k + "_cpk5"] = +c.cpk5.toFixed(2);
        n[k + "_be"] = c === ref ? null : c.be.start ? 0 : c.be.never ? -1 : +c.be.months.toFixed(1);
      });
      return {
        verdict: verdict, sub: sub, table: { head: head, rows: tr }, html: html, hint: hint || undefined, work: work, notes: notes, n: n, csv: csv,
        share: "Over 8 years the " + b8.f.name.toLowerCase() + " " + kind.name + " costs least to own: " + T.money(b8.t[1]) + "."
      };
    },
    render: function (r, v) {
      var ty = EX[v.type] ? v.type : "car", ex = EX[ty];
      F.forEach(function (f) {
        var box = document.getElementById("evb_" + f.k);
        if (box) box.hidden = !v["on_" + f.k];
        var e = ex[f.k], ids = ["price", "eff", "maint", "ins", "res"].concat(f.k === "e" ? ["batt"] : []);
        ids.forEach(function (id, i) { var el = document.getElementById(f.k + "_" + id); if (el && e[i]) el.setAttribute("placeholder", e[i]); });
      });
      V.eg(ex.fuel); V.eg({ km: ex.km, ten: String(V.TYPES[ty].ten), rate: V.TYPES[ty].rate });
    }
  });
})();

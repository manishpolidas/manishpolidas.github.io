/* Electricity bill by appliance: units, cost of each, the bill from the slabs the visitor typed, and whether a
   replacement pays for itself. No rate is built in. Appliance names come from the page's own list, never typed text. */
(function () {
  var T = TB.T, M = T.money;
  var stop = function (t) { return { empty: true, emptySub: t }; };
  var r1 = function (x) { return (Math.round(x * 10) / 10).toLocaleString("en-IN"); };
  var NAME = { ac: "AC", fridge: "Fridge", fan: "Fan", light: "Light", geyser: "Geyser", cooler: "Air cooler", tv: "TV", wash: "Washing machine",
    pump: "Water pump", iron: "Iron", cook: "Induction cooktop", oven: "Microwave or oven", pc: "Computer", ev: "Vehicle charging", other: "Something else" };
  var span = function (m) {
    var y = Math.floor(m / 12), k = m % 12;
    return (y ? y + (y === 1 ? " year" : " years") : "") + (y && k ? " " : "") + (k || !y ? k + (k === 1 ? " month" : " months") : "");
  };

  // The charge for u units. slabs: [{to: limit or Infinity, rate}]; whole: every unit at the rate of the slab reached.
  function energy(u, slabs, whole) {
    var c = 0, from = 0, i;
    if (whole) { for (i = 0; i < slabs.length; i++) if (u <= slabs[i].to + 1e-9) return u * slabs[i].rate; return 0; }
    for (i = 0; i < slabs.length && u > from; i++) { c += (Math.min(u, slabs[i].to) - from) * slabs[i].rate; from = slabs[i].to; }
    return c;
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, on = function (k, i) { return g[k + "_" + i]; };
      var A = [], raw = T.list(v, "ap"), j, i;
      for (j = 0; j < raw.length; j++) {
        var a = raw[j], no = j + 1; i = a._i;
        if (!on("w", i) && !on("y", i) && !on("h", i)) continue;   // a row not filled in yet
        var q = on("q", i) ? a.q : 1, d = on("d", i) ? a.d : 30, u;
        if (a.y > 0) u = a.y * q / 12;
        else {
          if (!(a.w > 0)) return stop("Enter the watts for appliance " + no + ", or its units a year from the star label.");
          if (!on("h", i)) return stop("Enter the hours a day for appliance " + no + ".");
          if (a.h > 24) return stop("Check the hours for appliance " + no + ": a day has 24.");
          if (d > 31) return stop("Check the days for appliance " + no + ": a month has up to 31.");
          u = a.w * q * a.h * d / 1000;
        }
        A.push({ no: no, k: a.k, q: q, h: a.h, d: d, w: a.w, y: a.y, u: u });
      }
      if (!A.length) return stop("Add an appliance: its watts and the hours it runs in a day.");
      A.forEach(function (x) {
        var twin = A.filter(function (z) { return z.k === x.k; }).length > 1;
        x.name = (NAME[x.k] || NAME.other) + (twin ? " (appliance " + x.no + ")" : "");
      });
      var units = A.reduce(function (s, x) { return s + x.u; }, 0);
      if (!(units > 0)) return stop("Enter the hours each appliance runs: the list comes to 0 units.");

      // Slabs, in order, the last one open-ended.
      var S = [], sl = T.list(v, "sl"), prev = 0;
      sl = sl.filter(function (s) { return on("rt", s._i) || on("up", s._i); });
      for (j = 0; j < sl.length; j++) {
        i = sl[j]._i;
        if (!on("rt", i)) return stop("Enter the rate for slab " + (j + 1) + ", in rupees a unit.");
        var last = j === sl.length - 1, open = !on("up", i);
        if (open && !last) return stop("Enter the unit limit for slab " + (j + 1) + ". Only the last slab can be left blank.");
        if (!open && !(sl[j].up > prev)) return stop("Check slab " + (j + 1) + ": its limit must be more than the slab before it.");
        S.push({ to: open ? Infinity : sl[j].up, rate: sl[j].rt }); prev = sl[j].up;
      }
      var sorted = A.slice().sort(function (x, y) { return y.u - x.u; }), top = sorted[0];
      if (!S.length) {
        return {
          verdict: "Your " + top.name + " uses the most: <em>" + r1(top.u) + " units</em> a month",
          sub: "The whole list comes to " + r1(units) + " units. Add the rates from your bill to see the cost.",
          table: { head: ["Appliance", "Units a month"], rows: sorted.map(function (x) { return [x.name, r1(x.u)]; }) },
          n: { units: units, top: top.no }
        };
      }
      var mtr = v.e_mtr > 0 ? v.e_mtr : 0;
      if (units > S[S.length - 1].to) return stop("Add one more slab: your list comes to " + r1(units) + " units, above your last limit of " + r1(S[S.length - 1].to) + ".");
      if (v.e_duty > 100) return stop("Check the duty: enter 0 to 100 per cent.");

      var whole = v.e_how === "all", oth = v.e_oth || 0, fix = v.e_fix || 0, du = (v.e_duty || 0) / 100;
      var cost = function (u) { u = Math.max(0, u); return (energy(u, S, whole) + u * oth) * (1 + du); };
      var var_ = cost(units), bill = var_ + fix;
      sorted.forEach(function (x) { x.c = var_ * x.u / units; x.stop = var_ - cost(units - x.u); });

      var hints = [], xr = null;
      if (mtr) {
        var gap = units - mtr, off = Math.abs(gap) / mtr;
        hints.push(off <= 0.1 ? "<b>Your list is close to the meter:</b> " + r1(units) + " units against " + r1(mtr) + "."
          : "<b>Your list is " + r1(Math.abs(gap)) + " units " + (gap > 0 ? "above" : "below") + " your bill of " + r1(mtr) + ".</b> " +
            (gap > 0 ? "Lower the hours of things that switch on and off, such as an AC or fridge." : "Something may be missing from the list, or runs longer than you think."));
      }
      if (v.x_row) {
        var o = A.filter(function (x) { return x.no === +v.x_row; })[0];
        if (!o) return stop("Choose an appliance that is filled in above to replace.");
        var nu = 0;
        if (v.x_y > 0 && !(o.y > 0)) return stop("Enter the watts of the new one, not its units a year: you used watts for the old one.");
        if (v.x_y > 0) nu = v.x_y * o.q / 12;
        else if (v.x_w > 0 && !(o.y > 0)) nu = v.x_w * o.q * o.h * o.d / 1000;
        else if (v.x_w > 0) return stop("Enter the units a year of the new one: you used the star label for the old one.");
        else return stop("Enter the watts of the new one, or its units a year.");
        var mo = g.x_m ? v.x_m : 12;
        // A label figure is for the whole year, already spread over 12 months here.
        if (o.y > 0) mo = 12;
        if (!(mo > 0 && mo <= 12)) return stop("Check the months a year: enter 1 to 12.");
        var less = o.u - nu, mSave = var_ - cost(units - less), ySave = mSave * mo;
        xr = { o: o, nu: nu, less: less, m: mSave, y: ySave, mo: mo, p: v.x_p || 0 };
        xr.pay = ySave > 0.005 && xr.p > 0 ? Math.ceil(xr.p / ySave * 12 - 1e-6) : null;
        if (less <= 0) hints.unshift("<b>The new one would not use less electricity.</b> It needs " + r1(nu) + " units a month against " + r1(o.u) + " now.");
        else hints.unshift("<b>Replacing the " + o.name + " saves about " + M(ySave) + " a year.</b> " + (xr.pay === null ? "Enter its price to see when that pays for it."
          : "The price of " + M(xr.p) + " comes back in about " + span(xr.pay) + "." + (xr.pay > 120 ? " That is a long time: it may make more sense when the old one fails." : "")));
      }

      var table = { head: ["Appliance", "Units a month", "Its share of the bill", "Saved if you stop using it"], cls: "eb-t",
        rows: sorted.map(function (x, k) { return { cls: k ? "" : "hi", cells: [x.name, r1(x.u), x.c, x.stop] }; }) };
      if (fix) table.rows.push(["Fixed charge", "", fix, ""]);
      table.foot = ["Total", r1(units), bill, ""];

      var work = sorted.map(function (x) {
        return [x.name, x.y > 0 ? r1(x.y) + " units a year × " + x.q + " ÷ 12" : r1(x.w) + " watts × " + x.q + " × " + r1(x.h) + " hours × " + r1(x.d) + " days ÷ 1,000", r1(x.u) + " units"];
      });
      if (whole) work.push(["Unit charges", r1(units) + " units, all at the rate of the slab you reach", energy(units, S, true)]);
      else {
        var from = 0;
        S.forEach(function (s) {
          if (units <= from) return;
          var n = Math.min(units, s.to) - from;
          work.push([s.to === Infinity ? "Units above " + r1(from) : "Units up to " + r1(s.to), r1(n) + " × ₹" + s.rate, n * s.rate]);
          from = s.to;
        });
      }
      if (oth) work.push(["Extra charge on each unit", r1(units) + " × ₹" + oth, units * oth]);
      if (du) work.push(["Electricity duty", v.e_duty + "% of the unit charges", var_ - var_ / (1 + du)]);
      if (fix) work.push(["Fixed charge", "", fix]);
      work.push(["Bill for the month", "", bill]);
      if (xr && xr.less > 0) work.push(["Units saved by the new one", r1(xr.o.u) + " − " + r1(xr.nu), r1(xr.less) + " units"],
        ["Saved a month", "The bill now less the bill with the new one", xr.m], ["Saved a year", M(xr.m) + " × " + xr.mo + " months", xr.y]);

      return {
        verdict: "Your " + top.name + " costs the most: about <em>" + M(top.c) + "</em> of a " + M(bill) + " bill",
        sub: "It uses " + r1(top.u) + " of " + r1(units) + " units a month. Without it the bill would be about " + M(top.stop) + " lower.",
        rows: [["Units a month", r1(units)], ["Estimated bill", bill], ["Average cost of a unit", "₹" + (bill / units).toFixed(2)],
          xr && xr.less > 0 ? ["Saved a year by replacing the " + xr.o.name, xr.y] : null].filter(Boolean),
        html: "<h3>Where the units go</h3>" + T.bars(sorted.slice(0, 6).map(function (x, k) { return [x.name, x.c, x.u / top.u, k ? "mu" : "acc"]; })),
        table: table, hint: hints.map(function (h) { return "<p>" + h + "</p>"; }).join("") || undefined, work: work,
        notes: [whole ? "All your units are priced at the rate of the slab you reach, as you chose." : "Each slab’s units are priced at that slab’s own rate.",
          "Duty is added on unit charges only. Some states also charge it on the fixed charge."],
        n: { units: units, bill: bill, top: top.no, topc: top.c, topstop: top.stop, less: xr ? xr.less : 0, m: xr ? xr.m : 0, y: xr ? xr.y : 0, pay: xr ? xr.pay : null }
      };
    }
  });
})();

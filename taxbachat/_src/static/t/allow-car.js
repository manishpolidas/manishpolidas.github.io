/* Company car perquisite: the taxable value of a car from your employer under rule 15(3) of the Income-tax Rules,
   2026 (Table II), the tax it costs at your rate, and how that compares with taking the car budget as salary and
   running your own car. Uses TB.allow from allow-common.js and the
   ₹4 lakh salary line from loan-lib.js (TB.loan.carPerkFree). */
(function () {
  var T = TB.T, A = TB.allow, R = Math.round, M = T.money;

  TB.tool({
    render: function (r, v) { A.toggle(v); },
    calc: function (v) {
      var mo = v._given.months ? v.months : 12;
      if (!(mo > 0) || mo > 12) return { empty: true, emptySub: "Months you had the car should be from 1 to 12." };
      var small = v.cc !== "big", drv = !!v.drv, own = v.own === "me" ? "me" : "emp", use = v.use || "both";
      var band = small ? "up to 1.6 litres, or electric" : "above 1.6 litres";
      var V = 0, per = 0, how = [], why = "";

      if (use === "off") {
        why = "A car used only for work isn’t a perk, as long as your employer keeps a log of official trips and certifies them. Driving between home and office doesn’t count as private use.";
      } else if (own === "emp" && TB.loan.carPerkFree(v.salary)) {
        why = "With a salary of ₹4 lakh or less, a car from your employer isn’t a taxable perk (rule 17), unless you are a director of the company or have a substantial interest in it.";
      } else if (own === "emp" && use === "both") {
        var base = v.run === "ee" ? (small ? 2000 : 3000) : (small ? 5000 : 7000);
        per = base + (drv ? 3000 : 0);
        V = per * mo;
        how.push(["Value a month", (v.run === "ee" ? "You pay for private running" : "Your employer pays the running costs") + ", engine " + band + ": " + M(base) + (drv ? ", plus " + M(3000) + " for the driver" : ""), per],
          ["For the year", M(per) + " × " + (+mo.toFixed(1)) + " months", V]);
      } else if (own === "emp") {
        if (!v.runc && !v.lease && !v.cost) return { empty: true, emptySub: "For a car used only privately, enter what your employer spends on it: running costs, lease rent or the car’s cost." };
        var wear = R(0.1 * v.cost * mo / 12);
        V = Math.max(0, R(v.runc + v.lease + wear - v.rec));
        how.push(["Running and upkeep, driver included", "What your employer spends in the year", v.runc]);
        if (v.lease) how.push(["Lease or hire charges", "", v.lease]);
        if (wear) how.push(["Wear and tear", "10% a year of the car’s cost " + M(v.cost) + (mo < 12 ? ", for " + (+mo.toFixed(1)) + " months" : ""), wear]);
        if (v.rec) how.push(["Less what you pay your employer for it", "", -v.rec]);
        how.push(["Taxable value", "", V]);
      } else {
        if (!v.reimb) return { empty: true, emptySub: "Enter what your employer pays or repays you for running your car in the year." };
        if (use === "both" && v.log) {
          var off = (small ? 5000 : 7000) + (drv ? 3000 : 0);
          V = Math.max(0, v.reimb - off * mo);
          how.push(["Paid or repaid by your employer", "Fuel, upkeep" + (drv ? ", driver" : ""), v.reimb],
            ["Less the official-use amount", M(off) + " a month × " + (+mo.toFixed(1)) + " months", -off * mo], ["Taxable value", "", V]);
        } else {
          V = v.reimb;
          how.push(["Paid or repaid by your employer", use === "priv" ? "All of it is for private use" : "Without a trip log, all of it can be taxed", v.reimb]);
        }
      }

      var t = null, rg = v.regime === "old" ? "old" : "new";
      if (v.salary) {
        var o = { regime: rg, other: v.other, age: v.age, dedOld: v.ded };
        var t0 = TB.tax.compute(Object.assign({ salary: v.salary }, o)), t1 = TB.tax.compute(Object.assign({ salary: v.salary + V }, o));
        t = { t0: t0.total, t1: t1.total, cost: t1.total - t0.total };
        if (v.k) {
          var tk = TB.tax.compute(Object.assign({ salary: v.salary + v.k }, o));
          t.cash = tk.total - t0.total; t.gain = t.cash - t.cost;
        }
      }

      var verdict = V ? "The car adds <em>" + M(V) + "</em> to your taxable salary" : "<em>" + M(0) + "</em>: the car isn’t taxed as a perk";
      var sub = V ? (per ? "That is " + M(per) + " a month, whatever the car really costs. " : "") +
        (t ? "In the " + A.name(rg) + " it costs you " + M(t.cost) + " in tax, " + T.pct(t.cost / V, 1) + " of the value." : "Add your salary to see the tax it costs.") : why;
      var hint = "";
      if (t && v.k) hint = t.gain > 0 ? "<b>The company car saves you " + M(t.gain) + " a year.</b> Taking the " + M(v.k) + " car budget as salary would cost " + M(t.cash) + " in tax; with the car you are taxed on " + M(V) + " instead, costing " + M(t.cost) + "." :
        t.gain < 0 ? "<b>Salary is cheaper here.</b> Taking the " + M(v.k) + " as salary costs " + M(t.cash) + " in tax against " + M(t.cost) + " for the car: the car costs you " + M(-t.gain) + " more in tax a year." :
        "<b>Salary costs no more here.</b> Taking the " + M(v.k) + " as salary costs " + M(t.cash) + " in tax against " + M(t.cost) + " for the car.";
      else if (V && per) hint = "<b>Compare it with salary.</b> Enter what the car costs your employer a year (lease, fuel, upkeep, insurance, driver) to see the tax you save over taking that money as salary.";
      if (own === "emp" && use !== "off" && !why) hint += (hint ? " " : "") + "Leaving the job, or buying the car at the end of a lease, can bring its own tax: ask your employer for the lease terms.";

      return {
        verdict: verdict, sub: sub,
        cmp: t && v.k ? [
          { label: "Company car: tax a year", value: t.cost, win: t.cost <= t.cash, rows: [["Taxed on", V]] },
          { label: "Take it as salary: tax a year", value: t.cash, win: t.cash < t.cost, rows: [["Taxed on", v.k]] }
        ] : null,
        rows: [["Taxable value for the year", V], per ? ["A month", per] : null, t ? ["Tax it costs you", t.cost] : null,
          t ? ["Your tax without the car", t.t0] : null, t ? ["Your tax with it", t.t1] : null, t && v.k ? (t.gain < 0 ? ["Extra tax over taking it as salary", -t.gain] : ["Tax saved over taking it as salary", t.gain]) : null],
        hint: hint,
        work: how.concat(t ? [["Your tax without the car", A.name(rg), t.t0], ["Your tax with it", "", t.t1], ["Tax the car costs", "", t.cost]] : [],
          t && v.k ? [["Tax if paid as salary instead", M(v.k) + " more salary", t.cash], t.gain < 0 ? ["Extra tax with the car", "", -t.gain] : ["Saved with the car", "", t.gain]] : []),
        notes: ["The car is taxed the same way in both regimes.",
          why && V === 0 ? why : "These are the values in rule 15 of the Income-tax Rules, 2026, from 1 April 2026. An electric car counts with cars up to 1.6 litres."],
        n: { value: V, month: per, cost: t ? t.cost : 0, cash: t && v.k ? t.cash : 0, gain: t && v.k ? t.gain : 0 },
        share: V ? "My company car adds " + M(V) + " a year to my taxable salary." : "My company car isn’t taxed as a perk.",
        csv: [["Item", "How", "Amount"]].concat(how.map(function (h) { return [h[0], T.strip(h[1]), h[2]]; }),
          t ? [["Tax the car costs", "", t.cost]] : [], t && v.k ? [["Tax if paid as salary", "", t.cash]] : [])
      };
    }
  });
})();

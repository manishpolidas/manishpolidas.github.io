/* Education cost planner: today's cost grown by education inflation, the corpus needed when the course starts,
   and the monthly saving after what is already put away. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, P = window.PLX;
  var C = {
    school: { n: "School", start: 5, dur: 12, cost: 1800000 },
    ug: { n: "Indian undergraduate degree", start: 18, dur: 4, cost: 1200000 },
    pg: { n: "Indian postgraduate degree", start: 22, dur: 2, cost: 1200000 },
    abroad: { n: "Postgraduate degree abroad", start: 22, dur: 2, cost: 5000000 }
  };

  // Round 90: a life-path page borrows this sum, so away from its own page the script only registers it.
  var own = document.querySelector('#tf[data-tool="education-cost-planner"]');
  (own || !document.getElementById("tf") ? TB.tool : function (c) { TB.calc["education-cost-planner"] = c.calc; })({
    calc: function (v) {
      var c = C[v.course] || C.ug;
      if (!v._given || !v._given.age) return { empty: true, emptySub: "Enter your child’s age, in years. For a baby, type 0." };
      var age = v.age;
      if (age > 40) return { empty: true, emptySub: "Enter the child’s age in years, such as 8." };
      var end = c.start + c.dur;
      if (age >= end) return { empty: true, emptySub: "At " + age + " this course would already be over. Choose a later course." };
      var total = P.pick(v, "cost", c.cost), infl = P.pick(v, "infl", 8) / 100, r = P.pick(v, "ret", 8) / 100;
      var t0 = Math.max(0, c.start - age), left = Math.min(c.dur, end - age), per = total / c.dur;
      var years = [], fut = 0, corpus = 0;
      for (var k = 0; k < left; k++) {
        var cost = per * Math.pow(1 + infl, t0 + k);
        years.push([R(t0 + k), cost]);
        fut += cost; corpus += cost / Math.pow(1 + r, k);
      }
      var months = R(t0 * 12), sv = v.save;
      var grown = sv * Math.pow(1 + r, t0), short = Math.max(0, corpus - grown);
      var monthly = months >= 1 ? P.sip(short, r, months) : 0, lump = months >= 1 ? 0 : short;
      var tcs1 = (v.course === "abroad") ? Math.max(0, years[0][1] - 1000000) * 0.02 : 0;

      var verdict = short ? (months >= 1 ? "Save about <em>" + M(R(monthly)) + "</em> a month" : "You need <em>" + M(R(short)) + "</em> now") : "Your savings already cover this goal";
      var sub = "The course costs about " + M(R(fut)) + " in total at future prices" + (t0 ? ", starting in " + R(t0 * 10) / 10 + " years." : ", and has already started.");
      var work = [
        ["Cost today", c.n + (left < c.dur ? ": " + left + " of " + c.dur + " years left, " + M(R(per * left)) + " of " + M(total) : ""), R(per * left)],
        ["First year’s cost grown at " + T.pct(infl, 1), "Education inflation is an estimate. " + M(R(per)) + " a year × " + Math.pow(1 + infl, t0).toFixed(4) + " for " + R(t0 * 10) / 10 + " years", R(years[0][1])],
        ["Total cost at future prices", left + " years added up", R(fut)],
        ["Needed when the course starts", "Each later year’s fee discounted at " + T.pct(r, 1) + ", since the money stays invested", R(corpus)],
        ["Less your savings grown to then", M(sv) + " × " + Math.pow(1 + r, t0).toFixed(4), -R(grown)],
        ["Still to build", "", R(short)]
      ];
      if (months >= 1 && short) work.push(["Monthly saving", months + " months at " + T.pct(r, 1) + " a year, saved at each month’s end", R(monthly)]);
      var tb = { head: ["Year of course", "Years from now", "Cost then"], rows: years.map(function (y, i) { return [String(i + 1), String(y[0]), R(y[1])]; }), foot: ["Total", "", R(fut)] };
      var hint = tcs1 ? "<b>TCS on money sent abroad.</b> Your own money above ₹10 lakh in a year attracts 2% TCS: about " + M(R(tcs1)) + " in year 1 on this estimate, and none if the money comes from an education loan from a specified institution. You claim it back against your tax. See the <a href=\"../tcs-calculator/\">TCS calculator</a>." : "";
      return {
        verdict: verdict, sub: sub, table: tb, hint: hint, work: work,
        rows: [["Today’s cost", R(per * left)], ["Total at future prices", R(fut)], ["Needed at course start", R(corpus)], ["Your savings grown", R(grown)], ["Still to build", R(short)], monthly ? ["Monthly saving", R(monthly)] : null],
        notes: ["Education inflation and return are assumptions, not forecasts. Check the fees of the colleges you have in mind and run this again every year."],
        n: { future: R(fut), corpus: R(corpus), short: R(short), monthly: R(monthly), lump: R(lump), tcs1: R(tcs1), first: R(years[0][1]) }
      };
    }
  });
})();

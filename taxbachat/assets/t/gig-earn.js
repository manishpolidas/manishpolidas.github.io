/* Gig worker earnings calculator (tools/gig_earnings.py): what a delivery or cab-app worker keeps for each hour after fuel,
   app fees, repairs, vehicle rent or EMI and other costs, and after the income tax to set aside. Every price and fee is the
   visitor's own. Tax: TB.tax.both on the year's profit, with and without the app work; no presumptive scheme, and neither the
   EMI nor wear on an owned vehicle is taken off (said on the page). TB.biz.show (biz-common.js) switches the fuel fields. */
(function () {
  var T = TB.T, M = T.money, MAXH = 744;  // hours in a 31-day month
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var r2 = function (x) { return Math.round(x * 100) / 100; };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var sg = function (x) { return x < 0 ? "−" + M(-x) : M(x); };

  TB.tool({
    calc: function (v) {
      var pay = n0(v.pay), tips = n0(v.tips), hrs = n0(v.hrs), ord = n0(v.ord), byKm = v.fuelm !== "bill";
      if (!(pay + tips)) return { empty: true, emptySub: "Enter what the apps paid you in a normal month." };
      if (hrs > MAXH) return { empty: true, emptySub: "Enter the hours for one month: no month has more than " + MAXH + "." };
      var km = n0(v.km), kmpl = n0(v.kmpl), lp = n0(v.lp), fuel = 0;
      if (byKm && km) {
        if (!kmpl) return { empty: true, emptySub: "Enter how many km you get from one litre, or switch to your monthly fuel bill." };
        if (!lp) return { empty: true, emptySub: "Enter the price you pay for one litre, or switch to your monthly fuel bill." };
        fuel = Math.round(km / kmpl * lp);
      } else if (!byKm) fuel = n0(v.fuel);

      var fees = n0(v.fees), rep = n0(v.rep), rent = n0(v.rent), emi = n0(v.emi), oth = n0(v.oth), tds = n0(v.tds);
      var got = pay + tips, run = fuel + fees + rep + rent + oth, costs = run + emi, left = got - costs;
      var mon = Math.min(12, Math.round(n0(v.mon))) || 12, age = n0(v.age), sal = n0(v.sal), other = n0(v.other);

      // The year: tax with the app work less tax without it, each in the regime that costs less.
      var profit = Math.max(0, (got + tds - run) * mon);
      var tax = function (p) { return TB.tax.both({ age: age, salary: sal, other: other + p, dedOld: 0, dedNew: 0 }); };
      var W = tax(profit), N = tax(0), extra = Math.max(0, W[W.best].total - N[N.best].total);
      var mtax = Math.round(extra / mon), aside = Math.max(0, mtax - tds), back = Math.max(0, tds - mtax);
      var keep = left - aside;
      var hour = hrs ? keep / hrs : 0, gross = hrs ? got / hrs : 0, per = ord ? keep / ord : 0;

      var verdict = keep < 0 ? "Your costs are <em>" + M(-keep) + "</em> a month more than the work pays"
        : hrs ? "You really earn <em>" + M(hour) + "</em> an hour" : "You keep <em>" + M(keep) + "</em> a month";
      var sub = (keep < 0 ? "The apps paid " + M(got) + "; your costs" + (aside ? " and tax" : "") + " come to " + M(costs + aside) + "."
        : (hrs ? "That is " + M(keep) + " a month. Before costs it looks like " + M(gross) + " an hour." : "Add your hours to see what that is for each hour.")) +
        (aside ? " Set aside " + M(aside) + " a month for income tax." : " On these figures there is no income tax to set aside.");

      var parts = [["Fuel or charging", fuel], ["App fees you pay", fees], ["Repairs and service", rep], ["Vehicle rent", rent], ["Vehicle EMI", emi], ["Phone, insurance and other", oth]]
        .filter(function (p) { return p[1] > 0; });
      var big = parts.slice().sort(function (p, q) { return q[1] - p[1]; })[0];
      var rows = [["Money in for the month", got]].concat(parts.map(function (p) { return [p[0], -p[1]]; }));
      rows.push(["Left after costs", left], ["Set aside for income tax", aside ? -aside : 0], ["Yours to keep, a month", keep]);
      if (hrs) rows.push(["For each hour", sg(Math.round(hour))]);
      if (ord) rows.push(["For each order or trip", sg(Math.round(per))]);

      var work = [];
      if (byKm && km) work.push(["Fuel", km.toLocaleString("en-IN") + " km ÷ " + kmpl + " km a litre × ₹" + lp, fuel]);
      work.push(["Left after costs", M(got) + " − " + M(costs), left],
        ["Profit for the year, for tax", "(" + M(got) + (tds ? " + " + M(tds) + " tax already cut" : "") + " − " + M(run) + " costs without the EMI) × " + mon + " month" + (mon > 1 ? "s" : ""), profit],
        ["Tax this work adds in the year", "Tax with this work less tax without it, " + (W.best === "old" ? "old" : "new") + " regime", extra],
        ["Set aside each month", M(extra) + " ÷ " + mon + (tds ? " − " + M(tds) + " already cut" : ""), aside],
        ["Yours to keep", M(left) + " − " + M(aside), keep]);
      if (hrs) work.push(["For each hour", sg(keep) + " ÷ " + hrs + " hours", sg(Math.round(hour))]);

      var hint = [];
      if (big && big[1] > 0) hint.push("Your biggest cost is " + big[0].toLowerCase().replace("emi", "EMI") + ": " + M(big[1]) + " of every " + M(got) + " that comes in.");
      if (!costs) hint.push("You have not entered any costs yet, so this is what the apps pay, not what you keep.");
      if (byKm && !km) hint.push("Add your km to count fuel.");
      if (back) hint.push("The apps cut about " + M(back) + " a month more tax than this work adds. You can usually get extra tax back by filing a return.");

      return {
        verdict: verdict, sub: sub, rows: rows, hint: hint.join(" "), work: work,
        notes: ["<b>What the tax figure assumes.</b> You are a resident individual, taxed on this work’s actual profit for " + mon + " month" + (mon > 1 ? "s" : "") + " like this one, in the regime that costs less, with no other deductions. The EMI and the wear on your own vehicle are not taken off, so the real tax can be lower.",
          "Every price, fee and distance here is the one you typed."],
        next: "If your tax for the year is more than a small amount, it may be due in parts during the year: " + a("advance-tax-calculator", "check advance tax") + ".",
        csv: [["Item", "Amount a month"]].concat(rows.map(function (r) { return [r[0], r[1]]; })),
        share: keep < 0 ? "I checked what app work really pays after costs on TaxBachat." : "After fuel, costs and tax, my app work really pays " + (hrs ? M(hour) + " an hour." : M(keep) + " a month."),
        n: { fuel: fuel, costs: costs, left: left, profit: profit, extra: extra, aside: aside, back: back, keep: keep, hour: r2(hour), gross: r2(gross), per: r2(per) }
      };
    },
    render: function (r, v, ctx) { TB.biz.show(ctx.form, v.fuelm === "bill" ? "bill" : "km"); }
  });
})();

/* Cash, loan or lease: the same vehicle three ways, over the same years, in today's rupees and in plain totals.
   Money paid out is discounted at the post-tax return you could earn on spare cash. An employer lease is taxed as a
   perquisite (rule 15(3), figures from loan-lib.js) and compared under both regimes with TB.tax.compute. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vo;
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  var EG = { car: ["5", "9.5"], two: ["3", "11"], comm: ["5", "11"], used: ["3", "12"] };

  TB.tool({
    calc: function (v) {
      var kind = V.kind(v);
      if (!(v.price > 0)) return { empty: true, emptySub: "Enter what the " + kind.name + " costs on the road: the price you would pay in all." };
      var H = v._given.yrs ? Math.round(v.yrs) : 5;
      if (H < 1 || H > 10) return { empty: true, emptySub: "Compare over 1 to 10 years." };
      var N = 12 * H, ret = v._given.ret ? v.ret : 6;
      if (ret < 0 || ret > 30) return { empty: true, emptySub: "Enter the yearly return on your spare money after tax in per cent, such as 6." };
      var price = v.price, ins = v.ins || 0, maint = v.maint || 0;
      var badD = V.ratesBad(v, ["d1", "d2", "d3"]);
      if (badD) return { empty: true, emptySub: badD };
      var rates = V.rates(v, kind, ["d1", "d2", "d3"]);
      var resale = v._given.resale ? price * Math.min(100, v.resale) / 100 : price * V.retain(rates, H);
      var P = price - v.down, ten = v._given.ten ? v.ten : kind.ten;
      if (v.down > price) return { empty: true, emptySub: "The down payment can’t be more than the price." };
      var ln = null;
      if (P > 0 && v._given.rate) {
        if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9.5." };
        if (!(ten > 0) || Math.round(ten * 12) > 120) return { empty: true, emptySub: "Enter a tenure of 10 years or less." };
        ln = V.loan({ P: P, pct: v.rate, n: Math.round(ten * 12), H: N, fee: v.fee, fore: v.fore });
      }
      var emp = v.lk === "emp", rent = v.lease || 0, hasLease = rent > 0;
      var rg = v.regime === "old" ? "old" : "new", tax = null;
      if (hasLease && emp) {
        if (!(v.salary > 0)) return { empty: true, emptySub: "Enter your salary a year to see the tax on an employer lease." };
        var leaseY = rent * 12;
        if (leaseY >= v.salary) return { empty: true, emptySub: "The lease would take all of your salary: check the monthly amount." };
        var emplPays = v.lpay !== "you", big = v.cc === "big", free = L.carPerkFree(v.salary);
        var pm = free ? 0 : L.perq(big, emplPays, !!v.drv), perqY = pm * 12;
        var one = function (g) {
          var ded = g === "old" ? v.oded || 0 : 0;
          var a = TB.tax.compute({ regime: g, salary: v.salary, dedOld: ded }).total;
          var b = TB.tax.compute({ regime: g, salary: v.salary - leaseY + perqY, dedOld: ded }).total;
          return { before: a, after: b, saved: a - b };
        };
        tax = { pm: pm, perqY: perqY, leaseY: leaseY, free: free, old: one("old"), neu: one("new") };
        tax.use = rg === "old" ? tax.old : tax.neu;
      }

      // Month-by-month money out for each way: flows[k] is paid k months from now; comp keeps the plain totals by kind.
      var mk = function () { return { f: new Array(N + 1).fill(0), c: { start: 0, pay: 0, end: 0, run: 0, tax: 0, back: 0 } }; };
      var add = function (o, k, x, c) { o.f[k] += x; o.c[c] += x; };
      var running = function (o) {
        for (var y = 0; y < H; y++) add(o, 12 * y, ins, "run");
        for (var k = 1; k <= N; k++) add(o, k, maint / 12, "run");
      };
      var cash = mk(), loan = null, lease = null, k;
      add(cash, 0, price, "start"); running(cash); add(cash, N, -resale, "back");
      if (ln) {
        loan = mk();
        add(loan, 0, v.down + ln.fee, "start");
        for (k = 1; k <= N; k++) add(loan, k, ln.pay[k - 1], "pay");
        add(loan, N, ln.bal + ln.fore, "end");
        running(loan); add(loan, N, -resale, "back");
      }
      if (hasLease) {
        lease = mk();
        if (emp) {
          for (k = 1; k <= N; k++) { add(lease, k, rent, "pay"); add(lease, k, -tax.use.saved / 12, "tax"); }
        } else {
          add(lease, 0, v.lsec || 0, "start");
          for (k = 1; k <= N; k++) add(lease, k, rent, "pay");
          add(lease, N, -(v.lsec || 0), "back");
        }
        if (!v.linc) running(lease);
      }
      var opts = [
        { key: "cash", name: "Pay cash", o: cash },
        loan ? { key: "loan", name: "Take a loan", o: loan } : null,
        lease ? { key: "lease", name: emp ? "Employer lease" : "Lease", o: lease } : null
      ].filter(Boolean);
      opts.forEach(function (x) { x.plain = V.sum(x.o.f); x.pv = V.pv(x.o.f, ret); });
      var best = opts.slice().sort(function (a, b) { return a.pv - b.pv; });
      var win = best[0], nxt = best[1];

      // The return at which cash and the loan cost the same today (bisection; the loan gets cheaper as the return rises).
      var cross = null;
      if (loan) {
        var d = function (r) { return V.pv(cash.f, r) - V.pv(loan.f, r); };
        if (d(0) < 0 && d(50) > 0) {
          var a = 0, b = 50;
          for (var i = 0; i < 60; i++) { var mid = (a + b) / 2; if (d(mid) > 0) b = mid; else a = mid; }
          cross = (a + b) / 2;
        } else cross = d(0) >= 0 ? 0 : 50;
      }

      var verdict, sub;
      if (!nxt) {
        verdict = "Paying cash for the " + kind.name + " costs <em>" + T.money(best[0].pv) + "</em> in today’s rupees over " + V.yrs(H);
        sub = "Add a loan rate (and a down payment smaller than the price), or a lease rental, to compare the ways.";
      } else {
        verdict = "Over " + V.yrs(H) + ", <em>" + win.name.toLowerCase() + "</em> costs the least: " + T.money(win.pv) + " in today’s rupees";
        sub = "That is " + T.money(nxt.pv - win.pv) + " less than " + nxt.name.toLowerCase() + ", the next cheapest, if your spare money would earn " + rt(ret) + " a year after tax. ";
        if (cross != null && cross > 0 && cross < 50) {
          sub += "Cash beats the loan while that return stays under about " + rt(cross.toFixed(1)) + "; above it the loan is cheaper. ";
        } else if (cross === 50) sub += "The loan costs more than cash at any return up to 50%. ";
        else if (cross === 0) sub += "The loan is cheaper even if your spare money earns nothing. ";
        if (hasLease) sub += "A lease gives you no car at the end; what the others leave you is the resale value, which is an estimate.";
      }

      var money = function (x) { return Math.round(x); };
      var rowsT = [
        ["Paid at the start", "start"], ["EMIs or lease rentals", "pay"], ["Loan still owed and closing charge at the end", "end"],
        ["Insurance and upkeep you pay", "run"], ["Tax saved by the lease", "tax"], ["Resale value or deposit back", "back"]
      ];
      var head = [""].concat(opts.map(function (x) { return x.name; }));
      var tr = rowsT.map(function (r) { return [r[0]].concat(opts.map(function (x) { return x.o.c[r[1]]; })); });
      tr = tr.filter(function (r, i) { return r.slice(1).some(function (x) { return Math.abs(x) > 0.5; }); });
      tr.push({ cls: "hi", cells: ["Net cost, plain total"].concat(opts.map(function (x) { return x.plain; })) });
      tr.push({ cls: "hi", cells: ["Net cost in today’s rupees at " + rt(ret)].concat(opts.map(function (x) { return x.pv; })) });
      var mx = Math.max.apply(null, opts.map(function (x) { return Math.max(1, x.pv); }));
      var cmp = opts.map(function (x) {
        return { label: x.name + ": net cost over " + V.yrs(H), value: x.pv, win: x === win && !!nxt, bar: Math.max(0, x.pv) / mx,
          rows: [["Plain total", x.plain]] };
      });

      // Loan table, year by year.
      var amort = "", amCsv = [];
      if (loan) {
        var yrs = L.years(ln.sched.rows);
        var ah = ["Year", "EMIs paid", "Interest", "Principal repaid", "Loan left"];
        amort = "<h3 class=\"vo-h\">Your loan, year by year</h3>" + T.table({ head: ah, rows: yrs.map(function (g) { return [g.label, g.paid, g.interest, g.principal, g.close]; }),
          foot: ["Total", ln.sched.paid, ln.sched.interest, P, ""] });
        amCsv = [[""], ["Loan schedule"], ah].concat(yrs.map(function (g) { return [g.label, money(g.paid), money(g.interest), money(g.principal), money(g.close)]; }));
      }

      var hint = "";
      if (tax) {
        var o2 = tax.old, n2 = tax.neu;
        hint = "<b>The employer lease, in tax.</b> The lease comes out of your pay before tax and " + (tax.free ? "with a salary of " + T.money(L.PERQ_FREE_UPTO) +
          " or less a car from your employer isn’t a taxable perk (rule 17, unless you are a director or have a substantial interest in the company). That changes" :
          "you are taxed on a flat perquisite of " + T.money(tax.pm) + " a month (" + T.money(tax.perqY) + " a year) instead. That changes") + " your tax by " + (o2.saved >= 0 ? "−" : "+") + T.money(Math.abs(o2.saved)) +
          " a year in the old regime and " + (n2.saved >= 0 ? "−" : "+") + T.money(Math.abs(n2.saved)) + " in the new. We used the " + rg + " regime. " +
          "Whether your employer offers this, and how it counts the lease in your pay, is theirs to say. See the " + V.link("car-loan-tax-calculator", "car loan tax calculator") + ".";
      } else if (v.type === "comm") {
        hint = "<b>A vehicle for business.</b> The work share of interest, depreciation and running costs can be a business expense; none of it is counted here. See the " +
          V.link("car-loan-tax-calculator", "car loan tax calculator") + " for the deductible share.";
      } else if (hasLease) {
        hint = "<b>A personal lease</b> is paid from your own income, so it gets no tax break for a vehicle you use for yourself.";
      }

      var work = [
        ["Money you’d earn instead", "Spare cash earns " + rt(ret) + " a year after tax" + (v._given.ret ? "" : " (the example, since you left it blank)") + "; every payment is shrunk to today’s value at that rate, month by month", ""],
        ["Resale at the end", v._given.resale ? rt(v.resale) + " of the price, as you entered" : "Price × the fall in value each year (" + rates.map(function (x) { return rt(x); }).join(", ") + " for year 1, year 2 and each later year; examples for a " + kind.name + ")", resale],
        ["Pay cash", "Price + insurance and upkeep over " + V.yrs(H) + " − resale", opts[0].plain]
      ];
      if (loan) {
        work.push(["EMI", rt(v.rate) + " a year on " + T.money(P) + " for " + L.span(ln.sched.months) + ", interest monthly on the reducing balance", ln.emi]);
        work.push(["Take a loan", "Down payment" + (ln.fee ? " + processing fee" : "") + " + EMIs paid in " + V.yrs(H) + (ln.bal ? " + loan still owed, which you close when you sell" + (ln.fore ? " + closing charge" : "") : "") + " + insurance and upkeep − resale", opts[1].plain]);
      }
      if (lease) {
        work.push([emp ? "Employer lease" : "Lease", T.money(rent) + " a month × " + N + (emp ? ", less the tax it saves each month, " : (v.lsec ? ", deposit paid and returned, " : "")) + (v.linc ? " (insurance and upkeep are in the rental)" : " + insurance and upkeep") + "; no resale", opts[opts.length - 1].plain]);
      }
      if (tax) {
        work.push(["Perquisite", tax.free ? "Salary of " + T.money(L.PERQ_FREE_UPTO) + " or less: not a taxable perk (rule 17)" : "Rule 15(3): " + (v.lpay !== "you" ? "the employer pays running costs" : "you pay for private running") + ", " + (v.cc === "big" ? "engine over 1.6 litres" : "up to 1.6 litres or electric") + (v.drv ? ", chauffeur" : "") + ", a month", tax.pm]);
        work.push(["Tax saved a year, old regime", "Tax on your salary less tax on salary − lease + perquisite", tax.old.saved]);
        work.push(["Tax saved a year, new regime", "Same sum under the new slabs", tax.neu.saved]);
      }
      if (cross != null && cross > 0 && cross < 50) work.push(["Break-even return", "The post-tax return at which cash and the loan cost the same today, found by trying rates", ""]);

      var notes = [
        "Fuel and tolls are the same whichever way you pay, so they are left out. Insurance and upkeep are counted once, as you enter them, unless the lease rental covers them.",
        "Foreclosure charges, processing fees and the share of the price a lender will finance depend on the lender: check your loan agreement. Leave them blank to ignore them.",
        "Road tax, registration and GST are in the on-road price you type; they differ by state and vehicle. Resale is an estimate: real prices depend on make, condition and the market.",
        "Interest is worked monthly on the reducing balance; your lender’s rounding can differ by a few rupees. Today’s tax slabs are used for the employer lease.",
        "A guide to compare options, not advice. For a vehicle used in a business, see the " + V.link("car-loan-tax-calculator", "car loan tax calculator") + "; for an EV loan, the " + V.link("ev-tax-benefit-calculator", "EV tax benefit calculator") + "."
      ];
      var csv = [head].concat(tr.map(function (r) { var c = Array.isArray(r) ? r : r.cells; return c.map(function (x) { return typeof x === "number" ? money(x) : x; }); })).concat(amCsv);
      var n = { H: H, resale: money(resale), cashP: money(opts[0].plain), cash: money(opts[0].pv), win: win.key };
      if (loan) { n.emi = money(ln.emi); n.loanP = money(opts[1].plain); n.loan = money(opts[1].pv); n.interest = money(ln.interest); n.cross = cross == null ? null : +cross.toFixed(2); n.bal = money(ln.bal); }
      if (lease) { n.leaseP = money(opts[opts.length - 1].plain); n.lease = money(opts[opts.length - 1].pv); }
      if (tax) { n.perq = tax.pm; n.saveOld = money(tax.old.saved); n.saveNew = money(tax.neu.saved); }
      return {
        verdict: verdict, sub: sub, cmp: cmp, table: { head: head, rows: tr }, html: amort || undefined, hint: hint || undefined,
        work: work, notes: notes, n: n, csv: csv,
        share: "Cash, loan or lease for a " + kind.name + " over " + V.yrs(H) + ": " + win.name.toLowerCase() + " costs least, " + T.money(win.pv) + " in today’s rupees."
      };
    },
    render: function (r, v) {
      var e = EG[v.type] || EG.car, k = V.kind(v);
      V.eg({ ten: e[0], rate: e[1], d1: String(k.dep[0]), d2: String(k.dep[1]), d3: String(k.dep[2]) });
    }
  });
})();

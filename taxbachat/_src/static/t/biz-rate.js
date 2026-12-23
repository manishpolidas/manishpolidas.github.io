/* Freelancer rate calculator: works backwards from the take-home you want for a year to the fee to charge a year, a
   month, a day and an hour. The tax on any fee is TB.biz.freelance (biz-common.js), the same engine as the freelancer
   tax calculator, with the 50% scheme's limits from TB.auditRule (audit-rule.js), so the fee found here, entered there,
   gives the same tax and take-home (tests/business_crosscheck.js checks it to the rupee).
   The fee is found by bisection on whole rupees: take-home = fee − costs − the income tax the fee adds. Tax never falls
   as the fee rises, so take-home rises by at most ₹1 for each rupee of fee, and the smallest fee whose take-home
   reaches the target gives it exactly. Take-home can dip (marginal relief, the old regime's rebate, the scheme's limit),
   so a coarse scan finds the first step that reaches the target before the bisection narrows it. */
(function () {
  var T = TB.T, B = TB.biz;
  var D = T.data() || {}, NE = D.ne4 || [];
  var CAP = 1e10;   // ₹1,000 crore a year: beyond this a target is treated as out of reach
  var regName = function (rg) { return rg === "new" ? "new regime" : "old regime"; };
  var up = function (x) { return Math.ceil(x - 1e-9); };
  var nf = function (x) { return (Math.round(x * 100) / 100).toLocaleString("en-IN"); };

  TB.tool({
    render: function (r, v, ctx) { B.show(ctx.form, v.gst === "yes" ? "yes" : "no"); },
    calc: function (v) {
      var g = v._given || {}, n0 = function (x) { return Math.max(0, +x || 0); };
      var want = Math.round(n0(v.want));
      if (!want) return { empty: true, emptySub: "Enter the take-home you want for a year, after income tax and your business costs." };
      var exp = Math.round(n0(v.cost));
      var days = g.days ? Math.round(n0(v.days)) : 200, hrs = g.hrs ? n0(v.hrs) : 6;
      if (days < 1 || !(hrs > 0)) return { empty: true, emptySub: "Enter at least one billable day a year and some billable hours a day." };
      var notes = [], hints = [], work = [];
      if (days > 366) { notes.push("A year has at most 366 days, so 366 billable days are used."); days = 366; }
      if (hrs > 24) { notes.push("A day has 24 hours, so 24 billable hours are used."); hrs = 24; }
      var presIn = v.route !== "books", rg = v.regime === "new" || v.regime === "old" ? v.regime : "best";
      var age = +v.age || 0, intr = Math.round(n0(v.intr)), ded = Math.round(n0(v.ded)), cp = Math.min(100, n0(v.cashp)) / 100;
      var tdsR = { "10": 0.1, "2": 0.02, "0": 0 }[v.tdsr];
      if (tdsR == null) tdsR = 0.1;
      var gstOn = v.gst === "yes", gr = g.grate ? Math.min(100, n0(v.grate)) : 18;

      // Take-home on a fee, by route. The tax with no fee at all is worked out once.
      var none = B.freelance({ fees: 0, age: age, other: intr, ded: ded }).none;
      var r0 = rg === "best" ? none.best : rg;
      function at(F, pres) {
        var e = B.freelance({ fees: F, exp: exp, listed: pres, cash: Math.round(F * cp), age: age, other: intr, ded: ded, none: none });
        var R = pres && e.ok ? e.P : e.A, r = rg === "best" ? R.best : rg, tax = R[r].total, extra = tax - none[r0].total;
        return { e: e, F: F, R: R, rg: r, scheme: pres && e.ok, tax: tax, extra: extra, take: F - exp - extra };
      }
      // The smallest whole-rupee fee whose take-home reaches the target, or null if none up to CAP.
      function solve(pres) {
        var take = function (F) { return at(F, pres).take; };
        var hi = Math.max(1000, want + exp);
        while (hi < CAP && take(hi) < want) hi = Math.min(CAP, hi * 2);
        if (take(hi) < want) return null;
        var lo = 0, N = 256;
        for (var i = 1; i <= N; i++) {
          var x = Math.round(hi * i / N);
          if (take(x) >= want) { hi = x; break; }
          lo = x;
        }
        while (hi - lo > 1) {
          var mid = Math.floor((lo + hi) / 2);
          if (take(mid) >= want) hi = mid; else lo = mid;
        }
        return at(hi, pres);
      }

      var S = solve(presIn), O = solve(!presIn);
      if (!S) {
        return {
          verdict: "Out of reach",
          sub: "No fee up to " + T.lakh(CAP) + " a year leaves " + T.money(want) + " after your costs and income tax. Check the take-home you entered.",
          hint: "<b>Target out of reach.</b> Try a smaller take-home, or check that the amount is for a year, not a lifetime.",
          n: { reach: 0, fee: 0, hour: 0, day: 0, month: 0, take: 0, tax: 0 }
        };
      }
      var F = S.F, e = S.e, hours = days * hrs;
      var hour = up(F / hours), day = up(F / days), month = up(F / 12);
      var gstAmt = function (x) { return gstOn ? Math.round(x * gr / 100) : 0; };
      var tds = Math.round(F * tdsR), due = S.tax - tds;
      var plan = B.advance(due, S.scheme);
      var profit = S.scheme ? e.pres : Math.max(0, e.actual);

      // The audit test on the profit declared (TB.auditRule, as on the tax audit checker), for a listed profession.
      var ar = TB.auditRule({ kind: "prof", turnover: F, cash: e.cash, listed: true, profit: S.scheme ? e.pres : e.actual,
        ti: S.R[S.rg].ti, basic: B.basic(S.rg, age, true) });

      var verdict = "Charge <em>" + T.money(hour) + "</em> an hour";
      var sub = T.money(day) + " a day, " + T.money(month) + " a month, " + T.money(F) + " a year" + (gstOn ? ", plus GST at " + nf(gr) + "%" : "") +
        ". That leaves " + T.money(S.take) + " after " + T.money(exp) + " of costs and " + T.money(S.extra) + " of income tax " +
        (S.scheme ? "on the 50% scheme" : "on your actual profit") + " in the " + regName(S.rg) + ".";

      var cmp = null;
      if (O) {
        var sP = presIn ? S : O, sB = presIn ? O : S;
        cmp = [
          { label: "50% scheme: fee a year", value: sP.F, win: sP.F < sB.F, rows: [["Per hour", up(sP.F / hours)], ["Income tax", sP.extra],
            ["Books and audit", sP.scheme ? "Not needed" : "Over the scheme’s limit"]] },
          { label: "Actual profit: fee a year", value: sB.F, win: sB.F < sP.F, rows: [["Per hour", up(sB.F / hours)], ["Income tax", sB.extra],
            ["Books and audit", "Books needed"]] }
        ];
      }

      // Hints.
      if (presIn && !S.scheme) {
        hints.push("<b>Over the 50% scheme’s limit.</b> A fee of " + B.near(F, e.plim) + " is over " + T.lakh(e.plim) + (e.share > 0.05 ? ", the limit when more than 5% comes in cash" : "") +
          ", so the scheme is not open and your actual profit is taxed: you need books of account" + (ar.level ? ", and a tax audit" : "") + ".");
      }
      if (!presIn && ar.level === 2 && ar.why === "turnover") hints.push("<b>Tax audit.</b> Fees over " + ar.limWords + " need a tax audit (section 63); see the <a href=\"" + TB.base + "tax-audit-checker/\">tax audit checker</a>.");
      else if (!presIn && ar.level === 2) hints.push("<b>Books and an audit.</b> Your fee is within the 50% scheme’s limit, and your actual profit of " + T.money(e.actual) +
        " is less than half of it with income above the basic exemption, so declaring it needs books and a tax audit (section 58(3)). Weigh that against the lower fee.");
      else if (!presIn && ar.overT) hints.push("<b>Tax audit.</b> Fees over " + ar.limWords + " need a tax audit (section 63), unless you are in a listed profession and your profit is at least half your fees, as here, " +
        "declared under the 50% scheme (section 63(2)); see the <a href=\"" + TB.base + "tax-audit-checker/\">tax audit checker</a>.");
      if (O && O.F < F) hints.push("<b>The other route needs a lower fee.</b> " + (presIn ? "Declaring your actual profit" : "The 50% scheme") + " reaches the same take-home with " +
        T.money(O.F) + " a year, " + T.money(F - O.F) + " less" + (presIn ? ", but needs books and may need a tax audit." : ", with no books.") );
      if (presIn && S.scheme && !exp) notes.push("With no costs, the 50% scheme still taxes only half your fees: it is a fixed share, not your real costs.");
      if (!presIn && !exp) notes.push("With no costs your actual profit is the whole fee, so the 50% scheme, which taxes half, needs a lower fee.");
      var lim = NE.indexOf(v.state) >= 0 ? 1e6 : 2e6;
      if (!gstOn && F > lim) hints.push("<b>GST registration.</b> Fees of " + B.near(F, lim) + " are over the " + T.lakh(lim) + " registration limit for services" +
        " (foreign fees count too). Once registered, GST goes on top of your fee for Indian clients; see the <a href=\"" + TB.base + "gst-registration-checker/\">GST registration checker</a>.");
      if (gstOn) notes.push("GST at " + nf(gr) + "% is on top of your fee and is not your income: you pay it on in your GST returns, less the GST you paid on work purchases. " +
        "18% is the usual rate for professional services, but check the rate for yours. Exports of services can be billed without GST under a Letter of Undertaking.");
      if (tdsR) notes.push("Indian business clients cut " + T.pct(tdsR) + " TDS from fees over ₹50,000 a year (section 393, old 194J). It is a credit against your tax, not a cost: this assumes all your fees have it.");
      notes.push(S.scheme ? "On the 50% scheme you can pay all your advance tax by 15 March (section 408(2)); none is due if the tax after TDS is under ₹10,000 (section 404)." :
        "On actual profit advance tax is paid in four instalments, 15%, 45%, 75% and 100% by 15 June, September, December and March (section 408(1)), if the tax after TDS is ₹10,000 or more (section 404).");
      notes.push("Check it: enter " + T.money(F) + " as your fees and " + T.money(exp) + " as other expenses in the <a href=\"" + TB.base + "freelancer-tax-calculator/\">freelancer tax calculator</a>.");

      // Workings.
      work.push(["Take-home you want", "After costs and income tax", want]);
      work.push(["Business costs", exp ? "Added to what you need" : "None", exp]);
      work.push(["Fee for the year", "The smallest fee that leaves your take-home, found by halving the range (bisection) to the rupee", F]);
      if (S.scheme) work.push(["Profit taxed, 50% scheme", "Half of " + T.money(F) + "; your costs are treated as allowed", e.pres]);
      else work.push(["Profit taxed, actual profit", "Fee less " + T.money(exp) + " of costs", e.actual]);
      work.push(["Tax: " + regName(S.rg), (intr ? "With your other income, " : "") + "at slab rates", ""]);
      S.R[S.rg].lines.forEach(function (l) { work.push([l[0], "", l[1]]); });
      if (intr) work.push(["Less the tax on your other income alone", regName(r0), -none[r0].total]);
      work.push(["Take-home", T.money(F) + " − " + T.money(exp) + " − " + T.money(S.extra), S.take]);
      work.push(["Billable hours a year", days + " days × " + nf(hrs) + " hours", nf(hours) + " hours"]);
      work.push(["Per hour", T.money(F) + " ÷ " + nf(hours) + " hours, rounded up", hour]);
      work.push(["Per day", T.money(F) + " ÷ " + days + ", rounded up", day]);
      work.push(["Per month", T.money(F) + " ÷ 12, rounded up", month]);

      var head = gstOn ? ["What to charge", "Your fee", "GST at " + nf(gr) + "%", "Client pays"] : ["What to charge", "Your fee"];
      var tbl = [["Per hour", hour], ["Per day", day], ["Per month", month], ["Per year", F]].map(function (x) {
        return gstOn ? [x[0], T.money(x[1]), T.money(gstAmt(x[1])), T.money(x[1] + gstAmt(x[1]))] : [x[0], T.money(x[1])];
      });

      var rows = [
        ["Fee for the year", F],
        ["Business costs", -exp],
        [S.scheme ? "Profit taxed (50% scheme)" : "Profit taxed", profit],
        ["Income tax, " + regName(S.rg), S.extra],
        ["Take-home", S.take],
        tds ? ["TDS your clients cut", -tds] : null,
        due > 0 ? [due >= 10000 ? "Advance tax to pay" : "Left to pay with your return", due] : due < 0 ? ["Refund due", -due] : null
      ].filter(Boolean);
      var csv = [["Step", "How", "Amount"]].concat(work.map(function (w) { return [T.strip(w[0]), T.strip(w[1]), w[2]]; }));

      return {
        verdict: verdict, sub: sub, cmp: cmp, rows: rows,
        table: { head: head, rows: tbl },
        html: plan.length ? T.table({ head: ["Advance tax", "Share", "Paid by then"], rows: plan }) : "",
        hint: hints.join(" "), work: work, notes: notes,
        n: { reach: 1, fee: F, hour: hour, day: day, month: month, take: S.take, tax: S.tax, extra: S.extra, profit: profit,
          scheme: S.scheme ? 1 : 0, ok: e.ok ? 1 : 0, audit: ar.level, other: O ? O.F : 0, tds: tds, due: Math.max(0, due),
          adv: due >= 10000 ? due : 0, gst: gstOn ? gr : 0, gstHour: gstAmt(hour), gstYear: gstAmt(F), old: S.rg === "old" ? 1 : 0 },
        share: "To take home " + T.money(want) + " a year freelancing, I should charge " + T.money(hour) + " an hour (" + T.money(F) + " a year).",
        csv: csv
      };
    }
  });
})();

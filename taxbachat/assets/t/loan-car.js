/* Car loan tax calculator: the EMI and interest on a car loan; no tax break for a personal car; for business or
   professional use, the work share of interest, depreciation and running costs; and buying against a car leased
   through the employer. Loan sums in loan-lib.js, tax from TB.tax. */
(function () {
  var T = TB.T, L = TB.loan;
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };

  TB.tool({
    calc: function (v) {
      if (!v.price) return { empty: true, emptySub: "Enter the car’s price, your down payment, the interest rate and the tenure." };
      if (v.down > v.price) return { empty: true, emptySub: "The down payment can’t be more than the price." };
      var loan = v.price - v.down, n = Math.round(v.ten * 12), work = v.use === "work";
      if (loan > 0) {
        if (!v._given.rate) return { empty: true, emptySub: "Enter the loan’s interest rate, such as 9.5 (0 for an interest-free loan)." };
        if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9.5." };
        if (!v.ten) return { empty: true, emptySub: "Enter the tenure in years, such as 5." };
        if (n < 1) return { empty: true, emptySub: "That tenure is under a month: enter at least 0.1 year." };
        if (n > 120) return { empty: true, emptySub: "Enter a tenure of 10 years or less: car loans are short." };
      }
      if (work && !(v.share > 0)) return { empty: true, emptySub: "Enter the share of the car’s use that is for your business or profession, such as 60." };
      if (work && v.share > 100) return { empty: true, emptySub: "The work share can’t be more than 100%." };

      var rg = v.regime === "old" ? "old" : "new";
      var s = loan > 0 ? L.schedule({ P: loan, pct: v.rate, n: n }) : { rows: [], emi: 0, interest: 0, paid: 0, months: 0 };
      var Y = loan > 0 ? Math.ceil(n / 12) : 5;
      var run = v.run || 0, share = work ? v.share / 100 : 0;
      var dep = v.ev ? 0.4 : 0.15, pres = !!v.pres;

      var verdict, sub, head, rows, foot = null, hint = "", bc = null, rowsOut = [], work_ = [], csvHead;
      var emiTxt = loan > 0 ? T.money(s.emi) : "";

      if (!work) {
        verdict = loan > 0 ? "Your car loan costs <em>" + T.money(s.interest) + "</em> in interest, with no tax break" :
          "A personal car gets no tax break, and you borrow nothing";
        sub = loan > 0 ? "The EMI is " + emiTxt + " for " + L.span(n) + ". Nothing comes off your income for the interest or the car: a car for your own use is a personal expense. Use it for business or a profession and part of it can be claimed." :
          "Nothing comes off your income for a car for your own use. Use it for business or a profession and part of it can be claimed.";
        var yrs = L.years(s.rows);
        head = ["Year", "EMIs paid", "Interest", "Loan repaid", "Loan left"];
        rowsOut = yrs.map(function (g) { return [g.label, g.paid, g.interest, g.principal, g.close]; });
        foot = ["Total", s.paid, s.interest, loan, ""];
        csvHead = head;
      } else {
        bc = L.bizCar({ cost: v.price, rows: s.rows, share: share, run: run, rate: dep, half: !!v.late, years: Y,
          inc: pres ? 0 : (v.inc || 0), regime: rg });
        var tot = bc.tot;
        if (pres) {
          verdict = "On presumptive tax there is <em>no separate deduction</em> for the car";
          sub = "Under section 44AD or 44ADA your profit is taken as a fixed share of your receipts, and that share is meant to cover depreciation, interest and running costs. Keep the books and file under the normal rules to claim the car.";
        } else if (v.inc > 0) {
          verdict = "Using the car for work saves you <em>" + T.money(tot.saved) + "</em> of tax over " + Y + (Y === 1 ? " year" : " years");
          sub = "Interest, depreciation and running costs on the " + rt(v.share) + " work share come to " + T.money(tot.ded) + " of deductions, worth " + T.money(tot.saved) + " at your slab rates.";
        } else {
          verdict = "The work share of the car gives you <em>" + T.money(tot.ded) + "</em> of deductions over " + Y + (Y === 1 ? " year" : " years");
          sub = "Interest, depreciation and running costs on the " + rt(v.share) + " work share. Add your taxable income to see the tax this saves.";
        }
        head = ["Year", "Interest", "Depreciation", "Running costs", "Deduction", "Tax saved", "Car’s value for tax"];
        rowsOut = bc.rows.map(function (r) { return { cells: ["Year\u00a0" + r.y, r.interest, r.dep, r.run, r.ded, pres ? 0 : r.saved, r.close] }; });
        foot = ["Total", tot.interest, tot.dep, tot.run, tot.ded, pres ? 0 : tot.saved, ""];
        csvHead = head;
        hint = "<b>Depreciation is the big part.</b> A " + (v.ev ? "battery electric car is written down at 40%" : "car is written down at 15%") +
          " of its remaining value each year, not in a straight line, and only the work share counts. No GST credit is available on a car, so the GST is part of the cost you depreciate.";
      }

      // Buying with a loan against a car leased through the employer.
      var cmp = null, cmpHtml = "", cmpWork = [], lease = null;
      if (!work && v.lease > 0 && v.salary > 0) {
        var H = Math.max(1, Math.min(10, Math.round(v._given.yrs ? v.yrs : (loan > 0 ? Math.ceil(n / 12) : 5))));
        var leaseY = v.lease * 12;
        if (leaseY >= v.salary) return { empty: true, emptySub: "The lease would take all of your salary: check the monthly amount." };
        var employerPays = v.lpay !== "you", big = v.cc === "big";
        var free = L.carPerkFree(v.salary), pm = free ? 0 : L.perq(big, employerPays, !!v.drv), perqY = pm * 12;
        var ded = rg === "old" ? v.oded || 0 : 0;
        var t0 = TB.tax.compute({ regime: rg, salary: v.salary, dedOld: ded }).total;
        var t1 = TB.tax.compute({ regime: rg, salary: v.salary - leaseY + perqY, dedOld: ded }).total;
        var saved = t0 - t1;
        var k = Math.min(12 * H, s.rows.length);
        var paid = 0, bal = loan;
        for (var i = 0; i < k; i++) { paid += s.rows[i].emi; bal = s.rows[i].close; }
        if (k === 0) bal = 0;
        var resale = v._given.resale ? v.price * Math.min(100, v.resale) / 100 : v.price * Math.pow(0.85, H);
        var own = v.down + paid + bal + run * H - resale;
        var run2 = employerPays ? 0 : run * H;
        var lz = leaseY * H - saved * H + run2;
        lease = { H: H, pm: pm, perqY: perqY, saved: saved, own: own, lz: lz, resale: resale, paid: paid, bal: bal };
        cmp = [
          { label: "Buy with the loan: cost over " + H + (H === 1 ? " year" : " years"), value: own, win: own < lz,
            rows: [["Down payment", v.down], ["EMIs paid", paid], bal > 0 ? ["Loan still owed", bal] : null, run ? ["Fuel, insurance, upkeep", run * H] : null, ["Resale value", -resale]].filter(Boolean) },
          { label: "Company lease: cost over " + H + (H === 1 ? " year" : " years"), value: lz, win: lz < own,
            rows: [["Taken from your pay", leaseY * H], ["Less tax saved", -saved * H], run2 ? ["Fuel, insurance, upkeep", run2] : null].filter(Boolean) }
        ];
        var gap = Math.abs(own - lz), mx = Math.max(own, lz, 1);
        cmpHtml = T.bars([["Buy with the loan", own, Math.max(0, own) / mx, own <= lz ? "win" : "mu"],
          ["Company lease", lz, Math.max(0, lz) / mx, lz < own ? "win" : "mu"]]);
        hint = (hint ? hint + "<br>" : "") + "<b>Buying or leasing?</b> Over " + H + (H === 1 ? " year" : " years") + ", " + (own < lz ? "buying" : "the lease") +
          " costs you " + T.money(gap) + " less. " + (free ? "With a salary of " + T.money(L.PERQ_FREE_UPTO) + " or less, a car from your employer isn’t a taxable perk (rule 17, unless you are a director or have a substantial interest in the company), so the lease is not taxed at all, which saves you " :
          "The lease is taxed as a perquisite of " + T.money(pm) + " a month (" + T.money(perqY) + " a year) instead of its full cost, which saves you ") +
          T.money(saved) + " of tax a year. See the " + link("company-car-perquisite-calculator", "company car perquisite calculator") + " for the rules.";
        cmpWork = [
          ["Perquisite value", free ? "Salary of " + T.money(L.PERQ_FREE_UPTO) + " or less: not a taxable perk (rule 17)" : "Rule 15(3): " + (employerPays ? "the employer pays running costs" : "you pay for private running") + ", " + (big ? "engine over 1.6 litres" : "up to 1.6 litres or electric") + (v.drv ? ", with a chauffeur" : "") + ", a month", pm],
          ["Tax with and without the lease", "Taxable salary falls by " + T.money(leaseY) + " and rises by the " + T.money(perqY) + " perquisite", saved],
          ["Cost of buying over " + H + " years", "Down payment + EMIs + loan left + running costs − resale value of " + T.money(resale) + (v._given.resale ? "" : " (the car loses 15% of its value a year)"), own],
          ["Cost of the lease over " + H + " years", "What the lease takes from your pay − tax saved" + (run2 ? " + running costs you pay" : ""), lz]
        ];
      }

      var work2 = [];
      if (loan > 0) {
        work2.push(["Loan", T.money(v.price) + " price − " + T.money(v.down) + " down payment", loan],
          ["EMI", rt(v.rate) + " a year for " + L.span(n) + ", interest monthly on the reducing balance", s.emi],
          ["Interest over the loan", "All the EMIs, " + T.money(s.paid) + ", less the " + T.money(loan) + " you borrowed", s.interest]);
      }
      if (!work) {
        work2.push(["Tax on a personal car", "No section allows a deduction for the interest on, or the cost of, a car for your own use", 0]);
      } else if (pres) {
        work2.push(["Presumptive tax", "The deemed profit already allows for the car: no separate deduction", 0]);
      } else {
        work2.push(["Depreciation", "Written-down value × " + rt(dep * 100) + (v.late ? ", half in year 1 as the car was used for under 180 days" : "") + ", then the " + rt(v.share) + " work share", bc.tot.dep],
          ["Interest", "Interest in each loan year × the " + rt(v.share) + " work share (not before the car is put to use)", bc.tot.interest]);
        if (run) work2.push(["Running costs", T.money(run) + " a year × the work share", bc.tot.run]);
        work2.push(["Deductions in all", "Interest + depreciation + running costs", bc.tot.ded]);
        if (v.inc > 0) work2.push(["Tax saved", "Tax on " + T.money(v.inc) + " in the " + (rg === "old" ? "old" : "new") + " regime, less the tax after each year’s deduction", bc.tot.saved]);
      }
      work2 = work2.concat(cmpWork);

      var notes = [
        "Interest is worked monthly on the reducing balance, as banks do; your lender’s rounding can differ by a few rupees.",
        work ? "We treat each loan year as a tax year and assume the car is the only asset in its depreciation block. A sale is dealt with in the block, so ask your accountant when you sell." :
          "A car for your own use gets no deduction in either regime. Business or professional use is the exception.",
        "GST on a car is not recoverable as input credit by most businesses (section 17(5) of the CGST Act), so we treat it as part of the cost."
      ];
      if (work) notes.push("Your tax is worked on the income you enter, at slab rates, with no other deductions in the " + (rg === "old" ? "old" : "new") + " regime.");
      notes.push("See the " + link("ev-tax-benefit-calculator", "EV tax benefit calculator") + " for electric cars, and the " + link("emi-calculator", "EMI calculator") + " for rate changes and prepayment.");

      var rowsBox = [
        loan > 0 ? ["EMI", s.emi] : null,
        loan > 0 ? ["Interest over the loan", s.interest] : null,
        loan > 0 ? ["Total paid to the lender", s.paid + v.down] : ["Total paid", v.price],
        work && !pres ? ["Deductions over " + Y + " years", bc.tot.ded] : ["Tax deduction", "None"]
      ].filter(Boolean);

      var tableRows = rowsOut.map(function (r) { return Array.isArray(r) ? r : r; });
      var csv = [head].concat(tableRows.map(function (r) { var c = Array.isArray(r) ? r : r.cells; return c.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }));

      return {
        verdict: verdict,
        sub: sub,
        cmp: cmp,
        rows: rowsBox,
        html: cmpHtml || undefined,
        hint: hint || undefined,
        table: tableRows.length ? { head: head, rows: tableRows, foot: foot } : undefined,
        work: work2,
        notes: notes,
        n: { loan: Math.round(loan), emi: Math.round(s.emi), interest: Math.round(s.interest), months: s.months,
          ded: bc ? Math.round(bc.tot.ded) : 0, dep: bc ? Math.round(bc.tot.dep) : 0, intDed: bc ? Math.round(bc.tot.interest) : 0,
          saved: bc && !pres ? Math.round(bc.tot.saved) : 0, dep1: bc ? Math.round(bc.rows[0].dep) : 0,
          perq: lease ? lease.pm : 0, own: lease ? Math.round(lease.own) : 0, lease: lease ? Math.round(lease.lz) : 0,
          leaseTax: lease ? Math.round(lease.saved) : 0 },
        share: loan > 0 ? "My car loan: EMI " + T.money(s.emi) + ", interest " + T.money(s.interest) + (work && bc && v.inc > 0 && !pres ? ", and using it for work saves " + T.money(bc.tot.saved) + " of tax." : ".") :
          "A personal car gets no tax break.",
        csv: csv
      };
    }
  });
})();

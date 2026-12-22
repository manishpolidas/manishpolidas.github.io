/* EV tax benefit calculator: four questions about an electric vehicle, one at a time.
     loan  the interest deduction on an EV loan (section 80EEB, now 132), for loans sanctioned 1 April 2019 to 31 March 2023
     emp   an EV from your employer: the perquisite under rule 15(3) of the Income-tax Rules, 2026
     biz   an EV used for business: depreciation at 40%, against 15% for a petrol or diesel car
     gst   the GST on the price: 5% for an EV, 18% or 40% for other cars
   Tax comes from TB.tax; loan sums from loan-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, CAP = 150000, FROM = "2019-04-01", TO = "2023-03-31";
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var tx = function (o) { return TB.tax.compute(o).total; };
  var plural = function (n, w) { return n + " " + w + (n === 1 ? "" : "s"); };

  function loanCalc(v) {
    if (!v._given.sdate && !v.sdate) return { empty: true, emptySub: "Enter the date your lender sanctioned the loan: only loans sanctioned from 1 April 2019 to 31 March 2023 qualify." };
    if (!v.out) return { empty: true, emptySub: "Enter what you still owe on the loan on 1 April 2026." };
    if (!v.left) return { empty: true, emptySub: "Enter the years left on the loan (3.5 for 3 years 6 months)." };
    var n = Math.round(v.left * 12);
    if (n < 1 || n > 120) return { empty: true, emptySub: "Enter between 1 month (0.1) and 10 years left." };
    if (!v._given.rate) return { empty: true, emptySub: "Enter the loan’s interest rate, such as 9." };
    if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 9." };

    var s = L.schedule({ P: v.out, pct: v.rate, n: n }), y1 = L.years(s.rows)[0];
    var int = y1.interest, ok = v.sdate >= FROM && v.sdate <= TO, ded = ok ? Math.min(int, CAP) : 0;
    var od = v.oded || 0, sal = v.salary > 0;
    var oldWo = sal ? tx({ regime: "old", salary: v.salary, dedOld: od }) : 0;
    var oldW = sal ? tx({ regime: "old", salary: v.salary, dedOld: od + ded }) : 0;
    var nw = sal ? tx({ regime: "new", salary: v.salary }) : 0;
    var saved = oldWo - oldW, best = Math.min(oldW, nw);
    var work = [
      ["Loan on 1 April 2026", T.money(v.out) + " at " + rt(v.rate) + " with " + L.span(n) + " left: EMI " + T.money(s.emi), v.out],
      ["Interest in " + TB.year() + "", "The first 12 EMIs, month by month on the reducing balance", int],
      ["Sanction date", v.sdate + (ok ? " is inside 1 April 2019 to 31 March 2023" : " is outside 1 April 2019 to 31 March 2023, so no deduction"), ""],
      ["Deduction", ok ? "The interest, up to ₹1,50,000 a year (section 132, formerly 80EEB)" : "None", ded]
    ];
    if (sal) work.push(["Tax in the old regime without it", "On " + T.money(v.salary) + " of salary and " + T.money(od) + " of other deductions", oldWo],
      ["Tax in the old regime with it", "", oldW], ["Tax saved", "", saved], ["Tax in the new regime", "No deduction for this interest in the new regime", nw]);

    var verdict, sub;
    if (!ok) {
      verdict = "<em>No deduction</em>: the loan was not sanctioned between 1 April 2019 and 31 March 2023";
      sub = v.sdate > TO ? "Loans sanctioned from 1 April 2023 don’t qualify for the interest deduction on an electric vehicle. You may still gain through the GST rate, depreciation for business use, or an employer’s car." :
        "Loans sanctioned before 1 April 2019 don’t qualify.";
    } else if (!sal) {
      verdict = "Up to <em>" + T.money(ded) + "</em> of interest comes off your income in " + TB.year() + "";
      sub = "Old regime only. Add your salary to see the tax this saves and whether the old regime still beats the new one.";
    } else if (nw <= oldW) {
      verdict = "The deduction saves <em>" + T.money(saved) + "</em> in the old regime, but the new regime is still <em>" + T.money(oldW - nw) + "</em> cheaper";
      sub = "Interest of " + T.money(int) + " in " + TB.year() + " gives a deduction of " + T.money(ded) + ". Your tax is " + T.money(nw) + " in the new regime against " + T.money(oldW) + " in the old with the deduction.";
    } else {
      verdict = "The deduction saves you <em>" + T.money(saved) + "</em> of tax in " + TB.year() + "";
      sub = "Interest of " + T.money(int) + " gives a deduction of " + T.money(ded) + ". With it the old regime costs " + T.money(oldW) + ", which is " + T.money(nw - oldW) + " less than the new regime.";
    }
    return {
      verdict: verdict, sub: sub,
      rows: [["Interest in " + TB.year() + "", int], ["Deduction allowed", ded],
        sal ? ["Tax in the old regime, with the deduction", oldW] : null, sal ? ["Tax in the new regime", nw] : null,
        sal ? ["Your lower tax", best] : null].filter(Boolean),
      hint: ok ? "<b>Old regime only.</b> The deduction is not available in the new regime, so it helps only if the old regime (with your other deductions) costs you less. You can pick a regime afresh each year." : undefined,
      table: { head: ["Loan year", "EMIs paid", "Interest", "Loan left"], rows: L.years(s.rows).map(function (g, k) { return { cls: k === 0 ? "hi" : "", cells: [g.label, g.paid, g.interest, g.close] }; }) },
      work: work,
      notes: [
        "We take the loan as it stands on 1 April 2026 and treat each 12 EMIs as a tax year. Your lender’s interest certificate has the exact figure: use it when you file.",
        "The deduction is for an individual, on a loan from a bank or non-bank finance company, for an electric vehicle: one that runs only on an electric motor, with a traction battery. A hybrid doesn’t qualify. If you claim the interest elsewhere, for example as a business expense, you can’t claim it here as well."
      ],
      n: { interest: Math.round(int), ded: Math.round(ded), saved: Math.round(saved), elig: ok ? 1 : 0, oldW: Math.round(oldW), oldWo: Math.round(oldWo), nw: Math.round(nw), emi: Math.round(s.emi) },
      share: "My electric vehicle loan interest gives a deduction of " + T.money(ded) + " in " + TB.year() + ".",
      csv: [["Loan year", "EMIs paid", "Interest", "Loan left"]].concat(L.years(s.rows).map(function (g) { return [g.label, Math.round(g.paid), Math.round(g.interest), Math.round(g.close)]; }))
    };
  }

  function empCalc(v) {
    var rg = v.regime === "old" ? "old" : "new", official = v.euse === "official", employerPays = v.epay !== "you", drv = !!v.drv;
    var free = !official && L.carPerkFree(v.salary), none = official || free;
    var pm = none ? 0 : L.perq(false, employerPays, drv), pmBig = none ? 0 : L.perq(true, employerPays, drv);
    var perqY = pm * 12, bigY = pmBig * 12, sal = v.salary > 0, ded = rg === "old" ? v.oded || 0 : 0;
    var lease = v.elease > 0 ? v.elease * 12 : 0;
    if (sal && lease >= v.salary) return { empty: true, emptySub: "The lease would take all of your salary: check the monthly amount." };
    var t0 = sal ? tx({ regime: rg, salary: v.salary, dedOld: ded }) : 0;
    var tP = sal ? tx({ regime: rg, salary: v.salary + perqY, dedOld: ded }) : 0;
    var tBig = sal ? tx({ regime: rg, salary: v.salary + bigY, dedOld: ded }) : 0;
    var tL = sal ? tx({ regime: rg, salary: v.salary - lease + perqY, dedOld: ded }) : 0;
    var extra = tP - t0, extraBig = tBig - t0, leaseSaved = lease ? t0 - tL : 0;
    var verdict, sub;
    if (official) {
      verdict = "An EV used only for work is taxed on <em>nothing</em>";
      sub = "No perquisite, as long as your employer keeps a log of each journey (date, destination, distance and cost) and certifies that the car was used wholly and exclusively for official duties.";
    } else if (free) {
      verdict = "An EV from your employer adds <em>" + T.money(0) + "</em> to your taxable pay";
      sub = "With a salary of " + T.money(L.PERQ_FREE_UPTO) + " or less, a car from your employer isn’t a taxable perk (rule 17), unless you are a director of the company or have a substantial interest in it. Above that line it would be " + T.money(L.perq(false, employerPays, drv)) + " a month.";
    } else if (sal) {
      verdict = "An EV from your employer adds <em>" + T.money(perqY) + "</em> a year to your taxable pay";
      sub = "That is " + T.money(pm) + " a month" + (drv ? ", with the chauffeur" : "") + ", costing you " + T.money(extra) + " of tax in the " + rg + " regime. The same car with a bigger petrol or diesel engine (over 1.6 litres) would add " + T.money(bigY) + ", costing " + T.money(extraBig) + ".";
    } else {
      verdict = "An EV from your employer adds <em>" + T.money(perqY) + "</em> a year to your taxable pay";
      sub = T.money(pm) + " a month" + (drv ? ", with the chauffeur" : "") + ". Add your salary to see the tax on it.";
    }
    var work = [
      ["Perquisite a month", (official ? "Used wholly for official duties, with the documents kept" : free ? "Salary of " + T.money(L.PERQ_FREE_UPTO) + " or less: not a taxable perk (rule 17)" : "Used partly for work and partly privately; " + (employerPays ? "the employer pays running costs" : "you pay for private running")) + (none ? "" : (drv ? "; chauffeur provided by the employer" : "") + ". Electric cars use the lower column whatever their size (rule 15(3), Table II)."), pm],
      ["A year", "× 12", perqY]
    ];
    if (sal) work.push(["Tax without the perquisite", "In the " + rg + " regime on " + T.money(v.salary) + " of salary", t0], ["Tax with it", "", tP], ["Extra tax", "", extra]);
    if (sal && lease) work.push(["If you pay for the car out of your pay", "Taxable salary falls by " + T.money(lease) + " a year (" + T.money(v.elease) + " a month) and rises by the perquisite", -leaseSaved],
      ["Tax saved by the lease", "", leaseSaved]);
    return {
      verdict: verdict, sub: sub,
      cmp: none ? undefined : [
        { label: "Electric car from your employer", value: perqY, win: true, rows: [["A month", pm], sal ? ["Extra tax a year", extra] : null].filter(Boolean) },
        { label: "Petrol or diesel over 1.6 litres", value: bigY, rows: [["A month", pmBig], sal ? ["Extra tax a year", extraBig] : null].filter(Boolean) }
      ],
      rows: sal && lease && !official ? [["Taxable salary falls by", lease], ["Perquisite added", perqY], ["Tax saved a year", leaseSaved]] : undefined,
      hint: official ? undefined : "<b>Ask your employer how the car is valued.</b> These are the flat values in rule 15(3) of the Income-tax Rules, 2026, for a car the employer owns or hires. If the car is leased out of your pay, see the " +
        link("car-loan-tax-calculator", "car loan tax calculator") + " to compare it with buying, and the " + link("company-car-perquisite-calculator", "company car perquisite calculator") + " for the full rules.",
      work: work,
      notes: [
        "Rule 15(3), Table II gives the value a month for a car used partly for work and partly for private use: ₹5,000 (plus ₹3,000 for a chauffeur) when the employer meets the running costs and the engine is up to 1.6 litres or the car is electric; ₹2,000 when you meet the private running costs.",
        "Your employer’s payroll applies the rule. These figures check what to expect on your payslip and in Form 130 (formerly Form 16)."
      ],
      n: { pm: pm, pmBig: pmBig, perqY: perqY, bigY: bigY, extra: Math.round(extra), extraBig: Math.round(extraBig), leaseSaved: Math.round(leaseSaved) },
      share: "An electric car from my employer is taxed on " + T.money(pm) + " a month."
    };
  }

  function bizCalc(v) {
    if (!v.cost) return { empty: true, emptySub: "Enter the electric vehicle’s price: what you paid, with GST." };
    if (!(v.share > 0)) return { empty: true, emptySub: "Enter the share of its use that is for your business or profession, such as 60." };
    if (v.share > 100) return { empty: true, emptySub: "The work share can’t be more than 100%." };
    var Y = Math.round(v._given.yrs ? v.yrs : 5);
    if (Y < 1 || Y > 10) return { empty: true, emptySub: "Compare over 1 to 10 years." };
    var rg = v.regime === "old" ? "old" : "new", pres = !!v.pres, inc = pres ? 0 : v.inc || 0;
    var o = { cost: v.cost, rows: [], share: v.share / 100, run: 0, half: !!v.late, years: Y, inc: inc, regime: rg };
    var ev = L.bizCar(Object.assign({ rate: 0.4 }, o)), pc = L.bizCar(Object.assign({ rate: 0.15 }, o));
    var d1e = ev.rows[0].dep, d1p = pc.rows[0].dep;
    var rows = ev.rows.map(function (r, k) { return { cells: ["Year\u00a0" + r.y, r.dep, pc.rows[k].dep, r.dep - pc.rows[k].dep].concat(inc > 0 ? [r.saved, pc.rows[k].saved] : []) }; });
    var head = ["Year", "EV at 40%", "Petrol or diesel at 15%", "EV ahead by"].concat(inc > 0 ? ["Tax saved, EV", "Tax saved, petrol"] : []);
    var foot = ["Total", ev.tot.dep, pc.tot.dep, ev.tot.dep - pc.tot.dep].concat(inc > 0 ? [ev.tot.saved, pc.tot.saved] : []);
    var verdict, sub;
    if (pres) {
      verdict = "On presumptive tax there is <em>no separate depreciation</em>";
      sub = "Under section 44AD or 44ADA the car is covered by the fixed share of receipts taken as profit. Keep the books and file under the normal rules to claim depreciation.";
    } else if (inc > 0) {
      verdict = "The EV’s faster depreciation saves <em>" + T.money(ev.tot.saved - pc.tot.saved) + "</em> more tax over " + plural(Y, "year") + " than a petrol car of the same price";
      sub = "Depreciation on the work share is " + T.money(ev.tot.dep) + " for the EV and " + T.money(pc.tot.dep) + " for a petrol or diesel car, at your slab rates.";
    } else {
      verdict = "In year 1 the EV gets <em>" + T.money(d1e) + "</em> of depreciation, against " + T.money(d1p) + " for a petrol or diesel car";
      sub = "On the " + rt(v.share) + " work share. Add your taxable income to see the tax it saves.";
    }
    return {
      verdict: verdict, sub: sub,
      cmp: pres ? undefined : [
        { label: "Electric vehicle, 40% a year", value: ev.tot.dep, win: true, rows: [["Year 1", d1e], ["Value left for tax", ev.rows[Y - 1].close]] },
        { label: "Petrol or diesel car, 15% a year", value: pc.tot.dep, rows: [["Year 1", d1p], ["Value left for tax", pc.rows[Y - 1].close]] }
      ],
      table: pres ? undefined : { head: head, rows: rows, foot: foot },
      hint: pres ? undefined : "<b>It is mostly about timing.</b> Over the car’s whole life both claim the same total, the price less what you sell it for. The EV claims it sooner, so each rupee of tax saved comes earlier. Only the " + rt(v.share) + " work share counts, and GST on a car is not recoverable, so it is part of the cost.",
      work: [
        ["Rates", "Appendix I to the Income-tax Rules, 2026: electrically operated vehicles 40%; motor cars 15%; both on the written-down value", ""],
        ["Year 1", T.money(v.cost) + " × 40%" + (v.late ? " × ½ as the vehicle was used for under 180 days" : "") + " × " + rt(v.share) + " work share", d1e],
        ["Petrol or diesel car, year 1", T.money(v.cost) + " × 15%" + (v.late ? " × ½" : "") + " × " + rt(v.share), d1p]
      ],
      notes: [
        "For an individual in the new regime, depreciation on a block can’t exceed 40% of its written-down value (rule 25(2)): the EV’s 40% is at that limit.",
        "We treat each year as a tax year, assume the vehicle is the only asset in its block, and work the tax on the income you enter at slab rates in the " + rg + " regime.",
        "See the " + link("car-loan-tax-calculator", "car loan tax calculator") + " to add the loan’s interest."
      ],
      n: { d1: Math.round(d1e), d1p: Math.round(d1p), dep: Math.round(ev.tot.dep), depP: Math.round(pc.tot.dep), saved: Math.round(ev.tot.saved), savedP: Math.round(pc.tot.saved), saved1: Math.round(ev.rows[0].saved), savedP1: Math.round(pc.rows[0].saved), left: Math.round(ev.rows[Y - 1].close), leftP: Math.round(pc.rows[Y - 1].close) },
      share: "As a business vehicle an EV gets " + T.money(d1e) + " of depreciation in year 1, against " + T.money(d1p) + " for a petrol car.",
      csv: pres ? undefined : [head].concat(rows.map(function (r) { return r.cells.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }))
    };
  }

  function gstCalc(v) {
    if (!v.gprice) return { empty: true, emptySub: "Enter the electric vehicle’s price." };
    var incl = v.gbasis !== "ex", base = incl ? v.gprice / 1.05 : v.gprice;
    var g5 = base * 0.05, g18 = base * 0.18, g40 = base * 0.4;
    var tot5 = base + g5, tot18 = base + g18, tot40 = base + g40;
    return {
      verdict: "GST on this electric vehicle is <em>" + T.money(g5) + "</em> at 5%",
      sub: "The same price before GST would carry " + T.money(g18) + " on a small petrol or diesel car and " + T.money(g40) + " on a larger one, which is " + T.money(g40 - g5) + " more.",
      cmp: [
        { label: "Electric vehicle, 5%", value: tot5, win: true, rows: [["Price before GST", base], ["GST at 5%", g5]] },
        { label: "Small petrol or diesel car, 18%", value: tot18, rows: [["Price before GST", base], ["GST at 18%", g18]] },
        { label: "Larger car or SUV, 40%", value: tot40, rows: [["Price before GST", base], ["GST at 40%", g40]] }
      ],
      hint: "<b>Same price before GST, three bills.</b> Real cars at these rates have different prices before GST, so this shows what the rate alone does. There is no compensation cess on any of them since 22 September 2025.",
      work: [
        ["Price before GST", incl ? T.money(v.gprice) + " ÷ 1.05, since the price you typed includes 5% GST" : "The price you typed", base],
        ["GST on an EV", "5%, Notification 9/2025-Central Tax (Rate), Schedule I", g5],
        ["GST at the small-car rate", "18%: petrol, LPG or CNG up to 1,200 cc, or diesel up to 1,500 cc, and not over 4,000 mm long", g18],
        ["GST at the rate for other cars", "40%: bigger engines or longer cars, SUVs included, with no cess", g40]
      ],
      notes: [
        "GST rates changed on 22 September 2025: small cars came down from 28% to 18%, larger cars from 28% plus cess to a flat 40%, and electric vehicles stayed at 5%.",
        "A hybrid is not an electrically operated vehicle, which means one that runs only on electricity, so it pays the car rates. Registration and road tax are extra and vary by state."
      ],
      n: { base: Math.round(base), g5: Math.round(g5), g18: Math.round(g18), g40: Math.round(g40), tot5: Math.round(tot5) },
      share: "GST on an electric vehicle at 5% is " + T.money(g5) + " on this price."
    };
  }

  TB.tool({
    calc: function (v) {
      var m = v.mode || "loan";
      return m === "emp" ? empCalc(v) : m === "biz" ? bizCalc(v) : m === "gst" ? gstCalc(v) : loanCalc(v);
    },
    render: function (r, v, ctx) {
      var m = v.mode || "loan";
      [].forEach.call(ctx.form.querySelectorAll("[data-loan-show]"), function (el) {
        el.hidden = (" " + el.getAttribute("data-loan-show") + " ").indexOf(" " + m + " ") < 0;
      });
    }
  });
})();

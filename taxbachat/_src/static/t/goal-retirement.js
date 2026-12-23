/* Retirement corpus calculator: the money you need when you stop working, what your EPF, NPS, PPF and other
   savings will grow to, the gap and the monthly saving that closes it, and how each source is taxed when you
   draw it. A second mode plans a parent's retirement. Works in whole years: each year's expenses come out at
   the start of the year and the rest keeps earning the after-retirement return. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.goal;
  var money = T.money, big = G.big;

  function calc(v) {
    var pa = v.who === "parent";
    var age = G.amt(v, "age"), spend = G.amt(v, "spend");
    if (!age && !spend) return { empty: true, emptySub: pa ? "Enter your parent’s age and monthly expenses to start." : "Enter your age and monthly expenses to start." };
    if (!age) return { empty: true, emptySub: pa ? "Enter your parent’s age." : "Enter your age." };
    if (age > 110) return { empty: true, emptySub: "Check the age: it should be in years, such as 35." };
    if (!spend) return { empty: true, emptySub: "Enter the monthly expenses " + (pa ? "your parent has" : "you have") + " today, such as ₹50,000." };
    var retire = G.pick(v, "retire", 60), life = G.pick(v, "life", 85);
    if (life <= age) return { empty: true, emptySub: "Plan until an age after " + (pa ? "your parent’s" : "your") + " age today, such as 85 or 90." };
    if (retire > age && life <= retire) return { empty: true, emptySub: "Plan until an age after retirement, such as 85 or 90." };

    var i = G.pct(v, "infl", 0.06), r1 = G.pct(v, "r1", 0.10), r2 = G.pct(v, "r2", 0.07);
    var re = G.pct(v, "epfr", 0.0825), rp = G.pct(v, "ppfr", 0.071);
    var n = Math.max(0, retire - age), start = Math.max(age, retire), m = life - start;
    var at = n ? "at " + retire : "now";
    var e1 = spend * 12 * Math.pow(1 + i, n);
    var F = G.payFactor(r2, i, m), need = e1 * F;

    var epf = G.amt(v, "epf"), epfm = G.amt(v, "epfm"), nps = G.amt(v, "nps"), npsm = G.amt(v, "npsm");
    var ppf = G.amt(v, "ppf"), ppfy = G.amt(v, "ppfy"), oth = G.amt(v, "oth"), othm = G.amt(v, "othm");
    // EPF grows by the EPF rule and NPS with money in at each month's end, as on epf-calculator and nps-calculator
    // (TB.grow, grow-lib.js); other savings are saved at the start of each month.
    var W = TB.grow, months = Math.round(n * 12);
    var fE = W.epf(epf, epfm, re, months);
    var fN = W.nps(nps, npsm, r1, months);
    var fP = G.fv(ppf, rp, n) + ppfy * G.yearlyFactor(rp, n);
    var fO = G.fv(oth, r1, n) + othm * G.sipFactor(r1, n);
    var have = fE + fN + fP + fO, gap = need - have;
    var sipF = G.sipFactor(r1, n);
    var sip = gap > 0 && sipF ? gap / sipF : 0;
    var lump = gap > 0 && n ? gap / Math.pow(1 + r1, n) : 0;
    var support = gap > 0 && !n && F ? gap / F / 12 : 0;

    // NPS at exit: non-government subscribers may take up to 80% as cash, government ones 60%; only 60% is tax-free.
    var gov = !!v.npsgov, cap = gov ? 0.6 : 0.8;
    var npsFree = fN * 0.6, npsExtra = fN * (cap - 0.6), npsAnn = fN * (1 - cap);

    var who = pa ? "Your parent" : "You", whose = pa ? "your parent’s" : "your";
    var verdict, sub;
    if (n && gap > 0) {
      verdict = who + (pa ? " needs " : " need ") + "<em>" + big(need) + "</em> " + at;
      sub = (have ? whose.charAt(0).toUpperCase() + whose.slice(1) + " savings should grow to " + big(have) + ". " : "") +
        "Save <b>" + money(sip) + " a month</b> from now to close the " + big(gap) + " gap, or put " + big(lump) + " away today.";
    } else if (n) {
      verdict = (pa ? "Your parent is" : "You’re") + " on track: <em>" + big(-gap) + "</em> to spare " + at;
      sub = "The corpus needed " + at + " is " + big(need) + "; " + whose + " savings should grow to " + big(have) + ".";
    } else if (gap > 0) {
      verdict = who + (pa ? " needs " : " need ") + "<em>" + big(need) + "</em> now";
      sub = (have ? "Savings of " + big(have) + " leave a gap of " + big(gap) + ". " : "") + "To fill it, " +
        (pa ? "your parent needs about " : "you need about ") + "<b>" + money(support) + " a month</b> this year from other income or family, rising " + G.p(i) + " a year.";
    } else {
      verdict = (pa ? "Your parent’s" : "Your") + " savings are enough: <em>" + big(-gap) + "</em> to spare";
      sub = "Needed now: " + big(need) + "; savings: " + big(have) + ".";
    }

    var work = [];
    if (n) work.push(["Years until retirement", retire + " − " + age, G.yrs(n)]);
    else work.push(["Already retired", "The money has to last from " + start, ""]);
    if (n) work.push(["Monthly expenses at retirement", money(spend) + " today, rising " + G.p(i) + " a year for " + G.yrs(n), e1 / 12]);
    work.push(["First year’s expenses in retirement", (n ? "The monthly figure" : money(spend)) + " × 12", e1]);
    work.push(["Years the money must last", life + " − " + start, G.yrs(m)]);
    work.push(["Corpus needed " + at, "First year’s expenses × " + F.toFixed(2) + ": each year’s expenses come out at the start of the year and rise " +
      G.p(i) + " a year, while the rest earns " + G.p(r2), need]);
    var src = function (name, bal, rate, more, moreWord, fvv) {
      if (!bal && !more) return;
      work.push([name + " " + at, (bal ? money(bal) + " growing at " + G.p(rate) + (n ? " for " + G.yrs(n) : "") : "") +
        (more && n ? (bal ? ", plus " : "") + money(more) + " " + moreWord : ""), fvv]);
    };
    src("EPF", epf, re, epfm, "a month (the EPF rule: each month’s money earns from the month after, credited yearly)", fE);
    src("NPS", nps, r1, npsm, "a month, put in at each month’s end", fN);
    src("PPF", ppf, rp, ppfy, "a year", fP);
    src("Other savings", oth, r1, othm, "a month", fO);
    if (have) work.push(["Your savings " + at, "", have]);
    work.push([gap > 0 ? "Gap" : "To spare", "Corpus needed − savings", Math.abs(gap)]);
    if (sip) work.push(["Monthly saving to close it", "Saved at the start of each month for " + Math.round(n * 12) + " months, earning " + G.p(r1) + " a year", sip]);
    if (lump) work.push(["Or a lump sum today", "The gap ÷ (1 + " + G.p(r1) + ")^" + n, lump]);
    if (support) work.push(["Support needed this year", "The gap ÷ " + F.toFixed(2) + " ÷ 12, rising " + G.p(i) + " a year after that", support]);

    // How each source is taxed when it is drawn.
    var tx = [];
    if (fE) tx.push("<b>EPF, " + big(fE) + ":</b> tax-free when withdrawn after five years of continuous service. Interest on your own contributions above ₹2.5 lakh a year is taxed each year.");
    if (fP) tx.push("<b>PPF, " + big(fP) + ":</b> tax-free, interest and all.");
    if (fN) {
      tx.push("<b>NPS cash, up to 60% (" + big(npsFree) + "):</b> tax-free.");
      if (npsExtra) tx.push("<b>NPS cash from 60% to 80% (" + big(npsExtra) + "):</b> since December 2025 you can take it, but it is taxed at your slab rate in that year.");
      tx.push("<b>NPS annuity, at least " + (gov ? "40%" : "20%") + " (" + big(npsAnn) + "):</b> buys a pension that is taxed at your slab rate every year.");
    }
    if (fO) tx.push("<b>Other savings, " + big(fO) + ":</b> equity funds and shares pay 12.5% on long-term gains above ₹1.25 lakh a year; FD interest and gains on debt funds bought from April 2023 are taxed at your slab rate.");
    var html = tx.length ? '<div class="goal-tax"><h3>Tax when ' + (pa ? "your parent draws" : "you draw") + ' each source</h3><ul class="bullets">' +
      tx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>" : "";

    var hint = fN && !gov && npsExtra ?
      "<b>Only 60% of NPS is tax-free.</b> Non-government subscribers may now take up to 80% as cash, but the slice from 60% to 80% (" + big(npsExtra) + ") is added to income and taxed at the slab rate that year. Leaving it in to buy a larger pension spreads that tax over the years instead." :
      "<b>In retirement the tax is on income, not withdrawals.</b> Taking money out of " + whose + " own savings isn’t taxed; the interest, pension and gains they earn are. Under the new regime a resident pays no tax on taxable income up to ₹12 lakh a year, apart from capital gains taxed at special rates.";

    var notes = [
      "Inflation and returns are assumptions, not promises: one percentage point either way changes the answer a lot, so try a few. We work in whole years.",
      "EPF earned 8.25% for 2025-26 and PPF pays 7.1% for " + TB.rateQ.label + "; the PPF rate is reset every quarter. " + TB.rateNote(true) + " PPF runs 15 years and can be extended in five-year blocks, so we assume it stays invested.",
      "We count the whole NPS corpus in the pot. At least " + (gov ? "40%" : "20%") + " must buy an annuity, which pays a pension for life rather than a lump sum" + (fN && fN <= 8e5 ? "; a corpus of ₹8 lakh or less can be taken out in full" : "") + "."
    ];
    if (pa) notes.push("Money you give your parents is a gift from a relative, so it isn’t taxed, and the interest it earns in their name is taxed as their income, often at a lower rate. At 60 or more they can put up to ₹30 lakh in the Senior Citizens’ Savings Scheme (8.2% for " + TB.rateQ.label + ", taxable); in the old regime they can deduct up to ₹50,000 of deposit interest, and banks cut no TDS until a senior’s interest passes ₹1 lakh a year.");

    var csv = [["Step", "How", "Amount"]].concat(work.map(function (w) { return [T.strip(w[0]), T.strip(w[1]), typeof w[2] === "number" ? Math.round(w[2]) : w[2]]; }));
    return {
      verdict: verdict, sub: sub,
      cmp: [{ label: "Needed " + at, value: big(need) }, { label: "Savings " + at, value: big(have) },
        { label: gap > 0 ? "Gap" : "To spare", value: big(Math.abs(gap)), win: gap <= 0 }],
      rows: [["Monthly expenses " + (n ? "at " + retire : "today"), e1 / 12], ["Years the money must last", G.yrs(m)],
        sip ? ["Monthly saving to close the gap", sip] : null, lump ? ["Or a lump sum today", lump] : null,
        support ? ["Monthly support needed this year", support] : null],
      html: html, hint: hint, work: work, notes: notes,
      n: { need: Math.round(need), have: Math.round(have), gap: Math.round(gap), sip: Math.round(sip), lump: Math.round(lump),
        support: Math.round(support), e1: Math.round(e1), factor: Math.round(F * 10000) / 10000, years: n, last: m,
        epf: Math.round(fE), nps: Math.round(fN), ppf: Math.round(fP), other: Math.round(fO),
        npsFree: Math.round(npsFree), npsExtra: Math.round(npsExtra), npsAnnuity: Math.round(npsAnn) },
      share: (pa ? "My parent needs " : "I need ") + big(need) + " " + (n ? "to retire at " + retire : "for retirement now") +
        (sip ? ", and saving " + money(sip) + " a month closes the gap" : "") + ".",
      csv: csv
    };
  }

  G.reg("retirement-corpus-calculator", calc, {
    render: function (r, v, ctx) { ctx.form.classList.toggle("goal-parent", v.who === "parent"); }
  });
})();

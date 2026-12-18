/* Goal savings calculator: what a goal (education, a wedding, a home down payment, a car, travel) will cost
   when you need it, the monthly saving or lump sum that gets you there, and tax-efficient places to save for
   it. Price rise and return defaults are assumptions the person can change. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.goal;
  var money = T.money, big = G.big;

  // Our starting assumptions for how fast each goal's cost rises, with the reason shown on the page.
  var GOALS = {
    edu: { name: "your child’s higher education", short: "education", infl: 0.08,
      why: "College fees, especially for private and overseas courses, have often risen faster than prices in general, so we start at 8% a year." },
    wed: { name: "the wedding", short: "a wedding", infl: 0.06, why: "We assume wedding costs rise with prices in general, 6% a year." },
    home: { name: "the down payment", short: "a home down payment", infl: 0.06,
      why: "Home prices vary a lot by city and year; 6% a year is a middle assumption. Check prices where you want to buy." },
    car: { name: "the car", short: "a car", infl: 0.05, why: "We assume car prices rise 5% a year; check the model you want." },
    trip: { name: "the trip", short: "travel", infl: 0.06, why: "We assume travel costs rise 6% a year; fares abroad also move with the rupee." },
    other: { name: "your goal", short: "your goal", infl: 0.06, why: "We assume 6% a year, close to long-run inflation." }
  };
  // Starting return by how far away the goal is: money needed soon belongs somewhere steady.
  var retFor = function (n) { return n <= 3 ? 0.065 : n <= 7 ? 0.08 : 0.10; };
  var retWhy = function (n) {
    return n <= 3 ? "For a goal three years away or less we assume 6.5%, the kind of rate deposits and debt funds pay; shares can fall just when you need the money." :
      n <= 7 ? "For a goal four to seven years away we assume 8%, a mix of shares and safer savings." :
        "For a goal more than seven years away we assume 10%, mostly from shares, which can fall in any one year.";
  };

  function places(n, girl, g) {
    var L = [], fit = function (ok, text) { return '<span class="' + (ok ? "ok" : "bad") + '">' + text + "</span>"; };
    if (girl && (g === "edu" || g === "wed"))
      L.push("<b>Sukanya Samriddhi</b>, for a daughter under 10: 8.2% for " + TB.rateQ.label + ", tax-free, and in the old regime deposits count for 80C. " +
        fit(true, "Half can come out once she turns 18 or passes Class 10, for her education; the account matures 21 years after opening.") +
        ' <a href="../sukanya-samriddhi-calculator/">Sukanya Samriddhi calculator</a>');
    L.push("<b>PPF</b>: 7.1% for " + TB.rateQ.label + ", tax-free, 80C in the old regime. " + TB.rateNote() + " " +
      (n >= 15 ? fit(true, "Fits: it matures after 15 years.") : n >= 7 ? fit(true, "Partly: one withdrawal a year is allowed from the seventh year.") :
        fit(false, "Locked in too long for this goal.")) + ' <a href="../ppf-calculator/">PPF calculator</a>');
    L.push("<b>ELSS funds</b>: equity funds with a three-year lock-in for each instalment, 80C in the old regime; long-term gains above ₹1.25 lakh a year are taxed at 12.5%. " +
      (n >= 5 ? fit(true, "Fits, if you can live with the ups and downs.") : n >= 3 ? fit(false, "Risky: shares may be down when you need the money.") :
        fit(false, "The lock-in runs past your date.")) + ' <a href="../elss-calculator/">ELSS calculator</a>');
    if (n >= 5) L.push("<b>Other equity funds</b>: no lock-in; the same 12.5% tax on long-term gains above ₹1.25 lakh a year, and 20% on gains within a year. " +
      fit(true, "Fits a goal five years or more away; move to safer savings as the date gets close."));
    L.push("<b>Fixed and recurring deposits</b>: a fixed rate, but the interest is taxed at your slab rate every year. " +
      (n <= 5 ? fit(true, "Fits a near goal.") : fit(true, "Safe, but tax and inflation eat much of the return over long periods.")));
    L.push("<b>Debt funds</b>: gains on units bought from April 2023 are taxed at your slab rate, but only when you sell, so the whole amount keeps growing until then. " +
      (n <= 5 ? fit(true, "Fits a near goal.") : fit(true, "Fits the safer part of a longer plan.")) +
      ' <a href="../fd-vs-debt-fund-calculator/">FD vs debt fund calculator</a>');
    return L;
  }

  function calc(v) {
    var key = GOALS[v.goal] ? v.goal : "edu", g = GOALS[key];
    var cost = G.amt(v, "cost"), n = +v.years || 0;
    if (!cost && !n) return { empty: true, emptySub: "Enter what the goal would cost today and how many years away it is." };
    if (!cost) return { empty: true, emptySub: "Enter what " + g.name + " would cost today." };
    if (n <= 0) return { empty: true, emptySub: "Enter how many years away it is, such as 5." };
    if (n > 60) return { empty: true, emptySub: "Check the years: this works up to 60 years ahead." };
    var gi = G.pct(v, "infl", g.infl), r = G.pct(v, "ret", retFor(n));
    var have = G.amt(v, "have");
    var future = cost * Math.pow(1 + gi, n), grown = have * Math.pow(1 + r, n), gap = future - grown;
    var months = Math.round(n * 12), sipF = G.sipFactor(r, n);
    var sip = gap > 0 && sipF ? gap / sipF : 0, lump = gap > 0 ? gap / Math.pow(1 + r, n) : 0;
    var paid = sip * months, growth = gap > 0 ? gap - paid : 0;
    var when = G.yrs(n);

    var verdict, sub;
    if (gap > 0) {
      verdict = "Save <em>" + money(sip) + " a month</em>";
      sub = "for " + months + " months to have " + big(future) + " in " + when + ": " + big(cost) + " today, rising " + G.p(gi) +
        " a year" + (have ? ", less what your " + money(have) + " will grow to" : "") + ". Or put " + big(lump) + " away today.";
    } else {
      verdict = "Already funded: <em>" + big(-gap) + "</em> to spare";
      sub = "Your " + money(have) + " should grow to " + big(grown) + " in " + when + ", more than the " + big(future) + " " + g.name + " will cost.";
    }
    var work = [["Cost when you need it", money(cost) + " × (1 + " + G.p(gi) + ")^" + (Math.round(n * 100) / 100), future]];
    if (have) work.push(["What you’ve saved, grown", money(have) + " × (1 + " + G.p(r) + ")^" + (Math.round(n * 100) / 100), grown]);
    work.push([gap > 0 ? "Still to find" : "To spare", have ? "Cost then − savings then" : "", Math.abs(gap)]);
    if (sip) {
      work.push(["Monthly saving", "Saved at the start of each month for " + months + " months, earning " + G.p(r) + " a year: still to find ÷ " +
        sipF.toFixed(2), sip]);
      work.push(["Of which you put in", money(sip) + " × " + months, paid], ["And growth adds", "", growth]);
      work.push(["Or a lump sum today", "Still to find ÷ (1 + " + G.p(r) + ")^" + (Math.round(n * 100) / 100), lump]);
    }
    var girl = !!v.girl;
    var html = '<div class="goal-tax"><h3>Where to save for it, and the tax</h3><ul class="bullets">' +
      places(n, girl, key).map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    var hint = (key === "edu" && !girl) ?
      "<b>Saving for a daughter under 10?</b> Tick the box: Sukanya Samriddhi pays 8.2% tax-free, and half of it can be taken out for her education once she turns 18 or passes Class 10." :
      "<b>In the old regime</b>, up to ₹1.5 lakh a year in PPF, Sukanya Samriddhi or ELSS also comes off your taxable income under 80C, worth up to ₹46,800 a year at the 30% slab. The new regime has no 80C.";
    var notes = [
      g.why + (v._given && v._given.infl ? " You set " + G.p(gi) + "." : ""),
      retWhy(n) + (v._given && v._given.ret ? " You set " + G.p(r) + "." : ""),
      "Returns and price rises are assumptions, not promises. A saving that rises with your pay each year (a step-up) can start lower; review the plan every year."
    ];
    return {
      verdict: verdict, sub: sub,
      cmp: [{ label: "Cost in " + when, value: big(future) }, { label: gap > 0 ? "Monthly saving" : "Savings then", value: gap > 0 ? money(sip) : big(grown), win: gap <= 0 }],
      rows: [["Cost today", cost], ["Price rise a year", G.p(gi)], ["Return a year", G.p(r)], have ? ["Already saved", have] : null,
        gap > 0 ? ["Or a lump sum today", lump] : null],
      html: html, hint: hint, work: work, notes: notes,
      n: { future: Math.round(future), grown: Math.round(grown), gap: Math.round(gap), sip: Math.round(sip), lump: Math.round(lump),
        paid: Math.round(paid), months: months, infl: Math.round(gi * 10000) / 100, ret: Math.round(r * 10000) / 100 },
      share: gap > 0 ? "Saving " + money(sip) + " a month gets me " + big(future) + " for " + g.short + " in " + when + "." :
        "My savings already cover " + g.short + ".",
      csv: [["Step", "How", "Amount"]].concat(work.map(function (w) { return [w[0], T.strip(w[1]), Math.round(w[2])]; }))
    };
  }

  G.reg("goal-savings-calculator", calc, {
    render: function (r, v, ctx) {
      var g = GOALS[v.goal] || GOALS.edu, a = ctx.form.querySelector("#infl"), b = ctx.form.querySelector("#ret"), n = +v.years || 0;
      if (a) a.placeholder = String(+(g.infl * 100).toFixed(2));
      if (b && n > 0) b.placeholder = String(+(retFor(n) * 100).toFixed(2));
    }
  });
})();

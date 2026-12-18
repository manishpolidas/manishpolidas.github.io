/* Small savings and deposits: Sukanya Samriddhi, the Senior Citizens’ Savings Scheme, NSC, Kisan Vikas Patra and
   the five-year tax-saver FD. All five calculators live in this one file so tests/schemes_save.json can check each
   of them from a single page: TB.ssav.<name>(v) is the pure calculation, and TB.ssav.check() runs one for a test.
   Scheme rates and limits come from the page's data (tools/schemes_save.py), with the quarter they apply to.
   Income tax always comes from TB.tax: nothing here works out slabs, rebate, surcharge or cess. */
(function () {
  var TB = window.TB, T = TB.T;
  var S = (TB.ssav = {});
  var M = function (n) { return T.money(Math.round(n)); };
  // Round to the rupee after clearing float noise (8.2/100 * 250 = 20.4999..., which should be 21).
  var R1 = function (n) { return Math.round(Math.round(n * 100) / 100); };
  var data = function () { return T.data() || {}; };
  // 0.082 -> "8.2%", 0.0775 -> "7.75%"
  var rp = function (r) { return +(r * 100).toFixed(2) + "%"; };
  // 2026 -> "2026-27"
  var ty = function (y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var sum = function (a, f) { return a.reduce(function (s, x) { return s + f(x); }, 0); };
  var regimeName = function (rg) { return rg === "old" ? "old regime" : "new regime"; };

  // The rate typed in the form (a percentage), or the current one from the page's data when the field is blank.
  function rateOf(v, key, need) {
    var g = v._given || {}, def = key ? ((data().rates || {})[key] || 0) : 0, eg = def || 7;
    if (g.rate && !(v.rate > 0)) return { bad: "Enter the interest rate as a percentage, such as " + eg + "." };
    if (g.rate && v.rate > 20) return { bad: "That rate looks too high. Type it as a percentage, such as " + eg + "." };
    var x = g.rate ? v.rate : def;
    if (!(x > 0)) return { bad: need || "Enter the interest rate." };
    return { r: x / 100, current: !!def && Math.abs(x - def) < 1e-9 };
  }

  // Who is paying the tax: regime, age, salary or pension, other slab income and other 80C (capped at ₹1.5 lakh).
  function person(v, ageIfBlank) {
    var g = v._given || {}, c80 = (data().c80 || TB.tax.L.c80);
    return {
      regime: v.regime === "old" ? "old" : "new",
      age: g.age ? Math.max(0, +v.age || 0) : ageIfBlank || 0,
      ageGiven: !!g.age,
      salary: Math.max(0, +v.salary || 0),
      other: Math.max(0, +v.oinc || 0),
      c80: Math.min(c80, Math.max(0, +v.c80 || 0)),
      ded: Math.max(0, +v.ded || 0)
    };
  }

  // Income tax for one year, from the shared engine. other: slab income besides salary or pension;
  // ded: old-regime deductions (the new regime allows none of these).
  function tax(p, other, ded, extra) {
    return TB.tax.compute(Object.assign({ regime: p.regime, age: p.age, salary: p.salary, other: Math.max(0, other || 0),
      dedOld: Math.max(0, ded || 0), dedNew: 0 }, extra || {})).total;
  }

  // The yearly rate that makes a run of yearly cash flows (year 0 first) add up to nothing.
  function irr(flows) {
    var lo = -0.99, hi = 1;
    var f = function (r) { return flows.reduce(function (s, c, t) { return s + c / Math.pow(1 + r, t); }, 0); };
    for (var i = 0; i < 100; i++) { var mid = (lo + hi) / 2; if (f(mid) > 0) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }

  var yearsMonths = function (m) {
    var y = Math.floor(m / 12), r = m % 12;
    return y + " years" + (r ? " " + r + (r === 1 ? " month" : " months") : "");
  };

  // ------------------------------------------------------------------ Sukanya Samriddhi
  S.ssy = function (v) {
    var d = data(), k = d.ssy || {}, y0 = d.startYear || 2026;
    var dep = Math.max(0, v.dep || 0), a = Math.floor(Math.max(0, v.gage || 0));
    if (!dep) return { empty: true, emptySub: "Enter what you will put in each year, from ₹250 to ₹1.5 lakh." };
    if (dep < k.min) return { empty: true, emptySub: "The least you can put in is " + M(k.min) + " a year." };
    if (a >= k.ageUnder) return { empty: true, emptySub: "An account can be opened only for a girl under 10. For an older child, a " +
      link("ppf-calculator", "PPF account") + " in her name is one option." };
    var rr = rateOf(v, "ssy");
    if (rr.bad) return { empty: true, emptySub: rr.bad };
    var r = rr.r, asked = dep;
    dep = Math.min(dep, k.max);
    var share = { apr: 1, mon: 13 / 24, mar: 0 }, when = share[v.when] != null ? v.when : "apr";
    var want = Math.max(0, v.wd || 0), wy = 19 - a; // the account year in which she is 18

    // Interest is worked out monthly on the lowest balance between the 5th and the month's end and added each March.
    // part: the share of a year's interest the year's own deposit earns (all of it by 5 April, 13/24 paid monthly by
    // the 5th, none paid in March after the 5th). A withdrawal comes off at the start of the year she is 18.
    function grow(part) {
      var bal = 0, o = { dep: 0, int: 0, wd: 0, cap: 0, y15: 0, list: [] };
      for (var y = 1; y <= k.term; y++) {
        var inn = y <= k.payYears ? dep : 0, out = 0;
        if (want && y === wy) { o.cap = Math.floor(bal / 2); out = Math.min(want, o.cap); o.wd = out; }
        var it = R1((bal - out) * r + inn * r * part);
        bal = bal - out + inn + it;
        o.dep += inn; o.int += it;
        if (y === k.payYears) o.y15 = bal;
        o.list.push({ y: y, age: a + y - 1, inn: inn, out: out, it: it, bal: bal });
      }
      o.bal = bal;
      return o;
    }
    var o = grow(share[when]), L1 = o.list[0], L2 = o.list[1];
    var alt = when !== "apr" ? grow(1) : null;

    // 80C in the old regime: what this year's deposit takes off your tax, within ₹1.5 lakh with your other 80C.
    var p = person(v), save = 0, room = Math.max(0, (d.c80 || 150000) - p.c80);
    if (p.regime === "old" && (p.salary || p.other)) save = tax(p, p.other, p.c80) - tax(p, p.other, p.c80 + Math.min(dep, room));

    var showWd = want > 0;
    var rows = o.list.map(function (x) {
      var c = [String(x.y), ty(y0 + x.y - 1), String(x.age), x.inn, x.it];
      if (showWd) c.push(x.out ? -x.out : 0);
      c.push(x.bal);
      return { cls: x.y === k.term ? "hi" : x.inn ? "" : "mu", cells: c };
    });
    var head = ["Year", "Tax year", "Her age", "You put in", "Interest", "Balance"];
    if (showWd) head.splice(5, 0, "Taken out");
    var foot = ["Total", "", "", o.dep, o.int, o.bal];
    if (showWd) foot.splice(5, 0, -o.wd);
    var late = o.list.slice(k.payYears).reduce(function (s, x) { return s + x.it; }, 0);

    var hows = {
      apr: "(" + M(0) + " + " + M(dep) + ") × " + rp(r),
      mon: M(dep) + " × " + rp(r) + " × 13/24: each month’s instalment earns from its own month",
      mar: "Nothing on money paid in March after the 5th: it earns from April"
    };
    var work = [
      ["You put in each year", asked > k.max ? "Capped at ₹1.5 lakh, the most allowed in a tax year" : "For the first 15 years", dep],
      ["The rate", rp(r) + " a year, worked out monthly and added to the account each March", ""],
      ["Interest in year 1", hows[when], L1.it],
      ["Interest in year 2", "(" + M(L1.bal) + (when === "apr" ? " + " + M(dep) : "") + ") × " + rp(r) +
        (when === "mon" ? " + " + M(dep) + " × " + rp(r) + " × 13/24" : "") + ": interest earns interest", L2.it]
    ];
    if (o.wd && wy <= k.payYears) work.push(["Taken out in year " + wy + ", when she is 18", "Up to half the balance at the end of the year before, " + M(o.cap), -o.wd]);
    work.push(["Balance after 15 years of deposits", "Year by year in the table", o.y15]);
    if (o.wd && wy > k.payYears) work.push(["Taken out in year " + wy + ", when she is 18", "Up to half the balance at the end of the year before, " + M(o.cap), -o.wd]);
    work.push(["Interest in years 16 to 21", "No more deposits; the balance keeps earning " + rp(r), late]);
    work.push(["She gets at maturity", "21 years after the account opens, tax-free", o.bal]);
    if (save) work.push(["Tax you save each year, old regime", "Your tax with and without this deposit under 80C (now section 123)", save]);

    var hint = "";
    if (asked > k.max) hint = "<b>₹1.5 lakh a year is the most.</b> Anything above it in a tax year earns no interest and is returned, so we used ₹1.5 lakh. It is one limit for all of a girl’s deposits.";
    else if (alt) hint = "<b>Pay in by 5 April.</b> Money in by the 5th earns that month’s interest. Paying the year’s amount by 5 April instead would give her " + M(alt.bal - o.bal) + " more at maturity.";
    else if (want && o.wd < want) hint = "<b>Only half can come out.</b> At 18 she can take out up to half of the balance at the end of the year before, " + M(o.cap) + ", and only for her education and as much as the fees need.";
    else if (p.regime === "old" && (p.salary || p.other) && !room) hint = "<b>Your 80C is already full.</b> The ₹1.5 lakh limit is shared, so this deposit saves no more tax, though the interest is still tax-free.";
    else if (p.regime === "new") hint = "<b>No 80C in the new regime,</b> but the interest and the maturity amount are tax-free in both regimes. Compare the regimes with the " + link("old-vs-new", "old vs new calculator") + ".";

    var notes = [
      rr.current ? rp(r) + " is the rate for " + d.quarter + ". The government resets it every quarter and the new rate applies to the whole balance, so the final figure will differ."
        : "You typed " + rp(r) + ". The current rate is " + rp((d.rates || {}).ssy / 100) + " for " + d.quarter + ".",
      "We assume the account opens at the start of tax year " + ty(y0) + " and you pay in on time every year. Interest is rounded to the rupee each year."
    ];
    var csv = [head.slice()].concat(o.list.map(function (x) {
      var c = [x.y, ty(y0 + x.y - 1), x.age, x.inn, x.it];
      if (showWd) c.push(x.out ? -x.out : 0);
      c.push(x.bal);
      return c;
    }));
    return {
      verdict: "She gets <em>" + M(o.bal) + "</em> when the account matures",
      sub: "That is in " + ty(y0 + k.term - 1) + ", when she is " + (a + k.term) + ". You put in " + M(o.dep) + " over 15 years and " +
        M(o.int) + " is tax-free interest" + (o.wd ? ", after " + M(o.wd) + " taken out for her education" : "") + ".",
      cmp: [{ label: "You put in", value: o.dep }, { label: "Tax-free interest", value: o.int }, { label: "At maturity", value: o.bal, win: true }],
      rows: [["Each year, for 15 years", dep], o.wd ? ["Taken out at 18", -o.wd] : null,
        save ? ["Tax you save each year, old regime", save] : null, save ? ["Tax saved over 15 years at today’s income", save * 15] : null],
      table: { head: head, rows: rows, foot: foot },
      hint: hint,
      work: work,
      notes: notes,
      n: { maturity: o.bal, deposits: o.dep, interest: o.int, withdrawn: o.wd, cap: o.cap, y1: L1.it, y2: L2.it, y15: o.y15,
        save: save, ageAtMaturity: a + k.term, gain: alt ? alt.bal - o.bal : 0 },
      share: "Sukanya Samriddhi: " + M(dep) + " a year for 15 years could grow to " + M(o.bal) + ", tax-free.",
      csv: csv
    };
  };

  // ------------------------------------------------------------------ Senior Citizens' Savings Scheme
  S.scss = function (v) {
    var d = data(), k = d.scss || {}, tds = d.tds || {}, y0 = d.startYear || 2026;
    var amt = Math.max(0, v.amt || 0);
    if (!amt) return { empty: true, emptySub: "Enter the amount you will put in, from ₹1,000 up to ₹30 lakh." };
    if (amt < k.min) return { empty: true, emptySub: "The least you can put in is ₹1,000, then multiples of ₹1,000." };
    var rr = rateOf(v, "scss");
    if (rr.bad) return { empty: true, emptySub: rr.bad };
    var r = rr.r, asked = amt;
    amt = Math.floor(Math.min(amt, k.max) / k.step) * k.step;
    var p = person(v, 60), senior = p.age >= 60;
    var years = { "5": 5, "8": 8, "11": 11 }[v.ext] || 5;
    var q = R1(amt * r / 4), yr = q * 4;
    var oint = Math.max(0, v.oint || 0), same = Math.max(0, v.same || 0);
    // 80TTB (now section 153): a resident aged 60 or more takes up to ₹50,000 of deposit interest off, old regime only.
    var ttbFor = function (pp, x) { return pp.regime === "old" && pp.age >= 60 ? Math.min(d.ttb, x) : 0; };
    var yearTax = function (pp) {
      var base = tax(pp, pp.other + oint, pp.c80 + ttbFor(pp, oint));
      var withI = tax(pp, pp.other + oint + yr, pp.c80 + ttbFor(pp, oint + yr));
      return { base: base, withI: withI, t: withI - base };
    };
    var t = yearTax(p), other = yearTax(Object.assign({}, p, { regime: p.regime === "old" ? "new" : "old" }));
    var after = yr - t.t;
    // 80C (now section 123) on the deposit, once, in the tax year you put it in: old regime, within ₹1.5 lakh.
    var room = Math.max(0, d.c80 - p.c80), use80 = p.regime === "old" ? Math.min(amt, room) : 0;
    var save80 = use80 ? t.withI - tax(p, p.other + oint + yr, p.c80 + use80 + ttbFor(p, oint + yr)) : 0;
    // TDS: 10% once one post office or bank's interest to you passes ₹1 lakh in a year (₹50,000 under 60).
    var lim = senior ? tds.senior : tds.other, cut = yr + same > lim ? Math.round(yr * tds.rate) : 0;
    var rn = regimeName(p.regime);

    var list = [];
    for (var y = 1; y <= years; y++) list.push({ y: y, ty: ty(y0 + y - 1), it: yr, t: t.t, tds: cut, after: after });
    var rows = list.map(function (x) {
      return { cls: x.y > 5 ? "mu" : "", cells: [x.y + (x.y > 5 ? " (extended)" : ""), x.ty, x.it, x.t, x.tds, x.after] };
    });
    var cut15 = Math.round(amt * 0.015), cut1 = Math.round(amt * 0.01);
    var cl = function (when, lose, get) { return "<li><b>" + when + ":</b> " + lose + ". You get back " + get + ".</li>"; };
    var close = '<ul class="bullets">' +
      cl("Before one year", "all the interest is taken back", "your " + M(amt) + " less the interest already paid") +
      cl("After one year, before two", "1.5% of the deposit, " + M(cut15), M(amt - cut15)) +
      cl("After two years, before five", "1% of the deposit, " + M(cut1), M(amt - cut1)) +
      cl("Extended, within a year of extending", "1% of the deposit, " + M(cut1), M(amt - cut1)) +
      cl("Extended, after a year", "nothing", M(amt)) + "</ul>";

    var hint = "";
    if (asked > k.max) hint = "<b>₹30 lakh is the most</b> across all your SCSS accounts, so we used ₹30 lakh. A husband and wife can each put in ₹30 lakh in their own accounts.";
    else if (p.ageGiven && !senior) hint = "<b>Under 60?</b> You can open one only if you retired at 55 or later, on superannuation or VRS, within three months of getting your retirement benefits and up to their amount; or at 50 or later from the defence services (not civilian staff); or as the spouse of a government employee who died in service at 50 or older. TDS starts at ₹50,000 of interest, and 80TTB is for 60 and over only.";
    else if (cut && t.withI === 0) hint = "<b>Stop the TDS.</b> Your tax for the year is nil, but " + M(cut) + " would be deducted because the interest passes " + M(lim) + ". Give the post office or bank Form 121 (the old 15H) at the start of each tax year.";
    else if (other.withI < t.withI) hint = "<b>The " + regimeName(p.regime === "old" ? "new" : "old") + " costs less here.</b> Your total tax for a year with this interest would be " + M(other.withI) + ", against " + M(t.withI) + " in the " + rn + ".";
    else if (cut) hint = "<b>TDS is not extra tax.</b> The " + M(cut) + " deducted each year is counted against your tax when you file; any excess comes back as a refund.";

    var work = [
      ["Deposit", asked > k.max ? "Capped at ₹30 lakh, the limit across all your accounts" : amt !== asked ? "Rounded down to a multiple of ₹1,000" : "", amt],
      ["Interest a quarter", M(amt) + " × " + rp(r) + " ÷ 4, fixed for the five years", q],
      ["Interest a year", "Paid on the first working day of April, July, October and January", yr],
      ["Tax on your other income", (p.salary ? "Pension or salary " + M(p.salary) : "No pension entered") + (oint || p.other ? " and other income " + M(oint + p.other) : "") + ", " + rn, t.base],
      ["Tax with the SCSS interest added", p.regime === "old" && senior ? "80TTB takes up to ₹50,000 of deposit interest off" : "", t.withI],
      ["Tax on the SCSS interest", "The difference, every year", t.t],
      ["What you keep", M(yr) + " − " + M(t.t) + ", or " + M(after / 4) + " a quarter", after],
      ["TDS check", "Interest from one post office or bank over " + M(lim) + " in a year has 10% TDS" + (same ? ", counting your other " + M(same) + " there" : ""), cut]
    ];
    if (save80) work.push(["80C on the deposit, once", "In the tax year you put it in: " + M(use80) + " counts, within ₹1.5 lakh", save80]);

    return {
      verdict: t.t ? "You keep <em>" + M(after / 4) + "</em> a quarter after tax" : "You get <em>" + M(q) + "</em> a quarter, with no tax on it",
      sub: "SCSS pays " + M(q) + " a quarter, " + M(yr) + " a year, at " + rp(r) + " on " + T.lakh(amt) + ". " +
        (t.t ? "Tax on it is " + M(t.t) + " a year in the " + rn + "." : "Your income stays within what is tax-free in the " + rn + ".") +
        (p.ageGiven ? "" : " We assumed you are 60."),
      cmp: [{ label: "Each quarter, before tax", value: q, rows: [["A year", yr]] },
        { label: "Each quarter, after tax", value: Math.round(after / 4), win: true, rows: [["A year", after]] }],
      rows: [["Interest a year", yr], ["Tax on it a year, " + rn, t.t], cut ? ["TDS a year, 10% (not extra tax)", cut] : null,
        save80 ? ["Tax saved by 80C in the year you put it in", save80] : null,
        ["Interest over " + years + " years", yr * years], ["Your deposit back at the end", amt]],
      table: { head: ["Year", "Tax year", "Interest", "Tax on it", "TDS", "After tax"], rows: rows,
        foot: ["Total", "", yr * years, t.t * years, cut * years, after * years] },
      html: "<h3 class=\"ssav-h\">If you close it early</h3>" + close,
      hint: hint,
      work: work,
      notes: [
        rr.current ? rp(r) + " is the rate for accounts opened " + d.quarter + ". It stays fixed for the five years; an extension earns the rate on the day the account matures, which we take to be the same."
          : "You typed " + rp(r) + ", the rate fixed when you opened the account. New accounts get " + rp((d.rates || {}).scss / 100) + " (" + d.quarter + ").",
        "We count four full quarters in every year and the same income each year, at 2026-27 tax rules. The first payment covers only the days from your deposit to the end of that quarter."
      ],
      n: { q: q, year: yr, tax: t.t, after: after, afterQ: Math.round(after / 4), tds: cut, save80: save80, total: yr * years,
        years: years, amt: amt, cut15: cut15, cut1: cut1, base: t.base, withI: t.withI, otherWithI: other.withI },
      share: "SCSS: " + M(q) + " a quarter on " + T.lakh(amt) + " at " + rp(r) + ", " + M(after / 4) + " after tax.",
      csv: [["Year", "Tax year", "Interest", "Tax on it", "TDS", "After tax"]].concat(list.map(function (x) {
        return [x.y, x.ty, x.it, x.t, x.tds, x.after];
      }))
    };
  };

  // ------------------------------------------------------------------ National Savings Certificate
  S.nsc = function (v) {
    var d = data(), k = d.nsc || {}, now = d.startYear || 2026;
    var amt = Math.max(0, v.amt || 0);
    if (!amt) return { empty: true, emptySub: "Enter the amount you will invest, from ₹1,000." };
    if (amt < k.min) return { empty: true, emptySub: "The least you can invest is ₹1,000, then any amount in multiples of ₹100." };
    var rr = rateOf(v, "nsc");
    if (rr.bad) return { empty: true, emptySub: rr.bad };
    var r = rr.r, y0 = parseInt(v.yr, 10) || now;
    var p = person(v), old = p.regime === "old", room = Math.max(0, d.c80 - p.c80);
    var base = tax(p, p.other, p.c80);
    var buy80 = old ? Math.min(amt, room) : 0, save0 = buy80 ? base - tax(p, p.other, p.c80 + buy80) : 0;
    // Interest is added at the end of each certificate year, so year n's interest belongs to the tax year after
    // the one you bought in, plus n − 1. For years 1 to 4 it is "deemed reinvested": a fresh 80C investment too.
    var val = amt, list = [];
    for (var y = 1; y <= 5; y++) {
      var it = val * r, iR = R1(it), re = y < 5 ? iR : 0, use = old ? Math.min(re, room) : 0;
      list.push({ y: y, year: y0 + y, start: val, it: iR, re: re, use: use, t: tax(p, p.other + iR, p.c80 + use) - base, end: val + it });
      val += it;
    }
    var mat = Math.round(amt * Math.pow(1 + r, 5)), int = mat - amt;
    var totTax = sum(list, function (x) { return x.t; }), tot80 = sum(list, function (x) { return x.use; });
    var reTot = sum(list, function (x) { return x.re; });
    var mine = list.filter(function (x) { return x.year === now; })[0];
    var rn = regimeName(p.regime);

    var rows = [{ cls: y0 === now ? "hi" : "", cells: [ty(y0), "You buy it", "", old ? buy80 : "No", save0 ? -save0 : 0, amt] }]
      .concat(list.map(function (x) {
        return { cls: x.year === now ? "hi" : "", cells: [ty(x.year), "Year " + x.y + (x.y === 5 ? ", matures" : ""), x.it,
          x.y === 5 ? "No" : old ? x.use : "No", x.t, Math.round(x.end)] };
      }));
    var hint = "";
    if (mine) hint = "<b>For tax year " + ty(now) + ", declare " + M(mine.it) + "</b> of NSC interest under income from other sources, even though nothing is paid out" +
      (mine.y < 5 && old ? ". In the old regime the same amount also counts for 80C." : ".");
    else if (y0 === now) hint = "<b>Nothing to declare for " + ty(now) + ".</b> The first year’s interest, " + M(list[0].it) + ", is added in " + ty(now + 1) +
      (old ? "; in " + ty(now) + " you claim 80C on the " + M(buy80) + " you invest." : ".");
    else hint = "<b>This certificate matured in " + ty(y0 + 5) + ".</b> The last year’s interest went in that year’s return.";
    if (old && !room) hint += " Your 80C is already full, so neither the purchase nor the reinvested interest saves tax.";

    var work = [
      ["You invest", "", amt],
      ["Year 1 interest", M(amt) + " × " + rp(r), list[0].it],
      ["Year 2 interest", "(" + M(amt) + " + " + M(list[0].it) + ") × " + rp(r) + ": the interest earns interest", list[1].it],
      ["Years 3 to 5", "The same, each on the value at the start of the year", list[2].it + list[3].it + list[4].it],
      ["Maturity value", M(amt) + " × (1 + " + rp(r) + ")⁵", mat],
      old ? ["80C on the reinvested interest", "Years 1 to 4, within ₹1.5 lakh with your other 80C", tot80] : ["No 80C in the new regime", "Neither the purchase nor the interest counts", ""],
      ["Tax on the interest, five years", "Each year’s interest added to your income that year, " + rn, totTax]
    ];
    if (save0) work.push(["Tax saved on what you invest", "80C in " + ty(y0), -save0]);

    return {
      verdict: "Your " + T.lakh(amt) + " grows to <em>" + M(mat) + "</em> in five years",
      sub: M(int) + " of interest, which you declare a year at a time" + (old ? ". In the old regime the first four years’ interest, " + M(reTot) + ", also counts as a fresh 80C investment." : ". In the new regime all of it is taxed and nothing counts for 80C."),
      cmp: [{ label: "You invest", value: amt }, { label: "At maturity, " + ty(y0 + 5), value: mat, win: true }],
      rows: [["Interest over five years", int], ["Tax on the interest, all five years", totTax],
        save0 ? ["Tax saved by 80C on what you invest", save0] : null,
        ["Gain after tax", int - totTax + save0]],
      table: { cls: "ssav-nw", head: ["Tax year", "What happens", "Interest", "80C", "Tax on it", "Value"], rows: rows,
        foot: ["Total", "", int, old ? buy80 + tot80 : "", totTax - save0, mat] },
      hint: hint,
      work: work,
      notes: [
        rr.current ? rp(r) + " is the rate for certificates bought " + d.quarter + ", fixed for the five years." : "You typed " + rp(r) + ". Certificates bought " + d.quarter + " get " + rp((d.rates || {}).nsc / 100) + ".",
        "Tax is worked out at 2026-27 rules on the income you entered, the same every year. Yearly figures are rounded to the rupee."
      ],
      n: { mat: mat, int: int, y1: list[0].it, y2: list[1].it, y3: list[2].it, y4: list[3].it, y5: list[4].it, tax: totTax,
        save0: save0, c80int: tot80, reinvested: reTot, thisYear: mine ? mine.it : 0 },
      share: "NSC: " + M(amt) + " at " + rp(r) + " grows to " + M(mat) + " in five years.",
      csv: [["Tax year", "What happens", "Interest to declare", "Counts for 80C", "Tax on it", "Value"],
        [ty(y0), "You buy it", "", buy80, -save0, amt]].concat(list.map(function (x) {
        return [ty(x.year), "Year " + x.y, x.it, x.y === 5 ? 0 : x.use, x.t, Math.round(x.end)];
      }))
    };
  };

  // ------------------------------------------------------------------ Kisan Vikas Patra
  S.kvp = function (v) {
    var d = data(), k = d.kvp || {};
    var amt = Math.max(0, v.amt || 0);
    if (!amt) return { empty: true, emptySub: "Enter the amount you will invest, from ₹1,000." };
    if (amt < k.min) return { empty: true, emptySub: "The least you can invest is ₹1,000, then any amount in multiples of ₹100." };
    var rr = rateOf(v, "kvp");
    if (rr.bad) return { empty: true, emptySub: rr.bad };
    var r = rr.r, official = rr.current;
    // The government fixes the months to double for each rate; for any other rate we work it out.
    var months = official ? d.kvpMonths : Math.round(12 * Math.log(2) / Math.log(1 + r));
    var full = Math.floor(months / 12), rest = months % 12, n = rest ? full + 1 : full;
    // Interest compounds yearly; the last part takes the value to exactly double.
    var val = amt, list = [];
    for (var y = 1; y <= n; y++) {
      var last = y === n, it = last ? 2 * amt - val : val * r;
      list.push({ y: y, start: val, it: it, end: val + it, months: last && rest ? rest : 12 });
      val += it;
    }
    var p = person(v), base = tax(p, p.other, p.ded), basis = v.basis === "end" ? "end" : "yr";
    list.forEach(function (x) { x.t = tax(p, p.other + x.it, p.ded) - base; });
    var tYearly = sum(list, function (x) { return x.t; }), tEnd = tax(p, p.other + amt, p.ded) - base;
    var mine = basis === "end" ? tEnd : tYearly, rn = regimeName(p.regime);
    var lastR = list[list.length - 1];

    var rows = list.map(function (x) {
      return [x.y + (x.months < 12 ? " (" + x.months + " months)" : ""), Math.round(x.start), Math.round(x.it), Math.round(x.end), basis === "yr" ? x.t : x.y === n ? tEnd : 0];
    });
    var cheaper = tYearly < tEnd ? "yr" : tEnd < tYearly ? "end" : "";
    var hint;
    if (!tYearly && !tEnd) hint = "<b>No tax either way</b> at your income in the " + rn + ". Still show the interest in your return.";
    else if (cheaper && cheaper !== basis) hint = "<b>" + (cheaper === "yr" ? "Declaring it each year" : "Declaring it all at maturity") + " costs " + M(Math.abs(tEnd - tYearly)) +
      " less</b> at your income. Pick one way for this certificate and keep to it every year until it matures.";
    else if (cheaper) hint = "<b>Your choice costs " + M(Math.abs(tEnd - tYearly)) + " less</b> than the other way at your income. Keep to it every year until the certificate matures.";
    else hint = "<b>Both ways cost the same</b> at your income. Pick one and keep to it until the certificate matures.";

    var mid = list.slice(1, n - 1);
    var work = [
      ["You invest", "No deduction: KVP doesn’t count for 80C", amt],
      ["Rate and term", rp(r) + " a year, compounded yearly; it doubles in " + months + " months" + (official ? "" : ", worked out from the rate"), ""],
      ["Year 1 interest", M(amt) + " × " + rp(r), Math.round(list[0].it)],
      ["Years 2 to " + (n - 1), "Each year’s interest is on the value at the start of the year", Math.round(sum(mid, function (x) { return x.it; }))],
      ["Last " + (lastR.months < 12 ? lastR.months + " months" : "year"), "What takes it to exactly double", Math.round(lastR.it)],
      ["Interest in all", "Taxable as income from other sources", amt],
      ["Tax if you declare it each year", "Each year’s interest added to that year’s income, " + rn, tYearly],
      ["Tax if you declare it all at maturity", M(amt) + " added to your income in one year", tEnd]
    ];
    return {
      verdict: "Your " + T.lakh(amt) + " doubles to <em>" + M(2 * amt) + "</em> in " + yearsMonths(months),
      sub: M(amt) + " of interest, all taxable: " + M(tYearly) + " of tax if you declare it each year, or " + M(tEnd) +
        " if you declare it all when it matures (" + rn + ", at your income today).",
      cmp: [{ label: "Tax if declared each year", value: tYearly, win: basis === "yr", rows: [["Your choice", basis === "yr" ? "Yes" : "No"]] },
        { label: "Tax if declared at maturity", value: tEnd, win: basis === "end", rows: [["Your choice", basis === "end" ? "Yes" : "No"]] }],
      rows: [["You invest", amt], ["At maturity", 2 * amt], ["Months to double", months + (official ? "" : ", worked out")], ["Tax the way you chose", mine]],
      table: { head: ["Year", "Value at start", "Interest", "Value at end", basis === "yr" ? "Tax that year" : "Tax"], rows: rows,
        foot: ["Total", "", amt, 2 * amt, mine] },
      hint: hint,
      work: work,
      notes: [
        official ? rp(r) + " and " + months + " months are for certificates bought " + d.quarter + "; both stay fixed until it matures."
          : "You typed " + rp(r) + ", so the months to double are worked out (" + months + "). The months printed on your certificate are what count. Certificates bought " + d.quarter + " get " + rp((d.rates || {}).kvp / 100) + " and double in " + d.kvpMonths + " months.",
        "We spread the interest year by year at the rate, compounding yearly, and count each certificate year in the tax year it ends in. Tax is at 2026-27 rules on the income you entered, the same every year."
      ],
      n: { mat: 2 * amt, months: months, int: amt, y1: Math.round(list[0].it), last: Math.round(lastR.it), taxYearly: tYearly, taxEnd: tEnd, years: n },
      share: "KVP: " + M(amt) + " doubles to " + M(2 * amt) + " in " + months + " months at " + rp(r) + ".",
      csv: [["Year", "Months", "Value at start", "Interest", "Value at end", "Tax if declared that year"]].concat(list.map(function (x) {
        return [x.y, x.months, Math.round(x.start), Math.round(x.it), Math.round(x.end), x.t];
      }))
    };
  };

  // ------------------------------------------------------------------ Five-year tax-saver FD
  S.fd = function (v) {
    var d = data(), k = d.fd || {}, tds = d.tds || {}, rates = d.rates || {};
    var amt = Math.max(0, v.amt || 0);
    if (!amt) return { empty: true, emptySub: "Enter the amount you will deposit, up to ₹1.5 lakh." };
    var pay = { cum: 1, q: 1, po: 1 }[v.pay] ? v.pay : "cum";
    var rr = rateOf(v, pay === "po" ? "td5" : null, "Enter your bank’s rate for a five-year tax-saver deposit.");
    if (rr.bad) return { empty: true, emptySub: rr.bad };
    var r = rr.r, asked = amt;
    amt = Math.min(amt, k.max);
    var p = person(v), senior = p.age >= 60;
    var oint = Math.max(0, v.oint || 0), same = Math.max(0, v.same || 0);
    var ttb = function (x) { return p.regime === "old" && senior ? Math.min(d.ttb, x) : 0; };
    var base = tax(p, p.other + oint, p.c80 + ttb(oint));
    var yf = Math.pow(1 + r / 4, 4), lim = senior ? tds.senior : tds.other;
    // cum: interest added every quarter (most banks); q: paid out every quarter; po: post office five-year time
    // deposit, compounded quarterly and paid out yearly.
    var val = amt, list = [];
    for (var y = 1; y <= 5; y++) {
      var it = pay === "q" ? amt * r : pay === "po" ? amt * (yf - 1) : val * (yf - 1);
      var t = tax(p, p.other + oint + it, p.c80 + ttb(oint + it)) - base;
      if (pay === "cum") val += it;
      list.push({ y: y, it: it, t: t, tds: it + same > lim ? Math.round(it * tds.rate) : 0, end: val });
    }
    var totInt = sum(list, function (x) { return x.it; }), totTax = sum(list, function (x) { return x.t; });
    var mat = pay === "cum" ? val : amt, keep = amt + totInt - totTax;
    var flows = [-amt].concat(list.map(function (x) { return (pay === "cum" ? 0 : x.it) - x.t; }));
    flows[5] += mat;
    var net = irr(flows);
    // 80C (now section 123): once, in the tax year you deposit; old regime, within ₹1.5 lakh with your other 80C.
    var room = Math.max(0, d.c80 - p.c80), use80 = p.regime === "old" ? Math.min(amt, room) : 0;
    var it1 = list[0].it, save80 = use80 ? tax(p, p.other + oint + it1, p.c80 + ttb(oint + it1)) - tax(p, p.other + oint + it1, p.c80 + use80 + ttb(oint + it1)) : 0;
    // The same money in PPF (tax-free) and in an ELSS fund at the return you expect (gains over ₹1.25 lakh at 12.5%).
    var ppf = (rates.ppf || 7.1) / 100, ppfV = amt * Math.pow(1 + ppf, 5);
    var g = v._given || {}, e = (g.elss && v.elss > 0 ? Math.min(v.elss, 40) : d.elssDefault || 10) / 100;
    var ev = amt * Math.pow(1 + e, 5), gain = ev - amt;
    var eTax = tax(p, p.other + oint, p.c80 + ttb(oint), { ltcg112a: gain }) - base, eKeep = ev - eTax;
    var eNet = Math.pow(eKeep / amt, 1 / 5) - 1;
    var best = Math.max(keep, ppfV, eKeep), rn = regimeName(p.regime);
    var payName = { cum: "interest added every quarter", q: "interest paid out every quarter", po: "post office deposit, interest paid yearly" }[pay];

    var hint = "";
    if (asked > k.max) hint = "<b>₹1.5 lakh a year is the most</b> a tax-saver deposit takes, so we used ₹1.5 lakh. Anything more would be an ordinary FD with no 80C.";
    else if (p.regime === "new") hint = "<b>No 80C in the new regime.</b> A tax-saver FD is then only a five-year FD you can’t break early. An ordinary FD pays similar interest and lets you take the money out if you need it.";
    else if (!room) hint = "<b>Your 80C is already full.</b> The ₹1.5 lakh limit is shared, so this deposit saves no tax. An ordinary FD would leave the money free.";
    else if (list.some(function (x) { return x.tds; })) hint = "<b>TDS is not extra tax.</b> The bank deducts 10% once your interest there passes " + M(lim) + " in a year; it counts against your tax when you file." + (senior ? " If your tax is nil, give the bank Form 121 (the old 15H)." : "");
    else if (save80) hint = "<b>The 80C saving comes once.</b> " + M(save80) + " off your tax in the year you deposit; after that the interest is taxed every year until it matures.";

    var rows = list.map(function (x) { return [String(x.y), Math.round(x.it), x.t, x.tds, pay === "cum" ? Math.round(x.end) : Math.round(x.it - x.t)]; });
    var work = [
      ["Deposit", asked > k.max ? "Capped at ₹1.5 lakh, the most a tax-saver deposit takes in a year" : "Locked in for five years", amt],
      ["Growth a year", pay === "q" ? rp(r) + " paid out in four parts" : "(1 + " + rp(r) + " ÷ 4)⁴ − 1 = " + rp(yf - 1) + ", as interest is compounded quarterly", ""],
      ["Interest over five years", pay === "cum" ? M(amt) + " × (1 + " + rp(r) + " ÷ 4)²⁰ − " + M(amt) : "Five years of " + M(list[0].it), totInt],
      ["Tax on the interest", "Each year’s interest added to your income that year, " + rn, totTax],
      ["What you keep after tax", M(amt) + " + " + M(totInt) + " − " + M(totTax), keep],
      ["Return a year after tax", "The yearly rate that turns your deposit into what you keep, with tax paid each year", rp(net)],
      ["PPF instead", M(amt) + " × (1 + " + rp(ppf) + ")⁵, tax-free", ppfV],
      ["ELSS instead, at " + rp(e) + " a year", "Gain " + M(gain) + "; long-term gains over ₹1.25 lakh in a year are taxed at 12.5%", eKeep]
    ];
    if (save80) work.push(["80C on the deposit, once", "Old regime: " + M(use80) + " counts in the year you deposit", save80]);
    return {
      verdict: "Your " + T.lakh(amt) + " becomes <em>" + M(keep) + "</em> after tax",
      sub: "That is " + rp(net) + " a year after tax, from " + rp(r) + " before (" + payName + "). " + M(totTax) + " of tax goes on the interest over five years. " +
        "PPF pays " + rp(ppf) + " tax-free.",
      cmp: [
        { label: "Tax-saver FD, after tax", value: keep, win: keep === best, rows: [["A year, after tax", rp(net)], ["Locked in", "5 years"]] },
        { label: "PPF at " + rp(ppf) + ", tax-free", value: ppfV, win: ppfV === best, rows: [["A year", rp(ppf)], ["Locked in", "15 years"]] },
        { label: "ELSS at " + rp(e) + ", after tax", value: eKeep, win: eKeep === best, rows: [["A year, after tax", rp(eNet)], ["Locked in", "3 years"]] }
      ],
      rows: [save80 ? ["Tax saved by 80C in the year you deposit", save80] : null, ["Interest over five years", totInt],
        ["Tax on the interest", totTax], pay === "cum" ? ["Maturity value before tax", mat] : ["Paid out over five years", totInt]],
      table: { head: ["Year", "Interest", "Tax on it", "TDS", pay === "cum" ? "Value at year end" : "Paid to you after tax"], rows: rows,
        foot: ["Total", Math.round(totInt), totTax, sum(list, function (x) { return x.tds; }), pay === "cum" ? Math.round(mat) : Math.round(totInt - totTax)] },
      hint: hint,
      work: work,
      notes: [
        pay === "po" ? (rr.current ? rp(r) + " is the post office five-year time deposit rate for " + d.quarter + "." : "Post office five-year deposits opened " + d.quarter + " pay " + rp(rates.td5 / 100) + ".")
          : "Use your bank’s rate for a five-year tax-saver deposit; rates differ from bank to bank. Most add interest every quarter.",
        "PPF uses " + rp(ppf) + ", its rate for " + d.quarter + ", which can change every quarter. The ELSS figure assumes a steady " + rp(e) + " a year, which no fund promises: its value can fall.",
        "Tax is at 2026-27 rules on the income you entered, the same every year, with interest taxed as it builds up."
      ],
      n: { mat: Math.round(mat), int: Math.round(totInt), tax: totTax, keep: Math.round(keep), net: Math.round(net * 10000) / 10000,
        save80: save80, ppf: Math.round(ppfV), elss: Math.round(eKeep), y1: Math.round(list[0].it), tds: sum(list, function (x) { return x.tds; }) },
      share: "Tax-saver FD: " + M(amt) + " at " + rp(r) + " becomes " + M(keep) + " after tax, " + rp(net) + " a year.",
      csv: [["Year", "Interest", "Tax on it", "TDS", pay === "cum" ? "Value at year end" : "Paid to you after tax"]].concat(rows)
    };
  };

  // For tests (tests/schemes_save.json): run calculator `name` with plain values, as if typed into its form.
  // Returns true when every figure in `want` matches (numbers within tol, default ₹1; "~text" found in the text),
  // or a message saying what doesn't.
  S.check = function (name, vals, want, tol) {
    var v = { _given: {} };
    Object.keys(vals).forEach(function (k) { v[k] = vals[k]; v._given[k] = vals[k] !== "" && vals[k] != null; });
    var r = S[name](v), bad = [];
    Object.keys(want).forEach(function (path) {
      var got = path.split(".").reduce(function (o, k) { return o == null ? o : o[k]; }, r), w = want[path], ok;
      if (typeof w === "number") ok = typeof got === "number" && Math.abs(got - w) <= (tol == null ? 1 : tol);
      else if (typeof w === "string" && w[0] === "~") ok = got != null && T.strip(typeof got === "string" ? got : JSON.stringify(got)).indexOf(w.slice(1)) >= 0;
      else ok = JSON.stringify(got) === JSON.stringify(w);
      if (!ok) bad.push(path + ": wanted " + JSON.stringify(w) + ", got " + JSON.stringify(typeof got === "string" ? T.strip(got) : got));
    });
    return bad.length ? name + ": " + bad.join("; ") : true;
  };

  var BY = { "sukanya-samriddhi-calculator": S.ssy, "scss-calculator": S.scss, "nsc-calculator": S.nsc, "kvp-calculator": S.kvp,
    "tax-saver-fd-calculator": S.fd };
  Object.keys(BY).forEach(function (slug) { TB.calc[slug] = BY[slug]; });
  var form = document.getElementById("tf"), slug = form && form.getAttribute("data-tool");
  if (BY[slug]) TB.tool({ calc: BY[slug] });
})();

/* Emergency fund calculator: months of cover and the target, from your monthly essentials, the people who depend
   on you and how secure your income is; what you still need to save; and what the interest or gains on it cost
   in tax in a savings account, a sweep-in FD or a liquid fund. The months are a rule of thumb, set out on the page. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.goal;
  var money = T.money, big = G.big;

  // Starting months of cover by how secure the income is.
  var JOB = {
    gov: { m: 3, name: "very secure" },
    sal: { m: 6, name: "steady" },
    less: { m: 9, name: "less certain" },
    irr: { m: 12, name: "irregular" }
  };
  var ITEMS = [["rent", "Rent or home loan EMI"], ["emi", "Other EMIs"], ["food", "Food and groceries"],
    ["util", "Electricity, water, gas, phone and internet"], ["ins", "Insurance premiums"],
    ["fees", "School and tuition fees"], ["other", "Transport, medicines and other must-pay costs"]];

  // Tax on interest or a gain of `x` rupees added to a year's taxable income of `base`, with TB.tax.
  // `cap` is the part that 80TTA or 80TTB takes off in the old regime.
  function taxOn(x, base, regime, senior, cap) {
    if (!x) return 0;
    var add = Math.max(0, x - (regime === "old" ? cap : 0));
    var o = { regime: regime, age: senior ? 60 : 30, other: base }, a = TB.tax.compute(o).total;
    o.other = base + add;
    return Math.max(0, TB.tax.compute(o).total - a);
  }

  function calc(v) {
    var ess = 0, parts = [];
    ITEMS.forEach(function (it) { var a = G.amt(v, it[0]); ess += a; if (a) parts.push([it[1], a]); });
    if (!ess) return { empty: true, emptySub: "Enter your monthly essentials, starting with rent or EMI and food. Count only what you must pay even if your income stops." };
    var job = JOB[v.job] || JOB.sal;
    var dep = Math.max(0, Math.min(20, Math.floor(+v.dep || 0))), depAdd = Math.min(dep, 3);
    var two = v.earners === "2";
    var months = Math.max(3, job.m + depAdd - (two ? 1 : 0));
    var target = months * ess, have = G.amt(v, "have"), gap = Math.max(0, target - have);
    var covered = have / ess;
    function cm(c) { return c > 0 && c < 0.1 ? "under 0.1" : String(Math.round(c * 10) / 10); }   // never "0 months" for money that is set aside
    var b = Math.max(1, Math.round(G.pick(v, "build", 12))), save = gap / b;

    // Where to keep it: the rates are assumptions the person can change.
    var rs = G.pct(v, "rsav", 0.03), rf = G.pct(v, "rfd", 0.06), rl = G.pct(v, "rliq", 0.055);
    var regime = v.regime === "old" ? "old" : "new", senior = !!v.senior;
    var given = !!(v._given && v._given.income), base = G.amt(v, "income");
    var places = [
      { name: "Savings account", r: rs, cap: senior ? TB.tax.L.ttb : TB.tax.L.tta, access: "Instant, any time", note: "80TTA or 80TTB" },
      { name: "Sweep-in FD", r: rf, cap: senior ? TB.tax.L.ttb : 0, access: "Same day, in lots", note: "" },
      { name: "Liquid fund", r: rl, cap: 0, access: "Usually the next working day", note: "" }
    ];
    places.forEach(function (p) {
      p.int = target * p.r;
      p.tax = given ? taxOn(p.int, base, regime, senior, p.cap) : null;
      p.net = given ? p.int - p.tax : null;
    });
    var tbl = {
      head: given ? ["Where", "Rate", "Interest or gain a year", "Tax", "After tax", "Reaching it"] : ["Where", "Rate", "Interest or gain a year", "Reaching it"],
      rows: places.map(function (p) {
        var r = [p.name, G.p(p.r), p.int];
        if (given) r.push(p.tax, p.net);
        r.push(p.access);
        return r;
      })
    };
    var first = Math.min(target, ess), rest = Math.max(0, target - first);

    var verdict, sub;
    if (gap > 0) {
      verdict = "Keep <em>" + big(target) + "</em> aside: " + months + " months of essentials";
      sub = (have ? "You have " + money(have) + ", enough for " + (cm(covered)) + " months. " : "") + "To build the other " + big(gap) + ", save <b>" + money(save) + " a month</b> for " + b + " months.";
    } else {
      verdict = "Your fund is complete: <em>" + (cm(covered)) + " months</em> of cover";
      sub = "You have " + money(have) + " against a target of " + big(target) + " (" + months + " months of essentials).";
    }

    var why = job.name + " income: " + job.m + " months";
    var work = [["Monthly essentials", parts.map(function (p) { return p[0].split(",")[0].toLowerCase(); }).join(" + "), ess],
      ["Months of cover", why + (depAdd ? ", plus " + depAdd + " for " + dep + (dep === 1 ? " dependant" : " dependants") + (dep > 3 ? " (capped at 3)" : "") : "") +
        (two ? ", less 1 for a second earner" : "") + (job.m + depAdd - (two ? 1 : 0) < 3 ? ", raised to the floor of 3" : ""), months + " months"],
      ["Target", money(ess) + " × " + months, target]];
    if (have) work.push(["Already set aside", "Covers " + (cm(covered)) + " months", have]);
    work.push([gap > 0 ? "Still to build" : "Ahead of target by", have ? "Target − what you have" : "", gap > 0 ? gap : have - target]);
    if (gap > 0) work.push(["Monthly saving", "Still to build ÷ " + b + " months, ignoring interest", save]);
    work.push(["In the savings account", "One month’s essentials stay in the account you use daily", first]);
    if (rest) work.push(["In a sweep-in FD or liquid fund", "The rest of the target", rest]);

    var hint = target > 5e5 ?
      "<b>Deposit insurance covers ₹5 lakh a bank.</b> If you keep more than that in one bank, the part above ₹5 lakh, principal and interest together, is not insured; spreading it across banks or putting part in a liquid fund keeps it covered or diversified." :
      "<b>Keep it separate.</b> An emergency fund works only if it is not mixed with money meant for something else. A separate account, or a sweep-in FD linked to one, makes it harder to spend by accident.";

    var tx = [
      "<b>Savings account interest</b> is added to your income and taxed at your slab rate. In the old regime, up to " + money(TB.tax.L.tta) + " of it is deducted under 80TTA (153 in the new Act); at 60 or more, 80TTB lets you deduct up to " + money(TB.tax.L.ttb) + " of savings and deposit interest together. The new regime allows neither.",
      "<b>FD interest</b> is taxed at your slab rate every year, even if the FD pays out only at maturity. A bank deducts 10% TDS once your interest from it passes ₹50,000 in a year (₹1 lakh for a senior citizen). TDS is not the tax: it is credited against what you owe.",
      "<b>A liquid fund’s gain</b> is taxed at your slab rate when you sell the units, as the fund holds debt and money market instruments (units bought from 1 April 2023). Nothing is deducted at source for a resident. The table shows each year’s gain as if sold that year."
    ];
    var html = '<div class="goal-tax"><h3>How the interest or gain is taxed</h3><ul class="bullets">' + tx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    var notes = [
      "The number of months is a rule of thumb, not a rule: " + job.m + " months for " + job.name + " income, one more for each person who depends on you (up to 3), one less if two people earn. Change what you spend before you change the months.",
      "Rates are our assumptions (savings " + G.p(rs) + ", sweep-in FD " + G.p(rf) + ", liquid fund " + G.p(rl) + "); use your own bank’s and fund’s current figures.",
      given ? "Tax is the extra tax on this income on top of a taxable income of " + money(base) + ", under the " + (regime === "old" ? "old" : "new") + " regime for tax year 2026-27, with no other interest. It includes the 4% cess." : "Enter your taxable income in the optional box to see the tax on the interest."
    ];
    return {
      verdict: verdict, sub: sub,
      cmp: [{ label: "Target", value: big(target) }, { label: "You have", value: big(have), win: gap <= 0 },
        { label: gap > 0 ? "Still to build" : "Ahead by", value: big(gap > 0 ? gap : have - target) }],
      rows: [["Monthly essentials", ess], ["Months of cover", months + " months"], gap > 0 ? ["Monthly saving to build it", save] : null],
      table: tbl, html: html, hint: hint, work: work, notes: notes,
      n: { ess: Math.round(ess), months: months, target: Math.round(target), gap: Math.round(gap), save: Math.round(save),
        covered: Math.round(covered * 100) / 100, first: Math.round(first), rest: Math.round(rest),
        savInt: Math.round(places[0].int), fdInt: Math.round(places[1].int), liqInt: Math.round(places[2].int),
        savTax: places[0].tax == null ? -1 : Math.round(places[0].tax), fdTax: places[1].tax == null ? -1 : Math.round(places[1].tax),
        liqTax: places[2].tax == null ? -1 : Math.round(places[2].tax) },
      share: "My emergency fund target is " + big(target) + ", " + months + " months of essentials.",
      csv: [["Step", "How", "Amount"]].concat(work.map(function (w) { return [T.strip(w[0]), T.strip(w[1]), typeof w[2] === "number" ? Math.round(w[2]) : w[2]]; }))
    };
  }

  G.reg("emergency-fund-calculator", calc, {});
})();

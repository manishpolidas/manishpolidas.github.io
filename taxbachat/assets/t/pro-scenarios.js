/* Compare your tax plan scenarios: the engine. TB.pro.scenarios(input) works out "Today" and up to three scenarios, each Today with a few
   levers changed, side by side: pay, tax in both regimes, take-home, money locked in, the next three years, and what drives each difference.
   Every tax figure comes from TB.tax.compute. Pure: no page, no storage. pro-scenarios-page.js reads the form and draws the result.
   Money is rupees a year. Pay parts come from TB.pro.fill, the way every planning step does it. */
(function () {
  var TB = window.TB, pro = (TB.pro = TB.pro || {}), L = TB.tax.L, S = TB.struct || {}, R = Math.round;
  var START = TB.tax.YEAR, FYEND = (parseInt(START, 10) + 1) + "-03-31";
  var blank = function (x) { return x === "" || x == null || !isFinite(+x); };
  var num = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var M = function (x) { return TB.inr ? TB.inr(R(x), true) : "₹" + R(x); };
  var Y3 = function (i) { var a = parseInt(START, 10) + i; return a + "-" + String(a + 1).slice(2); };
  var SPOUSE_AGE = 35, MEALS = 22;   // meal card: 22 working days a month, as the restructure step assumes

  // Numbers a scenario can change; blank means "as Today". Parts of the package that scale with CTC are marked.
  var NUMS = ["ctc", "inc", "bonusX", "enps", "food", "lta", "car", "rent", "homeInt", "homePrin", "c80", "d80self", "nps1b", "swM", "ctc2", "spouseIncome"];
  var TEXTS = ["regime", "city"];
  var GROUPS = [
    { k: "pay", label: "Pay: package, bonus or increment", keys: ["ctc", "inc", "bonusX"] },
    { k: "regime", label: "Regime", keys: ["regime"] },
    { k: "structure", label: "Salary structure: employer NPS, meal card, LTA, car lease", keys: ["enps", "food", "lta", "car"] },
    { k: "rent", label: "Rent and city", keys: ["rent", "city"] },
    { k: "loan", label: "Home loan", keys: ["homeInt", "homePrin"] },
    { k: "deductions", label: "80C, health cover (80D) and your own NPS", keys: ["c80", "d80self", "nps1b"] },
    { k: "job", label: "Job switch", keys: ["swM", "ctc2"] },
    { k: "spouse", label: "Spouse income", keys: ["spouseIncome"] }
  ];
  var LABEL = { ctc: "yearly package", inc: "increment", bonusX: "extra bonus", regime: "regime", enps: "employer NPS", food: "meal card", lta: "LTA", car: "car lease",
    rent: "rent", city: "city", homeInt: "home-loan interest", homePrin: "home-loan principal", c80: "other 80C", d80self: "health premium (you and family)", nps1b: "your own NPS",
    swM: "months with the current employer", ctc2: "new employer’s package", spouseIncome: "spouse’s salary" };
  var DOCS = {
    pay: ["Offer or increment letter", "The revised pay structure from HR"],
    regime: ["Your written regime choice to your employer’s payroll (the return can change it later, with conditions)"],
    structure: ["A written request to HR for the revised structure", "Meal-card, LTA travel proofs and lease papers, as your employer asks"],
    rent: ["Rent agreement and rent receipts", "Landlord’s PAN where your employer asks for it"],
    loan: ["Lender’s interest and principal certificate", "Ownership or possession papers"],
    deductions: ["Receipts and certificates for each investment and premium", "Proof of payment by bank, card or UPI"],
    job: ["Relieving letter, offer letter and the first employer’s salary and TDS details", "Give the new employer’s payroll the pay already drawn this year"],
    spouse: ["Your spouse’s income proof"]
  };

  // Today as a set of numbers (blank kept blank, so TB.pro.fill can fill it from CTC) and the choices.
  function todayOf(v) {
    v = v || {};
    var o = {};
    ["ctc", "basic", "hra", "lta", "food", "phone", "car", "enps", "epfEr", "epf", "gratuity", "rent", "age", "d80self", "d80par", "c80", "nps1b", "homeInt", "homePrin", "spouseIncome"]
      .forEach(function (k) { o[k] = blank(v[k]) ? "" : num(v[k]); });
    o.city = v.city === "other" ? "other" : "metro";
    o.regime = v.regime === "old" || v.regime === "new" ? v.regime : "best";
    o.parSenior = !!v.parSenior; o.pfFull = !!v.pfFull;
    return o;
  }
  // A scenario's inputs: Today with its own overrides. An override of 0 is kept (it means zero), a blank is dropped.
  function applyOver(today, over) {
    var i = Object.assign({}, today), given = {};
    over = over || {};
    NUMS.forEach(function (k) { if (!blank(over[k])) { i[k] = num(over[k]); given[k] = true; } });
    TEXTS.forEach(function (k) { if (over[k] === "old" || over[k] === "new" || over[k] === "best" || over[k] === "metro" || over[k] === "other") { i[k] = over[k]; given[k] = true; } });
    i._given = given;
    i.inc = num(i.inc); i.bonusX = num(i.bonusX); i.swM = Math.min(11, Math.floor(num(i.swM)));
    var c0 = num(today.ctc), c1 = num(i.ctc) * (1 + i.inc / 100);
    i._c0 = c0; i._r = c0 > 0 ? c1 / c0 : 1;   // basic, HRA, PF and gratuity that were typed in follow the package
    return i;
  }

  // One tax year for one set of inputs. idx 0 is this year, g the pay growth since then.
  function year(i, idx, g) {
    var f1 = 1, parts = [], sw = i.swM > 0, ctcA = num(i.ctc) * (1 + i.inc / 100) * g, r = i._r * g;
    var scale = function (x) { return blank(x) ? "" : num(x) * r; };
    var c1 = pro.fill({ ctc: ctcA, basic: scale(i.basic), hra: scale(i.hra), epfEr: scale(i.epfEr), epf: scale(i.epf), gratuity: num(i.gratuity) * r, city: i.city, pfFull: i.pfFull }, START);
    if (sw) {
      var ctc2 = blank(i.ctc2) || !num(i.ctc2) ? ctcA : num(i.ctc2) * g;
      var r2 = i._c0 > 0 ? ctc2 / i._c0 : 1, sc2 = function (x) { return blank(x) ? "" : num(x) * r2; };   // the new package keeps the shape of today's
      var c2 = pro.fill({ ctc: ctc2, basic: sc2(i.basic), hra: sc2(i.hra), epfEr: sc2(i.epfEr), epf: sc2(i.epf), gratuity: num(i.gratuity) * r2, city: i.city, pfFull: i.pfFull }, START);
      if (idx === 0) { f1 = i.swM / 12; parts = [{ f: f1, c: c1, own: true }, { f: 1 - f1, c: c2, own: false }]; }
      else { f1 = 0; parts = [{ f: 1, c: c2, own: false }]; }
    } else parts = [{ f: 1, c: c1, own: true }];
    var s = { ctc: 0, erPF: 0, eePF: 0, grat: 0, basic: 0, hra: 0 };
    parts.forEach(function (p) { s.ctc += p.f * p.c.ctc; s.erPF += p.f * p.c.epfEr; s.eePF += p.f * p.c.epf; s.grat += p.f * p.c.gratuity; s.basic += p.f * p.c.basic; s.hra += p.f * p.c.hra; });
    var fo = f1;   // the share of the year the lever amounts (typed against today's employer) apply to
    var enps = num(i.enps) * fo, food = num(i.food) * fo, lta = num(i.lta) * fo, car = num(i.car) * fo, phone = num(i.phone) * fo, bonus = num(i.bonusX) * g;
    var metro = i.city !== "other", rent = num(i.rent), age = num(i.age);
    var over = Math.max(0, s.erPF + enps - (S.RET_CAP || 750000));
    // LTA, meal card and phone: TB.pro.allow, the reading every pro page shares (pro-common.js), for the share of the year fo
    var al = pro.allow({ lta: lta, food: food, phone: phone, meals: MEALS }, fo);
    var carPerq = 12 * ((S.CAR || { small: 5000 }).small) * fo, carEx = car > 0 ? car - carPerq : 0;
    var common = al.both + carEx;
    var G = s.ctc + bonus - s.grat - s.erPF - common + over;
    var npsDedOld = Math.min(enps, L.enpsOld * s.basic, Math.max(0, (S.RET_CAP || 750000) - s.erPF)), npsDedNew = Math.min(enps, L.enpsNew * s.basic, Math.max(0, (S.RET_CAP || 750000) - s.erPF));
    var hraEx = rent > 0 && s.hra > 0 ? Math.max(0, Math.min(s.hra, rent - 0.1 * s.basic, (metro ? 0.5 : 0.4) * s.basic)) : 0;
    var ltaEx = al.lta;   // taken as fully claimed against tickets: the page says so
    // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of basic,
    // inside the 80C limit (so c80 below includes that part).
    var npsSp = TB.tax.npsOwn(num(i.nps1b), L.enpsOld * s.basic, s.eePF + num(i.c80) + num(i.homePrin));
    var c80 = npsSp.c80;
    var d80 = Math.min(num(i.d80self), age >= 60 ? L.d80Senior : L.d80) + Math.min(num(i.d80par), i.parSenior ? L.d80Senior : L.d80);
    var b1 = npsSp.b1, intr = Math.min(L.home24b, num(i.homeInt));
    var nw = TB.tax.compute({ regime: "new", year: START, age: age, salary: Math.max(0, G), dedNew: npsDedNew });
    var od = TB.tax.compute({ regime: "old", year: START, age: age, salary: Math.max(0, G - hraEx - ltaEx), hp: intr > 0 ? -intr : 0, dedOld: npsDedOld + c80 + d80 + b1 });
    var best = od.total < nw.total ? "old" : "new", used = i.regime === "old" || i.regime === "new" ? i.regime : best, T = used === "old" ? od : nw, tax = T.total;
    // The spouse: salary only, in their cheaper regime, with no deductions claimed.
    var sp = num(i.spouseIncome) * g, spTax = 0;
    if (sp > 0) spTax = Math.min(TB.tax.compute({ regime: "new", year: START, age: SPOUSE_AGE, salary: sp }).total, TB.tax.compute({ regime: "old", year: START, age: SPOUSE_AGE, salary: sp }).total);
    var inHand = s.ctc + bonus - s.grat - s.erPF - enps - car - s.eePF - tax;
    var own = num(i.c80) + num(i.nps1b) + num(i.homePrin), prem = num(i.d80self) + num(i.d80par), housing = rent + num(i.homeInt);
    var spend = inHand - own - prem - housing + (sp - spTax), locked = s.erPF + s.eePF + enps + own;
    return { year: Y3(idx), gross: R(s.ctc + bonus), salaryTaxed: R(G), taxNew: nw.total, taxOld: od.total, best: best, used: used, tax: tax, ti: R(T.ti), taxable: R(T.gross),
      std: R(T.std), hraEx: R(hraEx), c80: R(c80), d80: R(d80), nps1b: R(b1), intr: R(intr), npsEr: R(Math.min(enps, used === "old" ? npsDedOld : npsDedNew)),
      inHand: R(inHand), own: R(own), prem: R(prem), housing: R(housing), spouseNet: R(sp - spTax), spouseTax: R(spTax), spend: R(spend), locked: R(locked),
      wealth: R(spend + locked), takeHomeM: R(spend / 12), erPF: R(s.erPF), eePF: R(s.eePF), enps: R(enps), car: R(car), bonus: R(bonus), grat: R(s.grat), parts: parts.length,
      nwr: nw, odr: od, rowT: T };
  }

  function evalOne(name, i, rise) {
    var ys = [], g1 = 1 + rise / 100, a = year(i, 0, 1);
    for (var k = 0; k < 3; k++) ys.push(k ? year(i, k, Math.pow(g1, k)) : a);
    var o = Object.assign({}, a, { name: name, inputs: i, years: ys, tax3: 0, wealth3: 0, take3: 0 });
    ys.forEach(function (y) { o.tax3 += y.tax; o.wealth3 += y.wealth; o.take3 += y.spend; });
    o.tax3 = R(o.tax3); o.wealth3 = R(o.wealth3); o.take3 = R(o.take3);
    return o;
  }

  // What each group of changed levers does when it is the only change from Today, and what is left over when they act together.
  function drivers(today, over, rise, T0, X) {
    var out = [], sum = { tax: 0, w: 0, t: 0 };
    GROUPS.forEach(function (g) {
      var o = {}, any = false;
      g.keys.forEach(function (k) { if (!blank(over[k]) || (TEXTS.indexOf(k) >= 0 && X.inputs._given[k])) { o[k] = over[k]; any = true; } });
      if (!any) return;
      var a = evalOne("", applyOver(today, o), rise), d = { k: g.k, label: g.label, taxAlone: a.tax - T0.tax, wealthAlone: a.wealth - T0.wealth, takeAlone: a.takeHomeM - T0.takeHomeM, tax3Alone: a.tax3 - T0.tax3,
        what: g.keys.filter(function (k) { return k in o; }).map(function (k) { return describe(k, today, X.inputs); }).filter(Boolean) };
      sum.tax += d.taxAlone; sum.w += d.wealthAlone; out.push(d);
    });
    out.sort(function (a, b) { return Math.abs(b.wealthAlone) - Math.abs(a.wealthAlone); });
    return { list: out, restTax: (X.tax - T0.tax) - sum.tax, restWealth: (X.wealth - T0.wealth) - sum.w };
  }
  function describe(k, t, s) {
    var from = t[k], to = s[k];
    if (k === "regime") return "Regime: " + ({ best: "the cheaper one", old: "old", "new": "new" }[from]) + " to " + ({ best: "the cheaper one", old: "old", "new": "new" }[to]);
    if (k === "city") return "City: " + (from === "other" ? "elsewhere" : "one of the 8 big cities") + " to " + (to === "other" ? "elsewhere" : "one of the 8 big cities");
    if (k === "inc") return "Increment of " + to + "%";
    if (k === "swM") return to > 0 ? "Job switch after " + to + " month" + (to === 1 ? "" : "s") + " of the year" : "";
    if (k === "ctc2") return "New employer’s package " + M(to);
    return (LABEL[k].charAt(0).toUpperCase() + LABEL[k].slice(1)) + ": " + M(num(from)) + " to " + M(num(to));
  }

  function scenarios(inp) {
    inp = inp || {};
    START = inp.year || (TB.year ? TB.year() : TB.tax.YEAR); FYEND = (parseInt(START, 10) + 1) + "-03-31";
    var today = todayOf(inp.today);
    if (!num(today.ctc)) return { empty: true };
    var rise = blank(inp.rise) ? 8 : Math.min(50, Math.max(0, +inp.rise));
    var T0 = evalOne("Today", applyOver(today, {}), rise);
    var list = (inp.list || []).slice(0, 3).map(function (s, k) {
      var x = evalOne(s.name || "Scenario " + (k + 1), applyOver(today, s.over), rise);
      x.over = s.over || {}; return x;
    });
    var all = [T0].concat(list);
    list.forEach(function (x) {
      x.diff = { tax: x.tax - T0.tax, takeHomeM: x.takeHomeM - T0.takeHomeM, wealth: x.wealth - T0.wealth, locked: x.locked - T0.locked, tax3: x.tax3 - T0.tax3, wealth3: x.wealth3 - T0.wealth3 };
      x.drv = drivers(today, x.over, rise, T0, x);
      x.notes = [];
      if (x.inputs.swM > 0 && blank(x.over.ctc2)) x.notes.push("No package typed for the new employer, so the same package is used after the switch.");
      if (x.inputs._given.ctc2 && !(x.inputs.swM > 0)) x.notes.push("A new employer’s package is typed but no switch month, so it is not used.");
      if (x.inputs.swM > 0) x.notes.push("The new employer’s package keeps the shape of today’s (basic, HRA, PF and gratuity in the same proportions); meal card, LTA, car lease and employer NPS are taken as staying with today’s employer.");
    });
    var bt = 0, bw = 0;
    all.forEach(function (x, k) { if (x.takeHomeM > all[bt].takeHomeM) bt = k; if (x.wealth > all[bw].wealth) bw = k; });
    var res = { v: 1, empty: false, year: START, today: T0, list: list, all: all, bestTake: bt, bestWealth: bw, differ: bt !== bw, rise: rise, today_in: today };
    var ch = +inp.chosen;
    if (ch >= 1 && ch < all.length) {
      var X = all[ch], acts = X.drv.list.map(function (d) {
        return { id: "scenarios-" + d.k, title: d.label + " (to reach “" + X.name + "”)", rupees: R(-d.taxAlone), by: FYEND, docs: DOCS[d.k],
          how: d.what.join("; ") + ". On its own this changes your tax this year by " + (d.taxAlone <= 0 ? "a saving of " + M(-d.taxAlone) : "an extra " + M(d.taxAlone)) + " and what you keep to spend plus what is locked in by " + (d.wealthAlone >= 0 ? "+" : "-") + M(Math.abs(d.wealthAlone)) + "." };
      });
      acts.sort(function (a, b) { return b.rupees - a.rupees; });
      res.chosen = ch;
      res.pro = { v: 1, at: new Date().toISOString().slice(0, 10), year: START, regime: X.used, saving: T0.tax - X.tax,
        headline: "Moving from Today to “" + X.name + "” changes your tax this year by " + (X.tax <= T0.tax ? "a saving of " + M(T0.tax - X.tax) : "an extra " + M(X.tax - T0.tax)) + "; what you keep to spend each month changes by " + (X.diff.takeHomeM >= 0 ? "+" : "-") + M(Math.abs(X.diff.takeHomeM)) + ".",
        actions: acts };
    }
    return res;
  }

  pro.scenarios = scenarios;
  pro.scenarioGroups = GROUPS;
})();

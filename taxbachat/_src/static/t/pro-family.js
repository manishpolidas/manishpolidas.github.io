/* Family and 3-year tax plan: the engine. TB.pro.family(input) returns the household's tax today and with each family move,
   and the same household over this year and the next two. Every tax figure comes from TB.tax.compute, in both regimes.
   Pure: no page, no storage. pro-family-page.js reads the form and draws the result. */
(function () {
  var TB = window.TB, pro = (TB.pro = TB.pro || {}), L = TB.tax.L, R = Math.round;
  var START = TB.tax.YEAR, FYEND = (parseInt(START, 10) + 1) + "-03-31";   // reset from the tax-year selector at the start of every run
  var n = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var Y3 = function (i) { var a = parseInt(START, 10) + i; return a + "-" + String(a + 1).slice(2); };

  // The same lever has the same id on every page, so the report counts it once: health cover for you and for parents match step 2.
  var ACTID = { d80s: "d80self", d80p: "d80par" };

  function norm(v) {
    v = v || {};
    var o = {}, given = function (x) { return x !== "" && x != null && isFinite(+x); };
    ["ctc", "basic", "hra", "enps", "epfEr", "gratuity", "epf", "rent", "age", "d80self", "d80par", "homeInt", "homePrin", "c80", "nps1b",
      "spouseIncome", "spouseAge", "parentsIncome", "famSpC80", "famSpBasic", "famSpHra", "famSpRent", "famLoanInt", "famLoanPrin"].forEach(function (k) { o[k] = n(v[k]); });
    // Blank pay parts are filled from the CTC the way step 1 does, so the same person has the same tax on both pages.
    if (o.ctc && TB.pro.fill) {
      var f = TB.pro.fill(v, v.year || START);
      o.basic = f.basic; o.hra = f.hra; o.epfEr = f.epfEr; o.epf = f.epf;
    }
    o.payRise = Math.min(50, +v.payRise > 0 ? +v.payRise : 0);
    o.rentMonths = v.famRentMonths >= 1 && v.famRentMonths <= 12 ? Math.round(v.famRentMonths) : 12;
    o.metro = v.city !== "other";
    o.parSenior = !!v.parSenior; o.homeJoint = !!v.homeJoint; o.famParHome = !!v.famParHome;
    o.married = v.famMarried === "yes" || v.famMarried === true || o.spouseIncome > 0;
    o.regime = v.regime === "old" || v.regime === "new" ? v.regime : "best";
    o.alv = { lta: n(v.lta), food: n(v.food), phone: n(v.phone) };   // LTA, meal card and phone inside CTC (see payAt)
    return o;
  }
  // Your salary at pay growth g: CTC less employer PF and gratuity, less the meal card and phone reimbursement (tax-free in both
  // regimes); lta is the LTA exemption, old regime only. TB.pro.allow, the reading every pro page shares (pro-common.js).
  function payAt(o, g) {
    var a = TB.pro.allow ? TB.pro.allow({ lta: o.alv.lta * g, food: o.alv.food * g, phone: o.alv.phone * g }) : { lta: 0, both: 0 };
    return { salary: Math.max(0, Math.max(0, o.ctc - o.epfEr - o.gratuity) * g - a.both), lta: a.lta };
  }

  // One person's tax, in both regimes, for what they claim. p is built by who(); year 0 is today's figures.
  function ptax(p, extra, force) {
    var e = extra || {}, hp = e.hp || 0;
    var enpsNew = Math.min(p.enps, L.enpsNew * p.basic), enpsOld = Math.min(p.enps, L.enpsOld * p.basic);
    var nw = TB.tax.compute({ regime: "new", year: START, age: p.age, salary: Math.max(0, p.salary - enpsNew), hp: 0, other: p.other + hp });
    var hraEx = 0;
    if (p.rent > 0 && p.hra > 0 && !p.noHra)
      hraEx = Math.max(0, Math.min(p.hra, p.rent - 0.1 * p.basic, (p.metro ? 0.5 : 0.4) * p.basic));
    // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of basic
    // (20% of income without a salary), inside the 80C limit.
    var sp = TB.tax.npsOwn(p.nps1b, p.salary > 0 ? L.enpsOld * p.basic : 0.2 * p.other, p.epf + p.c80 + p.prin);
    var s80 = p.age >= 60 ? L.d80Senior : L.d80, c80 = sp.c80;
    var d80 = Math.min(p.d80s, s80) + Math.min(p.d80p, p.parSenior ? L.d80Senior : L.d80);
    var nps = sp.b1, intr = Math.min(p.intr, L.home24b);
    var ded = c80 + d80 + nps;
    var od = TB.tax.compute({ regime: "old", year: START, age: p.age, salary: Math.max(0, p.salary - enpsOld - hraEx - (p.lta || 0)), hp: intr > 0 ? -intr : 0,
      other: p.other + hp, dedOld: ded });
    var best = od.total < nw.total ? "old" : "new", used = force === "old" || force === "new" ? force : best;
    return { nw: nw.total, od: od.total, total: used === "old" ? od.total : nw.total, reg: used, cheaper: best, hraEx: R(hraEx), c80: c80, d80: d80, nps: nps, intr: intr,
      ded: ded, claims: ded + hraEx + intr, enpsOld: enpsOld, nwr: nw, odr: od };
  }

  // The household at a given pay growth g (1 = this year) with the family moves in f switched on.
  function house(o, g, f) {
    f = f || {};
    var split = f.share != null, sh = split ? f.share : 1;
    // homeInt and homePrin are YOUR share of the loan. The whole loan (both names) is famLoanInt and famLoanPrin; it is needed to try other splits.
    var joint = o.homeJoint && o.married && o.spouseIncome > 0 && (o.famLoanInt > 0 || o.famLoanPrin > 0);
    var meInt = o.homeInt, mePrin = o.homePrin, spInt = 0, spPrin = 0;
    if (joint && split) { meInt = o.famLoanInt * sh; mePrin = o.famLoanPrin * sh; spInt = o.famLoanInt * (1 - sh); spPrin = o.famLoanPrin * (1 - sh); }
    else if (joint) { spInt = Math.max(0, o.famLoanInt - o.homeInt); spPrin = Math.max(0, o.famLoanPrin - o.homePrin); }
    var me = { salary: payAt(o, g).salary, lta: payAt(o, g).lta, basic: o.basic * g, hra: o.hra * g, enps: o.enps * g, age: o.age, other: 0,
      rent: o.rent, metro: o.metro, epf: o.epf * g, c80: o.c80, prin: mePrin, intr: meInt,
      d80s: f.d80s != null ? f.d80s : o.d80self, d80p: f.d80p != null ? f.d80p : o.d80par, parSenior: o.parSenior, nps1b: o.nps1b };
    var parRent = 0;
    if (f.parRent) { me.rent = o.rent * (o.rentMonths / 12); parRent = me.rent; }
    else if (o.famParHome) me.noHra = true;
    var a = ptax(me, null, o.regime);
    var b = null;
    if (o.married && o.spouseIncome > 0) {
      var sp = { salary: o.spouseIncome * g, basic: o.famSpBasic * g, hra: o.famSpHra * g, enps: 0, age: o.spouseAge, other: 0, rent: o.famSpRent, metro: o.metro, epf: 0,
        c80: f.spC80 || 0, prin: spPrin, intr: spInt,
        d80s: f.spD80 || 0, d80p: 0, parSenior: false, nps1b: f.spNps || 0 };
      b = ptax(sp);
    }
    var par = 0, parBase = 0;
    if (parRent > 0 && o.parentsIncome >= 0) {
      var pp = { salary: 0, basic: 0, hra: 0, enps: 0, age: o.parSenior ? 65 : 55, other: o.parentsIncome, rent: 0, metro: false, epf: 0, c80: 0, prin: 0,
        intr: 0, d80s: 0, d80p: 0, parSenior: false, nps1b: 0 };
      parBase = ptax(pp).total;
      par = ptax(pp, { hp: 0.7 * parRent }).total - parBase;
    }
    return { a: a, b: b, par: par, rentToParent: parRent, total: a.total + (b ? b.total : 0) + par };
  }

  // Joint loan: the share of the interest and principal you claim, from 100% down to 0%, whichever costs the household least.
  function bestShare(o, g, f) {
    var best = null;
    for (var s = 10; s >= 0; s--) {
      var h = house(o, g, Object.assign({}, f, { share: s / 10 }));
      if (!best || h.total < best.h.total - 0.5) best = { s: s / 10, h: h };
    }
    return best;
  }

  // Extra deduction at which the old regime would cost the same as the new, found by halving.
  function breakEven(o, g) {
    var me = { salary: payAt(o, g).salary, lta: payAt(o, g).lta, basic: o.basic * g, hra: o.hra * g, enps: o.enps * g, age: o.age, other: 0,
      rent: o.rent, metro: o.metro, epf: o.epf * g, c80: o.c80, prin: o.homePrin, intr: o.homeInt, d80s: o.d80self, d80p: o.d80par,
      parSenior: o.parSenior, nps1b: o.nps1b, noHra: o.famParHome };
    var t = ptax(me), base = t.claims, lo = 0, hi = Math.max(1e6, me.salary), nw = t.nw;
    var at = function (x) { return TB.tax.compute({ regime: "old", year: START, age: o.age, salary: Math.max(0, me.salary - t.enpsOld - t.hraEx - (me.lta || 0)),
      hp: t.intr > 0 ? -t.intr : 0, dedOld: t.ded + x }).total; };
    if (at(0) <= nw) return { need: base, have: base, ok: true };
    if (at(hi) > nw) return { need: null, have: base, ok: false };
    for (var i = 0; i < 40; i++) { var m = (lo + hi) / 2; if (at(m) > nw) lo = m; else hi = m; }
    return { need: R(base + hi), have: R(base), ok: false };
  }

  // Tax each deduction cuts in the old regime for this person, a year.
  function dedValue(o, g) {
    var mk = function (c) {
      return { salary: payAt(o, g).salary, lta: payAt(o, g).lta, basic: o.basic * g, hra: o.hra * g, enps: o.enps * g, age: o.age, other: 0,
        rent: o.rent, metro: o.metro, epf: o.epf * g * (c.epf == null ? 1 : c.epf), c80: o.c80 * (c.c80 == null ? 1 : c.c80),
        prin: o.homePrin * (c.c80 == null ? 1 : c.c80), intr: o.homeInt * (c.intr == null ? 1 : c.intr), d80s: o.d80self * (c.d80 == null ? 1 : c.d80),
        d80p: o.d80par * (c.d80 == null ? 1 : c.d80), parSenior: o.parSenior, nps1b: o.nps1b * (c.nps == null ? 1 : c.nps), noHra: !!c.noHra || o.famParHome };
    };
    var base = ptax(mk({})).od, diff = function (c) { return Math.max(0, ptax(mk(c)).od - base); };
    return [
      ["80C: PF, investments and home-loan principal", diff({ epf: 0, c80: 0 })],
      ["80D: health insurance for you and your parents", diff({ d80: 0 })],
      ["80CCD(1B): your own NPS", diff({ nps: 0 })],
      ["Home-loan interest (up to ₹2 lakh)", diff({ intr: 0 })],
      ["HRA exemption", diff({ noHra: true })]
    ];
  }

  function family(input) {
    START = (input && input.year) || (TB.year ? TB.year() : TB.tax.YEAR); FYEND = (parseInt(START, 10) + 1) + "-03-31";
    var o = norm(input);
    if (!o.ctc && !o.basic) return { empty: true };
    var base = house(o, 1), defs = [], today = new Date().toISOString().slice(0, 10);
    var spouseOn = o.married && o.spouseIncome > 0;
    var add = function (id, title, f, spend, how, docs, risks, steps) {
      defs.push({ id: id, title: title, f: f, spend: R(spend), how: how, docs: docs, risks: risks, steps: steps || [] });
    };
    var lim = o.age >= 60 ? L.d80Senior : L.d80, plim = o.parSenior ? L.d80Senior : L.d80;
    var slim = o.spouseAge >= 60 ? L.d80Senior : L.d80;

    if (o.d80self < lim)
      add("d80s", "Health cover for you, your spouse and children: up to ₹" + lim.toLocaleString("en-IN"), { d80s: lim }, lim - o.d80self,
        "One family limit of ₹" + lim.toLocaleString("en-IN") + " covers you, your spouse and your children together, and it includes up to ₹5,000 for a preventive health check-up.",
        ["Insurer’s premium receipt or certificate", "Proof of payment by bank, card or UPI (not cash)", "Check-up bill, if you claim it"],
        ["Old regime only.", "Cash payments do not count, except the ₹5,000 check-up.", "Parents-in-law are not covered by your limit."],
        [["Your limit", "₹" + lim.toLocaleString("en-IN") + (o.age >= 60 ? " (60 or older)" : ""), lim], ["Already declared", "", -o.d80self], ["Extra premium counted", "", lim - o.d80self]]);
    if (o.d80par < plim)
      add("d80p", "Health cover for your parents: up to ₹" + plim.toLocaleString("en-IN"), { d80p: plim }, plim - o.d80par,
        "A second limit of its own for your parents: ₹25,000, or ₹50,000 if either parent is 60 or older. It adds to your family limit.",
        ["Premium receipt in your parents’ names", "Proof you paid it from your own account", "Parents’ dates of birth"],
        ["Old regime only.", "Pay the premium yourself, not from your parents’ account.", "Your spouse claims for their own parents, not you for parents-in-law."],
        [["Parents’ limit", "₹" + plim.toLocaleString("en-IN") + (o.parSenior ? " (a parent is 60 or older)" : ""), plim], ["Already declared", "", -o.d80par], ["Extra premium counted", "", plim - o.d80par]]);
    if (spouseOn) {
      add("spd", "Spouse buys and pays for their own health cover: up to ₹" + slim.toLocaleString("en-IN"), { spD80: slim }, slim,
        "Each earner has an 80D limit, so a second policy paid from your spouse’s own account uses their limit instead of leaving it unused. Two people cannot claim the same premium.",
        ["Policy and premium receipt in your spouse’s name as payer", "Payment from your spouse’s own bank account"],
        ["Old regime only, and only if the old regime is cheaper for your spouse.", "Whoever pays a premium claims it, so do not claim the same one twice."],
        [["Spouse’s limit", "₹" + slim.toLocaleString("en-IN"), slim]]);
      var nps = L.nps1b;
      add("spn", "Spouse puts ₹50,000 in NPS Tier 1 (80CCD(1B))", { spNps: nps }, nps,
        "NPS contributions up to ₹50,000 a year beat the ₹1.5 lakh 80C limit as a separate deduction. The money stays locked until retirement.",
        ["NPS Tier 1 contribution statement", "Your spouse’s PRAN"],
        ["Old regime only.", "Locked in until 60, with part taken as an annuity.", "An employer’s NPS contribution (80CCD(2)) is a separate matter and also counts in the new regime."],
        [["Limit under 80CCD(1B)", "₹50,000", nps]]);
      var room = Math.max(0, L.c80 - o.famSpC80);
      if (room > 0) add("sp80c", "Spouse uses their own 80C room: ₹" + room.toLocaleString("en-IN"), { spC80: room }, room,
        "If your spouse has 80C room left, a PPF, ELSS or tax-saver FD funded from their own earnings gets them the deduction.",
        ["Receipts or certificates for each investment", "Bank statement showing your spouse’s own money was used"],
        ["Old regime only.", "Money you gift your spouse is taxed as yours, so use their own earnings (see the clubbing note).", "Your spouse’s PF and other 80C items count first: enter them above."],
        [["80C limit", "₹1,50,000", L.c80], ["Already used by your spouse", "", -o.famSpC80], ["Room used", "", room]]);
    }
    if (o.homeJoint && spouseOn && (o.famLoanInt || o.famLoanPrin))
      add("loan", "Split the joint home loan claim between you and your spouse", { share: 1 }, 0,
        "Each co-owner who repays the loan claims interest up to ₹2 lakh (a home you live in) and principal inside their own ₹1.5 lakh 80C limit. The split below is the cheapest of 0% to 100% in tenths.",
        ["Loan certificate showing both names", "Sale deed with each owner’s share", "Proof of each person’s own EMI payments"],
        ["Old regime only.", "Claim in line with ownership share and with who actually repays.", "Home-loan interest is capped at ₹2 lakh a person for a home you live in; a let-out home has other rules."], []);
    if (o.famParHome && o.rent > 0 && o.hra > 0)
      add("rent", "Pay rent to your parents and claim HRA", { parRent: true }, 0,
        "If your parent owns the home you live in, rent paid to them by bank transfer can count for HRA. Your parent pays tax on it, so the saving is net of that.",
        ["Rent agreement or signed rent receipts", "Bank transfer record each month", "Your parent’s PAN and address (Form 124 if rent is over ₹1 lakh)", "Your parent must show the rent in their return"],
        ["Old regime only.", "The rent must really move from your account to theirs; your parent declares it as house-property income.", "The department can match your claim with their return."], []);
    // The household with a set of moves switched on together. The loan split is the cheapest share for that set.
    var flagsOf = function (ids) {
      var f = {};
      defs.forEach(function (d) { if (ids.indexOf(d.id) >= 0) Object.assign(f, d.f); });
      if (ids.indexOf("loan") >= 0) { var bs = bestShare(o, 1, f); f.share = bs.s; return { f: f, h: bs.h }; }
      return { f: f, h: house(o, 1, f) };
    };
    var ids = defs.map(function (d) { return d.id; }), cur = flagsOf(ids);
    // Drop any move that does not lower the household's tax in the plan, until every move left earns its place.
    for (var guard = 0; guard < 20 && ids.length; guard++) {
      var worst = null;
      ids.forEach(function (id) {
        var t = flagsOf(ids.filter(function (x) { return x !== id; })).h.total;
        if (t <= cur.h.total + 0.5 && (!worst || t < worst.t)) worst = { id: id, t: t };
      });
      if (!worst) break;
      ids = ids.filter(function (x) { return x !== worst.id; }); cur = flagsOf(ids);
    }
    if (cur.h.total >= base.total - 0.5) { ids = []; cur = flagsOf([]); }
    var plan = cur.h, pf = cur.f, saving = Math.max(0, R(base.total - plan.total)), moves = [], skipped = [];
    defs.forEach(function (d) {
      var solo = R(base.total - flagsOf([d.id]).h.total);
      d.solo = solo;
      if (ids.indexOf(d.id) >= 0) {
        var without = flagsOf(ids.filter(function (x) { return x !== d.id; })).h;
        d.without = R(without.total); d.saving = Math.max(0, R(without.total - plan.total)); d.after = plan.total; moves.push(d);
      } else { d.saving = 0; skipped.push(d); }
    });
    // Moves that only pay together would each be credited with the whole gain: share the plan's saving between them instead.
    var sum = moves.reduce(function (t, m) { return t + m.saving; }, 0);
    if (sum > saving && sum > 0) moves.forEach(function (m) { m.saving = R(m.saving * saving / sum); });
    moves.sort(function (a, b) { return b.saving - a.saving; });
    // The headline is the sum of the listed moves: rounding or a plan that saves more than its moves are credited goes to the largest move.
    var sum2 = moves.reduce(function (t, m) { return t + m.saving; }, 0);
    if (moves.length && sum2 !== saving) moves[0].saving += saving - sum2;
    var loanMove = moves.filter(function (m) { return m.id === "loan"; })[0];
    if (loanMove) {
      var sh = pf.share;
      loanMove.f = { share: sh };
      loanMove.steps = [["Interest and principal you claim", R(sh * 100) + "%", 0], ["Your tax in the plan", "", plan.a.total], ["Your spouse’s tax in the plan", "", plan.b ? plan.b.total : 0]];
      loanMove.how += " Best split here: you " + R(sh * 100) + "%, your spouse " + R(100 - sh * 100) + "%.";
    }
    var rentMove = moves.filter(function (m) { return m.id === "rent"; })[0];
    if (rentMove) {
      rentMove.steps = [["Rent you claim (" + o.rentMonths + " of 12 months)", "", R(plan.rentToParent)], ["Your HRA exemption", "", plan.a.hraEx],
        ["Extra tax your parents pay (30% off the rent, their cheaper regime)", "", R(plan.par)]];
    }

    // Three years
    var g1 = 1 + o.payRise / 100, years = [], cumPlan = 0, cumPick = 0, firstReg = null, flip = null;
    for (var i = 0; i < 3; i++) {
      var g = Math.pow(g1, i), b = house(o, g), p = house(o, g, pf);
      var me = b.a, be = breakEven(o, g);
      if (firstReg == null) firstReg = me.cheaper;
      var worse = Math.max(me.od, me.nw);
      if (flip == null && me.cheaper !== firstReg) flip = Y3(i);
      var ps = R(b.total - p.total);   // negative when the year-1 plan costs more in this year: shown as it is, and not counted in the running saving
      cumPlan += Math.max(0, ps); cumPick += worse - Math.min(me.od, me.nw);
      years.push({ year: Y3(i), income: R(Math.max(0, o.ctc - o.epfEr - o.gratuity) * g), taxNew: me.nw, taxOld: me.od, best: me.cheaper, claims: me.claims,
        household: b.total, householdPlan: p.total, saving: ps, cumulative: cumPlan, cumPick: cumPick, breakEven: be, values: dedValue(o, g) });
    }
    var headline = saving > 0
      ? "Your household can cut its tax by about ₹" + saving.toLocaleString("en-IN") + " a year with these family moves."
      : "Under the figures entered, family moves would not cut your household’s tax this year" + (flip ? ", and your cheaper regime changes in " + flip + "." : ".");
    var actions = moves.map(function (m) {
      return { id: ACTID[m.id] || "fam-" + m.id, title: m.title, rupees: m.saving, by: FYEND, docs: m.docs, how: m.how };
    });
    actions.push({ id: "gift-check", title: "Check before you gift money to your spouse or invest in their name", rupees: 0, by: "",
      docs: ["Spouse’s own bank statement", "A written loan agreement with interest actually paid, if it is a loan"],
      how: "Income from money you give your spouse is taxed as yours; only their own money, a genuine loan at interest, or income on reinvested income is theirs." });

    return { v: 1, at: today, year: START, saving: saving, headline: headline, actions: actions, empty: false,
      inputs: o, base: base, plan: plan, moves: moves, skipped: skipped, years: years, flipYear: flip, firstRegime: firstReg, planFlags: pf,
      cumulative: cumPlan, cumulativePick: cumPick, spouseOn: spouseOn };
  }

  pro.family = family;
  pro.familyNorm = norm;
})();

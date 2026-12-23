/* Salary restructuring planner, engine: TB.pro.restructure(input) returns the current pay structure against the best
   structure in each regime, what each lever saves alone and in the stack, and the ranked actions. Pure: no page, no storage.
   Money is rupees a year. Limits come from TB.struct (struct-common.js) and the site's own break pages; every tax figure
   comes from TB.tax.compute. Perquisite and allowance limits that this site has not confirmed at the source are flagged in "hedges". */
(function () {
  var TB = window.TB;
  var S = TB.struct, K = Math.round;
  var P = (TB.pro = TB.pro || {});
  var pos = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var has = function (x) { return x !== "" && x != null && isFinite(+x); };

  // Limits that depend on the tax year. Children's allowances rose from April 2026 (see the two break pages).
  function lim(year) {
    var n26 = year === "2026-27";
    return {
      pfCeil: 12 * (n26 ? S.PF_CEIL : S.PF_CEIL_OLD),
      edu: (n26 ? 3000 : 100) * 12, hostel: (n26 ? 9000 : 300) * 12,
      meal: S.MEAL, gift: S.GIFT, cap: S.RET_CAP
    };
  }

  // Fill what is missing the way the other pay tools do, and say which values were assumed.
  function norm(inp) {
    var i = inp || {}, a = [], year = i.year || (TB.year ? TB.year() : "2026-27");
    var L = lim(year);
    var c = { year: year, L: L, assumed: a };
    c.ctc = pos(i.ctc);
    c.metro = i.city !== "other";
    c.age = pos(i.age) || 30;
    var hraPct = c.metro ? 0.5 : 0.4;
    c.basic = has(i.basic) && pos(i.basic) ? Math.min(pos(i.basic), c.ctc) : K(c.ctc * 0.5);
    if (!(pos(i.basic))) a.push("Basic pay taken as half of CTC");
    c.hra = has(i.hra) && String(i.hra) !== "" ? pos(i.hra) : K(hraPct * c.basic);
    if (!(String(i.hra == null ? "" : i.hra) !== "")) a.push("HRA taken as " + (c.metro ? "50" : "40") + "% of basic");
    ["lta", "food", "phone", "car", "enps", "gratuity", "bonus", "rent", "d80self", "d80par", "homeInt", "homePrin", "c80", "nps1b", "pt"].forEach(function (k) { c[k] = pos(i[k]); });
    if (c.pt > 2500) { c.pt = 2500; c.ptCapped = true; }   // Article 276 of the Constitution: at most Rs 2,500 a year
    c.pfFull = !!i.pfFull;
    c.pfOf = function (basic) { return K(S.PF_RATE * (c.pfFull ? basic : Math.min(basic, L.pfCeil))); };
    c.epfEr = String(i.epfEr == null ? "" : i.epfEr) !== "" ? pos(i.epfEr) : c.pfOf(c.basic);
    c.epf = String(i.epf == null ? "" : i.epf) !== "" ? pos(i.epf) : c.epfEr;
    c.parSenior = !!i.parSenior; c.homeJoint = !!i.homeJoint;
    c.meals = Math.min(31, has(i.meals) && String(i.meals) !== "" ? pos(i.meals) : 22);
    c.bills = String(i.bills == null ? "" : i.bills) !== "" ? pos(i.bills) : c.phone;
    c.ltaFare = String(i.ltaFare == null ? "" : i.ltaFare) !== "" ? pos(i.ltaFare) : c.lta;
    c.kids = Math.min(2, Math.floor(pos(i.kids)));
    c.hostelKids = Math.min(2, Math.floor(pos(i.hostelKids)));
    c.carWant = String(i.carWant == null ? "" : i.carWant) !== "" ? pos(i.carWant) : c.car;
    c.big = i.carsz === "b"; c.driver = !!i.driver;
    c.carPerq = 12 * ((c.big ? S.CAR.big : S.CAR.small) + (c.driver ? S.CAR.driver : 0));
    c.minPct = Math.max(1, Math.min(100, pos(i.minBasicPct) || 50));
    c.npsMax = !!i.npsMax;
    c.regime = i.regime === "old" || i.regime === "new" ? i.regime : "best";
    c.giftOk = i.gifts !== false;
    c.hraPct = hraPct;
    c.today = i.today || new Date().toISOString().slice(0, 10);
    // The current structure. Special allowance is whatever is left of CTC.
    var s = { basic: c.basic, hra: c.hra, lta: c.lta, food: c.food, phone: c.phone, car: c.car, gifts: 0, edu: 0, nps: c.enps, erPF: c.epfEr,
      gratuity: c.gratuity, bonus: c.bonus };
    s.special = c.ctc - (s.basic + s.hra + s.lta + s.food + s.phone + s.car + s.nps + s.erPF + s.gratuity + s.bonus);
    c.cur = s;
    c.mismatch = 0;
    if (pos(i.special) && Math.abs(pos(i.special) - s.special) > Math.max(1000, 0.01 * c.ctc)) c.mismatch = K(pos(i.special) - s.special);
    return c;
  }

  // Tax in one regime for a structure.
  function ev(c, s, rg) {
    var ex = {}, L = c.L;
    ex.hra = rg === "old" ? K(S.hraExempt(s.basic, s.hra, c.rent, c.metro)) : 0;
    // LTA, meal card and phone: TB.pro.allow, the reading every pro page shares (pro-common.js)
    var al = P.allow({ lta: s.lta, food: s.food, phone: s.phone, meals: c.meals, bills: c.bills, ltaFare: c.ltaFare });
    ex.lta = rg === "old" ? al.lta : 0;
    ex.food = al.food;
    ex.phone = al.phone;
    ex.gifts = Math.min(s.gifts, L.gift);
    ex.edu = rg === "old" ? Math.min(s.edu, c.kids * L.edu + c.hostelKids * L.hostel) : 0;
    ex.car = s.car > 0 ? s.car - c.carPerq : 0;   // negative when the lease is below the taxed value: that adds tax
    var exTot = 0; Object.keys(ex).forEach(function (k) { exTot += ex[k]; });
    var ret = s.erPF + s.nps, over = Math.max(0, ret - L.cap);
    var G = c.ctc - s.gratuity - s.erPF - exTot + over;
    var npsDed = Math.min(s.nps, (rg === "old" ? S.ENPS.old : S.ENPS["new"]) * s.basic, Math.max(0, L.cap - s.erPF));
    var eePF = Math.max(0, c.epf - c.epfEr + s.erPF);
    var o = { regime: rg, salary: Math.max(0, G), age: c.age, year: c.year };
    var d = npsDed, d80c = 0, d80d = 0, b1 = 0, hi = 0;
    if (rg === "old") {
      // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of
      // basic, inside the 80C limit.
      var TL = TB.tax.L, sp = TB.tax.npsOwn(c.nps1b, TL.enpsOld * s.basic, eePF + c.c80 + c.homePrin);
      d80c = sp.c80;
      d80d = Math.min(c.d80self, c.age >= 60 ? TL.d80Senior : TL.d80) + Math.min(c.d80par, c.parSenior ? TL.d80Senior : TL.d80);
      b1 = sp.b1;
      hi = Math.min(200000, c.homeInt);
      d += d80c + d80d + b1 + Math.min(2500, c.pt);
      if (hi) o.hp = -hi;
    }
    o[rg === "old" ? "dedOld" : "dedNew"] = d;
    var t = TB.tax.compute(o);
    var cash = c.ctc - s.gratuity - s.erPF - eePF - s.nps - s.car - c.pt - t.total;
    return { rg: rg, tax: t.total, t: t, ex: ex, exTot: exTot, G: o.salary, over: over, ded: d, npsDed: npsDed, d80c: d80c, d80d: d80d, nps1b: b1, hi: hi,
      eePF: eePF, inHand: cash, inHandM: K(cash / 12), retire: s.erPF + eePF + s.nps };
  }

  var clone = function (s) { return Object.assign({}, s); };
  var rest = function (c, s) {
    return c.ctc - (s.basic + s.hra + s.lta + s.food + s.phone + s.car + s.gifts + s.edu + s.nps + s.erPF + s.gratuity + s.bonus);
  };
  // Re-base a structure on a new basic: PF, gratuity and the HRA share follow it.
  function rebase(c, s, B) {
    var n = clone(s), r = c.basic > 0 ? B / c.basic : 1;
    n.basic = B; n.erPF = c.pfOf(B); n.gratuity = K(c.gratuity * r); n.hra = K(s.hra * r);
    n.special = rest(c, n);
    return n;
  }

  // Levers: each takes (c, s, rg) and returns a new structure, or null when it does not apply.
  var LEVERS = [
    { k: "hra", name: "HRA sized to your rent", reg: "old", limit: "Least of the HRA, rent less 10% of basic, and 50% of basic (big 8 cities) or 40%",
      f: function (c, s, rg) {
        if (rg !== "old") return null;
        var E = c.rent > 0 ? K(Math.max(0, Math.min(c.rent - 0.1 * s.basic, c.hraPct * s.basic))) : 0;
        return Object.assign(clone(s), { hra: E });
      } },
    { k: "food", name: "Meal card", reg: "both", limit: "₹200 a meal, up to 31 meals a month",
      f: function (c, s) { return Object.assign(clone(s), { food: c.L.meal * c.meals * 12 }); } },
    { k: "phone", name: "Phone and internet reimbursement", reg: "both", limit: "Actual bills, repaid against bills",
      f: function (c, s) { return c.bills > 0 ? Object.assign(clone(s), { phone: c.bills }) : null; } },
    { k: "gifts", name: "Gift vouchers", reg: "both", limit: "Under ₹15,000 in the year, in kind or vouchers, never cash",
      f: function (c, s) { return c.giftOk ? Object.assign(clone(s), { gifts: c.L.gift }) : null; } },
    { k: "lta", name: "Leave travel allowance", reg: "old", limit: "Fares for trips in India, two in a four-year block, with tickets",
      f: function (c, s, rg) { return rg === "old" && c.ltaFare > 0 ? Object.assign(clone(s), { lta: c.ltaFare }) : null; } },
    { k: "edu", name: "Children’s education and hostel allowance", reg: "old", limit: "₹3,000 a month a child for two children, ₹9,000 a month for two children in hostels (from April 2026)",
      f: function (c, s, rg) {
        var a = c.kids * c.L.edu + c.hostelKids * c.L.hostel;
        return rg === "old" && a > 0 ? Object.assign(clone(s), { edu: a }) : null;
      } },
    { k: "car", name: "Car lease", reg: "both", limit: "Taxed at a flat ₹5,000 a month (up to 1.6 litres) or ₹7,000, plus ₹3,000 for a driver; the rest of the lease is not taxed",
      f: function (c, s) { return c.carWant > 0 ? Object.assign(clone(s), { car: c.carWant }) : null; } },
    { k: "nps", name: "Employer NPS", reg: "both", limit: "14% of basic pay and DA (10% in the old regime), inside ₹7.5 lakh for employer PF and NPS together",
      f: function (c, s, rg, spare) {
        var max = Math.max(0, Math.min(K((rg === "old" ? S.ENPS.old : S.ENPS["new"]) * s.basic), c.L.cap - s.erPF));
        var base = Object.assign(clone(s), { nps: 0 }); base.special = rest(c, base);
        max = Math.min(max, Math.max(0, base.special));
        if (max <= 0) return null;
        var a = max;
        if (!c.npsMax) {
          var tAt = function (x) { var q = Object.assign(clone(base), { nps: x }); q.special = rest(c, q); return ev(c, q, rg).tax; };
          var tmax = tAt(max), lo = 0, hi = max;
          if (tAt(0) <= tmax) return Object.assign(clone(base), { nps: 0 });
          while (hi - lo > 100) { var mid = Math.floor((lo + hi) / 2); if (tAt(mid) <= tmax) hi = mid; else lo = mid; }
          a = Math.min(max, Math.ceil(hi / 100) * 100);
        }
        return Object.assign(clone(base), { nps: a });
      } }
  ];

  function applyLever(c, L, s, rg) {
    var n = L.f(c, s, rg);
    if (!n) return null;
    n.special = rest(c, n);
    if (n.special < 0) return null;   // nothing left in pay to move
    return n;
  }

  // The stack for one regime at one basic: add each lever in turn and keep it only if it cuts tax.
  function stack(c, rg, B) {
    var s = B === c.basic ? clone(c.cur) : rebase(c, c.cur, B);
    // Levers the user already has stay unless a lever replaces them.
    var t = ev(c, s, rg), marg = {}, kept = {}, steps = [];
    LEVERS.forEach(function (L) {
      var n = applyLever(c, L, s, rg);
      if (!n) { marg[L.k] = 0; kept[L.k] = false; return; }
      var t2 = ev(c, n, rg), gain = t.tax - t2.tax;
      var keep = gain > 0;
      marg[L.k] = keep ? gain : 0; kept[L.k] = keep;
      if (keep) { s = n; t = t2; }
      steps.push({ k: L.k, gain: gain, kept: keep });
    });
    s.special = rest(c, s);
    return { s: s, t: ev(c, s, rg), marg: marg, kept: kept, basic: B };
  }

  function bestStack(c, rg) {
    var cands = {}, f = Math.max(1000, K(c.ctc * c.minPct / 100));
    cands[c.basic] = 1;
    if (f < c.basic) {
      cands[f] = 1;
      for (var q = 1; q <= 4; q++) cands[K(f + (c.basic - f) * q / 5)] = 1;
    }
    var best = null;
    Object.keys(cands).map(Number).sort(function (a, b) { return b - a; }).forEach(function (B) {
      var st = stack(c, rg, B);
      if (st.s.special < 0) return;
      if (!best || st.t.tax < best.t.tax || (st.t.tax === best.t.tax && st.t.inHand > best.t.inHand)) best = st;
    });
    return best || stack(c, rg, c.basic);
  }

  var rupee = function (n) { return TB.inr ? TB.inr(Math.round(n), true) : "₹" + Math.round(n).toLocaleString("en-IN"); };
  var fyEnd = function (year) { return "20" + year.slice(5) + "-03-31"; };

  var DOCS = {
    hra: ["Rent receipts or rent agreement", "Landlord’s PAN if rent is over ₹1 lakh a year", "Your HRA declaration to payroll"],
    food: ["Meal card or voucher statement from the provider"],
    phone: ["Phone and internet bills in your name or paid by you"],
    gifts: ["Voucher records; gifts in kind, never cash"],
    lta: ["Tickets or fare receipts for the trip", "Your LTA claim form to payroll"],
    edu: ["School fee receipts, or a hostel certificate and fee receipts"],
    car: ["Lease agreement and the employer’s car policy", "Log of official and private use"],
    nps: ["Your PRAN and the employer’s NPS contribution schedule", "Written ask to HR to route part of pay to NPS"],
    basic: ["Your offer letter and the revised salary structure"]
  };
  var HOW = {
    hra: "Ask HR to size HRA to the tax-free amount for your rent and put the rest in special allowance. HRA above that is taxed like any other pay.",
    food: "Ask HR for a meal-card component up to the limit. It is tax-free only for meals you actually have, so size it to what you would spend.",
    phone: "Ask for a reimbursement head and submit bills each month or quarter. Unclaimed bills are lost pay.",
    gifts: "Ask whether the employer runs gift vouchers. Under ₹15,000 in the year, in kind or vouchers, not cash. We have not confirmed the exact conditions at the source; check with HR.",
    lta: "Claim only for a family trip in India you will really take, with tickets. Old regime only.",
    edu: "Ask HR to add the allowance to your structure and give fee or hostel receipts. Old regime only.",
    car: "Only if you want the car. You are taxed on a flat value, not on the lease, so a lease above that value cuts taxable pay. Ask the employer about its policy and fuel and driver terms.",
    nps: "Ask HR to route part of your pay as an employer contribution to your NPS account. It is locked until 60, so size it to what you can lock away.",
    basic: "A lower basic means a lower PF, gratuity and employer NPS limit, but more flexible pay. Many employers fix a floor; the labour codes also push towards a basic of about half of pay."
  };

  function run(inp) {
    var c = norm(inp);
    if (!c.ctc) return { v: 1, empty: true, saving: 0, headline: "", actions: [] };
    var out = { v: 1, at: c.today, year: c.year, hedges: [] };
    var cur = {}, opt = {}, alone = {}, order = ["new", "old"];
    order.forEach(function (rg) {
      cur[rg] = ev(c, c.cur, rg);
      opt[rg] = bestStack(c, rg);
      alone[rg] = {};
      LEVERS.forEach(function (L) {
        var n = applyLever(c, L, c.cur, rg);
        alone[rg][L.k] = n ? cur[rg].tax - ev(c, n, rg).tax : 0;
      });
      // Basic on its own: move to the lowest allowed basic and change nothing else.
      var f = Math.max(1000, K(c.ctc * c.minPct / 100));
      alone[rg].basic = f < c.basic ? cur[rg].tax - ev(c, rebase(c, c.cur, f), rg).tax : 0;
    });
    var curTax = { "new": cur["new"].tax, old: cur.old.tax }, optTax = { "new": opt["new"].t.tax, old: opt.old.t.tax };
    var curBasis = c.regime === "best" ? (curTax.old < curTax["new"] ? "old" : "new") : c.regime;
    var basis = c.regime === "best" ? (optTax.old < optTax["new"] ? "old" : "new") : c.regime;
    // The actions are the levers in the plan's regime (what each adds in the stack), a basic-pay change when the plan needs one, and a regime
    // switch when the plan is in the other regime. Their rupees add up to the headline, which is tax now in your current regime less tax in the plan.
    var w = opt[basis], acts = [], gainBasis = curTax[basis] - optTax[basis];
    var sumMarg = function (m) { return Object.keys(m).reduce(function (a, k) { return a + (m[k] || 0); }, 0); };
    var rows = LEVERS.concat([{ k: "basic", name: "Basic pay share" }]);
    rows.forEach(function (L) {
      var g;
      if (L.k === "basic") { if (w.basic >= c.basic) return; g = gainBasis - sumMarg(w.marg); }
      else { g = w.marg[L.k]; if (!(g > 0)) return; }
      var s = w.s, amt = L.k === "basic" ? w.basic : s[L.k];
      var title = L.k === "basic" ? "Set basic pay at " + rupee(w.basic) + " a year (" + K(100 * w.basic / c.ctc) + "% of CTC)" : "Ask HR for " + L.name.toLowerCase().replace("employer nps", "employer NPS").replace("hra", "HRA").replace("phone and internet reimbursement", "a phone and internet reimbursement") + " of " + rupee(amt) + " a year";
      if (L.k === "hra") title = "Size HRA to " + rupee(amt) + " a year for your rent";
      var how = HOW[L.k] || "";
      if (L.k === "basic" && K(g) < 0) how = "On its own this change costs about " + rupee(-g) + " more tax, but the other actions need the room it makes (for example the employer NPS limit). It is counted in the total. " + how;
      acts.push({ id: L.k === "nps" ? "enps" : L.k, title: title, rupees: K(g), by: L.k === "lta" || L.k === "hra" ? fyEnd(c.year) : "", docs: DOCS[L.k] || [], how: how, prereq: L.k === "basic" && K(g) < 0 });
    });
    acts.sort(function (a, b) { return (b.prereq ? 1e12 : b.rupees) - (a.prereq ? 1e12 : a.rupees); });
    if (basis !== curBasis) {
      acts.push({ id: "regime", title: "Declare the " + (basis === "old" ? "old" : "new") + " regime to payroll", rupees: K(curTax[curBasis] - curTax[basis]), by: "", docs: ["Your regime declaration to payroll"],
        how: "On today’s structure the " + basis + " regime costs " + rupee(curTax[basis] - curTax[curBasis]) + " more than the " + curBasis + " regime; after the actions above it is the cheaper one. The figure here is that cost, counted in the total. You can still switch when you file the return." });
    }
    var saving = acts.reduce(function (t, a) { return t + a.rupees; }, 0);
    var winNote = c.regime === "best" ? (optTax["new"] === optTax.old ? "Both regimes give the same tax after restructuring." :
      "After restructuring, the " + basis + " regime wins by " + rupee(Math.abs(optTax.old - optTax["new"])) + " a year.") : "";
    out.saving = saving;
    out.headline = saving > 0 ? "Restructuring your pay could cut your tax by about " + rupee(saving) + " a year in the " + basis + " regime."
      : "No pay restructuring cuts your tax further in the " + (c.regime === "best" ? basis : c.regime) + " regime.";
    out.actions = acts;
    out.ctc = c.ctc; out.currentStruct = c.cur; out.mismatch = c.mismatch;
    out.regimeWin = basis; out.curBasis = curBasis; out.winNote = winNote;
    out.cur = cur; out.opt = opt; out.alone = alone; out.curTax = curTax; out.optTax = optTax;
    out.levers = LEVERS.map(function (L) { return { k: L.k, name: L.name, reg: L.reg, limit: L.limit }; }).concat([{ k: "basic", name: "Lower basic pay share", reg: "both",
      limit: "Down to your floor of " + c.minPct + "% of CTC; lowers PF, gratuity, HRA and NPS limits" }]);
    out.hedges = [
      "Gift vouchers, the phone reimbursement and the car valuation depend on your employer’s policy; we have not confirmed each at the source.",
      "The meal card and phone reimbursement are counted as tax-free in both regimes: this site’s reading of rule 15 (perquisite valuation), which section 202 does not switch off; LTA in the old regime only.",
      "The labour-code basic floor is not read from the Act here: the " + c.minPct + "% floor is your own input.",
      "Employer NPS up to 10% of basic in the old regime is for private employers; government employers can reach 14%."
    ];
    if (c.ptCapped) out.hedges.push("Professional tax is at most ₹2,500 a year, so we counted ₹2,500.");
    if (c.mismatch) out.hedges.push("The special allowance you entered differs from CTC less the other parts by " + rupee(Math.abs(c.mismatch)) + "; we used the remainder of CTC.");
    out.sensitivity = [40, 45, 50, 55, 60].map(function (pc) {
      var B = K(c.ctc * pc / 100), r = { pc: pc, basic: B };
      order.forEach(function (rg) { var st = stack(c, rg, B); r[rg] = { tax: st.t.tax, inHandM: st.t.inHandM, retire: st.t.retire, special: st.s.special }; });
      return r;
    });
    return out;
  }

  P.restructure = run;
  P.restructure.lim = lim;
  P.restructure.ev = function (inp, s, rg) { return ev(norm(inp), s, rg); };
})();

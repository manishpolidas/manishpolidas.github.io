/* Track your tax plan through the year: the engine. TB.pro.track(input) takes the saved plan (tb-pro fields and each saved part's actions in
   input.parts) and what you have paid so far, and returns, item by item, on track / behind / ahead, the rupee gap, the tax that gap costs, the
   catch-up amount to 31 March, a TDS check, and the year-end rescue options. Every tax figure comes from TB.tax.compute. Pure: no page, no storage. */
(function () {
  var TB = window.TB, pro = (TB.pro = TB.pro || {}), L = TB.tax.L, R = Math.round;
  var n = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var given = function (x) { return x !== "" && x != null && isFinite(+x) && String(x).trim() !== ""; };
  var M = function (x) { return TB.inr(R(x), true); };
  var clamp = function (x, a, b) { return Math.max(a, Math.min(b, x)); };

  // One row per thing that can be tracked. lump: paid in one or a few payments (judged late only from January); monthly: paid across the year.
  var ROWS = [
    { key: "c80", label: "80C investments (PPF, ELSS, tax-saver FD, life cover, tuition fees)", kind: "lump", docs: ["Payment receipts or fund statements", "Premium receipts for life cover"] },
    { key: "prin", label: "Home-loan principal (counts inside the 80C limit)", kind: "monthly", docs: ["Lender’s provisional certificate showing principal and interest"] },
    { key: "d80s", label: "Health premium for you, spouse and children (80D)", kind: "lump", docs: ["Premium receipt", "Policy schedule", "Proof of a non-cash payment"] },
    { key: "d80p", label: "Health premium for your parents (80D)", kind: "lump", docs: ["Premium receipt paid by bank transfer or card", "Parents’ policy schedule"] },
    { key: "nps", label: "Your own NPS, 80CCD(1B)", kind: "lump", docs: ["NPS contribution statement (PRAN)"] },
    { key: "home", label: "Home-loan interest (section 24(b), a home you live in)", kind: "monthly", docs: ["Lender’s interest certificate"] },
    { key: "rent", label: "Rent paid (for the HRA exemption)", kind: "monthly", docs: ["Rent receipts or bank transfers", "Landlord PAN if rent is over ₹1 lakh a year"] }
  ];
  var LEVER = { ppf: "c80", elss: "c80", fd: "c80", ssy: "c80", vpf: "c80", life: "c80", nsc: "c80", nps1b: "nps", nps: "nps", d80self: "d80s", d80s: "d80s", d80par: "d80p", d80p: "d80p" };
  var PLAN_PARTS = ["restructure", "monthly", "family", "invest", "income", "events", "retire"];
  pro.trackRows = ROWS;

  // The year's start: month index 0 = April. asOf is an ISO date; outside the tax year it clamps to 0 or 12.
  function monthsFrom(asOf, year) {
    var y0 = parseInt(year, 10), d = asOf ? new Date(asOf + "T12:00:00") : new Date();
    if (isNaN(d)) return 0;
    var idx = (d.getFullYear() - y0) * 12 + d.getMonth() - 3;
    return clamp(idx, 0, 12);
  }

  function norm(v) {
    v = v || {};
    var o = {}, year = v.year || (TB.year ? TB.year() : TB.tax.YEAR);
    ["ctc", "basic", "hra", "epfEr", "enps", "gratuity", "epf", "rent", "age", "d80self", "d80par", "c80", "nps1b", "homeInt", "homePrin", "gross", "trkTds"].forEach(function (k) { o[k] = n(v[k]); });
    if (o.ctc && TB.pro.fill) { var f = TB.pro.fill(v, year); o.basic = f.basic; o.hra = f.hra; o.epfEr = f.epfEr; o.epf = f.epf; }
    o.year = year;
    o.sal = o.ctc ? Math.max(0, o.ctc - o.epfEr - o.gratuity) : o.gross;
    // LTA, meal card and phone inside CTC: the meal card and phone come off salary in both regimes, LTA in the old regime only
    // (TB.pro.allow, the reading every pro page shares, pro-common.js). salT is the salary the tax is worked on.
    o.al = TB.pro.allow ? TB.pro.allow(v) : { lta: 0, both: 0 };
    o.salT = Math.max(0, o.sal - o.al.both);
    o.metro = v.city !== "other";
    o.age = o.age || 35; o.parSenior = !!v.parSenior;
    o.regime = v.regime === "old" || v.regime === "new" ? v.regime : "best";
    o.months = given(v.trkMonths) ? clamp(Math.round(+v.trkMonths), 0, 12) : monthsFrom(v.asOf, year);
    o.tdsGiven = given(v.trkTds);
    o.rescueOn = !!v.trkRescue;
    o.paid = {}; o.proof = {};
    ROWS.forEach(function (r) {
      var c = r.key.charAt(0).toUpperCase() + r.key.slice(1);
      o.paid[r.key] = n(v["trkPaid" + c]); o.proof[r.key] = v["trkProof" + c] === true || v["trkProof" + c] === "yes";
    });
    o.done = String(v.trkDone || "").split(",").filter(Boolean);
    o.asOf = v.asOf || "";
    o.parts = v.parts || {};
    return o;
  }

  // Amounts the saved plan adds on top of what is declared. The same lever on two pages counts once (the larger figure).
  function fromParts(parts) {
    var add = { c80: {}, nps: {}, d80s: {}, d80p: {} }, tasks = {}, seen = 0;
    PLAN_PARTS.forEach(function (p) {
      var r = parts[p];
      if (!r || !Array.isArray(r.actions)) return;
      seen++;
      r.actions.forEach(function (a) {
        if (!a || !a.id) return;
        var id = String(a.id).replace(/^invest-/, ""), g = LEVER[id], m = /₹\s?([\d,]+(?:\.\d+)?)/.exec(a.title || "");
        // only an action that saves tax in the saved plan's regime becomes a target: one worth ₹0 there (an old-regime item in a
        // new-regime plan, or anything once tax is ₹0) is money spent for nothing, so it is not imported
        if (g && m && +a.rupees > 0 && /^(put|top up|add|pay|invest|raise|increase)/i.test(a.title || "")) {
          var amt = Math.round(parseFloat(m[1].replace(/,/g, "")));
          if (amt > 0) add[g][id] = Math.max(add[g][id] || 0, amt);
        }
        if (a.by && !tasks[a.id]) tasks[a.id] = { id: String(a.id), title: a.title || a.id, by: a.by, part: p, rupees: a.rupees > 0 ? R(a.rupees) : 0 };
      });
    });
    var sum = function (o) { return Object.keys(o).reduce(function (s, k) { return s + o[k]; }, 0); };
    return { add: { c80: sum(add.c80), nps: sum(add.nps), d80s: sum(add.d80s), d80p: sum(add.d80p) }, levers: add, tasks: Object.keys(tasks).map(function (k) { return tasks[k]; }), parts: seen };
  }

  // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of basic,
  // inside the 80C limit, so it also uses up 80C room.
  function npsSplit(o, nps, items) { return TB.tax.npsOwn(nps || 0, L.enpsOld * o.basic, items); }

  // Tax in one regime for the amounts in a (what is claimed on each row).
  function taxIn(o, reg, a) {
    a = a || {};
    var enpsCap = (reg === "new" ? L.enpsNew : L.enpsOld) * o.basic, en = Math.min(o.enps, enpsCap + (a.enpsX || 0));
    if (reg === "new") return TB.tax.compute({ regime: "new", year: o.year, age: o.age, salary: Math.max(0, o.salT - en) });
    var hraEx = o.rent > 0 && o.hra > 0 ? Math.max(0, Math.min(o.hra, (a.rent || 0) - 0.1 * o.basic, (o.metro ? 0.5 : 0.4) * o.basic)) : 0;
    var sp = npsSplit(o, a.nps, o.epf + (a.c80 || 0) + (a.prin || 0)), c80 = sp.c80;
    var d80 = Math.min(a.d80s || 0, o.age >= 60 ? L.d80Senior : L.d80) + Math.min(a.d80p || 0, o.parSenior ? L.d80Senior : L.d80);
    var intr = Math.min(a.home || 0, L.home24b), nps = sp.b1;
    return TB.tax.compute({ regime: "old", year: o.year, age: o.age, salary: Math.max(0, o.salT - en - hraEx - o.al.lta), hp: intr > 0 ? -intr : 0, dedOld: c80 + d80 + nps });
  }
  // The room each row has left in the old regime, given what is claimed in a.
  function room(o, a) {
    return { c80: Math.max(0, L.c80 - o.epf - (a.c80 || 0) - (a.prin || 0) - npsSplit(o, a.nps, 0).ccd1), nps: Math.max(0, L.nps1b - (a.nps || 0)),
      d80s: Math.max(0, (o.age >= 60 ? L.d80Senior : L.d80) - (a.d80s || 0)), d80p: Math.max(0, (o.parSenior ? L.d80Senior : L.d80) - (a.d80p || 0)) };
  }

  var OPTS = [
    { id: "elss", name: "ELSS fund (80C)", g: "c80", lock: "3 years", lockN: 3, keeps: "Yes, locked for 3 years", note: "Market risk: the value can fall. Gains above ₹1.25 lakh a year are taxed when sold." },
    { id: "fd", name: "5-year tax-saver FD (80C)", g: "c80", lock: "5 years, no early exit", lockN: 5, keeps: "Yes, locked for 5 years", note: "Interest is taxed at your slab rate every year." },
    { id: "ppf", name: "PPF (80C)", g: "c80", lock: "15 years; part-withdrawals from year 7", lockN: 15, keeps: "Yes, locked long", note: "At most ₹1.5 lakh a year in PPF; deposits made by the 5th of the month earn that month’s interest.", cap: 150000 },
    { id: "nps1b", name: "Your own NPS, 80CCD(1B)", g: "nps", lock: "Until age 60; limited early exit", lockN: 30, keeps: "Yes, locked until 60", note: "Extra ₹50,000 on top of 80C. Part of the corpus is taxed when you take it." },
    { id: "d80s", name: "Health premium for you and your family (80D)", g: "d80s", lock: "None, but the premium is spent", lockN: 1, keeps: "No: the premium is a cost, you get cover", note: "Buy it only if you need the cover. A cash payment does not count, except up to ₹5,000 for a preventive check-up." },
    { id: "d80p", name: "Health premium for your parents (80D)", g: "d80p", lock: "None, but the premium is spent", lockN: 1, keeps: "No: the premium is a cost, you get cover", note: "Pay by bank transfer or card, not cash." }
  ];

  pro.track = function (input) {
    var o = norm(input);
    if (!o.sal) return { empty: true, noPay: true };
    var P = fromParts(o.parts), reg0 = o.regime;
    // Planned amount per row = what you declared + what your saved plan adds, never past the limit that row sits under.
    var plan = { c80: o.c80 + P.add.c80, prin: o.homePrin, d80s: o.d80self + P.add.d80s, d80p: o.d80par + P.add.d80p, nps: o.nps1b + P.add.nps, home: Math.min(o.homeInt, L.home24b), rent: o.rent };
    var room0 = Math.max(0, L.c80 - o.epf - o.homePrin);
    plan.c80 = Math.min(plan.c80, room0);
    plan.d80s = Math.min(plan.d80s, o.age >= 60 ? L.d80Senior : L.d80); plan.d80p = Math.min(plan.d80p, o.parSenior ? L.d80Senior : L.d80);
    // Own NPS: ₹50,000 under 80CCD(1B), and more only as far as 80CCD(1) has room (10% of basic, inside what 80C leaves).
    plan.nps = Math.min(plan.nps, L.nps1b + Math.min(L.enpsOld * o.basic, Math.max(0, room0 - plan.c80)));
    var hasPlan = ROWS.some(function (r) { return plan[r.key] > 0; });
    var tasks = P.tasks.map(function (t) { return Object.assign({}, t, { done: o.done.indexOf(t.id) >= 0, overdue: !!o.asOf && o.done.indexOf(t.id) < 0 && t.by < o.asOf }); });
    var res = { empty: false, year: o.year, months: o.months, parts: P.parts, hasPlan: hasPlan, tasks: tasks, plan: plan, noPlan: !hasPlan && !P.parts };
    var nwP = taxIn(o, "new", {}), odP = taxIn(o, "old", plan);
    var best = odP.total < nwP.total ? "old" : "new", reg = reg0 === "best" ? best : reg0;
    res.regime = reg; res.regimeBest = best; res.taxNewPlan = nwP.total; res.taxOldPlan = odP.total;
    var rem = 12 - o.months, m = o.months;
    var pace = function (r) { return r.kind === "monthly" ? plan[r.key] * m / 12 : (m >= 9 ? plan[r.key] : 0); };
    var projEnd = function (r) {
      var p = o.paid[r.key];
      if (r.kind === "lump" || m === 0) return p;
      return p >= plan[r.key] ? p : Math.min(plan[r.key], p / m * 12);
    };
    var proj = {}, empl = {};
    ROWS.forEach(function (r) { proj[r.key] = projEnd(r); empl[r.key] = o.proof[r.key] ? proj[r.key] : 0; });
    var tPlan = taxIn(o, reg, plan).total, tProj = taxIn(o, reg, proj).total, tEmpl = taxIn(o, reg, empl).total;
    res.taxPlan = tPlan; res.taxProj = tProj; res.taxEmployer = tEmpl;
    res.rows = [];
    ROWS.forEach(function (r) {
      var pl = R(plan[r.key]);
      if (pl <= 0) return;
      var paid = R(o.paid[r.key]), exp = R(pace(r)), end = R(proj[r.key]), need = Math.max(0, pl - paid), st;
      if (paid >= pl) st = "done";
      else if (r.kind === "monthly") st = paid >= exp * 1.1 ? "ahead" : paid >= exp * 0.9 ? "on track" : "behind";
      else st = m >= 9 ? "behind" : paid > 0 && paid >= pl * m / 12 * 1.1 ? "ahead" : "not due yet";
      var gapNow = r.kind === "monthly" ? Math.max(0, exp - paid) : (m >= 9 ? need : 0);
      var rest = Object.assign({}, plan); rest[r.key] = end;
      var cost = reg === "old" ? Math.max(0, tProjWith(rest) - tPlan) : 0;
      var row = { key: r.key, label: r.label, kind: r.kind, planned: pl, paid: paid, expected: exp, status: st, gapNow: R(gapNow), yearGap: Math.max(0, pl - end), taxCost: R(cost),
        need: need, perMonth: rem > 0 ? Math.ceil(need / rem) : need, proof: o.proof[r.key], docs: r.docs,
        declared: r.key === "c80" ? o.c80 : r.key === "prin" ? o.homePrin : r.key === "d80s" ? o.d80self : r.key === "d80p" ? o.d80par : r.key === "nps" ? o.nps1b : r.key === "home" ? o.homeInt : o.rent };
      row.fromPlan = r.key === "c80" || r.key === "d80s" || r.key === "d80p" || r.key === "nps" ? Math.max(0, pl - row.declared) : 0;
      res.rows.push(row);
    });
    function tProjWith(a) { return taxIn(o, reg, a).total; }
    // Tax a row's own shortfall costs: everything else at plan, only this row short.
    res.rows.forEach(function (row) { row.taxIfNone = reg === "old" ? Math.max(0, tProjWith(Object.assign({}, plan, (function () { var x = {}; x[row.key] = o.paid[row.key]; return x; })())) - tPlan) : 0; });
    // In the new regime these items do not cut tax, so a gap is shown but does not count as being behind the tax plan.
    if (reg !== "old") res.rows.forEach(function (r) { if (r.status === "behind") { r.status = "no tax effect"; r.noTax = true; } });
    res.behind = res.rows.filter(function (r) { return r.status === "behind"; });
    res.behindBy = res.behind.reduce(function (s, r) { return s + Math.max(0, r.planned - r.paid); }, 0);
    res.taxRecovered = tProj - tPlan;   // signed: negative means you are ahead of the plan
    res.regimeNote = reg === "new" ? "In the new regime these deductions do not cut tax, so a gap costs nothing in tax. Only employer NPS and the standard deduction count." : "";

    // Proofs: payroll counts only what it has seen.
    res.proofRows = res.rows.filter(function (r) { return !r.proof && o.paid[r.key] > 0; }).map(function (r) { return r.label; });
    res.proofExtraTds = reg === "old" ? Math.max(0, tEmpl - tProj) : 0;

    // TDS check
    var td = { given: o.tdsGiven, so: R(o.trkTds), months: m, rem: rem, projected: tProj, employer: tEmpl, level: "none", msgs: [] };
    if (o.tdsGiven && m > 0) {
      td.run = R(o.trkTds / m);
      td.left = tEmpl - o.trkTds;
      td.perMonth = rem > 0 ? Math.max(0, R(td.left / rem)) : 0;
      td.atPace = R(o.trkTds + td.run * rem);
      var ex = td.atPace - tProj;
      if (rem > 0 && td.perMonth > td.run * 1.3 && td.perMonth - td.run >= 1000) { td.level = "jump"; td.msgs.push("Your TDS may rise from about " + M(td.run) + " a month to about " + M(td.perMonth) + " a month for the last " + rem + " months. Check with payroll before the proof deadline."); }
      if (ex >= Math.max(5000, 0.05 * tProj)) { td.level = td.level === "jump" ? "jump" : "refund"; td.refund = R(ex); td.msgs.push("At the pace so far you would have about " + M(ex) + " more TDS deducted than the tax you owe. That comes back as a refund when you file, not during the year."); }
      else if (rem > 0 && td.atPace < tEmpl - Math.max(2000, 0.03 * tEmpl) && td.level === "none") { td.level = "short"; td.short = R(tEmpl - td.atPace); td.msgs.push("At the pace so far, TDS would fall about " + M(tEmpl - td.atPace) + " short of the tax payroll should be collecting, which is why the monthly cut is expected to rise."); }
      if (rem === 0) td.msgs.push("The year’s pay is done. TDS " + M(o.trkTds) + " against tax of about " + M(tProj) + (o.trkTds > tProj ? ": a refund of about " + M(o.trkTds - tProj) + " is likely." : o.trkTds < tProj ? ": about " + M(tProj - o.trkTds) + " is left to pay when you file." : "."));
      if (!td.msgs.length) td.msgs.push("Your TDS is in line with the tax you are on course to owe.");
    } else td.msgs.push(m === 0 ? "No salary month has passed yet, so there is no TDS to check." : "Enter the TDS deducted so far (the year-to-date figure on your latest payslip) to see what is expected for the remaining months.");
    res.tds = td;

    // Year-end rescue
    res.rescueOn = o.rescueOn || m >= 9; res.rescueAuto = m >= 9 && !o.rescueOn;
    var opts = [];
    if (reg === "old") {
      var base = {}; ROWS.forEach(function (r) { base[r.key] = o.paid[r.key]; });
      var rm = room(o, base), t0 = taxIn(o, "old", base).total;
      OPTS.forEach(function (op) {
        var rr = Math.min(rm[op.g], op.cap || Infinity);
        if (rr <= 0) return;
        var a = Object.assign({}, base); a[op.g === "c80" ? "c80" : op.g] = (base[op.g] || 0) + rr;
        var s = t0 - taxIn(o, "old", a).total;
        opts.push({ id: op.id, name: op.name, room: R(rr), saves: R(s), per100: rr ? Math.round(s / rr * 1000) / 10 : 0, lock: op.lock, lockN: op.lockN, keeps: op.keeps, note: op.note, group: op.g });
      });
      opts.sort(function (a, b) { return b.per100 - a.per100 || a.lockN - b.lockN; });
      // The 80C options draw on one room: only one fills it.
      res.rescueNote = "The three 80C options share one room of " + M(rm.c80) + " this year, so you cannot add their savings together. Each line shows the tax cut if you used the whole room on that option alone.";
      var allIn = Object.assign({}, base, { c80: (base.c80 || 0) + rm.c80, nps: (base.nps || 0) + rm.nps });
      res.rescueBest = taxIn(o, "old", allIn).total;
    } else {
      var rmE = Math.max(0, L.enpsNew * o.basic - o.enps);
      var part = rmE * (rem / 12);
      if (part > 0 && rem > 0) {
        var s2 = taxIn(o, "new", {}).total - TB.tax.compute({ regime: "new", year: o.year, age: o.age, salary: Math.max(0, o.salT - Math.min(o.enps + part, L.enpsNew * o.basic)) }).total;
        opts.push({ id: "enps", name: "Employer NPS through your salary (80CCD(2))", room: R(part), saves: R(s2), per100: part ? Math.round(s2 / part * 1000) / 10 : 0, lock: "Until age 60; limited early exit", lockN: 30, keeps: "Yes, locked until 60",
          note: "Only your employer can set this up, from a future payroll; pay already paid cannot be changed. The room shown is for the " + rem + " months left. Many employers do not offer it mid-year." });
      }
      res.rescueNote = "In the new regime almost every last-minute option is closed: 80C, 80D and NPS 80CCD(1B) do not apply. If the old regime would still win once you add them, you can pick the old regime when you file your return.";
      var allOld = Object.assign({}, plan, { c80: room0, nps: L.nps1b, d80s: o.age >= 60 ? L.d80Senior : L.d80 });
      res.rescueBest = taxIn(o, "old", allOld).total;
      res.rescueFlipTo = res.rescueBest < nwP.total ? R(nwP.total - res.rescueBest) : 0;
    }
    res.rescue = opts;
    res.taxNow = reg === "old" ? taxIn(o, "old", (function () { var b = {}; ROWS.forEach(function (r) { b[r.key] = o.paid[r.key]; }); return b; })()).total : nwP.total;

    // Result in the shared shape: the catch-up moves
    var FYEND = (parseInt(o.year, 10) + 1) + "-03-31", acts = [];
    res.behind.forEach(function (r) {
      acts.push({ id: "track-" + r.key, title: "Catch up on " + r.label.replace(/ \(.*$/, "") + ": " + M(r.need) + " more by 31 March", rupees: r.taxIfNone, by: FYEND, docs: r.docs,
        how: (rem > 0 ? "About " + M(r.perMonth) + " a month for " + rem + " months, or " + M(r.need) + " in one go. " : "Pay " + M(r.need) + " before 31 March. ") + "Leaving it costs about " + M(r.taxIfNone) + " in tax this year." });
    });
    if (res.rescueOn && reg === "old") opts.slice(0, 3).forEach(function (op) {
      acts.push({ id: "track-rescue-" + op.id, title: "Year-end option: " + op.name + " up to " + M(op.room), rupees: op.saves, by: FYEND, docs: ["Payment receipt dated on or before 31 March"], how: "Cuts tax by about " + M(op.saves) + " if you use the whole room. Lock-in: " + op.lock + "." });
    });
    if (res.proofRows.length) acts.push({ id: "track-proofs", title: "Give your employer proofs for " + res.proofRows.length + " item" + (res.proofRows.length > 1 ? "s" : ""), rupees: R(res.proofExtraTds), by: "", docs: ["Receipts and certificates for the items listed"], how: "Payroll counts only what it holds. Dates vary by employer: ask HR for the cut-off." });
    res.actions = acts;
    res.status = { onTrack: res.behind.length === 0 && td.level !== "short" && td.level !== "jump", behindBy: R(res.behindBy) };
    res.saving = R(res.taxRecovered);
    res.headline = !hasPlan && !P.parts ? "No plan saved yet" : res.behind.length ? res.behind.length + " item" + (res.behind.length > 1 ? "s are" : " is") + " behind, " + M(res.behindBy) + " short of your plan; catching up saves about " + M(Math.max(0, res.taxRecovered)) + " in tax" : "You are on track with your plan";
    if (res.status && !res.status.onTrack && !res.behind.length && (td.level === "short" || td.level === "jump")) res.headline += td.level === "short" ? ", but the tax deducted from your pay is running short of what you owe" : ", but the tax deducted from your pay may jump in the last months";
    return res;
  };
})();

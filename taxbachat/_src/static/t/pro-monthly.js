/* Month-by-month salary tax plan: the engine. TB.pro.monthly(input) returns the plan (no page needed), so the report page and the
   tests can call it. It spreads the year's tax over the months the way payroll does under section 392: each month the employer
   estimates the whole year's tax from the pay and declarations it knows, takes off the TDS already deducted and divides what is
   left by the months left. Every tax figure comes from TB.tax.compute (both regimes, rebate, surcharge, cess). */
(function () {
  var R = Math.round, L = TB.tax.L;
  TB.pro = TB.pro || {};
  var MON = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];
  var SHORT = ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"];
  var ADV = 10000;   // advance tax applies when the tax left after TDS is this much or more (the site's figure, see adv-core.js)
  var N = function (x) { x = +x; return x > 0 ? x : 0; };
  var M = function (x) { return TB.inr(R(x), true); };
  var clamp = function (x, a, b) { return Math.max(a, Math.min(b, x)); };

  function norm(i) {
    i = i || {};
    var year = i.year || TB.year(), y = parseInt(year, 10) || 2026;
    var emp = clamp(Math.round(N(i.monthsPaid) || 12), 1, 12), f = emp / 12;
    // A typed basic pay is used as typed, 0 included (then no HRA is exempt); only a blank field is filled in.
    var basicGiven = i.basic !== "" && i.basic != null, basic = N(i.basic);
    // CTC is the source of truth for pay: with a CTC, pay is CTC less employer PF, gratuity and the bonus (parts entered without the rest are
    // special allowance, which is still pay). A pay figure typed on this page, with no CTC behind it, is used as it is.
    var f0 = N(i.ctc) && TB.pro.fill ? TB.pro.fill(i, year) : null;
    var gross = N(i.gross) || (f0 ? f0.gross : 0);
    if (!basicGiven) basic = f0 ? f0.basic : R(gross * 0.4);
    var hraIn = f0 && !(i.hra !== "" && i.hra != null) ? f0.hra : N(i.hra);
    var epfIn = f0 && !(i.epf !== "" && i.epf != null) ? f0.epf : N(i.epf);
    var age = N(i.age) || 30;
    var c = {
      year: year, y: y, emp: emp, f: f, s: 12 - emp, gross: gross, basic: basic, age: age, bonus: N(i.bonus),
      bm: clamp(Math.round(N(i.bmonth) || 12), 1, 12) - 1, bknown: !!i.bonusKnown,
      dm: clamp(Math.round(N(i.declMonth) || 1), 1, 12) - 1,
      hra: hraIn, rent: N(i.rent), city: i.city === "other" ? "other" : "metro",
      epf: epfIn, enps: N(i.enps), lta: N(i.lta), c80: N(i.c80), nps1b: N(i.nps1b),
      d80self: N(i.d80self), d80par: N(i.d80par), parSenior: !!i.parSenior, homeInt: N(i.homeInt), homePrin: N(i.homePrin),
      other: N(i.other), otherTds: N(i.otherTds), prevSalary: N(i.prevSalary), prevTds: N(i.prevTds),
      regimeIn: i.regime === "old" || i.regime === "new" ? i.regime : "best", now: i.now
    };
    c.bmMoved = c.bonus > 0 && c.bm < c.s;   // a bonus month before the joining month is paid in the joining month
    c.bm = Math.max(c.bm, c.s);
    c.dm = Math.max(c.dm, c.s);
    c.hraEx = 0;
    if (c.hra && c.rent) {
      var fb = c.basic * f;
      c.hraEx = R(Math.min(c.hra * f, Math.max(0, c.rent * f - 0.1 * fb), fb * (c.city === "other" ? 0.4 : 0.5)));
    }
    c.epfN = c.epf * f;
    // LTA, meal card and phone inside CTC (TB.pro.allow, the reading every pro page shares, pro-common.js): the meal card and
    // phone come off salary in both regimes, for the months this employer pays; LTA comes off in the old regime with the declaration.
    c.al = TB.pro.allow ? TB.pro.allow({ lta: c.lta, food: N(i.food) * f, phone: N(i.phone) * f }, f) : { lta: c.lta, both: 0 };
    c.limSelf = c.age >= 60 ? L.d80Senior : L.d80;
    c.limPar = c.parSenior ? L.d80Senior : L.d80;
    c.enpsCap = function (rg) { return R(c.basic * f * (rg === "old" ? L.enpsOld : L.enpsNew)); };
    // Your own NPS over ₹50,000 counts under 80CCD(1), up to 10% of basic, inside the 80C limit (TB.tax.npsOwn).
    c.npsOwn = function (nps, items80) { return TB.tax.npsOwn(nps, c.basic * f * L.enpsOld, items80); };
    return c;
  }

  // The year's tax for a regime, given the pay the employer counts and whether the declaration is in. d overrides the declared items.
  function annual(c, rg, withBonus, declared, d, other) {
    d = d || {};
    var pick = function (k) { return d[k] != null ? d[k] : c[k]; };
    var salary = Math.max(0, c.prevSalary + c.gross * c.f + (withBonus ? c.bonus : 0) - c.al.both);
    var enps = Math.min(pick("enps"), c.enpsCap(rg));
    var o = { year: c.year, regime: rg, age: c.age, other: other || 0 };
    if (rg === "new") { o.salary = salary; o.dedNew = enps; return TB.tax.compute(o); }
    var ded = Math.min(L.c80, c.epfN) + enps;
    if (declared) {
      var sp = c.npsOwn(pick("nps1b"), c.epfN + pick("c80") + pick("homePrin"));
      ded = sp.c80 + sp.b1 + enps +
        Math.min(c.limSelf, pick("d80self")) + Math.min(c.limPar, pick("d80par"));
      salary -= Math.min(salary, c.hraEx + Math.min(c.al.lta, salary));
      o.hp = -N(pick("homeInt"));
    }
    o.salary = salary; o.dedOld = ded;
    return TB.tax.compute(o);
  }

  // Payroll's month-by-month TDS. declMonth is the index (0 = April) the declaration takes effect; bonus tax is taken in the month it is paid.
  function schedule(c, rg, declMonth) {
    var rows = [], cum = 0, monthly = c.gross / 12, pf = c.epf / 12, enps = Math.min(c.enps, c.enpsCap(rg)) / 12;
    for (var m = 0; m < 12; m++) {
      if (m < c.s) { rows.push({ m: m, label: MON[m], joined: false, gross: 0, pf: 0, tds: 0, inhand: 0, cum: R(cum) }); continue; }
      var r = 12 - m, declared = m >= declMonth, bonusMonth = c.bonus > 0 && m === c.bm;
      var withB = c.bonus > 0 && (c.bknown || m > c.bm);
      var tw = annual(c, rg, true, declared).total, tn = annual(c, rg, false, declared).total;
      var est = withB ? tw : tn, t, how;
      var left = est - cum - c.prevTds;
      t = left / r;
      how = "(" + M(est) + " tax − " + M(cum + c.prevTds) + " deducted) ÷ " + r + " month" + (r > 1 ? "s" : "");
      if (bonusMonth && !c.bknown) {
        t += tw - tn;
        how = "(" + M(tn) + " − " + M(cum + c.prevTds) + ") ÷ " + r + " + " + M(tw - tn) + " tax on the bonus";
      }
      t = Math.max(0, R(t));
      cum += t;
      var g = monthly + (bonusMonth ? c.bonus : 0);
      rows.push({ m: m, label: MON[m], joined: true, gross: R(g), pf: R(pf + enps), tds: t, inhand: R(g - pf - enps - t), cum: R(cum), how: how, bonus: bonusMonth, declare: m === declMonth && declMonth > c.s ? "declaration counts from here" : "" });
    }
    return { rows: rows, total: R(cum) };
  }

  function monthsToGo(c, at) {
    var iso = at, ym = +iso.slice(0, 4) * 12 + (+iso.slice(5, 7) - 1), start = c.y * 12 + 3;
    var idx = ym - start;   // 0 in April
    if (idx < 0) idx = 0;
    if (idx > 11) return 0;
    return 12 - Math.max(idx, c.s);
  }

  function monthly(input) {
    var c = norm(input), at = TB.todayIST(c.now), y = c.y, z = y + 1;
    if (!c.gross) return { v: 1, at: at, year: c.year, saving: 0, headline: "Enter your yearly salary to see the month-by-month plan.", actions: [], empty: true };

    // 1. Regime: the declared regime, or the cheaper one on the full year with everything declared.
    var fullOld = annual(c, "old", true, true), fullNew = annual(c, "new", true, true);
    var rg = c.regimeIn === "best" ? (fullOld.total < fullNew.total ? "old" : "new") : c.regimeIn;
    var sch = schedule(c, rg, rg === "old" ? c.dm : 0);
    var final = annual(c, rg, true, true), noBonus = annual(c, rg, false, true);
    var T0 = final.total;

    // 2. Timing: declare in April and invest monthly, or declare only at the January proofs after a lump sum in March.
    var jan = Math.max(9, c.s), apr = c.s;
    var A = schedule(c, rg, apr), B = schedule(c, rg, jan), sip = { applies: rg === "old", peakExtra: 0, peakMonth: "", rows: [] };
    if (sip.applies) {
      for (var m = c.s; m < 12; m++) {
        var ex = B.rows[m].cum - A.rows[m].cum;
        sip.rows.push({ label: MON[m], sip: A.rows[m].tds, lump: B.rows[m].tds, extra: ex });
        if (ex > sip.peakExtra) { sip.peakExtra = ex; sip.peakMonth = MON[m]; }
      }
    }
    sip.tdsAprilM = A.rows[Math.min(11, Math.max(c.s, 1))].tds;
    sip.tdsLumpM = B.rows[Math.min(11, Math.max(c.s, 1))].tds;

    // 3. Room left under each limit, the tax it saves, and the monthly amount to reach it by 31 March.
    var togo = monthsToGo(c, at), per = function (x) { return togo > 0 ? Math.ceil(x / togo / 100) * 100 : 0; };
    var inv = [], base = annual(c, rg, true, true).total, stackD = {}, prevT = base;
    var room80c = Math.max(0, L.c80 - c.epfN - c.c80 - c.homePrin - c.npsOwn(c.nps1b, 0).ccd1);
    var roomNps = Math.max(0, L.nps1b - c.nps1b), roomSelf = Math.max(0, c.limSelf - c.d80self), roomPar = Math.max(0, c.limPar - c.d80par);
    var roomEnps = Math.max(0, c.enpsCap(rg) - c.enps);
    var oldOnly = rg === "new";
    // Each item is added on top of the ones before it, so what the items save adds up to the total saving.
    function item(key, name, room, d, cite, how, risk, by, kind) {
      stackD[key] = d[key];
      var t = annual(c, rg, true, true, stackD).total, s = Math.max(0, prevT - t); prevT = t;
      inv.push({ key: key, name: name, room: R(room), saving: R(s), monthly: per(room), cite: cite, how: how, risk: risk, by: by, oldOnly: kind === "old" });
    }
    if (room80c > 0) item("c80", "80C: PPF, ELSS, tax-saving FD, life-insurance premium, tuition fees", room80c, { c80: c.c80 + room80c },
      "Section 80C limit " + M(L.c80) + " in all, with your PF and home-loan principal counted first", "Put it in monthly from April, or by 28 March at the latest.",
      "ELSS locks for 3 years, a tax-saving FD for 5, PPF for 15. Old regime only.", z + "-03-31", "old");
    if (roomNps > 0) item("nps1b", "Your own NPS, 80CCD(1B)", roomNps, { nps1b: c.nps1b + roomNps },
      "Extra " + M(L.nps1b) + " over and above the 80C limit", "Contribute through your NPS account before 31 March and keep the receipt.",
      "Locked until 60 apart from limited withdrawals; part of the corpus must buy an annuity. Old regime only.", z + "-03-31", "old");
    if (roomSelf > 0) item("d80self", "Health insurance for you, spouse and children, 80D", roomSelf, { d80self: c.d80self + roomSelf },
      "Up to " + M(c.limSelf) + " (" + M(L.d80Senior) + " if you or your spouse is 60 or older)", "Pay the premium by bank transfer or card before 31 March.",
      "Cash payments do not count (a small preventive check-up up to " + M(L.checkup) + " is the exception). Old regime only.", z + "-03-31", "old");
    if (roomPar > 0) item("d80par", "Health insurance for your parents, 80D", roomPar, { d80par: c.d80par + roomPar },
      "Up to " + M(c.limPar) + (c.parSenior ? " (a parent is 60 or older)" : "; " + M(L.d80Senior) + " if a parent is 60 or older"), "Pay in your own name by bank transfer before 31 March.",
      "Keep the insurer’s receipt and your parent’s age proof. Old regime only.", z + "-03-31", "old");
    if (roomEnps > 0) item("enps", "Employer’s NPS, 80CCD(2)", roomEnps, { enps: c.enps + roomEnps },
      "Up to " + Math.round((rg === "old" ? L.enpsOld : L.enpsNew) * 100) + "% of basic pay and DA: " + M(c.enpsCap(rg)), "Ask payroll to carve it out of your CTC; it works from the month they start it.",
      "Needs your employer to offer it and your pay to be restructured; the money is locked in NPS. Works in both regimes.", z + "-03-31", "both");
    var saving = inv.reduce(function (t, x) { return t + x.saving; }, 0);

    // 4. Advance tax: other income (interest, rent, freelance) is not in payroll's TDS.
    var adv = { needed: false, net: 0, rows: [], reason: "" };
    if (c.other > 0) {
      var withOther = annual(c, rg, true, true, null, c.other).total, extra = Math.max(0, withOther - T0), net = Math.max(0, extra - c.otherTds);
      adv.extra = extra; adv.net = net;
      if (c.age >= 60) adv.reason = "Residents aged 60 or more with no business income do not pay advance tax. Pay any balance when you file.";
      else if (net < ADV) adv.reason = "Tax on your other income after TDS is " + M(net) + ", under " + M(ADV) + ", so advance tax is not due. Pay any balance when you file.";
      else {
        adv.needed = true;
        [["06-15", 0.15, y], ["09-15", 0.45, y], ["12-15", 0.75, y], ["03-15", 1, z]].forEach(function (p) {
          var iso = p[2] + "-" + p[0], cumAmt = R(net * p[1]);
          adv.rows.push({ iso: iso, pct: p[1], cum: cumAmt, daysLeft: TB.daysLeft(iso, c.now) });
        });
        adv.rows.forEach(function (r, k) { r.pay = r.cum - (k ? adv.rows[k - 1].cum : 0); });
      }
    }

    // 5. Key dates, for the calendar and the next action.
    var ev = [
      { iso: y + "-04-30", slug: "pro-monthly-tax-plan", name: "Give your employer your regime and investment declaration (reminder; your employer sets its own date)", line: "Tell payroll your regime and planned investments so TDS starts on the right figure." },
      { iso: z + "-01-15", slug: "pro-monthly-tax-plan", name: "Send investment proofs to payroll (reminder; your employer sets its own date)", line: "Usually asked for in January and February. Unproven items are taxed in the last months." },
      { iso: z + "-03-31", slug: "pro-monthly-tax-plan", name: "80C, NPS and 80D investments must be made by this date", line: "Money paid after 31 March counts for the next tax year." }
    ];
    adv.rows.forEach(function (r) { ev.push({ iso: r.iso, slug: "pro-monthly-tax-plan", name: "Advance tax " + M(r.pay) + " (" + Math.round(r.pct * 100) + "% of the year's in all)", line: "Pay " + M(r.pay) + " of advance tax through e-Pay Tax; " + M(r.cum) + " in all by this date." }); });
    ev.push({ iso: z + "-06-15", slug: "pro-monthly-tax-plan", name: "Form 16 from your employer expected (mid-June)", line: "Check it against your AIS before you file. From tax year 2026-27 the certificate may be called Form 130." });
    ev.push({ iso: z + "-07-31", slug: "pro-monthly-tax-plan", name: "Income tax return due (no business income)", line: "File by this date to keep the choice of the old regime." });
    ev.sort(function (a, b) { return a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : 0; });
    ev.forEach(function (e) { e.days = TB.daysLeft(e.iso, c.now); });
    var next = null;
    for (var k = 0; k < ev.length; k++) if (ev[k].days >= 0) { next = ev[k]; break; }

    // 6. The shared result: actions ranked by rupees saved. Only items that cut tax in the regime used become "Put ₹X" actions:
    // in the new regime 80C, own NPS and 80D save nothing (oldOnly), and once tax is ₹0 nothing does, employer NPS included.
    // They stay in the investment calendar (invest) with their ₹0, so the page can still show them.
    var actions = inv.filter(function (x) { return x.room > 0 && x.saving > 0 && !(oldOnly && x.oldOnly); }).map(function (x) {
      return { id: x.key, title: "Put " + M(x.room) + " into " + x.name.split(":")[0].replace(/, 80.*/, ""), rupees: x.saving, by: x.by, docs: ["Payment receipt or statement"], how: x.monthly ? x.cite + ". About " + M(x.monthly) + " a month to 31 March." : x.cite + "." };
    });
    actions.sort(function (a, b) { return b.rupees - a.rupees; });
    var declLate = (y + "-04-30") < at;
    if (rg === "old") actions.push({ id: "decl-early", title: "Give payroll your declaration early", rupees: 0, by: declLate ? "" : y + "-04-30", docs: ["Declaration form (Form 124, earlier Form 12BB)", "Rent receipts, landlord PAN if rent is over ₹1 lakh a year"], how: (declLate ? "If you have not yet, give it now. " : "") + "Declared in April, monthly TDS is lower from the start; declared only at the January proofs, you could carry up to " + M(sip.peakExtra) + " of extra TDS." });
    actions.push({ id: "proofs", title: "Send proofs when payroll asks", rupees: 0, by: z + "-01-31", docs: ["Premium receipts, PPF/ELSS statements, NPS receipt, rent receipts"], how: "Unproven items are added back and tax is cut from the last months’ pay." });
    adv.rows.forEach(function (r) { actions.push({ id: "adv-" + r.iso, title: "Pay advance tax " + M(r.pay), rupees: 0, by: r.iso, docs: ["e-Pay Tax challan"], how: "Cumulative " + M(r.cum) + " by this date, on your other income." }); });
    actions.push({ id: "form16", title: "Check Form 16 and file your return", rupees: 0, by: z + "-07-31", docs: ["Form 16 (mid-June)", "AIS"], how: "File by 31 July to keep the choice of regime and claim any over-deducted TDS back." });
    var headline = saving > 0 ?
      "Filling the unused room under 80C, NPS, 80D and employer NPS could cut your tax for " + c.year + " by about " + M(saving) + ", and your monthly TDS by about " + M(R(saving / Math.max(1, 12 - c.s))) + "." :
      (rg === "new" ? "In the new regime few deductions count, so your TDS follows your pay: about " + M(sch.total) + " over the year." : "You have used the limits we can see; your TDS for the year is about " + M(sch.total) + ".");

    // 7. How it is worked out.
    var work = [
      ["Pay counted for the year", c.emp < 12 ? "Monthly pay " + M(c.gross / 12) + " × " + c.emp + " months with this employer" + (c.prevSalary ? " + " + M(c.prevSalary) + " from your earlier employer" : "") + (c.bonus ? " + bonus " + M(c.bonus) : "") : M(c.gross) + (c.bonus ? " + bonus " + M(c.bonus) : "") + (c.prevSalary ? " + " + M(c.prevSalary) + " from your earlier employer" : ""), R(c.prevSalary + c.gross * c.f + c.bonus)],
      ["Regime used", c.regimeIn === "best" ? "Cheaper of the two: old " + M(fullOld.total) + " against new " + M(fullNew.total) + " with everything declared" : "As you chose", rg === "old" ? fullOld.total : fullNew.total],
      ["Tax for the year with the declaration", "TB.tax.compute: slabs, rebate, surcharge and 4% cess; standard deduction taken automatically", T0],
      ["Tax before any declaration", "Only the standard deduction, your PF and employer NPS count (old regime)", annual(c, rg, true, false).total],
      ["HRA exemption", rg === "old" && c.hraEx ? "Least of HRA, rent less 10% of basic, " + (c.city === "other" ? "40%" : "50%") + " of basic" : "Not in the new regime, or no HRA", rg === "old" ? c.hraEx : 0],
      ["TDS, each month", "(Tax estimated for the year − TDS so far) ÷ months left; the bonus is added from the month it is paid", sch.total]
    ];
    sch.rows.forEach(function (r) { if (r.joined && r.how && (r.m === c.s || r.bonus || r.declare)) work.push(["TDS in " + r.label, r.how, r.tds]); });
    work.push(["Over-deducted by March", "TDS for the year less the year's tax; comes back as a refund in your return", Math.max(0, sch.total + c.prevTds - T0)]);

    return {
      v: 1, at: at, year: c.year, saving: R(saving), headline: headline, actions: actions,
      regime: rg, rows: sch.rows, totalTds: sch.total, tax: T0, taxOld: fullOld.total, taxNew: fullNew.total, taxNoBonus: noBonus.total,
      taxUndeclared: annual(c, rg, true, false).total, over: Math.max(0, sch.total + c.prevTds - T0),
      bonusMoved: c.bmMoved, invest: inv, sip: sip, advance: adv, events: ev, next: next, work: work, togo: togo, hraEx: c.hraEx, norm: { s: c.s, bm: c.bm, dm: c.dm }
    };
  }

  TB.pro.monthly = monthly;
  TB.pro.monthNames = MON;
  TB.pro.monthShort = SHORT;
  TB.pro.stripHtml = function (cur) {
    var P = [["professional-tax-planning", "Your full report", 4], ["pro-salary-restructuring", "Restructure salary", 1], ["pro-monthly-tax-plan", "Month by month", 2], ["pro-family-multi-year-plan", "Family and 3 years", 3]];
    P.sort(function (a, b) { return a[2] - b[2]; });
    return "Professional tax planning: " + P.map(function (p) {
      var t = p[2] + " " + p[1];
      return p[0] === cur ? '<b aria-current="page">' + t + "</b>" : '<a href="/taxbachat/' + p[0] + '/">' + t + "</a>";
    }).join(" · ");
  };
})();

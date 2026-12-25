/* Life events tax plan: the engine. TB.pro.events(input, year) takes your pay and the life events you ticked and returns, for each event, the tax change this year,
   the papers, dates and risks, and the actions ranked by rupees saved. Every tax figure comes from TB.tax.compute, in both regimes.
   Pure: no page, no storage. pro-events-page.js reads the form and draws the result. */
(function () {
  var TB = window.TB, pro = (TB.pro = TB.pro || {}), L = TB.tax.L, R = Math.round;
  var START = TB.tax.YEAR, FYEND = (parseInt(START, 10) + 1) + "-03-31";   // reset from the tax-year selector at the start of every run
  var n = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var clamp = function (x, lo, hi, d) { x = +x; return isFinite(x) && String(x).trim() !== "" && x >= lo ? Math.min(hi, x) : d; };
  var inr = function (x) { return "₹" + Math.round(x).toLocaleString("en-IN"); };
  var prevYear = function (y) { var a = parseInt(y, 10) - 1; return a + "-" + String(a + 1).slice(2); };
  // The same lever has the same id on every page, so the report counts it once: health cover for you and for parents match steps 2 and 3.
  var ID = { d80s: "d80self", d80p: "d80par" };

  var NUM = ["ctc", "basic", "hra", "enps", "epfEr", "gratuity", "epf", "rent", "age", "d80self", "d80par", "homeInt", "homePrin", "c80", "nps1b",
    "evJobPrev", "evJobSign", "evJobNotice", "evBonusAmt", "evMoveRent", "evMarryInc", "evChildSsy", "evHomeLoan", "evHomeStamp", "evParPrem", "evParDdb", "evParRecv",
    "evLeaveGrat", "evLeaveYears", "evLeaveBasic", "evLeaveLeave", "evLeaveEpf", "evLeaveEpfTax", "evLeaveEpfYears", "evLeaveArr", "evLeaveArrInc", "evAbroadFor"];
  var FLAGS = ["evJob", "evBonus", "evMove", "evMarry", "evChild", "evHome", "evPar", "evLeave", "evAbroad", "parSenior", "evJobDecl", "evJobClaw", "evBonusFlex",
    "evChildGirl", "evHomeDone", "evLeaveCovered", "evAbroadCit"];

  function norm(v, year) {
    v = v || {};
    var o = {};
    NUM.forEach(function (k) { o[k] = n(v[k]); });
    FLAGS.forEach(function (k) { o[k] = v[k] === true || v[k] === "true" || v[k] === "on"; });
    if (o.ctc && TB.pro.fill) {
      var f = TB.pro.fill(v, year || START);
      o.basic = f.basic; o.hra = f.hra; o.epfEr = f.epfEr; o.epf = f.epf;
    }
    o.metro = v.city !== "other";
    o.regime = v.regime === "old" || v.regime === "new" ? v.regime : "best";
    o.age = o.age || 35;
    o.al = TB.pro.allow ? TB.pro.allow(v) : { lta: 0, both: 0 };
    o.evJobMonths = clamp(v.evJobMonths, 1, 11, 6);
    o.evBonusRise = Math.min(50, n(v.evBonusRise));
    o.evBonusMonth = clamp(v.evBonusMonth, 0, 12, 0);
    o.evMoveMonths = clamp(v.evMoveMonths, 1, 11, 6);
    o.evMoveMetro = v.evMoveCity !== "other";
    o.evMarryAge = n(v.evMarryAge) || 30;
    o.evHomeRate = n(v.evHomeRate); o.evHomeTenure = n(v.evHomeTenure) || 20;
    o.evHomeMonths = clamp(v.evHomeMonths, 0, 12, 0);
    o.evHomeRentMonths = clamp(v.evHomeRentMonths, 0, 12, 12);
    o.evLeaveMonths = clamp(v.evLeaveMonths, 0, 12, 12);
    o.evAbroadMonths = clamp(v.evAbroadMonths, 0, 12, 12);
    o.evAbroadDays = clamp(v.evAbroadDays, 0, 366, 0);
    o.evAbroadPrior = clamp(v.evAbroadPrior, 0, 1461, 0);
    return o;
  }

  // Salary is CTC less employer PF and gratuity, less the meal card and phone reimbursement (tax-free in both regimes); lta is the
  // LTA exemption, old regime only. TB.pro.allow, the reading every pro page shares (pro-common.js).
  function person(o) {
    var al = o.al || { lta: 0, both: 0 };
    return { salary: Math.max(0, o.ctc - o.epfEr - o.gratuity - al.both), lta: al.lta, basic: o.basic, hra: o.hra, enps: o.enps, age: o.age, other: 0, rent: o.rent, metro: o.metro,
      epf: o.epf, c80: o.c80, prin: o.homePrin, intr: o.homeInt, d80s: o.d80self, d80p: o.d80par, parSenior: o.parSenior, nps1b: o.nps1b,
      stamp: 0, ssy: 0, ddb: 0, resident: true, hraEx: null };
  }
  // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of basic,
  // inside the 80C limit. ccd1(p): that part, which also uses up 80C room.
  var npsSplit = function (p, items) { return TB.tax.npsOwn(p.nps1b, L.enpsOld * p.basic, items); };
  var ccd1 = function (p) { return npsSplit(p, 0).ccd1; };
  var cp = function (p, ch) { var q = Object.assign({}, p); Object.keys(ch || {}).forEach(function (k) { q[k] = ch[k]; }); return q; };

  // One person's tax in both regimes for what they claim; force "old" or "new" fixes the regime, anything else takes the cheaper.
  function ptax(p, force) {
    var enpsNew = Math.min(p.enps, L.enpsNew * p.basic), enpsOld = Math.min(p.enps, L.enpsOld * p.basic);
    var nw = TB.tax.compute({ regime: "new", year: START, age: p.age, salary: Math.max(0, p.salary - enpsNew), hp: 0, other: p.other, resident: p.resident });
    var hraEx = p.hraEx != null ? p.hraEx : (p.rent > 0 && p.hra > 0 ? Math.max(0, Math.min(p.hra, p.rent - 0.1 * p.basic, (p.metro ? 0.5 : 0.4) * p.basic)) : 0);
    var sp = npsSplit(p, p.epf + p.c80 + p.prin + p.stamp + p.ssy), s80 = p.age >= 60 ? L.d80Senior : L.d80, c80 = sp.c80;
    var d80 = Math.min(p.d80s, s80) + Math.min(p.d80p, p.parSenior ? L.d80Senior : L.d80);
    var nps = sp.b1, intr = Math.min(p.intr, L.home24b), ded = c80 + d80 + nps + p.ddb;
    var od = TB.tax.compute({ regime: "old", year: START, age: p.age, salary: Math.max(0, p.salary - enpsOld - hraEx - (p.lta || 0)), hp: intr > 0 ? -intr : 0, other: p.other,
      dedOld: ded, resident: p.resident });
    var best = od.total < nw.total ? "old" : "new", used = force === "old" || force === "new" ? force : best;
    return { nw: nw.total, od: od.total, total: used === "old" ? od.total : nw.total, reg: used, cheaper: best, hraEx: R(hraEx), c80: c80, d80: d80, nps: nps, intr: intr, ded: ded };
  }

  // HRA exemption worked month by month for each stay: months, yearly rent, big-city flag.
  function hraStay(p, stays) {
    var t = 0;
    stays.forEach(function (s) {
      var f = s.m / 12;
      t += Math.max(0, Math.min(p.hra * f, s.rent * f - 0.1 * p.basic * f, (s.metro ? 0.5 : 0.4) * p.basic * f));
    });
    return t;
  }

  function emi(loan, rate, years) {
    var r = rate / 1200, N = Math.round(years * 12);
    return !loan || !N ? 0 : r ? loan * r / (1 - Math.pow(1 + r, -N)) : loan / N;
  }

  function events(input, year) {
    START = year || (input && input.year) || (TB.year ? TB.year() : TB.tax.YEAR); FYEND = (parseInt(START, 10) + 1) + "-03-31";
    var o = norm(input, START);
    if (!o.ctc && !o.basic) return { empty: true };
    var p0 = person(o), F = o.regime, base = ptax(p0, F), today = new Date().toISOString().slice(0, 10), gross = p0.salary;
    var tot = function (p) { return ptax(p, F).total; };
    var evs = [], levers = [], outside = [], bonusExtra = 0;
    var lim = o.age >= 60 ? L.d80Senior : L.d80, plim = o.parSenior ? L.d80Senior : L.d80;
    var addLever = function (d) { levers.push(d); };

    // ---- 1. Job switch
    if (o.evJob) {
      var m = o.evJobMonths, prevPaid = o.evJobPrev > 0 ? o.evJobPrev : gross * m / 12, newPaid = gross * (12 - m) / 12 + o.evJobSign;
      evs.push({ id: "job", title: "Job switch in the middle of the year", apply: function (p) { return cp(p, { salary: prevPaid + newPaid }); } });
    }
    // ---- 2. Bonus and increment
    if (o.evBonus) {
      var rise = o.evBonusRise / 100, inc = o.evBonusMonth > 0 && rise > 0 ? gross * rise * (13 - o.evBonusMonth) / 12 : 0;
      bonusExtra = o.evBonusAmt + inc;
      evs.push({ id: "bonus", title: "Bonus or increment timing", apply: function (p) { return cp(p, { salary: p.salary + bonusExtra }); } });
    }
    // ---- 3. Move city
    if (o.evMove) {
      var mm = o.evMoveMonths, oldRent = o.rent, newRent = o.evMoveRent;
      var stays = [{ m: 12 - mm, rent: oldRent, metro: o.metro }, { m: mm, rent: newRent, metro: o.evMoveMetro }];
      evs.push({ id: "move", title: "Moving to another city", apply: function (p) {
        return cp(p, { hraEx: hraStay(p, stays), rent: oldRent * (12 - mm) / 12 + newRent * mm / 12, metro: o.evMoveMetro });
      } });
    }
    // ---- 4. Marriage
    if (o.evMarry) evs.push({ id: "marry", title: "Marriage", apply: function (p) { return p; } });
    // ---- 5. New child
    if (o.evChild) evs.push({ id: "child", title: "New child", apply: function (p) { return p; } });
    // ---- 6. Home
    var home = null;
    if (o.evHome) {
      var E = emi(o.evHomeLoan, o.evHomeRate, o.evHomeTenure), bal = o.evHomeLoan, ti = 0, tp = 0, r = o.evHomeRate / 1200;
      for (var k = 0; k < Math.round(o.evHomeMonths); k++) { var i = bal * r, pr = E - i; ti += i; tp += pr; bal -= pr; }
      home = { emi: E, interest: ti, principal: tp, rentMonths: o.evHomeRentMonths };
      evs.push({ id: "home", title: "Buying a home", apply: function (p) {
        return o.evHomeRentMonths < 12 ? cp(p, { rent: p.rent * o.evHomeRentMonths / 12 }) : p;
      } });
    }
    // ---- 7. Parents
    if (o.evPar) evs.push({ id: "par", title: "Parents moving in or needing care", apply: function (p) { return p; } });
    // ---- 8. Leaving a job
    var lv = null;
    if (o.evLeave) {
      // Years typed as served; counted by the gratuity rules (TB.leave.yearsCounted, as on gratuity-calculator).
      var mo = o.evLeaveMonths, yrs = TB.leave.yearsCounted(o.evLeaveYears, o.evLeaveCovered), lb = o.evLeaveBasic || 0;
      var gCap = o.evLeaveCovered ? 15 / 26 * lb * yrs : 0.5 * lb * yrs;
      var gEx = o.evLeaveGrat > 0 ? Math.min(2e6, gCap, o.evLeaveGrat) : 0, gTax = Math.max(0, o.evLeaveGrat - gEx);
      var lEx = o.evLeaveLeave > 0 ? Math.min(o.evLeaveLeave, 2.5e6, 10 * lb) : 0, lTax = Math.max(0, o.evLeaveLeave - lEx);
      var short = o.evLeaveEpf > 0 && o.evLeaveEpfYears < 5, eTax = short ? Math.min(o.evLeaveEpf, o.evLeaveEpfTax) : 0;
      lv = { yrs: yrs, gEx: gEx, gTax: gTax, lEx: lEx, lTax: lTax, eTax: eTax, short: short, tds: short && o.evLeaveEpf >= 50000 ? R(o.evLeaveEpf * 0.1) : 0, mo: mo, arr: o.evLeaveArr };
      evs.push({ id: "leave", title: "Leaving a job or a sabbatical", apply: function (p) {
        var f = mo / 12;
        return cp(p, { salary: p.salary * f + gTax + lTax + eTax + o.evLeaveArr, basic: p.basic * f, hra: p.hra * f, enps: p.enps * f, epf: p.epf * f, lta: (p.lta || 0) * f });
      } });
    }
    // ---- 9. Abroad
    var ab = null;
    if (o.evAbroad) {
      var resident = o.evAbroadDays >= 182 || (!o.evAbroadCit && o.evAbroadDays >= 60 && o.evAbroadPrior >= 365);
      ab = { resident: resident, mi: o.evAbroadMonths };
      evs.push({ id: "abroad", title: "Moving abroad", apply: function (p) {
        return cp(p, { salary: p.salary * o.evAbroadMonths / 12, basic: p.basic * o.evAbroadMonths / 12, hra: p.hra * o.evAbroadMonths / 12, enps: p.enps * o.evAbroadMonths / 12,
          epf: p.epf * o.evAbroadMonths / 12, lta: (p.lta || 0) * o.evAbroadMonths / 12, resident: resident, other: p.other + (resident ? o.evAbroadFor : 0) });
      } });
    }

    // The state with every ticked event, in order.
    var chain = function (p, skip) { evs.forEach(function (e) { if (e.id !== skip) p = e.apply(p); }); return p; };
    var S = chain(p0), Stax = ptax(S, F);

    // ---- Levers (changes to claims), each a function from a state to a new state.
    var wantSelf = o.evMarry || o.evChild;
    if (wantSelf && o.d80self < lim)
      addLever({ id: "d80s", title: "Health cover for you, your spouse and your children: up to " + inr(lim), mod: function (p) { return cp(p, { d80s: lim }); }, spend: lim - o.d80self,
        how: "Add your spouse and child to your health policy or take a family floater. One family limit of " + inr(lim) + " covers you, your spouse and your children, and it includes up to ₹5,000 for a preventive check-up.",
        docs: ["Insurer’s premium receipt or certificate", "Proof of payment by bank, card or UPI (not cash)", "Marriage or birth certificate for the insurer’s records"],
        risks: ["Old regime only.", "Cash payments do not count, except the ₹5,000 check-up.", "An employer’s group cover is not your premium and does not count."],
        steps: [["Your limit", inr(lim), lim], ["Already declared", "", -o.d80self], ["Extra premium counted", "", lim - o.d80self]] });
    if (o.evPar && o.d80par < plim) {
      var prem = o.evParPrem > 0 ? Math.min(o.evParPrem, plim - o.d80par) : plim - o.d80par;
      addLever({ id: "d80p", title: "Health cover for your parents: " + inr(prem) + " of the " + inr(plim) + " limit", mod: function (p) { return cp(p, { d80p: o.d80par + prem }); }, spend: prem,
        how: "A limit of its own for your parents: ₹25,000, or ₹50,000 if either parent is 60 or older. It adds to your family limit. Pay the premium yourself.",
        docs: ["Premium receipt in your parents’ names", "Proof you paid it from your own account", "Parents’ dates of birth"],
        risks: ["Old regime only.", "Pay it from your own account, not your parents’.", "A parent of 60 or older with no insurance can use up to ₹50,000 of medical bills instead (see the 80D medical bills page)."],
        steps: [["Parents’ limit", inr(plim) + (o.parSenior ? " (a parent is 60 or older)" : ""), plim], ["Already declared", "", -o.d80par], ["Premium counted", "", prem]] });
    }
    var ddbCap = o.parSenior ? 1e5 : 4e4, ddb = Math.min(ddbCap, Math.max(0, o.evParDdb - o.evParRecv));
    if (o.evPar && ddb > 0)
      addLever({ id: "ddb", title: "Serious-disease treatment (80DDB): " + inr(ddb), mod: function (p) { return cp(p, { ddb: ddb }); }, spend: 0,
        how: "What you spend treating a listed disease for a dependent parent comes off income, up to ₹40,000 or ₹1 lakh for a patient of 60 or older, less anything insurance or your employer paid back.",
        docs: ["A specialist’s prescription naming the disease", "Treatment bills", "Insurance claim settlement letter, if any"],
        risks: ["Old regime only, and only if you are resident in India.", "Only the listed diseases count; ordinary hospital bills do not.", "The parent must depend on you."],
        steps: [["Treatment cost", "", o.evParDdb], ["Paid back by insurance or employer", "", -o.evParRecv], ["Limit", inr(ddbCap), ddbCap], ["Deduction", "", ddb]] });
    if (o.evChild && o.evChildGirl) {
      var room = Math.max(0, L.c80 - (S.epf + S.c80 + S.prin + S.stamp + ccd1(S))), dep = o.evChildSsy > 0 ? Math.min(o.evChildSsy, 150000) : Math.min(150000, room);
      if (dep > 0) addLever({ id: "ssy", title: "Sukanya Samriddhi deposit of " + inr(dep) + " for your daughter", mod: function (p) { return cp(p, { ssy: dep }); }, spend: dep,
        how: "For a daughter under 10: ₹250 to ₹1.5 lakh a year for 15 years. Deposits count for 80C in the old regime inside the ₹1.5 lakh limit shared with your PF; interest and the maturity amount are tax-free in both regimes.",
        docs: ["Girl’s birth certificate", "Your and your guardian ID and address proof", "Deposit receipts or passbook"],
        risks: ["Old regime only for the deduction.", "The money is locked: the account matures 21 years after opening, with limited early withdrawals.", "Room under 80C is shared with PF, life insurance and tuition."],
        steps: [["80C room after your PF and other 80C", "", room], ["Deposit counted", "", Math.min(dep, room)]] });
    }
    if (home) {
      var intr = o.evHomeDone ? home.interest : 0, prin = o.evHomeDone ? home.principal : 0, stamp = o.evHomeStamp;
      if (intr + prin + stamp > 0)
        addLever({ id: "home", title: "Claim the home-loan interest, principal and stamp duty", mod: function (p) { return cp(p, { intr: p.intr + intr, prin: p.prin + prin, stamp: p.stamp + stamp }); }, spend: 0,
          how: "Give your employer the loan certificate and the sale papers in Form 124 (the old Form 12BB), or claim at filing. Interest on a home you live in is capped at ₹2 lakh including any other home loan; principal and stamp duty sit inside the ₹1.5 lakh 80C limit.",
          docs: ["Lender’s interest and principal certificate", "Sale deed, with the names of the owners and the share", "Stamp duty and registration receipts", "Possession or completion certificate"],
          risks: ["Old regime only.", "Interest before possession is claimed in five equal parts from the year the home is finished or bought.", "Selling within five years undoes the 80C claim (check the rule for your case).", "The loan, the home and the repayments should be in your own name."],
          steps: [["Interest paid this year", o.evHomeDone ? "home finished" : "not claimed this year: the home is not finished", R(home.interest)],
            ["Interest counted (up to ₹2 lakh with any other loan)", "", Math.min(L.home24b, o.homeInt + intr)], ["Principal repaid", o.evHomeDone ? "" : "not counted until the home is finished", R(prin)],
            ["Stamp duty and registration", "", R(stamp)]] });
    }
    if (lv && lv.short && lv.eTax > 0)
      addLever({ id: "epf", title: "Keep the PF in the account instead of withdrawing it", mod: function (p) { return cp(p, { salary: Math.max(0, p.salary - lv.eTax) }); }, spend: 0,
        how: "Under 5 years of service, the employer’s share and the interest you withdraw are taxed. Transferring the account to the next employer with your UAN, instead of withdrawing, keeps service continuous, and the balance is tax-free after five years in total.",
        docs: ["UAN linked to Aadhaar, PAN and bank account", "Transfer claim made on the EPFO member portal"],
        risks: ["Only works if you join a new employer, or the account earns interest and you can wait.", "Interest on your contributions above ₹2.5 lakh a year is taxed each year anyway.", "Leaving because of ill-health or a closed business keeps the withdrawal tax-free even before five years."],
        steps: [["PF taken out", "", o.evLeaveEpf], ["Taxed part (employer share and interest)", "", lv.eTax], ["TDS at 10% on ₹50,000 or more", "", lv.tds]] });

    // Which levers earn their place: each on its own, then all together, then each against the rest.
    var live = [], skipped = [], solo = function (d, st) { return R(tot(st) - tot(d.mod(st))); };
    levers.forEach(function (d) { d.ev = d.ev || ""; d.solo = solo(d, S); (d.solo > 0 ? live : skipped).push(d); });
    var allOn = live.reduce(function (p, d) { return d.mod(p); }, S), planTax = ptax(allOn, F), saving = Math.max(0, R(Stax.total - planTax.total));
    live.forEach(function (d) {
      var without = live.filter(function (x) { return x !== d; }).reduce(function (p, x) { return x.mod(p); }, S);
      d.rupees = Math.max(0, R(tot(without) - planTax.total)); d.without = R(tot(without));
    });
    var sum = live.reduce(function (t, d) { return t + d.rupees; }, 0);
    if (sum > saving && sum > 0) live.forEach(function (d) { d.rupees = R(d.rupees * saving / sum); });
    sum = live.reduce(function (t, d) { return t + d.rupees; }, 0);
    live.sort(function (a, b) { return b.rupees - a.rupees; });
    if (live.length && sum !== saving) live[0].rupees += saving - sum;

    var actions = live.map(function (d) { return { id: ID[d.id] || "events-" + d.id, title: d.title, rupees: d.rupees, by: FYEND, docs: d.docs, how: d.how }; });
    var evDetail = {};
    var detail = function (id, d) { evDetail[id] = d; };

    // ---- Event cards
    var chg = function (id) { var e = evs.filter(function (x) { return x.id === id; })[0]; return e ? R(tot(e.apply(p0)) - base.total) : 0; };
    var ITR = "the return’s due date (31 July for most salaried people; check this year’s date in the calendar)";
    if (o.evJob) {
      var m2 = o.evJobMonths, st = evs.filter(function (x) { return x.id === "job"; })[0].apply(p0), C = tot(st);
      var tOld = tot(cp(p0, { salary: prevPaid * 12 / m2 })) * m2 / 12, tNew = tot(cp(p0, { salary: newPaid * 12 / (12 - m2) })) * (12 - m2) / 12;
      var shortfall = o.evJobDecl ? 0 : Math.max(0, R(C - tOld - tNew)), unDecl = Math.max(0, R(C - tOld - tNew));
      var bonusTax = o.evJobSign > 0 ? R(C - tot(cp(st, { salary: st.salary - o.evJobSign }))) : 0;
      var noticeTax = o.evJobNotice > 0 ? R(C - tot(cp(st, { salary: Math.max(0, st.salary - o.evJobNotice) }))) : 0;
      var interest = unDecl > 10000 && !o.evJobDecl ? R(unDecl * 0.03) : 0;
      if (interest > 0)
        outside.push({ id: "events-prev-salary", title: "Give the new employer your previous salary and tax details", rupees: interest, by: "", docs: ["Form 16 or the final pay slip and tax statement from the old employer", "The previous-salary details form for the new employer (Form 12B in the old numbering; ask HR for the current form)"],
          how: "Without them the new employer deducts tax as if it were your only job, so about " + inr(unDecl) + " is left to pay when you file. The rupees here are a rough interest estimate on that gap (about 1% a month for about 3 months under the advance-tax rules); the gap itself is not a saving, only cash you owe either way." });
      detail("job", { change: R(C - base.total), after: R(C), cash: shortfall, undeclared: unDecl,
        steps: [["Salary from the old employer (" + m2 + " months)", "", R(prevPaid)], ["Salary from the new employer (" + (12 - m2) + " months)" + (o.evJobSign ? " including the joining bonus" : ""), "", R(newPaid)],
          ["Total salary for the year", "", R(prevPaid + newPaid)], ["Tax on the total: one standard deduction, one rebate", "", R(C)],
          ["Tax the old employer deducts, as if it were your only job (annualised)", "", R(tOld)], ["Tax the new employer deducts without your details", "", R(tNew)],
          ["Extra to pay when you file, if you give no details", "", unDecl], ["Extra to pay when you file, as you entered", "", shortfall],
          ["Tax on the joining bonus (the tax you pay if it has to be repaid)", "", bonusTax]],
        notes: ["The standard deduction (₹" + (L.stdNew).toLocaleString("en-IN") + " in the new regime, ₹" + L.stdOld.toLocaleString("en-IN") + " in the old) and the rebate are counted once, on the total of both jobs. Each employer’s own Form 16 may show them, so add the two Form 16s together and claim them once.",
          o.evJobNotice > 0 ? "Notice pay of " + inr(o.evJobNotice) + ": if your old employer nets it from your final salary and issues the Form 16 for the net pay, it could cut about " + inr(noticeTax) + " of tax. If you pay it separately, it may not reduce taxable pay. The treatment is not in this site’s data: confirm with your employer or a chartered accountant." : "",
          o.evJobClaw && o.evJobSign > 0 ? "If you leave inside the clawback period and repay the joining bonus, you will have paid about " + inr(bonusTax) + " of tax on it. Relief for repaid salary is not covered here: ask a chartered accountant before you repay." : ""].filter(Boolean),
        docs: ["Form 16 from each employer", "Final settlement and relieving letter from the old employer", "Offer letter showing the joining bonus and its repayment terms", "Notice-pay recovery statement, if any"],
        dates: ["Before the first payroll at the new employer: hand over the previous salary and tax details", "Within " + ITR + ": claim one standard deduction and add both Form 16s"],
        risks: ["If you enter no previous salary, each employer’s tax is too low and you owe the gap, with interest, at filing.", "Do not claim the standard deduction twice.", "A joining bonus with a clawback is taxed when paid, even if you later repay it."],
        links: [["two-employers-tax-calculator", "Two employers calculator"]] });
    }
    if (o.evBonus) {
      var g1 = gross, g2 = gross * (1 + o.evBonusRise / 100), A = o.evBonusAmt;
      var thisYr = A > 0 ? R(tot(cp(p0, { salary: g1 + A })) - tot(p0)) : 0, nextYr = A > 0 ? R(tot(cp(p0, { salary: g2 + A })) - tot(cp(p0, { salary: g2 }))) : 0;
      var incTax = inc ? R(tot(cp(p0, { salary: g1 + inc })) - tot(p0)) : 0;
      if (o.evBonusFlex && A > 0 && thisYr !== nextYr) {
        var better = thisYr > nextYr ? "next" : "this";
        outside.push({ id: "events-bonus-timing", title: "Ask for the bonus " + better + " year", rupees: Math.abs(thisYr - nextYr), by: "", docs: ["The bonus letter or the HR payout calendar"],
          how: "Tax on the bonus this year is about " + inr(thisYr) + "; next year, with a " + o.evBonusRise + "% rise on the same slabs, about " + inr(nextYr) + ". Asking for it " + better + " year costs " + inr(Math.abs(thisYr - nextYr)) + " less. Only if your employer lets you choose." });
      }
      detail("bonus", { change: chg("bonus"), after: R(tot(evs.filter(function (x) { return x.id === "bonus"; })[0].apply(p0))),
        steps: [["Bonus or incentive", "", R(A)], ["Pay rise paid this year (" + (o.evBonusMonth > 0 ? "from month " + o.evBonusMonth : "none this year") + ")", "", R(inc)],
          ["Tax on the bonus if paid this year", "", thisYr], ["Tax on the bonus if paid next year, with a " + o.evBonusRise + "% rise", "", nextYr], ["Tax on this year’s part of the rise", "", incTax]],
        notes: [thisYr === nextYr ? "The bonus is taxed at the same rate in both years under these figures, so timing does not change the tax." : "The bonus is taxed " + (thisYr > nextYr ? "more this year than next" : "less this year than next") + ", by " + inr(Math.abs(thisYr - nextYr)) + ".",
          "Next year assumes today’s slabs and limits; a Budget can change them. Employers also deduct tax on a bonus in the month it is paid, so the monthly take-home dips even where the yearly tax is the same.",
          "Near ₹12 lakh of taxable income in the new regime, the rebate cuts off and a small bonus can cost more tax than usual; see the bonus tax calculator."],
        docs: ["Bonus letter showing the amount and the payout month", "Pay slip for the month paid"],
        dates: ["Ask HR for the payout month before the year’s last payroll in March"],
        risks: ["Deferring pay is your employer’s call, and a deferred bonus can be lost or cut.", "Tax is on the year it is paid or due, not the year it is earned."],
        links: [["bonus-tax-calculator", "Bonus tax calculator"]] });
    }
    if (o.evMove) {
      var stN = evs.filter(function (x) { return x.id === "move"; })[0].apply(p0), fullNew = Math.min(o.hra, (o.evMoveMetro ? 0.5 : 0.4) * o.basic) + 0.1 * o.basic;
      detail("move", { change: chg("move"), after: R(tot(stN)),
        steps: [["HRA exemption without the move", "", R(ptax(p0, F).hraEx)], ["Old city, " + (12 - o.evMoveMonths) + " months, rent " + inr(oldRent), o.metro ? "8 big cities, 50% of basic" : "elsewhere, 40% of basic", R(hraStay(p0, [stays[0]]))],
          ["New city, " + o.evMoveMonths + " months, rent " + inr(newRent), o.evMoveMetro ? "8 big cities, 50% of basic" : "elsewhere, 40% of basic", R(hraStay(p0, [stays[1]]))],
          ["HRA exemption with the move", "", R(stN && hraStay(p0, stays))], ["Rent needed in the new city to use the full HRA", "a year", R(fullNew)]],
        notes: ["HRA is the least of the HRA received, rent less 10% of basic pay, and 50% (8 big cities) or 40% of basic pay, worked month by month for each stay. Old regime only.",
          "Relocation payments from your employer are taxed unless an exemption applies: see the relocation allowance calculator.",
          o.evMoveRent > 0 && o.evMoveRent < 0.1 * o.basic ? "Your rent in the new city is under 10% of basic pay, so it gives no HRA there." : ""].filter(Boolean),
        docs: ["Rent agreement or signed rent receipts for each home", "Bank transfer record each month", "Landlord’s PAN if rent is over ₹1 lakh a year", "Updated Form 124 for your employer"],
        dates: ["Give the new city and rent to payroll in the month you move", "By your employer’s cut-off, usually January to March: submit proofs"],
        risks: ["Only the rent you actually pay counts, and only in the old regime.", "A move from a big city to a smaller one cuts the HRA cap from 50% to 40% of basic pay."],
        links: [["hra-calculator", "HRA calculator"], ["relocation-allowance-calculator", "Relocation allowance calculator"]] });
    }
    if (o.evMarry) {
      var sp = o.evMarryInc, spTax = sp > 0 ? Math.min(TB.tax.compute({ regime: "new", year: START, age: o.evMarryAge, salary: sp }).total, TB.tax.compute({ regime: "old", year: START, age: o.evMarryAge, salary: sp }).total) : 0;
      detail("marry", { change: 0, after: base.total,
        steps: [["Your tax: marriage does not change how you are taxed", "", base.total], ["Your spouse’s tax on their own income (their cheaper regime, no deductions)", "", R(spTax)]],
        notes: ["Each person is taxed on their own income; there is no joint return. The first move is health cover: one family limit covers you, your spouse and your children.",
          "Gifts received on your marriage are not taxed, whatever the amount (this site’s gifts page). Money you give your spouse later is taxed as yours if invested in their name.",
          "For rent, loans and NPS across both incomes, use the family step."],
        docs: ["Marriage certificate", "Insurer’s endorsement adding your spouse", "Spouse’s PAN, for later joint planning"],
        dates: ["Tell the insurer and HR within the window after marriage (often 30 days; check your policy)", "March 31: the premium must be paid inside the year to count"],
        risks: ["Do not claim the same premium or the same rent twice in the household.", "Income on gifts to your spouse is clubbed with yours."],
        links: [["pro-family-multi-year-plan", "Step 3: family and 3 years"], ["avoid-clubbing-with-your-spouse", "Clubbing"], ["gifts-from-relatives", "Gifts from relatives"]] });
    }
    if (o.evChild) {
      detail("child", { change: 0, after: base.total,
        steps: [["A child does not change your slabs: no tax change on its own", "", 0],
          ["Health cover limit for you, spouse and children", inr(lim), lim], ["Already declared", "", -o.d80self],
          ["80C room left after your PF and other 80C", "", Math.max(0, L.c80 - (S.epf + S.c80 + S.prin + S.stamp + ccd1(S)))]],
        notes: ["Add the child to your health policy: the family limit of " + inr(lim) + " covers a child.",
          "A children’s education allowance from your employer, if your pay includes one, is ₹3,000 a month for each of two children from April 2026 (old regime only; this site’s allowance page). It applies once the child is in school.",
          "School tuition fees count under 80C in the old regime later, inside the same ₹1.5 lakh limit, for up to two children.",
          "A girl’s Sukanya Samriddhi account has deposits under 80C and tax-free interest. A boy’s birth gives no extra deduction."],
        docs: ["Birth certificate", "Insurer’s endorsement for the child", "Sukanya Samriddhi account papers, if a daughter"],
        dates: ["Ask the insurer to add the child within the window (often 30 days; check your policy)", "March 31: pay the premium and the deposit inside the year"],
        risks: ["Deductions work only in the old regime.", "The 80C limit is shared with PF, life insurance and home-loan principal."],
        links: [["sukanya-samriddhi-calculator", "Sukanya Samriddhi calculator"], ["health-insurance-80d-calculator", "Health insurance 80D calculator"]] });
    }
    if (o.evHome) {
      var stH = evs.filter(function (x) { return x.id === "home"; })[0].apply(p0);
      detail("home", { change: chg("home"), after: R(tot(stH)),
        steps: [["EMI a month", "loan " + inr(o.evHomeLoan) + " at " + o.evHomeRate + "% for " + o.evHomeTenure + " years", R(home.emi)], ["Interest in " + o.evHomeMonths + " months", "", R(home.interest)], ["Principal in " + o.evHomeMonths + " months", "", R(home.principal)],
          ["Months of rent you still pay", "", o.evHomeRentMonths], ["Tax change from the rent stopping (less HRA)", "", chg("home")]],
        notes: ["The tax change shown is only the HRA lost when the rent stops. The home-loan deductions are the actions ranked below: they cut tax in the old regime only.",
          "HRA and a home loan can both be claimed while you rent where you live and own a home elsewhere, if you really live in the rented one. Renting in the city where you own a home needs a real reason.",
          "First-time-buyer deductions (80EE and 80EEA) are closed for new loans, so a loan taken now gets only the ₹2 lakh interest and the 80C principal.",
          o.evHomeDone ? "" : "The home is not finished, so interest is not claimed this year. It is claimed in five equal parts from the year the home is finished, about " + inr(home.interest / 5) + " a year on the interest above.",
          "In the new regime a home you live in gets no interest or principal deduction."].filter(Boolean),
        docs: ["Sanction letter and loan statements", "Interest and principal certificate from the lender", "Sale deed and registration receipts", "Possession letter", "Rent agreement and receipts for the months you still pay rent"],
        dates: ["Give the loan certificate to payroll by your employer’s cut-off, usually January to March", "March 31: stamp duty must be paid inside the year to count in that year"],
        risks: ["Old regime only.", "Stamp duty inside 80C is stated from the Act as commonly understood and is not in this site’s data: confirm it.", "Selling within five years undoes the 80C claim (check the rule for your case)."],
        links: [["hra-and-home-loan-together", "HRA and a home loan together"], ["home-loan-tax-calculator", "Home loan tax calculator"], ["rent-vs-buy-calculator", "Rent vs buy calculator"]] });
    }
    if (o.evPar) {
      detail("par", { change: 0, after: base.total,
        steps: [["Health limit for parents", inr(plim) + (o.parSenior ? " (a parent is 60 or older)" : ""), plim], ["Already declared", "", -o.d80par], ["Treatment limit (80DDB)", inr(ddbCap), ddbCap], ["Treatment you can claim", "", ddb]],
        notes: ["Parents moving in does not change your slabs. Your parents’ premium has its own 80D limit on top of your family limit.",
          "A parent of 60 or older can also use up to ₹50,000 of medical bills, if they have no insurance (this site’s 80D page).",
          "If you live in a home your parent owns, rent paid to them can count for HRA, and they add it to their income: see the family step."],
        docs: ["Premium receipts in your parents’ names", "Bank record that you paid", "Treatment bills and a specialist’s prescription, for 80DDB", "Parents’ proof of age"],
        dates: ["March 31: pay the premium inside the year", "Give HR the proofs by the cut-off, usually January to March"],
        risks: ["Old regime only.", "Pay the premium from your own account.", "80DDB is only for the listed serious diseases and for a dependent parent."],
        links: [["parents-tax-planner", "Parents tax planner"], ["rent-to-parents-calculator", "Rent to parents calculator"], ["pro-family-multi-year-plan", "Step 3: family and 3 years"]] });
    }
    if (o.evLeave) {
      var stL = evs.filter(function (x) { return x.id === "leave"; })[0].apply(p0), arrRelief = 0, arrNote = "";
      if (o.evLeaveArr > 0) {
        var py = prevYear(START), ok = TB.tax.YEARS.indexOf(py) >= 0;
        var now = R(tot(stL) - tot(cp(stL, { salary: stL.salary - o.evLeaveArr })));
        if (ok && o.evLeaveArrInc >= 0) {
          var then = R(TB.tax.compute({ regime: "new", year: py, age: o.age, salary: o.evLeaveArrInc + o.evLeaveArr }).total - TB.tax.compute({ regime: "new", year: py, age: o.age, salary: o.evLeaveArrInc }).total);
          arrRelief = Math.max(0, now - then);
          arrNote = "Extra tax this year because of the arrears: " + inr(now) + ". The same back pay in " + py + " would have added " + inr(then) + " (new regime, on the income you entered).";
          if (arrRelief > 0) outside.push({ id: "events-arrears-relief", title: "Claim relief for the arrears (section 157, old section 89(1))", rupees: arrRelief, by: "", docs: ["Form 39 for arrears received in tax year 2026-27 onwards (Form 10E for 2025-26 and earlier)", "Statement of the arrears by year", "Your income and tax for each earlier year"],
            how: "File Form 39 (Form 10E for 2025-26 and earlier) before the return, then claim the relief in it. " + arrNote + " This is a rough worked figure with cess; the arrears calculator works it as the form does." });
        }
      }
      detail("leave", { change: chg("leave"), after: R(tot(stL)),
        steps: [["Salary for the " + lv.mo + " months you are paid", "", R(gross * lv.mo / 12)],
          ["Gratuity: tax-free part", o.evLeaveCovered ? "least of ₹20 lakh, 15/26 × last basic × " + lv.yrs + " years (a part year over six months counts as a full year), and received" : "least of ₹20 lakh, ½ × last basic × " + lv.yrs + " completed years, and received", R(lv.gEx)], ["Gratuity: taxable part", "", R(lv.gTax)],
          ["Leave encashment: tax-free part", "least of received, ₹25 lakh and 10 months’ pay", R(lv.lEx)], ["Leave encashment: taxable part", "", R(lv.lTax)],
          ["PF: taxable part", lv.short ? "under 5 years: employer share and interest" : "5 years or more: tax-free", R(lv.eTax)], ["Arrears added this year", "", R(o.evLeaveArr)],
          ["Tax with the event", "", R(tot(stL))], ["Tax change against a full year of pay", "", chg("leave")]],
        notes: ["Gratuity and leave encashment can fall inside their tax-free limits, so many people pay nothing on them. The leave-days cap is not worked here: see the calculators.",
          lv.tds ? "TDS of about " + inr(lv.tds) + " (10%) comes off a PF withdrawal of ₹50,000 or more taken before five years. It is not the final tax: it is set against your tax when you file." : "",
          arrNote, "Income that stops mid-year can leave tax over-deducted: file the return to get a refund, and check whether advance tax is due on any income you still have.",
          "A sabbatical without pay cuts your taxable income, which can bring the rebate into play; the figures above already show it."].filter(Boolean),
        docs: ["Full-and-final settlement statement", "Gratuity and leave encashment calculation sheets", "Form 16 for the months worked", "PF withdrawal or transfer acknowledgment", "Form 39 for arrears relief (Form 10E for 2025-26 and earlier)"],
        dates: ["Within the PF window after you leave: decide between transfer and withdrawal", "Before filing: Form 39 (Form 10E for 2025-26 and earlier) if you claim arrears relief", "Within " + ITR + ": file to claim any refund"],
        risks: ["Gratuity from earlier jobs counts against the same ₹20 lakh career limit; leave encashment against ₹25 lakh.", "Withdrawing PF before five years makes part of it taxable and can break your service count."],
        links: [["gratuity-calculator", "Gratuity calculator"], ["leave-encashment-calculator", "Leave encashment calculator"], ["full-and-final-settlement-calculator", "Full and final settlement calculator"], ["salary-arrears-relief-calculator", "Arrears relief calculator"]] });
    }
    if (o.evAbroad) {
      var stA = evs.filter(function (x) { return x.id === "abroad"; })[0].apply(p0);
      var asRes = tot(cp(stA, { resident: true, other: o.evAbroadFor })), asNr = tot(cp(stA, { resident: false, other: 0 }));
      detail("abroad", { change: chg("abroad"), after: R(tot(stA)), resident: ab.resident, asRes: R(asRes), asNr: R(asNr),
        steps: [["Days in India this tax year", o.evAbroadCit ? "citizen leaving for work abroad: 182 days is the test" : "182 days, or 60 days with 365 in the four years before", (+o.evAbroadDays || 0) + " days"],
          ["Days in India in the four years before", "", (+o.evAbroadPrior || 0) + " days"], ["Likely status on these days", ab.resident ? "resident" : "non-resident", ""],
          ["Tax if resident (foreign pay taxed too)", "", R(asRes)], ["Tax if non-resident (Indian salary only)", "", R(asNr)]],
        notes: ["This is a simple day count. The 120-day rule for people with Indian income over ₹15 lakh, deemed residence, and the resident-but-not-ordinarily-resident (RNOR) years are not worked here: use the residential status calculator.",
          "A non-resident is taxed in India on Indian income, which includes salary for work done in India for the months you were here. Salary paid into an Indian account may be treated as received in India: confirm with a chartered accountant.",
          "Slabs for a non-resident are the same, but there is no 87A rebate and age-based old-regime relief is for residents only; the figures above use the site’s calculator for a non-resident.",
          "An EPF, NPS and bank accounts in India usually need their status updated (NRE/NRO accounts): see the NRI pages."],
        docs: ["Passport stamps and travel record for each day", "Employment letter for work abroad", "Updated KYC and NRE/NRO account papers", "Tax residency certificate, if the country you move to asks for one"],
        dates: ["Keep a day log from the day you leave", "Within " + ITR + ": file as resident or non-resident, whichever the days say"],
        risks: ["Being off by a few days around 182 changes the whole year’s tax treatment.", "Foreign income is taxed in India while you are resident: relief under a tax treaty may apply.", "Mid-year departures need Form 16 for the months in India."],
        links: [["residential-status-calculator", "Residential status calculator"], ["india-days-tracker", "India days tracker"], ["rnor-calculator", "RNOR calculator"], ["nre-nro-calculator", "NRE and NRO calculator"]] });
    }

    var all = actions.concat(outside.filter(function (a) { return a.rupees > 0; }));
    all.sort(function (a, b) { return b.rupees - a.rupees; });
    var total = all.reduce(function (t, a) { return t + a.rupees; }, 0);
    var names = evs.map(function (e) { return e.title.toLowerCase(); });
    var headline = !evs.length ? "Tick the life events that apply to you this year to see their tax effect."
      : total > 0 ? "Across " + names.length + " life event" + (names.length > 1 ? "s" : "") + ", these actions can cut your tax by about ₹" + total.toLocaleString("en-IN") + " this year."
      : "Under the figures entered, none of these events leaves an action that cuts your tax this year.";
    return { v: 1, at: today, year: START, regime: planTax.reg, saving: total, headline: headline, actions: all, empty: false,
      inputs: o, base: base, state: Stax, plan: planTax, eventChange: R(Stax.total - base.total), events: evs.map(function (e) { var d = evDetail[e.id] || {}; d.id = e.id; d.title = e.title; return d; }),
      levers: live, skipped: skipped, outside: outside };
  }

  pro.events = events;
  pro.eventsNorm = norm;
})();

/* Pay calculators, shared sums: CTC to take-home, professional tax by state, HRA, and tax through TB.tax.
   Loaded before pay-*.js. TB.pay.run() does one person's year; the calculators only choose what to ask and show.
   The professional tax table comes from the page's data (TB.T.data().pt), written once in tools/pay.py. */
(function () {
  var T = TB.T, P = (TB.pay = {});

  // Wage ceiling for EPF a month: Rs 25,000 from 17 September 2026 (S.O. 5109(E)); it was Rs 15,000 before.
  P.CEIL = 25000;
  P.OLD_CEIL = 15000;
  P.PF = 0.12;
  P.GRAT = 0.0481; // 15 days' wages for each year of service: 15/26 of a month, spread over 12 months
  P.METRO = "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Ahmedabad";

  var num = function (x) { return typeof x === "number" && isFinite(x) ? x : 0; };
  var round = Math.round;

  // Professional tax for a year, for a person whose fixed pay is `monthly` a month.
  // Returns { annual, kind: "none" | "slab" | "ask", ok: true if the slab is one we checked, name }.
  P.pt = function (code, monthly, opt) {
    opt = opt || {};
    var D = T.data() || {}, tab = D.pt || {}, name = (D.names || {})[code] || "";
    if (opt.override != null && opt.override >= 0 && opt.given) return { annual: round(opt.override), kind: "typed", ok: true, name: name };
    var s = tab[code];
    if (!code || !s) return { annual: 0, kind: "ask", ok: false, name: name, none: true };
    if (s.k === "none") return { annual: 0, kind: "none", ok: true, name: name, why: s.n };
    if (s.k === "ask") return { annual: 0, kind: "ask", ok: false, name: name };
    if (s.w && opt.woman && monthly <= s.w) return { annual: 0, kind: "slab", ok: s.ok === 1, name: name, woman: true };
    var x = s.k === "m" ? monthly : s.k === "h" ? monthly * 6 : monthly * 12, i, row = null;
    for (i = 0; i < s.s.length; i++) { if (s.s[i][0] == null || x <= s.s[i][0]) { row = s.s[i]; break; } }
    if (!row) row = s.s[s.s.length - 1];
    var a;
    if (s.k === "m") a = row[2] != null ? row[1] * 11 + row[2] : row[1] * 12;
    else if (s.k === "h") a = row[1] * 2;
    else a = row[1];
    return { annual: a, kind: "slab", ok: s.ok === 1, name: name };
  };

  // HRA that is tax-free in the old regime: the least of HRA received, rent less 10% of basic, and 50% (metro) or 40% of basic.
  P.hra = function (basic, hra, rent, metro) {
    if (!(rent > 0) || !(hra > 0)) return 0;
    return Math.max(0, Math.min(hra, rent - 0.1 * basic, (metro ? 0.5 : 0.4) * basic));
  };

  // Tax for a year through TB.tax. Returns the engine's result.
  function taxOf(rg, salary, o, ded, hraEx, excess) {
    return TB.tax.compute({ regime: rg, salary: Math.max(0, salary + excess - (rg === "old" ? hraEx : 0)), dedOld: ded, age: o.age || 0 });
  }

  /* One person's year.
     o: ctc, varT (variable pay in the CTC), varPct (share of it paid, default 100), basic (a year; else basicPct of ctc),
        basicPct, hraPct (blank = 50 metro / 40 other), pfCapped, ceil (a month), pfIn (employer PF is inside CTC),
        gratIn, eePf (false: no employee PF), state, woman, ptOver, ptGiven, rent, metro, other80c, dedOther, extra (one-off
        taxable pay in the year: joining bonus, stock), age.
     Returns { err } or the year in full, with .rg.new and .rg.old each holding the tax and take-home. */
  P.run = function (o) {
    var ctc = num(o.ctc), varT = Math.min(num(o.varT), ctc);
    var varPct = o.varPct == null ? 100 : Math.max(0, num(o.varPct));
    var varPaid = round(varT * varPct / 100);
    var basicPct = o.basicPct > 0 ? o.basicPct : 50;
    var basic = o.basic > 0 ? o.basic : round(ctc * basicPct / 100);
    var ceil = o.ceil > 0 ? o.ceil : P.CEIL;
    var pfWage = o.pfCapped ? Math.min(basic, ceil * 12) : basic;
    var erPf = round(pfWage * P.PF), eePf = o.eePf === false ? 0 : round(pfWage * P.PF);
    var grat = round(basic * P.GRAT);
    var inPf = o.pfIn === false ? 0 : erPf, inGr = o.gratIn === false ? 0 : grat;
    var gross = ctc - varT - inPf - inGr;
    if (!(ctc > 0)) return { err: "Enter your CTC to start." };
    if (gross <= 0) return { err: "After employer PF, gratuity and variable pay nothing is left to pay you each month. Check the figures." };
    if (basic > gross) return { err: "Basic pay of " + T.money(basic) + " is more than the " + T.money(gross) + " your fixed pay leaves after PF, gratuity and variable pay. Lower the basic share." };
    var hraPct = o.hraPct > 0 || o.hraGiven ? num(o.hraPct) : (o.metro ? 50 : 40);
    var hra = Math.min(round(basic * hraPct / 100), gross - basic), special = gross - basic - hra;
    var pt = P.pt(o.state, gross / 12, { woman: o.woman, override: o.ptOver, given: o.ptGiven });
    var extra = num(o.extra);
    var excess = Math.max(0, erPf - 750000); // employer PF above Rs 7.5 lakh a year is taxed as salary
    var hraEx = P.hra(basic, hra, num(o.rent), o.metro);
    var c80 = Math.min(150000, eePf + num(o.other80c));
    var dedOld = c80 + pt.annual + num(o.dedOther);
    var out = { ctc: ctc, varT: varT, varPaid: varPaid, basic: basic, hra: hra, special: special, gross: gross, erPf: erPf, eePf: eePf, grat: grat,
      inPf: inPf, inGr: inGr, pfWage: pfWage, pt: pt, hraEx: hraEx, c80: c80, extra: extra, excess: excess, hraPct: hraPct, rg: {} };
    ["new", "old"].forEach(function (rg) {
      var d = rg === "old" ? dedOld : 0;
      var fixed = taxOf(rg, gross, o, d, hraEx, excess);
      var all = taxOf(rg, gross + varPaid + extra, o, d, hraEx, excess);
      var noExtra = extra ? taxOf(rg, gross + varPaid, o, d, hraEx, excess) : all;
      var ptCut = pt.annual;
      var r = { fixed: fixed, all: all, taxFixed: fixed.total, taxAll: all.total, taxVar: all.total - fixed.total,
        taxExtra: all.total - noExtra.total, ti: all.ti, tiFixed: fixed.ti, ptCut: ptCut };
      r.monthly = (gross - eePf - ptCut - fixed.total) / 12;      // in hand each month before variable pay
      r.yearly = gross + varPaid + extra - eePf - ptCut - all.total; // in hand over the year
      r.varNet = varPaid - r.taxVar;
      out.rg[rg] = r;
    });
    out.best = out.rg.old.yearly > out.rg.new.yearly ? "old" : "new";
    out.diff = Math.abs(out.rg.old.yearly - out.rg.new.yearly);
    return out;
  };

  // Month names for the tax year (April first).
  P.MONTHS = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];

  // Read the fields most pay forms share into the options P.run wants.
  P.opts = function (v, id) {
    id = id || "";
    var g = function (k) { return v[k + id]; };
    return {
      ctc: v.ctc, basicPct: v.basicPct, basic: v.basic, hraPct: v.hraPct, hraGiven: !!(v._given && v._given.hraPct),
      pfCapped: v.pf === "cap", pfIn: v.pfIn !== false, gratIn: v.gratIn !== false, state: v.state, woman: !!v.woman,
      ptOver: v.ptx, ptGiven: !!(v._given && v._given.ptx), rent: v.rent, metro: v.city === "metro",
      other80c: v.other80c, dedOther: v.dedOther
    };
  };

  // A table of professional tax in every state at this monthly pay.
  P.ptTable = function (monthly, woman) {
    var D = T.data() || {}, names = D.names || {}, tab = D.pt || {};
    var codes = Object.keys(names).sort(function (a, b) { return names[a] < names[b] ? -1 : 1; });
    var rows = codes.map(function (c) {
      var r = P.pt(c, monthly, { woman: woman });
      var cell = r.kind === "ask" ? "Check your payslip" : r.annual === 0 ? "Nil" : T.money(r.annual);
      var cls = r.kind === "ask" || (r.kind === "slab" && !r.ok) ? "mu" : "";
      return { cls: cls, cells: [names[c], cell + (r.kind === "slab" && !r.ok && r.annual ? " (to check)" : "")] };
    });
    return T.table({ head: ["State or union territory", "Professional tax a year"], rows: rows });
  };
})();

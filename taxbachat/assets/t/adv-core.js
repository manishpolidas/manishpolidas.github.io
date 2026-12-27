/* TaxBachat recommendations: one engine for three pages.
     TB.adv.missing(v)   Am I missing any tax benefits?   /missing-tax-benefits/
     TB.adv.check(v)     Deduction checker                 /deduction-checker/
     TB.adv.plan(v)      Tax-saving plan                   /tax-saving-plan/
   Each is a pure function of the form's values and returns a TB.tool result. Income tax always comes from
   TB.tax.compute: this file only works out what each break allows inside its own limit and any cap it shares
   (80C's ₹1.5 lakh, 80D's limits, the ₹50,000 under 80CCD(1B)...), counting a shared cap once.
   Limits shared across the site come from TB.tax.L; the rest are the figures on the break pages (data/*.py),
   cited on each calculator's page. Names, deadlines and papers come from the page's data (tools/advisor.py).
   TB.adv.input({...}) makes v from plain values and TB.adv.test(name, input, expect) checks a case, so tests can
   run any of the three from any of the three pages. */
(function () {
  var TB = window.TB, L = TB.tax.L;
  var A = (TB.adv = {});

  var LIM = (A.LIM = {
    c80: L.c80, nps1b: L.nps1b, d80: L.d80, d80sr: L.d80Senior, chk: L.checkup, home: L.home24b, tta: L.tta, ttb: L.ttb,
    enpsNew: L.enpsNew, enpsOld: L.enpsOld, enpsGovt: 0.14, retire: L.retireCap, ltcg: L.ltcgExempt, stdOld: L.stdOld,
    dis: 75000, disSev: 125000, ddb: 40000, ddbSr: 100000, eea: 150000, eeb: 150000, ee: 50000, gg: 60000,
    mealMonth: 4400, phoneMonth: 2000, ceaMonth: 3000, hostelMonth: 9000, ptax: 2500, gift: 15000, transport: 180000,
    cash: 2000, advance: 10000, pro: 7500000, trade: 30000000
  });

  // The long-term rate on listed shares and equity funds (112A), from tax.js.
  var LT112A = TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112a"; })[0].rate;

  var M = function (n) { return TB.inr(Math.round(n), true); };
  var pad = function (n) { return (n < 10 ? "0" : "") + n; };
  var copy = function (o) { var x = {}; for (var k in o) x[k] = o[k]; return x; };
  var pos = function (x) { x = +x; return isFinite(x) && x > 0 ? x : 0; };
  var rgName = function (rg) { return rg === "old" ? "old regime" : "new regime"; };
  // 80G (section 133 of the Income-tax Act, 2025): what the 50% gifts count for. 133(2) counts them only up to 10% of
  // adjusted gross total income, which 133(7)(a) defines as gross total income less the deductions "under the
  // provisions of this Chapter" other than this section: 80GG (134), 80GGC parties (137), 80GGA research (135) and the
  // rest come off it; the 100% funds of 133(1)(a) do not. The same rule as donation-deduction-calculator
  // (static/t/donation-calc.js, which also handles the 10%-limited 100% gifts; this engine has no field for those).
  // agti: gross total income less every other Chapter deduction, 80G's own 100% funds left in.
  var g50Of = (A.g50Of = function (g50, agti) { return 0.5 * Math.min(pos(g50), 0.1 * Math.max(0, agti)); });
  // Sections 154(1) (80U), 127(1) (80DD) and 128(1) (80DDB) are for a resident in India only.
  var RES_ONLY = "only for a resident in India";

  // Readers that tolerate missing keys, so a test can pass only the values that matter.
  function rd(v) {
    v = v || {};
    var g = v._given || {};
    return {
      n: function (k) { return pos(v[k]); },
      s: function (k, d) { var x = v[k]; return x == null || x === "" ? d : String(x); },
      b: function (k) { var x = v[k]; return x === true || x === 1 || x === "1" || x === "true"; },
      g: function (k) { return !!g[k]; }
    };
  }
  // Today, or v.asof ("2026-12-08") in tests.
  function asof(v) {
    var m = v && typeof v.asof === "string" && /^(\d{4})-(\d{2})-(\d{2})$/.exec(v.asof);
    var d = m ? new Date(+m[1], +m[2] - 1, +m[3]) : (m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(TB.todayIST()), new Date(+m[1], +m[2] - 1, +m[3]));
    return new Date(d.getFullYear(), d.getMonth(), d.getDate());
  }
  var iso = function (d) { return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); };
  // Months of tax year 2026-27 left, this one included: 4 on 8 December 2026 (December to March); 0 once it is over.
  function monthsLeft(d) { return Math.max(0, Math.min(12, (2027 - d.getFullYear()) * 12 + 3 - d.getMonth())); }
  var YEAR_OVER = "Tax year 2026-27 ended on 31 March 2027: these figures are for that year. What you pay or invest now counts for 2027-28.";
  function monthEnds(d, n) {
    var out = [];
    for (var i = 0; i < n; i++) out.push(iso(new Date(d.getFullYear(), d.getMonth() + i + 1, 0)));
    return out;
  }
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  // The page's data: b = {slug: [name, line, regime, upto, deadline key, papers]}, dl = {key: [label, long, iso, what]}.
  var DATA = null;
  function data() {
    if (DATA) return DATA;
    var d = null;
    try { d = TB.T && TB.T.data ? TB.T.data() : null; } catch (e) { d = null; }
    DATA = d || {};
    DATA.b = DATA.b || {};
    DATA.dl = DATA.dl || {};
    return DATA;
  }
  var info = (A.info = function (slug) {
    var b = data().b[slug] || [];
    return { slug: slug, name: b[0] || slug, line: b[1] || "", regime: b[2] || "", upto: b[3] || 0, dl: b[4] || "", need: b[5] || [] };
  });
  var dlOf = (A.dl = function (key) {
    var d = data().dl[key];
    return d ? { key: key, label: d[0], long: d[1], iso: d[2], what: d[3] } : null;
  });
  var href = function (slug) { return TB.base + slug + "/"; };
  var link = function (slug, text) { return '<a href="' + href(slug) + '">' + TB.esc(text || info(slug).name) + "</a>"; };
  var cap1 = function (s) { return s.charAt(0).toUpperCase() + s.slice(1); };
  function pill(key) {
    var d = key && dlOf(key);
    if (!d) return "";
    return '<span class="pill">' + (d.iso ? "By " + d.long : TB.esc(cap1(d.long))) + "</span>";
  }
  // One break in a list: its name linked to its page, what it is worth, what to do, its deadline.
  function card(o) {
    var meta = [pill(o.dl), o.meta ? "<span>" + o.meta + "</span>" : ""].filter(Boolean);
    return '<div class="adv-it"><p class="adv-h">' + (o.slug ? link(o.slug, o.title) : "<span>" + o.title + "</span>") +
      (o.worth ? "<b>" + o.worth + "</b>" : "") + "</p>" + (o.body ? "<p>" + o.body + "</p>" : "") +
      (meta.length ? '<p class="adv-m">' + meta.join(" ") + "</p>" : "") + "</div>";
  }
  var block = function (h, intro, items) {
    return items.length ? '<div class="adv-sec"><h3>' + h + "</h3>" + (intro ? '<p class="adv-in">' + intro + "</p>" : "") +
      '<div class="adv-list">' + items.join("") + "</div></div>" : "";
  };
  var bullets = function (h, items) {
    return items.length ? '<div class="adv-sec"><h3>' + h + '</h3><ul class="bullets adv-ul">' +
      items.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>" : "";
  };

  /* ---------------------------------------------------------------------------------------------------------
     Am I missing any tax benefits?
     The facts (F) are what someone pays and earns. model() turns them into salary after exemptions, house property,
     other income and deductions in one regime, each cap applied once; tax() hands that to TB.tax.compute.
     Steps (employer NPS, meal cards, filling 80C...) change the facts one after another, so their worths add up. */
  function facts(v) {
    var r = rd(v), S = r.n("salary");
    var basic = r.g("basic") ? r.n("basic") : Math.round(S * 0.5);
    if (S && basic > S) basic = S;
    var live = r.s("live", "res");
    var F = {
      S: S, basic: basic, basicGuess: !r.g("basic") && S > 0, hra: r.n("hra"), rent: r.n("rent"),
      metro: r.s("city", "metro") === "metro", epf: r.g("epf") ? r.n("epf") : r.n("age") >= 60 ? 0 : Math.round(basic * 0.12),
      epfGuess: !r.g("epf") && S > 0 && r.n("age") < 60, enps: r.n("enps"), meal: Math.min(r.n("mealv"), 12 * LIM.mealMonth),
      phone: r.n("phonev"), lta: r.b("lta"), age: r.n("age"), res: live !== "nr", live: live,
      govt: r.s("emp", "pvt") === "govt", filed: r.s("filed", "yes"),
      home: r.n("home"), prin: r.n("prin"), eea: r.b("eea"), parhome: r.b("parhome"),
      kids: Math.min(3, Math.round(+r.s("kids", "0") || 0)), fees: r.n("fees"), girl: r.b("girl"), hostel: r.b("hostel"),
      par: r.s("par", "none") === "none" && (r.n("parprem") || r.n("parmed")) ? "u60" : r.s("par", "none"),
      parAuto: r.s("par", "none") === "none" && !!(r.n("parprem") || r.n("parmed")),
      parprem: r.n("parprem"), parmed: r.n("parmed"),
      prem: r.n("prem"), life: r.n("life"), c80: r.n("c80"), nps: r.n("nps"), sav: r.n("sav"), fd: r.n("fd"),
      edu: r.n("edu"), ev: r.n("ev"), evok: r.b("evok"), don: r.n("don"), don100: r.n("don100"), ggc: r.n("ggc"),
      dis: r.s("dis", "none"), sev: r.s("sev", "40") === "80", ill: r.n("ill"), illsr: r.b("illsr"),
      biz: r.n("biz"), prof: r.s("bizkind", "prof") === "prof", bizexp: r.n("bizexp"), bizexpGiven: r.g("bizexp"),
      ltcg: r.n("ltcg"), stcg: r.n("stcg"), unreal: r.n("unreal"), loss: r.b("loss"), prop: r.b("prop"),
      // What the steps add
      xEnps: 0, xMeal: 0, xPhone: 0, xCea: 0, x80c: 0, x1b: 0, xHra: 0, xPrem: 0, xPar: 0, presum: false
    };
    if (["none", "u60", "60"].indexOf(F.par) < 0) F.par = "none";
    F.profit = !F.biz ? 0 : F.bizexpGiven ? Math.max(0, F.biz - F.bizexp) : presumptive(F);
    return F;
  }
  // Presumptive profit: 50% of a professional's receipts (44ADA, now 58), 6% of a business's digital turnover (44AD).
  function presumptive(F) { return Math.round(F.biz * (F.prof ? 0.5 : 0.06)); }
  function presOk(F) { return F.biz > 0 && F.biz <= (F.prof ? LIM.pro : LIM.trade); }
  function hraOf(F) {
    if (!F.hra || !F.rent) return 0;
    return Math.max(0, Math.min(F.hra, F.rent - 0.1 * F.basic, (F.metro ? 0.5 : 0.4) * F.basic));
  }
  // Your own NPS: the first ₹50,000 under 80CCD(1B); anything more under 80CCD(1), inside 80C, up to 10% of basic.
  function npsOver(F) { return Math.min(Math.max(0, F.nps + F.x1b - LIM.nps1b), 0.1 * F.basic); }
  function pool(F) { return F.epf + F.life + F.fees + F.prin + F.c80 + F.x80c + npsOver(F); }

  // The old regime's claims in the order their worth is worked out: each is worth the tax it takes off after the ones before.
  var OLDKEYS = ["hra", "c80", "nps1b", "enps", "d80s", "d80p", "home", "eea", "e80", "eeb", "tt", "u80", "dd80", "ddb", "gg", "g80"];
  function model(F, rg, upto) {
    var old = rg === "old", n = upto == null ? 99 : upto;
    var on = function (k) { return OLDKEYS.indexOf(k) < n; };
    var c = {}, ex = { meal: F.meal + F.xMeal, phone: F.phone + F.xPhone, hra: 0, cea: 0 };
    if (old) { ex.hra = (on("hra") ? hraOf(F) : 0) + F.xHra; ex.cea = F.xCea; }
    var sal = Math.max(0, F.S - ex.meal - ex.phone - ex.hra - ex.cea);
    var hp = old && on("home") ? -Math.min(F.home, LIM.home) : 0;
    var profit = F.presum ? presumptive(F) : F.profit, other = F.sav + F.fd + profit;
    var pct = old ? (F.govt ? LIM.enpsGovt : LIM.enpsOld) : LIM.enpsNew;
    c.enps = !old || on("enps") ? Math.min(F.enps + F.xEnps, pct * F.basic) : 0;
    if (old) {
      var nps = F.nps + F.x1b, sr = F.age >= 60, psr = F.par === "60";
      c.nps1b = on("nps1b") ? Math.min(nps, LIM.nps1b) : 0;
      c.c80 = on("c80") ? Math.min(pool(F), LIM.c80) : 0;
      c.d80s = on("d80s") ? Math.min(F.prem + F.xPrem, sr ? LIM.d80sr : LIM.d80) : 0;
      c.d80p = on("d80p") && F.par !== "none" ? Math.min(F.parprem + F.xPar + (psr ? F.parmed : 0), psr ? LIM.d80sr : LIM.d80) : 0;
      c.eea = on("eea") && F.eea ? Math.min(Math.max(0, F.home - LIM.home), LIM.eea) : 0;
      c.e80 = on("e80") ? F.edu : 0;
      c.eeb = on("eeb") && F.evok ? Math.min(F.ev, LIM.eeb) : 0;
      c.tt = on("tt") ? (F.res && sr ? Math.min(F.sav + F.fd, LIM.ttb) : Math.min(F.sav, LIM.tta)) : 0;
      var dv = F.sev ? LIM.disSev : LIM.dis;
      // 154(1), 127(1), 128(1): residents only
      c.u80 = on("u80") && F.res && (F.dis === "self" || F.dis === "both") ? dv : 0;
      c.dd80 = on("dd80") && F.res && (F.dis === "dep" || F.dis === "both") ? dv : 0;
      c.ddb = on("ddb") && F.res ? Math.min(F.ill, F.illsr ? LIM.ddbSr : LIM.ddb) : 0;
      // 80GG and 80G are worked on income after the other deductions (gains at special rates left out).
      var gti = Math.max(0, sal - Math.min(sal, LIM.stdOld) + hp + other), before = 0;
      for (var k in c) before += c[k];
      var ati = Math.max(0, gti - before);
      c.gg = on("gg") && !F.hra && F.rent && !F.home ? Math.max(0, Math.min(LIM.gg, 0.25 * ati, F.rent - 0.1 * ati)) : 0;
      // Party gifts (137) come off adjusted gross total income before the 80G 10% limit; 100% funds don't.
      c.g80 = on("g80") ? g50Of(F.don, ati - c.gg - F.ggc) + F.don100 + F.ggc : 0;
    }
    var ded = 0;
    for (var j in c) ded += c[j];
    return { sal: sal, hp: hp, other: other, profit: profit, ded: ded, c: c, ex: ex };
  }
  function tax(F, rg, upto) {
    var m = model(F, rg, upto);
    m.t = TB.tax.compute({ regime: rg, age: F.age, resident: F.res, salary: m.sal, hp: m.hp, other: m.other, ded: m.ded,
      ltcg112a: F.ltcg, stcg111a: F.stcg });
    m.total = m.t.total;
    return m;
  }

  // Steps, tried in this order. Employer steps (emp) change your pay from next month, so this year gets part of
  // their yearly worth; together they can't be more than the taxable allowances you have to restructure.
  var STEPS = [
    { key: "presum", rg: "both", dl: "itrbiz", slug: function (F) { return F.prof ? "presumptive-tax-for-professionals" : "presumptive-tax-for-small-business"; },
      room: function (F) { return F.bizexpGiven && presOk(F) && presumptive(F) < F.profit ? F.profit - presumptive(F) : 0; },
      apply: function (F) { F.presum = true; } },
    { key: "enps", rg: "both", emp: true, dl: "mar31", slug: "employer-nps-contribution",
      room: function (F, rg) {
        if (F.govt || !F.S) return 0;
        var cap = Math.min((rg === "old" ? LIM.enpsOld : LIM.enpsNew) * F.basic, LIM.retire - F.epf);
        return Math.max(0, Math.floor(cap - F.enps));
      }, apply: function (F, a) { F.xEnps += a; } },
    { key: "meal", rg: "both", emp: true, slug: "meal-vouchers",
      room: function (F) { return F.S ? Math.max(0, 12 * LIM.mealMonth - F.meal) : 0; }, apply: function (F, a) { F.xMeal += a; } },
    { key: "phone", rg: "both", emp: true, slug: "phone-and-internet-bills",
      room: function (F) { return F.S && !F.phone ? 12 * LIM.phoneMonth : 0; }, apply: function (F, a) { F.xPhone += a; } },
    { key: "cea", rg: "old", emp: true, slug: "childrens-education-allowance",
      room: function (F) { return F.S && F.kids ? 12 * LIM.ceaMonth * Math.min(F.kids, 2) : 0; }, apply: function (F, a) { F.xCea += a; } },
    { key: "hostel", rg: "old", emp: true, slug: "hostel-allowance",
      room: function (F) { return F.S && F.kids && F.hostel ? 12 * LIM.hostelMonth * Math.min(F.kids, 2) : 0; }, apply: function (F, a) { F.xCea += a; } },
    { key: "c80", rg: "old", dl: "mar31", slug: "section-80c",
      room: function (F) { return Math.max(0, LIM.c80 - pool(F)); }, apply: function (F, a) { F.x80c += a; } },
    { key: "nps1b", rg: "old", dl: "mar31", slug: "nps-extra-50000",
      room: function (F) { return Math.max(0, LIM.nps1b - F.nps - F.x1b); }, apply: function (F, a) { F.x1b += a; } }
  ];
  function runSteps(F0, rg, frac) {
    var F = copy(F0), cur = tax(F, rg), t0 = cur.total, out = [];
    var flex = Math.max(0, F.S - F.basic - F.hra - F.enps - F.meal - F.phone);
    STEPS.forEach(function (s) {
      if (s.rg !== "both" && s.rg !== rg) return;
      var year = Math.round(s.room(F, rg));
      if (s.emp) { year = Math.min(year, Math.round(flex)); flex -= year; }
      if (year <= 0) return;
      var amt = s.emp ? Math.round(year * frac) : year, F2 = copy(F);
      s.apply(F2, amt);
      var nx = tax(F2, rg);
      out.push({ key: s.key, slug: typeof s.slug === "function" ? s.slug(F) : s.slug, emp: !!s.emp, dl: s.dl, year: year, amt: amt,
        worth: Math.max(0, cur.total - nx.total) });
      F = F2; cur = nx;
    });
    return { F: F, t0: t0, t1: cur.total, m: cur, steps: out };
  }

  function stepText(s, F, rg, months, pay) {
    var m = months || 1, when = pay ? "from " + MONTHS[(asofMonth + 1) % 12] : "";
    switch (s.key) {
      case "presum":
        return "Declare " + (F.prof ? "50% of your receipts" : "6% of your turnover received through banks") + " as profit (section " +
          (F.prof ? "44ADA" : "44AD") + ", now 58) instead of receipts less expenses: your taxable profit falls from " + M(F.profit) +
          " to " + M(presumptive(F)) + ". " + (F.prof ? "It is open to professionals with receipts up to ₹75 lakh when no more than 5% comes in cash." :
          "It is open to businesses with turnover up to ₹3 crore when no more than 5% comes in cash. Leave it within five years and you can’t come back for five.");
      case "enps":
        return "Ask your employer to pay " + M(s.year / 12) + " a month of your pay into NPS (up to " + (rg === "old" ? "10" : "14") +
          "% of basic pay" + (rg === "old" ? " in the old regime" : "") + ")" + (pay ? ", " + when : "") + ". It comes off your taxable pay; the money stays in NPS until 60.";
      case "meal":
        return "Ask for meal cards in place of part of your taxable allowance: up to ₹200 a meal, about ₹4,400 a month, tax-free in both regimes.";
      case "phone":
        return "Have your phone bills for official use paid back against the bills, in place of a taxable allowance; tax-free in both regimes. The rule does not name broadband, so ask payroll. The ₹2,000 a month used here is only a planning figure, not a legal limit.";
      case "cea":
        return "Ask for children’s education allowance: ₹3,000 a month for each of up to two children, tax-free in the old regime.";
      case "hostel":
        return "Ask for hostel allowance for a child in a hostel: ₹9,000 a month, tax-free in the old regime.";
      case "c80":
        var opts = ["PPF", "ELSS funds", "a tax-saver FD", "NSC"];
        if (F.girl) opts.unshift("Sukanya Samriddhi for your daughter");
        if (F.age >= 60) opts.push("SCSS");
        return "Put " + M(s.amt) + " more into 80C by 31 March: " + opts.join(", ") + ". " +
          (m > 1 ? "That is about " + M(s.amt / m) + " a month for " + m + " months. " : "") +
          "Only ₹1.5 lakh counts in all, so this fills what’s left.";
      case "nps1b":
        return "Put " + M(s.amt) + " into your own NPS Tier I account by 31 March, on top of 80C" +
          (m > 1 ? " (about " + M(s.amt / m) + " a month)" : "") + ". Most of it stays locked until 60.";
    }
    return "";
  }
  var asofMonth = 0;

  A.missing = function (v) {
    var F = facts(v), r = rd(v);
    var chosen = r.s("regime", "new") === "old" ? "old" : "new", otherRg = chosen === "old" ? "new" : "old";
    if (!F.S && !F.biz && !F.sav && !F.fd && !F.ltcg && !F.stcg)
      return { empty: true, emptySub: "Start with your salary for the year, or your income from work if you are self-employed." };
    var day = asof(v), months = monthsLeft(day), payMonths = Math.max(0, months - 1), frac = months ? payMonths / 12 : 1;
    asofMonth = day.getMonth();
    var now = tax(F, chosen), oth = tax(F, otherRg);
    var nowN = chosen === "new" ? now : oth, nowO = chosen === "old" ? now : oth;
    var rN = runSteps(F, "new", frac), rO = runSteps(F, "old", frac), yN = runSteps(F, "new", 1), yO = runSteps(F, "old", 1);
    var best = rO.t1 < rN.t1 ? "old" : "new", R = best === "old" ? rO : rN, Y = best === "old" ? yO : yN;
    var save = Math.max(0, now.total - R.t1), saveYear = Math.max(0, now.total - Y.t1);
    var yearOf = {};
    Y.steps.forEach(function (s) { yearOf[s.key] = s; });

    // Steps worth taking, in the cheaper regime.
    var steps = R.steps.filter(function (s) { return s.worth >= 1 || (yearOf[s.key] && yearOf[s.key].worth >= 1); });
    var stepCards = steps.map(function (s) {
      var y = yearOf[s.key], w = s.emp ? (s.worth >= 1 ? "about " + M(s.worth) + " this year" : "nothing this year") +
        (y && y.worth > s.worth + 50 ? ", " + M(y.worth) + " a year" : "") : "about " + M(s.worth);
      return card({ slug: s.slug, worth: w, body: stepText(s, R.F, best, months, s.emp), dl: s.dl,
        meta: s.emp ? (payMonths ? payMonths + " month" + (payMonths === 1 ? "" : "s") + " of pay left this year, if your employer offers it" : "From April, if your employer offers it") : "" });
    });

    // What they already pay that counts, with each shared cap's use.
    var mO = tax(F, "old"), claimCards = [], claimTotal = 0;
    var capNote = capNotes(F, mO);
    if (best === "old") {
      var prev = tax(F, "old", 0).total;
      OLDKEYS.forEach(function (k, i) {
        var t = tax(F, "old", i + 1).total, w = prev - t;
        prev = t;
        var amt = k === "hra" ? mO.ex.hra : k === "home" ? -mO.hp : mO.c[k];
        if (!(amt > 0)) return;
        claimTotal += w;
        claimCards.push(card({ slug: claimSlug(k, F), title: k === "gg" ? "Rent with no HRA, section 80GG (now 134)" : null,
          worth: w >= 1 ? "about " + M(w) : "nothing more now", body: capNote[k] || "", dl: info(claimSlug(k, F) || "").dl || "" }));
      });
    } else if (nowN.c.enps > 0) {
      var w0 = tax(copy2(F, { enps: 0 }), "new").total - nowN.total;
      claimTotal = w0;
      claimCards.push(card({ slug: "employer-nps-contribution", worth: "about " + M(w0), body: M(nowN.c.enps) + " of employer NPS comes off your income." }));
    }

    // If you need cover anyway: old-regime breaks that cost money you might spend in any case.
    var extra = [];
    if (best === "old") {
      var base = R.t1;
      if (!F.prem) {
        var l1 = F.age >= 60 ? LIM.d80sr : LIM.d80, F1 = copy(R.F);
        F1.xPrem = l1;
        extra.push(card({ slug: "health-insurance-80d", worth: "up to " + M(base - tax(F1, "old").total),
          body: "A health policy for you, your spouse and children: premiums up to " + M(l1) + " a year come off your income. Buy it for the cover; the tax saving is a bonus.", dl: "mar31" }));
      }
      if (F.par !== "none" && !F.parprem && !F.parmed) {
        var l2 = F.par === "60" ? LIM.d80sr : LIM.d80, F2 = copy(R.F);
        F2.xPar = l2;
        extra.push(card({ slug: "parents-health-insurance-80d", worth: "up to " + M(base - tax(F2, "old").total),
          body: "Pay your parents’ health insurance from your account: up to " + M(l2) + " a year, on top of your own." +
            (F.par === "60" ? " If they have no policy, their medical bills up to ₹50,000 count instead." : ""), dl: "mar31" }));
      }
      if (F.parhome && F.hra && !F.rent) {
        var yr = Math.min(F.hra, (F.metro ? 0.5 : 0.4) * F.basic), rentY = Math.round(yr + 0.1 * F.basic), F3 = copy(R.F);
        F3.xHra = Math.round(yr * frac);
        var w3 = base - tax(F3, "old").total;
        extra.push(card({ slug: "pay-rent-to-your-parents", worth: w3 >= 1 ? "about " + M(w3) + " this year" : "",
          body: "You live in your parents’ home and get HRA. Paying them rent of about " + M(rentY / 12) + " a month, by bank transfer with a written agreement, " +
            "lets you claim HRA. They pay tax on that rent (after a 30% deduction), so it helps most when their income is low." }));
      }
    }

    var also = alsoList(F, best, day);
    // "Not worth it": the old regime's claims when the new regime still costs less.
    var oldClaims = Math.round(mO.ded + mO.ex.hra - mO.hp);
    var lostNote = best === "new" && oldClaims > 0 ? "In the old regime you could claim about " + M(oldClaims) +
      " (HRA, 80C, 80D and the rest), but even with the steps there it costs " + (rO.t1 - rN.t1 < 100 ? "about the same as" : M(rO.t1 - rN.t1) + " more than") + " the new regime, so those breaks aren’t worth chasing this year." : "";

    var planLink = planUrl(F, best, steps);
    var html = block("Steps worth taking", steps.length ? "In the " + rgName(best) + ", which costs you less. Each step is worth what it takes off after the ones above it." : "", stepCards) +
      (steps.length ? "" : '<div class="adv-sec"><h3>Steps worth taking</h3><p class="adv-in">Nothing more to do in the ' + rgName(best) +
        " from what you told us" + (F.S && nowN.total === 0 && best === "new" ? ": you pay no tax in the new regime" : "") + ".</p></div>") +
      block(best === "old" ? "Make sure you claim these" : "Already counted", best === "old" ?
        "From money you already spend. Each counts only once, inside its limit; tell your employer so less tax is cut each month, and claim them in your return." : "", claimCards) +
      (lostNote ? '<div class="adv-sec"><h3>Old-regime breaks</h3><p class="adv-in">' + lostNote + "</p></div>" : "") +
      block("If you need it anyway", "These cost money, so do them only if you would anyway. Old regime only.", extra) +
      bullets("Also check", also) +
      (planLink ? '<p class="adv-go"><a class="btn ghost" href="' + planLink + '">Turn these into a month-by-month plan</a></p>' : "");

    var verdict, sub;
    if (save >= 100) {
      verdict = "You could pay about <em>" + M(save) + " less</em> tax this year";
      sub = M(now.total) + " now in the " + rgName(chosen) + "; about " + M(R.t1) + " in the " + rgName(best) +
        (steps.length ? " with the " + (steps.length === 1 ? "step" : steps.length + " steps") + " below" : "") + "." +
        (saveYear > save + 100 ? " In a full year the same steps are worth about " + M(saveYear) + "." : "");
    } else {
      verdict = "No big gaps: your tax stays about <em>" + M(now.total) + "</em>";
      sub = "You’re in the cheaper regime and use what applies to you" + (saveYear > save + 100 ? "; from next year, the steps below are worth about " + M(saveYear) + " a year" : "") +
        ". Check the list below for anything we couldn’t ask about.";
    }
    var hint = nextDate(F, steps, day, best);
    var work = [["Your tax now", "In the " + rgName(chosen) + ", counting what you told us you pay", now.total],
      ["The same in the " + rgName(otherRg), "", oth.total]];
    if (best !== chosen) work.push(["Change to the " + rgName(best), "Before any steps", R.t0 - now.total]);
    steps.forEach(function (s) { work.push([info(s.slug).name, s.emp ? M(s.amt) + " this year (" + M(s.year) + " a full year)" : M(s.amt), -s.worth]); });
    work.push(["Least tax this year", "In the " + rgName(best) + (steps.length ? ", with the steps" : ""), R.t1]);

    var notes = ["Estimates for tax year 2026-27, before any TDS already cut. Employer steps assume your employer offers them and starts them next month."];
    if (F.basicGuess) notes.push("We took basic pay as half your salary (" + M(F.basic) + "): type yours under Your pay for sharper figures.");
    if (!F.res && (F.dis !== "none" || F.ill)) notes.push("The disability and serious-disease deductions (80U, 80DD, 80DDB; sections 154, 127 and 128) are " + RES_ONLY + ", so they aren’t counted while you live abroad.");
    if (F.parAuto) notes.push("You typed a cost for your parents but left “Parents you look after” on No, so we took them as under 60. Pick their age band for the right limit (₹50,000 if either is 60 or older).");
    if (F.epfGuess) notes.push("We took your EPF as 12% of basic pay (" + M(F.epf) + " a year).");
    if (F.biz && !F.bizexpGiven) notes.push("With no expenses typed, we took your profit at the presumptive rate (" + M(F.profit) + ").");
    if (F.biz || F.prop || F.live !== "res" || F.ltcg + F.stcg > 5e5) notes.push("With business income, a property sale, foreign income or large gains, have a chartered accountant check your return.");
    if (!months) notes.unshift(YEAR_OVER);

    var csv = [["What", "Regime", "Amount this year", "Worth this year (Rs)", "Deadline", "Page"]];
    steps.forEach(function (s) { var d = dlOf(s.dl); csv.push([info(s.slug).name, rgName(best), s.amt, s.worth, d ? d.long : "", TB.site + "/" + s.slug + "/"]); });
    var text = [T0(verdict), T0(sub), ""].concat(steps.map(function (s) { return "- " + info(s.slug).name + ": about " + M(s.worth) + " (" + T0(stepText(s, R.F, best, months, s.emp)) + ")"; }));
    var n = { now: now.total, other: oth.total, newNow: nowN.total, oldNow: nowO.total, newBest: rN.t1, oldBest: rO.t1, newYear: yN.t1, oldYear: yO.t1,
      save: save, saveYear: saveYear, bestOld: best === "old" ? 1 : 0, months: months, payMonths: payMonths, steps: steps.length,
      c80used: Math.min(pool(F), LIM.c80), c80gap: Math.max(0, LIM.c80 - pool(F)), hra: mO.ex.hra, gg: mO.c.gg, g80: mO.c.g80,
      d80s: mO.c.d80s, d80p: mO.c.d80p, nps1b: mO.c.nps1b, tt: mO.c.tt, claims: claimTotal, basic: F.basic, epf: F.epf, profit: F.profit };
    rN.steps.forEach(function (s) { n["n_" + s.key] = s.worth; n["na_" + s.key] = s.amt; });
    rO.steps.forEach(function (s) { n["o_" + s.key] = s.worth; n["oa_" + s.key] = s.amt; });
    return {
      verdict: verdict, sub: sub, html: html, hint: hint, work: work, notes: notes, n: n, csv: csv,
      cmp: [{ label: "Now, " + rgName(chosen), value: now.total, rows: [["Taxable income", now.t.ti]] },
        { label: "New regime, with the steps", value: rN.t1, win: best === "new", rows: [["Steps", rN.steps.filter(function (s) { return s.worth >= 1; }).length]].map(function (x) { return [x[0], String(x[1])]; }) },
        { label: "Old regime, with the steps", value: rO.t1, win: best === "old", rows: [["Steps", String(rO.steps.filter(function (s) { return s.worth >= 1; }).length)]] }],
      text: text.join("\n"),
      share: save >= 100 ? "I could pay about " + M(save) + " less income tax this year. Check what you might be missing:" : "I checked my tax breaks for 2026-27:"
    };
  };
  function T0(h) { return String(h || "").replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim(); }
  function copy2(F, o) { var x = copy(F); for (var k in o) x[k] = o[k]; return x; }
  function claimSlug(k, F) {
    return {
      hra: "hra-exemption", c80: "section-80c", nps1b: "nps-extra-50000", enps: "employer-nps-contribution", d80s: "health-insurance-80d",
      d80p: !F.parprem && F.parmed ? "medical-bills-of-an-uninsured-senior" : "parents-health-insurance-80d", home: "home-loan-interest-24b",
      eea: "affordable-housing-80eea", e80: "education-loan-interest-80e", eeb: "electric-vehicle-loan-interest-80eeb",
      tt: F.res && F.age >= 60 ? "deposit-interest-for-seniors-80ttb" : "savings-interest-80tta", u80: "own-disability-80u",
      dd80: "disabled-dependant-80dd", ddb: "specified-diseases-80ddb", gg: null, g80: F.don ? "donations-80g" : F.don100 ? "relief-funds-80g" : "political-donations-80ggc"
    }[k];
  }
  // How much of each limit is used, and by what.
  function capNotes(F, m) {
    var c = m.c, o = {}, parts = [];
    [[F.epf, "EPF" + (F.epfGuess ? " (taken as 12% of basic)" : "")], [F.life, "life cover"], [F.fees, "tuition fees"],
      [F.prin, "home-loan principal"], [F.c80, "other 80C savings"], [npsOver(F), "NPS over ₹50,000"]].forEach(function (x) {
      if (x[0] > 0) parts.push(x[1] + " " + M(x[0]));
    });
    var p = pool(F);
    o.c80 = M(Math.min(p, LIM.c80)) + " of the ₹1,50,000 limit: " + parts.join(", ") + "." +
      (p > LIM.c80 ? " " + M(p - LIM.c80) + " more gets nothing: the limit is shared." : p < LIM.c80 ? " " + M(LIM.c80 - p) + " of the limit is unused." : "");
    o.hra = "The least of your HRA (" + M(F.hra) + "), rent less 10% of basic (" + M(Math.max(0, F.rent - 0.1 * F.basic)) + ") and " +
      (F.metro ? "50" : "40") + "% of basic (" + M((F.metro ? 0.5 : 0.4) * F.basic) + "). Keep rent receipts; give your landlord’s PAN if rent is over ₹1 lakh a year.";
    o.nps1b = M(c.nps1b) + " of the extra ₹50,000 for your own NPS.";
    o.enps = M(c.enps) + " of employer NPS, within " + (F.govt ? "14" : "10") + "% of basic pay in the old regime.";
    o.d80s = M(c.d80s) + " of " + M(F.age >= 60 ? LIM.d80sr : LIM.d80) + " for you, your spouse and children.";
    o.d80p = M(c.d80p) + " of " + M(F.par === "60" ? LIM.d80sr : LIM.d80) + " for your parents, a separate limit.";
    o.home = M(Math.min(F.home, LIM.home)) + " of the ₹2,00,000 limit for a home you live in" + (F.home > LIM.home ? "; you pay " + M(F.home) + "." : ".");
    o.eea = M(c.eea) + " of interest above ₹2 lakh, for a loan sanctioned between April 2019 and March 2022.";
    o.e80 = "All the interest, with no limit, for up to eight years.";
    o.eeb = M(c.eeb) + " of interest, up to ₹1,50,000, for a loan sanctioned from April 2019 to March 2023.";
    o.tt = F.res && F.age >= 60 ? M(c.tt) + " of ₹50,000 of bank and post office interest." : M(c.tt) + " of ₹10,000 of savings-account interest (FD interest doesn’t count).";
    o.u80 = "A flat " + M(c.u80) + " with a disability certificate, however much you spend.";
    o.dd80 = M(c.dd80) + " with the dependant’s disability certificate. The 2025 Act says “up to” this amount, where the old 80DD gave a flat sum: keep the bills for their care.";
    o.ddb = M(c.ddb) + ", with a specialist’s prescription; insurance payouts come off it.";
    o.gg = "The least of ₹60,000, 25% of your income and rent over 10% of your income. File Form 10BA (now Form No. 31) on the e-filing portal and enter its acknowledgement number in Schedule 80GG of your return.";
    var full = [F.don100 ? M(F.don100) + " to relief funds" : "", F.ggc ? M(F.ggc) + " to political parties" : ""].filter(Boolean).join(" and ");
    o.g80 = (F.don ? "Half of " + M(Math.min(F.don, (c.g80 - F.don100 - F.ggc) * 2)) + " given to charities" : "") + (F.don && full ? ", plus " : "") +
      (full ? full + " in full" : "") + (F.don && F.ggc ? "; party gifts come off your income before the charities’ 10% limit" : "") +
      ". Never in cash over ₹2,000, and nothing to a party in cash.";
    return o;
  }
  function alsoList(F, best, day) {
    var a = [], add = function (slug, text) { a.push(link(slug) + ": " + (text || info(slug).line)); };
    if (F.filed === "no" && iso(day) <= "2026-12-31") add("belated-return-2025-26");
    else if (F.filed === "no") a.push(link("return-routes-2025-26", "Your 2025-26 options today") + ": the last day for a belated 2025-26 return was 31 December 2026.");
    else if (iso(day) <= "2027-03-31") add("revised-return-2025-26", "missed a deduction in last year’s return? A revised return for 2025-26 can be filed until 31 March 2027.");
    else a.push(link("return-routes-2025-26", "Your 2025-26 options today") + ": the revised return window for 2025-26 closed on 31 March 2027.");
    if (F.S && best === "old") add("claim-what-your-employer-missed");
    if (F.lta) add("leave-travel-allowance");
    if (F.rent && F.home) add("hra-and-home-loan-together");
    if (F.home > LIM.home || F.prin > LIM.c80) add("joint-home-loan");
    if (best === "old" && (F.prem || F.parprem)) add("preventive-health-check-up");
    if (F.par === "60" && !F.parprem && best === "old") add("medical-bills-of-an-uninsured-senior");
    if (F.dis !== "none" && F.S) add("transport-allowance-for-employees-with-a-disability");
    if (F.unreal && F.ltcg < LIM.ltcg) {
      var h = Math.min(F.unreal, LIM.ltcg - F.ltcg);
      add("harvest-long-term-gains", "sell and buy back up to " + M(h) + " of long-term gains on shares or equity funds by 31 March: they’re tax-free now, and it saves about " +
        M(h * LT112A * (1 + L.cess)) + " of tax when you sell later.");
    }
    if (F.loss && (F.ltcg > LIM.ltcg || F.stcg)) add("tax-loss-harvesting");
    if (F.prop) { add("section-54-new-house"); add("section-54ec-bonds"); add("capital-gains-account-scheme"); }
    if (F.biz) {
      if (!F.bizexpGiven) add(F.prof ? "presumptive-tax-for-professionals" : "presumptive-tax-for-small-business");
      add("home-office-costs-for-freelancers");
    }
    if (F.biz || F.ltcg + F.stcg > 0 || F.fd > 2e5) {
      if (F.age >= 60 && !F.biz) add("no-advance-tax-for-seniors");
      else add(monthsLeft(day) > 3 ? "advance-tax" : "advance-tax-by-15-march");
    }
    if (F.live === "nr") { add("nre-and-fcnr-interest"); add("dtaa-relief-and-foreign-tax-credit"); }
    if (F.live === "back") { add("rnor-status-on-return"); add("foreign-retirement-accounts-89a"); }
    if (F.age >= 60) { add("form-15g-15h"); if (F.age >= 75) add("no-return-at-75-with-pension-and-interest"); }
    add("check-ais-and-form-26as");
    return a;
  }
  // The next date that matters for what was shown.
  function nextDate(F, steps, day, best) {
    var today = iso(day), keys = [];
    if (F.filed === "no") keys.push(["dec31", "Last day to file your 2025-26 return late, with a fee."]);
    if ((F.biz && !(F.age >= 60 && false)) || F.ltcg + F.stcg > 0) keys.push(["dec15", "Advance tax: 75% of the year’s tax not covered by TDS should be paid by now, if that tax is ₹10,000 or more."],
      ["mar15", "Advance tax: all of the year’s tax not covered by TDS, if it is ₹10,000 or more."]);
    if (steps.some(function (s) { return s.dl === "mar31"; }) || best === "old") keys.push(["mar31", "Last day to invest or pay for this year’s deductions: 80C, NPS, health insurance, donations."]);
    keys.push(["itr", "Your 2026-27 return is due (31 August with business income)."]);
    if (F.biz) keys.push(["itrbiz", "Your 2026-27 return with business income is due (31 October with a tax audit)."]);
    var hit = null;
    keys.forEach(function (k) { var d = dlOf(k[0]); if (d && d.iso >= today && (!hit || d.iso < hit[0].iso)) hit = [d, k[1]]; });
    // After the due date, up to the last day for a late return: the past form.
    if (!hit && today > "2027-07-31" && today <= "2027-12-31")
      return "<b>Your 2026-27 return was due on 31 July 2027</b> (31 August with business income). A late return is possible until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh.";
    if (!hit) return "";
    return "<b>Next date: " + hit[0].long + ".</b> " + hit[1];
  }
  function planUrl(F, best, steps) {
    var p = ["salary=" + Math.round(F.S), "regime=" + best], i = 0;
    if (F.age) p.push("age=" + Math.round(F.age));
    if (!F.basicGuess && F.basic) p.push("basic=" + Math.round(F.basic));
    steps.forEach(function (s) { if (s.key !== "presum" && s.amt > 0) { i++; p.push("b_" + i + "=" + s.slug, "amt_" + i + "=" + Math.round(s.amt)); } });
    return i ? TB.base + "tax-saving-plan/?" + p.join("&") : "";
  }

  /* ---------------------------------------------------------------------------------------------------------
     Deduction checker: what you plan to claim, each against its limit, its shared cap and its regime. */
  A.check = function (v) {
    var r = rd(v), S = r.n("salary"), O = r.n("other"), age = r.n("age"), res = r.s("res", "res") !== "nr";
    var govt = r.s("emp", "pvt") === "govt", sav = r.n("sav"), fd = r.n("fd");
    if (!S && !O && !sav && !fd) return { empty: true, emptySub: "Enter your salary or other income, then what you plan to claim." };
    var basic = r.g("basic") ? r.n("basic") : Math.round(S * 0.5);
    if (S && basic > S) basic = S;
    var rows = [], flags = [], used = [], n = {};
    var bad = function (t) { flags.push('<span class="bad">Check:</span> ' + t); };
    var good = function (t) { flags.push('<span class="ok">Fine:</span> ' + t); };
    var row = function (slug, label, entered, old, nw, cls) {
      if (!entered && !old && !nw) return;
      rows.push({ cls: cls || (old || nw ? "" : "mu"), label: label, e: entered,
        cells: [(slug ? link(slug, label) : label) + (entered ? '<small class="adv-sm">You entered ' + M(entered) + "</small>" : ""), old, nw] });
      if (slug && used.indexOf(slug) < 0) used.push(slug);
    };

    // HRA, or 80GG with no HRA
    var hra = r.n("hra"), rent = r.n("rent"), metro = r.s("city", "metro") === "metro", own = r.b("ownhome");
    var hraEx = hra && rent ? Math.max(0, Math.min(hra, rent - 0.1 * basic, (metro ? 0.5 : 0.4) * basic)) : 0;
    if (hra && !rent) bad("you get HRA but entered no rent: with no rent paid there is no exemption.");
    if (hra && rent && rent <= 0.1 * basic) bad("rent of " + M(rent) + " is no more than 10% of basic pay (" + M(0.1 * basic) + "), so none of your HRA is exempt.");
    if (hraEx && rent > 1e5) good("rent over ₹1 lakh a year: give your employer your landlord’s PAN.");
    if (hraEx && own) bad("you own a home in this city and claim HRA: it is allowed, but expect questions; keep the rent agreement and bank records.");

    // 80C and the NPS split
    var items80 = [["epf", "epf-and-vpf", "EPF and VPF"], ["ppf", "ppf", "PPF"], ["elss", "elss", "ELSS funds"],
      ["life", "life-insurance-premium", "Life insurance premiums"], ["fees", "childrens-tuition-fees", "Children’s tuition fees"],
      ["prin", "home-loan-principal-and-stamp-duty", "Home-loan principal"], ["stamp", "home-loan-principal-and-stamp-duty", "Stamp duty and registration"],
      ["nsc", "nsc", "NSC"], ["tsfd", "tax-saver-fd", "Tax-saver FD"], ["ssy", "sukanya-samriddhi", "Sukanya Samriddhi"],
      ["scss", "senior-citizens-savings-scheme", "SCSS"], ["ulip", "section-80c", "ULIP premiums"], ["c80ccc", "section-80c", "Pension plans (80CCC)"]];
    var sa = r.n("sa"), kids = r.s("kids", "2");
    var vats = r.n("vats"), own1b = r.n("nps1b"), nps1 = r.n("nps1"), ownNps = own1b + nps1;
    // TB.tax.npsOwn: the ₹50,000 of 80CCD(1B) first, the rest under 80CCD(1) inside 80C (the rule every page shares)
    var room1b = Math.max(0, LIM.nps1b - Math.min(vats, LIM.nps1b)), ccd1cap = S ? 0.1 * basic : 0.2 * O;
    var npsSplit = TB.tax.npsOwn(ownNps, ccd1cap, 0, room1b), to1b = npsSplit.b1, ccd1 = npsSplit.ccd1;
    var left = LIM.c80, poolIn = 0, entered80 = 0, c80 = 0;
    items80.forEach(function (x) {
      var a = r.n(x[0]), ok = a;
      if (!a) return;
      if ((x[0] === "life" || x[0] === "ulip") && sa && a > 0.1 * sa) { ok = 0.1 * sa; bad((x[0] === "ulip" ? "ULIP premiums too: " : "") + "only premiums up to 10% of the sum assured count (" + M(ok) + " of " + M(a) + "); the limit is 15% if the person insured has a disability or a specified illness (policies issued from 1 April 2013), and policies taken before April 2012 have other limits."); }
      if (x[0] === "ppf" && a > LIM.c80) { ok = LIM.c80; bad("PPF takes ₹1.5 lakh a year at most: the " + M(a - LIM.c80) + " above it earns no interest and gets no deduction."); }
      if (x[0] === "scss" && age && age < 60) bad("SCSS is for people 60 or older (55 to 60 for some who retired early).");
      if (x[0] === "fees" && kids === "3") bad("each parent can count tuition fees for two children only: leave out the third child’s fees.");
      entered80 += a; poolIn += ok;
      var t = Math.min(ok, left);
      left -= t; c80 += t;
      row(x[1], x[2], a, t, 0);
    });
    if (ccd1 > 0 || nps1 > 0) {
      var t1 = Math.min(ccd1, left);
      left -= t1; c80 += t1; entered80 += ownNps - to1b; poolIn += ccd1;
      row("nps-extra-50000", "Your NPS under 80CCD(1)", ownNps - to1b, t1, 0);
      if (ownNps - to1b > ccd1) bad("your own NPS under 80CCD(1) is capped at 10% of basic pay (" + M(ccd1cap) + ").");
    }
    if (entered80) row(null, "<b>80C total, one ₹1.5 lakh limit</b>", entered80, c80, 0, "hi");
    if (poolIn > LIM.c80) bad("your 80C items add up to " + M(poolIn) + ", but only ₹1,50,000 counts, so " + M(poolIn - LIM.c80) + " saves nothing. Your own NPS has a separate ₹50,000 under 80CCD(1B).");
    else if (poolIn && poolIn < LIM.c80) good(M(LIM.c80 - poolIn) + " of the 80C limit is unused: PPF, ELSS or a tax-saver FD by 31 March would fill it.");
    var v1b = Math.min(vats, LIM.nps1b), b1 = v1b + to1b;
    if (vats) row("nps-vatsalya", "NPS Vatsalya", vats, v1b, 0);
    if (own1b || to1b) row("nps-extra-50000", "Your NPS, extra ₹50,000 (80CCD(1B))", own1b, to1b, 0);
    if (vats > LIM.nps1b) bad("NPS Vatsalya counts only inside the ₹50,000 under 80CCD(1B): " + M(vats - LIM.nps1b) + " gets nothing.");
    if (own1b > to1b && ccd1 > 0) good("we counted " + M(to1b) + " of your NPS under 80CCD(1B) and the rest under 80CCD(1), inside 80C: that order gives you the most.");
    if (vats && own1b) good("NPS Vatsalya and your own NPS share the same ₹50,000; we counted Vatsalya first.");

    // Employer NPS, both regimes
    var enps = r.n("enps"), eOld = Math.min(enps, (govt ? LIM.enpsGovt : LIM.enpsOld) * basic), eNew = Math.min(enps, LIM.enpsNew * basic);
    row("employer-nps-contribution", "Employer NPS (80CCD(2))", enps, eOld, eNew);
    if (enps > eNew) bad("employer NPS above 14% of basic pay (" + M(LIM.enpsNew * basic) + ") is taxed as pay.");
    else if (enps > eOld) bad("in the old regime employer NPS counts up to " + (govt ? "14" : "10") + "% of basic pay (" + M(eOld) + "); the new regime allows 14%.");
    var epf = r.n("epf");
    if (enps && epf + enps > LIM.retire) bad("employer EPF, NPS and superannuation above ₹7.5 lakh a year in all are taxed as a perk (we took your employer’s EPF as equal to yours).");

    // 80D. The limit for you and your family is ₹50,000 if anyone it covers is a senior citizen (126(8)(a)): you or, with
    // "spouse 60 or older" ticked, your spouse. Medical bills count only for a senior with no health insurance of their own
    // (126(2)(c), (d) and (7)); a premium in the same group for someone else (the children, the other parent) doesn't stop
    // them, as on health-insurance-80d-calculator and parents-tax-planner. One field can't say whose bills they are, so
    // the flag says which bills to leave out.
    var ssr = age >= 60 || r.b("spsen");
    var selfLim = ssr ? LIM.d80sr : LIM.d80, page = r.s("page", "u60"), parLim = page === "60" ? LIM.d80sr : LIM.d80;
    var d80s = r.n("d80s"), d80sc = r.n("d80sc"), smed = r.n("smed"), d80p = r.n("d80p"), d80pc = r.n("d80pc"), pmed = r.n("pmed");
    if (d80sc + d80pc > LIM.chk) bad("check-ups count up to ₹5,000 in all, for the whole family and parents together.");
    var sm = ssr ? smed : 0, pm = page === "60" ? pmed : 0;
    if (smed && !ssr) bad("medical bills count under 80D only for someone 60 or older with no health insurance.");
    if (smed && ssr && d80s) good("we counted the medical bills as well as the premium. Section 126(7) allows that only when the bills are for a senior (60 or older) whom no policy of yours insures, say your premium is for your children alone. If the policy covers the person whose bills these are, only the premium counts: take those bills out.");
    if (pmed && page !== "60") bad("parents’ medical bills count only if a parent is 60 or older and has no health insurance.");
    if (pmed && page === "60" && d80p) good("we counted your parents’ medical bills as well as the premium. Section 126(7) allows that only when the bills are for a parent, 60 or older, whom the premium doesn’t insure (one parent insured, the other not). Bills for a parent the policy covers don’t count: take those out.");
    // The ₹5,000 for check-ups (section 126(3)) is one aggregate for both limits: your check-ups use only the part of it
    // that fits under your own limit after premiums and bills, and your parents' check-ups get the rest (as on
    // health-insurance-80d-calculator; until 23 Dec 2026 a check-up that counted for nothing still used up the ₹5,000).
    var sL = selfLim, a1 = Math.min(d80s, sL); sL -= a1;
    var a3 = Math.min(sm, sL); sL -= a3;
    var a2 = Math.min(d80sc, LIM.chk, sL);
    var chkP = Math.min(d80pc, LIM.chk - a2);
    row("health-insurance-80d", "Health insurance, you and family", d80s, a1, 0);
    row("preventive-health-check-up", "Check-ups, you and family", d80sc, a2, 0);
    row("medical-bills-of-an-uninsured-senior", "Medical bills, you or your spouse (60+, no insurance)", smed, a3, 0);
    var pL = parLim, p1 = Math.min(d80p, pL); pL -= p1;
    var p3 = Math.min(pm, pL); pL -= p3;
    var p2 = Math.min(chkP, pL);
    row("parents-health-insurance-80d", "Parents’ health insurance", d80p, p1, 0);
    row("preventive-health-check-up", "Parents’ check-ups", d80pc, p2, 0);
    row("medical-bills-of-an-uninsured-senior", "Parents’ medical bills (60+, no insurance)", pmed, p3, 0);
    var d80self = a1 + a2 + a3, d80par = p1 + p2 + p3;
    if (d80s + d80sc + sm > selfLim) bad("your own 80D is capped at " + M(selfLim) + (ssr ? "" : " (₹50,000 if you or your spouse is 60 or older)") + ": " + M(d80s + d80sc + sm - d80self) + " gets nothing.");
    if (d80p + chkP + pm > parLim) bad("your parents’ 80D is capped at " + M(parLim) + (page === "60" ? "" : " (₹50,000 if either is 60 or older)") + ".");
    if (r.b("cash80d")) bad("premiums paid in cash don’t count under 80D (check-ups can be paid in cash).");

    // Loans
    var home = r.n("home"), hp = Math.min(home, LIM.home), eea = r.b("eeaok") ? Math.min(Math.max(0, home - LIM.home), LIM.eea) : 0;
    row("home-loan-interest-24b", "Home-loan interest (24(b))", home, hp, 0);
    if (eea) row("affordable-housing-80eea", "Extra home-loan interest (80EEA)", Math.max(0, home - LIM.home), eea, 0);
    if (home > LIM.home && !eea) bad("only ₹2,00,000 of interest counts for a home you live in; " + M(home - LIM.home) + " gets nothing unless your loan qualifies for 80EEA.");
    if (r.b("eeaok") && home <= LIM.home) good("80EEA adds to the ₹2 lakh only once your interest is above it.");
    var edu = r.n("edu"), ev = r.n("ev"), eeb = r.b("evok") ? Math.min(ev, LIM.eeb) : 0;
    row("education-loan-interest-80e", "Education-loan interest (80E)", edu, edu, 0);
    row("electric-vehicle-loan-interest-80eeb", "Electric vehicle loan interest (80EEB)", ev, eeb, 0);
    if (ev && !r.b("evok")) bad("80EEB is only for EV loans sanctioned between 1 April 2019 and 31 March 2023.");
    if (ev > LIM.eeb && r.b("evok")) bad("80EEB is capped at ₹1,50,000 of interest a year.");

    // Interest
    var tt = 0, ttb = res && age >= 60;
    if (ttb) { tt = Math.min(sav + fd, LIM.ttb); row("deposit-interest-for-seniors-80ttb", "Bank and post office interest (80TTB)", sav + fd, tt, 0); }
    else {
      tt = Math.min(sav, LIM.tta);
      row("savings-interest-80tta", "Savings-account interest (80TTA)", sav, tt, 0);
      if (fd) { row("savings-interest-80tta", "FD and RD interest", fd, 0, 0, "mu"); bad("FD and RD interest doesn’t count under 80TTA" + (res ? "; from 60 it counts under 80TTB." : ".")); }
    }
    if (sav + fd) good("interest is income too: we added " + M(sav + fd) + " to your income in both regimes.");

    // Disability and illness
    var u = r.s("u80", "none"), dd = r.s("dd80", "none");
    var u80in = u === "80" ? LIM.disSev : u === "40" ? LIM.dis : 0, dd80in = dd === "80" ? LIM.disSev : dd === "40" ? LIM.dis : 0;
    // 154(1), 127(1), 128(1): residents only
    var u80 = res ? u80in : 0, dd80 = res ? dd80in : 0;
    row("own-disability-80u", "Your own disability (80U)", u80in, u80, 0);
    row("disabled-dependant-80dd", "A dependant’s disability (80DD)", dd80in, dd80, 0);
    if (dd80) good("80DD can’t be claimed for a dependant who claims 80U for themselves.");
    var ddbIn = r.n("ddb"), ddbCap = r.b("ddbsr") ? LIM.ddbSr : LIM.ddb, ddb = res ? Math.max(0, Math.min(ddbIn, ddbCap) - r.n("ddbins")) : 0; // 128(3): insurance comes off the deduction
    row("specified-diseases-80ddb", "Treatment of a specified disease (80DDB)", ddbIn, ddb, 0);
    if (!res && (u80in || dd80in || ddbIn)) bad("80U, 80DD and 80DDB (sections 154, 127 and 128) are " + RES_ONLY + ": a non-resident gets none of them.");
    else if (ddbIn > ddbCap) bad("80DDB is capped at " + M(ddbCap) + (r.b("ddbsr") ? "" : " (₹1,00,000 for a patient 60 or older)") + ".");
    if (r.n("ddbins") && res) good("insurance paid for the treatment (" + M(r.n("ddbins")) + ") comes off what you can claim.");

    // 80GG and 80G need income after the other deductions
    var sal = Math.max(0, S - hraEx), oth = O + sav + fd;
    var gti = Math.max(0, sal - Math.min(sal, LIM.stdOld) - hp + oth);
    var before = c80 + b1 + eOld + d80self + d80par + eea + edu + eeb + tt + u80 + dd80 + ddb, ati = Math.max(0, gti - before);
    var gg = 0;
    if (!hra && rent) {
      if (own || home) bad("80GG isn’t allowed when you own a home in the city where you live, or claim a home you live in elsewhere.");
      else {
        gg = Math.max(0, Math.min(LIM.gg, 0.25 * ati, rent - 0.1 * ati));
        good("with no HRA in your pay, rent counts under 80GG: the least of ₹60,000, 25% of your income and rent over 10% of it. File Form 10BA (now Form No. 31) on the e-filing portal and enter its acknowledgement number in Schedule 80GG of your return.");
      }
      row(null, "Rent with no HRA (80GG, now 134)", rent, gg, 0);
    } else if (hra || rent) row("hra-exemption", "HRA exemption", rent, hraEx, 0);
    // Adjusted gross total income (133(7)(a)): less 80GG and the party gifts (137), not 80G's own 100% funds
    var g50 = r.n("g50"), g100 = r.n("g100"), ggc = r.n("ggc"), agti = Math.max(0, ati - gg - ggc);
    var g80 = g50Of(g50, agti), q50 = 2 * g80;
    row("donations-80g", "Donations to charities (80G, 50%)", g50, g80, 0);
    row("relief-funds-80g", "Relief funds (80G, 100%)", g100, g100, 0);
    row("political-donations-80ggc", "Political parties (80GGC)", ggc, ggc, 0);
    if (g50 > q50) bad("donations to most charities count only up to 10% of your income after other deductions (" + M(0.1 * agti) + "), and then half of that.");
    if (g50 || g100) good("each 80G donation needs Form 114 (once Form 10BE) from the charity, under your PAN.");
    if (r.b("gcash")) bad("a cash donation over ₹2,000 gets nothing under 80G, and political donations in cash get nothing at all.");

    var g80all = g80 + g100 + ggc;
    var dedOld = before + gg + g80all, dedNew = eNew;
    var allowOld = hraEx + hp + dedOld, allowNew = dedNew;
    var o = { salary: S, other: oth, age: age, resident: res };
    var base = TB.tax.both(o);
    var tOld = TB.tax.compute({ regime: "old", age: age, resident: res, salary: sal, hp: -hp, other: oth, ded: dedOld });
    var tNew = TB.tax.compute({ regime: "new", age: age, resident: res, salary: S, other: oth, ded: dedNew });
    var savedOld = base.old.total - tOld.total, savedNew = base["new"].total - tNew.total, bestOld = tOld.total < tNew.total;
    var entered = 0;
    rows.forEach(function (x) { if (x.cls !== "hi" && typeof x.e === "number") entered += x.e; });

    var papers = [];
    used.forEach(function (s) { info(s).need.forEach(function (p) { if (papers.indexOf(p) < 0) papers.push(p); }); });
    if (gg) papers.push("Rent receipts, and the acknowledgement number of Form 10BA (now Form No. 31) for Schedule 80GG");
    var html = (flags.length ? '<div class="adv-sec"><h3>What to check</h3><ul class="bullets adv-ul">' + flags.map(function (f) { return "<li>" + f + "</li>"; }).join("") + "</ul></div>" : "") +
      (papers.length ? '<div class="adv-sec"><h3>Papers to keep</h3><ul class="bullets adv-ul">' + papers.map(function (p) { return "<li>" + TB.esc(p) + "</li>"; }).join("") + "</ul></div>" : "");
    var verdict = allowOld ? "You can claim about <em>" + M(allowOld) + "</em> in the old regime" : allowNew ? "You can claim <em>" + M(allowNew) + "</em> in either regime" : "Nothing you entered counts <em>yet</em>";
    var sub = allowOld ? "That takes " + M(savedOld) + " off your tax there. In the new regime " + (allowNew ? "only employer NPS counts (" + M(allowNew) + "), saving " + M(savedNew) : "none of it counts") +
      ". With these you’d pay " + M(tOld.total) + " in the old regime and " + M(tNew.total) + " in the new: the " + (bestOld ? "old" : "new") + " regime is cheaper by " + M(Math.abs(tOld.total - tNew.total)) + "." :
      "Add what you plan to invest, pay or claim this year.";
    var bads = flags.filter(function (f) { return f.indexOf('class="bad"') >= 0; }).length;
    Object.assign(n, { allowOld: allowOld, allowNew: allowNew, taxOld: tOld.total, taxNew: tNew.total, baseOld: base.old.total, baseNew: base["new"].total,
      savedOld: savedOld, savedNew: savedNew, bestOld: bestOld ? 1 : 0, c80: c80, c80in: poolIn, ccd1: Math.min(ccd1, c80), nps1b: b1, enpsOld: eOld, enpsNew: eNew,
      d80s: d80self, d80p: d80par, home: hp, eea: eea, e80: edu, eeb: eeb, tt: tt, u80: u80, dd80: dd80, ddb: ddb, hra: hraEx, gg: gg, g80: g80all, flags: bads });
    return {
      verdict: verdict, sub: sub, html: html, n: n,
      cmp: [{ label: "Old regime, with these", value: tOld.total, win: bestOld, rows: [["Counts", allowOld], ["Tax saved", savedOld]] },
        { label: "New regime, with these", value: tNew.total, win: !bestOld, rows: [["Counts", allowNew], ["Tax saved", savedNew]] }],
      table: rows.length ? { head: ["Deduction", "Old regime", "New regime"], rows: rows, foot: ["Total (you entered " + M(entered) + ")", allowOld, allowNew] } : null,
      hint: bads ? "<b>" + bads + " thing" + (bads === 1 ? "" : "s") + " to fix.</b> See What to check below; the totals already leave out what doesn’t count." : "",
      work: [["Income", "Salary " + M(S) + (oth ? " and other income " + M(oth) : ""), S + oth],
        ["Old regime tax with no deductions", "", base.old.total], ["Less what counts in the old regime", "HRA, home-loan interest and Chapter VI-A deductions", -allowOld],
        ["Old regime tax with them", "", tOld.total], ["New regime tax with no deductions", "", base["new"].total],
        ["Less what counts in the new regime", "Employer NPS only", -allowNew], ["New regime tax with them", "", tNew.total]],
      notes: ["Tax year 2026-27. We count each item once, inside its own limit and any limit it shares; amounts over a limit are shown but not counted.",
        S && !r.g("basic") ? "We took basic pay as half your salary (" + M(basic) + "), for HRA and the NPS limits." : ""].filter(Boolean),
      csv: [["Deduction", "You entered", "Counts, old regime", "Counts, new regime"]].concat(rows.map(function (x) { return [T0(x.label), x.e, x.cells[1], x.cells[2]]; }),
        [["Total", entered, allowOld, allowNew], ["Tax with these", "", tOld.total, tNew.total], ["Tax saved", "", savedOld, savedNew]]),
      share: "My deductions for 2026-27: about " + M(allowOld) + " count in the old regime. Check yours:"
    };
  };

  /* ---------------------------------------------------------------------------------------------------------
     Tax-saving plan: the breaks you pick, filled into their limits in the order you list them. */
  // group, and kind: inv (money you put in by 31 March), loan (interest or EMIs you pay anyway),
  // pay (your pay is set up this way), claim (you claim it on your return)
  var PMAP = (A.PMAP = {
    "section-80c": ["c80", "inv"], ppf: ["c80", "inv"], elss: ["c80", "inv"], nsc: ["c80", "inv"], "tax-saver-fd": ["c80", "inv"],
    "life-insurance-premium": ["c80", "inv"], "sukanya-samriddhi": ["c80", "inv"], "senior-citizens-savings-scheme": ["c80", "inv"],
    "childrens-tuition-fees": ["c80", "inv"], "epf-and-vpf": ["c80", "pay"], "home-loan-principal-and-stamp-duty": ["c80", "loan"],
    "nps-extra-50000": ["nps1b", "inv"], "nps-vatsalya": ["nps1b", "inv"], "employer-nps-contribution": ["enps", "pay"],
    "health-insurance-80d": ["d80s", "inv"], "preventive-health-check-up": ["chk", "inv"], "medical-bills-of-an-uninsured-senior": ["sbill", "inv"],
    "parents-health-insurance-80d": ["d80p", "inv"],
    "home-loan-interest-24b": ["home", "loan"], "loan-from-family-for-a-home": ["home", "loan"], "affordable-housing-80eea": ["eea", "loan"],
    "first-home-loan-80ee": ["ee", "loan"], "education-loan-interest-80e": ["e80", "loan"], "electric-vehicle-loan-interest-80eeb": ["eeb", "loan"],
    "donations-80g": ["g50", "inv"], "relief-funds-80g": ["g100", "inv"], "political-donations-80ggc": ["g100", "inv"],
    "research-and-rural-development-80gga": ["g100", "inv"],
    "savings-interest-80tta": ["tta", "claim"], "deposit-interest-for-seniors-80ttb": ["ttb", "claim"],
    "own-disability-80u": ["u80", "claim"], "disabled-dependant-80dd": ["dd80", "claim"], "specified-diseases-80ddb": ["ddb", "claim"],
    "hra-exemption": ["hra", "claim"], "pay-rent-to-your-parents": ["hra", "claim"], "leave-travel-allowance": ["lta", "claim"],
    "childrens-education-allowance": ["cea", "pay"], "hostel-allowance": ["hostel", "pay"], "uniform-allowance": ["uniform", "pay"],
    "professional-tax-deduction": ["ptax", "claim"], "meal-vouchers": ["meal", "pay"], "phone-and-internet-bills": ["phone", "pay"],
    "gifts-from-your-employer": ["gift", "pay"], "transport-allowance-for-employees-with-a-disability": ["transport", "pay"],
    "travel-and-daily-allowances-for-work": ["travel", "pay"]
  });
  var BOTH = { enps: 1, meal: 1, phone: 1, gift: 1, transport: 1, travel: 1 };

  function planRows(v) {
    var out = [];
    Object.keys(v || {}).forEach(function (k) {
      var m = /^b_(\d+)$/.exec(k);
      if (m && v[k]) out.push({ i: +m[1], slug: String(v[k]), amt: pos(v["amt_" + m[1]]), paid: pos(v["paid_" + m[1]]) });
    });
    return out.sort(function (a, b) { return a.i - b.i; });
  }
  // Fill each row into its limit, in the order of the rows. Returns what counts in each regime, row by row.
  function allocate(rows, P, ati) {
    var used = {}, gifts = 0;
    var take = function (g, want, cap) { var u = used[g] || 0, t = Math.max(0, Math.min(want, cap - u)); used[g] = u + t; return t; };
    rows.forEach(function (x) { if (PMAP[x.slug] && PMAP[x.slug][0] === "gift") gifts += x.amt; });
    return rows.map(function (x) {
      var m = PMAP[x.slug], a = x.amt, o = { ded: 0, dedNew: 0, ex: 0, exNew: 0, hp: 0, inc: 0, g: m ? m[0] : "", kind: m ? m[1] : "todo", why: "" };
      if (!m) return o;
      var selfLim = P.age >= 60 ? LIM.d80sr : LIM.d80, parLim = P.par === "60" ? LIM.d80sr : LIM.d80;
      switch (m[0]) {
        case "c80": o.ded = take("c80", a, LIM.c80); if (o.ded < a) o.why = "over the ₹1.5 lakh 80C limit"; break;
        case "nps1b":
          if (x.slug !== "nps-extra-50000") { o.ded = take("nps1b", a, LIM.nps1b); if (o.ded < a) o.why = "over the ₹50,000 under 80CCD(1B)"; break; }
          // Your own NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), inside 80C.
          var ccdCap = P.S ? LIM.enpsOld * P.basic : 0.2 * P.O, sp = TB.tax.npsOwn(a, ccdCap, 0, LIM.nps1b - (used.nps1b || 0));
          o.d1b = take("nps1b", sp.b1, LIM.nps1b); o.dC = take("c80", take("ccd1", sp.ccd1, ccdCap), LIM.c80); o.ded = o.d1b + o.dC;
          if (o.dC) o.why = M(o.dC) + " of it over ₹50,000 counts under 80CCD(1), inside the ₹1.5 lakh 80C limit";
          if (o.ded < a) o.why = (o.why ? o.why + "; " : "") + M(a - o.ded) + " is over " + (a - o.d1b > sp.ccd1 ? (P.S ? "10% of basic pay" : "20% of your income") + " under 80CCD(1)" : "the ₹1.5 lakh 80C limit") + " and counts for nothing";
          break;
        case "enps":
          o.ded = take("enpsO", a, (P.govt ? LIM.enpsGovt : LIM.enpsOld) * P.basic); o.dedNew = take("enpsN", a, LIM.enpsNew * P.basic);
          if (o.dedNew < a) o.why = "over 14% of basic pay"; else if (o.ded < a) o.why = "over " + (P.govt ? 14 : 10) + "% of basic in the old regime"; break;
        case "d80s": o.ded = take("d80s", a, selfLim); if (o.ded < a) o.why = "over the " + M(selfLim) + " 80D limit"; break;
        case "chk": o.ded = take("d80s", take("chk", a, LIM.chk), selfLim); if (o.ded < a) o.why = "check-ups count up to ₹5,000 in all, inside 80D"; break;
        case "sbill":
          if (P.par === "60") o.ded = take("d80p", a, parLim);
          else if (P.age >= 60) o.ded = take("d80s", a, selfLim);
          else o.why = "only for someone 60 or older with no health insurance";
          break;
        case "d80p": o.ded = take("d80p", a, parLim); if (o.ded < a) o.why = "over the " + M(parLim) + " limit for parents" + (P.par === "60" ? "" : " (₹50,000 if either is 60 or older: set it above)"); break;
        case "home": o.hp = take("home", a, LIM.home); if (o.hp < a) o.why = "over ₹2 lakh for a home you live in"; break;
        case "eea": o.ded = take("eea", a, LIM.eea); if (o.ded < a) o.why = "over ₹1.5 lakh"; break;
        case "ee": o.ded = take("ee", a, LIM.ee); if (o.ded < a) o.why = "over ₹50,000"; break;
        case "e80": o.ded = a; break;
        case "eeb": o.ded = take("eeb", a, LIM.eeb); if (o.ded < a) o.why = "over ₹1.5 lakh"; break;
        case "g50": o.ded = 0.5 * take("g50", a, 0.1 * Math.max(0, ati)); if (o.ded < a / 2) o.why = "only up to 10% of your income counts, at half"; else o.why = "half of it counts"; break;
        case "g100": o.ded = a; break;
        case "tta": o.inc = a; if (P.res && P.age >= 60) o.why = "at 60 or older, use 80TTB"; else { o.ded = take("tta", a, LIM.tta); if (o.ded < a) o.why = "over ₹10,000"; } break;
        case "ttb": o.inc = a; if (!(P.res && P.age >= 60)) o.why = "only for residents 60 or older"; else { o.ded = take("ttb", a, LIM.ttb); if (o.ded < a) o.why = "over ₹50,000"; } break;
        // 154(1), 127(1), 128(1): residents only
        case "u80": if (!P.res) { o.why = RES_ONLY; break; } o.ded = take("u80", a, LIM.disSev); if (o.ded < a) o.why = "a flat ₹75,000, or ₹1.25 lakh at 80% or more"; break;
        case "dd80": if (!P.res) { o.why = RES_ONLY; break; } o.ded = take("dd80", a, LIM.disSev); if (o.ded < a) o.why = "up to ₹75,000, or ₹1.25 lakh at 80% or more"; break;
        case "ddb": if (!P.res) { o.why = RES_ONLY; break; } var dc = P.ddbSr ? LIM.ddbSr : LIM.ddb; o.ded = take("ddb", a, dc); if (o.ded < a) o.why = "over " + M(dc) + (P.ddbSr ? "" : " (" + M(LIM.ddbSr) + " for a patient 60 or older: set it above)"); break;
        case "hra": case "lta": case "uniform": o.ex = a; break;
        case "cea": o.ex = take("cea", a, 24 * LIM.ceaMonth); if (o.ex < a) o.why = "₹3,000 a month for up to two children"; break;
        case "hostel": o.ex = take("hostel", a, 24 * LIM.hostelMonth); if (o.ex < a) o.why = "₹9,000 a month for up to two children"; break;
        case "ptax": o.ex = take("ptax", a, LIM.ptax); if (o.ex < a) o.why = "₹2,500 a year at most"; break;
        case "meal": o.ex = o.exNew = take("meal", a, 12 * LIM.mealMonth); if (o.ex < a) o.why = "₹200 a meal, about ₹52,800 a year"; break;
        case "phone": case "travel": o.ex = o.exNew = a; break;
        case "gift": o.ex = o.exNew = gifts < LIM.gift ? a : 0; if (!o.ex) o.why = "gifts of ₹15,000 or more in a year are taxed in full"; break;
        case "transport": o.ex = o.exNew = take("transport", a, LIM.transport); if (o.ex < a) o.why = "₹15,000 a month at most"; break;
      }
      return o;
    });
  }
  function planTax(rows, P, rg) {
    // Two passes: the 50% donations limit depends on income after the other deductions.
    // Adjusted gross total income (133(7)(a)) is less the other sections' deductions: party (137) and research (135)
    // gifts come off it, 80G's own 100% funds (relief-funds-80g, 133(1)(a)) do not.
    var a0 = allocate(rows, P, 0), inc = 0, ex = 0, hp = 0, ded = 0;
    a0.forEach(function (o, k) { inc += o.inc; ex += o.ex; hp += o.hp; if (o.g !== "g50" && rows[k].slug !== "relief-funds-80g") ded += o.ded; });
    var sal = Math.max(0, P.S - ex), gti = Math.max(0, sal - Math.min(sal, LIM.stdOld) - Math.min(hp, LIM.home) + P.O + inc);
    var al = allocate(rows, P, Math.max(0, gti - ded)), t = { ex: 0, exNew: 0, hp: 0, ded: 0, dedNew: 0, inc: 0 };
    al.forEach(function (o) { t.ex += o.ex; t.exNew += o.exNew; t.hp += o.hp; t.ded += o.ded; t.dedNew += o.dedNew; t.inc += o.inc; });
    var old = rg === "old";
    var c = TB.tax.compute({ regime: rg, age: P.age, resident: P.res, salary: Math.max(0, P.S - (old ? t.ex : t.exNew)), hp: old ? -t.hp : 0,
      other: P.O + t.inc, ded: old ? t.ded : t.dedNew });
    return { c: c, al: al, sum: t, counted: old ? t.ex + t.hp + t.ded : t.exNew + t.dedNew };
  }

  A.plan = function (v) {
    var r = rd(v), S = r.n("salary"), O = r.n("other");
    var rg = r.s("regime", "new") === "old" ? "old" : "new", og = rg === "old" ? "new" : "old";
    var P = { S: S, O: O, age: r.n("age"), res: r.s("res", "res") !== "nr", govt: r.s("emp", "pvt") === "govt", par: r.s("par", "none") };
    // 80DDB's ₹1 lakh limit goes by the patient's age (128(4)): "self" (the default, and old saved plans) uses yours.
    var ddbpt = r.s("ddbpt", "self");
    P.ddbSr = ddbpt === "60" || (ddbpt !== "u60" && P.age >= 60);
    P.basic = r.g("basic") ? r.n("basic") : Math.round(S * 0.5);
    var rows = planRows(v);
    if (!S && !O) return { empty: true, emptySub: "Enter your salary for the year, then add the tax breaks you plan to use." };
    if (!rows.length) return { empty: true, emptySub: "Now add the tax breaks you plan to use, with an amount for each." };
    var day = asof(v), months = monthsLeft(day), today = iso(day);
    var inc0 = 0;
    allocate(rows, P, 0).forEach(function (o) { inc0 += o.inc; });
    var base = TB.tax.both({ salary: S, other: O + inc0, age: P.age, resident: P.res });
    var mine = planTax(rows, P, rg), theirs = planTax(rows, P, og);
    var saved = base[rg].total - mine.c.total, savedO = base[og].total - theirs.c.total;
    // Each row's worth: the tax it takes off after the rows above it.
    var prev = base[rg].total, worth = [];
    rows.forEach(function (x, k) { var t = planTax(rows.slice(0, k + 1), P, rg).c.total; worth.push(prev - t); prev = t; });

    var tbl = [], recs = [], left = 0, monthly = 0, cal = [], perMonth = [], dls = {}, oldOnly = 0, todo = 0, why = [];
    rows.forEach(function (x, k) {
      var b = info(x.slug), o = mine.al[k], old = rg === "old", m = PMAP[x.slug];
      var counts = !m ? null : old ? o.ex + o.hp + o.ded : o.exNew + o.dedNew;
      if (m && !old && !BOTH[m[0]] && x.amt) oldOnly++;
      if (!m) todo++;
      var still = Math.max(0, x.amt - x.paid), mon = o.kind === "inv" && months ? still / months : 0;
      if (o.kind === "inv") { left += still; monthly += mon; if (mon >= 1) perMonth.push(b.name + " " + M(mon)); }
      var d = dlOf(b.dl);
      if (d && d.iso && d.iso >= today) {
        dls[b.dl] = d;
        if (!cal.some(function (e) { return e.slug === x.slug; }))
          cal.push({ iso: d.iso, slug: x.slug, name: b.name, line: (x.amt ? "Planned: " + M(x.amt) + (still < x.amt ? ", " + M(still) + " still to pay" : "") + ". " : "") + (b.line || "") });
      }
      if (o.why && x.amt) why.push(TB.esc(b.name) + ": " + o.why + ".");
      var when = d ? (d.iso ? "By " + d.long : cap1(d.long)) : "";
      var sub = [x.amt ? "Planned " + M(x.amt) : "", when].filter(Boolean).join(" · ");
      var cnt = m ? (counts || (old || BOTH[m[0]] ? 0 : "Old regime only")) : "Not counted";
      recs.push({ name: b.name, amt: x.amt, cnt: cnt, worth: m ? worth[k] : "", still: o.kind === "inv" ? still : "", mon: mon >= 1 ? Math.round(mon) : "", when: d ? d.long : "" });
      tbl.push({ cls: !m ? "mu" : counts ? "" : "mu", cells: [link(x.slug, b.name) + (sub ? '<small class="adv-sm">' + TB.esc(sub) + "</small>" : ""),
        cnt, m ? worth[k] : "", o.kind === "inv" ? still : "", mon >= 1 ? Math.round(mon) : ""] });
    });
    if (monthly >= 1 && months) monthEnds(day, months).forEach(function (e) {
      cal.push({ iso: e, slug: "tax-saving-plan", name: "put " + M(monthly) + " into your tax-saving plan this month", line: perMonth.join(", ") + "." });
    });
    var next = null;
    Object.keys(dls).forEach(function (k) { if (!next || dls[k].iso < next.iso) next = dls[k]; });
    var verdict = saved >= 1 ? "Your plan saves about <em>" + M(saved) + "</em> in tax" : "In the " + rgName(rg) + " this plan saves <em>₹0</em>";
    var sub = (saved >= 1 ? "In the " + rgName(rg) + ": you’d pay " + M(mine.c.total) + " instead of " + M(base[rg].total) + ". " : "") +
      (monthly >= 1 ? "Put about " + M(monthly) + " a month into it until 31 March (" + months + " month" + (months === 1 ? "" : "s") + " left)." :
        left ? "" : "Nothing left to invest this year.");
    var hint = "";
    if (theirs.c.total + 100 < mine.c.total)
      hint = "<b>The " + rgName(og) + " would cost you " + M(mine.c.total - theirs.c.total) + " less.</b> With this plan you’d pay " + M(theirs.c.total) + " there, against " +
        M(mine.c.total) + " in the " + rgName(rg) + ". Salaried people can choose the regime each year when they file: check which is cheaper before you lock money away for a deduction.";
    else if (savedO > saved + 100 || (rg === "new" && oldOnly))
      hint = "<b>In the " + rgName(og) + "</b> this plan would save " + M(savedO) + " and you’d pay " + M(theirs.c.total) + ", " + M(theirs.c.total - mine.c.total) +
        " more than in the " + rgName(rg) + ". Salaried people can choose the regime each year when they file.";
    else if (next) hint = "<b>Next date: " + next.long + ".</b> " + TB.esc(cap1(next.what || "")) + ".";
    var notes = months ? [] : [YEAR_OVER];
    notes.push("Rows fill their limits in the order you list them; a shared limit such as 80C’s ₹1.5 lakh is counted once. Your plan is saved in this browser.");
    if (why.length) notes.push("Not all of it counts: " + why.join(" "));
    if (todo) notes.push("Rows marked Not counted are things to do or check; their effect on tax isn’t worked out here: open each page.");
    if (!r.g("basic") && rows.some(function (x) { return PMAP[x.slug] && PMAP[x.slug][0] === "enps"; })) notes.push("We took basic pay as half your salary for the employer NPS limit.");
    var html = '<p class="adv-acts"><button type="button" class="btn ghost adv-ics"' + (cal.length ? "" : " disabled") + ">Add the dates to your calendar</button></p>";
    var csv = [["Tax break", "Amount", "Counts (" + rgName(rg) + ")", "Tax saved", "Still to pay", "A month", "By", "Page"]].concat(rows.map(function (x, k) {
      var c = recs[k];
      return [c.name, c.amt, typeof c.cnt === "number" ? Math.round(c.cnt) : c.cnt, c.worth, c.still, c.mon, c.when, TB.site + "/" + x.slug + "/"];
    }), [["Total", "", Math.round(mine.counted), saved, left, Math.round(monthly), "", ""]]);
    var text = ["My tax-saving plan for 2026-27 (" + rgName(rg) + "): saves about " + M(saved) + "."].concat(rows.map(function (x, k) {
      return "- " + info(x.slug).name + (x.amt ? ": " + M(x.amt) : "") + (worth[k] >= 1 ? ", saves about " + M(worth[k]) : "");
    }), monthly >= 1 ? ["About " + M(monthly) + " a month until 31 March."] : []);
    return {
      verdict: verdict, sub: sub, hint: hint, html: html, notes: notes, csv: csv, text: text.join("\n"), cal: cal,
      cmp: [{ label: "Tax without the plan", value: base[rg].total, rows: [["Regime", rg === "old" ? "Old" : "New"]] },
        { label: "With the plan, " + rgName(rg), value: mine.c.total, win: mine.c.total <= theirs.c.total, rows: [["Counted", mine.counted]] },
        { label: "With the plan, " + rgName(og), value: theirs.c.total, win: theirs.c.total < mine.c.total, rows: [["Counted", theirs.counted]] }],
      table: { head: ["Tax break", "Counts", "Saves", "Still to pay", "A month"], rows: tbl,
        foot: ["Total", mine.counted, saved, left, Math.round(monthly)] },
      work: [["Tax without the plan", "In the " + rgName(rg), base[rg].total]].concat(rows.map(function (x, k) {
        return [info(x.slug).name, x.amt ? M(x.amt) + " planned" : "", -worth[k]];
      }), [["Tax with the plan", "", mine.c.total]]),
      n: { saved: saved, savedOther: savedO, base: base[rg].total, tax: mine.c.total, taxOther: theirs.c.total, counted: mine.counted, countedOther: theirs.counted,
        left: left, monthly: Math.round(monthly), months: months, rows: rows.length, events: cal.length, c80: mine.al.reduce(function (s, o) { return s + (o.g === "c80" ? o.ded : o.dC || 0); }, 0),
        nps1b: mine.al.reduce(function (s, o) { return s + (o.g === "nps1b" ? (o.d1b != null ? o.d1b : o.ded) : 0); }, 0), w1: worth[0] || 0, w2: worth[1] || 0, w3: worth[2] || 0 },
      share: "My tax-saving plan for 2026-27 saves about " + M(saved) + ". Make yours:"
    };
  };
  // A sensible amount for a newly picked break: what is left of its limit, or a typical figure.
  A.suggest = function (slug, v) {
    var r = rd(v), m = PMAP[slug], S = r.n("salary"), age = r.n("age"), basic = r.g("basic") ? r.n("basic") : Math.round(S * 0.5);
    if (!m) return 0;
    var rows = planRows(v).filter(function (x) { return x.slug !== slug || x.amt; }), usedIn = function (g) {
      return rows.reduce(function (s, x) { return s + (PMAP[x.slug] && PMAP[x.slug][0] === g ? x.amt : 0); }, 0);
    };
    switch (m[0]) {
      case "c80": return Math.max(0, LIM.c80 - usedIn("c80"));
      case "nps1b": return Math.max(0, LIM.nps1b - usedIn("nps1b"));
      case "enps": return Math.round((r.s("regime", "new") === "old" ? LIM.enpsOld : LIM.enpsNew) * basic);
      case "d80s": return age >= 60 ? LIM.d80sr : LIM.d80;
      case "d80p": return r.s("par", "none") === "60" ? LIM.d80sr : LIM.d80;
      case "chk": return LIM.chk;
      case "meal": return 12 * LIM.mealMonth;
      case "phone": return 12 * LIM.phoneMonth;
      case "cea": return 12 * LIM.ceaMonth;
      case "ptax": return LIM.ptax;
    }
    return 0;
  };

  /* For tests: v from plain values, and one case checked against hand-worked figures. */
  A.input = function (o) {
    var v = { _given: {} };
    Object.keys(o || {}).forEach(function (k) { v[k] = o[k]; v._given[k] = o[k] !== "" && o[k] != null && o[k] !== false; });
    return v;
  };
  A.test = function (name, input, expect, tol) {
    var fn = { missing: A.missing, check: A.check, plan: A.plan }[name];
    if (!fn) return "no engine " + name;
    var r = fn(A.input(input)), bad = [];
    Object.keys(expect || {}).forEach(function (p) {
      var want = expect[p], got = p.split(".").reduce(function (x, k) { return x == null ? undefined : x[k]; }, r);
      if (typeof want === "number") { if (typeof got !== "number" || Math.abs(got - want) > (tol == null ? 1 : tol)) bad.push(p + ": wanted " + want + ", got " + got); }
      else if (typeof want === "string" && want.charAt(0) === "~") {
        var s = T0(typeof got === "string" ? got : JSON.stringify(got));
        if (s.indexOf(want.slice(1)) < 0) bad.push(p + ": wanted “" + want.slice(1) + "” in “" + s.slice(0, 300) + "”");
      } else if (JSON.stringify(got) !== JSON.stringify(want)) bad.push(p + ": wanted " + JSON.stringify(want) + ", got " + JSON.stringify(got));
    });
    return bad.length ? name + ": " + bad.join("; ") : true;
  };
})();

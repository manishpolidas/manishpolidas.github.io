/* Residence and NRI accounts: helpers shared by the four calculators (nri-status, nri-days, nri-rnor, nri-acct).
   Every page in this set loads all five scripts, so each calculator is reachable as TB.calc[slug] on any of them
   (tests/nri_status.json checks all four from one page). A script wires the form only on its own page.

   The residence rules are section 6 of the Income-tax Act, 2025 (section 6 of the 1961 Act before 1 April 2026):
     resident if 182 days or more in the tax year, or 60 days or more plus 365 days in the four years before;
     a citizen leaving for work abroad or as Indian-ship crew: 182 days only;
     a citizen or person of Indian origin visiting India: 182 days, or 120 days (plus the 365) if Indian income
       other than from foreign sources is over Rs 15 lakh;
     a citizen with such income over Rs 15 lakh who is liable to tax nowhere else is deemed resident;
     resident but not ordinarily resident: non-resident in 9 of the last 10 years, or 729 days or fewer in the last 7,
       and always for a deemed resident or a 120 to 181 day resident with income over Rs 15 lakh. */
(function () {
  var TB = window.TB;
  var N = (TB.nri = TB.nri || {});
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];
  var MON3 = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  // Register a calculator; hand it to TB.tool only when this page's form is its own.
  N.add = function (slug, cfg) {
    TB.calc[slug] = cfg.calc;
    var f = document.getElementById("tf");
    if (f && f.getAttribute("data-tool") === slug) TB.tool(cfg);
  };

  N.num = function (x) {
    if (typeof x === "number") return isFinite(x) ? x : 0;
    return x == null || x === "" ? 0 : TB.tax.parse(x, { dec: true });
  };
  N.whole = function (x) { return Math.max(0, Math.floor(N.num(x))); };
  N.txt = function (x) { return x == null ? "" : String(x).replace(/\s+/g, " ").trim(); };
  N.plural = function (n, one, many) { return n + " " + (n === 1 ? one : (many || one + "s")); };
  N.d = function (n) { return N.plural(n, "day"); };
  N.rate = function (x) { return (Math.round(x * 10000) / 100).toFixed(2).replace(/\.?0+$/, "") + "%"; };

  // Rows the user added (ui.rep), read from the values: fields named id_1, id_2 ... come back as [{id: value, _i: 1}].
  N.rows = function (v, ids) {
    var seen = {};
    Object.keys(v || {}).forEach(function (k) {
      var m = /^([A-Za-z0-9-]+)_(\d+)$/.exec(k);
      if (m && ids.indexOf(m[1]) >= 0) seen[+m[2]] = 1;
    });
    return Object.keys(seen).map(Number).sort(function (a, b) { return a - b; }).map(function (i) {
      var o = { _i: i };
      ids.forEach(function (id) { o[id] = v[id + "_" + i]; });
      return o;
    });
  };

  // Dates as whole days since 1 January 1970 (UTC), so time zones never move a day.
  N.dn = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]);
    var d = new Date(t);
    if (d.getUTCMonth() !== +m[2] - 1) return null;
    return Math.round(t / 864e5);
  };
  N.dt = function (n) { return new Date(n * 864e5); };
  N.words = function (n) { var d = N.dt(n); return d.getUTCDate() + " " + MONTHS[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  N.short = function (n) { var d = N.dt(n); return d.getUTCDate() + " " + MON3[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  N.iso = function (n) { return N.dt(n).toISOString().slice(0, 10); };
  // Tax year (April to March) a day falls in, as its first calendar year: 15 Jan 2027 is in 2026.
  N.ty = function (n) { var d = N.dt(n); return d.getUTCFullYear() - (d.getUTCMonth() < 3 ? 1 : 0); };
  N.tyStart = function (y) { return N.dn(y + "-04-01"); };
  N.tyEnd = function (y) { return N.dn((y + 1) + "-03-31"); };
  N.tyLen = function (y) { return N.tyEnd(y) - N.tyStart(y) + 1; };
  N.tyName = function (y) { return y + "-" + ("0" + ((y + 1) % 100)).slice(-2); };

  /* Who is resident, and of what kind.
     p: kind "citizen" | "pio" | "foreign"; sit "home" | "leave" | "visit"; days (this tax year); prev4 (days in the
     four years before); prev7 (days in the seven years before) and nr10 (years as a non-resident among the ten
     before) for ordinarily resident or not; inc (Indian income other than from foreign sources); taxElse (liable to
     tax in another country).
     Returns { resident, status "ror" | "rnor" | "nr", via, thr, hi, sit, tests[], why[] }. */
  N.LAKH15 = 1500000;
  function c0visit(s) { return s === "visit"; } // s.6(6)(c) band: a citizen or person of Indian origin on a visit only
  N.classify = function (p) {
    var kind = p.kind === "citizen" || p.kind === "pio" ? p.kind : "foreign";
    var cit = kind === "citizen", co = kind !== "foreign";
    var sit = p.sit === "leave" || p.sit === "visit" ? p.sit : "home";
    var notes = [];
    if (sit === "leave" && !cit) { sit = "home"; notes.push("The 182-day relief for people leaving India for work abroad is for citizens only, so the usual 60-day test applies to you."); }
    if (sit === "visit" && !co) { sit = "home"; notes.push("The visitor relief is for citizens and persons of Indian origin only, so the usual 60-day test applies to you."); }
    var days = N.whole(p.days), prev4 = N.whole(p.prev4), inc = Math.max(0, N.num(p.inc));
    var hi = inc > N.LAKH15;
    var thr = sit === "leave" ? 0 : sit === "visit" ? (hi ? 120 : 0) : 60;
    var t182 = days >= 182;
    var altOk = thr > 0 && days >= thr && prev4 >= 365;
    var tests = [];
    tests.push({ k: "d182", ok: t182 });
    tests.push({ k: "alt", ok: altOk, thr: thr, na: thr === 0, sit: sit, hi: hi });
    var resident = t182 || altOk, via = t182 ? "d182" : altOk ? "d" + thr : "none";
    var deemedTested = cit && !resident;
    var deemed = deemedTested && hi && !p.taxElse;
    tests.push({ k: "deemed", ok: deemed, tested: deemedTested, cit: cit, hi: hi, taxElse: !!p.taxElse });
    if (deemed) { resident = true; via = "deemed"; }
    var out = { resident: resident, via: via, thr: thr, hi: hi, sit: sit, kind: kind, tests: tests, why: [], notes: notes, days: days, prev4: prev4 };
    if (!resident) { out.status = "nr"; return out; }
    // Ordinarily resident, or not
    var prev7 = N.whole(p.prev7), nr10 = Math.min(10, N.whole(p.nr10));
    var resYears = 10 - nr10;
    var a = resYears >= 2, b = prev7 >= 730;
    out.ror = { a: a, b: b, resYears: resYears, prev7: prev7 };
    if (via === "deemed") { out.status = "rnor"; out.why.push("deemed"); }
    else if (co && hi && c0visit(sit) && days >= 120 && days < 182) { out.status = "rnor"; out.why.push("band"); }
    else if (!a || !b) {
      out.status = "rnor";
      if (!a) out.why.push("nine");
      if (!b) out.why.push("729");
    } else out.status = "ror";
    return out;
  };

  N.STATUS = { ror: "resident and ordinarily resident", rnor: "resident but not ordinarily resident", nr: "non-resident" };
  N.SHORT = { ror: "Resident (ROR)", rnor: "RNOR", nr: "Non-resident" };

  /* What India taxes, income by income, in each status. */
  N.TAXED = [
    ["Salary for work done in India, rent from Indian property, business in India, gains on Indian shares or property", "Yes", "Yes", "Yes"],
    ["Interest on an NRO account or Indian fixed deposit", "Yes", "Yes", "Yes"],
    ["Interest on NRE and FCNR(B) deposits", "Yes", "FCNR(B), RFC: no. NRE: no while you are a non-resident under FEMA", "No"],
    ["Income you receive in India (first received here, not just sent here from abroad)", "Yes", "Yes", "Yes"],
    ["Business controlled from India, or a profession set up in India, earned abroad", "Yes", "Yes", "No, unless received in India"],
    ["Foreign interest, dividends, rent, pension, salary for work abroad and gains on foreign assets", "Yes", "No", "No"]
  ];
  N.taxedNow = function (status) {
    var i = status === "ror" ? 1 : status === "rnor" ? 2 : 3;
    return N.TAXED.map(function (r) { return [r[0], r[i]]; });
  };

  N.kindName = function (k) {
    return k === "citizen" ? "an Indian citizen" : k === "pio" ? "a person of Indian origin" : "a foreign national";
  };
})();

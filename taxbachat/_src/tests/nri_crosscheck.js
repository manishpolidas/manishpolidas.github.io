// The same facts give the same residence and NRI tax answer on every page that works one out, tax year 2026-27.
//   residential-status-calculator  the verdict (resident and ordinarily resident / RNOR / non-resident), test by test
//   india-days-tracker             days per tax year from trips, "resident by days" and the most days that keep you
//                                  non-resident in the selected year
//   rnor-calculator                status year by year after you return
//   returning-nri-planner          status year by year after you return, and what each status means for NRE, NRO and
//                                  foreign holdings (TB.nri.returnItems) and Schedule FA
//   nre-nro-calculator             Indian tax on NRE (none) and NRO interest (slab rates, as a non-resident)
//   foreign-tax-credit-calculator  credit for tax paid abroad
//   nri-property-tds-calculator    the seller's own tax on the gain, as a non-resident
//   repatriation-calculator        the US$1 million NRO limit; NRE with no limit
//   schedule-fa-helper             who has to fill Schedule FA
//   income-tax-calculator, income-tax-slab-calculator, advance-tax-calculator, property-capital-gains-calculator and
//   Ask (TB.ask.answer), each with its resident / non-resident switch
// Every calculator is run through its own page's form values (TB.T.read), with the inputs below set on top.
// Checks:
//   1. Residence by days, a grid at the day-count edges (59/60, 119/120, 181/182, 365 days; 364/365 days in the four
//      years before; Indian income at and ₹1 over TB.nri.LAKH15 (₹15 lakh); citizen / person of Indian origin /
//      foreign national; at home, leaving for work, visiting; taxed elsewhere or not): the status page and the days
//      tracker agree on resident or not, the tracker counts the same days, and the tracker's "most days that keep you
//      non-resident" is exactly the edge on the status page (that many days: non-resident; one more: resident).
//   2. Moving back: for the same arrival date, years abroad, visits and later days, the RNOR calculator, the returning
//      NRI planner and a chain of status-page verdicts (one per year, its own ten-year history fed in) give the same
//      status for the year of return and the two after it, and the same first ordinarily resident year; the days in
//      the year of return equal the days tracker's count of a trip from the arrival date to 31 March (arrival and
//      departure days both counted). Arrival dates include 30 Sep / 1 Oct / 2 Oct (the 182-day edge), 31 Jan / 1 Feb
//      (the 60-day edge), 31 March, and the leap tax year 2027-28 (29 February 2028).
//   3. Leap years and day limits: each page's largest accepted day count is the length of its tax years (365, 366 in
//      2027-28); the tracker splits a trip across 31 March / 1 April and counts 29 February.
//   4. NRE interest is not taxed while non-resident and NRO interest is, on the NRE/NRO calculator, the planner, the
//      status page's table and Ask; NRO tax equals the income tax calculator's tax on the same interest as a
//      non-resident (no rebate), and is more than a resident's.
//   5. Non-residents: no rebate and no higher exemption at 60 or 80, the same on the engine, the income tax, slab and
//      advance tax calculators and Ask, each against a figure worked out here from TB.tax.slabsFor; no indexation and no
//      basic exemption against gains on the property capital gains calculator, which matches the NRI property TDS
//      calculator's tax on the seller's gain.
//   6. Foreign tax credit: never more than the foreign tax, the Indian tax on that income (row by row), the Indian tax
//      on all the foreign income (tax with it less tax without) or the year's tax; the tax before credit equals the
//      income tax calculator's; nil for RNOR and non-residents, as the status page's table and the planner say.
//   7. Schedule FA only for the ordinarily resident, on the FA helper and the planner; the US$1 million NRO limit.
// Known bugs are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js); once
// fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/nri_crosscheck.js [-v]      (build first)
const path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known bugs: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "rnor day limits|a full leap year after you return": "FIXME: rnor-calculator refuses more than 365 days a year after you return (static/t/nri-rnor.js, `after > 365`), but 2027-28 has 366 days (29 February 2028): the india-days-tracker counts 366 for 1 April 2027 to 31 March 2028 and the returning-nri-planner takes 366 for 2027-28. Someone in India every day of 2027-28 can't enter it. The status is the same at 365 (182 days or more either way), so no verdict changes; the fix is a limit of 366, or of the longest tax year among those projected"
};

// Runs a calculator in its own page: the form's values (TB.T.read), then `over` on top, marked as typed in.
// Rows (name_1, name_2 ...) in `over` replace the form's rows of that name.
// The form is read once per page (window.__form) and copied for each run.
const RUN = `function (slug, over) {
  if (!window.__form) window.__form = JSON.stringify(TB.T.read(document.getElementById("tf")));
  var v = JSON.parse(window.__form);
  v._given = v._given || {};
  var rowNames = {};
  Object.keys(over).forEach(function (k) { var m = /^(.+)_\\d+$/.exec(k); if (m) rowNames[m[1]] = 1; });
  Object.keys(v).forEach(function (k) { var m = /^(.+)_\\d+$/.exec(k); if (m && rowNames[m[1]]) { delete v[k]; delete v._given[k]; } });
  Object.keys(over).forEach(function (k) { v[k] = over[k]; v._given[k] = true; });
  var r = TB.calc[slug](v) || {};
  var strip = function (s) { return String(s == null ? "" : s).replace(/<[^>]+>/g, "").replace(/\\s+/g, " ").trim(); };
  return { n: r.n || {}, empty: !!r.empty, emptySub: r.emptySub || "", verdict: strip(r.verdict),
    table: r.table ? { head: r.table.head, rows: r.table.rows.map(function (x) { return (x.cells || x).map(strip); }) } : null };
}`;

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [], pages = {};
  const open = async (rel) => {
    if (pages[rel]) return pages[rel];
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    await p.evaluate(`window.__run = ${RUN}; true`);
    return (pages[rel] = p);
  };
  // Many runs of one calculator in one round trip: list of `over` objects -> list of results.
  // (returned as JSON strings both ways: handing back thousands of objects one by one is many times slower)
  const runAll = async (slug, overs) => JSON.parse(await (await open(slug + "/")).evaluate((a) => { const [s, os] = JSON.parse(a); return JSON.stringify(os.map((o) => window.__run(s, o))); }, JSON.stringify([slug, overs])));
  const run1 = async (slug, over) => (await runAll(slug, [over]))[0];

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => "₹" + Number(n).toLocaleString("en-IN");
  const summary = [];

  // Day arithmetic in UTC days, the way nri-core.js does it.
  const dn = (s) => Math.round(Date.UTC(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10)) / 864e5);
  const iso = (n) => new Date(n * 864e5).toISOString().slice(0, 10);
  const ty = (n) => { const d = new Date(n * 864e5); return d.getUTCFullYear() - (d.getUTCMonth() < 3 ? 1 : 0); };
  const tyStart = (y) => dn(y + "-04-01"), tyEnd = (y) => dn((y + 1) + "-03-31"), tyLen = (y) => tyEnd(y) - tyStart(y) + 1;
  const tyName = (y) => y + "-" + String((y + 1) % 100).padStart(2, "0");
  const ST = ["nr", "rnor", "ror"];
  const stOf = (n) => (n.ror ? "ror" : n.rnor ? "rnor" : n.nr ? "nr" : "?");

  const LAKH15 = await (await open("residential-status-calculator/")).evaluate(() => TB.nri.LAKH15);

  // ---- 1. residence by days: status page vs days tracker, at the edges
  {
    const KINDS = ["citizen", "pio", "foreign"], SITS = ["home", "leave", "visit"], INCS = [0, LAKH15, LAKH15 + 1];
    const DAYS = [0, 59, 60, 119, 120, 181, 182, 365], PREV4 = [364, 365];
    const grid = [];
    for (const kind of KINDS) for (const sit of SITS) for (const inc of INCS) for (const els of ["yes", "no"])
      for (const prev4 of PREV4) for (const days of DAYS) grid.push({ kind, sit, inc, els, prev4, days });
    const st = await runAll("residential-status-calculator", grid.map((g) => ({ kind: g.kind, sit: g.sit, inc: g.inc, else: g.els,
      days: g.days, prev4: g.prev4, prev7: g.prev4 + 1000, nr10: 0 })));
    // The tracker: the four years before as one trip ending 31 March 2026, this year as one trip from 1 April 2026.
    const trips = (g) => {
      const o = { "arr_1": "2025-04-01", "dep_1": iso(dn("2025-04-01") + g.prev4 - 1) };
      if (g.days) { o["arr_2"] = "2026-04-01"; o["dep_2"] = iso(dn("2026-04-01") + g.days - 1); }
      return o;
    };
    const tr = await runAll("india-days-tracker", grid.map((g) => Object.assign({ kind: g.kind, sit: g.sit, inc: g.inc, else: g.els, year: "2026", count: "both" }, trips(g))));
    // Edges: the tracker's limit, then that many days and one more on the status page.
    const edgeIn = [];
    grid.forEach((g, i) => {
      const lim = tr[i].n.limit;
      if (typeof lim !== "number") return;
      for (const d of lim < 0 ? [0] : [lim, lim + 1]) edgeIn.push({ i, d, over: { kind: g.kind, sit: g.sit, inc: g.inc, else: g.els, days: d, prev4: g.prev4, prev7: g.prev4 + 1000, nr10: 0 } });
    });
    const edge = await runAll("residential-status-calculator", edgeIn.map((e) => e.over));
    const edgeBy = {};
    edgeIn.forEach((e, k) => { (edgeBy[e.i] = edgeBy[e.i] || {})[e.d] = edge[k]; });
    let agree = 0;
    grid.forEach((g, i) => {
      const a = st[i], b = tr[i];
      const tag = g.kind + " " + g.sit + " inc " + inr(g.inc) + (g.els === "no" ? " taxed nowhere else" : "") + " " + g.days + " days, " + g.prev4 + " before";
      if (a.empty || b.empty) { check("runs|" + tag, false, "status: " + (a.emptySub || "ok") + "; tracker: " + (b.emptySub || "ok")); return; }
      check("tracker days|" + tag, b.n.days === g.days && b.n.prev4 === g.prev4, "tracker counts " + b.n.days + " days and " + b.n.prev4 + " before, wanted " + g.days + " and " + g.prev4);
      const ok = a.n.resident === b.n.resident;
      if (ok) agree++;
      check("resident by days|" + tag, ok, "status page says " + (a.n.resident ? "resident (" + stOf(a.n) + ")" : "non-resident") + ", tracker says " + (b.n.resident ? "resident" : "non-resident"));
      const lim = b.n.limit, e = edgeBy[i] || {};
      if (lim < 0) check("headroom edge|" + tag, e[0] && e[0].n.resident === 1, "tracker says no days keep you non-resident (deemed), status page with 0 days says " + (e[0] ? stOf(e[0].n) : "nothing"));
      else check("headroom edge|" + tag, e[lim] && e[lim + 1] && e[lim].n.resident === 0 && e[lim + 1].n.resident === 1,
        "tracker limit " + lim + " days; status page: " + lim + " days " + (e[lim] ? stOf(e[lim].n) : "?") + ", " + (lim + 1) + " days " + (e[lim + 1] ? stOf(e[lim + 1].n) : "?"));
      // The status page's own verdict at the edges, from section 6 as the site states it (nri-core.js).
      const co = g.kind !== "foreign", cit = g.kind === "citizen", hi = g.inc > LAKH15;
      const sit = (g.sit === "leave" && cit) ? "leave" : (g.sit === "visit" && co) ? "visit" : "home";
      const thr = sit === "leave" ? 0 : sit === "visit" ? (hi ? 120 : 0) : 60;
      const want = g.days >= 182 || (thr > 0 && g.days >= thr && g.prev4 >= 365) || (cit && hi && g.els === "no");
      check("section 6 edge|" + tag, a.n.resident === (want ? 1 : 0), "status page says " + stOf(a.n) + ", wanted " + (want ? "resident" : "non-resident"));
    });
    summary.push("1. residence by days: " + grid.length + " cases, status page and days tracker agree on " + agree + "; " + edgeIn.length + " headroom edge runs");
  }

  // ---- 2. moving back: RNOR calculator, returning NRI planner, and a chain of status-page verdicts
  {
    const ARR = ["2026-04-01", "2026-09-30", "2026-10-01", "2026-10-02", "2027-01-31", "2027-02-01", "2027-03-31",
      "2027-10-01", "2027-10-02", "2028-02-29"];
    const cases = [];
    for (const arr of ARR) for (const yrs of [0, 2, 9, 10]) for (const vis of [0, 60, 120]) for (const [hi, notax] of [[false, false], [true, false], [true, true]])
      for (const kind of ["citizen", "pio"]) for (const after of [365, 150])
        cases.push({ arr, yrs, vis, hi, notax, kind, after });
    const rn = await runAll("rnor-calculator", cases.map((c) => ({ arr: c.arr, yrs: c.yrs, vis: c.vis, hi: c.hi, notax: c.notax, kind: c.kind, after: c.after })));
    const hist = (c) => { const h = []; for (let k = 1; k <= 10; k++) h.push(k <= Math.min(10, c.yrs) ? c.vis : 365); return h; };
    const pl = await runAll("returning-nri-planner", cases.map((c) => {
      const o = { ret: c.arr, kind: c.kind, inc: c.hi ? 2000000 : 0, notax: c.notax, e1: c.after, e2: c.after };
      hist(c).forEach((d, k) => { o["d" + (k + 1)] = d; });
      return o;
    }));
    // The chain: each year from ten before the return to two after, on the status page, with its own history.
    // Years before the history are full years in India and resident, as both calculators take them.
    const chainIn = [], chainAt = [];
    const RYs = {};
    cases.forEach((c, i) => {
      const RY = ty(dn(c.arr)), h = hist(c), days = {}, res = {};
      RYs[i] = RY;
      for (let k = 1; k <= 10; k++) days[RY - k] = h[k - 1];
      days[RY] = tyEnd(RY) - dn(c.arr) + 1; days[RY + 1] = c.after; days[RY + 2] = c.after;
      chainAt.push({ i, RY, days });
    });
    // Run year by year: each case's year y needs the residence of the ten before it, so batch by step.
    const resOf = cases.map(() => ({})), stOfCase = cases.map(() => ({}));
    for (let step = -10; step <= 2; step++) {
      const batch = chainAt.map(({ i, RY, days }) => {
        const y = RY + step, c = cases[i], dOf = (q) => (days[q] == null ? 365 : days[q]);
        let p4 = 0, p7 = 0, nr10 = 0;
        for (let q = 1; q <= 7; q++) { if (q <= 4) p4 += dOf(y - q); p7 += dOf(y - q); }
        for (let q = 1; q <= 10; q++) if (resOf[i][y - q] === false) nr10++;
        return { kind: c.kind, sit: step < 0 ? "visit" : "home", inc: c.hi ? 2000000 : 0, else: c.notax ? "no" : "yes", days: dOf(y), prev4: p4, prev7: p7, nr10 };
      });
      const out = await runAll("residential-status-calculator", batch);
      out.forEach((r, i) => {
        const y = RYs[i] + step;
        if (r.empty) { stOfCase[i][y] = "empty: " + r.emptySub; resOf[i][y] = true; return; }
        resOf[i][y] = !!r.n.resident; stOfCase[i][y] = stOf(r.n);
      });
    }
    // The days tracker: one trip from the arrival date to 31 March, per arrival date.
    const trIn = ARR.map((a) => ({ "arr_1": a, "dep_1": iso(tyEnd(ty(dn(a)))), year: String(ty(dn(a))), count: "both" }));
    const tr = await runAll("india-days-tracker", trIn);
    const trDays = {};
    ARR.forEach((a, k) => { trDays[a] = tr[k].n.days; });
    const LAB = { "Ordinarily resident": "ror", "RNOR": "rnor", "Non-resident": "nr" };
    let agree = 0;
    cases.forEach((c, i) => {
      const RY = RYs[i], a = rn[i], b = pl[i];
      const tag = "arrive " + c.arr + ", " + c.yrs + " years abroad with " + c.vis + " days, " + c.kind + (c.hi ? ", income over ₹15 lakh" : "") + (c.notax ? ", taxed nowhere else" : "") + ", " + c.after + " days a year after";
      if (a.empty || b.empty) { check("runs|" + tag, false, "rnor: " + (a.emptySub || "ok") + "; planner: " + (b.emptySub || "ok")); return; }
      const rows = {};
      (a.table ? a.table.rows : []).forEach((r) => { rows[r[0]] = { days: +r[1], st: LAB[r[2]] || r[2] }; });
      const pS = [b.n.s0, b.n.s1, b.n.s2].map((x) => ST[x]);
      let all = true;
      for (let k = 0; k < 3; k++) {
        const y = RY + k, r = rows[tyName(y)], ch = stOfCase[i][y];
        // the RNOR calculator stops its table a year after the first ordinarily resident year
        const cut = !r && a.n.ror && y > a.n.ror + 1;
        const ok = (cut || (r && r.st === pS[k])) && ch === pS[k];
        if (!ok) all = false;
        check("status " + (k ? "return year + " + k : "year of return") + "|" + tag, ok,
          tyName(y) + ": rnor-calculator " + (r ? r.st : "no row") + ", returning-nri-planner " + pS[k] + ", status page " + ch);
      }
      const want0 = tyEnd(RY) - dn(c.arr) + 1, r0 = rows[tyName(RY)];
      check("days in year of return|" + tag, r0 && r0.days === want0 && trDays[c.arr] === want0,
        "rnor-calculator " + (r0 && r0.days) + ", days tracker " + trDays[c.arr] + ", wanted " + want0 + " (" + c.arr + " to 31 March, both days)");
      const ror1 = a.n.ror || 0, ror2 = b.n.firstRor || 0;
      if (ror1 !== ror2) all = false;
      check("first ordinarily resident year|" + tag, ror1 === ror2, "rnor-calculator " + (ror1 ? tyName(ror1) : "none") + ", returning-nri-planner " + (ror2 ? tyName(ror2) : "none"));
      if (all) agree++;
    });
    summary.push("2. moving back: " + cases.length + " cases over " + ARR.length + " arrival dates, all three pages agree on " + agree);
  }

  // ---- 3. leap years and day limits
  {
    // status page: tax year 2026-27 only; four and seven tax years before it
    let l4 = 0, l7 = 0;
    for (let q = 1; q <= 7; q++) { if (q <= 4) l4 += tyLen(2026 - q); l7 += tyLen(2026 - q); }
    const L = tyLen(2026);
    const s = await runAll("residential-status-calculator", [
      { days: L, prev4: 0, prev7: 0 }, { days: L + 1, prev4: 0, prev7: 0 },
      { days: 0, prev4: l4, prev7: l4 }, { days: 0, prev4: l4 + 1, prev7: l4 + 1 },
      { days: 0, prev4: 0, prev7: l7 }, { days: 0, prev4: 0, prev7: l7 + 1 }]);
    check("status page day limits|" + L + " days this year", !s[0].empty && s[1].empty, L + " days: " + (s[0].empty ? "refused: " + s[0].emptySub : "taken") + "; " + (L + 1) + ": " + (s[1].empty ? "refused" : "taken"));
    check("status page day limits|" + l4 + " in the four years before", !s[2].empty && s[3].empty, l4 + ": " + (s[2].empty ? "refused: " + s[2].emptySub : "taken") + "; " + (l4 + 1) + ": " + (s[3].empty ? "refused" : "taken"));
    check("status page day limits|" + l7 + " in the seven years before", !s[4].empty && s[5].empty, l7 + ": " + (s[4].empty ? "refused: " + s[4].emptySub : "taken") + "; " + (l7 + 1) + ": " + (s[5].empty ? "refused" : "taken"));
    // days tracker: a whole leap tax year, 29 February, a trip across 31 March
    const t = await runAll("india-days-tracker", [
      { "arr_1": "2027-04-01", "dep_1": "2028-03-31", year: "2027" },
      { "arr_1": "2028-02-01", "dep_1": "2028-03-01", year: "2027" },
      { "arr_1": "2027-03-25", "dep_1": "2027-04-05", year: "2026" },
      { "arr_1": "2027-03-25", "dep_1": "2027-04-05", year: "2026", count: "noarr" }]);
    check("tracker leap year|whole of 2027-28", t[0].n.days === tyLen(2027), "tracker counts " + t[0].n.days + ", 2027-28 has " + tyLen(2027));
    check("tracker leap year|1 Feb to 1 Mar 2028", t[1].n.days === 30, "tracker counts " + t[1].n.days + ", wanted 30 (29 February counted)");
    const row = (r, y) => (r.table ? r.table.rows.find((x) => x[0].startsWith(tyName(y))) : null);
    const a26 = row(t[2], 2026), a27 = row(t[2], 2027), b26 = row(t[3], 2026), b27 = row(t[3], 2027);
    check("tracker across 31 March|both days counted", a26 && a27 && +a26[1] === 7 && +a27[1] === 5, "25 Mar to 5 Apr 2027: " + (a26 && a26[1]) + " in 2026-27, " + (a27 && a27[1]) + " in 2027-28, wanted 7 and 5");
    check("tracker across 31 March|arrival day not counted", b26 && b27 && +b26[1] === 6 && +b27[1] === 5, "25 Mar to 5 Apr 2027, arrival day out: " + (b26 && b26[1]) + " in 2026-27, " + (b27 && b27[1]) + " in 2027-28, wanted 6 and 5");
    // planner: a later year may have its full length (366 in 2027-28), not one more
    const p = await runAll("returning-nri-planner", [{ ret: "2026-10-01", allabroad: true, e1: tyLen(2027) }, { ret: "2026-10-01", allabroad: true, e1: tyLen(2027) + 1 }]);
    check("planner day limits|2027-28", !p[0].empty && p[1].empty, tyLen(2027) + " days in 2027-28: " + (p[0].empty ? "refused: " + p[0].emptySub : "taken") + "; " + (tyLen(2027) + 1) + ": " + (p[1].empty ? "refused" : "taken"));
    // RNOR calculator: the days a year after you return, for a return in 2026-27, so the year after is 2027-28
    const r = await runAll("rnor-calculator", [{ arr: "2026-10-01", yrs: 10, vis: 0, after: tyLen(2027) }]);
    check("rnor day limits|a full leap year after you return", !r[0].empty, "rnor-calculator with " + tyLen(2027) + " days a year after returning (2027-28 has " + tyLen(2027) + "): " + (r[0].empty ? "refused: " + r[0].emptySub : "taken"));
    summary.push("3. day limits and leap years: status page " + L + "/" + l4 + "/" + l7 + ", tracker, planner and RNOR calculator checked");
  }

  // ---- 4. NRE interest not taxed while non-resident, NRO taxed: across pages
  {
    const AMT = 10000000, RATE = 7, I = AMT * RATE / 100;   // ₹1 crore at 7%: ₹7 lakh of interest
    const OTHERS = [0, 300000, 1200000, 2000000];
    const acct = await runAll("nre-nro-calculator", OTHERS.map((o) => ({ amt: AMT, rnre: RATE, rnro: RATE, rfcnr: 0, fx: 0, hrate: 0, trate: 0, trc: "n", other: o, regime: "new" })));
    const itIn = [];
    for (const o of OTHERS) for (const res of ["nr", "res"]) { itIn.push({ oth: o, res }); itIn.push({ oth: o, fd: I, res }); }
    const it = await runAll("income-tax-calculator", itIn);
    const itTax = (o, fd, res) => { const r = it[itIn.findIndex((x) => x.oth === o && (x.fd || 0) === fd && x.res === res)]; return r.empty ? 0 : r.n.newTax; };   // no income: the page asks for some, tax nil
    OTHERS.forEach((o, k) => {
      const n = acct[k].n, nrTax = itTax(o, I, "nr") - itTax(o, 0, "nr"), resTax = itTax(o, I, "res") - itTax(o, 0, "res");
      check("NRE not taxed|other income " + inr(o), n.nreNet === I, "nre-nro-calculator keeps " + inr(n.nreNet) + " of " + inr(I) + " NRE interest (no tax where you live entered)");
      check("NRO tax = income tax calculator, non-resident|other income " + inr(o), n.nroTax === nrTax,
        "nre-nro-calculator " + inr(n.nroTax) + " on " + inr(I) + " of NRO interest; income-tax-calculator (non-resident, new regime) " + inr(nrTax));
      if (o + I <= 1200000) check("NRO: no rebate for a non-resident|other income " + inr(o), n.nroTax > resTax,
        "nre-nro-calculator " + inr(n.nroTax) + ", a resident would pay " + inr(resTax));
    });
    // planner: NRE taxed only once you are resident, NRO in every status; status page's table says the same
    const pi = await (await open("returning-nri-planner/")).evaluate(() => TB.nri.returnItems({ nre: true, nro: true, fbank: true }, [{ status: "nr" }, { status: "rnor" }, { status: "ror" }])
      .map((it) => ({ name: it.name, tax: it.tax, fa: it.fa })));
    const pNre = pi.find((x) => x.name === "NRE account"), pNro = pi.find((x) => x.name === "NRO account"), pF = pi.find((x) => /Foreign bank/.test(x.name));
    check("planner NRE|non-resident", pNre && pNre.tax[0] === false, "planner says NRE interest " + (pNre && pNre.tax[0] ? "taxed" : "not taxed") + " for a non-resident; nre-nro-calculator charges ₹0");
    check("planner NRO|every status", pNro && pNro.tax.every(Boolean), "planner NRO taxed by status nr/rnor/ror: " + (pNro && pNro.tax.join("/")));
    const sp = await runAll("residential-status-calculator", [{ days: 0, prev4: 0, prev7: 0 }, { days: 200, prev4: 0, prev7: 0, nr10: 10 }, { days: 200, prev4: 1000, prev7: 2000, nr10: 0 }]);
    const cell = (r, re) => { const x = r.table.rows.find((y) => re.test(y[0])); return x ? x[1] : "(no row)"; };
    ["nr", "rnor", "ror"].forEach((s, k) => {
      check("status table vs planner|" + s + " NRO", stOf(sp[k].n) === s && /^Yes/.test(cell(sp[k], /NRO/)) === pNro.tax[k], s + ": status table says NRO " + cell(sp[k], /NRO/) + ", planner " + pNro.tax[k]);
      check("status table vs planner|" + s + " foreign income", /^Yes/.test(cell(sp[k], /^Foreign interest/)) === pF.tax[k], s + ": status table says foreign income " + cell(sp[k], /^Foreign interest/) + ", planner " + pF.tax[k]);
    });
    check("status table|non-resident NRE", /^No/.test(cell(sp[0], /NRE/)), "status table, non-resident, NRE interest: " + cell(sp[0], /NRE/));
    // Ask
    const ask = await (await open("ask/")).evaluate(() => { const r = TB.ask.answer("Is interest on NRE and NRO accounts taxed?"); const id = r.qa && r.qa.id; return { id, a: id && TB.ask.qa(id).a }; });
    check("Ask NRE/NRO", ask.id === "nre-nro" && /NRE[^.]*tax-free/.test(ask.a) && /NRO[^.]*taxed/.test(ask.a), "Ask answers " + ask.id + ": " + ask.a);
    summary.push("4. NRE/NRO: " + OTHERS.length + " income levels on nre-nro-calculator vs income-tax-calculator; planner, status table and Ask");
  }

  // ---- 5. non-residents: no rebate, no higher exemption, no indexation, no basic exemption against gains
  {
    const CASES = [
      { rg: "new", inc: 700000, age: 30 }, { rg: "new", inc: 1200000, age: 30 }, { rg: "new", inc: 1300000, age: 30 },
      { rg: "old", inc: 400000, age: 30 }, { rg: "old", inc: 500000, age: 65 }, { rg: "old", inc: 800000, age: 85 },
      { rg: "old", inc: 500000, age: 85 }, { rg: "new", inc: 6000000, age: 30 }
    ];
    // Worked out here: slab tax on TB.tax.slabsFor as a non-resident (no rebate), surcharge none under ₹50 lakh, cess.
    const eng = await (await open("income-tax-slab-calculator/")).evaluate((cs) => cs.map((c) => {
      const tax = (res) => {
        let t = 0; TB.tax.slabsFor(c.rg, c.age, res, "2026-27").forEach((s) => { t += Math.max(0, Math.min(c.inc, s.to) - s.from) * s.rate; });
        return t;
      };
      const C = (res) => TB.tax.compute({ regime: c.rg, year: "2026-27", age: c.age, resident: res, other: c.inc });
      return { handNr: c.inc <= 5e6 ? Math.round(tax(false) * (1 + TB.tax.L.cess)) : null, engNr: C(false).total, engRes: C(true).total, rebNr: C(false).rebate };
    }), CASES);
    const slab = await runAll("income-tax-slab-calculator", CASES.flatMap((c) => [{ inc: c.inc, age: c.age, regime: c.rg, res: "nr" }, { inc: c.inc, age: c.age, regime: c.rg, res: "res" }]));
    const itax = await runAll("income-tax-calculator", CASES.flatMap((c) => [{ oth: c.inc, age: c.age, res: "nr" }, { oth: c.inc, age: c.age, res: "res" }]));
    const adv = await runAll("advance-tax-calculator", CASES.flatMap((c) => [{ how: "inc", other: c.inc, age: c.age, regime: c.rg, res: "nr", tds: 0 }, { how: "inc", other: c.inc, age: c.age, regime: c.rg, res: "res", tds: 0 }]));
    const askP = await open("ask/");
    const ask = await askP.evaluate((cs) => cs.map((c) => {
      const r = TB.ask.answer("nri tax on " + c.inc / 1e5 + " lakh taxable income" + (c.age >= 60 ? " age " + c.age : ""));
      return r.tax ? { res: r.tax.resident, age: r.tax.age, nw: r.tax["new"] && r.tax["new"].total, old: r.tax.old && r.tax.old.total } : null;
    }), CASES);
    CASES.forEach((c, k) => {
      const e = eng[k], tag = c.rg + " regime, " + inr(c.inc) + ", age " + c.age;
      if (e.handNr != null) check("engine, non-resident = slabs with no rebate|" + tag, e.engNr === e.handNr && e.rebNr === 0, "TB.tax.compute " + inr(e.engNr) + " (rebate " + inr(e.rebNr) + "), slabs as a non-resident plus cess " + inr(e.handNr));
      const pg = [["income-tax-slab-calculator", slab[2 * k].n.total, slab[2 * k + 1].n.total],
        ["income-tax-calculator", itax[2 * k].n[c.rg === "new" ? "newTax" : "oldTax"], itax[2 * k + 1].n[c.rg === "new" ? "newTax" : "oldTax"]],
        ["advance-tax-calculator", adv[2 * k].n.net, adv[2 * k + 1].n.net]];
      // Ask: "nri tax on N lakh taxable income [age A]"; no age given is read as under 60
      const a = ask[k];
      check("Ask reads it as a non-resident of that age|" + tag, a && a.res === false && (a.age || 30) === c.age, "Ask gave " + JSON.stringify(a));
      if (a) pg.push(["ask", a[c.rg === "new" ? "nw" : "old"], null]);
      for (const [name, nr, res] of pg) {
        check("non-resident tax|" + tag + "|" + name, nr === e.engNr, name + " " + inr(nr) + ", engine " + inr(e.engNr));
        if (res != null) check("resident tax|" + tag + "|" + name, res === e.engRes, name + " " + inr(res) + ", engine " + inr(e.engRes));
      }
    });
    // Property: long-term and short-term gains for a non-resident, property capital gains vs NRI property TDS
    const PROPS = [
      { pdate: "2015-01-01", term: "lt", cost: 3000000, price: 5000000, other: 0 },
      { pdate: "2015-01-01", term: "lt", cost: 3000000, price: 5000000, other: 1000000 },
      { pdate: "2015-01-01", term: "lt", cost: 2000000, price: 12000000, other: 0 },
      { pdate: "2025-06-01", term: "st", cost: 3000000, price: 5000000, other: 0 },
      { pdate: "2025-06-01", term: "st", cost: 3000000, price: 5000000, other: 800000 }
    ];
    const pcg = await runAll("property-capital-gains-calculator", PROPS.flatMap((p) => ["nr", "res"].map((res) => ({ pdate: p.pdate, pcost: p.cost, sdate: "2026-12-01", sprice: p.price, other: p.other, regime: "new", res }))));
    const ptds = await runAll("nri-property-tds-calculator", PROPS.map((p) => ({ price: p.price, cost: p.cost, oinc: p.other, term: p.term, sreg: "new" })));
    const LT = await (await open("nri-property-tds-calculator/")).evaluate(() => ({ lt: TB.tax.SPECIAL.filter((s) => s.key === "ltcg112")[0].rate, cess: TB.tax.L.cess }));
    PROPS.forEach((p, k) => {
      const nr = pcg[2 * k].n, rs = pcg[2 * k + 1].n, t = ptds[k].n, gain = p.price - p.cost;
      const tag = (p.term === "lt" ? "long-term" : "short-term") + " gain " + inr(gain) + ", other income " + inr(p.other);
      check("property: CG page = NRI TDS page, non-resident|" + tag, nr.tax === t.taxOnGain, "property-capital-gains-calculator " + inr(nr.tax) + ", nri-property-tds-calculator " + inr(t.taxOnGain));
      if (p.term === "lt") {
        check("property: no indexation for a non-resident|" + tag, nr.idx === 0 && nr.taxIdx == null && rs.taxIdx != null, "non-resident method " + nr.method + (nr.taxIdx != null ? ", indexed tax " + inr(nr.taxIdx) : "") + "; resident offered indexation: " + (rs.taxIdx != null));
        if (!p.other && gain <= 5e6) check("property: no basic exemption against gains for a non-resident|" + tag, nr.tax === Math.round(gain * LT.lt * (1 + LT.cess)), "non-resident tax " + inr(nr.tax) + ", wanted " + inr(Math.round(gain * LT.lt * (1 + LT.cess))) + " (" + LT.lt * 100 + "% of the whole gain plus cess)");
      }
      // with other income, the resident's rebate on that income is lost to the gain, so only the no-other-income cases
      if (!p.other) check("property: non-resident pays at least a resident|" + tag, nr.tax >= rs.tax, "non-resident " + inr(nr.tax) + ", resident " + inr(rs.tax));
    });
    summary.push("5. non-residents: " + CASES.length + " income cases on engine, slab, income tax, advance tax calculators and Ask; " + PROPS.length + " property sales");
  }

  // ---- 6. foreign tax credit
  {
    const FT = [
      { sal: 0, oth: 0, rows: [["US", "div", 500000, 100000]] },
      { sal: 2000000, oth: 0, rows: [["US", "div", 1000000, 300000]] },
      { sal: 2000000, oth: 0, rows: [["UK", "int", 400000, 20000], ["US", "div", 600000, 250000]] },
      { sal: 0, oth: 0, rows: [["US", "ltcg", 1000000, 200000]] },
      { sal: 1500000, oth: 200000, rows: [["Singapore", "sal", 3000000, 600000], ["US", "ltcg", 2000000, 500000]] },
      { sal: 5000000, oth: 0, rows: [["US", "sal", 6000000, 2500000]] },
      { sal: 0, oth: 0, rows: [["US", "div", 1300000, 400000]] },
      { sal: 900000, oth: 0, rows: [["Canada", "rent", 500000, 150000]] },
      { sal: 0, oth: 0, rows: [["UAE", "oth", 200000, 50000]] }
    ];
    const over = (c, st, rows) => {
      const o = { sal: c.sal, oth: c.oth, st, regime: "new", age: 30, ra: 0 };
      rows.forEach((r, k) => { o["ctry_" + (k + 1)] = r[0]; o["kind_" + (k + 1)] = r[1]; o["amt_" + (k + 1)] = r[2]; o["ftax_" + (k + 1)] = r[3]; o["dtaa_" + (k + 1)] = "y"; o["cap_" + (k + 1)] = 0; });
      return o;
    };
    const ftcIn = [];
    FT.forEach((c) => { ftcIn.push(over(c, "ror", c.rows)); ftcIn.push(over(c, "rnor", c.rows)); ftcIn.push(over(c, "nr", c.rows)); });
    const ftc = await runAll("foreign-tax-credit-calculator", ftcIn);
    // Indian tax with and without the foreign income, from the engine as the FTC page feeds it (salary abroad joins
    // salary; long-term gains at 12.5%; the rest at slab rates)
    const marg = await (await open("foreign-tax-credit-calculator/")).evaluate((cs) => cs.map((c) => {
      let fs = 0, fo = 0, fl = 0;
      c.rows.forEach((r) => { if (r[1] === "sal") fs += r[2]; else if (r[1] === "ltcg") fl += r[2]; else fo += r[2]; });
      const w = TB.tax.compute({ regime: "new", salary: c.sal + fs, other: c.oth + fo, ltcg112: fl }).total;
      const wo = TB.tax.compute({ regime: "new", salary: c.sal, other: c.oth }).total;
      return { w, wo };
    }), FT);
    // the income tax calculator on the same income, for the tax before credit (no long-term gains on these)
    const itIn = FT.map((c) => {
      let fs = 0, fo = 0, fl = 0;
      c.rows.forEach((r) => { if (r[1] === "sal") fs += r[2]; else if (r[1] === "ltcg") fl += r[2]; else fo += r[2]; });
      return { salary: c.sal + fs, oth: c.oth + fo, ltcg112: fl, res: "res" };
    });
    const it = await runAll("income-tax-calculator", itIn);
    FT.forEach((c, k) => {
      const r = ftc[3 * k], tag = c.rows.map((x) => x[0] + " " + x[1] + " " + inr(x[2]) + " (tax abroad " + inr(x[3]) + ")").join(", ") + "; salary " + inr(c.sal);
      const n = r.n, ftaxAll = c.rows.reduce((s, x) => s + x[3], 0);
      if (r.empty) { check("ftc runs|" + tag, false, r.emptySub); return; }
      check("ftc: credit <= foreign tax|" + tag, n.credit <= ftaxAll, "credit " + inr(n.credit) + ", foreign tax " + inr(ftaxAll));
      check("ftc: credit <= the year's tax|" + tag, n.credit <= n.tax && n.pay >= 0, "credit " + inr(n.credit) + ", Indian tax " + inr(n.tax) + ", pay " + inr(n.pay));
      const rows = r.table ? r.table.rows : [], num = (s) => +String(s).replace(/[^\d]/g, "");
      rows.forEach((row) => check("ftc: row credit <= Indian tax on it|" + tag + "|" + row[0] + " " + row[1], num(row[5]) <= num(row[4]) && num(row[5]) <= num(row[3]),
        row[0] + " from " + row[1] + ": credit " + row[5] + ", Indian tax on it " + row[4] + ", tax abroad " + row[3]));
      const m = marg[k];
      check("ftc: credit <= Indian tax on the foreign income|" + tag, n.credit <= m.w - m.wo, "credit " + inr(n.credit) + ", Indian tax with the foreign income " + inr(m.w) + " less without " + inr(m.wo) + " = " + inr(m.w - m.wo));
      check("ftc: tax before credit = income tax calculator|" + tag, n.tax === it[k].n.newTax, "foreign-tax-credit-calculator " + inr(n.tax) + ", income-tax-calculator " + inr(it[k].n.newTax));
      check("ftc: nil for RNOR and non-residents|" + tag, ftc[3 * k + 1].n.credit === 0 && ftc[3 * k + 2].n.credit === 0 && ftc[3 * k + 1].n.tax === 0 && ftc[3 * k + 2].n.tax === 0,
        "RNOR credit " + ftc[3 * k + 1].n.credit + ", non-resident " + ftc[3 * k + 2].n.credit);
    });
    summary.push("6. foreign tax credit: " + FT.length + " cases, each as ROR, RNOR and non-resident");
  }

  // ---- 7. Schedule FA and the NRO repatriation limit
  {
    const fa = await runAll("schedule-fa-helper", ["nr", "rnor", "ror"].map((st) => ({ st, "k_1": "bank", "ctry_1": "US", "nm_1": "Bank", "pk_1": 500000, "cl_1": 400000 })));
    const pi = await (await open("returning-nri-planner/")).evaluate(() => TB.nri.returnItems({ fbank: true, fshares: true, fprop: true }, [{ status: "nr" }, { status: "rnor" }, { status: "ror" }]).map((it) => it.fa));
    ["nr", "rnor", "ror"].forEach((st, k) => {
      const want = st === "ror";
      check("Schedule FA|" + st, (fa[k].n.must === 1) === want && pi.every((f) => f[k] === want), "schedule-fa-helper must=" + fa[k].n.must + ", planner Schedule FA flags " + pi.map((f) => f[k]).join("/") + " for " + st);
    });
    const FX = 85;
    const rep = await runAll("repatriation-calculator", [{ nro: 1e6 * FX, fx: FX, sent: 0 }, { nro: 1e6 * FX + FX, fx: FX, sent: 0 }, { nre: 5e8, nro: 0 }]);
    check("NRO limit|US$1 million", rep[0].n.sendUsd === 1e6 && rep[0].n.overUsd === 0 && rep[1].n.overUsd === 1, "US$1,000,000: send " + rep[0].n.sendUsd + ", over " + rep[0].n.overUsd + "; US$1,000,001: over " + rep[1].n.overUsd);
    check("NRE no limit|₹50 crore", rep[2].n.nre === 5e8 && /No limit/.test(rep[2].verdict), "repatriation-calculator: " + rep[2].verdict);
    const notes = await (await open("nre-nro-calculator/")).evaluate(() => (TB.calc["nre-nro-calculator"]({ amt: 100000, rnre: 7, rnro: 0, rfcnr: 0 }).notes || []).join(" "));
    check("NRO limit|nre-nro-calculator says the same", /NRO up to US\$1 million/.test(notes) && /NRE and FCNR\(B\) freely/.test(notes), "nre-nro-calculator notes: " + notes.slice(0, 200));
    summary.push("7. Schedule FA (3 statuses, helper and planner); NRO limit on repatriation and NRE/NRO pages");
  }

  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fx = FIXME[r.key];
    if (fx) {
      seen.add(r.key);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/nri_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\n" + summary.join("\n") + "\nPages: " + Object.keys(pages).join(", "));
  console.log(`nri cross-check: ${Object.keys(pages).length} pages; ${results.length} checks, ${fails} failed, ${skipped} known-bug checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();

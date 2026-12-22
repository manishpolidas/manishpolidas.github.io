// Small savings and deposit schemes agree across every page that uses them, tax year 2026-27.
//   Rates       The rate each page uses in its sums for PPF, Sukanya Samriddhi (SSY), SCSS, NSC, KVP, the post office
//               five-year time deposit, the RBI floating-rate bond (NSC + 0.35%) and EPF is the configured one: the
//               scheme dicts in tools/schemes_save.py (RATES), tools/schemes_retire.py (PPF, EPF), tools/schemes_more.py
//               (RFRB, ELSS), read with python3. tests/rate_quarter.py checks the quarter's label; this checks the
//               number. Pages: sukanya-samriddhi-calculator, scss-calculator, nsc-calculator, kvp-calculator,
//               tax-saver-fd-calculator (static/t/ssav-calc.js), ppf-calculator (sret-ppf.js), epf-calculator,
//               elss-calculator (its PPF comparison), rbi-floating-rate-bonds-calculator, goal-savings-calculator (the
//               rates it names), retirement-corpus-calculator (its PPF and EPF defaults), pro-investment-plan
//               (TB.pro.investRates) and pro-retirement-plan (TB.pro.retireNorm defaults). Each rate is read back
//               from a result (year-1 interest ÷ principal), both with the form as it loads and with the rate left blank.
//   Maturity    For the same principal and years, each page's figure against a formula written out here, from the
//               scheme rules the pages state in their code comments and rules tables:
//                 PPF, SSY   interest a twelfth of the yearly rate on the lowest balance between the 5th and the month
//                            end, added on 31 March: paid by 5 April the year's deposit earns 12 months, paid monthly
//                            13/24 of a year, paid late March nothing; rounded to the rupee each year. PPF matures after
//                            the opening year and 15 full tax years (16 deposits); SSY takes 15 years of deposits and
//                            matures 21 years after opening.
//                 NSC        compounded yearly, paid at maturity: P × (1 + r)^5.
//                 KVP        doubles in the months fixed for the rate (115 at 7.5%: 12 × ln 2 ÷ ln 1.075, rounded).
//                 SCSS       paid every quarter, not compounded: P × r ÷ 4.
//                 PO TD 5y   compounded quarterly, paid out yearly: P × ((1 + r/4)^4 − 1) a year.
//                 Bank FD    cumulative, compounded quarterly: P × (1 + r/4)^20 over five years.
//                 RFRB       paid half-yearly, not compounded: P × c ÷ 2 each half-year.
//                 RD         each instalment at the start of a month, compounded quarterly: Σ R (1 + r/4)^(months left ÷ 3).
//                 POMIS      paid monthly, not compounded: P × r ÷ 12.
//                 EPF        each month's money earns from the month after it goes in, added at the year end.
//               Cross-page: ppf-calculator against sukanya (same rate typed), elss-calculator's and retirement-corpus's
//               and pro-retirement-plan's PPF projections, tax-saver-fd (post office) against deposit-return (Time
//               Deposit), tax-saver-fd (cumulative) against deposit-return (cumulative FD).
//   80C         Caps and minimums: TB.tax.L.c80 is the yearly cap on every page that takes a deposit (PPF, SSY,
//               tax-saver FD, ELSS's PPF comparison, APY's 80CCD(1) share, keep-alive checker); the PPF ₹500 and SSY
//               ₹250 minimums agree between the calculators and the keep-alive checker. Tax saved by a ₹1.5 lakh deposit
//               (old regime, ₹20 lakh salary, other 80C of 0, ₹1 lakh and ₹1.5 lakh) is the same on every scheme
//               page and equals TB.tax.compute with and without the deduction; march-tax-saver's 80C room and
//               tax-saving-plan's 80C total with several schemes are capped at the same limit.
//   Lock-in     lock-in-tracker's maturity dates for PPF, SSY, NSC, SCSS and the tax-saver FD match the terms on the
//               scheme pages (PPF: 1 April after the 15th full tax year; SSY: 21 years).
//   Seniors     scss-calculator's tax with the SCSS interest equals senior-citizen-tax-calculator given that interest.
//   Quarter     The clock is pinned to 31 December 2026 and to 1 January 2027 (the day after config.RATE_QTR ends).
//               Expected on both days: every page still uses the configured rates (no page switches rates by itself:
//               a maintainer updates RATE_QTR and the rates). On 31 December the "These were the rates for ..." note
//               is hidden; on 1 January it shows on every page that shows a small-savings rate, the build-time
//               .ratenote and script-drawn TB.rateNote() alike.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/schemes_crosscheck.js [-v]      (build first)
const path = require("path");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright");
const serve = require("./serve");

const SRC = path.join(__dirname, "..");
const TODAY = "2026-12-22";                 // tax year 2026-27, whatever the real clock or TB_TODAY says
const QDAYS = ["2026-12-31", "2027-01-01"];  // the last day of config.RATE_QTR and the day after
const at = (d) => new Date(d + "T12:00:00+05:30");

// The configured rates and limits, from the Python the pages are built from.
const CFG = JSON.parse(execFileSync("python3", ["-c", [
  "import json,sys; sys.path[:0]=['.','tools']",
  "import config as C, schemes_save as S, schemes_retire as R, schemes_more as M",
  "print(json.dumps(dict(q=C.RATE_QTR, rates=S.RATES, kvpMonths=S.KVP_MONTHS, data=S.DATA, ppf=R.PPF, epf=R.EPF, rfrb=M.RFRB, elss=M.ELSS)))"
].join("\n")], { cwd: SRC, encoding: "utf8" }));

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "quarter note shown on 2027-01-01|pro-investment-plan/": "FIXME: pro-investment-plan's rate table shows PPF 7.1% and Sukanya 8.2% as \"Government rate in this site’s checks\" (static/t/pro-invest.js RATES, typed in, not read from config). On 1 January 2027 the October to December 2026 quarter has ended but the page shows no \"These were the rates for October to December 2026\" note (no .ratenote, no TB.rateNote()). Found 22 Dec 2026",
  "quarter note shown on 2027-01-01|pro-retirement-plan/": "FIXME: pro-retirement-plan's PPF default is \"Assumed 7.1%; reset every quarter\" (static/t/pro-retire.js, typed in) and its moves table says \"PPF (7.1% assumed)\". On 1 January 2027 it shows no \"These were the rates for October to December 2026\" note. Labelled an assumption, so arguably by design; decide and either add TB.rateNote() or move this to a by-design note. Found 22 Dec 2026",
  "no past due date on 2027-01-01|ppf-calculator/": "FIXME: ppf-calculator's notes read \"The rate for January to March 2027 is due by 31 December 2026\" (tools/schemes_retire.py PPF next) and keep saying it on 1 January 2027 and after. STALE_TEXT lists the row (ends 2026-12-31), so the build warns, but the page doesn't switch by itself; a [data-until] or a past-tense form would. Found 22 Dec 2026",
  "same rule|deposit-return-calculator/ Time Deposit vs tax-saver-fd-calculator/ (post office)": "FIXME: a 5-year Post Office Time Deposit of ₹1,00,000 at 7.5%: deposit-return-calculator treats it as cumulative (interest reinvested, maturity ₹1,44,995, interest ₹44,995); tax-saver-fd-calculator's post office option follows the scheme rule, compounded quarterly and paid out yearly (₹7,714 a year, ₹38,568 over five years). India Post: interest payable annually but calculated quarterly. The two pages differ by ₹6,427 on the same deposit. Found 22 Dec 2026",
  "80C cap|elss-calculator/ PPF comparison, SIP over the cap": "FIXME: elss-calculator caps each instalment at ₹1.5 lakh (static/t/smore-elss.js ppf() and fd(): Math.min(x.a, C80)), not each year's total. A ₹20,000 SIP (₹2.4 lakh a year) for 5 years, held 15: its PPF comparison is ₹28,51,578, but PPF takes at most ₹1.5 lakh a year (₹17,82,234 paid monthly). The page's own hint says \"PPF and a tax-saver FD take at most ₹1.5 lakh a year, so the comparison puts in no more than that\"; the FD comparison has the same gap. Found 22 Dec 2026"
};

const P = 100000;   // the principal for lump-sum schemes
const SAL = 2000000; // salary for the 80C cases: every rupee of 80C is at the 30% slab in the old regime

// ---- the formulas, written out from the scheme rules (see the header)
const R1 = (n) => Math.round(Math.round(n * 100) / 100);
function ppfLike(dep, years, r, when, payYears) {
  let b = 0; const out = [];
  for (let y = 1; y <= years; y++) {
    const d = y <= (payYears || years) ? dep : 0;
    const part = d ? { apr: 1, mon: 13 / 24, mar: 0 }[when] : 0;
    const i = R1(b * r + d * r * part);
    b += d + i; out.push(b);
  }
  return out;
}
const nscMat = (p, r) => Math.round(p * Math.pow(1 + r, 5));
const kvpMonths = (r) => Math.round(12 * Math.log(2) / Math.log(1 + r));
const scssQ = (p, r) => Math.round(p * r / 4);
const tdYear = (p, r) => p * (Math.pow(1 + r / 4, 4) - 1);
const fdCum = (p, r, yrs) => p * Math.pow(1 + r / 4, 4 * yrs);
const rdMat = (R, r, m) => { let s = 0; for (let j = 1; j <= m; j++) s += R * Math.pow(1 + r / 4, (m - j + 1) / 3); return s; };
const epfInt1 = (wMonth, r, ceil, eps) => {
  const ee = Math.round(wMonth * 0.12), epsm = Math.round(Math.min(wMonth, ceil) * eps), er = Math.round(wMonth * 0.12) - epsm;
  let s = 0; for (let k = 0; k < 12; k++) s += (ee + er) * k;   // April's money earns 11 months, March's none
  return Math.round(r / 12 * s);
};

// In the page: run a calculator with its form's defaults, overlaid with inp (as tests/run.js does).
const HELP = `
  window.__R = function (slug, inp) {
    var F = document.getElementById("tf");
    if (F && TB.T.setRows) TB.T.setRows(inp);
    var v = F ? TB.T.read(F) : { _given: {} };
    Object.keys(inp).forEach(function (k) { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    return TB.calc[slug](v);
  };
  window.__T = function (r) {
    var s = [r.verdict, r.sub, r.hint, r.html].concat(r.notes || []).concat((r.work || []).map(function (w) { return w && w.join(" "); }))
      .concat((r.rows || []).map(function (w) { return w && w.join(" "); })).join(" ");
    return s.replace(/<[^>]+>/g, "").replace(/\\s+/g, " ");
  };
  window.__ref80 = function (sal, c0, amt) {
    var t = function (d) { return TB.tax.compute({ regime: "old", age: 30, salary: sal, dedOld: d }).total; };
    var c = TB.tax.L.c80;
    return t(Math.min(c, c0)) - t(Math.min(c, c0 + amt));
  };
`;

// Rate probes: [page, scheme, the configured % a year, fn(blank) -> the rate the page used, as a fraction].
// blank: the rate field left empty (the page's data fallback) rather than the default the form loads with.
const RATE_PROBES = [
  ["sukanya-samriddhi-calculator/", "ssy", CFG.rates.ssy, `(b) => __R("sukanya-samriddhi-calculator", Object.assign({ dep: ${P}, gage: 0, when: "apr" }, b ? { rate: "" } : {})).n.y1 / ${P}`],
  ["scss-calculator/", "scss", CFG.rates.scss, `(b) => __R("scss-calculator", Object.assign({ amt: ${P}, age: 65 }, b ? { rate: "" } : {})).n.year / ${P}`],
  ["nsc-calculator/", "nsc", CFG.rates.nsc, `(b) => __R("nsc-calculator", Object.assign({ amt: ${P} }, b ? { rate: "" } : {})).n.y1 / ${P}`],
  ["kvp-calculator/", "kvp", CFG.rates.kvp, `(b) => __R("kvp-calculator", Object.assign({ amt: ${P} }, b ? { rate: "" } : {})).n.y1 / ${P}`],
  // the post office five-year deposit: compounded quarterly, so the year's interest is P × ((1 + r/4)^4 − 1); undo that
  ["tax-saver-fd-calculator/", "td5", CFG.rates.td5, `(b) => 4 * (Math.pow(1 + __R("tax-saver-fd-calculator", Object.assign({ amt: ${P}, pay: "po" }, b ? { rate: "" } : {})).n.y1 / ${P}, 0.25) - 1)`],
  // its PPF comparison: P × (1 + ppf)^5
  ["tax-saver-fd-calculator/", "ppf", CFG.rates.ppf, `(b) => Math.pow(__R("tax-saver-fd-calculator", { amt: ${P}, pay: "cum", rate: 7 }).n.ppf / ${P}, 0.2) - 1`],
  ["ppf-calculator/", "ppf", CFG.rates.ppf, `(b) => __R("ppf-calculator", Object.assign({ dep: ${P}, when: "apr", open: "2026", omon: "4", keep: "0" }, b ? { rate: "" } : {})).n.int1 / ${P}`],
  // a lump sum held one year: PPF grows by the rate
  ["elss-calculator/", "ppf", CFG.rates.ppf, `(b) => __R("elss-calculator", Object.assign({ mode: "lump", amt: ${P}, hold: 3 }, b ? { pr: "" } : {})).n.ppf / ${P}`, true],
  ["rbi-floating-rate-bonds-calculator/", "rfrb", CFG.rates.nsc + CFG.rfrb.spread, `(b) => __R("rbi-floating-rate-bonds-calculator", Object.assign({ amt: ${P}, years: 7 }, b ? { coupon: "" } : {})).n.yearly / ${P}`],
  // year 1 on a balance of P and a year's contributions, each month's earning from the month after: P + 5.5 months of a year's money
  ["epf-calculator/", "epf", CFG.epf.rate, `(b) => { var r = __R("epf-calculator", Object.assign({ basic: 600000, bal: ${P}, age: 30, ret: 31, vpf: 0, grow: 0 }, b ? { rate: "" } : {}));
     return r.empty ? NaN : r.n.int1 / (${P} + r.n.tot1 * 5.5); }`],
  ["retirement-corpus-calculator/", "ppf", CFG.rates.ppf, `(b) => { var v = TB.T.read(document.getElementById("tf")); return v.ppfr / 100; }`],
  ["retirement-corpus-calculator/", "epf", CFG.epf.rate, `(b) => { var v = TB.T.read(document.getElementById("tf")); return v.epfr / 100; }`],
  ["pro-investment-plan/", "ppf", CFG.rates.ppf, `(b) => TB.pro.investRates.ppf / 100`],
  ["pro-investment-plan/", "ssy", CFG.rates.ssy, `(b) => TB.pro.investRates.ssy / 100`],
  ["pro-investment-plan/", "epf", CFG.epf.rate, `(b) => TB.pro.investRates.epf / 100`],
  ["pro-retirement-plan/", "ppf", CFG.rates.ppf, `(b) => TB.pro.retireNorm({}).rPpf / 100`],
  ["pro-retirement-plan/", "epf", CFG.epf.rate, `(b) => TB.pro.retireNorm({}).rEpf / 100`],
  // the rates goal-savings names in its text ("8.2% for October to December 2026")
  ["goal-savings-calculator/", "ssy", CFG.rates.ssy, `(b) => { var m = /Sukanya Samriddhi, for a daughter under 10: ([\\d.]+)%/.exec(__T(__R("goal-savings-calculator", { goal: "edu", cost: 1000000, years: 15, girl: true }))); return m ? +m[1] / 100 : NaN; }`],
  ["goal-savings-calculator/", "ppf", CFG.rates.ppf, `(b) => { var m = /PPF: ([\\d.]+)%/.exec(__T(__R("goal-savings-calculator", { goal: "edu", cost: 1000000, years: 15, girl: true }))); return m ? +m[1] / 100 : NaN; }`]
];
// Pages that show a configured small-savings rate, and how to get the text a visitor reads (build-time note + result).
const RATE_PAGES = [...new Set(RATE_PROBES.map((x) => x[0]))];
const SHOW = {
  "sukanya-samriddhi-calculator/": `__R("sukanya-samriddhi-calculator", { dep: 150000, gage: 0 })`,
  "scss-calculator/": `__R("scss-calculator", { amt: 1500000 })`,
  "nsc-calculator/": `__R("nsc-calculator", { amt: 100000 })`,
  "kvp-calculator/": `__R("kvp-calculator", { amt: 100000 })`,
  "tax-saver-fd-calculator/": `__R("tax-saver-fd-calculator", { amt: 150000, pay: "po" })`,
  "ppf-calculator/": `__R("ppf-calculator", { dep: 150000 })`,
  "elss-calculator/": `__R("elss-calculator", { mode: "lump", amt: 150000, hold: 5 })`,
  "rbi-floating-rate-bonds-calculator/": `__R("rbi-floating-rate-bonds-calculator", { amt: 100000, years: 7 })`,
  "epf-calculator/": `__R("epf-calculator", { basic: 600000, age: 30 })`,
  "retirement-corpus-calculator/": `__R("retirement-corpus-calculator", { age: 35, spend: 50000, ppf: 500000, ppfy: 150000 })`,
  "goal-savings-calculator/": `__R("goal-savings-calculator", { goal: "edu", cost: 1000000, years: 15, girl: true })`,
  "pro-investment-plan/": `__R("pro-investment-plan", { ctc: 2000000, basic: 800000, invAmt: 150000, invYears: 15, invDaughter: true, invDaughterAge: 3, regime: "old" })`,
  "pro-retirement-plan/": `__R("pro-retirement-plan", { age: 35, retAge: 60, ctc: 2000000, basic: 800000, retPpf: 150000 })`
};
// EPF's rate is yearly (set for the tax year), not a small-savings quarter rate: no quarter note is expected for it.
const NOTE_EXEMPT = { "epf-calculator/": "EPF's rate is set for a tax year, not a quarter" };

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const errs = [];
  let ctx;
  const newCtx = async (day) => {
    if (ctx) await ctx.close();
    ctx = await browser.newContext({ serviceWorkers: "block" });
    await ctx.clock.setFixedTime(at(day));
    await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  };
  const open = async (rel) => {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    await p.evaluate(HELP);
    return p;
  };
  const results = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const inr = (n) => "₹" + Math.round(Number(n)).toLocaleString("en-IN");
  const pct = (x) => +(x * 100).toFixed(4) + "%";
  const near = (a, b, tol) => typeof a === "number" && Math.abs(a - b) <= (tol == null ? 1 : tol);
  const ev = async (p, fn, arg) => { try { return await p.evaluate(`(${fn})(${JSON.stringify(arg)})`); } catch (e) { return { err: e.message.split("\n")[0] }; } };
  const table = [];

  // ---- 0. the configuration agrees with itself
  {
    const R = CFG.rates;
    check("config|PPF rate", CFG.ppf.rate === R.ppf, "tools/schemes_retire.py PPF rate " + CFG.ppf.rate + "%, tools/schemes_save.py RATES ppf " + R.ppf + "%");
    check("config|ELSS page's PPF rate", CFG.elss.ppf === R.ppf, "tools/schemes_more.py ELSS ppf " + CFG.elss.ppf + "%, RATES ppf " + R.ppf + "%");
    check("config|RFRB NSC", CFG.rfrb.nsc === R.nsc, "tools/schemes_more.py RFRB nsc " + CFG.rfrb.nsc + "%, RATES nsc " + R.nsc + "%");
    check("config|RFRB coupon", Math.abs(CFG.rfrb.rate - (CFG.rfrb.nsc + CFG.rfrb.spread)) < 1e-9, "RFRB rate " + CFG.rfrb.rate + "% is not NSC " + CFG.rfrb.nsc + "% + " + CFG.rfrb.spread + "%");
    check("config|KVP months", kvpMonths(R.kvp / 100) === CFG.kvpMonths, "KVP_MONTHS " + CFG.kvpMonths + ", but " + R.kvp + "% compounded yearly doubles in " + kvpMonths(R.kvp / 100) + " months");
    check("config|PPF minimum", CFG.ppf.min === 500, "PPF min " + CFG.ppf.min);
  }

  await newCtx(TODAY);
  let L;
  {
    const p = await open("ppf-calculator/");
    L = await p.evaluate(() => TB.tax.L);
    await p.close();
  }
  for (const [k, v] of [["ssav c80", CFG.data.c80], ["PPF max", CFG.ppf.max], ["SSY max", CFG.data.ssy.max], ["tax-saver FD max", CFG.data.fd.max], ["ELSS c80", CFG.elss.c80]])
    check("80C cap|" + k, v === L.c80, k + " is " + inr(v) + ", TB.tax.L.c80 is " + inr(L.c80));

  // ---- 1. the rate each page uses, at TODAY and on both sides of the quarter's end
  const rateAt = {};   // day -> page|scheme -> fraction
  const noteAt = {};   // day -> page -> { built: shown?, text: script text }
  for (const day of [TODAY, ...QDAYS]) {
    await newCtx(day);
    rateAt[day] = {}; noteAt[day] = {};
    for (const rel of RATE_PAGES) {
      const p = await open(rel);
      for (const [r, sch, want, fn, oneYear] of RATE_PROBES.filter((x) => x[0] === rel)) {
        for (const blank of [false, true]) {
          let got = await ev(p, fn, blank);
          const key = rel + "|" + sch + (blank ? " (rate left blank)" : "");
          let ok;
          if (oneYear) {   // ELSS: n.ppf / P after the holding period; compare with the PPF lump-sum formula below
            const yrs = 3, w = ppfLike(P, yrs, want / 100, "apr", 1)[yrs - 1] / P;
            ok = near(got, w, 3e-5);
            check("rate used|" + day + "|" + key, ok, rel + " PPF comparison: " + inr(got * P) + " after 3 years on " + inr(P) + ", at " + want + "% it is " + inr(w * P));
          } else {
            ok = near(got, want / 100, 1e-5);
            check("rate used|" + day + "|" + key, ok, rel + " uses " + (typeof got === "number" ? pct(got) : JSON.stringify(got)) + " for " + sch + ", configured " + want + "%");
          }
          rateAt[day][key] = got;
        }
      }
      if (SHOW[rel]) {
        noteAt[day][rel] = await p.evaluate((x) => {
          const r = (0, eval)(x);
          const built = [...document.querySelectorAll(".ratenote [data-from]")].some((e) => !e.hidden && e.offsetParent !== null);
          return { built, text: r.empty ? "EMPTY " + r.emptySub : __T(r) };
        }, SHOW[rel]);
      }
      await p.close();
    }
  }
  // The quarter switch: the same rates either side; the note hidden on the last day, shown the day after
  const [D0, D1] = QDAYS, LABEL = "These were the rates for " + CFG.q.label;
  for (const key of Object.keys(rateAt[TODAY]))
    check("same rate across the quarter end|" + key, rateAt[D0][key] === rateAt[TODAY][key] && rateAt[D1][key] === rateAt[TODAY][key],
      key + ": " + [TODAY, D0, D1].map((d) => d + " " + rateAt[d][key]).join(", "));
  for (const rel of Object.keys(noteAt[D0])) {
    const a = noteAt[D0][rel], b = noteAt[D1][rel];
    check("quarter note hidden on " + D0 + "|" + rel, !a.built && a.text.indexOf(LABEL) < 0, rel + " shows \"" + LABEL + "\" on " + D0 + ", the quarter's last day");
    if (NOTE_EXEMPT[rel]) continue;
    check("quarter note shown on " + D1 + "|" + rel, b.built || b.text.indexOf(LABEL) >= 0,
      rel + " on " + D1 + " shows a small-savings rate with no \"" + LABEL + "\" note (no .ratenote on the page and none in the result)");
  }
  // Past dates in the future tense, on the day after the quarter: the PPF "next rate is due by" note
  {
    const t = noteAt[D1]["ppf-calculator/"].text, m = /is due by (\d+ \w+ \d{4})/.exec(t);
    check("no past due date on " + D1 + "|ppf-calculator/", !m || new Date(m[1] + " 12:00 GMT+0530") >= at(D1),
      "ppf-calculator on " + D1 + " still says the next rate \"is due by " + (m && m[1]) + "\" (tools/schemes_retire.py PPF next)");
  }

  // ---- 2. maturity and interest against the formulas, at today's clock
  await newCtx(TODAY);
  const R = CFG.rates, r = (k) => R[k] / 100;
  {
    // PPF: 16 deposits (opening year + 15 full years), by 5 April, monthly and late March
    const p = await open("ppf-calculator/");
    for (const when of ["apr", "mon", "mar"]) {
      const got = await ev(p, `(w) => __R("ppf-calculator", { dep: 150000, when: w, open: "2026", omon: "4", keep: "0" }).n`, when);
      const want = ppfLike(150000, 16, r("ppf"), when);
      check("maturity|ppf-calculator/|" + when, near(got.mat, want[15], 16) && got.years === 16,
        "₹1.5 lakh a year paid " + when + " at " + R.ppf + "%: page " + inr(got.mat) + " after " + got.years + " tax years, formula " + inr(want[15]) + " after 16");
      if (when === "apr") table.push("PPF ₹1.5 lakh × 16 by 5 April at " + R.ppf + "%: " + inr(got.mat));
    }
    // the cap: ₹2 lakh typed counts as ₹1.5 lakh
    const cap = await ev(p, `() => __R("ppf-calculator", { dep: 200000, when: "apr", open: "2026", omon: "4", keep: "0" }).n`);
    check("80C cap|ppf-calculator/ deposit", cap.deposits === 16 * L.c80, "₹2 lakh a year typed: deposits " + inr(cap.deposits) + ", wanted 16 × " + inr(L.c80));
    // the minimum: PPF's ₹500 matches the keep-alive checker's
    const min = await ev(p, `() => (TB.T.data() || {}).min`);
    check("minimum|PPF|ppf-calculator/", min === CFG.ppf.min, "ppf-calculator minimum " + inr(min) + ", tools/schemes_retire.py " + inr(CFG.ppf.min));
    // ppf-calculator at the SSY rate against the Sukanya calculator's first 15 years
    const t15 = await ev(p, `(rt) => __R("ppf-calculator", { dep: 150000, when: "apr", open: "2026", omon: "4", keep: "0", rate: rt }).table.rows[14].cells[3]`, R.ssy);
    table.push("PPF calculator at " + R.ssy + "%, balance after 15 years: " + inr(t15));
    await p.close();
    const q = await open("sukanya-samriddhi-calculator/");
    for (const when of ["apr", "mon", "mar"]) {
      const got = await ev(q, `(w) => __R("sukanya-samriddhi-calculator", { dep: 150000, gage: 0, when: w }).n`, when);
      const want = ppfLike(150000, CFG.data.ssy.term, r("ssy"), when, CFG.data.ssy.payYears);
      check("maturity|sukanya-samriddhi-calculator/|" + when, near(got.maturity, want[20], 21) && near(got.y15, want[14], 15),
        "₹1.5 lakh a year paid " + when + " at " + R.ssy + "%: page " + inr(got.y15) + " after 15 years and " + inr(got.maturity) + " at 21, formula " + inr(want[14]) + " and " + inr(want[20]));
      if (when === "apr") {
        check("same rule|ppf-calculator/ vs sukanya-samriddhi-calculator/", near(t15, got.y15, 15),
          "₹1.5 lakh a year by 5 April at " + R.ssy + "% for 15 years: ppf-calculator " + inr(t15) + ", sukanya-samriddhi-calculator " + inr(got.y15));
        table.push("SSY ₹1.5 lakh × 15 by 5 April at " + R.ssy + "%: " + inr(got.y15) + " after 15 years, " + inr(got.maturity) + " at 21");
      }
    }
    const cap2 = await ev(q, `() => __R("sukanya-samriddhi-calculator", { dep: 200000, gage: 0, when: "apr" }).n.deposits`);
    check("80C cap|sukanya-samriddhi-calculator/ deposit", cap2 === CFG.data.ssy.payYears * L.c80, "₹2 lakh a year typed: deposits " + inr(cap2) + ", wanted 15 × " + inr(L.c80));
    const low = await ev(q, `(m) => { var a = __R("sukanya-samriddhi-calculator", { dep: m - 1, gage: 0 }), b = __R("sukanya-samriddhi-calculator", { dep: m, gage: 0 }); return [!!a.empty, !!b.empty]; }`, CFG.data.ssy.min);
    check("minimum|SSY|sukanya-samriddhi-calculator/", low[0] && !low[1], "SSY minimum " + inr(CFG.data.ssy.min) + ": one rupee less empty " + low[0] + ", at the minimum empty " + low[1]);
    await q.close();
    // NSC, KVP, SCSS, the post office TD and a cumulative bank FD (all static/t/ssav-calc.js), each on its own page
    const on = async (rel, fn) => { const pg = await open(rel), x = await ev(pg, fn, P); await pg.close(); return x; };
    const n = {
      nsc: await on("nsc-calculator/", `(P) => __R("nsc-calculator", { amt: P }).n`),
      kvp: await on("kvp-calculator/", `(P) => __R("kvp-calculator", { amt: P }).n`),
      scss: await on("scss-calculator/", `(P) => __R("scss-calculator", { amt: P, age: 65 }).n`),
      po: await on("tax-saver-fd-calculator/", `(P) => __R("tax-saver-fd-calculator", { amt: P, pay: "po", rate: "" }).n`),
      cum: await on("tax-saver-fd-calculator/", `(P) => __R("tax-saver-fd-calculator", { amt: P, pay: "cum", rate: ${R.td5} }).n`),
      fdcap: await on("tax-saver-fd-calculator/", `(P) => __R("tax-saver-fd-calculator", { amt: 200000, pay: "cum", rate: ${R.td5} }).n`)
    };
    check("maturity|nsc-calculator/", n.nsc.mat === nscMat(P, r("nsc")) && near(n.nsc.y1 + n.nsc.y2 + n.nsc.y3 + n.nsc.y4 + n.nsc.y5, n.nsc.int, 3),
      inr(P) + " at " + R.nsc + "%: page " + inr(n.nsc.mat) + " (yearly interest adds to " + inr(n.nsc.y1 + n.nsc.y2 + n.nsc.y3 + n.nsc.y4 + n.nsc.y5) + "), formula " + inr(nscMat(P, r("nsc"))));
    check("maturity|kvp-calculator/", n.kvp.mat === 2 * P && n.kvp.months === CFG.kvpMonths,
      inr(P) + " at " + R.kvp + "%: page doubles to " + inr(n.kvp.mat) + " in " + n.kvp.months + " months, configured " + CFG.kvpMonths);
    check("interest|scss-calculator/", n.scss.q === scssQ(P, r("scss")) && n.scss.year === 4 * n.scss.q && n.scss.total === 20 * n.scss.q,
      inr(P) + " at " + R.scss + "%: page " + inr(n.scss.q) + " a quarter, " + inr(n.scss.total) + " over 5 years; formula " + inr(scssQ(P, r("scss"))) + " a quarter");
    check("interest|tax-saver-fd-calculator/ (post office)", near(n.po.y1, tdYear(P, r("td5"))) && near(n.po.int, 5 * tdYear(P, r("td5")), 2),
      inr(P) + " at " + R.td5 + "%: page " + inr(n.po.y1) + " a year, " + inr(n.po.int) + " over 5; formula " + inr(tdYear(P, r("td5"))) + " a year");
    check("maturity|tax-saver-fd-calculator/ (cumulative)", near(n.cum.mat, fdCum(P, r("td5"), 5)),
      inr(P) + " at " + R.td5 + "% compounded quarterly: page " + inr(n.cum.mat) + ", formula " + inr(fdCum(P, r("td5"), 5)));
    check("80C cap|tax-saver-fd-calculator/ deposit", near(n.fdcap.mat, fdCum(L.c80, r("td5"), 5)),
      "₹2 lakh typed: page matures at " + inr(n.fdcap.mat) + ", wanted " + inr(L.c80) + " grown, " + inr(fdCum(L.c80, r("td5"), 5)));
    table.push("NSC " + inr(P) + ": " + inr(n.nsc.mat) + "; KVP " + inr(n.kvp.mat) + " in " + n.kvp.months + " months; SCSS " + inr(n.scss.q) + " a quarter; PO TD " + inr(n.po.y1) + " a year");

    // deposit-return: the same post office Time Deposit and cumulative FD, RD and POMIS
    const d = await open("deposit-return-calculator/");
    const dr = await ev(d, `(P) => { var o = { yrs: 5, mon: 0, sen: "n", pan: "y", regime: "new", inc: 0, cmp: "q" };
      var f = function (x) { return __R("deposit-return-calculator", Object.assign({}, o, x)).n; };
      return { td: f({ sch: "td", amt: P, rate: ${R.td5} }), fdc: f({ sch: "fdc", amt: P, rate: ${R.td5} }), rd: f({ sch: "rd", amt: 5000, rate: 6.7 }),
        mis: f({ sch: "mis", amt: 900000, rate: 7.4 }) }; }`, P);
    check("same rule|deposit-return-calculator/ Time Deposit vs tax-saver-fd-calculator/ (post office)", near(dr.td.interest, n.po.int, 2),
      "5-year post office Time Deposit, " + inr(P) + " at " + R.td5 + "%: deposit-return " + inr(dr.td.interest) + " of interest (maturity " + inr(dr.td.maturity) +
      "), tax-saver-fd " + inr(n.po.int) + " (" + inr(n.po.y1) + " paid out each year)");
    check("same rule|deposit-return-calculator/ cumulative FD vs tax-saver-fd-calculator/ (cumulative)", near(dr.fdc.maturity, n.cum.mat),
      inr(P) + " at " + R.td5 + "% compounded quarterly for 5 years: deposit-return " + inr(dr.fdc.maturity) + ", tax-saver-fd " + inr(n.cum.mat));
    check("maturity|deposit-return-calculator/ RD", near(dr.rd.maturity, rdMat(5000, 0.067, 60)),
      "₹5,000 a month for 60 months at 6.7%: page " + inr(dr.rd.maturity) + ", formula " + inr(rdMat(5000, 0.067, 60)));
    check("interest|deposit-return-calculator/ POMIS", dr.mis.monthly === Math.round(900000 * 0.074 / 12) && dr.mis.interest === Math.round(900000 * 0.074 * 5),
      "₹9 lakh at 7.4%: page " + inr(dr.mis.monthly) + " a month, " + inr(dr.mis.interest) + " over 5 years; formula " + inr(900000 * 0.074 / 12) + " and " + inr(900000 * 0.074 * 5));
    await d.close();

    // RFRB: half-yearly, not compounded
    const b = await open("rbi-floating-rate-bonds-calculator/");
    const rb = await ev(b, `(P) => __R("rbi-floating-rate-bonds-calculator", { amt: P, years: 7 }).n`, P);
    const c = (CFG.rfrb.nsc + CFG.rfrb.spread) / 100;
    check("interest|rbi-floating-rate-bonds-calculator/", rb.half === Math.round(P * c / 2) && rb.yearly === Math.round(P * c) && rb.totalInt === 7 * rb.yearly,
      inr(P) + " at " + pct(c) + ": page " + inr(rb.half) + " a half-year, " + inr(rb.totalInt) + " over 7 years; formula " + inr(P * c / 2) + " and " + inr(7 * P * c));
    await b.close();

    // EPF: year 1 on ₹50,000 a month of basic, no opening balance
    const e = await open("epf-calculator/");
    const ep = await ev(e, `() => __R("epf-calculator", { basic: 600000, age: 30, ret: 58, grow: 0, vpf: 0, bal: 0, base: "full", eps: "yes" }).n`);
    const w1 = epfInt1(50000, CFG.epf.rate / 100, CFG.epf.ceil, CFG.epf.eps);
    check("interest|epf-calculator/ year 1", ep.int1 === w1, "₹50,000 a month of basic at " + CFG.epf.rate + "%: page " + inr(ep.int1) + " of interest in year 1, formula " + inr(w1));
    await e.close();

    // ELSS's PPF comparison: a lump sum, and a SIP above ₹1.5 lakh a year (the comparison says it puts in no more than that)
    const s = await open("elss-calculator/");
    const el = await ev(s, `() => ({ lump: __R("elss-calculator", { mode: "lump", amt: 150000, hold: 15, pr: "" }).n,
      sip: __R("elss-calculator", { mode: "sip", amt: 20000, sipYears: 5, hold: 15, pr: "" }), c80: (TB.T.data() || {}).c80 })`);
    const lumpW = ppfLike(150000, 15, r("ppf"), "apr", 1)[14];
    check("maturity|elss-calculator/ PPF, lump sum", near(el.lump.ppf, lumpW, 15), "₹1.5 lakh once, 15 years at " + R.ppf + "%: page " + inr(el.lump.ppf) + ", formula " + inr(lumpW));
    const sipW = ppfLike(L.c80, 15, r("ppf"), "mon", 5)[14];
    check("80C cap|elss-calculator/ PPF comparison, SIP over the cap", near(el.sip.n.ppf, sipW, 30),
      "₹20,000 a month (₹2.4 lakh a year) for 5 years, held 15: PPF comparison " + inr(el.sip.n.ppf) + "; with " + inr(L.c80) + " a year (the most PPF takes) paid monthly it is " + inr(sipW));
    check("80C cap|elss-calculator/ c80", el.c80 === L.c80, "elss-calculator c80 " + inr(el.c80));
    await s.close();

    // retirement-corpus and pro-retirement-plan: PPF ₹1.5 lakh a year at the start of each year, 16 years
    const g = await open("retirement-corpus-calculator/");
    const gr = await ev(g, `() => __R("retirement-corpus-calculator", { age: 44, retire: 60, spend: 50000, ppfy: 150000 }).n.ppf`);
    const w16 = ppfLike(150000, 16, r("ppf"), "apr")[15];
    check("maturity|retirement-corpus-calculator/ PPF", near(gr, w16, 16), "₹1.5 lakh a year for 16 years at " + R.ppf + "%: page " + inr(gr) + ", formula " + inr(w16));
    await g.close();
    const pr = await open("pro-retirement-plan/");
    const pe = await ev(pr, `() => TB.pro.retire({ age: 44, retAge: 60, retPpf: 150000 }).ppfEnd`);
    check("maturity|pro-retirement-plan/ PPF", near(pe, w16, 16), "₹1.5 lakh a year for 16 years at " + R.ppf + "%: page " + inr(pe) + ", formula " + inr(w16));
    const pcap = await ev(pr, `() => TB.pro.retire({ age: 44, retAge: 60, retPpf: 200000 }).ppfEnd`);
    check("80C cap|pro-retirement-plan/ PPF", near(pcap, w16, 16), "₹2 lakh a year typed: page " + inr(pcap) + ", wanted the ₹1.5 lakh figure " + inr(w16));
    await pr.close();
  }

  // ---- 3. 80C: the tax a deposit saves, the same on every scheme page; caps and minimums
  {
    const pages = {
      "sukanya-samriddhi-calculator/": `(c0, a) => __R("sukanya-samriddhi-calculator", { dep: a, gage: 0, regime: "old", salary: ${SAL}, c80: c0 }).n.save`,
      "ppf-calculator/": `(c0, a) => __R("ppf-calculator", { dep: a, open: "2026", omon: "4", when: "apr", regime: "old", salary: ${SAL}, c80: c0 }).n.saved`,
      "nsc-calculator/": `(c0, a) => __R("nsc-calculator", { amt: a, regime: "old", salary: ${SAL}, c80: c0 }).n.save0`,
      "tax-saver-fd-calculator/": `(c0, a) => __R("tax-saver-fd-calculator", { amt: a, pay: "cum", rate: 7, regime: "old", salary: ${SAL}, c80: c0 }).n.save80`,
      "scss-calculator/": `(c0, a) => __R("scss-calculator", { amt: a, age: 65, regime: "old", salary: ${SAL}, c80: c0 }).n.save80`,
      "elss-calculator/": `(c0, a) => { var r = __R("elss-calculator", { mode: "lump", amt: a, hold: 3, regime: "old", salary: ${SAL}, age: 30, c80: c0 }); return r.n.save; }`
    };
    const AMT = L.c80;
    for (const [rel, fn] of Object.entries(pages)) {
      const p = await open(rel);
      for (const c0 of [0, 100000, L.c80]) {
        const res = await p.evaluate(`[(${fn})(${c0}, ${AMT}), __ref80(${SAL}, ${c0}, ${AMT})]`).catch((e) => [e.message, 0]);
        check("80C saved|" + rel + "|other 80C " + inr(c0), typeof res[0] === "number" && res[0] === res[1] && (c0 >= L.c80 || res[1] > 0),
          inr(AMT) + " deposit, " + inr(SAL) + " salary, old regime, other 80C " + inr(c0) + ": page saves " + inr(res[0]) + ", TB.tax.compute with and without gives " + inr(res[1]));
      }
      await p.close();
    }
    // APY: 80CCD(1) sits inside the 80C limit
    const a = await open("atal-pension-yojana-calculator/");
    const ap = await a.evaluate(`(() => { var r = __R("atal-pension-yojana-calculator", { join: 30, pension: "5000", freq: "m", regime: "old", salary: ${SAL}, c80: 145000 });
      return [r.n.saveYear, Math.round(__ref80(${SAL}, 145000, r.n.yearly)), r.n.yearly, (TB.T.data() || {}).c80]; })()`);
    check("80C saved|atal-pension-yojana-calculator/|other 80C ₹1,45,000", ap[0] === ap[1],
      "APY " + inr(ap[2]) + " a year with ₹1,45,000 of other 80C: page saves " + inr(ap[0]) + ", TB.tax.compute (only ₹5,000 left under " + inr(L.c80) + ") " + inr(ap[1]));
    check("80C cap|APY c80", ap[3] === L.c80, "atal-pension-yojana-calculator c80 " + inr(ap[3]) + ", TB.tax.L.c80 " + inr(L.c80));
    await a.close();
    // keep-alive checker: its minimums and caps
    const k = await open("ppf-ssy-keep-alive-checker/");
    const kd = await k.evaluate(() => TB.T.data());
    check("minimum|PPF|ppf-ssy-keep-alive-checker/", kd.ppf.min === CFG.ppf.min, "keep-alive PPF minimum " + inr(kd.ppf.min) + ", ppf-calculator " + inr(CFG.ppf.min));
    check("minimum|SSY|ppf-ssy-keep-alive-checker/", kd.ssy.min === CFG.data.ssy.min, "keep-alive SSY minimum " + inr(kd.ssy.min) + ", sukanya-samriddhi-calculator " + inr(CFG.data.ssy.min));
    check("80C cap|ppf-ssy-keep-alive-checker/", kd.ppf.max === L.c80 && kd.ssy.max === L.c80, "keep-alive maxima PPF " + inr(kd.ppf.max) + ", SSY " + inr(kd.ssy.max) + "; TB.tax.L.c80 " + inr(L.c80));
    check("deposit years|SSY|ppf-ssy-keep-alive-checker/", kd.ssy.payYears === CFG.data.ssy.payYears, "keep-alive SSY " + kd.ssy.payYears + " years of deposits, sukanya " + CFG.data.ssy.payYears);
    const kr = await k.evaluate(() => __R("ppf-ssy-keep-alive-checker", { ppf: true, ppf_miss: 2, ssy: true, ssy_miss: 2, ssy_yrs: 5 }).n);
    check("revival|ppf-ssy-keep-alive-checker/", kr.ppf_arrears === 2 * CFG.ppf.min && kr.ssy_total === 3 * CFG.data.ssy.min + 2 * 50,
      "2 years missed: PPF arrears " + inr(kr.ppf_arrears) + " (wanted " + inr(2 * CFG.ppf.min) + "), SSY total " + inr(kr.ssy_total) + " (wanted 3 × " + inr(CFG.data.ssy.min) + " + 2 × ₹50)");
    await k.close();
    // march-tax-saver: the 80C room, and what leaving it costs
    const m = await open("march-tax-saver/");
    for (const c0 of [0, 100000, 200000]) {
      const mt = await m.evaluate(`(() => { var r = __R("march-tax-saver", { sal: ${SAL}, age: 30, basic: 800000, epf: 0, c80: ${c0}, d80s: 0, d80p: 0, nps: 0, home: 0, other: 0, regime: "old" }).n;
        return [r.room80, r.lose80, __ref80(${SAL}, ${c0}, Math.max(0, TB.tax.L.c80 - ${c0}))]; })()`);
      const room = Math.max(0, L.c80 - c0);
      check("80C room|march-tax-saver/|80C " + inr(c0), mt[0] === room && typeof mt[1] === "number" && mt[1] === mt[2] && (room === 0 || mt[1] > 0),
        inr(c0) + " of 80C claimed: room " + inr(mt[0]) + " (wanted " + inr(room) + "), tax lost " + inr(mt[1]) + " (TB.tax.compute " + inr(mt[2]) + ")");
    }
    await m.close();
    // tax-saving-plan: PPF, Sukanya, NSC and a tax-saver FD together count once, up to the cap
    const t = await open("tax-saving-plan/");
    for (const set of [[["ppf", 60000]], [["sukanya-samriddhi", 60000], ["nsc", 30000]], [["ppf", 100000], ["sukanya-samriddhi", 50000], ["nsc", 50000], ["tax-saver-fd", 50000]]]) {
      const got = await t.evaluate(`(() => { var F = document.getElementById("tf"), v = TB.T.read(F), rows = ${JSON.stringify(set)};
        Object.keys(v).filter(function (k) { return /^(b|amt|paid)_\\d+$/.test(k); }).forEach(function (k) { delete v[k]; });
        var o = { salary: ${SAL}, basic: 800000, age: 30, regime: "old", par: "none" };
        rows.forEach(function (x, i) { o["b_" + (i + 1)] = x[0]; o["amt_" + (i + 1)] = x[1]; o["paid_" + (i + 1)] = 0; });
        Object.assign(v, o); for (var k in o) v._given[k] = true;
        var r = TB.calc["tax-saving-plan"](v); return r.empty ? -1 : r.n.c80; })()`);
      const tot = set.reduce((s2, x) => s2 + x[1], 0), want = Math.min(L.c80, tot);
      check("80C total|tax-saving-plan/|" + set.map((x) => x[0] + " " + inr(x[1])).join(" + "), got === want,
        set.map((x) => x[0] + " " + inr(x[1])).join(" + ") + ": plan counts " + inr(got) + " under 80C, wanted " + inr(want));
    }
    await t.close();
  }

  // ---- 4. lock-in tracker against the scheme pages' terms
  {
    const p = await open("lock-in-tracker/");
    const got = await p.evaluate(() => {
      const out = {};
      for (const sch of ["ppf", "ssy", "nsc", "fd", "scss"]) {
        const r = __R("lock-in-tracker", { sch_1: sch, amt_1: 100000, dt_1: "2026-04-03", lbl_1: "" });
        const t = r.empty ? "EMPTY " + r.emptySub : __T(r) + " " + JSON.stringify(r.table || "") + " " + JSON.stringify(r.n || "");
        out[sch] = t;
      }
      return out;
    });
    // PPF opened in 2026-27: 15 full tax years after it, so 31 March 2042 (ppf-calculator: "Matures 1 April 2042")
    const want = { ppf: ["31 Mar 2042", "31 March 2042"], ssy: ["3 Apr 2047", "3 April 2047"], nsc: ["3 Apr 2031", "3 April 2031"], fd: ["3 Apr 2031", "3 April 2031"], scss: ["3 Apr 2031", "3 April 2031"] };
    for (const [sch, w] of Object.entries(want))
      check("lock-in|lock-in-tracker/|" + sch, w.some((x) => got[sch].indexOf(x) >= 0), "opened 3 April 2026: lock-in tracker shows no " + w.join(" or ") + " for " + sch + " (" + got[sch].slice(0, 200) + ")");
    await p.close();
    const q = await open("ppf-calculator/");
    const m = await q.evaluate(() => __R("ppf-calculator", { dep: 150000, open: "2026", omon: "4", keep: "0" }).table.rows.map((x) => x.cells[4]).join(" "));
    check("lock-in|ppf-calculator/", /Matures 1 April 2042/.test(m), "ppf-calculator, opened in 2026-27: no \"Matures 1 April 2042\" in its table");
    await q.close();
  }

  // ---- 5. seniors: the SCSS interest gives the same tax on the senior citizen calculator
  {
    const p = await open("scss-calculator/");
    const cases = [];
    for (const regime of ["old", "new"]) for (const pen of [300000, 900000]) {
      const n = await p.evaluate(`__R("scss-calculator", { amt: 1500000, age: 65, regime: "${regime}", salary: ${pen}, oint: 0, c80: 0 }).n`);
      cases.push({ regime, pen, year: n.year, withI: n.withI });
    }
    await p.close();
    const q = await open("senior-citizen-tax-calculator/");
    for (const c of cases) {
      const n = await q.evaluate(`__R("senior-citizen-tax-calculator", { age: 65, pen: ${c.pen}, bint: 0, scss: ${c.year}, ann: 0, rent: 0, ded: 0, res: "res" }).n`);
      const got = c.regime === "old" ? n.od : n.nw;
      check("SCSS tax|senior-citizen-tax-calculator/|" + c.regime + " " + inr(c.pen), typeof got === "number" && got === c.withI,
        "pension " + inr(c.pen) + " + SCSS " + inr(c.year) + ", age 65, " + c.regime + " regime: scss-calculator " + inr(c.withI) + ", senior-citizen-tax-calculator " + inr(got));
    }
    await q.close();
  }

  await ctx.close(); await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const x of results) {
    const fx = FIXME[x.key];
    if (fx) {
      seen.add(x.key);
      if (!x.ok) { skipped++; console.log("SKIP " + x.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + x.detail); }
      else console.log("FIXED? " + x.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/schemes_crosscheck.js.");
    } else if (!x.ok) { fails++; console.log("FAIL " + x.key.replace(/\|/g, " / ") + ": " + x.detail); }
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) {
    console.log("\nConfigured: " + JSON.stringify(CFG.rates) + ", EPF " + CFG.epf.rate + "%, RFRB " + CFG.rfrb.rate + "%, quarter " + CFG.q.label);
    console.log("  " + table.join("\n  "));
  }
  console.log(`schemes cross-check: ${RATE_PAGES.length} rate pages, ${results.length} checks, ${fails} failed, ${skipped} known-disagreement checks skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();

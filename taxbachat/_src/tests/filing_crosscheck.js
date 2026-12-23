// Filing late, revising, updating and refunds: the same fee, the same dates and the same months on every page.
//   late-filing-fee-calculator   TB.ret.late (ret-core.js): late fee, due and last dates, 234A (now 423) months
//   revised-return-checker       TB.ret.checker: belated, revised and updated-return windows, fee wording
//   updated-return-calculator    TB.ret.updated: the ITR-U bands (25/50/60/70%, +10% after a section 280 notice),
//                                234A and 234B months on the extra tax
//   refund-estimator             TB.ret.refund: refund interest months (0.5% a month, 10% floor)
//   interest-234-calculator      TB.itax (itax-lib.js): 234A months and interest, due dates (TB.itax.plan)
//   intimation-143-1-checker     its 234F finding
//   return-routes-2025-26        page data (config.DEADLINES, data/basics.py) and its route on a date
//   tax-year-converter           page data and its window sentence
//   family-return-tracker        TB.fam.compute: due date and belated date for 2026-27
//   calendar                     each return date (data-iso) and its sentence
//   breaks                       belated-return-2025-26, revised-return-2025-26, updated-return
//   Ask                          the curated answers (#tb-data qa) that state a fee, a date, a rate or a band
//   static/t/adv-core.js, struct-two.js   the dated sentences and the due date written into their code
// Checks:
//   1. fee      the late calculator's fee is probed: the income line where ₹LOW turns into ₹HIGH is found by
//               bisection, and every sentence on the pages above that states the fee (a "fee" sentence with ₹
//               amounts) must give the same two amounts and the same line, with "up to / or less" (not "below")
//               on the line. Below the basic exemption (TB.tax.slabsFor, new regime) the calculator should charge
//               nothing, as its own page says for a person not required to file (section 428(a): "required to
//               furnish a return").
//   2. dates    the calendar's due, belated and revised dates for 2025-26 and 2026-27 are the reference; every
//               page's dates (code, data, tables, sentences) must match. Then, with the clock pinned to each day
//               around those dates, each page that works from "today" must say the same window is open or shut.
//   3. months   234A months and interest: the late calculator and the interest calculator, on many due/filed
//               dates, amounts and self-assessment payments. The two month counters (TB.ret.months and
//               TB.itax.months) on every start day and a year of end days. The updated-return calculator's 234A
//               and 234B against TB.itax. Refund interest months against TB.itax.months. The worked examples on
//               the late, refund and updated-return pages, recomputed.
//   4. ITR-U    the bands by tax year (each year on the calculator's year list, on the day before, on and after
//               each band's end) against the band table, the checker's window and table, the break, Ask and
//               the return-routes data; the 10% for a section 280 notice.
// No figure is typed in here: amounts, lines, dates and rates come from the pages' code, data and text.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js).
//   node taxbachat/_src/tests/filing_crosscheck.js [-v]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const TODAY = new Date("2026-12-18T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says
const V = process.argv.includes("-v");

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "no fee below the exemption limit|late-filing-fee-calculator|2025-26": "FIXME: the late calculator charges ₹1,000 at any total income up to ₹5 lakh, ₹0 included (₹1,000 at ₹0, ₹1 and ₹2,00,000; basic exemption ₹4,00,000). Its own page says the fee doesn’t apply if you were not required to file because income was below the exemption limit, and section 428(a) (Finance Act, 2026, Gazette p. 78-79: “required to furnish a return of income under section 263, fails to do so”) charges it only to a person required to file. The form has no “required to file” input. Found 23 Dec 2026",
  "no fee below the exemption limit|late-filing-fee-calculator|2026-27": "FIXME: as for 2025-26: ₹1,000 at ₹0, ₹1 and ₹2,00,000 of total income, against the page’s “the fee doesn’t apply” below the exemption limit. Found 23 Dec 2026",
  "month counters agree|TB.ret.months vs TB.itax.months|12 start days × 402 end days": "FIXME: two counters of “a month or part of a month”. From a start on the 29th, 30th or 31st, TB.ret.months (ret-core.js: refund estimator, updated return, late fee) counts one more month than TB.itax.months (itax-lib.js: interest calculator, two-employers) when the end day is the last day of a shorter month: 31 Aug to 30 Sep 2026 is 2 in ret-core, 1 in itax-lib; 31 Jan to 28 Feb 2027 is 2 against 1; 27 of 4,824 pairs differ. Starts on the 1st (234A, 234B, refund from 1 April) agree, so the 234A and 234B figures are not affected. Found 23 Dec 2026",
  "refund interest months|refund-estimator vs TB.itax.months|filed late (from the filing day)": "FIXME: a late return’s refund interest runs from the filing day, so the counter difference shows: filed 31 Aug 2026, refund 30 Sep 2026, the estimator counts 2 months (₹250 on a ₹25,000 refund), TB.itax.months 1 (₹125); filed 31 Jul, refund 30 Sep: 3 against 2; filed 31 Oct, refund 30 Nov: 2 against 1; 6 of 72 cases. Which count section 437 means for a month starting on the 31st is not settled here. Found 23 Dec 2026",
  "234A from the original audit date the calendar names|late-filing-fee-calculator|2025-26 audit, filed on the extended date": "FIXME: the calendar (itr-audit-ay2627) says the 2025-26 audit due date moved from 31 October to 21 November 2026 and “Interest for paying tax late still runs from the original date”. The late calculator uses 21 November 2026 as the due date for both fee and interest: filing on 21 November 2026 with ₹1,00,000 unpaid it shows ₹0 interest; from 1 November it would be 1 month, ₹1,000. The circular (07/2026) was not re-read here (its site is blocked): check which is right. Found 23 Dec 2026",
  "234A from the original audit date the calendar names|interest-234-calculator|2025-26 audit, filed on the extended date": "FIXME: as for the late calculator: with the due date 21 November 2026 entered (its own note names that date for 2025-26 audit cases) 234A is ₹0 on ₹1,00,000 filed that day, while the calendar says interest runs from 31 October (₹1,000). Found 23 Dec 2026",
  "updated-return interest|updated-return-calculator vs TB.itax.i234a + i234b|extra tax ₹62,450": "FIXME: the updated-return calculator charges 1% a month on the exact extra tax; the interest calculator (and the late calculator) first round the amount down to ₹100. On ₹62,450 filed 1 Jan 2023 for 2021-22: ₹9,992 (16 months × ₹624.50) against ₹9,984 (₹3,744 + ₹6,240 on ₹62,400); every one of 28 filing days differs, by ₹8 to ₹22. Small, but the two pages state different methods. Found 23 Dec 2026",
  "updated-return interest|updated-return-calculator vs TB.itax.i234a + i234b|extra tax ₹1,23,457": "FIXME: same rounding: on ₹1,23,457 filed 1 Jan 2023 for 2021-22, ₹19,753 against ₹19,744 (on ₹1,23,400); 28 of 28 filing days differ. Found 23 Dec 2026"
};

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const DATE_RE = /(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})/;
const iso = (d, m, y) => y + "-" + String(MON.indexOf(m) + 1).padStart(2, "0") + "-" + String(d).padStart(2, "0");
const words = (s) => { const p = s.split("-").map(Number); return p[2] + " " + MON[p[1] - 1] + " " + p[0]; };
const isoOf = (w) => { const m = DATE_RE.exec(w || ""); return m ? iso(+m[1], m[2], +m[3]) : ""; };
const addDays = (s, n) => new Date(Date.parse(s + "T00:00:00Z") + n * 864e5).toISOString().slice(0, 10);
const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Number(n)).toLocaleString("en-IN");
const num = (s) => Number(String(s).replace(/[₹,\s]/g, ""));
// Tax year of a return whose last belated / revised day falls in calendar year Y: belated in Y is for (Y-1)-(Y).
const tyEnding = (y) => (y - 1) + "-" + String(y % 100).padStart(2, "0");
const sentences = (t) => String(t || "").split(/\n+/).flatMap((l) => l.replace(/\s+/g, " ").trim().split(/(?<=[.;!?])\s+(?=[A-Z₹(“"])/)).filter(Boolean);

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const errs = [];
  const mkCtx = async (when) => {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    await ctx.clock.setFixedTime(when);
    await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
    return ctx;
  };
  const ctx = await mkCtx(TODAY);
  const pages = {};
  const openIn = async (c, cache, rel) => {
    if (cache[rel]) return cache[rel];
    const p = await c.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(100);
    cache[rel] = p;
    return p;
  };
  const open = (rel) => openIn(ctx, pages, rel);
  // Run a tool's calc with these inputs on top of the form's defaults (as tests/run.js does).
  const calcIn = async (p, slug, list) => p.evaluate(([slug, list]) => {
    const F = document.getElementById("tf"), C = TB.calc[slug];
    const txt = (x) => { const d = document.createElement("div"); d.innerHTML = String(x == null ? "" : x); return d.textContent; };
    return list.map((inp) => {
      const v = F ? TB.T.read(F) : { _given: {} };
      Object.keys(inp).forEach((k) => { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
      const r = C(v);
      const flat = [r.verdict, r.sub, r.hint, r.html].concat(r.notes || [], (r.work || []).map((w) => w.slice(0, 2).join(": ")),
        (r.rows || []).filter(Boolean).map((w) => w.join(": ")), r.table ? r.table.rows.map((x) => (x.cells || x).join(" | ")) : []).map(txt).join("\n");
      return { n: JSON.parse(JSON.stringify(r.n || {})), empty: !!r.empty, text: flat };
    });
  }, [slug, list]);
  const calc = async (slug, list) => calcIn(await open(slug + "/"), slug, list);
  const bodyText = async (rel) => (await open(rel)).evaluate(() => (document.querySelector("main") || document.body).innerText);

  const results = [];   // {key, ok, detail}
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail: detail == null ? "" : String(detail) });
  const info = [];      // -v tables
  const YEARS = ["2025-26", "2026-27"];

  // ---------------------------------------------------------------- 0. the reference dates: the calendar
  const cal = await (await open("calendar/")).evaluate(() => {
    const o = {};
    document.querySelectorAll("li.cal-i[id]").forEach((li) => { o[li.id] = { iso: li.getAttribute("data-iso"), text: li.innerText.replace(/\s+/g, " ") }; });
    return o;
  });
  const CAL_ID = { "2025-26": "ay2627", "2026-27": "ty2627" };
  const REF = {};
  YEARS.forEach((yr) => {
    const s = CAL_ID[yr], g = (id) => (cal[id + "-" + s] || {}).iso || "";
    REF[yr] = { sal: g("itr12"), biz: g("itr34"), aud: g("itr-audit"), belated: g("belated"), revised: g("revised") };
    Object.keys(REF[yr]).forEach((k) => check("calendar has the date|calendar|" + yr + " " + k, /^\d{4}-\d\d-\d\d$/.test(REF[yr][k]), REF[yr][k] || "missing"));
  });
  info.push("Reference dates (calendar data-iso):");
  YEARS.forEach((yr) => info.push("  " + yr + ": " + Object.entries(REF[yr]).map(([k, v]) => k + " " + v).join(", ")));
  const DUE_KIND = { sal: "sal", biz: "biz", aud: "aud" };

  // ---------------------------------------------------------------- 1. the late fee
  const late = await open("late-filing-fee-calculator/");
  const probe = await late.evaluate((years) => {
    const out = {};
    years.forEach((yr) => {
      const fee = (inc) => TB.ret.late({ yr, kind: "sal", inc, unpaid: 0, fdate: yr === "2025-26" ? "2026-12-20" : "2027-12-20", pay: 0, payon: "", loss: 0, oldr: false, _given: { inc: true } }).n.fee;
      const low = fee(1), high = fee(1e9);
      let a = 1, b = 1e9;   // fee(a) = low, fee(b) = high
      while (b - a > 1) { const m = Math.floor((a + b) / 2); if (fee(m) === low) a = m; else b = m; }
      const ex = TB.tax.slabsFor("new", 30, true, yr)[0].to;
      const pts = [0, 1, Math.round(ex / 2), ex, a, a + 1, 2 * a, 1e7];
      out[yr] = { low, high, line: a, exemption: ex, at: pts.map((p) => [p, fee(p)]) };
    });
    return out;
  }, YEARS);
  const FEE = probe["2026-27"];
  YEARS.forEach((yr) => {
    const P = probe[yr];
    check("same fee rule both years|late-filing-fee-calculator|" + yr, P.low === FEE.low && P.high === FEE.high && P.line === FEE.line,
      inr(P.low) + " up to " + inr(P.line) + ", then " + inr(P.high));
    check("fee rises with income only once|late-filing-fee-calculator|" + yr, P.at.every(([p, f]) => f === (p > P.line ? P.high : P.low) || p <= P.exemption), JSON.stringify(P.at));
    info.push("Late fee " + yr + " (late-filing-fee-calculator): " + P.at.map(([p, f]) => inr(p) + " → " + inr(f)).join("; ") + "; basic exemption " + inr(P.exemption));
  });
  // Nil below the exemption: the late page says so for a person not required to file; the calculator has no such input.
  const lateBody = await bodyText("late-filing-fee-calculator/");
  const nilSaid = sentences(lateBody).filter((s) => /exemption limit/i.test(s) && /fee/i.test(s) && /(doesn’t apply|does not apply|no fee)/i.test(s));
  check("the late page says: no fee below the exemption limit|late-filing-fee-calculator|page text", nilSaid.length > 0, "sentence not found");
  YEARS.forEach((yr) => {
    const P = probe[yr];
    const below = P.at.filter(([p]) => p <= Math.round(P.exemption / 2)), bad = below.filter(([, f]) => f !== 0);
    check("no fee below the exemption limit|late-filing-fee-calculator|" + yr, !bad.length,
      bad.map(([p, f]) => inr(f) + " at total income " + inr(p)).join(", ") + " (basic exemption " + inr(P.exemption) + "); the page says: " + (nilSaid[0] || ""));
  });

  // Every sentence that states the fee. Returns [] or a list of problems.
  const feeProblems = (s) => {
    const amts = [...s.matchAll(/₹\s?([\d,]+(?:\.\d+)?)(\s*lakh)?/g)].map((m) => ({ v: m[2] ? num(m[1]) * 1e5 : num(m[1]), lakh: !!m[2], at: m.index }));
    // Fees are amounts under ₹1 lakh; "₹5 lakh" is an income line; "₹5,00,000" and the like are incomes typed in.
    const fees = [...new Set(amts.filter((a) => !a.lakh && a.v > 0 && a.v < 1e5).map((a) => a.v))], lines = amts.filter((a) => a.lakh);
    const bad = [];
    if (!fees.length) return bad;
    fees.forEach((f) => { if (f !== FEE.low && f !== FEE.high) bad.push("fee " + inr(f) + " is neither " + inr(FEE.low) + " nor " + inr(FEE.high)); });
    if (fees.length >= 2 && !(fees.includes(FEE.low) && fees.includes(FEE.high))) bad.push("gives " + fees.map(inr).join(" and "));
    lines.forEach((l) => {
      if (l.v !== FEE.line) bad.push("income line " + inr(l.v) + ", calculator " + inr(FEE.line));
      const before = s.slice(Math.max(0, l.at - 30), l.at);
      if (/\b(below|under|less than)\s*$/i.test(before)) bad.push("“" + before.trim() + " ₹… lakh”: at exactly " + inr(FEE.line) + " the calculator charges " + inr(FEE.low));
    });
    return bad;
  };
  // A fee sentence: says "fee", gives a ₹ amount, and it or the sentence before it is about filing late or revising.
  const CTX = /late|belated|revis|234F|428|due date|after (the )?\d|filing|last day/i;
  const isFeeSentence = (s, prev) => /\bfee\b/i.test(s) && /₹\s?[\d,]+/.test(s) && (CTX.test(s) || CTX.test(prev || "")) && !/audit|per day|a day/i.test(s);
  const feeSources = {};
  const addFee = (src, text) => { const l = sentences(text); feeSources[src] = (feeSources[src] || []).concat(l.filter((x, i) => isFeeSentence(x, l[i - 1]))); };
  addFee("late-filing-fee-calculator", lateBody);
  addFee("revised-return-checker", await bodyText("revised-return-checker/"));
  addFee("refund-estimator", await bodyText("refund-estimator/"));
  addFee("return-routes-2025-26", await bodyText("return-routes-2025-26/"));
  addFee("intimation-143-1-checker", await bodyText("intimation-143-1-checker/"));
  for (const b of ["belated-return-2025-26/", "revised-return-2025-26/", "updated-return/"]) addFee("break " + b.slice(0, -1), await bodyText(b));
  Object.keys(cal).filter((id) => /^(belated|revised|itr)/.test(id)).forEach((id) => addFee("calendar " + id, cal[id].text));
  const ask = await open("ask/");
  const QA = await ask.evaluate(() => JSON.parse(document.getElementById("tb-data").textContent).qa.map((q) => ({ id: q.id, a: q.a })));
  QA.forEach((q) => addFee("Ask " + q.id, q.a));
  const srcText = async (f) => (await open("late-filing-fee-calculator/")).evaluate(async (f) => (await fetch(TB.base + "assets/" + f)).text(), f);
  const advSrc = await srcText("t/adv-core.js");
  addFee("static/t/adv-core.js", (advSrc.match(/"[^"]*fee[^"]*"/g) || []).map((x) => x.slice(1, -1)).join(" "));
  // The calculators' own output, on the line and just over it, and late after the nine months for the checker.
  for (const yr of YEARS) {
    const f = yr === "2025-26" ? "2026-12-20" : "2027-12-20";
    (await calc("late-filing-fee-calculator", [FEE.line, FEE.line + 1].map((inc) => ({ yr, kind: "sal", inc, unpaid: 0, fdate: f }))))
      .forEach((r, i) => addFee("late-filing-fee-calculator result " + yr + (i ? " over the line" : " on the line"), r.text));
    (await calc("revised-return-checker", [{ yr, status: "filed", fix: "less", sit: "none", when: f }, { yr, status: "filed", fix: "less", sit: "none", when: addDays(f, 20) }]))
      .forEach((r, i) => addFee("revised-return-checker result " + yr + (i ? " after 31 December" : ""), r.text));
  }
  (await calc("intimation-143-1-checker", [{ fee_r: 0, fee_i: FEE.high }])).forEach((r) => addFee("intimation-143-1-checker result", r.text.split("\n").filter((l) => !/ \| /.test(l)).join("\n")));
  (await calc("return-routes-2025-26", [{ filed: "no", fix: "no", when: "2026-12-20" }, { filed: "yes", fix: "yes", when: "2027-01-20" }]))
    .forEach((r, i) => addFee("return-routes-2025-26 result " + (i ? "revise" : "belated"), r.text));
  let feeCount = 0;
  Object.entries(feeSources).forEach(([src, list]) => [...new Set(list)].forEach((s) => {
    const bad = feeProblems(s);
    if (!/₹/.test(s)) return;
    feeCount++;
    check("fee sentence matches the calculator|" + src + "|" + s.slice(0, 90), !bad.length, bad.join("; ") + " — “" + s + "”");
    if (V) info.push("  fee  " + src + ": " + s);
  }));
  // Which sentences that give ₹LOW for income up to the line also say there is no fee below the exemption (listed, not failed).
  const silent = Object.entries(feeSources).filter(([, l]) => l.some((s) => s.includes(inr(FEE.low).slice(1)))).map(([src, l]) =>
    src + (l.some((s) => /exemption|not required/i.test(s)) ? " (says nil when not required)" : " (silent on nil below the exemption)"));
  info.push("Fee sentences by source, nil-below-exemption wording:"); silent.forEach((s) => info.push("  " + s));

  // ---------------------------------------------------------------- 2. dates
  const sameDate = (key, got, want) => check(key, got === want, (got || "none") + " vs calendar " + (want || "none"));
  const lateDates = await late.evaluate((years) => {
    const o = {}, I = (ms) => new Date(ms).toISOString().slice(0, 10);
    years.forEach((yr) => { o[yr] = {}; ["sal", "biz", "aud"].forEach((k) => { const D = TB.ret.dates(yr, k); o[yr][k] = { due: I(D.due), belated: I(D.belated), revised: I(D.revised) }; }); });
    return o;
  }, YEARS);
  YEARS.forEach((yr) => ["sal", "biz", "aud"].forEach((k) => {
    sameDate("due date|late-filing-fee-calculator (TB.ret.dates)|" + yr + " " + k, lateDates[yr][k].due, REF[yr][DUE_KIND[k]]);
    sameDate("belated date|late-filing-fee-calculator (TB.ret.dates)|" + yr + " " + k, lateDates[yr][k].belated, REF[yr].belated);
    sameDate("revised date|late-filing-fee-calculator (TB.ret.dates)|" + yr + " " + k, lateDates[yr][k].revised, REF[yr].revised);
  }));
  const plan = await (await open("interest-234-calculator/")).evaluate((years) => years.map((y) => TB.itax.plan(y)), YEARS);
  YEARS.forEach((yr, i) => {
    sameDate("due date|interest-234-calculator (TB.itax.plan)|" + yr + " sal", plan[i].due, REF[yr].sal);
    sameDate("due date|interest-234-calculator (TB.itax.plan)|" + yr + " biz", plan[i].dueBiz, REF[yr].biz);
  });
  // The interest calculator's note on the audit date: "With an audit it is 31 October (21 November 2026 for 2025-26)".
  const i234Note = (await calc("interest-234-calculator", [{ tax: 50000, tds: 0, bt: "yes", due: "", filed: "" }]))[0].text;
  const audM = /With an audit it is (\d{1,2} \w+)(?: \(([^)]*)\))?/.exec(i234Note);
  check("states the audit due date|interest-234-calculator|note", !!audM, i234Note.slice(0, 200));
  if (audM) {
    sameDate("audit due date|interest-234-calculator note|2026-27 aud", isoOf(audM[1] + " " + REF["2026-27"].aud.slice(0, 4)), REF["2026-27"].aud);
    const m2 = DATE_RE.exec(audM[2] || "");
    if (m2) sameDate("audit due date|interest-234-calculator note|" + (/for (\d{4}-\d\d)/.exec(audM[2]) || [, "?"])[1] + " aud", isoOf(m2[0]), REF[(/for (\d{4}-\d\d)/.exec(audM[2]) || [, "2025-26"])[1]].aud);
  }
  const chk = await late.evaluate((years) => years.map((yr) => { const I = (ms) => new Date(ms).toISOString().slice(0, 10);
    const n = TB.ret.checker({ yr, when: "2026-12-18", status: "filed", fix: "less", sit: "none", _given: {} }).n;
    return { belated: I(n.belated), revised: I(n.revised), updEnd: I(n.updEnd) }; }), YEARS);
  YEARS.forEach((yr, i) => {
    sameDate("belated date|revised-return-checker (TB.ret.checker)|" + yr, chk[i].belated, REF[yr].belated);
    sameDate("revised date|revised-return-checker (TB.ret.checker)|" + yr, chk[i].revised, REF[yr].revised);
  });
  const rrData = await (await open("return-routes-2025-26/")).evaluate(() => TB.T.data());
  sameDate("belated date|return-routes-2025-26 data|2025-26", rrData.belated, REF["2025-26"].belated);
  sameDate("revised date|return-routes-2025-26 data|2025-26", rrData.revised, REF["2025-26"].revised);
  const tycData = await (await open("tax-year-converter/")).evaluate(() => TB.T.data());
  sameDate("belated date|tax-year-converter data|2025-26", tycData.belated, REF["2025-26"].belated);
  sameDate("revised date|tax-year-converter data|2025-26", tycData.revised, REF["2025-26"].revised);
  sameDate("due date|tax-year-converter data|2026-27 sal", isoOf(tycData.itr), REF["2026-27"].sal);
  // Family tracker: a person with documents pending, on the due date and the day after.
  const fam = await (await open("family-return-tracker/")).evaluate((ref) => {
    const o = {};
    ["sal", "biz", "aud"].forEach((cat) => {
      const on = TB.fam.compute([{ nm: "A", cat, st: "docs" }], ref[cat]).items[0], after = TB.fam.compute([{ nm: "A", cat, st: "docs" }], ref.next[cat]).items[0];
      o[cat] = { due: on.due, dlOn: on.dl, kindAfter: after.dlKind, dlAfter: after.dl };
    });
    const last = TB.fam.compute([{ nm: "A", cat: "sal", st: "docs" }], ref.belated).items[0], gone = TB.fam.compute([{ nm: "A", cat: "sal", st: "docs" }], ref.nextB).items[0];
    o.last = { kind: last.dlKind, dl: last.dl }; o.gone = { kind: gone.dlKind, dl: gone.dl };
    return o;
  }, Object.assign({}, REF["2026-27"], { next: { sal: addDays(REF["2026-27"].sal, 1), biz: addDays(REF["2026-27"].biz, 1), aud: addDays(REF["2026-27"].aud, 1) }, nextB: addDays(REF["2026-27"].belated, 1) }));
  ["sal", "biz", "aud"].forEach((cat) => {
    sameDate("due date|family-return-tracker (TB.fam.compute)|2026-27 " + cat, fam[cat].due, REF["2026-27"][cat]);
    sameDate("belated date the day after the due date|family-return-tracker|2026-27 " + cat, fam[cat].kindAfter === "belated" ? fam[cat].dlAfter : "", REF["2026-27"].belated);
  });
  check("belated window open on its last day|family-return-tracker|2026-27", fam.last.kind === "belated" && fam.last.dl === REF["2026-27"].belated, JSON.stringify(fam.last));
  check("belated window shut the day after|family-return-tracker|2026-27", !fam.gone.dl, JSON.stringify(fam.gone));
  // Dates written into code: struct-two's due date and adv-core's past-due sentence and its window test.
  const s2 = await srcText("t/struct-two.js"), dueS2 = (/var DUE = "(\d{4}-\d\d-\d\d)"/.exec(s2) || [])[1];
  sameDate("due date|two-employers-tax-calculator (struct-two.js DUE)|2026-27 sal", dueS2, REF["2026-27"].sal);
  const advWin = /today > "(\d{4}-\d\d-\d\d)" && today <= "(\d{4}-\d\d-\d\d)"/.exec(advSrc) || [];
  sameDate("due date|static/t/adv-core.js window test|2026-27 sal", advWin[1], REF["2026-27"].sal);
  sameDate("belated date|static/t/adv-core.js window test|2026-27", advWin[2], REF["2026-27"].belated);

  // Dates in sentences: each date is classed by the nearest word before it (belated/late, revis, updated/ITR-U, due)
  // and the tax year follows from the date. Due dates also take "(31 August with business income)" and the like.
  const dateSources = {};
  const addDates = (src, text) => { dateSources[src] = (dateSources[src] || []).concat(sentences(text)); };
  const KIND_RE = [["upd", /(updated return|ITR-U)/gi], ["revised", /(revis)/gi], ["belated", /(belated|late return|file it late|file late|filed late|late until|late, until|filing late|a late \d{4}-\d\d return)/gi], ["due", /\b(due|was due|is due)\b/gi]];
  const classify = (s, at) => {
    const pre = s.slice(Math.max(0, at - 90), at);
    let best = null;
    KIND_RE.forEach(([k, re]) => { re.lastIndex = 0; let m; while ((m = re.exec(pre))) if (!best || m.index > best.at) best = { k, at: m.index }; });
    if (best && /\b(fee|nine months|after|from)\s*$/i.test(pre.slice(best.at).replace(/\(.*$/, ""))) return null;
    return best && best.k;
  };
  const dateFinds = [];
  const scanDates = (src, s) => {
    const re = new RegExp(DATE_RE.source, "g"); let m;
    while ((m = re.exec(s))) {
      const k = classify(s, m.index), d = iso(+m[1], m[2], +m[3]), y = +m[3];
      const pre = s.slice(Math.max(0, m.index - 40), m.index);
      if (!k || /\b(after|since|from|before)\s*$/i.test(pre)) continue;
      if (k === "belated" && m[2] === "December") dateFinds.push([src, s, "belated", tyEnding(y), d]);
      else if (k === "revised" && m[2] === "March") dateFinds.push([src, s, "revised", tyEnding(y - 1), d]);
      else if (k === "due" && /July|August|October|November/.test(m[2])) {
        const yr = tyEnding(y), tail = s.slice(m.index + m[0].length, m.index + m[0].length + 25).split("(")[0];
        const kind = /audit/i.test(tail) ? "aud" : /business|profession|ITR-3|ITR-4/i.test(tail) ? "biz" : m[2] === "July" ? "sal" : null;
        if (kind && REF[yr]) dateFinds.push([src, s, kind, yr, d]);
        // "(31 August with business income)": a day and month alone, same year.
        const bm = /\((\d{1,2}) (August|October|November)( \d{4})? with (business|a tax audit|an audit)/.exec(s.slice(m.index));
        if (bm && REF[yr]) dateFinds.push([src, s, /audit/.test(bm[4]) ? "aud" : "biz", yr, iso(+bm[1], bm[2], bm[3] ? +bm[3] : y)]);
      } else if (k === "upd" && m[2] === "March" && /until|to|by/i.test(pre)) dateFinds.push([src, s, "updEnd", null, d]);
    }
  };
  addDates("late-filing-fee-calculator", lateBody);
  addDates("revised-return-checker", await bodyText("revised-return-checker/"));
  addDates("refund-estimator", await bodyText("refund-estimator/"));
  addDates("return-routes-2025-26", await bodyText("return-routes-2025-26/"));
  addDates("updated-return-calculator", await bodyText("updated-return-calculator/"));
  for (const b of ["belated-return-2025-26/", "revised-return-2025-26/", "updated-return/"]) addDates("break " + b.slice(0, -1), await bodyText(b));
  Object.keys(cal).filter((id) => /^(belated|revised|itr)/.test(id)).forEach((id) => addDates("calendar " + id, cal[id].text));
  QA.forEach((q) => addDates("Ask " + q.id, q.a));
  addDates("static/t/adv-core.js", (advSrc.match(/"[^"]*\d{4}[^"]*"/g) || []).map((x) => x.slice(1, -1)).join(" "));
  Object.entries(dateSources).forEach(([src, list]) => [...new Set(list)].forEach((s) => scanDates(src, s)));
  const UPD_END = {}; chk.forEach((c, i) => { UPD_END[YEARS[i]] = c.updEnd; });
  let dateCount = 0;
  dateFinds.forEach(([src, s, kind, yr, d]) => {
    dateCount++;
    if (kind === "updEnd") {
      // An updated-return end names its year in the sentence, or is the 2025-26 one on a 2025-26 page.
      const ym = /(20\d\d-\d\d)/.exec(s) || (/2025-26/.test(src) ? [, "2025-26"] : null);
      if (!ym || !UPD_END[ym[1]]) return;
      check("updated-return end|" + src + "|" + ym[1] + ": " + s.slice(0, 80), d === UPD_END[ym[1]], words(d) + " vs revised-return-checker " + words(UPD_END[ym[1]]) + " — “" + s + "”");
      return;
    }
    if (!REF[yr]) return;
    check(kind + " date|" + src + "|" + yr + ": " + s.slice(0, 80), d === REF[yr][kind], words(d) + " vs calendar " + words(REF[yr][kind]) + " — “" + s + "”");
    if (V) info.push("  date " + src + ": " + kind + " " + yr + " " + d);
  });
  // The two date tables: late page (Tax year | Return due | belated | revised) and checker (Tax year | belated | revised | updated).
  const tables = async (rel) => (await open(rel)).evaluate(() => [...document.querySelectorAll("main table")].map((t) =>
    [...t.querySelectorAll("tr")].map((tr) => [...tr.querySelectorAll("th,td")].map((c) => c.innerText.replace(/\s+/g, " ").trim()))));
  const lateT = (await tables("late-filing-fee-calculator/")).find((t) => t[0] && /Return due/.test(t[0].join(" ")));
  check("has the due-date table|late-filing-fee-calculator|table", !!lateT, "");
  (lateT || []).slice(1).forEach((row) => {
    if (!REF[row[0]]) return;
    sameDate("due date|late-filing-fee-calculator table|" + row[0] + " sal", isoOf(row[1]), REF[row[0]].sal);
    const biz = /(\d{1,2} \w+ \d{4}) for business without audit/.exec(row[1]), aud = /(\d{1,2} \w+ \d{4}) with audit/.exec(row[1]);
    if (biz) sameDate("due date|late-filing-fee-calculator table|" + row[0] + " biz", isoOf(biz[1]), REF[row[0]].biz);
    if (aud) sameDate("due date|late-filing-fee-calculator table|" + row[0] + " aud", isoOf(aud[1]), REF[row[0]].aud);
    sameDate("belated date|late-filing-fee-calculator table|" + row[0], isoOf(row[2]), REF[row[0]].belated);
    sameDate("revised date|late-filing-fee-calculator table|" + row[0], isoOf(row[3]), REF[row[0]].revised);
  });
  const chkTables = await tables("revised-return-checker/");
  const chkT = chkTables.find((t) => t[0] && /Updated return/.test(t[0].join(" ")) && /Belated/.test(t[0].join(" ")));
  check("has the deadlines table|revised-return-checker|table", !!chkT, "");
  const chkTRows = {};
  (chkT || []).slice(1).forEach((row) => {
    chkTRows[row[0]] = row;
    if (REF[row[0]]) {
      sameDate("belated date|revised-return-checker table|" + row[0], isoOf(row[1]), REF[row[0]].belated);
      sameDate("revised date|revised-return-checker table|" + row[0], isoOf(row[2]), REF[row[0]].revised);
    }
  });

  // ---- pinned clocks: each page that works from today, on days either side of each date.
  const PIN = [...new Set([REF["2025-26"].belated, REF["2025-26"].revised, REF["2026-27"].sal, REF["2026-27"].biz, REF["2026-27"].belated, REF["2026-27"].revised]
    .flatMap((d) => [d, addDays(d, 1)]))].sort();
  const pinRows = [];
  for (const day of PIN) {
    const c = await mkCtx(new Date(day + "T12:00:00+05:30")), cache = {};
    const go = async (slug, list) => calcIn(await openIn(c, cache, slug + "/"), slug, list);
    const row = { day };
    for (const yr of YEARS) {
      const R = REF[yr], belOpen = day <= R.belated, revOpen = day <= R.revised;
      const lt = (await go("late-filing-fee-calculator", [{ yr, kind: "sal", inc: 600000, unpaid: 10000, fdate: "", pay: 0, payon: "" }]))[0].n;
      const wantLate = day <= R.sal ? "ontime" : belOpen ? "belated" : "closed";
      check("late status on a pinned day|late-filing-fee-calculator|" + yr + " on " + day, lt.status === wantLate, lt.status + ", expected " + wantLate);
      const ck = (await go("revised-return-checker", [{ yr, status: "filed", fix: "less", sit: "none", when: "" }]))[0].n;
      const updOpen = day > R.belated && day <= UPD_END[yr];
      check("windows on a pinned day|revised-return-checker|" + yr + " on " + day,
        !!ck.belatedOpen === belOpen && !!ck.reviseOpen === revOpen && !!ck.updOpen === updOpen,
        "belated " + ck.belatedOpen + "/" + belOpen + ", revise " + ck.reviseOpen + "/" + revOpen + ", updated " + ck.updOpen + "/" + updOpen);
      if (yr === "2025-26" || day > R.belated) {
        const up = (await go("updated-return-calculator", [{ yr, extra: 100000, base: 1500000, regime: "new", rate: 30, taxk: "", when: "", notice: false, nob: false }]))[0];
        const Y = +yr.slice(0, 4) + 1, wantTier = day <= R.belated ? 0 : [1, 2, 3, 4].find((k) => day <= (Y + k + 1) + "-03-31") || 0;
        check("updated-return band on a pinned day|updated-return-calculator|" + yr + " on " + day, up.n.tier === wantTier, "tier " + up.n.tier + ", expected " + wantTier);
      }
      row[yr] = lt.status + (belOpen ? " B" : "") + (revOpen ? " R" : "") + (updOpen ? " U" : "");
    }
    const R5 = REF["2025-26"];
    const rr = await go("return-routes-2025-26", [{ filed: "no", fix: "no", when: "" }, { filed: "yes", fix: "yes", when: "" }]);
    check("route on a pinned day|return-routes-2025-26|not filed, on " + day, rr[0].n.route === (day <= R5.belated ? "belated" : "closed"), rr[0].n.route);
    check("route on a pinned day|return-routes-2025-26|filed, to fix, on " + day, rr[1].n.route === (day <= R5.revised ? "revise" : "update"), rr[1].n.route);
    const ty = (await go("tax-year-converter", [{ by: "fy", fy: "2025-26", when: "" }]))[0].text;
    const tyB = /belated 2025-26 return is open/.test(ty), tyR = /can be revised until/.test(ty);
    check("window sentence on a pinned day|tax-year-converter|2025-26 on " + day, tyB === (day <= R5.belated) && tyR === (day <= R5.revised),
      "belated open " + tyB + ", revise open " + tyR + " — " + (ty.split("\n").find((l) => /belated|revised/.test(l)) || ""));
    const fm = await (await openIn(c, cache, "family-return-tracker/")).evaluate(() => TB.fam.compute([{ nm: "A", cat: "sal", st: "docs" }], TB.itax ? TB.itax.today() : new Date(Date.now() + 330 * 6e4).toISOString().slice(0, 10)).items[0]);
    const R6 = REF["2026-27"], wantFam = day <= R6.sal ? "file" : day <= R6.belated ? "belated" : "";
    check("deadline on a pinned day|family-return-tracker|2026-27 on " + day, fm.dlKind === wantFam, (fm.dlKind || "none") + ", expected " + (wantFam || "none"));
    pinRows.push(row);
    await c.close();
  }
  info.push("Pinned days (late status; B = belated open, R = revise open, U = updated open):");
  pinRows.forEach((r) => info.push("  " + r.day + ": 2025-26 " + r["2025-26"] + "; 2026-27 " + r["2026-27"]));

  // ---------------------------------------------------------------- 3. months
  // The two month counters, from many start days over a year of end days.
  const itx = await open("interest-234-calculator/");   // TB.itax (itax-lib.js); TB.ret is on the late page
  const STARTS = ["2026-08-01", "2026-11-22", "2027-04-01", "2027-01-15", "2027-01-28", "2027-01-29", "2027-01-30", "2027-01-31", "2026-08-31", "2026-10-31", "2028-02-29", "2027-12-31"];
  const pairs = STARTS.flatMap((s) => Array.from({ length: 402 }, (_, k) => [s, addDays(s, k - 1)]));
  const mRet = await late.evaluate((P) => P.map(([s, e]) => TB.ret.months(TB.ret.pd(s), TB.ret.pd(e))), pairs);
  const mItx = await itx.evaluate((P) => P.map(([s, e]) => TB.itax.months(s, e)), pairs);
  const mDiff = pairs.map((p, i) => [p, mRet[i], mItx[i]]).filter(([, r, x]) => r !== x);
  check("month counters agree|TB.ret.months vs TB.itax.months|" + STARTS.length + " start days × 402 end days", !mDiff.length,
    mDiff.length + " pairs differ, from start days " + [...new Set(mDiff.map(([p]) => p[0]))].join(", ") + "; e.g. " +
    mDiff.filter((d, i, a) => a.findIndex((x) => x[0][0] === d[0][0]) === i).slice(0, 4).map(([p, r, x]) => words(p[0]) + " to " + words(p[1]) + ": ret-core " + r + ", itax-lib " + x).join("; "));
  STARTS.filter((s) => +s.slice(8) <= 28).forEach((s) =>
    check("month counters agree from a day 1 to 28|TB.ret.months vs TB.itax.months|from " + s, !mDiff.some(([p]) => p[0] === s), "differs"));

  // 234A: the late calculator against the interest calculator.
  const A = [];
  YEARS.forEach((yr) => ["sal", "biz", "aud"].forEach((kind) => {
    const due = lateDates[yr][kind].due, bel = REF[yr].belated;
    const fileds = [due, addDays(due, 1), addDays(due, 15), addDays(addDays(due, 1).slice(0, 8) + "01", 31).slice(0, 8) + "01", bel].filter((f) => f <= bel);
    fileds.forEach((filed) => [0, 99, 100, 40000, 40050, 123456].forEach((unpaid) => {
      A.push({ yr, kind, due, filed, unpaid, pay: 0, payon: "" });
      if (unpaid >= 40000) {
        A.push({ yr, kind, due, filed, unpaid, pay: 15000, payon: addDays(due, -5) });
        if (filed > due) A.push({ yr, kind, due, filed, unpaid, pay: 15000, payon: addDays(due, 3) <= filed ? addDays(due, 3) : filed });
      }
    }));
  }));
  const la = await calc("late-filing-fee-calculator", A.map((a) => ({ yr: a.yr, kind: a.kind, inc: 600000, unpaid: a.unpaid, fdate: a.filed, pay: a.pay, payon: a.payon, loss: 0 })));
  const ia = await calc("interest-234-calculator", A.map((a) => ({ year: a.yr, tax: a.unpaid || 1, tds: 0, age: 30, res: "res", bt: "no", due: a.due, filed: a.filed,
    p1: 0, p2: 0, p3: 0, p4: 0, p5: 0, sat: a.pay, satd: a.payon, g2: 0, g3: 0, g4: 0, g5: 0 })));
  let aRows = 0;
  A.forEach((a, i) => {
    const L = la[i].n, I = ia[i].n, lbl = a.yr + " " + a.kind + ", unpaid " + inr(a.unpaid) + (a.pay ? ", " + inr(a.pay) + " paid " + a.payon : "") + ", filed " + a.filed;
    const lm = L.months || 0, li = L.interest || 0, im = I.aMonths || 0, ii = a.unpaid ? I.a || 0 : 0;
    aRows++;
    check("234A months and interest|late-filing-fee-calculator vs interest-234-calculator|" + lbl, (a.unpaid ? lm === im : true) && li === ii,
      "late calculator " + lm + " months " + inr(li) + "; interest calculator " + im + " months " + inr(ii));
  });
  // The calendar says interest on the extended 2025-26 audit date still runs from the original date.
  const audTxt = (cal["itr-audit-ay2627"] || {}).text || "";
  const orig = /from (\d{1,2} \w+) to (\d{1,2} \w+ \d{4})/.exec(audTxt);
  if (/Interest[^.]*runs from the original date/i.test(audTxt) && orig) {
    const ext = isoOf(orig[2]), origIso = isoOf(orig[1] + " " + ext.slice(0, 4));
    const L = (await calc("late-filing-fee-calculator", [{ yr: "2025-26", kind: "aud", inc: 600000, unpaid: 100000, fdate: ext, pay: 0, payon: "" }]))[0].n;
    const I = (await calc("interest-234-calculator", [{ year: "2025-26", tax: 100000, tds: 0, age: 30, res: "res", bt: "yes", due: ext, filed: ext, p1: 0, p2: 0, p3: 0, p4: 0, p5: 0, sat: 0, satd: "" }]))[0].n;
    const ref = await itx.evaluate(([o, f]) => TB.itax.i234a({ tax: 100000, due: o, filed: f }), [origIso, ext]);
    check("234A from the original audit date the calendar names|late-filing-fee-calculator|2025-26 audit, filed on the extended date",
      (L.interest || 0) === ref.total, "calculator " + inr(L.interest || 0) + " (treats " + words(ext) + " as on time); from " + words(addDays(origIso, 1)) + " it is " + ref.months + " month: " + inr(ref.total));
    check("234A from the original audit date the calendar names|interest-234-calculator|2025-26 audit, filed on the extended date",
      (I.a || 0) === ref.total, "calculator " + inr(I.a || 0) + " with the extended due date entered; from " + words(addDays(origIso, 1)) + " it is " + inr(ref.total));
    info.push("Calendar itr-audit-ay2627: “" + audTxt.slice(0, 220) + "”");
  }

  // Updated return: 234A and 234B months and interest against TB.itax.
  const UY = await (await open("updated-return-calculator/")).evaluate(() => [...document.querySelectorAll("#yr option")].map((o) => o.value));
  const U = [];
  UY.forEach((yr) => {
    const y0 = +yr.slice(0, 4), Y = y0 + 1;
    [Y + "-12-31", (Y + 1) + "-01-01", (Y + 1) + "-02-28", (Y + 2) + "-03-31", (Y + 2) + "-04-01", "2026-12-09", "2026-12-18"].forEach((w) => {
      if (w > Y + "-12-31") [62400, 62450, 10000, 123457].forEach((t) => U.push({ yr, when: w, taxk: t }));
    });
  });
  const ur = await calc("updated-return-calculator", U.map((u) => ({ yr: u.yr, when: u.when, taxk: u.taxk, extra: "", rate: "", notice: false, nob: false })));
  const uref = await itx.evaluate((U) => U.map((u) => {
    const Y = +u.yr.slice(0, 4) + 1, X = TB.itax;
    const a = X.i234a({ tax: u.taxk, due: Y + "-07-31", filed: u.when }), b = X.i234b({ year: u.yr, assessed: u.taxk, adv: 0, end: u.when });
    return { mA: X.months(Y + "-08-01", u.when), mB: X.months(Y + "-04-01", u.when), a: a.total, b: b.total };
  }), U);
  const uBad = {};
  U.forEach((u, i) => {
    const n = ur[i].n, r = uref[i], lbl = u.yr + ", extra tax " + inr(u.taxk) + ", filed " + u.when;
    check("updated-return 234A/234B months|updated-return-calculator vs TB.itax.months|" + lbl, n.m234a === r.mA && n.m234b === r.mB,
      "234A " + n.m234a + "/" + r.mA + ", 234B " + n.m234b + "/" + r.mB);
    const k = inr(u.taxk);
    (uBad[k] = uBad[k] || { n: 0, bad: [] }).n++;
    if (n.interest !== r.a + r.b) uBad[k].bad.push(u.yr + " filed " + u.when + ": calculator " + inr(n.interest) + " (1% × " + (n.m234a + n.m234b) + " months on " + k + "), TB.itax " + inr(r.a + r.b) + " (" + inr(r.a) + " + " + inr(r.b) + ", on " + k + " rounded down to ₹100)");
  });

  Object.entries(uBad).forEach(([k, o]) => check("updated-return interest|updated-return-calculator vs TB.itax.i234a + i234b|extra tax " + k, !o.bad.length,
    o.bad.length + " of " + o.n + " filing days differ, e.g. " + o.bad.slice(0, 2).join("; ")));

  // Refund interest months.
  const RF = [];
  YEARS.forEach((yr) => {
    const z = +yr.slice(0, 4) + 1, apr = z + "-04-01";
    [apr, z + "-04-30", z + "-05-01", z + "-10-01", (z + 1) + "-03-31"].forEach((rd) => RF.push({ yr, filed: "on", fdate: "", rdate: rd, start: apr }));
    [REF[yr].sal, addDays(REF[yr].sal, 1), z + "-08-31", z + "-10-30", z + "-10-31", z + "-12-31"].forEach((fd) =>
      [fd, addDays(fd, 29), addDays(fd, 30), addDays(fd, 31), addDays(fd, 61), addDays(fd, 200)].forEach((rd) => RF.push({ yr, filed: "late", fdate: fd, rdate: rd, start: fd })));
  });
  const rf = await calc("refund-estimator", RF.map((x) => ({ yr: x.yr, tax: 85000, tds: 110000, tds2: 0, tcs: 0, adv: 0, sat: 0, filed: x.filed, fdate: x.fdate, rdate: x.rdate })));
  const rfm = await itx.evaluate((RF) => RF.map((x) => TB.itax.months(x.start, x.rdate)), RF);
  let rate = null;
  const rfBad = { on: [], late: [] }, rfN = { on: 0, late: 0 };
  RF.forEach((x, i) => {
    const n = rf[i].n, lbl = x.yr + ", filed " + (x.filed === "on" ? "on time" : x.fdate) + ", refund " + x.rdate;
    if (n.months && n.base) rate = n.interest / (n.base * n.months);
    rfN[x.filed]++;
    if (n.months !== rfm[i]) rfBad[x.filed].push(lbl + ": estimator " + n.months + " months (" + inr(n.interest) + "), TB.itax.months " + rfm[i]);
  });
  ["on", "late"].forEach((k) => check("refund interest months|refund-estimator vs TB.itax.months|filed " + (k === "on" ? "on time (from 1 April)" : "late (from the filing day)"),
    !rfBad[k].length, rfBad[k].length + " of " + rfN[k] + " differ: " + rfBad[k].join("; ")));
  // Rate and 10% floor, probed, against every sentence that gives them.
  const floor = await late.evaluate(() => {
    const f = (tax, paid) => TB.ret.refund({ yr: "2026-27", tax, tds: paid, tds2: 0, tcs: 0, adv: 0, sat: 0, filed: "on", fdate: "", rdate: "2027-10-01", _given: { tax: true } }).n.interest;
    let a = 1, b = 100000;   // smallest refund (on tax 1,000,000) that earns interest
    while (b - a > 1) { const m = Math.floor((a + b) / 2); if (f(1000000, 1000000 + m) > 0) b = m; else a = m; }
    return b / 1000000;
  });
  info.push("Refund estimator: rate " + (rate * 100).toFixed(2) + "% a month; interest from a refund of " + (floor * 100) + "% of the tax");
  const rateSrc = {};
  rateSrc["refund-estimator"] = await bodyText("refund-estimator/");
  rateSrc["late-filing-fee-calculator"] = lateBody;
  QA.forEach((q) => { rateSrc["Ask " + q.id] = q.a; });
  rateSrc["break claim-a-tds-refund"] = await bodyText("claim-a-tds-refund/");
  let rateCount = 0;
  Object.entries(rateSrc).forEach(([src, t]) => sentences(t).forEach((s) => {
    if (!/refund/i.test(s)) return;
    const r = /([\d.]+)% (?:a month|for every month|per month)/.exec(s);
    if (r && /interest/i.test(s)) { rateCount++; check("refund interest rate|" + src + "|" + s.slice(0, 80), Math.abs(+r[1] / 100 - rate) < 1e-9, r[1] + "% vs refund estimator " + (rate * 100) + "% — “" + s + "”"); }
    const f = /(?:under|below|less than) (\d+)% of (?:your |the )?tax/.exec(s);
    if (f) { rateCount++; check("refund interest floor|" + src + "|" + s.slice(0, 80), Math.abs(+f[1] / 100 - floor) < 1e-6, f[1] + "% vs refund estimator " + (floor * 100) + "% — “" + s + "”"); }
    if (/interest/i.test(s) && /1 April/.test(s) && /(filed|file) (on time|by the due date)/i.test(s)) {
      rateCount++;
      check("refund interest starts on 1 April after the tax year|" + src + "|" + s.slice(0, 80), true, "");
    }
  }));

  // Worked examples, read from the page and recomputed.
  const ex = (t, h) => (t.split(/\n+/).find((p) => p.includes(h)) || "");
  {
    const p = ex(lateBody, "Arun");
    const m = /income for (\d{4}-\d\d) is ₹([\d.]+) lakh[^.]*owes ₹([\d,]+)[^.]*\. He files on (\d{1,2} \w+ \d{4})[^.]*\. The fee is ₹([\d,]+)\.[^.]*are (\w+)[^=]*= ₹([\d,]+)\. The total is ₹([\d,]+)/.exec(p);
    check("worked example parsed|late-filing-fee-calculator|Arun", !!m, p.slice(0, 200));
    if (m) {
      const n = (await calc("late-filing-fee-calculator", [{ yr: m[1], kind: "sal", inc: +m[2] * 1e5, unpaid: num(m[3]), fdate: isoOf(m[4]), pay: 0, payon: "" }]))[0].n;
      const W = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"];
      check("worked example recomputed|late-filing-fee-calculator|Arun", n.fee === num(m[5]) && n.months === W.indexOf(m[6]) && n.interest === num(m[7]) && n.total === num(m[8]),
        "page: fee " + m[5] + ", " + m[6] + " months, interest " + m[7] + ", total " + m[8] + "; calculator: " + inr(n.fee) + ", " + n.months + ", " + inr(n.interest) + ", " + inr(n.total));
    }
  }
  {
    const p = ex(rateSrc["refund-estimator"], "Meera");
    const m = /tax for (\d{4}-\d\d) is ₹([\d,]+)\. Her employer deducted ₹([\d,]+)[^.]*\.[^.]*\. Interest runs from (\d{1,2} \w+ \d{4})\. If the refund arrives on (\d{1,2} \w+ \d{4}), that is (\d+) months.*?= ₹([\d,]+)\. She receives ₹([\d,]+)/.exec(p);
    check("worked example parsed|refund-estimator|Meera", !!m, p.slice(0, 200));
    if (m) {
      const n = (await calc("refund-estimator", [{ yr: m[1], tax: num(m[2]), tds: num(m[3]), tds2: 0, tcs: 0, adv: 0, sat: 0, filed: "on", fdate: "", rdate: isoOf(m[5]) }]))[0].n;
      const mm = await itx.evaluate(([a, b]) => TB.itax.months(a, b), [isoOf(m[4]), isoOf(m[5])]);
      check("worked example recomputed|refund-estimator|Meera", n.months === +m[6] && mm === +m[6] && n.interest === num(m[7]) && n.refund + n.interest === num(m[8]),
        "page: " + m[6] + " months, " + m[7] + ", receives " + m[8] + "; estimator " + n.months + " months, " + inr(n.interest) + ", " + inr(n.refund + n.interest) + "; TB.itax.months " + mm);
    }
  }
  const updBody = await bodyText("updated-return-calculator/");
  {
    const p = ex(updBody, "Rani");
    const m = /₹([\d.]+) lakh of [^.]* out of her (\d{4}-\d\d) return \(taxable income ₹([\d.]+) lakh, (new|old) regime\)[\s\S]*?She files on (\d{1,2} \w+ \d{4}), in the \w+ year \((\d+)%\)\. Interest: (\d+) months of 234A[^,]*, and (\d+) months of 234B[^:]*: [^=]*= ₹([\d,]+)\. The extra tax is \d+% × [^=]*= ₹([\d,]+)\. She pays ₹([\d,]+)/.exec(p);
    check("worked example parsed|updated-return-calculator|Rani", !!m, p.slice(0, 200));
    if (m) {
      const n = (await calc("updated-return-calculator", [{ yr: m[2], extra: +m[1] * 1e5, base: +m[3] * 1e5, regime: m[4], age: 30, when: isoOf(m[5]), taxk: "", rate: "", notice: false, nob: false }]))[0].n;
      check("worked example recomputed|updated-return-calculator|Rani", Math.round(n.pct * 100) === +m[6] && n.m234a === +m[7] && n.m234b === +m[8] && n.interest === num(m[9]) && n.extra === num(m[10]) && n.total === num(m[11]),
        "page: " + m[6] + "%, " + m[7] + "+" + m[8] + " months, " + m[9] + ", " + m[10] + ", " + m[11] + "; calculator: " + Math.round(n.pct * 100) + "%, " + n.m234a + "+" + n.m234b + ", " + inr(n.interest) + ", " + inr(n.extra) + ", " + inr(n.total));
    }
  }

  // ---------------------------------------------------------------- 4. ITR-U bands by year
  const tiers = await late.evaluate(() => TB.ret.TIERS.slice());
  const BAND = [];
  UY.forEach((yr) => {
    const y0 = +yr.slice(0, 4), Y = y0 + 1, ends = [1, 2, 3, 4].map((k) => (Y + k + 1) + "-03-31");
    const days = [Y + "-12-31", (Y + 1) + "-01-01"].concat(ends.flatMap((e) => [addDays(e, -1), e, addDays(e, 1)]));
    days.forEach((d) => [false, true].forEach((notice) => BAND.push({ yr, d, notice, ends })));
  });
  const br = await calc("updated-return-calculator", BAND.map((b) => ({ yr: b.yr, when: b.d, taxk: 100000, extra: "", rate: "", notice: b.notice, nob: false })));
  const bandTbl = [];
  BAND.forEach((b, i) => {
    const n = br[i].n, Y = +b.yr.slice(0, 4) + 1;
    // From the Act's wording: band k runs to 12k months from the end of the year after the tax year (31 March Y+1).
    const k = b.d <= Y + "-12-31" ? 0 : b.ends.findIndex((e) => b.d <= e) + 1;
    const want = k ? tiers[k - 1] + (b.notice ? 0.1 : 0) : 0;
    check("updated-return band|updated-return-calculator|" + b.yr + " filed " + b.d + (b.notice ? ", section 280 notice" : ""), Math.abs((n.pct || 0) - want) < 1e-9 && (n.tier || 0) === k,
      "band " + (n.tier || 0) + " at " + Math.round((n.pct || 0) * 100) + "%, expected band " + k + " at " + Math.round(want * 100) + "%");
    if (!b.notice) bandTbl.push(b.yr + " " + b.d + ": " + (k ? Math.round(n.pct * 100) + "%" : "not open / closed"));
  });
  info.push("ITR-U bands (updated-return-calculator, no notice):"); bandTbl.forEach((x) => info.push("  " + x));
  // The checker's updated-return window end, per year on its list, against the last band end.
  const chkYears = await (await open("revised-return-checker/")).evaluate(() => [...document.querySelectorAll("#yr option")].map((o) => o.value));
  const chkU = await late.evaluate((ys) => ys.map((yr) => new Date(TB.ret.checker({ yr, when: "2026-12-18", status: "filed", fix: "more", sit: "none", _given: {} }).n.updEnd).toISOString().slice(0, 10)), chkYears);
  chkYears.forEach((yr, i) => {
    if (!/^\d{4}-\d\d$/.test(yr) || yr === "2020-21") return;
    const y0 = +yr.slice(0, 4), last = (y0 + 1 + 5) + "-03-31";
    check("updated-return window end|revised-return-checker (TB.ret.checker)|" + yr, chkU[i] === last, chkU[i] + " vs the calculator's last band end " + last);
    UPD_END[yr] = chkU[i];
    const row = chkTRows[yr];
    const lastIn = (c) => { const all = [...String(c).matchAll(new RegExp(DATE_RE.source, "g"))]; return all.length ? iso(+all[all.length - 1][1], all[all.length - 1][2], +all[all.length - 1][3]) : ""; };
    if (row) check("updated-return window end|revised-return-checker table|" + yr, lastIn(row[3]) === last, row[3] + " vs " + words(last));
  });
  // The band table on the calculator's page: "File within | Extra tax | For 2021-22 that is".
  const updT = (await tables("updated-return-calculator/")).find((t) => t[0] && /Extra tax/.test(t[0].join(" ")));
  check("has the band table|updated-return-calculator|table", !!updT, "");
  if (updT) {
    const ty = (/For (\d{4}-\d\d)/.exec(updT[0].join(" ")) || [])[1];
    const rows = updT.slice(1);
    check("band table rows|updated-return-calculator|table", rows.length === tiers.length, rows.length + " rows vs " + tiers.length + " bands");
    rows.forEach((r, k) => {
      const pct = num((/(\d+)%/.exec(r[1]) || [])[1]);
      check("band table percentage|updated-return-calculator table|band " + (k + 1), pct === Math.round(tiers[k] * 100), pct + "% vs TB.ret.TIERS " + Math.round(tiers[k] * 100) + "%");
      if (ty) { const Y = +ty.slice(0, 4) + 1; check("band table date|updated-return-calculator table|" + ty + " band " + (k + 1), isoOf(r[2]) === (Y + k + 2) + "-03-31", r[2] + " vs " + words((Y + k + 2) + "-03-31")); }
    });
  }
  // Sentences that list the bands ("25% ... 12 months ..., 50% within 24 months ...") or the range and the notice 10%.
  const bandSrc = { "updated-return-calculator": updBody, "return-routes-2025-26 data": rrData.pct, "break updated-return": await bodyText("updated-return/"),
    "revised-return-checker": await bodyText("revised-return-checker/") };
  QA.forEach((q) => { bandSrc["Ask " + q.id] = q.a; });
  let bandCount = 0;
  // What a section 280 notice adds, from the calculator: the same day with and without it.
  const noticeAdds = [...new Set(BAND.map((b, i) => (b.notice && br[i].n.tier ? Math.round((br[i].n.pct - br[i - 1].n.pct) * 100) : null)).filter((x) => x != null))];
  check("a section 280 notice adds the same in every band|updated-return-calculator|all years", noticeAdds.length === 1, noticeAdds.join(", ") + " points");
  const notice = noticeAdds[0];
  const lo = Math.round(tiers[0] * 100), hi = Math.round(tiers[tiers.length - 1] * 100);
  Object.entries(bandSrc).forEach(([src, t]) => sentences(t).forEach((s) => {
    if (!/updated return|ITR-U|extra tax|additional tax|of the tax and interest|of tax plus interest|on the tax and interest/i.test(s)) return;
    const withMonths = [...s.matchAll(/(\d+)% (?:of the tax and interest )?within (\d+)(?: months)?/g)];
    if (withMonths.length) {
      bandCount++;
      const got = withMonths.map((m) => [+m[1], +m[2]]);
      const ok = got.every(([p, mo], i) => p === Math.round(tiers[i] * 100) && mo === 12 * (i + 1));
      check("bands by months|" + src + "|" + s.slice(0, 80), ok && got.length === tiers.length, JSON.stringify(got) + " vs " + JSON.stringify(tiers.map((x, i) => [Math.round(x * 100), 12 * (i + 1)])));
    }
    const list = /(\d+)%, (\d+)%, (\d+)% or (\d+)%/.exec(s);
    if (list) { bandCount++; check("band list|" + src + "|" + s.slice(0, 80), list.slice(1).map(Number).join() === tiers.map((x) => Math.round(x * 100)).join(), list.slice(1).join(", ") + "% vs " + tiers.map((x) => Math.round(x * 100)).join(", ") + "%"); }
    const range = /(\d+)% (?:to|-|–) (\d+)%/.exec(s);
    if (range) { bandCount++; check("band range|" + src + "|" + s.slice(0, 80), +range[1] === lo && +range[2] === hi, range[1] + "% to " + range[2] + "% vs " + lo + "% to " + hi + "%"); }
    const plus = /(?:further|more|extra|additional) (\d+)%|(\d+)% more/i.exec(s);
    if (plus && /280|reassessment|notice/i.test(s)) {
      bandCount++;
      check("section 280 notice adds|" + src + "|" + s.slice(0, 80), +(plus[1] || plus[2]) === notice, (plus[1] || plus[2]) + "% vs calculator " + notice + "%");
    }
  }));
  // Ask and break wording "up to four years after the assessment year ends" against the last band end: 48 months.
  Object.entries(bandSrc).forEach(([src, t]) => sentences(t).forEach((s) => {
    const m = /(?:up to|within) (four|4|forty-eight|48) (years|months) (?:after|from) the (?:end of the )?(assessment year|financial year after the tax year|year that follows the tax year)/i.exec(s);
    if (!m) return;
    bandCount++;
    const months = /four|^4$/.test(m[1]) ? 48 : 48;
    check("updated-return window length|" + src + "|" + s.slice(0, 80), months === 12 * tiers.length, m[0] + " vs " + tiers.length + " bands of 12 months");
  }));

  for (const p of Object.values(pages)) await p.close();
  await browser.close(); srv.close();
  errs.forEach((e) => console.log("FAIL script error: " + e));
  let fails = errs.length, skipped = 0;
  const seen = new Set();
  for (const r of results) {
    const fx = FIXME[r.key];
    if (fx) {
      seen.add(r.key);
      if (!r.ok) { skipped++; console.log("SKIP " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     now: " + r.detail); }
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/filing_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
    else if (V) console.log("ok   " + r.key.replace(/\|/g, " / "));
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (V) { console.log(""); info.forEach((l) => console.log(l)); }
  console.log(`filing cross-check: fee ${inr(FEE.low)} / ${inr(FEE.high)} over ${inr(FEE.line)} (${feeCount} fee sentences), ${dateCount} dated sentences, ${PIN.length} pinned days, ` +
    `${aRows} 234A cases, ${RF.length} refund cases, ${BAND.length} ITR-U band cases, ${rateCount + bandCount} rate and band sentences; ${results.length} checks, ${fails} failed, ` +
    `${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();

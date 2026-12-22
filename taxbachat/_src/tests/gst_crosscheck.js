// The same GST inputs give the same answer on every page that works with GST (GST is a separate tax from income tax).
//   gst-calculator               add GST / take it out, CGST + SGST or IGST (TB.calc)
//   gst-registration-checker     limit by state group and kind of supply (TB.calc, LIM in gstb-reg.js)
//   gst-composition-calculator   composition tax (RATE in gstb-comp.js) and the regular scheme beside it (TB.calc)
//   gst-itc-calculator           output tax, credit, set-off and cash (TB.calc)
//   gst-export-checker           IGST on an export invoice (TB.calc)
//   gst-due-dates, e-invoice-e-way-bill-checker   blank and zero inputs only (gst-due-dates has no number fields)
//   freelancer-tax-calculator, business-cash-flow-planner, presumptive-tax-calculator   their GST registration limit
//   and GST collected; the guides gst-registration-threshold, gst-composition-scheme and the tool pages' own text.
// Rates and limits are read from the code (the page data and the constants in static/t/*.js), not typed here, so a
// change in one place that the others don't follow fails the run. Checks:
//   1. GST calculator: add then take out (and the other way) gets back to the start, to the paisa, at every rate the
//      page offers; CGST + SGST = IGST on the same sale; several lines = the lines one at a time.
//   2. Registration limit for every state and kind of supply: the checker flips from "need not" to "must" exactly at its
//      limit; the freelancer calculator, the cash-flow planner and the presumptive calculator flag the same line;
//      the limits named in page text match the code.
//   3. Composition: tax = turnover × the rate in the code; limits by state and kind; the regular-scheme side (output
//      tax, credit, net) agrees with the GST calculator and the ITC calculator on the same numbers.
//   4. ITC calculator: output tax as the GST calculator; set-off rules (CGST credit never pays SGST, IGST credit can
//      pay both); credit used + cash = output tax; blocked credit, 180-day interest and the rule 86B line.
//   5. Export checker IGST = GST calculator IGST.
//   6. Blank and zero inputs on every page above: no NaN, undefined, Infinity or "−₹0", in the result or the numbers.
// Known disagreements are reported as SKIP with a FIXME and don't fail the run (pattern of tests/regime_crosscheck.js);
// once fixed, the test says so and the FIXME entry should be removed.
//   node taxbachat/_src/tests/gst_crosscheck.js [-v]      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");

const SITE = path.join(__dirname, "..", "..");
const SRC = path.join(__dirname, "..", "static", "t");
const TODAY = new Date("2026-12-22T12:00:00+05:30");   // tax year 2026-27, whatever the real clock or TB_TODAY says

// Known disagreements: check key -> note. The check still runs; a pass prints "FIXED?" so the entry can go.
const FIXME = {
  "presumptive GST note|services|₹10,00,001": "FIXME: the presumptive calculator has no state field and notes GST registration only above ₹20 lakh of turnover (tot > 2e6 in biz-presumptive.js). In Manipur, Mizoram, Nagaland and Tripura the registration limit for services is ₹10 lakh (gstb-reg.js LIM.ne4), so a profession there with ₹10,00,001 to ₹20,00,000 of receipts must register and the page says nothing. A low-severity gap (the note is a pointer to the checker), but a real one",
  "presumptive GST note|both|₹10,00,001": "FIXME: same as the services entry: ₹10 lakh limit for goods and services together in the four north-eastern states, no note on the presumptive calculator below ₹20 lakh"
};

// ---- constants read from the code
const src = (f) => fs.readFileSync(path.join(SRC, f), "utf8");
const objLit = (s, re, what) => {
  const m = s.match(re);
  if (!m) throw new Error("can't find " + what + " in the code: update tests/gst_crosscheck.js");
  return Function("return (" + m[1] + ")")();
};
const CODE = {
  regLIM: objLit(src("gstb-reg.js"), /var LIM = (\{[^}]*\})/, "LIM in gstb-reg.js"),
  flowLIM: objLit(src("biz-cashflow.js"), /var LIM = (\{[^}]*\})/, "LIM in biz-cashflow.js"),
  compRATE: objLit(src("gstb-comp.js"), /var RATE = (\{[^}]*\})/, "RATE in gstb-comp.js"),
  lowGST: objLit(src("biz-freelancer.js"), /var LOW_GST = (\{[^}]*\})/, "LOW_GST in biz-freelancer.js"),
  presGST: +objLit(src("biz-presumptive.js"), /tot > (\d+(?:\.\d+)?e\d+)\) r\.notes\.push\("Turnover over/, "the GST note in biz-presumptive.js"),
  min86: +objLit(src("gstx-itc.js"), /taxable > (\d+(?:\.\d+)?e\d+) \?/, "the rule 86B line in gstx-itc.js")
};
// The composition limits: services option, lower-limit states, the rest.
{
  const s = src("gstb-comp.js"), m = s.match(/var lim = type === "svc" \? ([\d.e]+) : small \? ([\d.e]+) : ([\d.e]+);/);
  if (!m) throw new Error("can't find the composition limits in gstb-comp.js: update tests/gst_crosscheck.js");
  CODE.compLim = { svc: +m[1], low: +m[2], normal: +m[3] };
}

const inr = (n) => (n < 0 ? "−" : "") + "₹" + Math.abs(Number(n)).toLocaleString("en-IN", { maximumFractionDigits: 2 });
const lakhWords = (n) => n >= 1e7 ? "₹" + +(n / 1e7).toFixed(2) + " crore" : "₹" + +(n / 1e5).toFixed(2) + " lakh";
const BADTXT = /NaN|undefined|Infinity|−₹0(?![\d.,])|-₹0(?![\d.,])/;

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  await ctx.clock.setFixedTime(TODAY);
  await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());   // no network
  const errs = [];
  const pages = {};
  const open = async (rel) => {
    if (pages[rel]) return pages[rel];
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(rel + ": " + e.message));
    const r = await p.goto(base + rel, { waitUntil: "load" });
    if (!r || r.status() !== 200) throw new Error(rel + " didn't load");
    await p.waitForTimeout(150);
    return (pages[rel] = p);
  };
  // Run TB.calc[slug] on the form's defaults overlaid with `inp`, like tests/run.js. Many inputs in one call.
  const calc = async (slug, inps) => (await open(slug + "/")).evaluate(([slug, inps]) => inps.map((inp) => {
    const F = document.getElementById("tf");
    if (TB.T.setRows) TB.T.setRows(inp);
    const v = TB.T.read(F);
    Object.keys(inp).forEach((k) => { v[k] = inp[k]; v._given[k] = inp[k] !== "" && inp[k] != null; });
    const r = TB.calc[slug](v);
    return JSON.parse(JSON.stringify(r, (k, x) => (typeof x === "number" && !isFinite(x) ? "NaN!" + x : x)));
  }), [slug, inps]);
  const text = async (rel) => (await open(rel)).evaluate(() => (document.querySelector("main") || document.body).textContent.replace(/\s+/g, " "));
  const results = [];
  const check = (key, ok, detail) => results.push({ key, ok: !!ok, detail });
  const near = (a, b, tol) => typeof a === "number" && typeof b === "number" && Math.abs(a - b) <= (tol == null ? 0.0051 : tol);

  // ---------------------------------------------------------------- 1. GST calculator
  const RATES = await (await open("gst-calculator/")).evaluate(() => {
    if (TB.T.setRows) TB.T.setRows({ amt_1: 1 });
    return [...document.querySelectorAll("#rate_1 option")].map((o) => +o.value);
  });
  check("GST calculator offers rates", RATES.length >= 5 && RATES.includes(18), "rates on the page: " + RATES.join(", "));
  const AMTS = [1, 0.99, 99.99, 101, 1000, 1180, 12345.67, 100000, 9999999];
  const trips = [];
  for (const rate of RATES) for (const a of AMTS) trips.push({ rate, a });
  const add = await calc("gst-calculator", trips.map((t) => ({ mode: "add", supply: "intra", amt_1: t.a, rate_1: String(t.rate) })));
  const addI = await calc("gst-calculator", trips.map((t) => ({ mode: "add", supply: "inter", amt_1: t.a, rate_1: String(t.rate) })));
  const back = await calc("gst-calculator", add.map((r, i) => ({ mode: "out", supply: "intra", amt_1: r.n.total, rate_1: String(trips[i].rate) })));
  const outA = await calc("gst-calculator", trips.map((t) => ({ mode: "out", supply: "intra", amt_1: t.a, rate_1: String(t.rate) })));
  const outI = await calc("gst-calculator", trips.map((t) => ({ mode: "out", supply: "inter", amt_1: t.a, rate_1: String(t.rate) })));
  const fwd = await calc("gst-calculator", outA.map((r, i) => ({ mode: "add", supply: "intra", amt_1: r.n.base, rate_1: String(trips[i].rate) })));
  const rt1 = [], rt2 = [], spl = [], half = [];
  trips.forEach((t, i) => {
    const k = inr(t.a) + " at " + t.rate + "%";
    // add then take out: back to the price before GST, and the same GST
    if (!near(back[i].n.base, t.a) || !near(back[i].n.tax, add[i].n.tax)) rt1.push(k + ": +GST " + inr(add[i].n.total) + ", taken out " + inr(back[i].n.base) + " (GST " + inr(back[i].n.tax) + " vs " + inr(add[i].n.tax) + ")");
    // take out then add: within a paisa of the price (rounding the base to paise can move the total by up to rate/200 paise)
    const tol = 0.005 * (1 + t.rate / 100) + 0.0051;
    if (!near(fwd[i].n.total, t.a, tol)) rt2.push(k + ": base " + inr(outA[i].n.base) + ", +GST back to " + inr(fwd[i].n.total));
    for (const [A, B, how] of [[add[i], addI[i], "adding"], [outA[i], outI[i], "taking out"]]) {
      if (!near(A.n.cgst + A.n.sgst, B.n.igst) || !near(A.n.tax, B.n.tax) || B.n.cgst || B.n.sgst || A.n.igst) spl.push(k + " " + how + ": CGST " + A.n.cgst + " + SGST " + A.n.sgst + " vs IGST " + B.n.igst);
      if (Math.abs(A.n.cgst - A.n.sgst) > 0.0101) half.push(k + " " + how + ": CGST " + A.n.cgst + ", SGST " + A.n.sgst);
    }
  });
  check("GST calculator: add then take out gets back the price", !rt1.length, rt1.length + " of " + trips.length + ", first " + rt1.slice(0, 3).join("; "));
  check("GST calculator: take out then add gets back the price", !rt2.length, rt2.length + " of " + trips.length + ", first " + rt2.slice(0, 3).join("; "));
  check("GST calculator: CGST + SGST = IGST", !spl.length, spl.length + " cases, first " + spl.slice(0, 3).join("; "));
  check("GST calculator: CGST and SGST are halves", !half.length, half.length + " cases, first " + half.slice(0, 3).join("; "));
  // several lines = each line alone
  {
    const lines = [[50000, 18], [2000, 5], [101, 5], [999.99, 40], [1234.5, 3]];
    const inp = { mode: "add", supply: "intra" };
    lines.forEach(([a, r], i) => { inp["amt_" + (i + 1)] = a; inp["rate_" + (i + 1)] = String(r); });
    const [all] = await calc("gst-calculator", [inp]);
    const one = await calc("gst-calculator", lines.map(([a, r]) => ({ mode: "add", supply: "intra", amt_1: a, rate_1: String(r) })));
    const sum = (f) => Math.round(one.reduce((s, r) => s + r.n[f], 0) * 100) / 100;
    const bad = ["base", "tax", "total", "cgst", "sgst"].filter((f) => !near(all.n[f], sum(f)));
    check("GST calculator: several lines = the lines one at a time", !bad.length && all.n.lines === lines.length, bad.map((f) => f + " " + all.n[f] + " vs " + sum(f)).join("; "));
  }
  const gstAdd = async (list) => calc("gst-calculator", list.map(([a, r, sup]) => ({ mode: "add", supply: sup || "intra", amt_1: a, rate_1: String(r) })));
  const gstOut = async (list) => calc("gst-calculator", list.map(([a, r, sup]) => ({ mode: "out", supply: sup || "intra", amt_1: a, rate_1: String(r) })));

  // ---------------------------------------------------------------- 2. registration limits
  const D = await (await open("gst-registration-checker/")).evaluate(() => TB.T.data());
  const STATES = Object.keys(D.states).sort();
  const groupOf = (s) => Object.keys(D.groups).find((g) => D.groups[g].includes(s)) || "normal";
  check("registration: cash-flow planner limits = registration checker limits (code)", JSON.stringify(CODE.flowLIM) === JSON.stringify(CODE.regLIM),
    "biz-cashflow.js LIM " + JSON.stringify(CODE.flowLIM) + ", gstb-reg.js LIM " + JSON.stringify(CODE.regLIM));
  for (const g of Object.keys(D.groups)) check("registration: state group " + g + " has limits in the code", CODE.regLIM[g], "gstb-reg.js LIM has no " + g);
  const KINDS = ["goods", "services", "both"];
  const want = (s, kind) => (CODE.regLIM[groupOf(s)] || CODE.regLIM.normal)[kind === "goods" ? 0 : 1] * 1e5;
  const LIMIT = {};   // state -> kind -> limit, as the checker gives it
  {
    const inps = [];
    for (const s of STATES) for (const kind of KINDS) {
      const L = want(s, kind);
      inps.push({ biz: kind, state: s, turn: L }, { biz: kind, state: s, turn: L + 1 });
    }
    const rs = await calc("gst-registration-checker", inps);
    const bad = [];
    for (let i = 0; i < inps.length; i += 2) {
      const a = rs[i], b = rs[i + 1], { biz, state } = inps[i], L = inps[i].turn;
      (LIMIT[state] = LIMIT[state] || {})[biz] = a.n && a.n.limit;
      if (!a.n || a.n.limit !== L || a.n.must !== 0 || !b.n || b.n.must !== 1)
        bad.push(state + " " + biz + ": limit " + (a.n && a.n.limit) + " (code " + L + "), must at limit " + (a.n && a.n.must) + ", ₹1 over " + (b.n && b.n.must));
    }
    check("registration checker flips exactly at its limit, every state and kind", !bad.length, bad.length + " cases, first " + bad.slice(0, 4).join("; "));
  }
  // freelancer: services, every state
  {
    const inps = [];
    for (const s of STATES) { const L = LIMIT[s].services; inps.push({ ind: L, state: s, tdsr: "0" }, { ind: L + 1, state: s, tdsr: "0" }); }
    const rs = await calc("freelancer-tax-calculator", inps);
    const bad = [];
    for (let i = 0; i < inps.length; i += 2) {
      const need = (r) => /GST registration needed/.test(r.hint || "");
      if (need(rs[i]) || !need(rs[i + 1])) bad.push(inps[i].state + ": registration checker limit " + inr(inps[i].ind) + "; freelancer at it " + (need(rs[i]) ? "needed" : "not") + ", ₹1 over " + (need(rs[i + 1]) ? "needed" : "not"));
      // and the code: LOW_GST is the set of states whose services limit is ₹10 lakh
      const low = !!CODE.lowGST[inps[i].state], lowReg = inps[i].ind === 1e6;
      if (low !== lowReg) bad.push(inps[i].state + ": in LOW_GST " + low + ", registration checker services limit " + inr(inps[i].ind));
    }
    check("freelancer GST limit = registration checker (services), every state", !bad.length, bad.length + " states, first " + bad.slice(0, 4).join("; "));
  }
  // cash-flow planner: services and goods, every state, receipts all in April
  {
    const inps = [], meta = [];
    for (const s of STATES) for (const [sup, kind] of [["svc", "services"], ["goods", "goods"]]) {
      const L = LIMIT[s][kind];
      for (const m1 of [L, L + 1]) { inps.push({ kind: "prof", books: "pres", regime: "new", tdsr: "0", gst: "no", sup, state: s, m1 }); meta.push({ s, kind, L, m1 }); }
    }
    const rs = await calc("business-cash-flow-planner", inps);
    const bad = [];
    for (let i = 0; i < inps.length; i += 2) {
      const cross = (r) => /registration limit crossed/.test(r.hint || "");
      if (cross(rs[i]) || !cross(rs[i + 1])) bad.push(meta[i].s + " " + meta[i].kind + ": limit " + inr(meta[i].L) + "; planner at it " + (cross(rs[i]) ? "crossed" : "not") + ", ₹1 over " + (cross(rs[i + 1]) ? "crossed" : "not"));
    }
    check("cash-flow planner GST limit = registration checker, every state", !bad.length, bad.length + " cases, first " + bad.slice(0, 4).join("; "));
  }
  // presumptive: no state field, so its note must come up at every limit the checker uses for some state
  {
    const lims = {};
    for (const s of STATES) for (const kind of KINDS) (lims[kind] = lims[kind] || new Set()).add(LIMIT[s][kind]);
    const inps = [], meta = [];
    for (const kind of KINDS) for (const L of [...lims[kind]].sort((a, b) => a - b)) {
      inps.push(kind === "goods" ? { kind: "biz", dig: L + 1, cash: 0 } : { kind: kind === "services" ? "prof" : "biz", dig: L + 1, cash: 0 });
      meta.push({ kind, L });
    }
    const rs = await calc("presumptive-tax-calculator", inps);
    rs.forEach((r, i) => {
      const said = /GST registration/.test(JSON.stringify(r.notes || []));
      const states = STATES.filter((s) => LIMIT[s][meta[i].kind] === meta[i].L);
      check("presumptive GST note|" + meta[i].kind + "|" + inr(meta[i].L + 1), said,
        "turnover " + inr(meta[i].L + 1) + " (" + meta[i].kind + "): registration needed in " + states.join(", ") + " (limit " + lakhWords(meta[i].L) + "), presumptive calculator notes GST only above " + lakhWords(CODE.presGST));
    });
  }
  // limits named in page text
  {
    const name = (codes) => codes.map((c) => D.states[c]);
    const ne10 = STATES.filter((s) => LIMIT[s].services === 1e6), g20 = STATES.filter((s) => LIMIT[s].goods === 2e6);
    const normal = CODE.regLIM.normal;
    const has = (t, s) => t.includes(s);
    const t1 = await text("gst-registration-checker/");
    const miss = [];
    for (const st of name(ne10).concat(name(g20))) if (!has(t1, st)) miss.push(st);
    check("registration checker page names the lower-limit states", !miss.length, "missing: " + miss.join(", "));
    check("registration checker page text: " + "₹" + normal[0] + " lakh goods, ₹" + normal[1] + " lakh services",
      has(t1, "₹" + normal[0] + " lakh for goods") && has(t1, "₹" + normal[1] + " lakh for services"), "the How it works step doesn't say ₹" + normal[0] + " lakh for goods and ₹" + normal[1] + " lakh for services");
    // the table row for services: ₹10 lakh in exactly the ne10 states
    const row = (t1.match(/₹10 lakh in ([^.]*?)(?:These limits|$)/) || [])[1] || "";
    const extra = Object.values(D.states).filter((n) => row.includes(n) && !name(ne10).includes(n));
    check("registration checker table: ₹10 lakh states = code", name(ne10).every((n) => row.includes(n)) && !extra.length, "table row: " + row.slice(0, 140) + "; code: " + name(ne10).join(", "));
    const t2 = await text("gst-registration-threshold/");
    const m2 = t2.match(/₹(\d+) lakh for services \(₹(\d+) lakh in ([^)]*)\)/);
    check("guide gst-registration-threshold: services limits = code", m2 && +m2[1] * 1e5 === normal[1] * 1e5 && +m2[2] * 1e5 === 1e6 && name(ne10).every((n) => m2[3].includes(n)),
      "guide says " + (m2 ? m2[0] : "(no services limit sentence)") + "; code: ₹" + normal[1] + " lakh, ₹10 lakh in " + name(ne10).join(", "));
    check("guide gst-registration-threshold: goods limit = code", has(t2, "₹" + normal[0] + " lakh for goods") || has(t2, "₹" + normal[0] + " lakh if you sell only goods"), "no ₹" + normal[0] + " lakh goods limit in the guide");
    // export checker: registration hint names ₹20 lakh (₹10 lakh in some states)
    const [ex] = await calc("gst-export-checker", [{ kind: "services", c1: true, c2: true, c3: true, c4: true, c5: true, reg: false, val: 100000, rate: 18 }]);
    const mh = (ex.hint || "").match(/within ₹(\d+) lakh \(₹(\d+) lakh/);
    check("export checker: registration limit in its hint = code", mh && +mh[1] === normal[1] && +mh[2] * 1e5 === Math.min(...STATES.map((s) => LIMIT[s].services)),
      "hint: " + (ex.hint || "").replace(/<[^>]+>/g, "").slice(0, 160));
  }

  // ---------------------------------------------------------------- 3. composition
  {
    const low = D.low || [];
    const tC = await text("gst-composition-calculator/"), tG = await text("gst-composition-scheme/");
    const R = CODE.compRATE;
    check("composition page: rates in its text = RATE in the code",
      tC.includes(R.trader + "% for traders and manufacturers") && R.maker === R.trader && tC.includes(R.rest + "% for restaurants") && tC.includes(R.svc + "% for services"),
      "RATE " + JSON.stringify(R) + "; page: " + (tC.match(/A flat percentage[^.]*\./) || ["(no rate sentence)"])[0]);
    check("composition guide: rates = RATE in the code", tG.includes(R.trader + "% of turnover") && tG.includes("at " + R.svc + "%"),
      "RATE " + JSON.stringify(R) + "; guide: " + (tG.match(/[^.]*% of turnover[^.]*/) || ["(none)"])[0]);
    const L = CODE.compLim;
    for (const t of [["calculator", tC], ["guide", tG]])
      check("composition " + t[0] + ": limits in the text = code", t[1].includes(lakhWords(L.normal)) && t[1].includes(lakhWords(L.low)) && t[1].includes(lakhWords(L.svc)),
        "code: " + lakhWords(L.normal) + ", " + lakhWords(L.low) + " in some states, " + lakhWords(L.svc) + " services; text lacks " +
        [L.normal, L.low, L.svc].map(lakhWords).filter((w) => !t[1].includes(w)).join(", "));
    // limits and eligibility, every state and type
    const inps = [], meta = [];
    for (const s of STATES) for (const type of Object.keys(R)) {
      const lim = type === "svc" ? L.svc : low.includes(s) ? L.low : L.normal;
      for (const prev of [lim, lim + 1]) { inps.push({ type, state: s, turn: 1000000, prev, rate: "18", buy: 0, brate: "18", pass: "incl", inter: false, ecom: false, ice: false }); meta.push({ s, type, lim, prev }); }
    }
    const rs = await calc("gst-composition-calculator", inps), bad = [], badTax = [];
    for (let i = 0; i < rs.length; i += 2) {
      const a = rs[i].n, b = rs[i + 1].n, m = meta[i];
      if (a.limit !== m.lim || a.elig !== 1 || b.elig !== 0) bad.push(m.s + " " + m.type + ": limit " + a.limit + " (code " + m.lim + "), eligible at it " + a.elig + ", ₹1 over " + b.elig);
      if (!near(a.comp, 1000000 * R[m.type] / 100)) badTax.push(m.type + ": " + a.comp);
    }
    check("composition: limit and eligibility by state and type = code", !bad.length, bad.length + " cases, first " + bad.slice(0, 4).join("; "));
    check("composition: tax = turnover × RATE", !badTax.length, badTax.slice(0, 4).join("; "));
    // the regular scheme beside it, against the GST calculator and the ITC calculator, on the same numbers
    const CASES = [[8000000, 18, 5000000, 18], [2500000, 5, 1000000, 18], [4000000, 40, 3000000, 18], [1234567, 18, 234567, 5], [3000000, 18, 4000000, 18], [999999, 3, 0, 0]];
    const comp = await calc("gst-composition-calculator", CASES.flatMap(([turn, rr, buy, br]) => ["top", "incl"].map((pass) =>
      ({ type: "trader", state: "MH", turn, prev: "", rate: String(rr), buy, brate: String(br), pass, inter: false, ecom: false, ice: false }))));
    const gA = await gstAdd(CASES.map(([turn, rr]) => [turn, rr])), gO = await gstOut(CASES.map(([turn, rr]) => [turn, rr])), gB = await gstAdd(CASES.map(([, , buy, br]) => [buy || 0, br]));
    // the ITC calculator with GST added on top: sales at rr in the state, the purchase GST as CGST and SGST credit
    const itcIn = CASES.map(([turn, rr, buy, br]) => {
      const itc = Math.round(buy * br) / 100, c = Math.round(itc * 50) / 100;
      return { val_1: turn, rate_1: String(rr), typ_1: "intra", i2b: 0, c2b: c, s2b: Math.round((itc - c) * 100) / 100, amt_1: 0, exempt: 0, total: 0 };
    });
    const itc = await calc("gst-itc-calculator", itcIn);
    const bad2 = [];
    CASES.forEach(([turn, rr, buy, br], i) => {
      const top = comp[2 * i].n, incl = comp[2 * i + 1].n, k = inr(turn) + " at " + rr + "%, purchases " + inr(buy) + " at " + br + "%";
      if (!near(top.out, gA[i].n.tax)) bad2.push(k + ": output tax (GST on top) " + top.out + ", GST calculator " + gA[i].n.tax);
      if (!near(incl.out, gO[i].n.tax, 0.0101)) bad2.push(k + ": output tax (prices fixed) " + incl.out + ", GST calculator taking GST out " + gO[i].n.tax);
      if (buy && !near(top.itc, gB[i].n.tax)) bad2.push(k + ": credit " + top.itc + ", GST calculator on purchases " + gB[i].n.tax);
      if (!near(top.net, Math.max(0, top.out - top.itc))) bad2.push(k + ": net " + top.net + " ≠ output − credit");
      if (!near(top.net, itc[i].n.cash, 0.011)) bad2.push(k + ": regular net payable " + top.net + ", ITC calculator cash " + itc[i].n.cash);
      if (!near(top.out, itc[i].n.outT, 0.011)) bad2.push(k + ": output tax " + top.out + ", ITC calculator " + itc[i].n.outT);
      for (const r of [top, incl]) if (!near(r.diff, r.regBear - r.compBear)) bad2.push(k + ": diff " + r.diff + " ≠ regular " + r.regBear + " − composition " + r.compBear);
    });
    check("composition regular-scheme side = GST calculator and ITC calculator", !bad2.length, bad2.length + " cases, first " + bad2.slice(0, 4).join("; "));
  }

  // ---------------------------------------------------------------- 4. ITC calculator
  {
    const SALES = [[1000000, 18], [101, 5], [999.99, 40], [12345.67, 3], [3333333, 18]];
    const gI = await gstAdd(SALES.map(([a, r]) => [a, r, "intra"])), gX = await gstAdd(SALES.map(([a, r]) => [a, r, "inter"]));
    const base = { i2b: 0, c2b: 0, s2b: 0, amt_1: 0, exempt: 0, total: 0, oi: 0, oc: 0, os: 0, unp: 0, udays: 0 };
    const iI = await calc("gst-itc-calculator", SALES.map(([a, r]) => Object.assign({}, base, { val_1: a, rate_1: String(r), typ_1: "intra" })));
    const iX = await calc("gst-itc-calculator", SALES.map(([a, r]) => Object.assign({}, base, { val_1: a, rate_1: String(r), typ_1: "inter" })));
    const bad = [];
    SALES.forEach(([a, r], i) => {
      const k = inr(a) + " at " + r + "%";
      if (!near(iI[i].n.outC, gI[i].n.cgst) || !near(iI[i].n.outS, gI[i].n.sgst)) bad.push(k + ": ITC CGST/SGST " + iI[i].n.outC + "/" + iI[i].n.outS + ", GST calculator " + gI[i].n.cgst + "/" + gI[i].n.sgst);
      if (!near(iX[i].n.outI, gX[i].n.igst)) bad.push(k + ": ITC IGST " + iX[i].n.outI + ", GST calculator " + gX[i].n.igst);
      if (!near(iI[i].n.outT, iX[i].n.outT)) bad.push(k + ": CGST + SGST " + iI[i].n.outT + " vs IGST " + iX[i].n.outT);
    });
    check("ITC calculator output tax = GST calculator", !bad.length, bad.slice(0, 4).join("; "));
    // several rows = the rows one at a time
    {
      const inp = Object.assign({}, base);
      SALES.forEach(([a, r], i) => Object.assign(inp, { ["val_" + (i + 1)]: a, ["rate_" + (i + 1)]: String(r), ["typ_" + (i + 1)]: i % 2 ? "inter" : "intra" }));
      const [all] = await calc("gst-itc-calculator", [inp]);
      const want = SALES.reduce((s, x, i) => s + (i % 2 ? iX[i].n.outT : iI[i].n.outT), 0);
      check("ITC calculator: several rows = the rows one at a time", near(all.n.outT, Math.round(want * 100) / 100, 0.011), "all rows " + all.n.outT + ", one at a time " + want);
    }
    // set-off rules (section 49): sale ₹1,00,000 at 18% in the state = CGST 9,000 + SGST 9,000
    const S = Object.assign({}, base, { val_1: 100000, rate_1: "18", typ_1: "intra" });
    const X = Object.assign({}, base, { val_1: 100000, rate_1: "18", typ_1: "inter" });
    const cases = [
      ["CGST credit never pays SGST", Object.assign({}, S, { c2b: 20000 }), { cashC: 0, cashS: 9000, carry: 11000 }],
      ["SGST credit never pays CGST", Object.assign({}, S, { s2b: 20000 }), { cashC: 9000, cashS: 0, carry: 11000 }],
      ["IGST credit pays CGST and SGST", Object.assign({}, S, { i2b: 18000 }), { cash: 0, carry: 0 }],
      ["IGST credit goes on IGST first", Object.assign({}, X, { i2b: 10000, c2b: 5000 }), { cashI: 3000, carry: 0 }],
      ["CGST credit may pay IGST", Object.assign({}, X, { c2b: 18000 }), { cashI: 0, carry: 0 }],
      ["blocked credit comes off", Object.assign({}, S, { c2b: 9000, s2b: 9000, cat_1: "food", amt_1: 6000, bt_1: "cs" }), { blocked: 6000, cash: 6000 }],
      ["180-day reversal with 18% interest", Object.assign({}, S, { c2b: 9000, s2b: 9000, unp: 3650, udays: 100 }), { reversed: 3650, cash: 3650, interest: Math.round(3650 * 0.18 * 100 / 365 * 100) / 100 }],
      ["rule 86B: not at the line", Object.assign({}, base, { val_1: CODE.min86, rate_1: "18", typ_1: "intra", c2b: 1e7, s2b: 1e7 }), { min86b: 0 }],
      ["rule 86B: ₹1 over the line", Object.assign({}, base, { val_1: CODE.min86 + 1, rate_1: "18", typ_1: "intra", c2b: 1e7, s2b: 1e7 }), { min86b: Math.round((CODE.min86 + 1) * 0.18) / 100 }]
    ];
    const rs = await calc("gst-itc-calculator", cases.map((c) => c[1]));
    rs.forEach((r, i) => {
      const [name, , exp] = cases[i], bad = Object.keys(exp).filter((f) => !near(r.n[f], exp[f], 0.011));
      check("ITC set-off: " + name, !bad.length, bad.map((f) => f + " " + r.n[f] + ", wanted " + exp[f]).join("; "));
      // credit used + cash = output; credit available − used = carried forward
      const used = Math.round((r.n.outT - r.n.cash) * 100) / 100;
      check("ITC conservation: " + name, near(r.n.availT - used, r.n.carry, 0.011) && r.n.cash >= 0 && used <= r.n.availT + 0.01,
        "output " + r.n.outT + ", cash " + r.n.cash + ", credit " + r.n.availT + ", carried " + r.n.carry);
    });
    const t = await text("gst-itc-calculator/");
    check("ITC page text: rule 86B line = code", t.includes("above " + lakhWords(CODE.min86) + " in a month"), "code " + lakhWords(CODE.min86) + "; page: " + (t.match(/[^.]*rule 86B[^.]*/) || ["(none)"])[0]);
  }

  // ---------------------------------------------------------------- 5. export checker
  {
    const V = [[500000, 18], [101, 5], [12345.67, 40], [1, 0.25]];
    const ex = await calc("gst-export-checker", V.map(([val, rate]) => ({ kind: "services", c1: true, c2: true, c3: true, c4: true, c5: true, reg: true, lut: true, val, rate })));
    const g = await gstAdd(V.map(([a, r]) => [a, r, "inter"]));
    const bad = V.map(([a, r], i) => near(ex[i].n.igst, g[i].n.igst) ? "" : inr(a) + " at " + r + "%: export checker " + ex[i].n.igst + ", GST calculator " + g[i].n.igst).filter(Boolean);
    check("export checker IGST = GST calculator IGST", !bad.length, bad.join("; "));
  }

  // ---------------------------------------------------------------- 6. blank and zero inputs
  const BLANK = ["gst-calculator", "gst-registration-checker", "gst-composition-calculator", "gst-itc-calculator", "gst-due-dates",
    "e-invoice-e-way-bill-checker", "gst-export-checker", "freelancer-tax-calculator", "business-cash-flow-planner", "presumptive-tax-calculator"];
  for (const slug of BLANK) {
    const p = await ctx.newPage();
    p.on("pageerror", (e) => errs.push(slug + " (blank/zero): " + e.message));
    await p.goto(base + slug + "/", { waitUntil: "load" });
    await p.waitForTimeout(200);
    for (const fill of ["", "0"]) {
      const got = await p.evaluate(async ([slug, fill]) => {
        const F = document.getElementById("tf"), outs = [];
        const ins = [...F.querySelectorAll("input")].filter((e) => /^(text|number|tel|)$/.test(e.type) && !/^(c?name|ctan)_/.test(e.id) && e.getAttribute("inputmode") !== "text");
        ins.forEach((e) => { e.value = fill; e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); });
        await new Promise((r) => setTimeout(r, 350));
        const o = document.querySelector("#tout") || document.querySelector(".out");
        outs.push(o ? o.innerText.replace(/\s+/g, " ") : "(no result area)");
        const v = TB.T.read(F), r = TB.calc[slug](v);
        outs.push(JSON.stringify(r, (k, x) => (typeof x === "number" && !isFinite(x) ? "NaN!" : x)));
        return { n: ins.length, outs };
      }, [slug, fill]);
      const where = fill === "" ? "blank" : "zero";
      check(where + " inputs|" + slug + "|reached", (got.n > 0 || slug === "gst-due-dates") && got.outs[0] !== "(no result area)", slug + ": " + got.n + " number fields filled, result area " + (got.outs[0] === "(no result area)" ? "missing" : "found"));
      const hit = got.outs.map((s) => (s.match(BADTXT) || s.match(/NaN!/) || [null])[0]);
      const ctxOf = (s, m) => { const i = s.indexOf(m); return s.slice(Math.max(0, i - 60), i + 40); };
      check(where + " inputs|" + slug + "|shown", !hit[0], slug + " with " + got.n + " fields " + where + " shows " + hit[0] + ": …" + (hit[0] ? ctxOf(got.outs[0], hit[0]) : "") + "…");
      check(where + " inputs|" + slug + "|numbers", !hit[1], slug + " with " + got.n + " fields " + where + ": result has " + hit[1] + ": …" + (hit[1] ? ctxOf(got.outs[1], hit[1]) : "") + "…");
    }
    await p.close();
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
      else console.log("FIXED? " + r.key.replace(/\|/g, " / ") + "\n     " + fx + "\n     It passes now: remove its FIXME entry in tests/gst_crosscheck.js.");
    } else if (!r.ok) { fails++; console.log("FAIL " + r.key.replace(/\|/g, " / ") + ": " + r.detail); }
    else if (process.argv.includes("-v")) console.log("ok   " + r.key.replace(/\|/g, " / "));
  }
  Object.keys(FIXME).filter((k) => !seen.has(k)).forEach((k) => console.log("FIXME entry matches no check (remove it): " + k));
  if (process.argv.includes("-v")) console.log("\nFrom the code: " + JSON.stringify(CODE) + "\nRates on the GST calculator: " + RATES.join(", ") + "\nStates: " + STATES.length);
  console.log(`GST cross-check: ${results.length} checks, ${fails} failed, ${skipped} known disagreements skipped (FIXME above)`);
  process.exit(fails ? 1 : 0);
})();

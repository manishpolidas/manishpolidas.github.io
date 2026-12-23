// "How we worked it out" on the popular calculators. For each page and three sets of input: the panel is shown, its
// last step's figure is the headline figure (the working ends where the result starts), no step shows NaN, Infinity
// or undefined, and at print time the panel is open and every step is on the page. The four looks take turns, so
// each look is printed on several pages. The steps come from the same calc() as the result (r.work in tools.js,
// work() in calc.js for old-vs-new), so this checks that each page's working closes on its own headline.
// One exception, the property page: when you enter the buyer's TDS, the working goes on past the tax (the headline)
// to "Less the buyer's TDS" and "Tax left to pay"; then the step before the TDS line must be the headline, and the
// last step must be the headline less the TDS.
//   node taxbachat/_src/tests/working_steps.js [slug ...]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const LOOKS = ["classic", "calm", "soft", "editorial"];

// [page, [inputs, ...], {settle}] ; inputs are {selector: value}; selects and dates are set the same way.
const PAGES = [
  ["income-tax-calculator/", [{ "#salary": "1800000" }, { "#salary": "900000", "#fd": "50000" },
    { "#salary": "1500000", "#c80": "150000", "#hraex": "400000", "#home": "200000", "#d80": "75000", "#nps1b": "50000" }]],
  ["old-vs-new/", [{ "#gross": "1500000" }, { "#gross": "1200000", "#basic": "600000", "#hra": "300000", "#rent": "30000", "#c80": "150000" },
    { "#gross": "3000000", "#other": "100000" }]],
  ["hra-calculator/", [{ "#basic": "720000", "#hra": "300000", "#rent": "300000" }, { "#basic": "1200000", "#da": "100000", "#hra": "600000", "#rent": "720000" },
    { "#salary": "900000", "#rent": "240000" }]],
  ["gratuity-calculator/", [{ "#joined": "2010-04-01", "#left": "2026-03-31", "#basic": "80000", "#total": "150000" },
    { "#joined": "2001-01-15", "#left": "2026-06-30", "#basic": "200000", "#recv": "3000000" }, { "#how": "working", "#recv": "500000" }]],
  ["advance-tax-calculator/", [{ "#tax": "200000" }, { "#tax": "500000", "#tds": "100000", "#p1": "50000" }, { "#tax": "60000", "#p1": "10000", "#p2": "20000" }]],
  ["share-capital-gains-calculator/", [
    { "#bd_1": "2023-01-10", "#sd_1": "2026-05-10", "#qt_1": "1000", "#bp_1": "1000", "#sp_1": "2500", "#inc": "2000000" },
    { "#bd_1": "2026-01-10", "#sd_1": "2026-05-10", "#qt_1": "100", "#bp_1": "1000", "#sp_1": "1500", "#inc": "1500000" },
    { "#bd_1": "2020-01-10", "#sd_1": "2026-06-10", "#qt_1": "1000", "#bp_1": "100", "#sp_1": "500" }]],
  ["property-capital-gains-calculator/", [{ "#pdate": "2015-06-01", "#pcost": "4000000", "#sdate": "2026-06-01", "#sprice": "9000000", "#tds": "90000" },
    { "#pdate": "2000-06-01", "#pcost": "500000", "#fmv01": "800000", "#sdate": "2026-06-01", "#sprice": "9000000" },
    { "#pdate": "2025-06-01", "#pcost": "5000000", "#sdate": "2026-06-01", "#sprice": "5500000", "#salary": "1500000" }], { settle: /buyer’s TDS/ }],
  ["in-hand-salary-calculator/", [{ "#ctc": "1200000" }, { "#ctc": "2500000", "#rent": "30000" }, { "#ctc": "600000" }]],
  ["interest-234-calculator/", [{ "#tax": "200000" }, { "#tax": "500000", "#tds": "100000", "#p1": "50000" }, { "#tax": "200000", "#filed": "2027-12-15" }]],
  ["nps-calculator/", [{ "#age": "30", "#own": "5000" }, { "#age": "45", "#own": "10000", "#emp": "8000", "#salary": "2000000" }, { "#age": "58", "#own": "5000" }]],
  ["ppf-calculator/", [{ "#dep": "150000" }, { "#dep": "50000", "#bal": "300000" }, { "#dep": "150000", "#bal": "2000000", "#open": "2012" }]],
];
// The Hindi pages run the same scripts; check them with the first input set of each.
const HI = ["income-tax-calculator/", "old-vs-new/", "hra-calculator/", "gratuity-calculator/", "advance-tax-calculator/",
  "share-capital-gains-calculator/", "in-hand-salary-calculator/"];

// A shown figure as a number: "₹1,50,800" and "−₹40,000" exactly; "₹1.07 crore" or "₹10.7 lakh" with the scale.
function figure(t) {
  const m = /([-−]?)\s*₹\s?([\d,]+(?:\.\d+)?)\s*(crore|करोड़|lakh|लाख)?/.exec(t || "");
  if (!m) return null;
  const x = parseFloat(m[2].replace(/,/g, "")), scale = !m[3] ? 1 : /crore|करोड़/.test(m[3]) ? 1e7 : 1e5;
  return { v: (m[1] ? -1 : 1) * x * scale, scale, dp: (m[2].split(".")[1] || "").length };
}
// Two shown figures agree when they match at the precision the headline is shown to (sign ignored: "a loss of
// ₹40,000" closes on "Loss −₹40,000").
function same(head, step) {
  if (!head || !step) return false;
  const q = head.scale * Math.pow(10, -head.dp);
  return Math.abs(Math.abs(head.v) - Math.round(Math.abs(step.v) / q) * q) < q / 2 + 1e-6;
}

(async () => {
  const only = process.argv.slice(2).filter((a) => !a.startsWith("-"));
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0, n = 0, turn = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const runs = [];
  for (const [rel, sets, opt] of PAGES) {
    if (only.length && !only.some((s) => rel.startsWith(s))) continue;
    sets.forEach((s, i) => runs.push([rel, s, i + 1, opt || {}]));
    if (HI.includes(rel)) runs.push(["hi/" + rel, sets[0], 1, opt || {}]);
  }
  for (const [rel, set, k, opt] of runs) {
    const skin = LOOKS[turn++ % LOOKS.length], tag = `${rel} set ${k} (${skin})`;
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    await ctx.addInitScript((sk) => { try { localStorage.clear(); if (sk !== "classic") localStorage.setItem("tb-skin", sk); } catch (e) {} }, skin);
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    page.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
    page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
    await page.goto(base + rel, { waitUntil: "load" });
    // Fields can sit in closed "more" sections, so values are set directly and the events a person's typing fires.
    const missing = await page.evaluate((set) => {
      const miss = [];
      for (const q in set) {
        const e = document.querySelector(q);
        if (!e) { miss.push(q); continue; }
        e.value = set[q];
        e.dispatchEvent(new Event("input", { bubbles: true }));
        e.dispatchEvent(new Event("change", { bubbles: true }));
      }
      return miss;
    }, set);
    if (missing.length) bad(tag + ": no field " + missing.join(", "));
    await page.waitForTimeout(450);
    n++;
    const r = await page.evaluate(() => {
      const w = document.querySelector("#tworkw,#cworkw"), v = document.querySelector("#tv,#verdict");
      const steps = w ? [...w.querySelectorAll("li")].map((li) => ({
        label: (li.querySelector("b") || {}).textContent || "", fig: (li.querySelector("em") || {}).textContent || "", text: li.textContent })) : [];
      return { has: !!w, hidden: w ? w.hidden : true, summary: w ? (w.querySelector("summary") || {}).textContent : "",
        verdict: v ? v.textContent.replace(/\s+/g, " ").trim() : "", steps };
    });
    if (!r.has) { bad(tag + ": no “How we worked it out” panel"); await ctx.close(); continue; }
    if (r.hidden || !r.steps.length) { bad(tag + ": panel hidden or empty (verdict: " + r.verdict + ")"); await ctx.close(); continue; }
    if (!r.summary.trim()) bad(tag + ": panel has no summary text");
    for (const s of r.steps) if (/\bNaN\b|Infinity|\bundefined\b/.test(s.text)) bad(tag + ": step shows " + s.text);
    if (/\bNaN\b|Infinity|\bundefined\b/.test(r.verdict)) bad(tag + ": headline shows " + r.verdict);
    const head = figure(r.verdict), last = r.steps[r.steps.length - 1];
    let closing = last;
    const si = opt.settle ? r.steps.findIndex((s) => opt.settle.test(s.label)) : -1;
    if (si > 0) {
      closing = r.steps[si - 1];
      const tds = figure(r.steps[si].fig), left = figure(last.fig);
      if (!head || !tds || !left || Math.abs(Math.abs(head.v) - Math.abs(tds.v) - (/Refund|वापसी/.test(last.label) ? -left.v : left.v)) > 1)
        bad(tag + ": the last step (" + last.text + ") isn't the headline less the TDS");
    }
    if (!head) {
      // A headline with no figure ("No advance tax needed", "No interest to pay") closes on ₹0 or on a yes/no step.
      const f = figure(closing.fig);
      if (f && Math.abs(f.v) > 0.5) bad(tag + ": headline “" + r.verdict + "” has no figure but the last step is " + closing.fig);
    } else if (!same(head, figure(closing.fig))) bad(tag + ": last step “" + closing.label + "” is " + (closing.fig || "(no figure)") + ", headline is “" + r.verdict + "”");
    // Print: the panel is open and every step is laid out.
    await page.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
    await page.emulateMedia({ media: "print" });
    const p = await page.evaluate(() => {
      const w = document.querySelector("#tworkw,#cworkw");
      const vis = (e) => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden" && getComputedStyle(e).display !== "none";
      const lis = [...w.querySelectorAll("li")];
      return { open: w.open, shown: vis(w), steps: lis.filter(vis).length, all: lis.length };
    });
    if (!p.open || !p.shown) bad(tag + ": panel not open or not shown when printing");
    else if (p.steps !== p.all) bad(tag + ": " + (p.all - p.steps) + " of " + p.all + " steps not shown when printing");
    await page.emulateMedia({ media: "screen" });
    await page.evaluate(() => window.dispatchEvent(new Event("afterprint")));
    if (errs.length) bad(tag + ": " + errs.join(" | "));
    await ctx.close();
  }
  await browser.close();
  srv.close();
  console.log(`working_steps: ${n} page states, ${fail} failure${fail === 1 ? "" : "s"}`);
  process.exit(fail ? 1 : 0);
})();

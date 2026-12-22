// Four recent calculators: family-loan-note-generator, business-capex-tax-calculator, partner-remuneration-calculator,
// tds-rest-of-year-calculator.
//   1. Print summary (TB.printSummary through tools.js, as tests/print_summary.js checks it): the print button shows and
//      works once there is a result; at print time the date printed, the result and the "Information, not advice"
//      footer show, on white with dark text, with the header hidden; the inputs list shows on the three calculators.
//      The family loan note prints the note itself in place of the form (its own print CSS), so there the note must
//      show and hold the names and the amount instead. Classic light and editorial dark (the accent panel).
//   2. Odd input together in several fields (tests/input_fuzz.js changes one field at a time): a fixed list of
//      regression cases, then seeded random mixes of odd values, dates, selects, ticks and segmented buttons. The
//      result panel must show no NaN, Infinity, undefined, "₹-", "−₹0" or "e+" (the CHECKS of tests/input_fuzz.js),
//      no page error, and a minus before ₹ only on the lines in NEG below.
//   node taxbachat/_src/tests/recent_calcs.js [--n 150]      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const { CHECKS } = require("./input_fuzz");

const EX = {
  "family-loan-note-generator": "amt=500000&on=2026-06-01&mode=bank&rate=6&purpose=home&plan=emi&months=24",
  "business-capex-tax-calculator": "cost=1000000&put=2026-06-15&block=pm15&mfg=true&regime=old&profit=2000000",
  "partner-remuneration-calculator": "bp=1000000&wpay=900000&cap=2000000&rate=12",
  "tds-rest-of-year-calculator": "tax=120000&tds=80000&months=3",
};
// [slug, fill, inputs list must show, result must show]
const PRINT = [
  ["business-capex-tax-calculator", {}, ["10,00,000", "20,00,000"], "saves"],
  ["partner-remuneration-calculator", {}, ["10,00,000", "9,00,000", "20,00,000"], "can’t deduct"],
  ["tds-rest-of-year-calculator", {}, ["1,20,000", "80,000"], "a month in TDS"],
  ["family-loan-note-generator", { "#lender": "Asha Rao", "#borrower": "Ravi Rao" }, null, "Asha Rao"],
];
// A minus before ₹ means something on these lines: a firm's loss (book profit, taxable profit), and the difference in
// tax when what is added back turns a loss into less of one.
const NEG = { "partner-remuneration-calculator": /(Book profit|Firm’s taxable profit|Extra tax from what is added back|from what is added back|Net profit before partners’ pay)[^₹]*$/ };
// Regression cases: [slug, query, text that must show, text that must not]
const REGR = [
  // ₹5 over 7 months rounded to ₹1 a month left March at −₹1; now ₹0 a month and ₹5 in March
  ["tds-rest-of-year-calculator", "tax=7&tds=2&months=7", "with ₹5 in March", /[-−]₹/],
  ["tds-rest-of-year-calculator", "tax=12&tds=3&months=11", "with ₹9 in March", /[-−]₹/],
  ["tds-rest-of-year-calculator", "tax=2&tds=0&months=4", "with ₹2 in March", /[-−]₹/],
  // rounding to the nearest rupee is kept where March stays at or above zero (the worked example)
  ["tds-rest-of-year-calculator", "tax=120000&tds=80000&months=3", "with ₹13,334 in March", /[-−]₹/],
  ["tds-rest-of-year-calculator", "tax=abc&tds=1,00,000&months=1.5", "Check the months left", /NaN/],
  ["partner-remuneration-calculator", "bp=-500000&wpay=-1&npay=0&cap=abc&rate=-5", "Taxable profit ₹0 (a loss of ₹5,00,000)", /NaN|[-−]₹0(?![\d,])/],
  ["partner-remuneration-calculator", "bp=0&wpay=0&cap=0&rate=0", "", /NaN|[-−]₹0(?![\d,])/],
  ["business-capex-tax-calculator", "cost=9999999999999&put=2027-03-31&block=own&rate=1.5&mfg=true&spec=true&regime=old&profit=1", "", /NaN|e\+|Infinity/],
  ["business-capex-tax-calculator", "cost=1000000&put=2026-10-03&block=own&rate=999&regime=new&profit=-5", "", /NaN|[-−]₹/],
  ["family-loan-note-generator", "amt=1&on=2026-06-01&mode=cash&rate=50&plan=emi&months=360", "", /NaN|[-−]₹|Infinity/],
  ["family-loan-note-generator", "amt=9999999999999&on=2028-02-29&rate=0.01&plan=lump&due=2030-12-31", "", /NaN|[-−]₹|e\+|undefined/],
  ["family-loan-note-generator", "amt=100000&on=2026-01-31&rate=12&plan=emi&months=1", "₹1,01,000", /NaN|[-−]₹/],
];
const NUMS = ["", "0", "-1", "1", "2", "3", "0.4", "0.5", "1.5", "7", "11", "12", "13", "50", "51", "100", "179999", "180000", "360", "361",
  "599999", "600000", "600001", "1000000", "1,00,000", "9999999999999", "abc", "-500000", "99.99"];
const DATES = ["", "2026-04-01", "2026-06-15", "2026-10-02", "2026-10-03", "2027-03-31", "2027-04-01", "2025-01-01", "2028-02-29", "2030-12-31"];

function mix([seed, NUMS, DATES]) {   // in the page: set a seeded random mix of fields; returns what was set
  let s = seed >>> 0;
  const rnd = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  const pick = (a) => a[Math.floor(rnd() * a.length)];
  const f = document.getElementById("tf"), set = [], fire = (el, t) => el.dispatchEvent(new Event(t, { bubbles: true }));
  f.querySelectorAll("input[id],select[id]").forEach((el) => {
    if (rnd() < 0.3) return;
    let v;
    if (el.type === "checkbox") { el.checked = rnd() < 0.5; v = el.checked; fire(el, "change"); }
    else if (el.tagName === "SELECT") { v = pick([...el.options]).value; el.value = v; fire(el, "change"); }
    else if (el.type === "date") { v = pick(DATES); el.value = v; fire(el, "input"); fire(el, "change"); }
    else if (el.getAttribute("data-kind") === "text") { v = pick(["", "A & <b>B</b>", "x"]); el.value = v; fire(el, "input"); }
    else { v = pick(NUMS); el.value = v; fire(el, "input"); }
    set.push(el.id + "=" + v);
  });
  f.querySelectorAll(".seg[data-seg]").forEach((g) => { if (rnd() < 0.5) { const b = pick([...g.querySelectorAll("button")]); b.click(); set.push(g.dataset.seg + "=" + b.dataset.v); } });
  return set.join("&");
}

(async () => {
  const args = process.argv.slice(2), N = +(args[args.indexOf("--n") + 1] || 0) || 150;
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0, checks = 0;
  const ok = (c, m) => { checks++; if (!c) { fail++; console.log("FAIL " + m); } };
  const watch = (page, errs) => {
    page.on("pageerror", (e) => errs.push(e.message));
    page.on("console", (m) => { if (m.type() === "error" && !/Failed to load resource/.test(m.text())) errs.push(m.text()); });
    page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
  };

  // 1. print
  for (const [skin, scheme] of [["classic", "light"], ["editorial", "dark"]]) {
    const ctx = await browser.newContext({ serviceWorkers: "block", colorScheme: scheme });
    await ctx.addInitScript((k) => { try { localStorage.clear(); if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
    for (const [slug, fill, list, shows] of PRINT) {
      const page = await ctx.newPage(), errs = [], tag = `print ${skin}/${scheme} ${slug}`;
      watch(page, errs);
      await page.goto(base + slug + "/?" + EX[slug], { waitUntil: "load" });
      for (const k in fill) await page.fill(k, fill[k]);
      await page.waitForTimeout(300);
      ok(await page.isVisible("#tprint"), tag + ": print button not shown");
      ok(!(await page.isDisabled("#tprint")), tag + ": print button disabled with a result");
      await page.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
      await page.emulateMedia({ media: "print" });
      const r = await page.evaluate(() => {
        const vis = (q) => { const e = document.querySelector(q); return !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden"; };
        const note = document.querySelector(".fl-note"), main = note || document.querySelector("#tv");
        return { list: vis(".tps-in") ? document.querySelector(".tps-in").innerText : "", date: vis(".tps-h"), header: vis("body>header"), acts: vis(".tacts"),
          res: main && vis(note ? ".fl-note" : "#tv") ? main.innerText : "", disc: vis(".tps-f") ? document.querySelector(".tps-f").innerText : "",
          bg: getComputedStyle(document.body).backgroundColor, outBg: getComputedStyle(document.querySelector("#tout")).backgroundColor,
          ink: getComputedStyle(note || document.querySelector("#tv")).color };
      });
      if (list) for (const w of list) ok(r.list.includes(w), tag + ": inputs list lacks " + w + " (" + r.list.slice(0, 160) + ")");
      ok(r.res.toLowerCase().includes(shows.toLowerCase()),   // the editorial look sets the verdict in capitals
         tag + ": result lacks " + shows + " (" + r.res.slice(0, 120) + ")");
      if (slug === "family-loan-note-generator") ok(/ravi rao/i.test(r.res) && r.res.includes("₹5,00,000"), tag + ": note lacks the names or amount");
      ok(r.date, tag + ": date printed not shown");
      ok(!r.header && !r.acts, tag + ": header or actions visible in print");
      ok(/Information, not advice\. Not an official computation or form\. Made with TaxBachat on .+/.test(r.disc), tag + ": footer disclaimer missing (" + r.disc + ")");
      for (const c of [r.bg, r.outBg]) ok(/^rgba?\(255, 255, 255|^rgba\(0, 0, 0, 0\)/.test(c), tag + ": background not white (" + c + ")");
      ok(/^rgb\((\d{1,2}), \1, \1\)$/.test(r.ink) || /^rgb\(0, 0, 0\)$/.test(r.ink) || /^rgb\(1\d, 1\d, 1\d\)$/.test(r.ink), tag + ": text not dark (" + r.ink + ")");
      try { const pdf = await page.pdf({ format: "A4" }); ok(pdf && pdf.length > 1000, tag + ": pdf empty"); } catch (e) { ok(false, tag + ": pdf failed " + e.message); }
      await page.emulateMedia({ media: "screen" });
      await page.evaluate(() => window.dispatchEvent(new Event("afterprint")));
      ok(!(await page.evaluate(() => document.querySelectorAll(".tps").length + document.querySelectorAll("form.tps-on").length)), tag + ": print blocks left after printing");
      ok(!errs.length, tag + ": " + errs.join(" | "));
      await page.close();
    }
    await ctx.close();
  }

  // 2. odd input together
  const panelBad = (slug, txt) => {
    const out = [];
    for (const [name, re] of CHECKS) { const m = txt.match(re); if (m) out.push(name + " " + JSON.stringify(txt.slice(Math.max(0, m.index - 60), m.index + 20))); }
    const re = /[-−]₹\s?\d/g; let m;
    while ((m = re.exec(txt))) {
      const before = txt.slice(Math.max(0, m.index - 60), m.index).replace(/\n/g, " ");
      if (!(NEG[slug] && NEG[slug].test(before))) { out.push("minus " + JSON.stringify(before.slice(-50) + txt.slice(m.index, m.index + 12))); break; }
    }
    return out;
  };
  const ctx = await browser.newContext({ serviceWorkers: "block" });
  for (const [slug, q, want, never] of REGR) {
    const page = await ctx.newPage(), errs = [], tag = "case " + slug + "?" + q;
    watch(page, errs);
    await page.goto(base + slug + "/?" + q, { waitUntil: "load" });
    await page.waitForTimeout(150);
    const txt = await page.evaluate(() => document.getElementById("tout").innerText);
    if (want) ok(txt.replace(/\s+/g, " ").includes(want), tag + ": lacks " + JSON.stringify(want) + " in " + JSON.stringify(txt.slice(0, 200)));
    const m = txt.match(never);
    ok(!m, tag + ": shows " + (m && JSON.stringify(txt.slice(Math.max(0, m.index - 60), m.index + 20))));
    ok(!errs.length, tag + ": " + errs.join(" | "));
    await page.close();
  }
  for (const slug of Object.keys(EX)) {
    const page = await ctx.newPage(), errs = [], seen = new Set();
    watch(page, errs);
    await page.goto(base + slug + "/?" + EX[slug], { waitUntil: "load" });
    for (let k = 1; k <= N; k++) {
      const set = await page.evaluate(mix, [k * 7919, NUMS, DATES]);
      await page.waitForTimeout(20);
      const bad = panelBad(slug, await page.evaluate(() => document.getElementById("tout").innerText)).concat(errs.splice(0).map((e) => "error " + e));
      checks++;
      for (const b of bad) { const key = b.slice(0, 40); if (!seen.has(key)) { seen.add(key); fail++; console.log("FAIL mix " + slug + " seed " + k + " (" + set + "): " + b); } }
    }
    await page.close();
  }
  await ctx.close();

  await browser.close(); srv.close();
  console.log(fail ? fail + " of " + checks + " checks failed" : "recent_calcs: " + checks + " checks passed");
  process.exit(fail ? 1 : 0);
})();

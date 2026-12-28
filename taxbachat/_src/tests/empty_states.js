// Empty states on the most-used calculators: with fresh storage and no query, the result area must not show NaN,
// undefined, Infinity or a ₹0 total without a visible hint saying what to enter; no page errors. Then one realistic
// value in the first field must change (or clear) the hint, and with the fields a result needs, a non-zero ₹ figure shows.
//   node taxbachat/_src/tests/empty_states.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
// slug: [first field and value, ...further fields a result needs]
const TOOLS = {
  "income-tax-calculator": [["#salary", "1200000"]],
  "in-hand-salary-calculator": [["#ctc", "1500000"]],
  "hra-calculator": [["#basic", "600000"], ["#hra", "240000"], ["#rent", "300000"]],
  "advance-tax-calculator": [["#tax", "150000"]],
  "gratuity-calculator": [["#joined", "2015-06-01"], ["#left", "2026-05-31"], ["#basic", "80000"]],
  "home-loan-tax-calculator": [["#home", "250000"]],
  "tds-rate-finder": [["#q", "rent"], ["#pay", "rent-bld"], ["#amt", "600000"]],
  "refund-estimator": [["#tax", "120000"], ["#tds", "150000"]],
  // which-itr-form opens on quick buttons since round 103: tests/itr_presets.js and tests/itr_guide.json cover it
  "emi-calculator": [["#amt", "3000000"], ["#rate", "8.5"], ["#ten", "20"]],
  "ppf-calculator": [["#dep", "150000"]],
  "nps-calculator": [["#age", "30"], ["#own", "100000"]],
  "property-capital-gains-calculator": [["#pdate", "2015-04-10"], ["#pcost", "4000000"], ["#sdate", "2026-06-15"], ["#sprice", "9000000"]],
  "share-capital-gains-calculator": [["#bd_1", "2022-01-10"], ["#sd_1", "2026-06-10"], ["#qt_1", "100"], ["#bp_1", "1000"], ["#sp_1", "2500"]],
  "tax-saving-plan": [["#salary", "1500000"], ["#b_1", "section-80c"], ["#amt_1", "150000"]]
};
const BAD = /NaN|undefined|Infinity/, ZERO = /₹\s?0(?![\d,.])/, HINT = /\b(Enter|Fill|Choose|Add|Start|Search|Pick|Select)\b/;
const state = (p) => p.evaluate(() => {
  const vis = (e) => { const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0 && getComputedStyle(e).visibility !== "hidden"; };
  const out = document.querySelector("#tout") || document.querySelector(".out");
  if (!out) return null;
  // the result itself: verdict, sub line, rows and notes, without the buttons and the small print
  const parts = [...out.querySelectorAll("#tv, #tsub, #trows, #thint, .rows, .verdict")].filter(vis);
  const txt = (parts.length ? parts : [out]).map((e) => e.innerText).join(" ").replace(/\s+/g, " ").trim();
  return { txt, hint: [...out.querySelectorAll("#tv, #tsub")].filter(vis).map((e) => e.innerText).join(" ").replace(/\s+/g, " ").trim() };
});

(async () => {
  const errs = [];
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  for (const [slug, fills] of Object.entries(TOOLS)) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });   // fresh storage each time
    const page = await ctx.newPage();
    page.on("pageerror", (e) => errs.push(slug + ": page error " + e.message));
    await page.goto(base + slug + "/", { waitUntil: "load" });
    await page.waitForTimeout(400);
    const e0 = await state(page);
    if (!e0) { errs.push(slug + ": no result area"); await ctx.close(); continue; }
    if (BAD.test(e0.txt)) errs.push(slug + ": empty result shows " + e0.txt.match(BAD)[0]);
    if (!HINT.test(e0.txt)) errs.push(slug + ": empty result has no hint saying what to enter: " + e0.txt.slice(0, 120));
    else if (ZERO.test(e0.txt)) errs.push(slug + ": empty result shows a ₹0 total: " + e0.txt.slice(0, 120));
    for (let i = 0; i < fills.length; i++) {
      const [sel, v] = fills[i], el = page.locator(sel).first();
      if (!(await el.count())) { errs.push(slug + ": no field " + sel); break; }
      const tag = await el.evaluate((e) => e.tagName);
      if (tag === "SELECT") await el.selectOption(v); else await el.fill(v);
      await page.waitForTimeout(350);
      if (i === 0) {
        const e1 = await state(page);
        if (e1.hint === e0.hint) errs.push(slug + ": hint unchanged after " + sel + " = " + v);
      }
    }
    const e2 = await state(page);
    if (BAD.test(e2.txt)) errs.push(slug + ": result shows " + e2.txt.match(BAD)[0]);
    if (slug !== "which-itr-form" && !/₹\s?[1-9]/.test(e2.txt)) errs.push(slug + ": no non-zero ₹ result: " + e2.txt.slice(0, 140));
    if (slug === "which-itr-form" && !/ITR-?\d/.test(e2.txt)) errs.push(slug + ": no form named: " + e2.txt.slice(0, 140));
    await ctx.close();
  }
  await browser.close(); srv.close();
  if (errs.length) { errs.forEach((e) => console.log("FAIL " + e)); process.exit(1); }
  console.log("empty states: ok (" + Object.keys(TOOLS).length + " tools)");
})();

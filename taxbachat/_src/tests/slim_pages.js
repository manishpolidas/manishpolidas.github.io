// Slim pages: the calculators hub builds its list from its own cards (no duplicate JSON), and Ask takes its calculators
// from tools.json. Checks page sizes, that hub search finds the same cards as before, favourites and recents, and Ask's tool links.
//   node taxbachat/_src/tests/slim_pages.js   (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
// Card slugs (in page order, a card listed in two groups counts twice) captured from the build that still had the JSON blob.
const BEFORE = {"gratuity": ["in-hand-salary-calculator", "gratuity-calculator", "full-and-final-settlement-calculator", "pro-life-events-plan", "pro-retirement-plan"], "80c": ["missing-tax-benefits", "income-tax-calculator", "regime-breakeven-finder", "march-tax-saver", "deduction-checker", "tax-saving-plan", "regime-breakeven-finder", "march-tax-saver", "nps-calculator", "payroll-investment-declaration", "pro-monthly-tax-plan", "pro-investment-plan", "pro-plan-tracker", "employer-nps-calculator", "home-loan-tax-calculator", "payroll-investment-declaration", "tax-saving-plan", "elss-calculator", "ppf-calculator", "nps-calculator", "nps-vatsalya-calculator", "sukanya-samriddhi-calculator", "scss-calculator", "nsc-calculator", "tax-saver-fd-calculator", "elss-calculator", "lock-in-tracker", "atal-pension-yojana-calculator", "missing-tax-benefits", "deduction-checker", "couple-tax-planner", "nps-vatsalya-calculator", "sukanya-samriddhi-calculator", "scss-calculator", "life-insurance-cover-calculator", "lock-in-tracker", "life-insurance-cover-calculator", "home-loan-tax-calculator", "atal-pension-yojana-calculator"], "hra": ["missing-tax-benefits", "income-tax-calculator", "regime-breakeven-finder", "bulk-tax-calculator", "hra-calculator", "salary-structure-optimiser", "pro-salary-restructuring", "regime-breakeven-finder", "it-employee-tax-planner", "payroll-investment-declaration", "bulk-tax-calculator", "rent-receipt-generator", "pro-life-events-plan", "pro-scenario-compare", "payslip-checker", "rent-to-parents-calculator", "it-employee-tax-planner", "payroll-investment-declaration", "missing-tax-benefits", "bulk-tax-calculator", "couple-tax-planner", "rent-to-parents-calculator", "rent-vs-buy-calculator"], "sahaj": ["which-itr-form"], "amortisation": ["emi-calculator", "vehicle-loan-emi-calculator", "emi-calculator"], "foir": ["home-loan-eligibility-calculator", "vehicle-loan-eligibility-calculator"], "kiraya": ["income-heads-finder", "health-insurance-80d-calculator", "employee-tax-briefing-pack", "pro-other-income-plan", "hra-calculator", "pro-salary-restructuring", "payroll-investment-declaration", "employee-tax-briefing-pack", "rent-receipt-generator", "pro-family-multi-year-plan", "pro-other-income-plan", "pro-life-events-plan", "payslip-checker", "rent-to-parents-calculator", "payroll-investment-declaration", "nps-vatsalya-calculator", "documents-checklist", "income-heads-finder", "tds-rate-finder", "intimation-143-1-checker", "tds-late-interest-fee-calculator", "rent-tds-calculator", "family-return-tracker", "employee-tax-briefing-pack", "tds-late-interest-fee-calculator", "senior-citizen-tax-calculator", "nps-vatsalya-calculator", "health-insurance-80d-calculator", "rental-income-tax-calculator", "retirement-corpus-calculator", "multiple-properties-tax-calculator", "family-loan-note-generator", "rent-to-parents-calculator", "parents-tax-planner", "rent-tds-calculator", "family-return-tracker", "rent-vs-buy-calculator", "rental-income-tax-calculator", "retirement-corpus-calculator", "multiple-properties-tax-calculator", "tds-rate-finder", "family-loan-note-generator", "tds-late-interest-fee-calculator", "rent-tds-calculator"], "bengaluru": ["hra-calculator"], "section 80d": ["missing-tax-benefits", "march-tax-saver", "health-insurance-80d-calculator", "deduction-checker", "disability-deduction-calculator", "march-tax-saver", "pro-monthly-tax-plan", "pro-family-multi-year-plan", "pro-life-events-plan", "missing-tax-benefits", "deduction-checker", "gst-itc-calculator", "business-expense-calculator", "couple-tax-planner", "health-insurance-80d-calculator", "disability-deduction-calculator", "health-insurance-cover-calculator", "parents-tax-planner", "health-insurance-cover-calculator"], "gratuty": ["in-hand-salary-calculator", "gratuity-calculator", "full-and-final-settlement-calculator", "pro-life-events-plan", "pro-retirement-plan"], "crypto tax": ["pro-other-income-plan", "pro-other-income-plan", "crypto-tax-calculator"], "form16": ["dividend-tax-calculator", "business-cash-flow-planner", "what-changed-for-me", "deduction-checker", "employee-tax-briefing-pack", "pro-other-income-plan", "hra-calculator", "bonus-tax-calculator", "salary-allowances-tax-free-calculator", "first-job-tax-calculator", "payroll-investment-declaration", "pro-monthly-tax-plan", "two-employers-tax-calculator", "employee-tax-briefing-pack", "salary-arrears-relief-calculator", "pro-other-income-plan", "rent-to-parents-calculator", "epf-withdrawal-tax-calculator", "rsu-tax-calculator", "dividend-tax-calculator", "payroll-investment-declaration", "foreign-tax-credit-calculator", "dtaa-benefit-checker", "nri-property-tds-calculator", "property-purchase-tds-calculator", "rsu-tax-calculator", "scss-calculator", "fd-rd-calculator", "epf-withdrawal-tax-calculator", "which-itr-form", "itr-filing-guide", "form-16-reader", "tds-reconciliation", "ais-matcher", "documents-checklist", "what-changed-for-me", "pre-filing-checklist", "tax-audit-checker", "deduction-checker", "form-15g-15h-checker", "tds-deductor-ledger", "old-to-new-form-finder", "tds-late-interest-fee-calculator", "deposit-interest-tax-calculator", "rent-tds-calculator", "property-purchase-tds-calculator", "business-cash-flow-planner", "tax-audit-checker", "employee-tax-briefing-pack", "tds-deductor-ledger", "tds-late-interest-fee-calculator", "nre-nro-calculator", "foreign-tax-credit-calculator", "dtaa-benefit-checker", "nri-property-tds-calculator", "repatriation-calculator", "senior-citizen-tax-calculator", "scss-calculator", "rent-to-parents-calculator", "rent-tds-calculator", "nre-nro-calculator", "nri-property-tds-calculator", "form-15g-15h-checker", "repatriation-calculator", "tds-late-interest-fee-calculator", "fd-rd-calculator", "deposit-interest-tax-calculator", "rent-tds-calculator", "property-purchase-tds-calculator", "epf-withdrawal-tax-calculator"]};

(async () => {
  const bad = [], ok = (c, m) => { if (!c) bad.push(m); };
  const hub = fs.readFileSync(path.join(SITE, "calculators/index.html"), "utf8"), ask = fs.readFileSync(path.join(SITE, "ask/index.html"), "utf8");
  const hubB = Buffer.byteLength(hub), askB = Buffer.byteLength(ask);
  ok(hubB < 140000, "calculators/index.html is " + hubB + " bytes, budget 140000");
  ok(askB < 290000, "ask/index.html is " + askB + " bytes, budget 290000");
  // Every answer is in the page's HTML once (readable with no JavaScript); the rest of the search data is in ask-index.js.
  const ix = new Function("window", fs.readFileSync(path.join(SITE, "assets/t/ask-index.js"), "utf8") + ";return window.TB_ASK_INDEX;")({});
  const shown = new Set([...ask.matchAll(/<dt id="a-([a-z0-9-]+)">[^<]+<\/dt><dd>[^<]+<\/dd>/g)].map((m) => m[1]));
  ok(ix.qa.length >= 80 && shown.size === ix.qa.length && ix.qa.every((q) => shown.has(q.id) && !q.a), "answers in the Ask page's HTML: " + shown.size + ", in ask-index.js: " + ix.qa.length);
  ok(!hub.includes('id="tb-hub"'), "calculators page still has the tb-hub JSON");
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ serviceWorkers: "block" })).newPage();
  const errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(base + "calculators/", { waitUntil: "load" });
  for (const q of Object.keys(BEFORE)) {
    const got = await page.evaluate((q) => {
      const i = document.getElementById("tq"); i.value = q; i.dispatchEvent(new Event("input"));
      return [...document.querySelectorAll(".tgrp:not([hidden]) .tcards a[data-s]:not([hidden])")].map((a) => a.dataset.s);
    }, q);
    ok(JSON.stringify(got) === JSON.stringify(BEFORE[q]), "search " + q + ": " + got.length + " cards, expected " + BEFORE[q].length);
  }
  // Favourites and recents still draw, with names from the cards.
  await page.evaluate(() => {
    localStorage.setItem("tb-fav", JSON.stringify(["hra-calculator", "no-such-tool"]));
    localStorage.setItem("tb-t-index", JSON.stringify(["gratuity-calculator"]));
    localStorage.setItem("tb-t-gratuity-calculator", JSON.stringify({ summary: "₹1,00,000" }));
  });
  await page.reload({ waitUntil: "load" });
  const mine = await page.evaluate(() => ({
    fav: !document.getElementById("tfavs").hidden && document.getElementById("tfavl").textContent,
    favN: document.querySelectorAll("#tfavl a").length,
    rec: !document.getElementById("trec").hidden && document.getElementById("trecl").textContent }));
  ok(mine.fav && /HRA/.test(mine.fav) && mine.favN === 1, "favourites did not render: " + JSON.stringify(mine));
  ok(mine.rec && /Gratuity/i.test(mine.rec) && /Last time: ₹1,00,000/.test(mine.rec), "recents did not render: " + JSON.stringify(mine));
  // Ask: calculator links appear once tools.json arrives, and an answer shown before it arrives gets them too.
  const p2 = await (await browser.newContext({ serviceWorkers: "block" })).newPage();
  p2.on("pageerror", (e) => errs.push(e.message));
  let release;
  const gate = new Promise((r) => (release = r));
  await p2.route("**/tools.json", async (route) => { await gate; route.continue(); });
  await p2.goto(base + "ask/?q=" + encodeURIComponent("gratuity calculator"), { waitUntil: "load" });
  const early = await p2.evaluate(() => ({ ready: TB.ask.toolsReady, links: document.querySelectorAll(".ask-a a.ask-t[href$='gratuity-calculator/']").length, err: document.body.innerText.match(/error|failed/i) }));
  ok(early.ready === false && early.links === 0 && !early.err, "before tools.json: " + JSON.stringify(early));
  release();
  await p2.waitForFunction(() => TB.ask.toolsReady, null, { timeout: 5000 }).catch(() => bad.push("tools.json never arrived"));
  const late = await p2.evaluate(() => document.querySelectorAll(".ask-a a.ask-t[href$='gratuity-calculator/']").length);
  ok(late >= 1, "the early answer did not get its calculator link");
  // If tools.json fails, Ask still answers from breaks and questions, with no error.
  const p3 = await (await browser.newContext({ serviceWorkers: "block" })).newPage();
  p3.on("pageerror", (e) => errs.push(e.message));
  await p3.route("**/tools.json", (route) => route.abort());
  await p3.goto(base + "ask/", { waitUntil: "load" });
  await p3.waitForFunction(() => TB.ask.toolsReady, null, { timeout: 5000 }).catch(() => bad.push("toolsReady not set after a failed fetch"));
  const r3 = await p3.evaluate(() => { const r = TB.ask.answer("is hra tax free"); return { qa: r.qa && r.qa.id, br: r.breaks.length, tl: r.tools.length }; });
  ok(r3.qa && r3.br >= 1 && r3.tl === 0, "Ask without tools.json: " + JSON.stringify(r3));
  ok(!errs.length, "page errors: " + errs.join(" | "));
  await browser.close(); srv.close();
  if (bad.length) { console.log("FAIL slim_pages\n  " + bad.join("\n  ")); process.exit(1); }
  console.log("slim_pages: ok (calculators " + hubB + " B, ask " + askB + " B; hub search matches " + Object.keys(BEFORE).length + " queries; favourites, recents; Ask tool links load late and offline-safe)");
})();

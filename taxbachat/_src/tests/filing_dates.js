// Filing-season wording for tax year 2026-27 that scripts draw: on 20 July 2027 it reads as upcoming; from 1 August the
// filing guide, salary simulator, deduction advisor and first-job calculator say the due date has passed (a late return
// until 31 December 2027) while business pages still show 31 August as upcoming; from 1 September the business wording
// is past too.   node taxbachat/_src/tests/filing_dates.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const LATE = "can still file a late return until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh";

// [page, function run in the page returning text, { clock day: [must contain, ...], "!day": [must not contain] }]
const CHECKS = [
  ["pre-filing-checklist/", "JSON.stringify(TB.fguide.list({ sal: true }))", {
    "2027-07-20": ["File by 31 July 2027", "It is due on 31 July 2027."],
    "2027-08-05": ["File a late return by 31 December 2027", "The due date has passed. You " + LATE],
    "!2027-08-05": ["File by 31 July 2027"] }],
  ["pre-filing-checklist/", "JSON.stringify(TB.fguide.list({ biz: true }))", {
    "2027-07-20": ["File by 31 August 2027"], "2027-08-05": ["File by 31 August 2027"],
    "2027-09-05": ["File by 31 October 2027 with a tax audit, or late by 31 December 2027", "The 31 August 2027 due date has passed"],
    "2027-11-05": ["File a late return by 31 December 2027", "The due date has passed. You " + LATE] }],
  ["which-itr-form/", "JSON.stringify(TB.fguide.itr({ rs: 'res' }))", {
    "2027-03-20": ["which aren’t out yet"], "2027-04-02": ["check the e-filing portal for the forms for 2026-27"], "!2027-04-02": ["aren’t out yet"] }],
  ["salary-simulator/?salary=1500000&rent=600000&home=200000&prin=150000", "document.getElementById('shint').innerText", {
    "2027-07-20": ["choose it when you file by 31 July 2027"],
    "2027-08-05": ["The due date, 31 July 2027, has passed; a late return is taxed in the new regime."], "!2027-08-05": ["when you file by"] }],
  ["missing-tax-benefits/", "(function(){var v=TB.T.read(document.getElementById('tf'));v.salary=1800000;v.asof=TB.todayIST();v._given.salary=v._given.asof=true;return JSON.stringify(TB.calc['missing-tax-benefits'](v));})()", {
    "2027-07-20": ["Your 2026-27 return is due"], "2027-08-05": ["Your 2026-27 return was due on 31 July 2027", "A late return is possible until 31 December 2027"] }],
  ["first-job-tax-calculator/", "(function(){var v=TB.T.read(document.getElementById('tf'));v.month='3';v.ctc=1500000;v._given.ctc=true;return JSON.stringify(TB.calc['first-job-tax-calculator'](v));})()", {
    "2027-07-20": ["by 31 July 2027"], "2027-08-05": ["The due date, 31 July 2027, has passed"] }],
  ["freelancer-tax-calculator/", "(function(){var v=TB.T.read(document.getElementById('tf'));v.ind=2700000;v._given.ind=true;return JSON.stringify(TB.calc['freelancer-tax-calculator'](v));})()", {
    "2027-07-20": ["31 August 2027"], "2027-08-05": ["by 31 August 2027"], "!2027-08-05": ["due date has passed"],
    "2027-09-05": ["the due date has passed", "a late return is possible until 31 December 2027"] }],
  ["tax-audit-checker/", "(function(){var v=TB.T.read(document.getElementById('tf'));v.kind='biz';v.turn=5000000;v._given.kind=v._given.turn=true;return JSON.stringify(TB.calc['tax-audit-checker'](v));})()", {
    "2027-08-05": ["Return due", "is due by 31 August 2027"], "2027-09-05": ["Return was due", "was due by 31 August 2027"] }],
  ["presumptive-tax-calculator/", "(function(){var v=TB.T.read(document.getElementById('tf'));return JSON.stringify(TB.calc['presumptive-tax-calculator'](v));})()", {}],
  ["fo-tax-calculator/", "(function(){var v=TB.T.read(document.getElementById('tf'));return JSON.stringify(TB.calc['fo-tax-calculator'](v));})()", {}],
  ["advance-tax-calculator/", "(function(){var v=TB.T.read(document.getElementById('tf'));return JSON.stringify(TB.calc['advance-tax-calculator'](v));})()", {}],
  ["march-tax-saver/", "(function(){var v=TB.T.read(document.getElementById('tf'));v.sal=1500000;v._given.sal=true;return JSON.stringify(TB.calc['march-tax-saver'](v));})()", { "2027-07-20": ["usually due 31 July 2027"], "2027-08-05": ["late return is possible until 31 December 2027"] }],
  ["two-employers-tax-calculator/", "document.querySelector('main').innerText", {}]
];
const DAYS = ["2027-03-20", "2027-04-02", "2027-07-20", "2027-08-05", "2027-09-05", "2027-11-05"];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  for (const day of DAYS) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    for (const [rel, js, want] of CHECKS) {
      const page = await ctx.newPage(), errs = [], tag = `${day}/${rel}`;
      await page.clock.setFixedTime(new Date(day + "T12:00:00+05:30"));
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("console", (m) => { if (m.type() === "error") errs.push("console: " + m.text()); });
      await page.goto(base + rel, { waitUntil: "load" });
      await page.waitForTimeout(50);
      let text = "";
      try { text = String(await page.evaluate(js)); } catch (e) { errs.push("eval: " + e.message.split("\n")[0]); }
      text = text.replace(/\\"/g, '"').replace(/<[^>]+>/g, "");
      if (/(^|[^\d])-\d+ days?\b/.test(text)) errs.push("negative day count");
      for (const t of want[day] || []) { n++; if (!text.includes(t)) errs.push(`missing "${t}"`); }
      for (const t of want["!" + day] || []) { n++; if (text.includes(t)) errs.push(`still shows "${t}"`); }
      if (errs.length) bad(tag + ": " + errs.join("; "));
      await page.close();
    }
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " failures" : `filing dates: all checks passed (${n} wording checks on ${DAYS.length} days)`);
  process.exit(fail ? 1 : 0);
})();

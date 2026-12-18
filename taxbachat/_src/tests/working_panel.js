// "How we worked it out" on the high-traffic calculators: for each input set the panel is shown, starts closed, opens
// from the keyboard, and its last step's amount is the headline figure.   node taxbachat/_src/tests/working_panel.js
// Build first (python3 taxbachat/_src/build.py). The Hindi pages run the same inputs (their figures are the English ones).
const { chromium } = require("playwright");
const serve = require("./serve");

const CASES = {
  "income-tax-calculator": ["salary=1800000&hraex=120000&pt=2500&home=200000&fd=40000&c80=150000&d80=25000&tds=140000",
    "salary=1275000", "salary=900000&tds=100000", "salary=3000000&c80=150000&home=200000", "salary=2500000&age=82&oth=100000&c80=150000&d80=50000"],
  "old-vs-new": ["salary=1800000", "salary=600000", "salary=5500000",
    "gross=1275000&basic=500000&hra=200000&rent=300000&c80=150000", "gross=1500000&basic=600000&c80=150000&nps1b=60000&home=200000&d80=25000"],
  "hra-calculator": ["basic=600000&hra=300000&rent=360000&city=metro&salary=1500000", "basic=600000&hra=300000&rent=200000",
    "basic=500000&da=50000&hra=250000&rent=300000&months=10", "basic=600000&hra=240000&rent=300000&city=other&salary=1200000",
    "basic=500000&hra=0&rent=240000&salary=1200000"],
  "gratuity-calculator": ["sector=cov&how=norm&joined=2016-01-01&left=2026-12-31&basic=60000&total=100000&rule50=1&sal=2000000&regime=new&age=35",
    "sector=cov&how=norm&joined=2010-04-01&left=2026-09-30&basic=150000&sal=3000000", "sector=not&how=norm&joined=2015-06-01&left=2026-06-30&basic=50000&recv=400000",
    "how=working&recv=500000&sal=1500000", "sector=govt&how=norm&joined=2000-01-01&left=2026-01-31&recv=2500000"],
  "advance-tax-calculator": ["tax=250000&tds=100000&p1=22500", "how=inc&salary=1800000", "tax=400000&tds=50000&p1=0&p2=20000",
    "how=inc&age=70&other=1500000&bt=yes", "tax=120000&tds=20000&p1=18000&p2=30000"],
  "refund-estimator": ["yr=2025-26&tax=85000&tds=110000&filed=on&rdate=2026-10-01", "yr=2025-26&tax=85000&tds=60000",
    "yr=2025-26&tax=100000&tds=105000&rdate=2026-09-01", "yr=2025-26&sal=1500000&tds=150000", "yr=2026-27&tax=50000&tds=40000&adv=30000"]
};
const HINDI = ["income-tax-calculator", "old-vs-new", "hra-calculator", "advance-tax-calculator"];
// The headline's figure: the first rupee amount in the verdict, "nil" as 0.
const figure = (s) => { const m = s.match(/−?₹[\d,]+/); return m ? Number(m[0].replace(/[₹,]/g, "").replace("−", "-")) : /\bnil\b|शून्य/.test(s) ? 0 : null; };

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let n = 0, fail = 0;
  for (const [slug, qs] of Object.entries(CASES)) {
    for (const rel of [slug + "/"].concat(HINDI.includes(slug) ? ["hi/" + slug + "/"] : [])) {
      for (const q of qs) {
        n++;
        const p = await browser.newPage();
        const errs = [];
        p.on("pageerror", (e) => errs.push(e.message));
        await p.goto(base + rel + "?" + q);
        await p.waitForTimeout(300);
        const o = await p.evaluate(() => {
          const w = document.querySelector("details.work"), v = document.querySelector("#tv, #verdict");
          const li = w ? [...w.querySelectorAll("li")] : [], last = li[li.length - 1], em = last && last.querySelector("em");
          return { has: !!w, hidden: w ? w.hidden : true, open: w ? w.open : false, steps: li.length,
            verdict: v ? v.textContent : "", last: em ? em.textContent : "" };
        });
        const bad = [];
        if (errs.length) bad.push("script errors: " + errs.join("; "));
        if (!o.has || o.hidden) bad.push("no working panel shown");
        else {
          if (o.open) bad.push("the panel starts open");
          const h = figure(o.verdict), l = figure(o.last);
          if (h === null) bad.push("no figure in the headline: " + o.verdict);
          else if (h !== l) bad.push("last step " + o.last + " is not the headline figure (" + o.verdict + ")");
          // Keyboard: focus the summary and press Enter to open it.
          await p.focus("details.work summary");
          await p.keyboard.press("Enter");
          if (!(await p.evaluate(() => document.querySelector("details.work").open))) bad.push("Enter on the summary does not open it");
        }
        if (bad.length) { fail++; console.log("FAIL " + rel + "?" + q + "\n  " + bad.join("\n  ")); }
        await p.close();
      }
    }
  }
  await browser.close(); srv.close();
  console.log(n + " input sets checked, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();

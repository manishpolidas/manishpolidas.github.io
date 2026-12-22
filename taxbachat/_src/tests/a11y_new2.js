// WCAG 2.1 AA checks (the same ones as tests/a11y_new.js: names and labels, headings, live regions, Tab order and focus
// rings, contrast in all 4 looks light and dark, reflow at 640px and 320px, reduced motion) on the newer calculators:
// donation-deduction-calculator, special-allowances-calculator, post-office-mis-calculator and cash-rules-checker,
// each opened with its example values and the "How we worked it out" panel open.
// Then their print summary: before printing, the page gains the date, the inputs as a list (with the example's figures)
// and the "information, not advice" footer; after printing they are gone.
//   node taxbachat/_src/tests/a11y_new2.js       (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const { main } = require("./a11y_new");

const DEC = "2026-12-22T12:00:00+05:30";
const CASES = [
  { name: "donation", rel: "donation-deduction-calculator/", when: DEC, scope: "main", work: true,
    q: "reg=old&gti=1200000&oded=150000&age=40&ty_1=full&am_1=25000&md_1=bank&ty_2=half&am_2=150000&md_2=bank&ty_3=half&am_3=5000&md_3=cash" },
  { name: "special-allowances", rel: "special-allowances-calculator/", when: DEC, scope: "main", work: true,
    q: "regime=old&ty_1=ha3&am_1=35000&mo_1=12&basic=80000&salary=1800000" },
  { name: "pomis", rel: "post-office-mis-calculator/", when: DEC, scope: "main", work: true,
    q: "amt=900000&acct=1&sen=n&regime=new&salary=0&oinc=1500000" },
  { name: "cash-rules", rel: "cash-rules-checker/", when: DEC, scope: "main", work: true,
    q: "kind=recv&amt_1=100000&d_1=2027-02-10&amt_2=150000&d_2=2027-02-12&event=true" },
];
// the figure each page's printed inputs list must show
const PRINT = { donation: "12,00,000", "special-allowances": "18,00,000", pomis: "9,00,000", "cash-rules": "1,50,000" };

async function printCheck() {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const ok = (c, m) => { n++; if (!c) { fail++; console.log("FAIL " + m); } };
  for (const c of CASES) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    const page = await ctx.newPage(), errs = [], tag = "print " + c.name;
    page.on("pageerror", (e) => errs.push(e.message));
    await page.clock.setFixedTime(new Date(c.when));
    await page.goto(base + c.rel + "?" + c.q, { waitUntil: "load" });
    await page.waitForTimeout(300);
    ok(await page.isVisible("#tprint"), tag + ": print button not shown");
    ok(!(await page.isDisabled("#tprint")), tag + ": print button disabled with a result");
    await page.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
    await page.emulateMedia({ media: "print" });
    const r = await page.evaluate(() => {
      const vis = (q) => { const e = document.querySelector(q); return !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden"; };
      const l = document.querySelector(".tps-in");
      return { list: l ? l.innerText : "", listVis: vis(".tps-in"), date: vis(".tps-h"), out: vis("#tout"),
        disc: (document.querySelector(".tps-f") || {}).innerText || "" };
    });
    ok(r.listVis && r.list.indexOf(PRINT[c.name]) >= 0, tag + ": inputs list lacks " + PRINT[c.name] + " (" + r.list.slice(0, 120) + ")");
    ok(r.date, tag + ": date printed not shown");
    ok(r.out, tag + ": result not visible");
    ok(/Information, not advice\. Not an official computation or form\./.test(r.disc), tag + ": footer disclaimer missing (" + r.disc + ")");
    await page.emulateMedia({ media: "screen" });
    await page.evaluate(() => window.dispatchEvent(new Event("afterprint")));
    ok(!(await page.evaluate(() => document.querySelectorAll(".tps").length)), tag + ": print blocks left after printing");
    ok(!errs.length, tag + ": page errors " + errs.join(" | "));
    await ctx.close();
  }
  await browser.close(); srv.close();
  if (!fail) console.log("a11y_new2 print: " + n + " checks passed");
  return fail;
}

(async () => {
  const pf = await printCheck();
  const af = await main(CASES, "a11y_new2");
  process.exit(pf || af ? 1 : 0);
})();

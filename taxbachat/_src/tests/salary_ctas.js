// Salary pages: the "Compare old and new regime" button sits under the lede, opens old vs new with the salary filled,
// and the button and tool links follow the mini calculator's salary.   node taxbachat/_src/tests/salary_ctas.js   (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const CASES = [["income-tax-on-15-lakh-salary", 1500000, "15,00,000", "₹15 lakh"], ["income-tax-on-12-75-lakh-salary", 1275000, "12,75,000", "₹12.75 lakh"],
  ["income-tax-on-1-crore-salary", 10000000, "1,00,00,000", "₹1 crore"]];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, checks = 0;
  const ok = (c, m) => { checks++; if (!c) { fail++; console.log("FAIL " + m); } };
  for (const [rel, s, shown, lab] of CASES) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.goto(base + rel + "/");
    const cta = page.locator("#spg-cmp");
    ok(await cta.isVisible(), rel + ": CTA not visible");
    const box = await cta.boundingBox();
    ok(box && box.y + box.height <= 700, rel + ": CTA ends at " + (box && box.y + box.height) + "px");
    ok((await cta.textContent()) === "Compare old and new regime at " + lab, rel + ": CTA text " + (await cta.textContent()));
    ok((await cta.getAttribute("class")) === "btn", rel + ": CTA class");
    ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), rel + ": horizontal scroll");
    const hrefs = await page.$$eval("a[data-spg-q]", (as) => as.map((a) => a.getAttribute("href")));
    ok(hrefs.length === 4 && hrefs.every((h) => h.endsWith("?salary=" + s)), rel + ": links " + hrefs.join(" "));
    await page.fill("#spg-sal", "18,00,000");
    const h2 = await page.$$eval("a[data-spg-q]", (as) => as.map((a) => a.getAttribute("href")));
    ok(h2.every((h) => h.endsWith("?salary=1800000")), rel + ": after change " + h2.join(" "));
    ok((await cta.textContent()) === "Compare old and new regime at ₹18 lakh", rel + ": CTA text after change");
    await page.fill("#spg-sal", shown);
    await Promise.all([page.waitForURL(/old-vs-new\/\?salary=/), cta.click()]);
    await page.waitForFunction(() => document.getElementById("gross").value !== "");
    ok((await page.inputValue("#gross")) === shown, rel + ": #gross shows " + (await page.inputValue("#gross")));
    const v = (await page.textContent("#verdict")).trim();
    ok(v && !/Enter your salary/.test(v), rel + ": verdict " + v);
    ok(errs.length === 0, rel + ": " + errs.join("; "));
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " of " + checks + " checks failed" : "salary CTAs: " + checks + " checks passed");
  process.exit(fail ? 1 : 0);
})();

// "What next" links under a calculator's result (build.py next_links, tools.js paint): hidden while there is no
// result, shown once there is one, every link resolves, shown once only; the Hindi HRA and income tax pages have the heading in Hindi,
// and a tool with its own next steps gets no second block.
//   node taxbachat/_src/tests/next_links.js   (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const TOOLS = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
const EX = Object.fromEntries(TOOLS.map((t) => [t.slug, t.example || {}]));
const CASES = ["gratuity-calculator", "leave-encashment-calculator", "epf-calculator", "ppf-calculator", "nps-calculator",
  "hra-calculator", "home-loan-tax-calculator", "hi/hra-calculator",
  "in-hand-salary-calculator", "presumptive-tax-calculator", "full-and-final-settlement-calculator", "hi/income-tax-calculator"];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, checks = 0;
  const ok = (c, m) => { checks++; if (!c) { fail++; console.log("FAIL " + m); } };
  for (const rel of CASES) {
    const slug = rel.replace(/^hi\//, "");
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.goto(base + rel + "/");
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.waitForTimeout(400);
    ok(await page.locator("#tnext").count() === 1, rel + ": no What next block");
    ok(await page.locator("#tcopy").isDisabled(), rel + ": a result on an empty form");
    ok(!(await page.locator("#tnext").isVisible()), rel + ": links visible with no result");
    await page.goto(base + rel + "/?" + new URLSearchParams(EX[slug]).toString());
    await page.locator("#tnext").waitFor({ state: "visible", timeout: 5000 }).catch(() => {});
    ok(await page.locator("#tnext").isVisible(), rel + ": links hidden with a result");
    ok(await page.locator("#tout .nx:visible").count() === 1, rel + ": next steps shown more than once");
    const head = (await page.textContent("#tnext b")) || "";
    ok(rel.startsWith("hi/") ? head === "आगे क्या:" : head === "What next:", rel + ": heading " + head);
    const hrefs = await page.$$eval("#tnext a", (as) => as.map((a) => a.getAttribute("href")));
    ok(hrefs.length >= 2 && new Set(hrefs).size === hrefs.length, rel + ": hrefs " + hrefs.join(" "));
    for (const h of hrefs) {
      ok(!h.includes(slug + "/"), rel + ": links to itself");
      const r = await page.request.get(new URL(h, page.url()).href); ok(r.ok(), rel + ": " + h + " gives " + r.status());
    }
    ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), rel + ": horizontal scroll at 390px");
    ok(errs.length === 0, rel + ": " + errs.join("; "));
    await ctx.close();
  }
  // Tools that render their own next steps, or name none, get no generic block.
  const page = await browser.newPage();
  for (const rel of ["share-capital-gains-calculator", "interest-234-calculator"]) {
    await page.goto(base + rel + "/");
    ok(await page.locator("#tnext").count() === 0, rel + ": has a What next block");
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " of " + checks + " checks failed" : "what next links: " + checks + " checks passed");
  process.exit(fail ? 1 : 0);
})();

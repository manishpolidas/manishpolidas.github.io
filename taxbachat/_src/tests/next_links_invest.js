// "What next" links on the capital gains and investment calculators (build.py next_links, tools.js paint): hidden
// with no result, shown once after a result, every link resolves, no duplicate links; the share and mutual fund
// calculators keep their own next steps and get no second block.
//   node taxbachat/_src/tests/next_links_invest.js   (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const TOOLS = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
const EX = Object.fromEntries(TOOLS.map((t) => [t.slug, t.example || {}]));
const CASES = ["sip-capital-gains-calculator", "property-capital-gains-calculator", "gold-tax-calculator",
  "crypto-tax-calculator", "rsu-tax-calculator"];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, checks = 0;
  const ok = (c, m) => { checks++; if (!c) { fail++; console.log("FAIL " + m); } };
  for (const slug of CASES) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.goto(base + slug + "/");
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.waitForTimeout(400);
    ok(await page.locator("#tnext").count() === 1, slug + ": no What next block");
    ok(!(await page.locator("#tnext").isVisible()), slug + ": links visible with no result");
    await page.goto(base + slug + "/?" + new URLSearchParams(EX[slug]).toString());
    await page.locator("#tnext").waitFor({ state: "visible", timeout: 5000 }).catch(() => {});
    ok(await page.locator("#tnext").isVisible(), slug + ": links hidden with a result");
    ok(await page.locator("#tout .nx:visible").count() === 1, slug + ": next steps shown more than once");
    const hrefs = await page.$$eval("#tnext a", (as) => as.map((a) => a.getAttribute("href")));
    ok(hrefs.length >= 2 && new Set(hrefs).size === hrefs.length, slug + ": hrefs " + hrefs.join(" "));
    for (const h of hrefs) {
      ok(!h.includes(slug + "/"), slug + ": links to itself");
      const r = await page.request.get(new URL(h, page.url()).href); ok(r.ok(), slug + ": " + h + " gives " + r.status());
    }
    ok(errs.length === 0, slug + ": " + errs.join("; "));
    await ctx.close();
  }
  const page = await browser.newPage();
  for (const rel of ["share-capital-gains-calculator", "mutual-fund-tax-calculator"]) {
    await page.goto(base + rel + "/");
    ok(await page.locator("#tnext").count() === 0, rel + ": has a second What next block");
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " of " + checks + " checks failed" : "what next links (investments): " + checks + " checks passed");
  process.exit(fail ? 1 : 0);
})();

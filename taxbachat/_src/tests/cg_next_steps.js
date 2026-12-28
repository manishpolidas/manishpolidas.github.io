// Share and mutual fund capital gains calculators: the first "how" choice has a clear label and a hint for each option,
// and a result with a gain or loss shows next-step links that resolve; with no result they are hidden.
//   node taxbachat/_src/tests/cg_next_steps.js   (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const CASES = [
  ["share-capital-gains-calculator", { bd_1: "2024-01-10", sd_1: "2026-06-10", qt_1: "100", bp_1: "100", sp_1: "250" }],
  ["mutual-fund-tax-calculator", { bd_1: "2024-01-10", sd_1: "2026-06-10", ci_1: "1,00,000", rv_1: "1,50,000" }]];
const SHARED = ["advance-tax-calculator", "which-itr-form", "capital-gains-statement-analyser"];
// The mutual fund calculator adds one link of its own after the shared three (round 60: the SWP tax calculator).
const MORE = { "mutual-fund-tax-calculator": ["swp-tax-calculator"] };

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, checks = 0;
  const ok = (c, m) => { checks++; if (!c) { fail++; console.log("FAIL " + m); } };
  for (const [rel, fill] of CASES) {
    const SLUGS = SHARED.concat(MORE[rel] || []);
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.goto(base + rel + "/");
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    const lab = (await page.textContent('label[for="how"]')) || "";
    ok(/Did you buy the .+, or inherit them\?/.test(lab), rel + ": label " + lab);
    const hint = page.locator('label[for="how"] small');
    // round-106: "How you got them" is folded; its summary names inheritance and gifts, and opening it shows the hint.
    const fold = page.locator("details:has(#how) > summary");
    ok(/Inherited, a gift\?/.test((await fold.textContent()) || "") && (await fold.isVisible()), rel + ": the fold does not name inheritance");
    await fold.click();
    ok(await hint.isVisible(), rel + ": hint not visible");
    const ht = (await hint.textContent()) || "";
    ok(/Bought them/.test(ht) && /Inherited, or got by gift or will/.test(ht), rel + ": hint " + ht);
    // Empty: clear every row field, so there is no result.
    await page.$$eval("#tform input, form input", (els) => els.forEach((e) => { if (/_\d+$/.test(e.id)) { e.value = ""; e.dispatchEvent(new Event("input", { bubbles: true })); } }));
    await page.waitForTimeout(400);
    ok(!(await page.locator("#cg-next").isVisible()), rel + ": links visible with no result");
    for (const [k, val] of Object.entries(fill)) await page.fill("#" + k, val);
    await page.locator("#cg-next").waitFor({ state: "visible", timeout: 5000 }).catch(() => {});
    ok(await page.locator("#cg-next").isVisible(), rel + ": links hidden with a gain");
    const hrefs = await page.$$eval("#cg-next a", (as) => as.map((a) => a.getAttribute("href")));
    ok(hrefs.length === SLUGS.length && SLUGS.every((s, i) => hrefs[i] === "../" + s + "/"), rel + ": hrefs " + hrefs.join(" "));
    SLUGS.forEach((s) => ok(fs.existsSync(path.join(SITE, s, "index.html")), rel + ": " + s + " does not exist"));
    for (const h of hrefs) { const r = await page.request.get(new URL(h, page.url()).href); ok(r.ok(), rel + ": " + h + " gives " + r.status()); }
    ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), rel + ": horizontal scroll at 390px");
    ok(errs.length === 0, rel + ": " + errs.join("; "));
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " of " + checks + " checks failed" : "capital gains next steps: " + checks + " checks passed");
  process.exit(fail ? 1 : 0);
})();

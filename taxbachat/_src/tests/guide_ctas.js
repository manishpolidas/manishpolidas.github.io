// Guides link to their own calculator near the top; the HRA calculator's sample numbers fill the form and show a result.
//   node taxbachat/_src/tests/guide_ctas.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const GUIDES = [["hra-exemption", "hra-calculator"], ["gratuity", "gratuity-calculator"],
  ["leave-encashment", "leave-encashment-calculator"], ["home-loan-interest-24b", "home-loan-tax-calculator"]];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 844 } });
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  for (const [g, t] of GUIDES) {
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.goto(base + g + "/", { waitUntil: "load" });
    const top = await page.evaluate((href) => {
      const a = [...document.querySelectorAll("main a")].find((x) => x.getAttribute("href") === href && !x.closest("nav,header"));
      return a ? a.getBoundingClientRect().top + scrollY : null;
    }, "/taxbachat/" + t + "/");
    if (top == null) errs.push("no body link to " + t);
    else if (g === "hra-exemption" && top > 900) errs.push(`link to ${t} at ${Math.round(top)}px, below 900px`);
    if (errs.length) bad(g + ": " + errs.join("; "));
    await page.close();
  }
  const page = await ctx.newPage(), errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(base + "hra-calculator/", { waitUntil: "load" });
  await page.click("text=Try sample numbers");
  await page.waitForLoadState("load");
  await page.waitForTimeout(600);
  const r = await page.evaluate(() => ({
    basic: document.getElementById("basic").value, rent: document.getElementById("rent").value,
    note: (document.getElementById("tlinknote") || {}).textContent || "",
    out: ((document.getElementById("tv") || {}).textContent || "").trim()
  }));
  if (!/600/.test(r.basic.replace(/\D/g, ""))) errs.push("basic not filled: " + r.basic);
  if (!/360/.test(r.rent.replace(/\D/g, ""))) errs.push("rent not filled: " + r.rent);
  if (!/Sample numbers/.test(r.note)) errs.push("no sample label");
  if (!r.out) errs.push("no result");
  if (errs.length) bad("hra-calculator sample: " + errs.join("; "));
  await browser.close();
  srv.close();
  console.log(fail ? `${fail} failed` : `guide_ctas: ${GUIDES.length} guides link to their calculator; HRA sample numbers work`);
  process.exit(fail ? 1 : 0);
})();

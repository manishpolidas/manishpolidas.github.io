// Accessibility: calculator results are a polite live region (role=status), calculator pages carry a "Skip to
// calculator" link to the form, keyboard focus shows an outline on a button and an input in every look, and with
// reduced motion asked for, transitions take no time. No page errors.
//   node taxbachat/_src/tests/a11y_results.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const PAGES = ["old-vs-new/", "salary-simulator/", "advance-tax-calculator/", "hra-calculator/", "gratuity-calculator/",
  "which-itr-form/", "vehicle-loan-emi-calculator/", "winnings-tax-calculator/", "what-changed-for-me/", "hi/old-vs-new/"];
const LOOKS = ["classic", "calm", "editorial", "soft"];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const open = async (ctx, rel, errs) => {
    const page = await ctx.newPage();
    page.on("pageerror", (e) => errs.push(e.message));
    const r = await page.goto(base + rel, { waitUntil: "load" });
    await page.waitForTimeout(150);
    return { page, ok: r && r.ok() };
  };
  // 1. live result region + skip link on 10 calculator pages
  {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    for (const rel of PAGES) {
      const errs = [];
      const { page, ok } = await open(ctx, rel, errs);
      if (!ok) { bad(rel + ": page missing"); await page.close(); continue; }
      n++;
      const r = await page.evaluate(() => {
        const o = document.querySelector(".calc .out");
        const s = document.querySelector("a.skip-calc"), f = s && document.querySelector(s.getAttribute("href"));
        return { role: o && o.getAttribute("role"), live: o && o.getAttribute("aria-live"), skip: !!(f && f.matches("main .calc form")) };
      });
      if (r.role !== "status" || r.live !== "polite") bad(rel + ": result region role=" + r.role + " aria-live=" + r.live);
      if (!r.skip) bad(rel + ": no Skip to calculator link to the form");
      if (errs.length) bad(rel + ": page errors " + errs.join(" | "));
      await page.close();
    }
    await ctx.close();
  }
  // 2. focus outline on a button and an input in each look (light and dark)
  for (const skin of LOOKS) for (const theme of ["light", "dark"]) {
    const ctx = await browser.newContext({ serviceWorkers: "block", colorScheme: theme });
    await ctx.addInitScript((k) => { try { if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
    const errs = [];
    const { page } = await open(ctx, "advance-tax-calculator/", errs);
    n++;
    for (const sel of ["main .calc form input:not([type=hidden]):not([type=checkbox]):not([type=radio])", "main .calc button:not([hidden])", ".seg button"]) {
      const el = page.locator(sel).first();
      if (!(await el.count())) { if (sel !== ".seg button") bad(skin + "/" + theme + ": no " + sel); continue; }
      await page.keyboard.press("Tab"); // keyboard modality, so :focus-visible applies to buttons
      await el.focus();
      const st = await el.evaluate((e) => { const c = getComputedStyle(e); return { s: c.outlineStyle, w: parseFloat(c.outlineWidth), fv: e.matches(":focus-visible") }; });
      if (!st.fv || st.s === "none" || !(st.w > 0)) bad(skin + "/" + theme + " " + sel + ": outline " + JSON.stringify(st));
    }
    const sk = await page.evaluate(() => document.documentElement.getAttribute("data-skin") || "classic");
    if (sk !== skin) bad(skin + ": look not applied (" + sk + ")");
    if (errs.length) bad(skin + ": page errors " + errs.join(" | "));
    await ctx.close();
  }
  // 3. reduced motion: transitions take 0s
  {
    const ctx = await browser.newContext({ serviceWorkers: "block", reducedMotion: "reduce" });
    const errs = [];
    const { page } = await open(ctx, "advance-tax-calculator/", errs);
    n++;
    const d = await page.evaluate(() => [...document.querySelectorAll("main a, main button, .btn, header a")].slice(0, 40)
      .map((e) => getComputedStyle(e).transitionDuration).filter((t) => t.split(",").some((x) => parseFloat(x) > 0)));
    if (d.length) bad("reduced motion: transition-duration still " + d.slice(0, 3).join(" / "));
    const a = await page.evaluate(() => getComputedStyle(document.querySelector("main button, main a")).transitionDuration);
    if (a.split(",").some((x) => parseFloat(x) !== 0)) bad("reduced motion: sample element " + a);
    if (errs.length) bad("reduced motion: page errors " + errs.join(" | "));
    await ctx.close();
  }
  await browser.close();
  srv.close();
  console.log((fail ? "FAIL" : "OK") + " a11y_results: " + n + " checks, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();

// Looks (skins): every look x light/dark on key pages at desktop and phone width.
// Checks no script errors, no outside requests, no sideways scrolling, data-skin set, the picker changes and keeps the look.
//   node taxbachat/_src/tests/skins.js      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const SKINS = ["classic", "calm", "editorial", "soft"];
const PAGES = ["", "calculators/", "income-tax-calculator/", "hi/income-tax-calculator/", "family-return-tracker/", "tds-deductor-ledger/"];

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const pages = PAGES.filter((p) => !p || fs.existsSync(path.join(SITE, p, "index.html")));
  for (const [vw, vh, mobile] of [[1280, 900, false], [390, 844, true]]) {
    for (const scheme of ["light", "dark"]) {
      for (const skin of SKINS) {
        const ctx = await browser.newContext({ viewport: { width: vw, height: vh }, isMobile: mobile, hasTouch: mobile, colorScheme: scheme, serviceWorkers: "block" });
        await ctx.addInitScript((k) => { try { if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
        for (const rel of pages) {
          const page = await ctx.newPage(), errs = [], tag = `${skin}/${scheme}/${vw}/${rel || "home"}`;
          page.on("pageerror", (e) => errs.push(e.message));
          page.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
          page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
          const res = await page.goto(base + rel, { waitUntil: "load" });
          await page.waitForTimeout(150);
          // seo-perf PX9: the picker's radios are ticked by assets/site-extra.js, loaded once the page is idle
          await page.waitForFunction(() => window.TB && TB.x, null, { timeout: 5000 }).catch(() => errs.push("site-extra.js never loaded"));
          n++;
          if (!res || res.status() !== 200) errs.push("status " + (res && res.status()));
          const info = await page.evaluate(() => ({
            skin: document.documentElement.getAttribute("data-skin"), W: document.documentElement.clientWidth,
            sw: document.documentElement.scrollWidth, chk: (document.querySelector('#look input:checked') || {}).value
          }));
          if ((info.skin || "classic") !== skin) errs.push("data-skin is " + info.skin);
          if (skin === "classic" && info.skin !== null) errs.push("classic must have no data-skin");
          if (info.chk !== skin) errs.push("picker shows " + info.chk);
          if (info.sw > info.W + 1) errs.push(`sideways scroll ${info.sw}>${info.W}`);
          if (errs.length) bad(tag + ": " + errs.slice(0, 3).join("; "));
          await page.close();
        }
        await ctx.close();
      }
    }
  }
  // Classic keeps today's colours.
  {
    const ctx = await browser.newContext({ colorScheme: "light", serviceWorkers: "block" }), p = await ctx.newPage();
    await p.goto(base, { waitUntil: "load" });
    const v = await p.evaluate(() => { const s = getComputedStyle(document.documentElement); return [s.getPropertyValue("--acc").trim(), s.getPropertyValue("--bg").trim()]; });
    if (v[0] !== "#FF4A00" || v[1] !== "#E4E6E9") bad("classic light vars " + v);
    await ctx.close();
    const c2 = await browser.newContext({ colorScheme: "dark", serviceWorkers: "block" }), p2 = await c2.newPage();
    await p2.goto(base, { waitUntil: "load" });
    const w = await p2.evaluate(() => { const s = getComputedStyle(document.documentElement); return [s.getPropertyValue("--acc").trim(), s.getPropertyValue("--bg").trim()]; });
    if (w[0] !== "#FF5A1F" || w[1] !== "#121417") bad("classic dark vars " + w);
    await c2.close();
  }
  // The picker: choose a look, it applies at once, survives a reload and Escape closes the menu.
  for (const [vw, mobile] of [[1280, false], [390, true]]) {
    const ctx = await browser.newContext({ viewport: { width: vw, height: 844 }, isMobile: mobile, hasTouch: mobile, serviceWorkers: "block" }), page = await ctx.newPage();
    await page.goto(base + "calculators/", { waitUntil: "load" });
    for (const skin of ["calm", "editorial", "soft", "classic"]) {
      await page.click("#look summary");
      await page.click(`#look label:has(input[value=${skin}])`);
      let a = await page.evaluate(() => document.documentElement.getAttribute("data-skin"));
      if ((a || "classic") !== skin) bad(`picker ${vw}: wanted ${skin}, got ${a}`);
      await page.reload({ waitUntil: "load" });
      a = await page.evaluate(() => document.documentElement.getAttribute("data-skin"));
      const stored = await page.evaluate(() => localStorage.getItem("tb-skin"));
      if ((a || "classic") !== skin || (skin === "classic" ? stored !== null : stored !== skin)) bad(`persist ${vw}: ${skin} -> ${a}/${stored}`);
    }
    await page.click("#look summary");
    await page.keyboard.press("Escape");
    if (await page.evaluate(() => document.querySelector("#look").open)) bad("Escape did not close the look menu");
    await page.evaluate(() => localStorage.setItem("tb-skin", "bogus"));
    await page.reload({ waitUntil: "load" });
    if (await page.evaluate(() => document.documentElement.hasAttribute("data-skin"))) bad("invalid stored skin must be classic");
    n++;
    await ctx.close();
  }
  // My TaxBachat has the same choice.
  {
    const ctx = await browser.newContext({ serviceWorkers: "block" }), page = await ctx.newPage();
    await page.goto(base + "my/", { waitUntil: "load" });
    await page.click("#my-look label:has(input[value=soft])");
    if ((await page.evaluate(() => document.documentElement.getAttribute("data-skin"))) !== "soft") bad("my page picker");
    if (!(await page.evaluate(() => document.querySelector('#look input[value=soft]').checked))) bad("header picker not in step with my page");
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? `skins: ${fail} failed of ${n} checks` : `skins: ${n} checks pass`);
  process.exit(fail ? 1 : 0);
})();

// The next advance tax date strip on the advance tax guide and calculator: the right date and share for today
// (India time), "passed" after 15 March, near the top on a phone, hidden with scripts off.
//   node taxbachat/_src/tests/advance_tax_next.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const PAGES = ["advance-tax/", "advance-tax-calculator/"];
const CASES = [
  ["2026-12-10T12:00:00+05:30", ["Next advance tax date: 15 December 2026", "75%"]],
  ["2027-01-20T12:00:00+05:30", ["Next advance tax date: 15 March 2027", "100%"]],
  ["2027-03-20T12:00:00+05:30", ["All advance tax dates for 2026-27 have passed"]],
];

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  for (const [when, want] of CASES) {
    const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 844 } });
    for (const rel of PAGES) {
      const page = await ctx.newPage(), errs = [];
      await page.clock.setFixedTime(new Date(when));
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("console", (m) => { if (m.type() === "error") errs.push("console: " + m.text()); });
      page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
      await page.goto(base + rel, { waitUntil: "load" });
      const info = await page.evaluate(() => {
        const c = document.querySelector(".atnext");
        return c && { vis: !c.hidden && c.offsetHeight > 0, top: c.getBoundingClientRect().top, text: c.textContent };
      });
      if (!info || !info.vis) errs.push("strip not visible");
      else {
        for (const w of want) if (!info.text.includes(w)) errs.push(`missing "${w}" in "${info.text}"`);
        if (info.top >= 700) errs.push("strip too low: " + Math.round(info.top));
      }
      if (errs.length) bad(`${when}/${rel}: ` + errs.join("; "));
      await page.close();
    }
    await ctx.close();
  }
  {
    const ctx = await browser.newContext({ javaScriptEnabled: false, serviceWorkers: "block" });
    for (const rel of PAGES) {
      const p = await ctx.newPage();
      await p.goto(base + rel, { waitUntil: "load" });
      if (!(await p.$eval(".atnext", (c) => c.hidden && c.offsetHeight === 0))) bad("no-JS: strip visible on " + rel);
      await p.close();
    }
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " failures" : "advance tax next date: all checks passed");
  process.exit(fail ? 1 : 0);
})();

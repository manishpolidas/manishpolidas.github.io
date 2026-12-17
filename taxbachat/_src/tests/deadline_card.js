// The 31 December deadline card: shown with a countdown before the date, gone after it, hidden with scripts off.
//   node taxbachat/_src/tests/deadline_card.js      (build first)
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const PAGES = ["", "calculators/", "calculators/filing/"];

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  for (const [when, want] of [["2026-12-17T12:00:00+05:30", "14 days left"], ["2026-12-31T23:00:00+05:30", "Today is the last day"], ["2027-01-01T12:00:00+05:30", null]]) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    for (const rel of PAGES) {
      const page = await ctx.newPage(), errs = [], tag = `${when}/${rel || "home"}`;
      await page.clock.setFixedTime(new Date(when));
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
      await page.goto(base + rel, { waitUntil: "load" });
      const info = await page.evaluate(() => {
        const c = document.querySelector(".dlcard");
        return c && { vis: !c.hidden && c.offsetHeight > 0, left: (c.querySelector("[data-left]") || {}).textContent,
          hrefs: [...c.querySelectorAll("a")].map((a) => a.getAttribute("href")) };
      });
      if (want) {
        if (!info || !info.vis) errs.push("card not visible");
        else {
          if (info.left !== want) errs.push(`countdown "${info.left}"`);
          if (info.hrefs.length < 4) errs.push("too few links");
          for (const h of info.hrefs) {
            const f = path.join(SITE, h.replace(/^\/taxbachat\//, ""), "index.html");
            if (!fs.existsSync(f)) errs.push("broken link " + h);
          }
        }
      } else if (info) errs.push("card still in the page");
      if (errs.length) bad(tag + ": " + errs.join("; "));
      await page.close();
    }
    await ctx.close();
  }
  // Scripts off: the card stays hidden.
  {
    const ctx = await browser.newContext({ javaScriptEnabled: false, serviceWorkers: "block" }), p = await ctx.newPage();
    await p.goto(base, { waitUntil: "load" });
    if (!(await p.$eval(".dlcard", (c) => c.hidden && c.offsetHeight === 0))) bad("no-JS: card visible");
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " failures" : "deadline card: all checks passed");
  process.exit(fail ? 1 : 0);
})();

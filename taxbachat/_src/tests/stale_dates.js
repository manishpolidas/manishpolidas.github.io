// Dated wording around 31 December 2026: small-savings rate notes, the belated-return window, FAST-DS and the EV
// road-tax waivers. Before the date the live wording shows; from 1 January 2027 the "these were the rates" and
// "was due to end" notes show.   node taxbachat/_src/tests/stale_dates.js      (build first)
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const RATES = ["ppf-calculator/", "sukanya-samriddhi-calculator/", "scss-calculator/", "nsc-calculator/", "kvp-calculator/",
  "tax-saver-fd-calculator/", "elss-calculator/", "rbi-floating-rate-bonds-calculator/", "goal-savings-calculator/",
  "retirement-corpus-calculator/"];
const ENDS = { "belated-return-2025-26/": "This window has closed", "foreign-tax-credit-on-rsus/": "was due to end on 31 December 2026",
  "states/odisha/": "was due to end on 31 December 2026", "states/telangana/": "was due to end on 31 December 2026" };
const WERE = "These were the rates for October to December 2026";

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  for (const [when, after] of [["2026-12-20T12:00:00+05:30", false], ["2027-01-05T12:00:00+05:30", true]]) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    for (const rel of RATES.concat(Object.keys(ENDS))) {
      const page = await ctx.newPage(), errs = [], tag = `${when.slice(0, 10)}/${rel}`;
      await page.clock.setFixedTime(new Date(when));
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("console", (m) => { if (m.type() === "error") errs.push("console: " + m.text()); });
      await page.goto(base + rel, { waitUntil: "load" });
      const info = await page.evaluate(() => ({
        text: document.querySelector("main").innerText,
        note: !!document.querySelector(".ratenote"),
        js: window.TB.rateNote(),
        ends: [...document.querySelectorAll(".endnote")].map((e) => ({ vis: !e.hidden && e.offsetHeight > 0, text: e.innerText,
          hrefs: [...e.querySelectorAll("a")].map((a) => a.getAttribute("href")) }))
      }));
      if (RATES.includes(rel)) {
        if (!info.note) errs.push("no rate note");
        if (!info.text.includes("Rates are reset every quarter; check the current rate")) errs.push("neutral note missing");
        if (info.text.includes(WERE) !== after) errs.push(after ? "no 'were the rates' note" : "'were the rates' note shown early");
        if (info.js.includes(WERE) !== after) errs.push("TB.rateNote() wrong: " + info.js);
      } else {
        const want = ENDS[rel];
        if (!info.ends.length) errs.push("no end note");
        for (const e of info.ends) {
          if (e.vis !== after) errs.push(after ? "end note hidden" : "end note shown early");
          if (after && !e.text.includes(want)) errs.push(`end note "${e.text}"`);
          for (const h of e.hrefs) if (!fs.existsSync(path.join(SITE, h.replace(/^\/taxbachat\//, ""), "index.html"))) errs.push("broken link " + h);
        }
        if (rel.startsWith("belated") && after && !info.ends.some((e) => e.hrefs.includes("/taxbachat/return-routes-2025-26/"))) errs.push("no routes link");
        if (!rel.startsWith("belated") && !after && !/due to end on 31 December 2026|until 31 December 2026/.test(info.text)) errs.push("live wording missing");
      }
      if (errs.length) bad(tag + ": " + errs.join("; "));
      await page.close();
    }
    await ctx.close();
  }
  // Scripts off: the neutral rate line shows, the dated notes stay hidden.
  {
    const ctx = await browser.newContext({ javaScriptEnabled: false, serviceWorkers: "block" }), p = await ctx.newPage();
    await p.goto(base + "ppf-calculator/", { waitUntil: "load" });
    const t = await p.$eval("main", (m) => m.innerText);
    if (!t.includes("Rates are reset every quarter; check the current rate") || t.includes(WERE)) bad("no-JS: rate note wrong");
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log(fail ? fail + " failures" : "stale dates: all checks passed");
  process.exit(fail ? 1 : 0);
})();

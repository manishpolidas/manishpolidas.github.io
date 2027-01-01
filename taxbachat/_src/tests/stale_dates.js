// Dated wording around 31 December 2026: small-savings rate notes, the belated-return window, FAST-DS and the EV
// road-tax waivers. Before the date the live wording shows; from 1 January 2027 the "these were the rates" and
// "was due to end" notes show. Around 31 March 2027: the home page, menu, 31 March hub, salary simulator and guides
// switch to 2027-28 wording, closing windows say they have closed, and business instalment dates roll on.   node taxbachat/_src/tests/stale_dates.js      (build first)
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const RATES = ["ppf-calculator/", "sukanya-samriddhi-calculator/", "scss-calculator/", "nsc-calculator/", "kvp-calculator/",
  "tax-saver-fd-calculator/", "elss-calculator/", "rbi-floating-rate-bonds-calculator/", "goal-savings-calculator/",
  "retirement-corpus-calculator/"];
const ENDS = { "belated-return-2025-26/": "This window has closed", "foreign-tax-credit-on-rsus/": "was due to end on 31 December 2026",
  "states/odisha/": "was due to end on 31 December 2026", "states/telangana/": "was due to end on 31 December 2026" };
const WERE = "These were the rates for January to March 2027";

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const LATE = Object.keys(ENDS);
  for (const [when, after, pages] of [["2026-12-20T12:00:00+05:30", false, LATE], ["2027-01-05T12:00:00+05:30", true, LATE],
    ["2027-03-20T12:00:00+05:30", false, RATES], ["2027-04-05T12:00:00+05:30", true, RATES]]) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    for (const rel of pages) {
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
        if (!rel.startsWith("belated") && !after && !/due to end on 31 December 2026|until 31 December 2026|is 31 December 2026/.test(info.text)) errs.push("live wording missing");
      }
      if (errs.length) bad(tag + ": " + errs.join("; "));
      await page.close();
    }
    await ctx.close();
  }
  // ---- Round 61: the 1 January 2027 rollover with no new rates added. [page, before (31 Dec), after (1 Jan)]:
  // text that must show, "!text" that must not.
  const JAN1 = [
    ["schedule-fa-helper/", ["the last date for Form 1 is 31 December 2026", "!That date has passed"], ["That date has passed"]],
    ["foreign-tax-credit-on-rsus/", ["!FAST-DS 2026 was due to end"], ["FAST-DS 2026 was due to end on 31 December 2026", "foreign tax credit itself is not affected"]],
    ["states/odisha/", ["!transport department"], ["check with the Odisha transport department", "!register a new EV by then"]],
    ["states/telangana/", ["!transport department"], ["check with the Telangana transport department", "!register a new EV by then"]],
  ];
  // The end of config.RATE_QTR with no new rates added, and the RBI bond's half-year (moved on each quarter).
  const QTR = [
    ["ppf-calculator/", ["The rate for April to June 2027 is due by 31 March 2027", "!not on this site yet"],
      ["The next quarter’s rates are not on this site yet", "The rate for the next quarter is not on this site yet", "!is due by 31 March 2027"]],
    ["nsc-calculator/", ["!not on this site yet"], ["The next quarter’s rates are not on this site yet"]]];
  const HALF = [["rbi-floating-rate-bonds-calculator/", ["!The coupon from 1 July 2027"],
    ["The coupon from 1 July 2027 is set from the NSC rate on that day and is not on this site yet"]]];
  for (const [when, i, rows] of [["2026-12-31T23:30:00+05:30", 1, JAN1], ["2027-01-01T00:30:00+05:30", 2, JAN1],
    ["2027-03-31T23:30:00+05:30", 1, QTR], ["2027-04-01T00:30:00+05:30", 2, QTR],
    ["2027-06-30T23:30:00+05:30", 1, HALF], ["2027-07-01T00:30:00+05:30", 2, HALF]]) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    for (const row of rows) {
      const page = await ctx.newPage();
      await page.clock.setFixedTime(new Date(when));
      await page.goto(base + row[0], { waitUntil: "load" });
      const t = await page.evaluate(() => { for (const e of document.querySelectorAll("main *")) if (getComputedStyle(e).contentVisibility === "auto") e.style.contentVisibility = "visible"; return document.querySelector("main").innerText; });
      for (const w of row[i]) {
        const neg = w.startsWith("!"), s = neg ? w.slice(1) : w;
        if (t.includes(s) === neg) bad(`${when.slice(0, 16)}/${row[0]}: ${neg ? "shows" : "missing"} "${s}"`);
      }
      await page.close();
    }
    await ctx.close();
  }
  // 31 March 2027: on 20 March everything reads as today; on 2 April the 2027-28 wording shows.
  const GUIDES = fs.readdirSync(SITE).filter((d) => {
    const f = path.join(SITE, d, "index.html");
    return fs.existsSync(f) && fs.readFileSync(f, "utf8").includes('yearend" data-from="2027-04-01"');
  }).sort();
  if (GUIDES.length < 20) bad(`only ${GUIDES.length} guides with the 31 March 2027 note`);
  const SAMPLE = [0, 1, 2, 3, 4].map((i) => GUIDES[Math.floor(i * GUIDES.length / 5)] + "/");
  const NOTE = "Tax year 2026-27 ended on 31 March 2027. The same steps apply for 2027-28, by 31 March 2028.";
  const NEG = /(^|[^\d])-\d+ days?\b|in -\d|, in -/;
  for (const [when, after] of [["2027-03-20T12:00:00+05:30", false], ["2027-04-02T12:00:00+05:30", true]]) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    const pages = ["", "deadlines/31-march/", "calendar/", "salary-simulator/", "revised-return-2025-26/", "updated-return/",
      "freelancer-tax-calculator/"].concat(SAMPLE);
    for (const rel of pages) {
      const page = await ctx.newPage(), errs = [], tag = `${when.slice(0, 10)}/${rel || "home"}`;
      await page.clock.setFixedTime(new Date(when));
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("console", (m) => { if (m.type() === "error") errs.push("console: " + m.text()); });
      await page.goto(base + rel, { waitUntil: "load" });
      const info = await page.evaluate(() => {
        const vis = (e) => !!e && !e.closest("[hidden]");
        const a = (h, t) => [...document.querySelectorAll("a")].filter((x) => x.getAttribute("href") === h && x.textContent.trim() === t);
        return {
          main: document.querySelector("main").innerText, body: document.body.innerText,
          mts: a("/taxbachat/march-tax-saver/", "How much room is left before 31 March").filter(vis).length,
          next: a("/taxbachat/tax-saving-plan/", "Plan next year’s tax saving").filter(vis).length,
          navOld: a("/taxbachat/deadlines/31-march/", "Before 31 March").filter(vis).length,
          navNew: a("/taxbachat/tax-saving-plan/", "Tax saving").filter(vis).length,
          ends: [...document.querySelectorAll(".endnote")].filter(vis).map((e) => ({ text: e.innerText,
            hrefs: [...e.querySelectorAll("a")].map((x) => x.getAttribute("href")) })),
          adv: TB.biz && TB.biz.advance ? TB.biz.advance(100000, false).map((r) => r[0]).concat(TB.biz.advance(100000, true).map((r) => r[0])) : null
        };
      });
      if (NEG.test(info.body)) errs.push("negative day count: " + info.body.match(NEG)[0]);
      const has = (t) => info.main.includes(t);
      if (rel === "") {
        if (info.mts !== (after ? 0 : 1)) errs.push(`march-tax-saver button x${info.mts}`);
        if (info.next !== (after ? 1 : 0)) errs.push(`next-year button x${info.next}`);
        if (info.navOld !== (after ? 0 : 1) || info.navNew !== (after ? 1 : 0)) errs.push(`menu old x${info.navOld} new x${info.navNew}`);
        if (has("have to be done by 31 March") === after) errs.push("lede 31 March wording wrong");
        if (has(NOTE) !== after) errs.push("lede 2027-28 wording wrong");
      } else if (rel === "salary-simulator/") {
        if (has("By 31 March 2027") === after || has("Tax year 2026-27 has ended") !== after) errs.push("31 March step wrong");
      } else if (rel === "revised-return-2025-26/") {
        const ok = info.ends.some((e) => e.text.includes("The revised return window for 2025-26 has closed") && e.hrefs.includes("/taxbachat/return-routes-2025-26/"));
        if (ok !== after || info.ends.length !== (after ? 1 : 0)) errs.push("closed note wrong: " + JSON.stringify(info.ends));
        if (!has("until 31 March 2027")) errs.push("live wording missing");
      } else if (rel === "updated-return/") {
        if (info.ends.some((e) => e.text.includes("The 2021-22 window closed on 31 March 2027")) !== after) errs.push("updated-return note wrong");
      } else if (rel === "freelancer-tax-calculator/") {
        const want = after ? ["By 15 June 2027", "By 15 September 2027", "By 15 December 2027", "By 15 March 2028", "By 15 March 2028"]
          : ["By 15 June 2026", "By 15 September 2026", "By 15 December 2026", "By 15 March 2027", "By 15 March 2027"];
        if (JSON.stringify(info.adv) !== JSON.stringify(want)) errs.push("instalments " + JSON.stringify(info.adv));
      } else if (rel === "calendar/") {
        // the calendar says "passed" for past dates
      } else {
        if (!has("31 March")) errs.push("no 31 March wording");
        if (info.ends.some((e) => e.text.includes(NOTE)) !== after) errs.push("year-end note " + (after ? "missing" : "shown early"));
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
  console.log(fail ? fail + " failures" : `stale dates: all checks passed (31 March 2027 note on ${GUIDES.length} guides)`);
  process.exit(fail ? 1 : 0);
})();

// 30 December 2026, 31 December 2026 and 1 January 2027 (India time): the pages about an unfiled or filed 2025-26
// return say the right thing on each day, and the late-fee and updated-return calculators start on the right year.
//   node taxbachat/_src/tests/dec31_2026.js [--dump]     (build first; --dump prints every visible 31 December line)
const { chromium } = require("playwright");
const serve = require("./serve");
const DUMP = process.argv.includes("--dump");
const DAYS = [["2026-12-30", false], ["2026-12-31", false], ["2027-01-01", true]];
const PAGES = ["", "all/", "calendar/", "deadlines/31-december/", "tips/", "ask/", "guides/freelancers/", "schedule-fa-helper/",
  "electric-vehicle-loan-interest-80eeb/", "belated-return-2025-26/", "late-filing-fee-calculator/", "hi/late-filing-fee-calculator/",
  "updated-return-calculator/", "hi/updated-return-calculator/", "return-routes-2025-26/", "calculators/", "calculators/filing/", "year-end-31-march-planner/", "before-31-march-checklist/"];
// Wording that is wrong once the day has passed.
const STALE = /(last day (?:for|to)[^.]*? is 31 December 2026|due by 31 December 2026|the deadline is 31 December 2026)/;

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const ok = (c, m) => { n++; if (!c) { fail++; console.log("FAIL " + m); } };
  for (const [day, after] of DAYS) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    const open = async (rel) => {
      const p = await ctx.newPage();
      await p.clock.setFixedTime(new Date(day + (after ? "T00:00:00+05:30" : "T23:59:00+05:30")));
      const r = await p.goto(base + rel);
      await p.waitForTimeout(250);
      p.miss = !r || r.status() !== 200;
      return p;
    };
    for (const rel of PAGES) {
      const p = await open(rel), tag = day + " /" + rel;
      if (p.miss) { ok(false, tag + ": not found"); await p.close(); continue; }
      const txt = await p.evaluate(() => { document.querySelectorAll("details").forEach((d) => { d.open = true; }); return document.body.innerText; });
      if (after) ok(!STALE.test(txt), tag + ": " + (txt.match(STALE) || [])[0]);
      const closed = /This window has closed|belated return was 31 December 2026|has passed/.test(txt);
      if (rel === "belated-return-2025-26/") ok(closed === after, tag + ": closed note " + closed);
      if (rel === "") ok(/2025-26 belated return, passed/.test(txt) === after, tag + ": the deadline rail says passed");
      if (rel === "belated-return-2025-26/" || rel === "deadlines/31-december/") ok(/Add 31 Dec to my calendar/.test(txt) !== after, tag + ": calendar button");
      if (DUMP) txt.split("\n").filter((l) => /31 Dec\w* 2026|31 Dec\b|elated 2025|2025-26 (?:belated|return)/.test(l)).forEach((l) => console.log(tag + " | " + l.trim().slice(0, 260)));
      await p.close();
    }
    for (const lang of ["", "hi/"]) {
      let p = await open(lang + "late-filing-fee-calculator/");
      ok(await p.inputValue("#yr") === (after ? "2026-27" : "2025-26"), day + " " + lang + "late fee starts on " + await p.inputValue("#yr"));
      ok(await p.getByText("Looking for 2025-26?").first().isVisible() === after, day + " " + lang + "late fee note");
      await p.fill("#inc", "1200000"); await p.waitForTimeout(700);
      await p.reload(); await p.waitForTimeout(250);
      ok(await p.inputValue("#yr") === (after ? "2026-27" : "2025-26"), day + " " + lang + "late fee year kept after a reload");
      await p.close();
      p = await open(lang + "late-filing-fee-calculator/?inc=1200000");
      ok(await p.inputValue("#yr") === "2025-26", day + " " + lang + "an old link without a year keeps 2025-26");
      await p.close();
      p = await open(lang + "late-filing-fee-calculator/?yr=2026-27&inc=1200000");
      ok(await p.inputValue("#yr") === "2026-27", day + " " + lang + "a link with a year keeps it");
      await p.close();
      p = await open(lang + "updated-return-calculator/");
      const want = after ? "2025-26" : "2024-25";
      ok(await p.inputValue("#yr") === want, day + " " + lang + "updated return starts on " + await p.inputValue("#yr"));
      await p.fill("#base", "1500000"); await p.fill("#extra", "200000"); await p.waitForTimeout(300);
      const out = await p.evaluate(() => document.getElementById("tout").textContent);
      ok(out.includes(want), day + " " + lang + "updated return result is for " + want);
      if (!lang) ok(/revised return is open until 31 March 2027/.test(await p.evaluate(() => document.body.innerText)) === after, day + " a filed 2025-26 return is sent to the revised return");
      await p.close();
    }
    const c = await open("late-filing-fee-calculator/");
    const R = await c.evaluate(() => ["2027-03-31", "2027-12-31", "2028-01-01"].map((d) => TB.ret.startYear(["2026-27", "2025-26"], true, d) + "/" + TB.ret.startYear(["2021-22", "2024-25", "2025-26"], false, d)));
    ok(R.join() === "2026-27/2025-26,2026-27/2025-26,2026-27/2025-26", "startYear: " + R);
    await ctx.close();
  }
  await browser.close(); srv.close();
  console.log((fail ? fail + " of " : "") + n + (fail ? " checks failed" : " checks passed") + ": 30 and 31 December 2026, 1 January 2027");
  process.exit(fail ? 1 : 0);
})();

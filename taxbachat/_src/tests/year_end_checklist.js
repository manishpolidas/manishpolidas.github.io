// The "Before 31 March" checklist (tools/year_end_checklist.py, static/t/year-end.js): the items each situation gets,
// and the items dropping off at the minute their date passes, India time: 23:59 IST on 15 and 31 March 2027 against
// 00:00 IST the next day, with the browser in India and in Los Angeles (where 00:00 IST is still the previous evening).
// The clock is pinned per context as tests/date_edges.js does. The expected lists are written out by hand from the
// page's design, not read from the page.
//   node taxbachat/_src/tests/year_end_checklist.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const REL = "before-31-march-checklist/";
const IST = (s) => new Date(s + "+05:30");
const ZONES = ["Asia/Kolkata", "America/Los_Angeles"];
// Per situation: [items due by 15 March, items due by 31 March].
const EXPECT = {
  sal: [["adv-salary"], ["deductions", "payroll-proofs", "health-80d", "keep-alive", "revised"]],
  biz: [["adv-last", "adv-presumptive"], ["deductions", "adv-late", "msme", "revised"]],
  inv: [["adv-last"], ["deductions", "keep-alive", "loss-harvest", "gain-harvest", "adv-late", "revised", "form121"]],
  senior: [["adv-senior"], ["deductions", "health-80d", "keep-alive", "revised", "form121"]]
};
// The order the page lists them in.
const ORDER = [["adv-last", "adv-presumptive", "adv-salary", "adv-senior"],
  ["deductions", "payroll-proofs", "health-80d", "keep-alive", "loss-harvest", "gain-harvest", "adv-late", "msme", "revised", "form121"]];
// Moments: [label, IST time, 15 March items still listed, 31 March items still listed]
const MOMENTS = [
  ["today, December", "2026-12-18T12:00:00", true, true],
  ["15 March, 23:59", "2027-03-15T23:59:00", true, true],
  ["16 March, 00:00", "2027-03-16T00:00:00", false, true],
  ["31 March, 23:59", "2027-03-31T23:59:00", false, true],
  ["1 April, 00:00", "2027-04-01T00:00:00", false, false]
];
const PICKS = [["sal"], ["biz"], ["inv"], ["senior"], ["sal", "inv"], ["biz", "senior"], ["sal", "biz", "inv", "senior"]];

function expected(who, m15, m31) {
  const pick = (i) => [...new Set(who.flatMap((w) => EXPECT[w][i]))];
  const order = (ids, i) => ORDER[i].filter((x) => ids.includes(x));
  return [m15 ? order(pick(0), 0) : [], m31 ? order(pick(1), 1) : []];
}

async function snap(page) {
  return page.evaluate(() => {
    const vis = (el) => !!el && el.isConnected && !el.hidden && getComputedStyle(el).display !== "none" && el.getClientRects().length > 0;
    const sec = (k) => [...document.querySelectorAll("#ye-" + k + " .ye-it")].filter(vis).map((li) => li.id.replace(/^ye-/, ""));
    return {
      m15: sec("mar15"), m31: sec("mar31"),
      past15: vis(document.querySelector("#ye-mar15 .ye-past")), past31: vis(document.querySelector("#ye-mar31 .ye-past")),
      ended: [...document.querySelectorAll("article > .hint[data-from]")].some(vis),
      ask: vis(document.querySelector(".ye-ask")),
      none: [...document.querySelectorAll(".ye-none")].filter(vis).length,
      search: location.search,
      broken: [...document.querySelectorAll(".ye-it a")].filter((a) => !a.getAttribute("href").startsWith("/taxbachat/")).length
    };
  });
}

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const fails = [];
  let checks = 0;
  const ok = (cond, msg) => { checks++; if (!cond) fails.push(msg); };
  for (const [label, when, m15, m31] of MOMENTS) for (const tz of ZONES) {
    const ctx = await browser.newContext({ serviceWorkers: "block", timezoneId: tz });
    await ctx.clock.setFixedTime(IST(when));
    await ctx.route((u) => !u.href.startsWith(base.replace(/taxbachat\/$/, "")), (r) => r.abort());
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (x) => errs.push(x.message));
    const tag = `${label} IST [${tz}]`;
    // nothing picked: only the prompt
    await page.goto(base + REL, { waitUntil: "load" });
    let i = await snap(page);
    ok(i.ask && !i.m15.length && !i.m31.length, `${tag}: with nothing picked, expected only the prompt: ${JSON.stringify(i)}`);
    ok(i.ended === !m31, `${tag}: tax-year-ended note ${i.ended ? "shown" : "hidden"}`);
    for (const who of PICKS) {
      await page.goto(base + REL + "?who=" + who.join(","), { waitUntil: "load" });
      i = await snap(page);
      const [e15, e31] = expected(who, m15, m31);
      ok(JSON.stringify(i.m15) === JSON.stringify(e15), `${tag} ${who}: by 15 March ${JSON.stringify(i.m15)}, expected ${JSON.stringify(e15)}`);
      ok(JSON.stringify(i.m31) === JSON.stringify(e31), `${tag} ${who}: by 31 March ${JSON.stringify(i.m31)}, expected ${JSON.stringify(e31)}`);
      ok(i.past15 === !m15 && i.past31 === !m31, `${tag} ${who}: passed notes 15 March ${i.past15}, 31 March ${i.past31}`);
      ok(!i.ask && !i.none && !i.broken, `${tag} ${who}: prompt ${i.ask}, empty notes ${i.none}, outside links ${i.broken}`);
    }
    // ticking a box shows that list and puts it in the address; unticking all brings the prompt back
    await page.goto(base + REL, { waitUntil: "load" });
    await page.check('input[value="senior"]');
    await page.check('input[value="biz"]');
    i = await snap(page);
    const [e15, e31] = expected(["biz", "senior"], m15, m31);
    ok(JSON.stringify([i.m15, i.m31]) === JSON.stringify([e15, e31]) && i.search === "?who=biz,senior",
       `${tag}: ticking biz and senior gave ${JSON.stringify([i.m15, i.m31])} at ${i.search}`);
    await page.uncheck('input[value="senior"]');
    await page.uncheck('input[value="biz"]');
    i = await snap(page);
    ok(i.ask && i.search === "", `${tag}: unticking all: prompt ${i.ask}, address ${i.search}`);
    ok(!errs.length, `${tag}: script errors: ${errs.join("; ")}`);
    await ctx.close();
  }
  await browser.close(); srv.close();
  fails.forEach((f) => console.log("FAIL " + f));
  console.log(`year-end checklist: ${checks} checks, ${fails.length} failed`);
  process.exit(fails.length ? 1 : 0);
})();

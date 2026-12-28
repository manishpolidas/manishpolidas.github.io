// First-job tax calculator and rent receipts across 31 March and 1 April 2027, in English and Hindi: which month a fresh visit starts on,
// that a link with no month still means what it meant, that new links name their month, the estimate wording, and the
// made-up Budget figures of budget_day_fill.txt.   node taxbachat/_src/tests/joining_2027.js      (build first)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const src = fs.readFileSync(path.join(__dirname, "../static/tax.js"), "utf8"), BLOCK = /  var BUDGET = \{[\s\S]*?\n  \};\n/;
const LIVE = !/status: "",/.test((src.match(BLOCK) || [""])[0]);
const on = src.replace(BLOCK, () => fs.readFileSync(path.join(__dirname, "budget_day_fill.txt"), "utf8")), enacted = on.replace('status: "proposed"', 'status: "enacted"');
let n = 0, fail = 0;
const ok = (c, m) => { n++; if (!c) { fail++; console.log("FAIL " + m); } };
const is = (a, b, m) => ok(a === b, m + ": wanted " + b + ", got " + a);

(async () => {
  const { srv, base } = await serve(), browser = await chromium.launch();
  const open = async (day, rel, js, ctx) => {
    const p = await (ctx || await browser.newContext({ serviceWorkers: "block" })).newPage();
    p.on("pageerror", (e) => ok(false, day + " " + rel + ": " + e.message));
    if (js) await p.route(/assets\/tax\.js/, (r) => r.fulfill({ contentType: "text/javascript", body: js }));
    await p.clock.setFixedTime(new Date(day + (day === "2027-03-31" ? "T23:59:00+05:30" : "T00:00:00+05:30")));
    await p.goto(base + rel); await p.waitForTimeout(250);
    return p;
  };
  const out = (p) => p.evaluate(() => document.getElementById("tout").innerText);
  const opts = (p, id) => p.evaluate((id) => [...document.getElementById(id).options].map((o) => o.value + "|" + o.textContent), id);
  const J = "first-job-tax-calculator/", R = "rent-receipt-generator/", ARGS = "?ctc=1500000&state=DL";
  for (const lang of ["", "hi/"]) {
    for (const [day, after] of [["2026-12-29", false], ["2027-03-31", false], ["2027-04-01", true]]) {
      const tag = day + " " + lang;
      let p = await open(day, lang + J);
      is(await p.inputValue("#month"), after ? "15" : "3", tag + "first job starts on");
      const o = await opts(p, "month");
      is(o.length, 24, tag + "months offered");
      ok(/^12\|.* 2027$/.test(o[12]) && /^23\|.* 2028$/.test(o[23]) && (!lang || !/April/.test(o[12])), tag + "new months: " + o[12] + ", " + o[23]);
      await p.fill("#ctc", "1500000"); await p.selectOption("#state", "DL"); await p.selectOption("#month", "15");
      let t = await out(p);
      if (!LIVE) ok(t.includes("An estimate on 2026-27 rates.") && t.includes(day < "2027-02-01" ? "not known until the February 2027 Budget" : "does not have the 2027-28 rates yet"), tag + "estimate wording: " + t.slice(0, 400));
      ok(t.includes("of tax year 2027-28, from July 2027") && t.includes("31 July 2028") && !/2026-27, from|31 July 2027|31 March 2027/.test(t), tag + "dates of a 2027-28 answer: " + t);
      ok(/2027-28/.test(await p.textContent("#tout h2")) && /2027-28/.test(await p.textContent('label[for="month"]')), tag + "heading and label follow the month");
      if (lang) ok(await p.evaluate(() => [...document.querySelectorAll("#tsub, #thint, #tx")].every((e) => e.querySelector('[lang="en-IN"]'))), tag + "English words are marked");
      const link = await p.evaluate(() => TB.T.link());
      ok(/month=15/.test(link), tag + "a link names the new month: " + link);
      await p.selectOption("#month", "3");
      t = await out(p);
      ok(!/2027-28|2028/.test(t) && /2026-27/.test(t) && /2026-27/.test(await p.textContent('label[for="month"]')), tag + "back to July 2026: " + t.slice(0, 300));
      ok(/month=3/.test(await p.evaluate(() => TB.T.link())) === after, tag + "a July 2026 link names its month only from 1 April");
      await p.selectOption("#month", "3"); await p.waitForTimeout(600); await p.reload(); await p.waitForTimeout(250);
      is(await p.inputValue("#month"), "3", tag + "saved month kept");
      await p.close();
      p = await open(day, lang + J + ARGS);
      is(await p.inputValue("#month"), "3", tag + "an old link with no month is still July 2026"); await p.close();
      p = await open(day, lang + J + "#" + ARGS + "&month=15");
      is(await p.inputValue("#month"), "15", tag + "a link to a new month opens on it"); await p.close();

      p = await open(day, lang + R);
      is(await p.inputValue("#from") + " " + await p.inputValue("#to"), after ? "2027-04 2028-03" : "2026-04 2027-03", tag + "rent receipts start on");
      const f = await opts(p, "from");
      ok(/^2025-04\|/.test(f[0]) && f.length === (after ? 36 : 24) && new RegExp(after ? "^2028-03\\|.* 2028$" : "^2027-03\\|.* 2027$").test(f[f.length - 1]), tag + "rent months: " + f[0] + " to " + f[f.length - 1]);
      for (const [k, v] of [["tenant", "Asha Rao"], ["landlord", "Ravi Kumar"], ["addr", "Flat 4B"], ["pan", "ABCDE1234F"], ["rent", "25000"]]) await p.fill("#" + k, v);
      const rc = await out(p);
      ok(rc.includes(after ? "2028" : "2027") && /3,00,000/.test(rc) && (rc.match(/₹25,000/g) || []).length >= 12, tag + "twelve receipts: " + rc.slice(0, 200));
      const rl = await p.evaluate(() => TB.T.link());
      ok(/from=2027-04/.test(rl) === after && /to=2028-03/.test(rl) === after, tag + "rent link names its months from 1 April: " + rl);
      await p.close();
      p = await open(day, lang + R + "?rent=20000");
      is(await p.inputValue("#from") + " " + await p.inputValue("#to"), "2026-04 2027-03", tag + "an old rent link keeps its months"); await p.close();
    }
    let p = await open("2028-04-01", lang + R);
    is(await p.inputValue("#from") + " " + await p.inputValue("#to") + " " + (await opts(p, "from")).length, "2028-04 2029-03 48", lang + "rent receipts a year later"); await p.close();
    p = await open("2028-08-01", lang + J + "?ctc=1500000&month=15");
    ok(/31 July 2028, has passed: a late return is possible until 31 December 2028/.test(await out(p)), lang + "2027-28 return date passed"); await p.close();
  }
  // Made-up Budget: CTC 24L from April 2027, Delhi. Pay 21,98,280, less 90,000 = 21,08,280: 4,20,769 a year (worked in budget_day.js).
  // The same job from April 2026 keeps this year's tax: 21,23,280: 2,00,000 + 25% of 1,23,280 = 2,30,820; x 1.04 = 2,40,053.
  for (const [js, want] of [[on, /An estimate on the proposed 2027-28 rates\. They are not law yet/], [enacted, /Worked on 2027-28 rates\./]]) {
    const p = await open("2027-02-02", J + "?ctc=2400000&state=DL&month=12", js), t = await out(p);
    ok(/4,20,769/.test(t) && want.test(t) && !/2026-27/.test(t), "made-up Budget: " + t.slice(0, 500));
    if (js === enacted) ok(!/proposed|not law|estimate on/i.test(t), "enacted, but still called proposed");
    await p.selectOption("#month", "0");
    const u = await out(p); ok(/2,40,053/.test(u) && !/2027-28|roposed/.test(u), "made-up Budget moved a 2026-27 answer: " + u.slice(0, 300));
    await p.close();
  }
  await browser.close(); srv.close();
  console.log((fail ? fail + " of " : "") + n + (fail ? " checks failed" : " checks passed") + ": joining and rent months across 1 April 2027");
  process.exit(fail ? 1 : 0);
})();

// The filing-season strip and the "file now" year label (build.py season_strip(), site.js paintYear/dated): hidden
// before 1 April 2027, shown on every page until 31 December 2027, gone after. The 2026-27 calculators keep working
// unchanged, a shared ?ty= link still shows its year note, and no page puts a rupee figure on 2027-28.
//   node taxbachat/_src/tests/filing_season.js      (build first)
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const PAGES = ["", "income-tax-calculator/", "calculators/"];
// Pages whose 2027-28 rupee figures are not 2027-28 rates: the NSC worked example lists the interest a 2026-27
// deposit earns in each later year, at the 2026-27 rate locked in.
// The other three are worked examples of the visitor's own amounts by year (a deduction spread over three years, one
// allowed in the next year, income a trust sets aside), not rates.
const ALLOW = { "nsc-calculator/index.html": /2027-28\s+₹7,700/,
  "accumulate-unspent-ngo-income/index.html": /2027-28\s+₹2,50,000/,
  "new-employee-deduction-calculator/index.html": /₹2,64,000, in 2026-27, 2027-28/,
  "tds-not-deducted-expense-disallowance/index.html": /₹1,20,000\s+2027-28/ };
const WANT = ["2026-27 has ended", "31 July 2027", "31 August 2027", "2027-28 have not been added"];

(async () => {
  let fail = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  // No built page puts 2027-28 next to a rupee amount.
  const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory()
    ? (e.name.startsWith("_") || e.name.startsWith(".") ? [] : walk(path.join(d, e.name))) : e.name === "index.html" ? [path.join(d, e.name)] : []);
  for (const f of walk(SITE)) {
    const t = fs.readFileSync(f, "utf8").replace(/<script[\s\S]*?<\/script>/g, "").replace(/<[^>]+>/g, " ");
    const m = t.match(/2027-28[^.₹]{0,40}₹\s?[\d,]+|₹\s?[\d,.]+(?: lakh| crore)?[^.₹]{0,40}2027-28/);
    const rel = path.relative(SITE, f);
    if (m && ALLOW[rel] && ALLOW[rel].test(m[0])) continue;
    if (m) bad(`${path.relative(SITE, f)}: 2027-28 next to a rupee amount: "${m[0]}"`);
  }
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const tax = {};
  for (const [when, show] of [["2026-12-18T12:00:00+05:30", false], ["2027-04-10T12:00:00+05:30", true], ["2028-01-02T12:00:00+05:30", false]]) {
    const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 800 } });
    const day = when.slice(0, 10), filing = day >= "2027-04-01";
    for (const rel of PAGES.concat(["hi/income-tax-calculator/"])) {
      const page = await ctx.newPage(), errs = [];
      await page.clock.setFixedTime(new Date(when));
      page.on("pageerror", (e) => errs.push(e.message));
      page.on("console", (m) => { if (m.type() === "error") errs.push("console: " + m.text()); });
      await page.goto(base + rel, { waitUntil: "load" });
      const r = await page.evaluate(() => {
        const s = document.getElementById("season"), y = document.getElementById("tb-yr");
        return { has: !!s, vis: !!s && !s.hidden && s.offsetHeight > 0, text: s ? s.innerText : "",
          label: y ? y.options[0].text : "", value: y ? y.options[0].value : "", note: !!document.getElementById("yrnote"),
          scroll: document.documentElement.scrollWidth > window.innerWidth + 1 };
      });
      const tag = `${day}/${rel || "home"}`;
      if (!r.has && day < "2028") errs.push("no strip in the page");   // after 31 December 2027 site.js removes it
      if (r.vis !== show) errs.push(show ? "strip hidden" : "strip shown");
      if (show && !rel.startsWith("hi/")) for (const w of WANT) if (!r.text.includes(w)) errs.push(`strip lacks "${w}"`);
      if (show && rel.startsWith("hi/") && !r.text.includes("31 जुलाई 2027")) errs.push("Hindi strip wrong: " + r.text);
      if (r.value !== "2026-27") errs.push("first option value " + r.value);
      const want = filing ? (rel.startsWith("hi/") ? "2026-27 (अभी रिटर्न भरें)" : "2026-27 (file now)") : "2026-27";
      if (r.label !== want) errs.push(`picker label "${r.label}"`);
      if (r.note) errs.push("year note shown without a link year");
      if (r.scroll) errs.push("horizontal scroll at 390px");
      if (errs.length) bad(tag + ": " + errs.join("; "));
      await page.close();
    }
    // Income tax for 15 lakh: the same answer before and during the filing season.
    const page = await ctx.newPage();
    await page.clock.setFixedTime(new Date(when));
    await page.goto(base + "income-tax-calculator/?salary=1500000", { waitUntil: "load" });
    await page.waitForFunction(() => /₹/.test((document.querySelector("#tout") || {}).innerText || ""), null, { timeout: 5000 }).catch(() => {});
    // textContent, not innerText: whether innerText includes a closed fold depends on when the browser laid it out.
    tax[day] = await page.evaluate(() => (document.querySelector("#tout") || {}).textContent || "");
    if (!/₹/.test(tax[day])) bad(`${day}: no income-tax result for 15 lakh`);
    // A shared link with another year: the year note shows, the strip text stays as it is.
    await page.goto(base + "income-tax-calculator/?ty=2024-25&salary=1500000", { waitUntil: "load" });
    const s = await page.evaluate(() => { const n = document.getElementById("yrnote"), y = document.getElementById("tb-yr");
      return { note: n ? n.innerText : "", val: y.value, label: y.options[0].text }; });
    if (!s.note.includes("2024-25") || !s.note.includes("came from a link")) bad(`${day}: shared ?ty=2024-25 link: year note "${s.note}"`);
    if (s.val !== "2024-25") bad(`${day}: shared link picker value ${s.val}`);
    await page.close();
    await ctx.close();
  }
  if (tax["2027-04-10"] !== tax["2026-12-18"]) bad("15 lakh result differs in April 2027:\n" + tax["2026-12-18"] + "\n---\n" + tax["2027-04-10"]);
  await browser.close();
  srv.close();
  console.log(fail ? `${fail} failure(s)` : "filing season: all checks passed");
  process.exit(fail ? 1 : 0);
})();

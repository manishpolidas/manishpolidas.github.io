// Residential status: hints under the day counts; next-step links after a result; no sideways scroll at 390px.
//   node taxbachat/_src/tests/residential_hints.js      (build first)
const { chromium } = require("playwright");
const { execSync } = require("child_process");
const fs = require("fs"), path = require("path");
const serve = require("./serve");
const SLUGS = ["returning-nri-planner", "nri-property-tds-calculator", "lower-tds-when-an-nri-sells-property"];

(async () => {
  const errs = [];
  const jf = path.join(__dirname, "nri_status.json");
  try { if (execSync("git show HEAD:./nri_status.json", { cwd: __dirname }).toString() !== fs.readFileSync(jf, "utf8")) errs.push("nri_status.json changed"); }
  catch (e) { errs.push("could not compare nri_status.json: " + e.message); }
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 844 } });
  const page = await ctx.newPage();
  page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(base + "residential-status-calculator/", { waitUntil: "load" });
  for (const [id, re] of [["days", /1 April to 31 March/], ["prev4", /4 tax years before this one, added together/], ["prev7", /7 tax years before this one, added together/]]) {
    const h = await page.evaluate((i) => { const s = document.querySelector(`label[for=${i}] small`); if (!s) return null; const b = s.getBoundingClientRect(); return { t: s.textContent, vis: b.width > 0 && b.height > 0 }; }, id);
    if (!h || !h.vis) errs.push(id + ": hint missing or hidden");
    else if (!re.test(h.t)) errs.push(id + ": hint text " + h.t);
  }
  for (const [id, v] of [["days", "200"], ["prev4", "800"], ["prev7", "1500"]]) await page.fill("#" + id, v);
  await page.waitForTimeout(600);
  const r = await page.evaluate(() => ({ v: document.getElementById("tv").textContent, links: [...document.querySelectorAll("#tx a, #tnx a")].map((a) => a.href),
    vis: !document.getElementById("tx").hidden || !!(document.getElementById("tnx") && !document.getElementById("tnx").hidden), sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }));
  if (!/ordinarily resident/.test(r.v)) errs.push("resident case verdict: " + r.v);
  if (!r.vis) errs.push("next steps hidden");
  for (const s of SLUGS) {
    const href = r.links.find((h) => h.endsWith("/" + s + "/"));
    if (!href) { errs.push("no link to " + s); continue; }
    const res = await ctx.request.get(href);
    if (res.status() !== 200) errs.push(s + ": status " + res.status());
  }
  if (!r.links.some((h) => h.startsWith("https://www.incometax.gov.in/"))) errs.push("no link to the Income Tax Department help page");
  if (r.sw > r.cw) errs.push(`sideways scroll ${r.sw} > ${r.cw}`);
  await browser.close(); srv.close();
  if (errs.length) { errs.forEach((e) => console.log("FAIL " + e)); process.exit(1); }
  console.log("residential hints: ok");
})();

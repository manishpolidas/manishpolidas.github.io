// Old vs new and the salary simulator: "Copy link" carries what is typed, the link opens the same figures in a fresh
// browser and leaves no query in the address, the calculators show up in Recent on /calculators/ with their verdict,
// Reset takes them out, and junk in a link is ignored. Hindi old vs new: the button is in Hindi.
//   node taxbachat/_src/tests/share_recent.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const CLIP = () => {
  window.__copied = null;
  try {
    Object.defineProperty(navigator, "clipboard", { configurable: true, value: { writeText: (t) => { window.__copied = t; return Promise.resolve(); } } });
  } catch (e) {}
};
const PAGES = [
  { rel: "old-vs-new/", slug: "old-vs-new", link: "#clink", reset: "#reset", verdict: "#verdict", salary: "#gross", more: { "#c80": "150000" },
    fields: ["#gross", "#c80"], want: { salary: "1500000", c80: "150000" }, key: "tb-calc", junk: "?salary=abc&age=999&c80=1e9x&emp=<b>" },
  { rel: "salary-simulator/", slug: "salary-simulator", link: "#slink", reset: "#sreset", verdict: "#sv", salary: "#salary", more: { "#rent": "25000" },
    fields: ["#salary", "#rent"], want: { salary: "1500000", rent: "25000" }, key: "tb-sim", junk: "?salary=abc&age=999&rent=-5&par=zz" },
];

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const bad = (m) => { fail++; console.log("FAIL " + m); };
  const fresh = async () => {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    await ctx.addInitScript(CLIP);
    return ctx;
  };
  const open = async (ctx, url, errs) => {
    const page = await ctx.newPage();
    page.on("pageerror", (e) => errs.push(e.message));
    page.on("request", (r) => { if (!r.url().startsWith(origin) && !r.url().startsWith("data:")) errs.push("calls out to " + r.url()); });
    await page.goto(url, { waitUntil: "load" });
    await page.waitForTimeout(200);
    return page;
  };
  for (const P of PAGES) {
    const errs = [], tag = P.rel;
    const ctx = await fresh();
    const page = await open(ctx, base + P.rel, errs);
    await page.fill(P.salary, "15,00,000");
    await page.evaluate(() => document.querySelectorAll("#cf details").forEach((d) => { d.open = true; }));   // round 96: deductions sit in a closed row
    for (const k in P.more) await page.fill(k, P.more[k]);
    await page.waitForTimeout(300);
    const verdict = (await page.textContent(P.verdict)).trim();
    const vals = (await Promise.all(P.fields.map((f) => page.inputValue(f)))).map((x) => x.replace(/,/g, ""));
    await page.click(P.link);
    await page.waitForTimeout(200);
    const link = await page.evaluate(() => window.__copied);
    n++;
    if (!link) { bad(tag + ": Copy link copied nothing"); await ctx.close(); continue; }
    if (new URL(link).search) bad(tag + ": figures would be sent to the web host: " + link);
    const q = new URLSearchParams(new URL(link).hash.slice(2));
    for (const k in P.want) if (q.get(k) !== P.want[k]) bad(tag + ": link " + k + "=" + q.get(k) + ", want " + P.want[k] + " (" + link + ")");
    if (new URL(link).pathname !== new URL(base + P.rel).pathname) bad(tag + ": link path " + link);
    // Recent on the hub
    const hub = await open(ctx, base + "calculators/", errs);
    const rec = await hub.evaluate((s) => { const l = document.querySelector("#trecl"); const sec = document.querySelector("#trec");
      if (!l || !sec || sec.hidden) return null; const a = [...l.querySelectorAll("a")].find((x) => x.getAttribute("href").indexOf("/" + s + "/") >= 0); return a ? a.textContent : ""; }, P.slug);
    if (!rec) bad(tag + ": not in Recent on /calculators/ (" + rec + ")");
    else if (rec.indexOf(verdict) < 0) bad(tag + ": Recent lacks the verdict '" + verdict + "' (" + rec + ")");
    const entry = await hub.evaluate((s) => JSON.parse(localStorage.getItem("tb-t-" + s) || "null"), P.slug);
    if (!entry || typeof entry.at !== "number" || !entry.v || typeof entry.name !== "string" || entry.summary !== verdict) bad(tag + ": entry shape " + JSON.stringify(entry));
    await hub.close();
    // Fresh browser opens the link
    const ctx2 = await fresh(), errs2 = [];
    const p2 = await open(ctx2, link.replace(/^https?:\/\/[^/]+\//, origin), errs2);
    const vals2 = (await Promise.all(P.fields.map((f) => p2.inputValue(f)))).map((x) => x.replace(/,/g, ""));
    if (JSON.stringify(vals2) !== JSON.stringify(vals)) bad(tag + ": link opened " + JSON.stringify(vals2) + ", want " + JSON.stringify(vals));
    const v2 = (await p2.textContent(P.verdict)).trim();
    if (v2 !== verdict) bad(tag + ": verdict from link '" + v2 + "', want '" + verdict + "'");
    const search = await p2.evaluate(() => location.search);
    if (search) bad(tag + ": query left in the address: " + search);
    if (errs2.length) bad(tag + " (link): " + errs2.join("; "));
    await ctx2.close();
    // Reset drops the entry
    await page.click(P.reset);
    await page.waitForTimeout(200);
    const left = await page.evaluate((s) => [localStorage.getItem("tb-t-" + s), JSON.parse(localStorage.getItem("tb-t-index") || "[]").indexOf(s)], P.slug);
    if (left[0] !== null || left[1] >= 0) bad(tag + ": Reset left " + JSON.stringify(left));
    const hub2 = await open(ctx, base + "calculators/", errs);
    const still = await hub2.evaluate((s) => !!document.querySelector('#trecl a[href*="/' + s + '/"]'), P.slug);
    if (still) bad(tag + ": still in Recent after Reset");
    if (errs.length) bad(tag + ": " + errs.join("; "));
    await ctx.close();
    // Junk in a link
    const ctx3 = await fresh(), errs3 = [];
    const p3 = await open(ctx3, base + P.rel + P.junk, errs3);
    n++;
    const vals3 = await Promise.all(P.fields.map((f) => p3.inputValue(f)));
    if (vals3.some((x) => x !== "")) bad(tag + ": junk link filled " + JSON.stringify(vals3));
    const age = await p3.getAttribute('[data-seg="age"] button[aria-pressed="true"]', "data-v");
    if (age !== "0") bad(tag + ": junk age set " + age);
    if (await p3.evaluate(() => location.search)) bad(tag + ": junk query left in the address");
    if (errs3.length) bad(tag + " (junk): " + errs3.join("; "));
    await ctx3.close();
  }
  // Hindi old vs new
  {
    const ctx = await fresh(), errs = [];
    const p = await open(ctx, base + "hi/old-vs-new/", errs);
    const t = (await p.textContent("#clink")).trim();
    n++;
    if (t !== "लिंक कॉपी करें") bad("hi/old-vs-new: Copy link label '" + t + "'");
    await p.fill("#gross", "15,00,000");
    await p.waitForTimeout(200);
    await p.click("#clink");
    await p.waitForTimeout(200);
    const link = await p.evaluate(() => window.__copied);
    if (!link || link.indexOf("/hi/old-vs-new/#?salary=1500000") < 0) bad("hi/old-vs-new: link " + link);
    if (errs.length) bad("hi/old-vs-new: " + errs.join("; "));
    await ctx.close();
  }
  await browser.close();
  srv.close();
  console.log((fail ? "FAIL" : "OK") + " share_recent: " + n + " checks, " + fail + " failures");
  process.exit(fail ? 1 : 0);
})();

// Which ITR form: the quick-start presets fill the form and give the expected form; a manual change clears them.
//   node taxbachat/_src/tests/itr_presets.js      (build first)
const { chromium } = require("playwright");
const serve = require("./serve");
const WANT = [["sal", "ITR-1"], ["shares", "ITR-2"], ["free", "ITR-4"], ["shop", "ITR-4"]];

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width: 390, height: 844 } });
  const page = await ctx.newPage(), errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(base + "which-itr-form/", { waitUntil: "load" });
  const st = () => page.evaluate(() => ({
    v: (document.getElementById("tv").textContent || "").trim(),
    sub: document.getElementById("tsub").innerHTML + ((document.getElementById("tnx") || {}).innerHTML || ""),
    on: [...document.querySelectorAll("#fgq button[aria-pressed=true]")].map((b) => b.getAttribute("data-preset")),
    sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth
  }));
  const row = await page.evaluate(() => { const r = document.getElementById("fgq"); if (!r) return null; const b = r.getBoundingClientRect(); return { top: b.top + scrollY, vis: b.width > 0 && b.height > 0, n: r.querySelectorAll("button").length }; });
  if (!row || !row.vis || row.n !== 4) errs.push("preset row missing or hidden");
  else if (row.top >= 700) errs.push("preset row at " + Math.round(row.top) + "px, not above 700px");
  let s = await st();
  if (!/^Choose/.test(s.v)) errs.push("initial verdict changed: " + s.v);
  if (s.on.length) errs.push("a preset is pressed on load");
  for (const [k, f] of WANT) {
    await page.click(`#fgq button[data-preset=${k}]`);
    s = await st();
    if (!s.v.includes(f)) errs.push(`${k}: got "${s.v}", want ${f}`);
    if (s.on.join() !== k) errs.push(`${k}: pressed ${s.on.join() || "none"}`);
    if (!s.sub.includes("/taxbachat/itr-filing-guide/")) errs.push(k + ": no link to the filing guide");
    if ((k === "free" || k === "shop") !== s.sub.includes("/taxbachat/presumptive-tax-calculator/")) errs.push(k + ": presumptive calculator link wrong");
    if (s.sw > s.cw) errs.push(`${k}: sideways scroll ${s.sw} > ${s.cw}`);
  }
  await page.click("#fgq button[data-preset=shares]");
  await page.click("label[for=st]");
  s = await st();
  if (!s.v.includes("ITR-1")) errs.push("unticking short-term gains: got " + s.v);
  if (s.on.length) errs.push("pressed state not cleared after a manual change");
  if (s.sw > s.cw) errs.push(`sideways scroll ${s.sw} > ${s.cw}`);
  await browser.close(); srv.close();
  if (errs.length) { errs.forEach((e) => console.log("FAIL " + e)); process.exit(1); }
  console.log("itr presets: ok");
})();

// Round 102 G24: the property capital gains page with two dates and two prices first gives the same answers as the page
// it replaced. The old page comes from git, or from a folder holding its index.html (git show 7ef296a:taxbachat/property-capital-gains-calculator/index.html).
//   node taxbachat/_src/tests/property_easy.js [folder of the old page]
// Checks: same boxes and defaults; the same shown answer for the same link and saved figures; a filled box is in
// view; where the answer starts on a phone. Build first.
const fs = require("fs"), path = require("path"), { chromium } = require("playwright"), serve = require("./serve");
const REL = "property-capital-gains-calculator/", OLD = process.argv[2];
const SETS = [
  {}, { pdate: "2015-06-10", pcost: "4500000", sdate: "2026-08-20", sprice: "9000000" },
  { pdate: "2015-06-10", pcost: "4500000", impd_1: "2019-03-15", impa_1: "500000", impd_2: "2021-03-15", impa_2: "200000", sdate: "2026-08-20", sprice: "9000000", stamp: "9000000", tcost: "100000", tds: "90000", salary: "1500000" },
  { pdate: "2015-06-10", pcost: "4500000", sdate: "2026-08-20", sprice: "9000000", res: "nr" },
  { pdate: "2010-05-01", pcost: "1000000", sdate: "2026-05-01", sprice: "4000000", stamp: "4600000", regime: "old", age: "65", ded: "150000", other: "300000" },
  { pdate: "1999-05-01", pcost: "200000", fmv01: "1000000", stamp01: "800000", sdate: "2026-09-01", sprice: "10000000" },
  { acq: "inh", pdate: "2010-05-01", pcost: "1000000", idate: "2020-08-01", ixfrom: "mine", sdate: "2026-09-01", sprice: "6000000" },
  { acq: "inh", pdate: "2010-05-01", pcost: "1000000", idate: "2024-08-01", sdate: "2026-09-01", sprice: "6000000" },
  { pdate: "2025-06-01", pcost: "5000000", sdate: "2026-06-01", sprice: "5500000", salary: "1500000" },
  { pdate: "2022-06-01", pcost: "5000000", sdate: "2026-06-01", sprice: "4500000" }, { pdate: "2015-06-10", pcost: "4500000", impa_1: "500000", sdate: "2026-08-20", sprice: "9000000" }];
(async () => {
  let oldHtml = "";
  try { oldHtml = OLD ? fs.readFileSync(path.join(OLD, "index.html"), "utf8") : require("child_process").execFileSync("git", ["show", "7ef296a:taxbachat/" + REL + "index.html"], { cwd: __dirname, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }); }
  catch (e) { console.log("SKIP property_easy: the old page is not in this copy of the repository"); process.exit(0); }
  const { srv, base } = await serve(), browser = await chromium.launch();
  let fail = 0, n = 0;
  const ok = (c, m) => { n++; if (!c) { fail++; console.log("FAIL " + m); } };
  // old: the old HTML with the scripts of this build, so only the form differs
  async function view(old, how, set) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, serviceWorkers: "block" }), p = await ctx.newPage();
    if (old) await p.route((u) => u.pathname.endsWith("/" + REL), (r) => r.fulfill({ contentType: "text/html", body: oldHtml }));
    if (how === "saved") await ctx.addInitScript((v) => localStorage.setItem("tb-t-property-capital-gains-calculator", JSON.stringify({ v, pid: "" })), set);
    await p.goto(base + REL + (how === "link" ? "?" + new URLSearchParams(set) : ""), { waitUntil: "load" });
    await p.waitForTimeout(250);
    const r = await p.evaluate(() => {
      const f = document.getElementById("tf"), boxes = [...f.querySelectorAll("input,select,textarea,.seg[data-seg]")], id = (e) => e.id || e.dataset.seg;
      // a closed fold still gives its boxes a size in Chrome, so ask for the fold itself
      const seen = (e) => !e.closest("details:not([open]),[hidden]") && e.getClientRects().length > 0;
      const val = (e) => e.dataset.seg ? e.querySelector('[aria-pressed="true"]').dataset.v : e.value, def = (e) => e.dataset.seg ? e.querySelector("button").dataset.v : e.defaultValue;
      return { all: boxes.map((e) => id(e) + "=" + val(e)).sort().join("|"), open: boxes.filter(seen).length,
        hid: boxes.filter((e) => val(e) !== def(e) && !seen(e)).map(id), top: Math.round(document.getElementById("tout").getBoundingClientRect().top + scrollY),
        out: ["tout", "trows", "twork", "thint", "tcmp", "tnotes", "tnext"].map((k) => { const e = document.getElementById(k); return e ? e.textContent.replace(/\s+/g, " ").trim() : ""; }).join(" # "), link: (document.querySelector('#tnext a[href*="advance-tax"]') || {}).href || "" };
    });
    await ctx.close();
    // The Ledger pages put the Copy, Share and Download row right under the answer, and name the fold: same answer, new order.
    r.out = r.out.replace(/Copy resultShare on WhatsApp.*?Download Excel \(\.xlsx\)|More detail/g, "");
    return r;
  }
  for (const how of ["link", "saved"]) for (const [i, s] of SETS.entries()) {
    const a = await view(true, how, s), b = await view(false, how, s), t = how + " set " + i;
    ok(a.all === b.all, t + ": boxes differ\n  " + a.all + "\n  " + b.all);
    ok(a.out === b.out && a.link === b.link, t + ": answer differs\n  " + a.out + "\n  " + b.out);
    ok(!b.hid.length, t + ": filled but not in view: " + b.hid);
    if (how === "link" && i < 3) console.log(t + ": boxes in view " + a.open + " -> " + b.open + ", answer starts at " + a.top + " -> " + b.top + " px (phone); answer text " + b.out.length + " characters");
  }
  console.log(fail ? fail + " of " + n + " checks failed" : "property_easy: " + n + " checks passed");
  await browser.close(); srv.close(); process.exit(fail ? 1 : 0);
})();

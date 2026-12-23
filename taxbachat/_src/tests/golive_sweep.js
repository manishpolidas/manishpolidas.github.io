// Go-live sweep: every built page (the sitemap index's sitemaps for every language, plus any other built page such
// as offline/ and embed/) at 320, 375 and 768px wide, calculators opened with their example values (tools.json).
// Fails on:
//   overflow   the document scrolls sideways (scrollWidth > innerWidth + 1)
//   wide       a table or pre wider than its parent with no scrolling box (overflow-x auto/scroll) around it
//   tap        a link or button in <main> under 24x24 CSS px (WCAG 2.2 2.5.8 minimum), unless it is a link inside a
//              line of text (the inline exception) or a 24px circle on it touches no other target (the spacing exception)
//   error      a console error or an uncaught page error
//   request    a failed same-origin request (network failure or HTTP 4xx/5xx), or any request to another origin
//   status     the page itself did not load with 200
//   example    a calculator opened with its example values shows no result
//   node taxbachat/_src/tests/golive_sweep.js [part-of-a-path ...] [--width=320,768] [--conc=6]
// Build first (python3 taxbachat/_src/build.py). Prints "FAIL <page> @<width>: <kind> ..." lines and a count per kind.
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const args = process.argv.slice(2);
const opt = (k, d) => { const a = args.find((x) => x.startsWith("--" + k + "=")); return a ? a.split("=")[1] : d; };
const WIDTHS = opt("width", "320,375,768").split(",").map(Number);
const CONC = +opt("conc", process.env.CONC || 6);
const filters = args.filter((a) => !a.startsWith("--"));

function pages() {
  const idx = fs.readFileSync(path.join(SITE, "sitemap.xml"), "utf8");
  const sm = /<sitemapindex/.test(idx) ? [...idx.matchAll(/<sitemap><loc>[^<]*\/([^\/<]+)<\/loc>/g)]
    .map((m) => fs.readFileSync(path.join(SITE, m[1]), "utf8")).join("\n") : idx;
  const set = new Set([...sm.matchAll(/<loc>[^<]*?\/taxbachat\/([^<]*)<\/loc>/g)].map((m) => m[1]));
  // built pages left out of the sitemaps (offline/, embed/ ...) are live too
  (function walk(d, rel) {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      if (!e.isDirectory() || e.name.startsWith("_") || e.name.startsWith(".")) continue;
      const r = rel + e.name + "/";
      if (fs.existsSync(path.join(d, e.name, "index.html"))) set.add(r);
      walk(path.join(d, e.name), r);
    }
  })(SITE, "");
  set.add("");
  return [...set].sort();
}

// Runs in the page; returns [[kind, message], ...].
function scan() {
  // Off-screen sections use content-visibility:auto, which skips their layout (stale boxes); lay everything out as
  // it is once scrolled to.
  const cv = document.createElement("style");
  cv.textContent = "*{content-visibility:visible!important}";
  document.head.appendChild(cv);
  const out = [], W = innerWidth;
  const cs = (e) => getComputedStyle(e);
  const name = (e) => {
    let s = e.tagName.toLowerCase();
    if (e.id) s += "#" + e.id; else if (typeof e.className === "string" && e.className.trim()) s += "." + e.className.trim().split(/\s+/).slice(0, 2).join(".");
    const t = (e.textContent || e.getAttribute("aria-label") || e.value || "").trim().replace(/\s+/g, " ").slice(0, 30);
    return t ? s + '("' + t + '")' : s;
  };
  const shown = (e) => {
    if (e.checkVisibility && !e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false;
    for (let d = e.parentElement && e.parentElement.closest("details:not([open])"); d; d = d.parentElement && d.parentElement.closest("details:not([open])")) {
      const s = d.querySelector(":scope > summary");
      if (!s || !s.contains(e)) return false;   // inside a closed <details>, only its summary shows
    }
    for (let x = e; x && x.nodeType === 1; x = x.parentElement) {
      const c = cs(x);
      if (c.display === "none" || c.visibility === "hidden" || +c.opacity === 0) return false;
      if (c.position === "absolute" && c.clip && c.clip !== "auto") return false;          // visually hidden
      if (c.clipPath && c.clipPath.startsWith("inset(50%")) return false;
    }
    const r = e.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const scroller = (e) => {
    for (let x = e; x && x !== document.documentElement; x = x.parentElement)
      if (/auto|scroll/.test(cs(x).overflowX)) return x;
    return null;
  };
  // 1. sideways scroll
  const sw = document.documentElement.scrollWidth;
  if (sw > W + 1) {
    const wide = [];
    document.querySelectorAll("body *").forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.right > W + 1 && r.width && cs(el).position !== "fixed" && !scroller(el.parentElement) && wide.length < 4) wide.push(name(el) + " to " + Math.round(r.right) + "px");
    });
    out.push(["overflow", "scrolls sideways " + sw + ">" + W + (wide.length ? ": " + wide.join(", ") : "")]);
  }
  // 2. tables and pre wider than their parent with nothing to scroll them
  for (const el of document.querySelectorAll("table, pre")) {
    if (!shown(el) || el.parentElement.closest("table")) continue;
    const p = el.parentElement, pr = p.getBoundingClientRect(), pc = cs(p);
    const inner = pr.width - parseFloat(pc.paddingLeft) - parseFloat(pc.paddingRight) - parseFloat(pc.borderLeftWidth) - parseFloat(pc.borderRightWidth);
    const w = Math.max(el.getBoundingClientRect().width, el.scrollWidth);
    if (w > inner + 1 && !scroller(el)) out.push(["wide", name(el).slice(0, 60) + " is " + Math.round(w) + "px in a " + Math.round(inner) + "px box, no overflow wrapper"]);
  }
  // 3. tap targets in main
  const main = document.querySelector("main");
  if (main) {
    const all = [...main.querySelectorAll("a[href], button, [role=button], input[type=button], input[type=submit], input[type=reset], summary")]
      .filter(shown).map((e) => ({ e, r: e.getBoundingClientRect() }));
    const inline = (e) => {
      if (e.tagName !== "A" || !/^inline/.test(cs(e).display) || cs(e).display === "inline-block" || cs(e).display === "inline-flex") return false;
      // in a sentence: its block has other text on the same line
      let b = e.parentElement;
      while (b && /^inline/.test(cs(b).display)) b = b.parentElement;
      if (!b) return false;
      const own = (e.textContent || "").trim().length, blk = (b.textContent || "").replace(/\s+/g, " ").trim().length;
      return blk > own + 1;
    };
    const small = all.filter((t) => (t.r.width < 24 - 0.01 || t.r.height < 24 - 0.01) && !inline(t.e));
    const cx = (t) => [t.r.left + t.r.width / 2, t.r.top + t.r.height / 2];
    const hitsRect = (c, r) => {
      const dx = Math.max(r.left - c[0], 0, c[0] - r.right), dy = Math.max(r.top - c[1], 0, c[1] - r.bottom);
      return dx * dx + dy * dy < 144;
    };
    const smallSet = new Set(small.map((t) => t.e));
    const seen = new Set();
    for (const t of small) {
      const c = cx(t);
      const clash = all.find((o) => o.e !== t.e && !o.e.contains(t.e) && !t.e.contains(o.e) &&
        (hitsRect(c, o.r) || (smallSet.has(o.e) && Math.hypot(c[0] - cx(o)[0], c[1] - cx(o)[1]) < 24)));
      if (!clash) continue;
      const k = name(t.e);
      if (seen.has(k)) continue;
      seen.add(k);
      out.push(["tap", k.slice(0, 70) + " is " + Math.round(t.r.width) + "x" + Math.round(t.r.height) + "px, too close to " + name(clash.e).slice(0, 50)]);
    }
  }
  const copy = document.getElementById("tcopy");
  return { probs: out, h1: !!document.querySelector("h1"), result: copy ? !copy.disabled : null,
    v: ((document.getElementById("tv") || {}).textContent || "").trim().slice(0, 80) };
}

(async () => {
  let rels = pages();
  if (filters.length) rels = rels.filter((r) => filters.some((f) => r.includes(f)));
  if (!rels.length) { console.log("No pages match " + filters.join(" ")); process.exit(1); }
  const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const bySlug = {};
  tools.forEach((t) => (bySlug[t.slug] = t));
  const { srv, base } = await serve();
  const origin = base.replace(/\/taxbachat\/$/, "");
  const browser = await chromium.launch();
  const ctxs = {};
  for (const w of WIDTHS)
    ctxs[w] = await browser.newContext({ viewport: { width: w, height: w < 600 ? 720 : 1024 }, deviceScaleFactor: 1,
      isMobile: true, hasTouch: true, serviceWorkers: "block" });
  const jobs = [];
  for (const rel of rels) for (const w of WIDTHS) jobs.push([rel, w]);
  const counts = {}, failedPages = new Set();
  let loads = 0, lines = 0;
  const t0 = Date.now();
  const report = (rel, w, kind, msg) => {
    counts[kind] = (counts[kind] || 0) + 1;
    failedPages.add(rel);
    if (++lines <= (process.env.ALL ? 1e9 : 400)) console.log("FAIL " + (rel || "(home)") + " @" + w + ": " + kind + " " + msg);
  };
  async function one(rel, w) {
    const t = bySlug[rel.replace(/\/$/, "").replace(/^[a-z]{2}\//, "")];
    const q = t && t.example && Object.keys(t.example).length
      ? "?" + Object.entries(t.example).map(([k, v]) => encodeURIComponent(k) + "=" + encodeURIComponent(v)).join("&") : "";
    const page = await ctxs[w].newPage();
    const errs = [];
    page.on("pageerror", (e) => errs.push(["error", "page error: " + e.message.slice(0, 160)]));
    page.on("console", (m) => { if (m.type() === "error") errs.push(["error", "console: " + m.text().slice(0, 160)]); });
    page.on("request", (r) => { const u = r.url(); if (!/^(data|blob|about):/.test(u) && !u.startsWith(origin + "/")) errs.push(["request", "calls out to " + u.slice(0, 120)]); });
    page.on("requestfailed", (r) => { if (r.url().startsWith(origin + "/")) errs.push(["request", "failed " + r.url().slice(origin.length) + " (" + ((r.failure() || {}).errorText || "") + ")"]); });
    page.on("response", (r) => { if (r.status() >= 400 && r.url().startsWith(origin + "/") && r.url() !== base + rel + q) errs.push(["request", r.status() + " " + r.url().slice(origin.length)]); });
    try {
      const res = await page.goto(base + rel + q, { waitUntil: "load", timeout: 30000 });
      if (!res || res.status() !== 200) errs.push(["status", "status " + (res && res.status())]);
      await page.waitForTimeout(300);
      const info = await page.evaluate(scan);
      for (const p of info.probs) errs.push(p);
      if (q && info.result === false) errs.push(["example", "example values show no result: " + info.v]);
    } catch (e) {
      errs.push(["error", "load: " + e.message.split("\n")[0].slice(0, 160)]);
    }
    const seen = new Set();
    for (const [k, m] of errs) { if (seen.has(k + m)) continue; seen.add(k + m); report(rel, w, k, m); }
    loads++;
    await page.close();
  }
  let next = 0;
  await Promise.all(Array.from({ length: CONC }, async () => { while (next < jobs.length) { const j = jobs[next++]; await one(j[0], j[1]); } }));
  await browser.close();
  srv.close();
  const secs = Math.round((Date.now() - t0) / 1000);
  const kinds = Object.keys(counts).sort();
  console.log(rels.length + " pages x " + WIDTHS.join("/") + "px = " + loads + " loads in " + secs + "s; " +
    (kinds.length ? kinds.map((k) => k + " " + counts[k]).join(", ") + "; " + failedPages.size + " page(s) failed" : "no problems"));
  process.exit(kinds.length ? 1 : 0);
})();

// Layout: nothing collides, spills or runs off screen, on every page, in every look, at phone, tablet and laptop widths.
//   node taxbachat/_src/tests/layout.js            all pages x 4 looks x 6 widths, plus the header sweep
//   node taxbachat/_src/tests/layout.js --quick    key pages only
//   node taxbachat/_src/tests/layout.js --header   header sweep only
//   --skin=calm,soft  --width=768,1024  limit the page pass; CONC=2 sets tabs in parallel
//   add --open to expand every collapsible section in the page body before checking
// Checks, per page: no sideways scroll; no visible text overlapping other text or a control it does not belong to;
// no text cut off by a box that hides overflow (unless it ends in an ellipsis); no text or control past the screen edge.
// Header sweep: every width 300-1920 (step 2) x look x light/dark x English/Hindi, with Menu and Look closed and open.
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const SKINS = ["classic"];  // Ledger: one look only
const WIDTHS = [[360, 780, true], [390, 844, true], [768, 1024, true], [1024, 768, true], [1366, 768, false], [1920, 1080, false]];
const QUICK = ["", "calculators/", "income-tax-calculator/", "hi/income-tax-calculator/", "old-vs-new/", "my/", "ask/", "calendar/",
  "salary/", "hi/", "family-return-tracker/", "tds-deductor-ledger/", "80c/", "states/", "all/"];
const args = process.argv.slice(2), only = args.find((a) => !a.startsWith("--"));

function allPages() {
  const out = [];
  (function walk(d, rel) {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      if (!e.isDirectory() || e.name.startsWith("_") || e.name === "assets") continue;
      const r = rel + e.name + "/";
      if (fs.existsSync(path.join(d, e.name, "index.html"))) out.push(r);
      walk(path.join(d, e.name), r);
    }
  })(SITE, "");
  return ["", ...out.sort()];
}

// Runs in the page. Returns a list of problems.
function scan(sel) {
  const ROOT = sel ? document.querySelector(sel) : document.body;
  const W = document.documentElement.clientWidth, probs = [];
  const name = (e) => {
    if (!e || e.nodeType !== 1) return "?";
    let s = e.tagName.toLowerCase();
    if (e.id) s += "#" + e.id; else if (e.classList.length) s += "." + [...e.classList].slice(0, 2).join(".");
    const t = (e.innerText || e.value || e.getAttribute("aria-label") || "").trim().replace(/\s+/g, " ").slice(0, 24);
    return t ? `${s}("${t}")` : s;
  };
  const csCache = new Map();
  const cs = (e) => { let c = csCache.get(e); if (!c) { c = getComputedStyle(e); csCache.set(e, c); } return c; };
  const hidden = (e) => {
    for (let x = e; x && x.nodeType === 1; x = x.parentElement) {
      const c = cs(x);
      if (c.display === "none" || c.visibility === "hidden" || c.visibility === "collapse" || +c.opacity === 0) return true;
      if (x.tagName === "DETAILS" && !x.open && x !== e) {
        // inside a closed <details>, only the summary shows
        let s = e; while (s && s.parentElement !== x) s = s.parentElement;
        if (!s || s.tagName !== "SUMMARY") return true;
      }
      if (c.clip && c.clip !== "auto" && c.position === "absolute") return true;           // visually hidden text
      if (c.clipPath && c.clipPath.startsWith("inset(50%")) return true;
    }
    return false;
  };
  // Layer: things in a fixed/sticky box or an open popup only compete with things in the same layer.
  const layer = (e) => {
    for (let x = e; x && x.nodeType === 1; x = x.parentElement) {
      const p = cs(x).position;
      if (p === "fixed" || (p === "absolute" && +cs(x).zIndex > 0)) return x;
    }
    return null;
  };
  // nearest ancestor that hides overflow (not one that scrolls)
  const clipper = (e) => {
    for (let x = e; x && x.nodeType === 1 && x !== document.body; x = x.parentElement) {
      const c = cs(x);
      if (/auto|scroll/.test(c.overflowX) || /auto|scroll/.test(c.overflowY)) return { scroll: x };
      if (/hidden|clip/.test(c.overflowX)) return { clip: x };
    }
    return {};
  };
  const items = [];
  const tw = document.createTreeWalker(ROOT, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (/\S/.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT)
  });
  const rg = document.createRange();
  for (let n; (n = tw.nextNode());) {
    const e = n.parentElement;
    if (!e || /^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|OPTION|TITLE)$/.test(e.tagName) || e.closest("svg,select,.skip")) continue;
    if (hidden(e)) continue;
    rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) if (r.width > 1 && r.height > 1) items.push({ k: "t", e, r: { l: r.left, r: r.right, t: r.top, b: r.bottom } });
  }
  for (const e of ROOT.querySelectorAll("input:not([type=hidden]),select,textarea,button")) {
    if (e.closest(".skip") || hidden(e)) continue;
    const r = e.getBoundingClientRect();
    if (r.width > 1 && r.height > 1) items.push({ k: "c", e, r: { l: r.left, r: r.right, t: r.top, b: r.bottom } });
  }
  // Cut each box down to what its clipping ancestors (overflow other than visible) let show; drop what is clipped away.
  const clipRect = new Map();
  const visibleIn = (e) => {
    if (clipRect.has(e)) return clipRect.get(e);
    let r = { l: -1e9, r: 1e9, t: -1e9, b: 1e9 };
    const p = e.parentElement;
    if (p && p !== document.documentElement) {
      r = Object.assign({}, visibleIn(p));
      const c = cs(p);
      if (c.overflowX !== "visible" || c.overflowY !== "visible") {
        const q = p.getBoundingClientRect();
        if (c.overflowX !== "visible") { r.l = Math.max(r.l, q.left); r.r = Math.min(r.r, q.right); }
        if (c.overflowY !== "visible") { r.t = Math.max(r.t, q.top); r.b = Math.min(r.b, q.bottom); }
      }
    }
    clipRect.set(e, r);
    return r;
  };
  for (let i = items.length - 1; i >= 0; i--) {
    const it = items[i];
    let v = visibleIn(it.e);
    // Text also stops at its own element's edge when that hides overflow (the one-line intro on phones).
    if (it.k === "t" && /hidden|clip/.test(cs(it.e).overflowY)) { const q = it.e.getBoundingClientRect(); v = { l: Math.max(v.l, q.left), r: Math.min(v.r, q.right), t: Math.max(v.t, q.top), b: Math.min(v.b, q.bottom) }; }
    // a control's own box also clips when it hides overflow, so use its parent's view for controls
    const r = { l: Math.max(it.r.l, v.l), r: Math.min(it.r.r, v.r), t: Math.max(it.r.t, v.t), b: Math.min(it.r.b, v.b) };
    if (r.r - r.l < 1 || r.b - r.t < 1) { items.splice(i, 1); continue; }
    it.full = it.r; it.r = r;
  }
  for (const it of items) it.L = layer(it.e);
  // Off screen and clipped
  const seen = new Set();
  for (const it of items) {
    const { scroll, clip } = clipper(it.e);
    if (scroll) continue;
    const key = name(it.e);
    const fr = it.full || it.r;
    if (fr.r > W + 1 || fr.l < -1) {
      if (!seen.has("o" + key)) { seen.add("o" + key); probs.push(`off screen by ${Math.round(fr.r > W ? fr.r - W : -fr.l)}px: ${key}`); }
    } else if (clip && it.k === "t") {
      const cr = clip.getBoundingClientRect(), c = cs(it.e);
      const over = Math.max(fr.r - cr.right, cr.left - fr.l);
      if (over > 2 && c.textOverflow !== "ellipsis" && cs(clip).textOverflow !== "ellipsis" && !seen.has("c" + key)) {
        seen.add("c" + key); probs.push(`text cut off by ${Math.round(over)}px: ${key} in ${name(clip)}`);
      }
    }
  }
  // Collisions, with a 40px grid so it stays fast
  const G = 40, grid = new Map();
  items.forEach((it, i) => {
    for (let gx = Math.floor(it.r.l / G); gx <= Math.floor(it.r.r / G); gx++)
      for (let gy = Math.floor(it.r.t / G); gy <= Math.floor(it.r.b / G); gy++) {
        const k = gx + "," + gy; let a = grid.get(k); if (!a) grid.set(k, (a = [])); a.push(i);
      }
  });
  const done = new Set();
  for (const ids of grid.values()) for (let x = 0; x < ids.length; x++) for (let y = x + 1; y < ids.length; y++) {
    const i = ids[x], j = ids[y], pk = i < j ? i + "," + j : j + "," + i;
    if (done.has(pk)) continue; done.add(pk);
    const a = items[i], b = items[j];
    if (a.e === b.e || a.L !== b.L) continue;
    if (a.e.contains(b.e) || b.e.contains(a.e)) {
      if (a.k === "c" || b.k === "c") continue;   // a control's own label or text
      if (a.k === "t" && b.k === "t") continue;   // inline runs of one paragraph
    }
    if (a.e.closest("label") && a.e.closest("label") === b.e.closest("label") && (a.k === "c" || b.k === "c")) continue;
    const ox = Math.min(a.r.r, b.r.r) - Math.max(a.r.l, b.r.l), oy = Math.min(a.r.b, b.r.b) - Math.max(a.r.t, b.r.t);
    if (ox <= 2 || oy <= 1) continue;
    if (a.k === "c" && b.k === "c" && (oy <= 2 || ox <= 2)) continue;   // controls sharing a 2px border
    // text boxes include the font's full ascent and descent, so neighbouring lines touch; need a real share of overlap
    const h = Math.min(a.r.b - a.r.t, b.r.b - b.r.t);
    if (a.k === "t" && b.k === "t" && oy < 0.34 * h) continue;
    if ((a.k === "c") !== (b.k === "c") && oy < 0.25 * h) continue;
    probs.push(`collision ${Math.round(ox)}x${Math.round(oy)}px: ${name(a.e)} / ${name(b.e)}`);
  }
  if (document.documentElement.scrollWidth > W + 1) probs.unshift(`sideways scroll ${document.documentElement.scrollWidth}>${W}`);
  return [...new Set(probs)];
}

(async () => {
  const { srv, base } = await serve();
  const origin = base.replace(/taxbachat\/$/, "");
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const report = [];
  const bad = (m) => { fail++; report.push(m); if (fail <= (process.env.ALL ? 1e9 : 200)) console.log("FAIL " + m); };

  // 1. Header sweep
  if (!args.includes("--pages")) {
    for (const skin of SKINS) for (const scheme of ["light", "dark"]) for (const rel of ["", "hi/"]) {
      const ctx = await browser.newContext({ viewport: { width: 1920, height: 900 }, colorScheme: scheme, serviceWorkers: "block" });
      await ctx.addInitScript((k) => { try { localStorage.setItem("tb-skin", k); localStorage.setItem("tb-mine", "[]"); } catch (e) {} }, skin);
      const page = await ctx.newPage();
      await page.goto(base + rel, { waitUntil: "load" });
      for (let w = 300; w <= 1920; w += 2) {
        await page.setViewportSize({ width: w, height: 900 });
        const probs = await page.evaluate(({ fn }) => {
          const f = new Function("return (" + fn + ")")();
          const out = [];
          const hdr = document.querySelector("header");
          const keep = (list) => list;
          out.push(...f("header"));
          const hb = hdr.getBoundingClientRect();
          if (hb.height > (innerWidth <= 640 ? 140 : 110)) out.push(`header is ${Math.round(hb.height)}px tall`);
          for (const id of ["details.menu", "#look"]) {
            const d = document.querySelector(id); if (!d) continue;
            d.open = true;
            const pop = d.querySelector(".mp,.lp"), r = pop.getBoundingClientRect();
            if (r.right > innerWidth + 1 || r.left < -1) out.push(`${id} popup off screen (${Math.round(r.left)}..${Math.round(r.right)})`);
            if (r.width < 150) out.push(`${id} popup only ${Math.round(r.width)}px wide`);
            out.push(...f("header").filter((p) => /collision|cut off/.test(p)).map((p) => id + " open: " + p));
            d.open = false;
          }
          return keep(out);
        }, { fn: scan.toString() });
        n++;
        if (probs.length) bad(`header ${skin}/${scheme}/${rel || "en"}/${w}: ${probs.slice(0, 4).join("; ")}`);
      }
      await ctx.close();
    }
    console.log(`header sweep: ${n} widths checked, ${fail} failing`);
  }
  if (args.includes("--header")) { await browser.close(); srv.close(); process.exit(fail ? 1 : 0); }

  // 2. Every page
  let pages = args.includes("--quick") ? QUICK : allPages();
  if (only) pages = pages.filter((p) => p.includes(only));
  pages = pages.filter((p) => !p || fs.existsSync(path.join(SITE, p, "index.html")));
  const jobs = [];
  const val = (k) => { const a = args.find((x) => x.startsWith(k + "=")); return a ? a.slice(k.length + 1).split(",") : null; };
  const onlySkins = val("--skin"), onlyW = val("--width");
  for (const skin of SKINS) for (const [vw, vh, touch] of WIDTHS) {
    if (onlySkins && !onlySkins.includes(skin)) continue;
    if (onlyW && !onlyW.includes(String(vw))) continue;
    jobs.push({ skin, vw, vh, touch });
  }
  const CONC = +(process.env.CONC || 4);
  let pn = 0;
  for (const job of jobs) {
    const ctx = await browser.newContext({ viewport: { width: job.vw, height: job.vh }, hasTouch: job.touch, colorScheme: "light", serviceWorkers: "block" });
    await ctx.addInitScript((k) => { try { localStorage.setItem("tb-skin", k); } catch (e) {} }, job.skin);
    await ctx.route((u) => !u.href.startsWith(origin), (r) => r.abort());
    const queue = pages.slice();
    await Promise.all(Array.from({ length: CONC }, async () => {
      const page = await ctx.newPage();
      for (let rel; (rel = queue.shift()) !== undefined;) {
        const tag = `${job.skin}/${job.vw}/${rel || "home"}${args.includes("--open") ? " (open)" : ""}`;
        try {
          const res = await page.goto(base + rel, { waitUntil: "load", timeout: 30000 });
          await page.evaluate(() => document.fonts && document.fonts.ready);
          await page.addStyleTag({ content: "*{content-visibility:visible!important}" });
          if (args.includes("--open")) await page.evaluate(() => document.querySelectorAll("main details:not([open])").forEach((d) => { d.open = true; }));
          await page.waitForTimeout(60);
          pn++;
          if (!res || res.status() !== 200) { bad(tag + ": status " + (res && res.status())); continue; }
          const probs = await page.evaluate(({ fn }) => new Function("return (" + fn + ")")()(), { fn: scan.toString() });
          if (probs.length) bad(`${tag}: ${probs.slice(0, 5).join("; ")}${probs.length > 5 ? ` (+${probs.length - 5} more)` : ""}`);
        } catch (e) { bad(tag + ": " + e.message.split("\n")[0]); }
      }
      await page.close();
    }));
    await ctx.close();
    console.log(`  ${job.skin} ${job.vw}px done (${pn} loads, ${fail} failing so far)`);
  }
  fs.writeFileSync(process.env.REPORT || path.join(require("os").tmpdir(), "tb-layout-report.txt"), report.join("\n"));
  console.log(`layout: ${n} header widths + ${pn} page loads, ${fail} failed`);
  await browser.close(); srv.close();
  process.exit(fail ? 1 : 0);
})();

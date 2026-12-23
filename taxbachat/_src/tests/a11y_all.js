// WCAG 2.1 AA checks on EVERY page people use: every calculator (tools.json, opened with its example values), every
// break page (breaks.json), the guides hub and each guide, Ask, the home page, the glossary, i-just and every hi/ page.
// The checks of tests/a11y_new.js (its probe() and ring() are reused), run on <main> of each page:
//   - every visible input, select and textarea has an accessible name; buttons and links too (1.3.1, 4.1.2)
//   - calculators: a result region marked aria-live="polite" (or role=status); no live region inside another, no two
//     saying the same thing, at most one assertive region (4.1.3)
//   - one h1, first, and no skipped heading level (1.3.1)
//   - every id on the page is unique (4.1.1)
//   - landmarks: one <main>, a banner header and a contentinfo footer outside it, every <nav> named when there are
//     several, no visible text outside a landmark (skip link and fixed overlays aside) (1.3.1, 2.4.1)
//   - keyboard: no positive tabindex; Tab from just before <main> reaches every stop in page order, each with a focus
//     ring 3:1 or better against its background (2.4.3, 2.4.7, 1.4.11). The Tab budget is the number of stops plus
//     3 per date field (day, month, year) plus a little slack.
//   - text contrast 4.5:1 (3:1 large) in the classic light look, and in a second look that rotates page by page over
//     calm, editorial, soft and classic, light and dark, so every look is covered across the pages (1.4.3)
//   - reduced motion (the second look's context asks for it): no transition or animation time, no smooth scrolling
//   - every visible <img> has an alt attribute; every visible <svg> is aria-hidden / role=presentation, or role=img with
//     a name (aria-label, aria-labelledby or <title>) (1.1.1)
// The site-wide chrome (header, footer, skip link) is checked once, on the home page, so a site-wide problem fails one
// line, not 460.
//   node taxbachat/_src/tests/a11y_all.js [part-of-a-path ...]   (build first; a path filter runs only matching pages;
//   "home" is the home page; A11Y_VERBOSE=1 prints the stops and headings of each page)
// Six pages run at once. The runtime is printed at the end (about 6-9 minutes for all pages); tests/all.py runs it in
// full mode only (it is too slow for --fast), and so it is part of tests/release_gate.py.
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const { probe, ring } = require("./a11y_new");

const SITE = path.resolve(__dirname, "../..");
const PAR = 6;
// Known site-wide problems, in files this test's owner does not edit (static/skins/*.css). They are printed as KNOWN and
// do not fail the run; A11Y_STRICT=1 makes them fail. Remove an entry once its fix is in.
//  - editorial look, dark: inside the orange result plate (.out) a dark panel (.hint, .tt table, .sd-box, a cell's
//    <small>, a what-changed card) keeps the plate's dark text and focus colour (editorial.css ".out a", ".out small",
//    ".out p" ... use var(--onAcc)): text and rings at 1.08:1.
//  - calm look: the home page's dark band (#agent, .band.dark) keeps the calm focus colour, 2.70:1 on the navy band
//    (editorial.css has ".dark :focus-visible{outline-color:...}"; calm.css has none).
const KNOWN = [
  /^\S+ editorial\/dark reduced-motion: (contrast|focus ring under 3:1): .*\b1\.08\b/,
  /^\(home\) calm\/(light|dark) reduced-motion: focus ring under 3:1: /,
];
const SECOND = [["calm", "light"], ["editorial", "dark"], ["soft", "light"], ["classic", "dark"],
                ["calm", "dark"], ["editorial", "light"], ["soft", "dark"]];

function pages() {
  const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const breaks = JSON.parse(fs.readFileSync(path.join(SITE, "breaks.json"), "utf8")).breaks;
  const q = (t) => t && t.example && Object.keys(t.example).length
    ? Object.entries(t.example).map(([k, v]) => encodeURIComponent(k) + "=" + encodeURIComponent(v)).join("&") : "";
  const bySlug = {}; tools.forEach((t) => (bySlug[t.slug] = t));
  const out = [{ rel: "", kind: "home" }, { rel: "ask/", kind: "ask" }, { rel: "glossary/", kind: "page" }, { rel: "i-just/", kind: "page" },
    { rel: "guides/", kind: "page" }];
  for (const d of fs.readdirSync(path.join(SITE, "guides")).sort())
    if (fs.existsSync(path.join(SITE, "guides", d, "index.html"))) out.push({ rel: "guides/" + d + "/", kind: "page" });
  for (const t of tools) out.push({ rel: t.slug + "/", kind: "tool", q: q(t) });
  for (const b of breaks) out.push({ rel: b.slug + "/", kind: "break" });
  out.push({ rel: "hi/", kind: "page" });
  for (const d of fs.readdirSync(path.join(SITE, "hi")).sort())
    if (fs.existsSync(path.join(SITE, "hi", d, "index.html"))) out.push({ rel: "hi/" + d + "/", kind: bySlug[d] ? "tool" : "page", q: q(bySlug[d]) });
  const seen = new Set();
  return out.filter((p) => !seen.has(p.rel) && seen.add(p.rel) && fs.existsSync(path.join(SITE, p.rel, "index.html")));
}

// Runs in the page: ids, landmarks, live regions, images and svg (scope: main, or the chrome outside it).
function extra(chrome) {
  const txt = (s) => String(s || "").replace(/\s+/g, " ").trim();
  const vis = (e) => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none" && !e.closest("[hidden],[aria-hidden=true]"); };
  const desc = (e) => e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + (e.className && typeof e.className === "string" && e.className.trim() ? "." + e.className.trim().split(/\s+/).join(".") : "") +
    " '" + txt(e.textContent || e.getAttribute("aria-label")).slice(0, 30) + "'";
  const main = document.querySelector("main");
  const inScope = (e) => chrome ? !(main && main.contains(e)) : !!(main && main.contains(e));
  const r = { ids: [], land: [], live: [], img: [], polite: 0 };
  // ids
  const cnt = {};
  document.querySelectorAll("[id]").forEach((e) => { if (e.id) cnt[e.id] = (cnt[e.id] || 0) + 1; });
  r.ids = Object.keys(cnt).filter((k) => cnt[k] > 1).map((k) => k + " x" + cnt[k]);
  // landmarks
  const mains = document.querySelectorAll("main,[role=main]");
  if (mains.length !== 1) r.land.push(mains.length + " main landmarks");
  const top = (sel) => [...document.querySelectorAll(sel)].filter((e) => !e.parentElement.closest("main,article,aside,nav,section,header,footer"));
  if (!top("body > header, header[role=banner], [role=banner]").length && !top("header").length) r.land.push("no banner header");
  if (!top("footer,[role=contentinfo]").length) r.land.push("no contentinfo footer");
  const navs = [...document.querySelectorAll("nav,[role=navigation]")].filter(vis);
  if (navs.length > 1) {
    const nm = navs.map((n) => txt(n.getAttribute("aria-label") || (n.getAttribute("aria-labelledby") && [...n.getAttribute("aria-labelledby").split(/\s+/)].map((i) => (document.getElementById(i) || {}).textContent).join(" "))));
    navs.forEach((n, i) => { if (!nm[i]) r.land.push("unnamed nav " + desc(n)); else if (nm.indexOf(nm[i]) !== i) r.land.push("two navs named '" + nm[i] + "'"); });
  }
  if (chrome) {
    const LM = "header,nav,main,footer,aside,[role=banner],[role=navigation],[role=main],[role=contentinfo],[role=complementary],[role=region],[role=dialog],dialog,form[aria-label],section[aria-label],section[aria-labelledby]";
    const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const loose = new Set();
    for (let n = walk.nextNode(); n; n = walk.nextNode()) {
      const p = n.parentElement;
      if (!txt(n.textContent) || !p || !vis(p) || p.closest(LM) || p.closest("script,style,noscript,template,a.skip,[class*=skip]")) continue;
      let fixed = false;
      for (let e = p; e && e !== document.body; e = e.parentElement) { const ps = getComputedStyle(e).position; if (ps === "fixed" || ps === "sticky") { fixed = true; break; } }
      if (!fixed) loose.add(desc(p));
    }
    loose.forEach((d) => r.land.push("text outside a landmark: " + d));
  }
  // live regions (every one, shown or not: an empty result region has no size yet)
  const LIVE = "[aria-live]:not([aria-live=off]),[role=status],[role=alert],[role=log]";
  const lives = [...document.querySelectorAll(LIVE)].filter((e) => !e.closest("[hidden]") || e.getAttribute("aria-live") === "polite");
  r.polite = lives.filter((e) => inScope(e) && (e.getAttribute("aria-live") === "polite" || (!e.hasAttribute("aria-live") && /status|log/.test(e.getAttribute("role"))))).length;
  lives.forEach((l) => { if (inScope(l) && l.parentElement && l.parentElement.closest(LIVE)) r.live.push("nested: " + desc(l)); });
  const asr = lives.filter((e) => inScope(e) && (e.getAttribute("aria-live") === "assertive" || (e.getAttribute("role") === "alert" && !e.hasAttribute("aria-live"))));
  if (asr.length > 1) r.live.push(asr.length + " assertive regions: " + asr.map(desc).join(", "));
  // images and svg
  document.querySelectorAll("img,svg").forEach((e) => {
    if (!inScope(e) || !vis(e)) return;
    if (e.tagName === "IMG") { if (!e.hasAttribute("alt")) r.img.push("img without alt " + (e.getAttribute("src") || "").slice(-40)); return; }
    if (e.parentElement && e.parentElement.closest("svg")) return;
    const role = e.getAttribute("role");
    if (role === "presentation" || role === "none") return;
    const named = txt(e.getAttribute("aria-label")) || (e.getAttribute("aria-labelledby") && txt(e.getAttribute("aria-labelledby").split(/\s+/).map((i) => (document.getElementById(i) || {}).textContent).join(" "))) ||
      txt((e.querySelector(":scope > title") || {}).textContent);
    if (role === "img" && named) return;
    if (role === "img") { r.img.push("svg role=img with no name " + desc(e)); return; }
    if (named) { r.img.push("named svg without role=img " + desc(e)); return; }
    r.img.push("svg neither aria-hidden nor named " + desc(e) + " in " + desc(e.parentElement));
  });
  return r;
}

// Runs in the page: number the Tab stops of the scope, put a start stop before it and log focus as Tab moves.
function stopsOf(sel) {
  const s = document.querySelector(sel);
  const vis = (e) => { const r = e.getBoundingClientRect(), d = e.closest("details:not([open])");
    return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== "hidden" && !e.closest("[hidden],[inert]") &&
      !(d && !(e.tagName === "SUMMARY" && e.parentElement === d)); };
  const all = [...s.querySelectorAll("a[href],button:not(:disabled),input:not([type=hidden]):not(:disabled),select:not(:disabled),textarea:not(:disabled),summary,iframe,[tabindex],[contenteditable=true]")]
    .filter((e) => e.tabIndex >= 0 && vis(e));
  // radio groups: one stop per group (the checked one, else the first)
  const groups = {}, keep = [];
  for (const e of all) {
    if (e.type === "radio" && e.name) {
      const g = groups[e.name] || (groups[e.name] = []); g.push(e); if (g.length > 1) continue;
    }
    keep.push(e);
  }
  for (const name in groups) {
    const g = groups[name], pick = g.find((x) => x.checked) || g[0];
    if (pick !== g[0]) keep[keep.indexOf(g[0])] = pick;
  }
  keep.forEach((e, i) => e.setAttribute("data-a11y-i", i));
  const st = document.createElement("span"); st.tabIndex = 0; st.id = "a11y-start"; s.parentNode.insertBefore(st, s);
  window.__a11yLog = []; window.__a11yDone = false;
  document.addEventListener("focusin", (ev) => {
    if (window.__a11yDone) return;
    const e = ev.target;
    if (e === st) return;
    if (!e.hasAttribute || !e.hasAttribute("data-a11y-i")) { if (window.__a11yLog.length || !s.contains(e)) window.__a11yDone = true; return; }
    const f = ring2(e), last = window.__a11yLog[window.__a11yLog.length - 1];
    if (last && last.i === f.i) return;
    window.__a11yLog.push(f);
  }, true);
  return { n: keep.length, dates: keep.filter((e) => /^(date|month|week|time|datetime-local)$/.test(e.type)).length };
}

// Runs in the page: ring() of tests/a11y_new.js, except for a visually hidden control (a file input at opacity 0 inside
// its label button): there the ring people see is the label's (:focus-within), against what is behind the label.
function ring2(e) {
  e = e || document.activeElement;
  const f = ring(e); if (!f) return f;
  const s = getComputedStyle(e), r = e.getBoundingClientRect();
  if (!(parseFloat(s.opacity) === 0 || (r.width <= 1 && r.height <= 1))) return f;
  const l = e.closest("label") || (e.labels && e.labels[0]); if (!l) return f;
  const ls = getComputedStyle(l), rgb = (x) => (x.match(/[\d.]+/g) || []).slice(0, 3).map(Number);
  let bg = null;
  for (let n = l.parentElement; n; n = n.parentElement) { const m = (getComputedStyle(n).backgroundColor.match(/[\d.]+/g) || []).map(Number); if (m.length === 3 || (m.length > 3 && m[3] === 1)) { bg = m.slice(0, 3); break; } }
  if (!bg) bg = getComputedStyle(document.documentElement).colorScheme.includes("dark") ? [18, 20, 23] : [255, 255, 255];
  f.ring = (ls.outlineStyle !== "none" && parseFloat(ls.outlineWidth) > 0) || (ls.boxShadow && ls.boxShadow !== "none");
  f.oc = ls.outlineStyle !== "none" ? rgb(ls.outlineColor) : null; f.bg = bg; f.d += " (its label's ring)";
  return f;
}

const lumv = (c) => { const [r, g, b] = c.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const rat = (a, b) => { const x = lumv(a), y = lumv(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };

(async () => {
  const t0 = Date.now();
  const filters = process.argv.slice(2);
  let list = pages();
  const order = new Map(list.map((p, i) => [p.rel, i]));   // the second look follows the page's place in the full list
  if (filters.length) list = list.filter((p) => filters.some((f) => p.rel.includes(f) || (f === "home" && p.rel === "")));
  if (!list.length) { console.log("No pages match " + filters.join(" ")); process.exit(1); }
  const { srv, base } = await serve();
  let browser = await chromium.launch();
  let fail = 0, checks = 0;
  const failedPages = new Set();
  const ok = (c, m, rel) => { checks++; if (!c) { fail++; failedPages.add(rel); console.log("FAIL " + m); } };
  const lst = (tag, what, xs, rel) => ok(!xs.length, tag + ": " + what + ": " + xs.slice(0, 6).join(" | ") + (xs.length > 6 ? " (+" + (xs.length - 6) + ")" : ""), rel);
  const looksSeen = new Set();
  let relaunch = null, restarts = 0, known = 0;

  const open = async (ctx, p) => {
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.goto(base + p.rel + (p.q ? "?" + p.q : ""), { waitUntil: "load", timeout: 120000 });
    await page.addScriptTag({ content: ring.toString() + "\n" + ring2.toString() });
    await page.waitForTimeout(200);
    return { page, errs };
  };
  const skinCtx = async (R, skin, scheme, more = {}) => {
    const ctx = await browser.newContext(Object.assign({ viewport: { width: 1280, height: 900 }, serviceWorkers: "block", colorScheme: scheme }, more));
    R.ctxs.push(ctx);
    await ctx.addInitScript((k) => { try { if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
    return ctx;
  };

  // One page. Its results are kept apart (R) so that a page whose browser died part-way can be run again from scratch.
  const one = async (p, R) => {
    const ok = (c, m) => { R.checks++; if (!c) R.fails.push(m); };
    const lst = (tag, what, xs) => ok(!xs.length, tag + ": " + what + ": " + xs.slice(0, 6).join(" | ") + (xs.length > 6 ? " (+" + (xs.length - 6) + ")" : ""));
    const rel = p.rel, name = rel || "(home)";
    // 1. classic light: structure, names, live regions, ids, landmarks, images, keyboard, contrast
    {
      const ctx = await skinCtx(R, "classic", "light");
      const tag = name + " classic/light";
      const { page, errs } = await open(ctx, p);
      const r = await page.evaluate(probe, "main");
      ok(!r.missing, tag + ": no <main>", rel);
      if (!r.missing) {
        lst(tag, "inputs with no label", r.label, rel);
        lst(tag, "buttons/links with no name", r.names, rel);
        lst(tag, "live regions", r.live, rel);
        const h = r.headings, skips = h.filter((l, i) => i && l > h[i - 1] + 1);
        ok(h.filter((l) => l === 1).length === 1 && h[0] === 1 && !skips.length, tag + ": headings " + h.join(","), rel);
        lst(tag, "contrast", r.contrast, rel);
        const x = await page.evaluate(extra, false);
        lst(tag, "duplicate ids", x.ids, rel);
        lst(tag, "landmarks", x.land, rel);
        lst(tag, "live regions", x.live, rel);
        lst(tag, "images/svg without a text alternative", x.img, rel);
        if (p.kind === "tool") ok(x.polite >= 1, tag + ": no aria-live=polite result region in <main>", rel);
        if (p.kind === "home") {   // the site-wide chrome, once
          const c = await page.evaluate(extra, true);
          lst("site chrome (home)", "landmarks", c.land, rel);
          lst("site chrome (home)", "images/svg without a text alternative", c.img, rel);
          lst("site chrome (home)", "live regions", c.live, rel);
          for (const sel of ["header", "footer"]) {
            const rc = await page.evaluate(probe, sel);
            if (rc.missing) continue;
            lst("site chrome (home) " + sel, "inputs with no label", rc.label, rel);
            lst("site chrome (home) " + sel, "buttons/links with no name", rc.names, rel);
            lst("site chrome (home) " + sel, "contrast", rc.contrast, rel);
          }
        }
        // keyboard
        const pos = await page.evaluate(() => [...document.querySelectorAll("[tabindex]")].filter((e) => e.tabIndex > 0).length);
        ok(pos === 0, tag + ": " + pos + " elements with a positive tabindex", rel);
        const st = await page.evaluate(stopsOf, "main");
        await page.focus("#a11y-start");
        const budget = st.n + 3 * st.dates + 6;
        for (let i = 0; i < budget; i++) {
          await page.keyboard.press("Tab");
          if (i % 25 === 24 && await page.evaluate(() => window.__a11yDone)) break;
        }
        const seen = await page.evaluate(() => window.__a11yLog);
        // a stop with no ring in its computed style: compare a picture of it with and without focus
        for (const f of seen.filter((f) => !f.ring)) {
          const el = await page.$("[data-a11y-i='" + f.i + "']"), bb = el && await el.boundingBox();
          if (!bb) continue;
          await page.evaluate((i) => { window.__a11yDone = true; document.querySelector("[data-a11y-i='" + i + "']").scrollIntoView({ block: "center" }); }, f.i);
          const bb2 = await el.boundingBox();
          const clip = { x: Math.max(0, bb2.x - 4), y: Math.max(0, bb2.y - 4), width: bb2.width + 8, height: bb2.height + 8 };
          await page.focus("#a11y-start"); await page.keyboard.press("Tab");
          await page.evaluate((i) => document.querySelector("[data-a11y-i='" + i + "']").focus(), f.i);
          const a = await page.screenshot({ clip });
          await page.evaluate(() => document.activeElement.blur());
          const b = await page.screenshot({ clip });
          f.ring = !a.equals(b);
        }
        ok(seen.length === st.n, tag + ": Tab reached " + seen.length + " of " + st.n + " stops (budget " + budget + ")" +
          (seen.length < st.n ? ", first missed: " + await page.evaluate((s) => { const e = [...document.querySelectorAll("[data-a11y-i]")].find((x) => !s.includes(+x.getAttribute("data-a11y-i"))); return e ? e.outerHTML.slice(0, 120) : ""; }, seen.map((f) => f.i)) : ""), rel);
        if (process.env.A11Y_VERBOSE) console.log("  " + tag + ": " + st.n + " stops (" + st.dates + " date fields), Tab reached " + seen.length + ", " + r.headings.length + " headings");
        const bad = seen.findIndex((f, i) => f.i !== i);
        ok(bad < 0, tag + ": Tab order goes wrong at stop " + bad + ": " + seen.slice(Math.max(0, bad - 1), bad + 3).map((f) => f.i + " " + f.d).join(" -> "), rel);
        lst(tag, "no focus ring", seen.filter((f) => !f.ring).map((f) => f.d), rel);
        lst(tag, "focus ring under 3:1", seen.filter((f) => f.oc && rat(f.oc, f.bg) < 3).map((f) => f.d + " " + rat(f.oc, f.bg).toFixed(2)), rel);
      }
      ok(!errs.length, tag + ": page errors " + errs.join(" | "), rel);
      await ctx.close();
    }
    // 2. the second look, with reduced motion: contrast, focus rings, motion
    {
      const [skin, scheme] = SECOND[order.get(rel) % SECOND.length];
      looksSeen.add(skin);
      const ctx = await skinCtx(R, skin, scheme, { reducedMotion: "reduce" });
      const tag = name + " " + skin + "/" + scheme + " reduced-motion";
      const { page, errs } = await open(ctx, p);
      const sk = await page.evaluate(() => document.documentElement.getAttribute("data-skin") || "classic");
      ok(sk === skin, tag + ": look is " + sk, rel);
      const r = await page.evaluate(probe, "main");
      if (!r.missing) {
        lst(tag, "contrast", r.contrast, rel);
        lst(tag, "still moves", r.motion, rel);
        ok(!r.smooth, tag + ": smooth scrolling", rel);
        await page.evaluate(stopsOf, "main");
        await page.focus("#a11y-start"); await page.keyboard.press("Tab");   // keyboard mode, so :focus-visible applies
        const seen = await page.evaluate(() => [...document.querySelectorAll("[data-a11y-i]")].map((e) => { e.focus({ preventScroll: true }); return ring2(e); }));
        lst(tag, "focus ring under 3:1", seen.filter((f) => f.oc && rat(f.oc, f.bg) < 3).map((f) => f.d + " " + rat(f.oc, f.bg).toFixed(2)), rel);
      }
      ok(!errs.length, tag + ": page errors " + errs.join(" | "), rel);
      await ctx.close();
    }
  };

  const q = list.slice();
  await Promise.all(Array.from({ length: PAR }, async () => {
    while (q.length) {
      const p = q.shift();
      let R;
      for (let tries = 0; tries < 2; tries++) {
        R = { checks: 0, fails: [], ctxs: [] };
        const b0 = browser;
        try { await one(p, R); break; } catch (e) {
          R.fails.push((p.rel || "(home)") + ": test crashed: " + String(e.message || e).split("\n")[0]);
          // the browser itself went away (a loaded machine): start another (once for all workers) and run the page again
          if (b0.isConnected()) break;
          if (browser === b0 && !relaunch) relaunch = chromium.launch().then((b) => { browser = b; relaunch = null; restarts++; });
          if (relaunch) await relaunch;
        } finally { for (const c of R.ctxs) await c.close().catch(() => {}); }
      }
      checks += R.checks;
      R.fails.forEach((m) => {
        if (!process.env.A11Y_STRICT && KNOWN.some((re) => re.test(m))) { known++; console.log("KNOWN (site-wide) " + m); return; }
        fail++; failedPages.add(p.rel); console.log("FAIL " + m);
      });
    }
  }));
  if (!filters.length) ok(looksSeen.size === 4, "second looks covered: " + [...looksSeen].join(", "), "");

  await browser.close().catch(() => {}); srv.close();
  const secs = Math.round((Date.now() - t0) / 1000);
  if (fail) console.log(failedPages.size + " page(s) with failures: " + [...failedPages].map((r) => r || "(home)").join(" "));
  console.log((fail ? fail + " of " + checks + " checks failed" : "a11y_all: " + checks + " checks passed") +
    " on " + list.length + " pages" + (known ? ", " + known + " known site-wide (see KNOWN in the test)" : "") + (restarts ? " (browser restarted " + restarts + "x)" : "") + " in " + Math.floor(secs / 60) + "m" + (secs % 60) + "s");
  process.exit(fail ? 1 : 0);
})();

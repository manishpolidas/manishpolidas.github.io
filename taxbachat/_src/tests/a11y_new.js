// WCAG 2.1 AA checks on the newer features: the phone result bar (static/rbar.js), the "How we worked it out" panel,
// the before-31-march-checklist page, tax-year-converter, ppf-ssy-keep-alive-checker, tds-rest-of-year-calculator, the
// 31 December deadline card on the home page and the filing-season strip. Targeted checks (axe-core is not a dependency):
//   - every visible input, select and textarea has an accessible name (1.3.1, 4.1.2)
//   - every visible button and link has an accessible name (2.4.4, 4.1.2)
//   - keyboard focus: no positive tabindex, Tab follows the page order, every stop shows a focus ring (2.4.3, 2.4.7)
//     whose colour is 3:1 or better against the background (1.4.11)
//   - text contrast 4.5:1 (3:1 for large text) in all 4 looks, light and dark (1.4.3)
//   - one h1 per page and no skipped heading level (1.3.1)
//   - live regions: none inside another, no two saying the same thing, the bar is not one (4.1.3)
//   - reflow: 1280px at 200% (640 CSS px) and 320px wide, nothing cut off or scrolling sideways (1.4.10)
//   - reduced motion: no transition or animation time, no smooth scrolling (2.3.3, best practice)
// The browser clock is pinned per page (the deadline card shows until 31 December 2026, the season strip from 1 April
// 2027) as tests/deadline_card.js does.
//   node taxbachat/_src/tests/a11y_new.js       (build first)
const { chromium } = require("playwright");
const serve = require("./serve");

const LOOKS = ["classic", "calm", "editorial", "soft"];
const DEC = "2026-12-22T12:00:00+05:30", SEASON = "2027-05-10T12:00:00+05:30";
// name, page, query, clock, scope (CSS selector of the feature), viewport width, set-up in the page
const CASES = [
  { name: "checklist", rel: "before-31-march-checklist/", when: DEC, scope: "main",
    setup: async (p) => { for (const v of ["sal", "inv"]) await p.check(`input[name=ye-who][value=${v}]`); } },
  { name: "tax-year-converter", rel: "tax-year-converter/", q: "by=date&when=2026-03-15", when: DEC, scope: "main", work: true },
  { name: "keep-alive", rel: "ppf-ssy-keep-alive-checker/", q: "ppf=true&ppf_miss=0&ssy=true&ssy_miss=2&ssy_yrs=6", when: DEC, scope: "main", work: true },
  { name: "tds-rest", rel: "tds-rest-of-year-calculator/", q: "tax=120000&tds=80000&months=3", when: DEC, scope: "main", work: true },
  { name: "work-panel", rel: "income-tax-calculator/", q: "salary=1800000&c80=150000&home=200000", when: DEC, scope: "#tworkw", work: true },
  { name: "deadline-card", rel: "", when: DEC, scope: ".dlcard" },
  { name: "home-soon", rel: "", when: DEC, scope: "#soon" },
  { name: "home-soon-390", rel: "", when: "2027-03-01T10:00:00+05:30", scope: "#soon", width: 390 },
  { name: "season-strip", rel: "income-tax-calculator/", when: SEASON, scope: "#season" },
  { name: "phone-bar", rel: "income-tax-calculator/", q: "salary=1800000&c80=150000&home=200000", when: DEC, scope: "#rbar", width: 390 },
];

// Runs in the page: everything that needs the DOM and computed styles.
function probe(scopeSel) {
  const scope = document.querySelector(scopeSel);
  if (!scope) return { missing: true };
  const vis = (e) => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none" && !e.closest("[hidden],[aria-hidden=true]"); };
  const txt = (s) => String(s || "").replace(/\s+/g, " ").trim();
  const byIds = (ids) => txt(ids.split(/\s+/).map((i) => (document.getElementById(i) || {}).textContent || "").join(" "));
  const name = (e) => {
    if (e.getAttribute("aria-labelledby")) return byIds(e.getAttribute("aria-labelledby"));
    if (e.getAttribute("aria-label")) return txt(e.getAttribute("aria-label"));
    if (/^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName)) {
      const l = (e.labels && e.labels[0]) || null;
      if (l) return txt(l.textContent);
      return txt(e.getAttribute("title"));
    }
    const c = e.cloneNode(true);
    c.querySelectorAll("[aria-hidden=true]").forEach((x) => x.remove());
    c.querySelectorAll("img[alt]").forEach((x) => x.replaceWith(x.alt));
    return txt(c.textContent) || txt(e.getAttribute("title"));
  };
  const desc = (e) => e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + (e.className && typeof e.className === "string" ? "." + e.className.trim().split(/\s+/).join(".") : "") +
    " '" + txt(e.textContent).slice(0, 40) + "'";
  const res = { label: [], names: [], headings: [], live: [], contrast: [], over: [], motion: [], smooth: false };

  // 1. labels and names
  scope.querySelectorAll("input:not([type=hidden]),select,textarea").forEach((e) => { if (vis(e) && !name(e)) res.label.push(desc(e)); });
  [...scope.querySelectorAll("a[href],button,summary,[role=button]")].concat(scope.matches("a[href],button") ? [scope] : [])
    .forEach((e) => { if (vis(e) && !name(e)) res.names.push(desc(e)); });

  // 2. headings in main
  const main = document.querySelector("main");
  if (main) res.headings = [...main.querySelectorAll("h1,h2,h3,h4,h5,h6")].filter(vis).map((h) => +h.tagName[1]);

  // 3. live regions on the whole page
  const lives = [...document.querySelectorAll("[aria-live]:not([aria-live=off]),[role=status],[role=alert],[role=log]")].filter(vis);
  lives.forEach((l) => { if (l.parentElement && l.parentElement.closest("[aria-live]:not([aria-live=off]),[role=status],[role=alert],[role=log]")) res.live.push("nested: " + desc(l)); });
  const said = {};
  lives.forEach((l) => { const t = txt(l.textContent); if (t && said[t]) res.live.push("same text twice: " + desc(l)); said[t] = 1; });
  const bar = document.getElementById("rbar");
  if (bar && [bar, ...bar.querySelectorAll("*")].some((e) => e.matches("[aria-live]:not([aria-live=off]),[role=status],[role=alert]"))) res.live.push("#rbar is a live region");

  // 4. text contrast
  const rgba = (s) => { const m = (s.match(/[\d.]+/g) || []).map(Number); return m.length < 3 ? null : [m[0], m[1], m[2], m.length > 3 ? m[3] : 1]; };
  const over = (top, bot) => { const a = top[3]; return [0, 1, 2].map((i) => top[i] * a + bot[i] * (1 - a)).concat(1); };
  const lum = (c) => { const [r, g, b] = c.slice(0, 3).map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const bgOf = (e) => {   // the colour behind e: its own and its ancestors' backgrounds, composited onto the canvas
    const chain = [];
    for (let n = e; n && n.nodeType === 1; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage && s.backgroundImage !== "none" && !/url\(/.test(s.backgroundImage)) return null; // a gradient: not measured
      const c = rgba(s.backgroundColor); if (c && c[3] > 0) chain.push(c);
      if (c && c[3] === 1) break;
    }
    let col = getComputedStyle(document.documentElement).colorScheme.includes("dark") ? [18, 20, 23, 1] : [255, 255, 255, 1];
    for (let i = chain.length - 1; i >= 0; i--) col = over(chain[i], col);
    return col;
  };
  const opac = (e) => { let o = 1; for (let n = e; n && n.nodeType === 1; n = n.parentElement) o *= parseFloat(getComputedStyle(n).opacity); return o; };
  const els = [scope, ...scope.querySelectorAll("*")];
  for (const e of els) {
    if (!vis(e) || e.closest("button:disabled,input:disabled,select:disabled,svg")) continue;
    if (![...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) continue;
    const s = getComputedStyle(e), bg = bgOf(e);
    if (!bg) continue;
    let fg = rgba(s.color); if (!fg) continue;
    fg = over([fg[0], fg[1], fg[2], fg[3] * opac(e)], bg);
    const px = parseFloat(s.fontSize), bold = parseInt(s.fontWeight, 10) >= 700;
    const need = px >= 24 || (bold && px >= 18.66) ? 3 : 4.5, r = ratio(fg, bg);
    if (r < need) res.contrast.push(desc(e) + " " + r.toFixed(2) + " (needs " + need + ")");
  }

  // 5. reflow: nothing in the feature runs off the right edge (inside a sideways scroller is allowed)
  const W = document.documentElement.clientWidth;
  for (const e of els) {
    if (!vis(e)) continue;
    const r = e.getBoundingClientRect();
    if (r.right <= W + 1 && r.left >= -1) continue;
    let sc = false;
    for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) {
      const ox = getComputedStyle(n).overflowX; if (ox === "auto" || ox === "scroll") { sc = true; break; }
    }
    if (!sc) res.over.push(desc(e) + " " + Math.round(r.left) + ".." + Math.round(r.right) + " of " + W);
  }
  res.scrollW = document.documentElement.scrollWidth - W;

  // 6. motion
  for (const e of els) {
    if (!vis(e)) continue;
    const s = getComputedStyle(e);
    const t = s.transitionDuration.split(",").some((d) => parseFloat(d) > 0);
    const a = s.animationName !== "none" && s.animationDuration.split(",").some((d) => parseFloat(d) > 0);
    if (t || a) res.motion.push(desc(e) + " " + (t ? "transition " + s.transitionDuration : "animation " + s.animationName));
  }
  res.smooth = getComputedStyle(document.documentElement).scrollBehavior === "smooth";
  return res;
}

// Runs in the page: the focus ring of the focused element (or of the element given), and the colour behind it.
function ring(e) {
  e = e || document.activeElement; if (!e || !e.hasAttribute("data-a11y-i")) return null;
  const s = getComputedStyle(e), rgb = (x) => (x.match(/[\d.]+/g) || []).slice(0, 3).map(Number);
  let bg = null;
  for (let n = e.parentElement; n; n = n.parentElement) { const c = getComputedStyle(n).backgroundColor, m = (c.match(/[\d.]+/g) || []).map(Number); if (m.length === 3 || (m.length > 3 && m[3] === 1)) { bg = m.slice(0, 3); break; } }
  if (!bg) bg = getComputedStyle(document.documentElement).colorScheme.includes("dark") ? [18, 20, 23] : [255, 255, 255];
  return { i: +e.getAttribute("data-a11y-i"), rep: 0, d: e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + " '" + (e.textContent || e.getAttribute("aria-label") || "").trim().slice(0, 30) + "'",
    ring: (s.outlineStyle !== "none" && parseFloat(s.outlineWidth) > 0) || (s.boxShadow && s.boxShadow !== "none"),
    oc: s.outlineStyle !== "none" ? rgb(s.outlineColor) : null, bg };
}

// tests/a11y_new2.js runs the same checks on its own CASES: main(cases, label)
async function main(CASES, label) {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, checks = 0;
  const ok = (c, m) => { checks++; if (!c) { fail++; console.log("FAIL " + m); } };
  const list = (tag, what, xs) => ok(!xs.length, tag + ": " + what + ": " + xs.slice(0, 6).join(" | ") + (xs.length > 6 ? " (+" + (xs.length - 6) + ")" : ""));

  const open = async (ctx, c) => {
    const page = await ctx.newPage(), errs = [];
    page.on("pageerror", (e) => errs.push(e.message));
    await page.clock.setFixedTime(new Date(c.when));
    await page.goto(base + c.rel + (c.q ? "?" + c.q : ""), { waitUntil: "load", timeout: 120000 });
    await page.addScriptTag({ content: ring.toString() });
    await page.waitForTimeout(250);
    if (c.setup) await c.setup(page);
    if (c.work) await page.evaluate(() => { const w = document.getElementById("tworkw"); if (w) w.open = true; });
    if (c.width && c.width <= 600) { await page.evaluate(() => scrollTo(0, 0)); }
    await page.waitForTimeout(250);
    return { page, errs };
  };
  const ctxFor = (c, o = {}) => browser.newContext(Object.assign({ viewport: { width: c.width || 1280, height: 900 }, serviceWorkers: "block",
    isMobile: !!(c.width && c.width <= 600) }, o));

  // 1. Structure, names and keyboard, classic light; contrast and focus rings in every look, light and dark.
  const pool = async (jobs, n) => { const q = jobs.slice(); await Promise.all(Array.from({ length: n }, async () => { while (q.length) await q.shift()(); })); };
  const looks = [];
  for (const scheme of ["light", "dark"]) for (const skin of LOOKS) looks.push(async () => {
    const ctx = await ctxFor({}, { colorScheme: scheme });
    await ctx.addInitScript((k) => { try { if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin);
    for (const c of CASES) {
      let cx = ctx;
      if (c.width) { cx = await ctxFor(c, { colorScheme: scheme }); await cx.addInitScript((k) => { try { if (k !== "classic") localStorage.setItem("tb-skin", k); } catch (e) {} }, skin); }
      const tag = `${c.name} ${skin}/${scheme}`, { page, errs } = await open(cx, c);
      const r = await page.evaluate(probe, c.scope);
      ok(!r.missing, tag + ": " + c.scope + " not on the page");
      if (r.missing) { await page.close(); if (cx !== ctx) await cx.close(); continue; }
      const sk = await page.evaluate(() => document.documentElement.getAttribute("data-skin") || "classic");
      ok(sk === skin, tag + ": look is " + sk);
      list(tag, "contrast", r.contrast);
      if (skin === "classic" && scheme === "light") {
        list(tag, "inputs with no label", r.label);
        list(tag, "buttons/links with no name", r.names);
        list(tag, "live regions", r.live);
        const h = r.headings, skips = h.filter((l, i) => i && l > h[i - 1] + 1);
        ok(h.filter((l) => l === 1).length === 1 && h[0] === 1 && !skips.length, tag + ": headings " + h.join(","));
      }
      // keyboard: start just before the feature and Tab through it
      const pos = await page.evaluate(() => [...document.querySelectorAll("[tabindex]")].filter((e) => e.tabIndex > 0).length);
      ok(pos === 0, tag + ": " + pos + " elements with a positive tabindex");
      const stops = await page.evaluate((sel) => {
        const s = document.querySelector(sel);
        const vis = (e) => { const r = e.getBoundingClientRect(), d = e.closest("details:not([open])");
          return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== "hidden" && !e.closest("[hidden],[inert]") &&
            !(d && !(e.tagName === "SUMMARY" && e.parentElement === d)); };
        const all = [...s.querySelectorAll("a[href],button:not(:disabled),input:not([type=hidden]):not(:disabled),select:not(:disabled),textarea,summary,[tabindex]")]
          .concat(s.matches("a[href],summary") ? [s] : [])
          .filter((e) => e.tabIndex >= 0 && vis(e));
        all.forEach((e, i) => e.setAttribute("data-a11y-i", i));
        const st = document.createElement("span"); st.tabIndex = 0; st.id = "a11y-start"; s.parentNode.insertBefore(st, s);
        return all.length;
      }, c.scope);
      await page.focus("#a11y-start");
      const full = skin === "classic" && scheme === "light" || !!c.width;
      let seen = [];
      if (!full) {
        await page.keyboard.press("Tab");
        seen = await page.evaluate(() => [...document.querySelectorAll("[data-a11y-i]")].map((e) => { e.focus({ preventScroll: true }); return ring(e); }));
      }
      for (let i = 0; full && i < stops + 12 && i < 150; i++) {
        await page.keyboard.press("Tab");
        const f = await page.evaluate(ring, null);
        if (!f) break;
        const last = seen[seen.length - 1], rep = last && last.i === f.i ? last.rep + 1 : 0;
        // a stop with no ring in its computed style (a date field's calendar button): compare it with and without focus
        if (!f.ring) {
          const el = await page.$("[data-a11y-i='" + f.i + "']"), bb = el && await el.boundingBox();
          if (bb) {
            const clip = { x: Math.max(0, bb.x - 4), y: Math.max(0, bb.y - 4), width: bb.width + 8, height: bb.height + 8 };
            const a = await page.screenshot({ clip });
            const fo = await page.evaluate(() => { const e = document.activeElement; e.blur(); return e.getAttribute("data-a11y-i"); });
            const b = await page.screenshot({ clip });
            f.ring = !a.equals(b);
            await page.focus("[data-a11y-i='" + fo + "']");
            for (let k = 0; k < rep; k++) await page.keyboard.press("Tab");
          }
        }
        if (rep) { last.ring = last.ring && f.ring; last.rep = rep; } else seen.push(f);
      }
      const lumv = (c) => { const [r, g, b] = c.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
      const rat = (a, b) => { const x = lumv(a), y = lumv(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
      ok(seen.length === stops, tag + ": Tab reached " + seen.length + " of " + stops + " stops");
      if (full) ok(seen.every((f, i) => f.i === i), tag + ": Tab order " + seen.map((f) => f.i).join(","));
      list(tag, "no focus ring", seen.filter((f) => !f.ring).map((f) => f.d));
      list(tag, "focus ring under 3:1", seen.filter((f) => f.oc && rat(f.oc, f.bg) < 3).map((f) => f.d + " " + rat(f.oc, f.bg).toFixed(2)));
      ok(!errs.length, tag + ": page errors " + errs.join(" | "));
      await page.close();
      if (cx !== ctx) await cx.close();
    }
    await ctx.close();
  });
  await pool(looks, 4);

  // 2. Reflow: 1280px at 200% zoom is 640 CSS px; 320px is the WCAG 1.4.10 width (1280px at 400%). Classic light.
  // 3. Reduced motion: no transition or animation time in the feature, no smooth scrolling.
  const more = [];
  for (const [w, dpr] of [[640, 2], [320, 1]]) for (const c of CASES) {
    if (c.width && w > 600) continue;   // the phone bar is a phone feature
    more.push(async () => {
      const ctx = await browser.newContext({ viewport: { width: w, height: 800 }, deviceScaleFactor: dpr, serviceWorkers: "block", isMobile: w <= 600 });
      const tag = `${c.name} ${w}px`, { page, errs } = await open(ctx, c);
      const r = await page.evaluate(probe, c.scope);
      ok(!r.missing, tag + ": " + c.scope + " not on the page");
      if (!r.missing) {
        list(tag, "cut off at the right", r.over);
        ok(r.scrollW <= 1, tag + ": page scrolls sideways by " + r.scrollW + "px");
      }
      ok(!errs.length, tag + ": page errors " + errs.join(" | "));
      await ctx.close();
    });
  }
  for (const c of CASES) more.push(async () => {
    const ctx = await ctxFor(c, { reducedMotion: "reduce" });
    const tag = `${c.name} reduced motion`, { page, errs } = await open(ctx, c);
    const r = await page.evaluate(probe, c.scope);
    ok(!r.missing, tag + ": " + c.scope + " not on the page");
    if (!r.missing) { list(tag, "still moves", r.motion); ok(!r.smooth, tag + ": smooth scrolling"); }
    ok(!errs.length, tag + ": page errors " + errs.join(" | "));
    await ctx.close();
  });
  await pool(more, 4);

  await browser.close(); srv.close();
  console.log(fail ? fail + " of " + checks + " checks failed" : label + ": " + checks + " checks passed");
  return fail;
}
module.exports = { main, probe, ring };
if (require.main === module) main(CASES, "a11y_new").then((f) => process.exit(f ? 1 : 0));

// "Copy link" round trip on every calculator in tools.json and every Hindi calculator page. Each page opens with its
// example values; then a few fields that are on screen are changed to other valid values (up to 2 segmented buttons,
// 2 selects, 2 checkboxes and 3 number fields, each change made in turn so a field shown by an earlier change can be
// picked). The page's Copy link (#tlink, #clink on old-vs-new, #slink on the salary simulator) is clicked, the copied
// URL opens in a fresh browser, and every field (but textareas and data-noshare fields, which are left out of links on
// purpose; they are put back to the page's defaults first, and where that leaves no result, as on pages that work from
// a pasted document, only the fields are compared) and the result panel's text must be the same. The link's path must be the page's own (a Hindi page's link
// stays under /hi/). A tampered link (text in every number field, a huge value in one) must load with no page error.
// Pages with no Copy link are listed. Pages run WORKERS at a time; no request leaves the machine.
// Known gaps are in tests/share_all_known.json, keyed "slug|field|check" ('*' matches any part; Hindi pages are
// "hi/<slug>"). Checks: nocopy (nothing copied), path, lost (a field came back different), result (the result text
// differs), tamper (an error with a tampered link), disabled (Copy link off after the changes), error (a page error or
// console.error with the example or the link). A listed key prints SKIP and doesn't fail the run; when it no
// longer matches it prints FIXED? and the entry should go.
//   node taxbachat/_src/tests/share_all.js [slug ...]      (build first; <code>/<slug> for a page in a language, or
//   <code>/ for all of a language's pages; every built language's calculators are included)
//   SHARE_DIFF=<dir> writes both result texts of a page whose result differs to <dir>/<page>.a and .b
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const SITE = path.resolve(__dirname, "../..");
const KNOWN_FILE = path.join(__dirname, "share_all_known.json");
const WORKERS = 6;

const CLIP = () => {
  window.__copied = null;
  window.__errs = [];
  try {
    Object.defineProperty(navigator, "clipboard", { configurable: true, value: { writeText: (t) => { window.__copied = t; return Promise.resolve(); } } });
  } catch (e) {}
  const ce = console.error.bind(console);
  console.error = (...a) => { window.__errs.push("console.error: " + a.map((x) => (x && x.stack) || String(x)).join(" ").slice(0, 300)); ce(...a); };
  window.addEventListener("error", (e) => window.__errs.push("page error: " + (e.message || e)));
  window.addEventListener("unhandledrejection", (e) => window.__errs.push("unhandled rejection: " + ((e.reason && e.reason.message) || e.reason)));
};

// ---- in the page
async function snapshot() {
  const form = document.querySelector("#tf") || document.querySelector("#cf") || document.querySelector("#sf");
  if (!form) return null;
  const out = {};
  form.querySelectorAll("input[id],select[id],textarea[id]").forEach((el) => {
    if (el.tagName === "TEXTAREA" || el.hasAttribute("data-noshare") || el.type === "hidden" || el.type === "file" || el.type === "button") return;
    let v = el.type === "checkbox" || el.type === "radio" ? (el.checked ? "1" : "0") : el.value;
    if (el.tagName === "INPUT" && el.type !== "checkbox" && el.type !== "radio" && el.type !== "date" && (!el.getAttribute("data-kind") || el.getAttribute("data-kind") === "num"))
      v = v.replace(/[,\s₹]/g, "");
    out[el.id] = v;
  });
  form.querySelectorAll(".seg[data-seg]:not([data-noshare])").forEach((el) => {
    const b = el.querySelector('button[aria-pressed="true"]') || el.querySelector("button");
    out["seg:" + el.getAttribute("data-seg")] = b ? b.getAttribute("data-v") : "";
  });
  const res = document.querySelector("#tout") || document.querySelector(".plate.out") || document.querySelector(".out");
  const parts = [res, document.getElementById("plans")].filter((e) => e && !e.hidden);
  if (!document.getElementById("__cv")) {   // #ttable is content-visibility:auto: off screen, innerText skips it
    const st = document.createElement("style"); st.id = "__cv"; st.textContent = "*{content-visibility:visible!important}"; document.head.appendChild(st);
  }
  parts.forEach((e) => e.querySelectorAll("details").forEach((d) => { d.open = true; }));
  await new Promise((r) => setTimeout(r, 150));   // open or shut as the page left it, read it all (some fill in when opened)
  const result = parts.map((e) => e.innerText).join("\n").replace(/[ \t]+/g, " ").replace(/\n+/g, "\n").trim();
  const btn = document.querySelector("#tlink") || document.querySelector("#clink") || document.querySelector("#slink");
  return { fields: out, result, btn: btn ? "#" + btn.id : null };
}
// Change a few fields that are on screen to other valid values; returns what was changed. A change that leaves no
// result (Copy link turns disabled) is undone and the next option tried, so the link always has a result to carry.
async function change() {
  const form = document.querySelector("#tf") || document.querySelector("#cf") || document.querySelector("#sf");
  const btn = document.querySelector("#tlink") || document.querySelector("#clink") || document.querySelector("#slink");
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const tick = () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))).then(() => wait(60));
  const ok = () => !btn || !btn.disabled;
  const shown = (el) => !el.disabled && !el.readOnly && el.getClientRects().length > 0 && !el.closest("[hidden]");
  const fire = (el) => { el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); };
  const done = [];
  // try(apply, undo): keep the change only if a result is still shown
  const attempt = async (apply, undo) => { apply(); await tick(); if (ok()) return true; undo(); await tick(); return false; };
  let n = 0;
  for (const seg of form.querySelectorAll(".seg[data-seg]")) {
    if (n >= 2 || !shown(seg) || seg.hasAttribute("data-noshare")) continue;
    const cur = seg.querySelector('button[aria-pressed="true"]') || seg.querySelector("button");
    const bs = [...seg.querySelectorAll("button")].filter((b) => shown(b) && b !== cur).reverse();
    for (const b of bs) if (await attempt(() => b.click(), () => cur.click())) { n++; done.push("seg:" + seg.getAttribute("data-seg")); break; }
  }
  n = 0;
  for (const el of form.querySelectorAll("select[id]")) {
    if (n >= 2 || !shown(el) || el.hasAttribute("data-noshare")) continue;
    const was = el.value;
    const ops = [...el.options].filter((o) => !o.disabled && !o.hidden && o.value !== was).reverse();
    for (const o of ops) if (await attempt(() => { el.value = o.value; fire(el); }, () => { el.value = was; fire(el); })) { n++; done.push(el.id); break; }
  }
  n = 0;
  for (const el of form.querySelectorAll('input[type="checkbox"][id]')) {
    if (n >= 2 || !shown(el) || el.hasAttribute("data-noshare")) continue;
    if (await attempt(() => el.click(), () => el.click())) { n++; done.push(el.id); }
  }
  n = 0;
  for (const el of form.querySelectorAll("input[id]")) {
    if (n >= 3 || !shown(el) || el.hasAttribute("data-noshare")) continue;
    const k = el.getAttribute("data-kind"), was = el.value;
    let nv;
    if (el.type === "date") {
      const d = was ? new Date(was + "T00:00:00Z") : new Date(Date.UTC(2026, 5, 15));
      d.setUTCDate(d.getUTCDate() - 3);
      nv = d.toISOString().slice(0, 10);
    } else if (["checkbox", "radio", "hidden", "file", "button", "submit", "range", "color", "search"].includes(el.type) || (k && k !== "num")) continue;
    else {
      const v = parseFloat(was.replace(/[,\s₹]/g, ""));
      const lab = ((el.parentNode && el.parentNode.querySelector("label")) || {}).textContent || "";
      if (!isFinite(v) || v === 0) nv = el.hasAttribute("data-dec") || /%|rate|year|month|age/i.test(lab) ? 3 : 25000;
      else if (v <= 100) nv = v > 1 ? v - 1 : v + 1;
      else nv = Math.round(v * 1.1 / 100) * 100 + 100;
      if (el.max !== "" && isFinite(+el.max) && nv > +el.max) nv = +el.max;
      if (el.min !== "" && isFinite(+el.min) && nv < +el.min) nv = +el.min;
      if (String(nv) === was.replace(/[,\s₹]/g, "")) continue;
      nv = String(nv);
    }
    if (await attempt(() => { el.value = nv; fire(el); }, () => { el.value = was; fire(el); })) { n++; done.push(el.id); }
  }
  await wait(300);
  return done;
}
// Personal free text (data-noshare fields, textareas) is left out of links on purpose. Put those back to the page's
// defaults so the result can be compared; if that leaves no result (the page works from a pasted document), put them
// back and compare the fields only. Returns true when the result can be compared.
async function noshareDefaults() {
  const form = document.querySelector("#tf") || document.querySelector("#cf") || document.querySelector("#sf");
  const btn = document.querySelector("#tlink") || document.querySelector("#clink") || document.querySelector("#slink");
  const els = [...form.querySelectorAll("input[data-noshare],select[data-noshare],textarea")].filter((el) => el.type !== "file");
  const was = els.map((el) => (el.type === "checkbox" ? el.checked : el.value));
  const fire = (el) => { el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); };
  const tick = () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))).then(() => new Promise((r) => setTimeout(r, 80)));
  let any = false;
  const segs = [...form.querySelectorAll(".seg[data-seg][data-noshare]")];
  const segWas = segs.map((g) => g.querySelector('button[aria-pressed="true"]'));
  segs.forEach((g, i) => {
    const d = g.querySelector("[data-default]") || g.querySelector("button");
    if (d && d !== segWas[i]) { d.click(); any = true; }
  });
  els.forEach((el) => {
    if (el.type === "checkbox") { if (el.checked !== el.defaultChecked) { el.checked = el.defaultChecked; fire(el); any = true; } }
    else if (el.value !== el.defaultValue) { el.value = el.defaultValue; fire(el); any = true; }
  });
  if (!any) return true;
  await tick();
  if (!btn || !btn.disabled) return true;
  els.forEach((el, i) => { if (el.type === "checkbox") el.checked = was[i]; else el.value = was[i]; fire(el); });
  segs.forEach((g, i) => { if (segWas[i]) segWas[i].click(); });
  await tick();
  return false;
}

function numIds() {
  const form = document.querySelector("#tf") || document.querySelector("#cf") || document.querySelector("#sf");
  if (!form) return [];
  return [...form.querySelectorAll("input[id]")].filter((el) => !["checkbox", "radio", "date", "hidden", "file", "button"].includes(el.type) &&
    (!el.getAttribute("data-kind") || el.getAttribute("data-kind") === "num")).map((el) => el.id);
}

// ---- driver
const known = fs.existsSync(KNOWN_FILE) ? JSON.parse(fs.readFileSync(KNOWN_FILE, "utf8")) : {};
const knownKeys = Object.keys(known).filter((k) => !k.startsWith("_"));
const knownHit = {};
function knownFor(key) {
  const p = key.split("|");
  return knownKeys.find((k) => { const q = k.split("|"); return q.length === 3 && q.every((x, i) => x === "*" || x === p[i]); });
}

(async () => {
  const t0 = Date.now();
  const only = process.argv.slice(2).filter((a) => !a.startsWith("--"));
  const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
  const ex = Object.fromEntries(tools.map((t) => [t.slug, t.example || {}]));
  // every built language's calculator pages (tests/i18n_lib.js), tagged "<code>/<slug>"
  const L = require("./i18n_lib");
  let jobs = tools.map((t) => ({ tag: t.slug, rel: t.slug + "/", ex: ex[t.slug] }))
    .concat(L.built().flatMap((l) => L.calcPages(l.code).map((d) => ({ tag: l.code + "/" + d, rel: l.code + "/" + d + "/", ex: ex[d] || {}, lang: l.code }))));
  if (only.length) jobs = jobs.filter((j) => only.includes(j.tag) || only.some((o) => /^[a-z]{2,3}\/$/.test(o) && j.tag.startsWith(o)));
  const { srv, base } = await serve();
  const origin = base.replace(/\/$/, "");   // http://127.0.0.1:port/taxbachat
  const browser = await chromium.launch({ args: ["--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"] });
  const fails = [], noLink = [], noForm = [], docOnly = [];
  let roundTrips = 0, fieldsChanged = 0, tampers = 0;
  const add = (tag, field, check, detail) => fails.push([tag, field, check, detail]);

  const load = async (url, ctx0) => {
    const ctx = ctx0 || await browser.newContext({ serviceWorkers: "block" });
    if (!ctx0) await ctx.addInitScript(CLIP);
    const page = await ctx.newPage();
    const errs = [];
    page.on("pageerror", (e) => errs.push("page error: " + e.message));
    await page.goto(url, { waitUntil: "load" });
    await page.waitForTimeout(150);
    return { ctx, page, errs };
  };
  const pageErrs = async (L) => L.errs.concat(await L.page.evaluate(() => window.__errs || []))
    .filter((e) => !/Failed to load resource|ERR_NAME_NOT_RESOLVED|ERR_FAILED/.test(e));

  async function one(J) {
    const q = Object.keys(J.ex).length ? "?" + new URLSearchParams(J.ex).toString() : "";
    const A = await load(base + J.rel + q);
    try {
      const s0 = await A.page.evaluate(snapshot);
      if (!s0) { noForm.push(J.tag); return; }
      if (!s0.btn) { noLink.push(J.tag); return; }
      const cmp = await A.page.evaluate(noshareDefaults);
      if (!cmp) docOnly.push(J.tag);
      const changed = await A.page.evaluate(change);
      fieldsChanged += changed.length;
      const s1 = await A.page.evaluate(snapshot);
      (await pageErrs(A)).forEach((e) => add(J.tag, "*load", "error", e));
      if (await A.page.evaluate((b) => document.querySelector(b).disabled, s1.btn)) {
        add(J.tag, "*", "disabled", "Copy link is disabled after changing " + changed.join(", ") + "; result: " + s1.result.slice(0, 120).replace(/\n/g, " | "));
        return;
      }
      await A.page.evaluate((b) => document.querySelector(b).click(), s1.btn);
      await A.page.waitForTimeout(150);
      const link = await A.page.evaluate(() => window.__copied);
      roundTrips++;
      if (!link) { add(J.tag, "*", "nocopy", "Copy link copied nothing (changed " + changed.join(", ") + ")"); return; }
      const u = new URL(link);
      const want = new URL(base + J.rel).pathname;
      if (u.pathname !== want) add(J.tag, "*", "path", "link path " + u.pathname + ", want " + want);
      // open the same query on this page's own path, so the other checks still run when the path is wrong
      if (u.search) add(J.tag, "*", "sent", "figures would be sent to the web host: " + link);
      const B = await load(base + J.rel + u.search + u.hash);
      try {
        const s2 = await B.page.evaluate(snapshot);
        for (const k of Object.keys(s1.fields)) {
          if (s2.fields[k] !== s1.fields[k]) add(J.tag, k, "lost", "'" + s1.fields[k] + "' came back as '" + s2.fields[k] + "'" + (changed.includes(k) ? " (changed by the test)" : " (example or default)") + " — " + link.replace(/^https?:\/\/[^/]+/, ""));
        }
        if (cmp && s2.result !== s1.result) {
          const a = s1.result.split("\n"), b = s2.result.split("\n");
          let i = 0; while (i < a.length && a[i] === b[i]) i++;
          if (process.env.SHARE_DIFF) { fs.writeFileSync(process.env.SHARE_DIFF + "/" + J.tag.replace("/", "_") + ".a", s1.result); fs.writeFileSync(process.env.SHARE_DIFF + "/" + J.tag.replace("/", "_") + ".b", s2.result); }
          add(J.tag, "*", "result", "line " + (i + 1) + ": '" + (a[i] || "").slice(0, 90) + "' vs '" + (b[i] || "").slice(0, 90) + "'");
        }
        (await pageErrs(B)).forEach((e) => add(J.tag, "*link", "error", e));
      } finally { await B.ctx.close(); }
      // a tampered link: text in every number field, a huge value in the first
      const ids = await A.page.evaluate(numIds);
      if (ids.length) {
        const tq = ids.map((id, i) => encodeURIComponent(id) + "=" + (i === 0 ? "99999999999999999999" : "abc%3Cb%3E")).join("&") + "&zz=1";
        const C = await load(base + J.rel + "?" + tq, A.ctx);   // links are not saved, so A's browser is as good as fresh
        tampers++;
        try {
          (await pageErrs(C)).forEach((e) => add(J.tag, "*", "tamper", e));
          const s3 = await C.page.evaluate(snapshot);
          if (!s3) add(J.tag, "*", "tamper", "form gone with a tampered link");
          else if (/\bNaN\b|\bundefined\b|Infinity/.test(s3.result)) add(J.tag, "*", "tamper", "result shows " + s3.result.match(/\bNaN\b|\bundefined\b|Infinity/)[0]);
          if (J.lang && !(await C.page.evaluate(() => location.pathname)).includes("/" + J.lang + "/")) add(J.tag, "*", "path", "tampered link left the " + J.lang + " path");
        } finally { await C.page.close(); }
      }
    } catch (e) {
      add(J.tag, "*", "error", "test error: " + e.message.split("\n")[0]);
    } finally { await A.ctx.close(); }
  }

  const queue = jobs.slice();
  await Promise.all(Array.from({ length: WORKERS }, async () => { while (queue.length) await one(queue.shift()); }));
  await browser.close();
  srv.close();

  let bad = 0, skip = 0;
  fails.sort((a, b) => (a[0] + a[1]).localeCompare(b[0] + b[1]));
  for (const [tag, field, check, detail] of fails) {
    const k = knownFor(tag + "|" + field + "|" + check);
    if (k) { skip++; knownHit[k] = 1; console.log("SKIP " + tag + " " + field + " " + check + ": " + detail); }
    else { bad++; console.log("FAIL " + tag + " " + field + " " + check + ": " + detail); }
  }
  if (!only.length) for (const k of knownKeys) if (!knownHit[k]) console.log("FIXED? " + k + " no longer fails; take it out of share_all_known.json");
  if (noLink.length) console.log("No Copy link: " + noLink.sort().join(", "));
  if (docOnly.length) console.log("Result not compared (works from pasted or private text, which links leave out): " + docOnly.sort().join(", "));
  if (noForm.length) console.log("No calculator form: " + noForm.join(", "));
  console.log((bad ? "FAIL" : "OK") + " share_all: " + jobs.length + " pages, " + roundTrips + " round trips, " + fieldsChanged + " fields changed, " +
    tampers + " tampered links, " + bad + " failures, " + skip + " known, " + ((Date.now() - t0) / 1000).toFixed(1) + "s");
  process.exit(bad ? 1 : 0);
})();

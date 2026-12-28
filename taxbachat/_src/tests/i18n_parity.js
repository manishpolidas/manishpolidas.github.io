// Every built language (tools/i18n): each of its calculator pages, with every input set of tests/i18n_cases.js
// (tests/i18n_cases.json, plus the CASES of tests/hindi*.js), must show the same figures as the English page, no
// English left in the result panel (terms such as section numbers, form names and acronyms may stay, and a bracketed
// English term after the local one), and "Copy result" and the WhatsApp message must be in the language too.
// Then each page's chrome: <html lang> is the language's tag (dir="rtl" for rtl languages), and the menu and footer
// are in the language.
// Known gaps: tests/i18n_known/<code>.json, keys "parity|slug|query|check" ('*' matches any part; check is figures,
// english, copy, whatsapp, error, chrome). They print as SKIP; an entry that no longer matches prints FIXED?.
//   node taxbachat/_src/tests/i18n_parity.js [--lang <code>] [slug ...]      (build first)
// With no --lang, Hindi is left to tests/hindi.js (the same checks and more, on the same input sets); --lang hi runs it.
// A translated calculator with no input set fails: add its slug to tests/i18n_cases.json ("@example" = tools.json's
// example values).
const { chromium } = require("playwright");
const serve = require("./serve");
const L = require("./i18n_lib");
const WORKERS = 4;

(async () => {
  const { langs, only } = L.args(process.argv, ["hi"]);
  if (!langs.length) { console.log("i18n parity: no built language with calculator pages"); process.exit(0); }
  const CASES = L.cases();
  const jobs = [], chrome = [];
  let fail = 0, n = 0, skip = 0;
  const missing = [];
  for (const lg of langs) {
    for (const slug of L.calcPages(lg.code)) {
      if (only.length && !only.includes(slug)) continue;
      const qs = CASES[slug];
      if (!qs || !qs.length) { missing.push(lg.code + "/" + slug); continue; }
      for (const q of qs) jobs.push({ lg, slug, q });
      chrome.push({ lg, slug });
    }
  }
  if (missing.length) { console.log("FAIL: translated calculator page(s) with no input set in tests/i18n_cases.json: " + missing.join(", ")); fail++; }
  const known = {}, hit = {};
  langs.forEach((lg) => { known[lg.code] = Object.keys(L.known(lg.code)).filter((k) => k.startsWith("parity|")); });
  const isKnown = (code, key) => { const p = key.split("|"); return known[code].find((k) => { const q = k.split("|"); return q.length === p.length && q.every((x, i) => x === "*" || x === p[i]); }); };
  const report = (code, slug, q, check, msg) => {
    const k = isKnown(code, ["parity", slug, q, check].join("|"));
    if (k) { hit[code + " " + k] = 1; skip++; return; }
    fail++;
    console.log("FAIL " + code + "/" + slug + "/ ?" + q + " [" + check + "]\n  " + msg);
  };

  const { srv, base } = await serve();
  const browser = await chromium.launch({ args: ["--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"] });
  const enCache = {};
  async function open(rel, q, share) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    const p = await ctx.newPage();
    const errs = [];
    p.on("pageerror", (e) => errs.push(e.message));
    await p.goto(base + rel + (q ? "?" + q : ""), { waitUntil: "load" });
    await p.waitForTimeout(400);
    const r = await p.evaluate(async (share) => {
      const o = document.querySelector(".calc .out, #tout, .out");
      if (!o) return { text: "", nodes: [] };
      const nodes = [], w = document.createTreeWalker(o, NodeFilter.SHOW_TEXT);
      for (let t; (t = w.nextNode());) if (!t.parentElement.closest("script,style,noscript,[lang^=en]")) nodes.push(t.nodeValue.trim());
      // The footnote of assumptions is worded differently on each page, so the figures are compared without it.
      const c = o.cloneNode(true);
      [...c.children].filter((x) => x.matches("p.small:not([id])")).forEach((x) => x.remove());
      c.querySelectorAll("[data-en-only]").forEach((x) => x.remove());   // round-100: an extra panel the English page alone shows
      document.body.appendChild(c);
      const text = c.innerText;
      c.remove();
      const out = { text, nodes: nodes.filter(Boolean) };
      if (share && window.TB) {
        // what "Copy result" and "Share on WhatsApp" send, caught before they leave the page
        TB.copyText = (s) => { window.__copied = s; };
        TB.whatsapp = (s) => { window.__wa = s; };
        for (const [id, k] of [["tcopy", "__copied"], ["twa", "__wa"]]) {
          const b = document.getElementById(id);
          if (b && !b.disabled && !b.hidden) { b.click(); await new Promise((r) => setTimeout(r, 50)); out[k] = window[k] == null ? null : String(window[k]); }
        }
      }
      return out;
    }, share);
    r.errs = errs;
    await ctx.close();
    return r;
  }

  await Promise.all(Array.from({ length: WORKERS }, async () => {
    for (let j; (j = jobs.shift());) {
      const { lg, slug, q } = j;
      const key = slug + "?" + q;
      const en = enCache[key] || (enCache[key] = await open(slug + "/", q, false));
      const tr = await open(lg.code + "/" + slug + "/", q, true);
      n++;
      if (tr.errs.length || en.errs.length) report(lg.code, slug, q, "error", "script errors: " + tr.errs.concat(en.errs).join("; "));
      const a = L.nums(en.text.replace(/\d{4}-\d{2}/g, "")), b = L.nums(tr.text.replace(/\d{4}-\d{2}/g, ""));
      if (a !== b) report(lg.code, slug, q, "figures", "figures differ\n  en: " + a.slice(0, 600) + "\n  " + lg.code + ": " + b.slice(0, 600));
      const left = tr.nodes.filter(L.englishNode);
      if (left.length) report(lg.code, slug, q, "english", "English left in the result: " + left.slice(0, 4).join(" | "));
      for (const [k, name] of [["__copied", "copy"], ["__wa", "whatsapp"]]) {
        const s = tr[k];
        if (s == null) continue;
        const runs = L.englishRuns(s);
        if (!L.native(s) || runs.length) report(lg.code, slug, q, name, name + " text not in the language: " + (runs.slice(0, 3).join(" | ") || s.slice(0, 160)));
      }
    }
  }));

  // The page chrome.
  for (const { lg, slug } of chrome) {
    const ctx = await browser.newContext({ serviceWorkers: "block" });
    const p = await ctx.newPage();
    await p.goto(base + lg.code + "/" + slug + "/", { waitUntil: "load" });
    await p.waitForTimeout(300);
    const c = await p.evaluate(() => ({ lang: document.documentElement.lang, dir: document.documentElement.dir,
      menu: (document.querySelector("details.menu summary") || {}).textContent || "",
      foot: (document.querySelector("footer > .w > p") || {}).textContent || "",
      skip: (document.querySelector("a.skip-calc") || {}).textContent || "",
      links: [...document.querySelectorAll(".mp a, footer nav.sitemap a")].map((a) => a.textContent.trim()).filter(Boolean) }));
    await ctx.close();
    n++;
    const bad = [];
    if (c.lang !== lg.tag) bad.push("html lang is " + c.lang + ", not " + lg.tag);
    if ((lg.dir === "rtl") !== (c.dir === "rtl")) bad.push("html dir is '" + c.dir + "' for a " + lg.dir + " language");
    if (!L.native(c.menu) || !L.native(c.foot)) bad.push("menu or footer not in the language: " + c.menu + " | " + c.foot.slice(0, 50));
    if (c.skip && !L.native(c.skip)) bad.push("'Skip to calculator' link in English (no table entry)");
    const en = c.links.filter((t) => !L.native(t) && /[a-z]{4,}/.test(t));
    if (en.length > c.links.length * 0.1) bad.push("menu or footer links in English: " + en.slice(0, 6).join(", "));
    if (bad.length) report(lg.code, slug, "", "chrome", bad.join("\n  "));
  }
  await browser.close(); srv.close();
  for (const lg of langs) known[lg.code].filter((k) => !hit[lg.code + " " + k] && (!only.length || only.includes(k.split("|")[1]))).forEach((k) => console.log("FIXED? " + lg.code + " " + k + " no longer reproduces (remove it from tests/i18n_known/" + lg.code + ".json)"));
  console.log("i18n parity: " + langs.map((l) => l.code).join(", ") + ": " + n + " checks, " + fail + " failed, " + skip + " known");
  process.exit(fail ? 1 : 0);
})();

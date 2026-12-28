// tests/lang_te.js, adapted from tests/hindi.js. Each Telugu calculator page must show the same figures as its English page for the same inputs, and no English
// sentence in its result panel for the sample inputs.   node taxbachat/_src/tests/lang_te.js
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const EN = require("./en_cache")(__filename);   // shared English readings (off unless TB_EN_CACHE is set)
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
// The same input sets as tests/hindi.js (read from that file, so the two stay in step).
// Calculators added to Hindi later keep their input sets in a chunk's tests/hindi_<chunk>.js; those count too, for
// the pages Telugu has.
const CASES = (() => {
  const read = (f) => {
    const src = fs.readFileSync(path.join(__dirname, f), "utf8");
    const i = src.indexOf("const CASES = {"), j = src.indexOf("\n};\n", i) + 3;
    return i < 0 ? {} : new Function("ex", src.slice(i, j).replace("const CASES =", "return"))(ex);
  };
  const out = read("hindi.js"), teDir = path.resolve(__dirname, "../../te");
  for (const f of fs.readdirSync(__dirname).filter((f) => /^hindi_.+\.js$/.test(f) && f !== "hindi_fuzz.js"))
    for (const [k, v] of Object.entries(read(f))) if (!out[k] && fs.existsSync(path.join(teDir, k, "index.html"))) out[k] = v;
  return out;
})();
// Every built Telugu calculator page needs at least one input set above.
{
  const hiDir = path.resolve(__dirname, "../../te");
  const missing = fs.readdirSync(hiDir).filter((d) => fs.existsSync(path.join(hiDir, d, "index.html")) && !CASES[d] && !fs.existsSync(path.join(__dirname, "i18n_cases_" + d + ".json")) && !fs.existsSync(path.join(__dirname, "i18n_cases_" + d.replace(/-/g, "_") + ".json")));
  if (missing.length) { console.log("FAIL: Telugu calculator page(s) with no CASES entry in tests/lang_te.js: " + missing.join(", ")); process.exit(1); }
}
// The built files: each Telugu page is small (the table is in the shared, cached assets/i18n/hi.js, run by assets/i18n.js,
// not in the page), and the menu and footer labels are in Telugu.
const MENU_EN = ["Tax breaks", "Tax calendar", "Ask a question", "Tax myths", "Tax quiz", "Your home", "Home loan",
  "Tax breaks by state", "Ask TaxBachat"];
{
  const root = path.resolve(__dirname, "../.."), hiDir = path.join(root, "te"), bad = [];
  const js = fs.readFileSync(path.join(root, "assets/i18n/te.js"), "utf8");
  if (!js.includes('"code":"te"') || !js.includes('"Tax calendar":"పన్ను క్యాలెండర్"')) bad.push("assets/i18n/te.js has no Telugu table");
  const sw = fs.readFileSync(path.join(root, "sw.js"), "utf8");
  for (const a of ["i18n/te.js", "i18n.js"]) if (!new RegExp("assets/" + a.replace(/[./]/g, "\\$&") + "\\?v=").test(sw)) bad.push("sw.js does not precache assets/" + a);
  for (const d of fs.readdirSync(hiDir).concat(["../offline/te"])) {
    const f = path.join(hiDir, d, "index.html");
    if (!fs.existsSync(f)) continue;
    const h = fs.readFileSync(f, "utf8");
    if (h.length > 100 * 1024) bad.push(d + ": " + h.length + " bytes (over 100 KB)");
    if (d !== "../offline/te" && !/<script src="[^"]*assets\/i18n\/te\.js\?v=[0-9a-f]+" defer><\/script>(?:<script src="[^"]*assets\/i18n\/te\/[a-z0-9-]+\.js\?v=[0-9a-f]+" defer><\/script>)?<script src="[^"]*assets\/i18n\.js\?v=[0-9a-f]+" defer>/.test(h)) bad.push(d + ": does not load assets/i18n/te.js then assets/i18n.js");
    const text = new Set(h.replace(/<(script|style|noscript)\b[\s\S]*?<\/\1>/g, "").split(/<[^>]*>/).map((t) => t.trim()));
    const left = MENU_EN.filter((t) => text.has(t));
    if (left.length) bad.push(d + ": English labels left: " + left.join(", "));
  }
  if (bad.length) { console.log("FAIL: built Telugu pages\n  " + bad.join("\n  ")); process.exit(1); }
}
// Words that may stay Latin inside Telugu text: terms, forms and abbreviations the site keeps in English.
const OK = /\b(80[A-Z]{1,6}|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|PPF|ELSS|LTA|PAN|FD|RD|UPI|AIS|ITR|CSV|PDF|Excel|WhatsApp|Form|TaxBachat|SIP|lakh|crore)\b/g;
const nums = (s) => (s.match(/[−-]?₹\d(?:[\d,]*\d)?(?:\.\d+)?|\d+(?:\.\d+)?%?/g) || []).sort().join(" ");

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  for (const [slug, qs] of Object.entries(CASES)) {
    for (const q of qs) {
      const res = {};
      for (const [k, rel] of [["en", slug + "/"], ["te", "te/" + slug + "/"]]) {
        if (k === "en" && (res.en = EN.get(slug, q))) continue;
        const p = await browser.newPage();
        const errs = [];
        p.on("pageerror", (e) => errs.push(e.message));
        await p.goto(base + rel + (q ? "?" + q : ""));
        await p.waitForTimeout(400);
        res[k] = await p.evaluate(() => {
          const o = document.querySelector(".calc .out, #tout, .out");
          const english = [], w = document.createTreeWalker(o, NodeFilter.SHOW_TEXT);
          for (let t; (t = w.nextNode());) if (!t.parentElement.closest("script,style,noscript,[lang^=en]")) english.push(t.nodeValue.trim());
          // The footnote of assumptions is worded differently on each page, so the figures are compared without it.
          const c = o.cloneNode(true);
          [...c.children].filter((x) => x.matches("p.small:not([id])")).forEach((x) => x.remove());
          c.querySelectorAll("[data-en-only]").forEach((x) => x.remove());   // a box shown on the English page only
          document.body.appendChild(c);
          const text = c.innerText;
          c.remove();
          return { text, nodes: english.filter(Boolean) };
        });
        res[k].errs = errs;
        if (k === "en") EN.put(slug, q, res.en);
        // Copy result and WhatsApp: catch the text they would send (TB.copyText and TB.whatsapp are looked up at click time).
        if (k === "te") res.te.share = await p.evaluate(() => {
          const got = [];
          TB.copyText = (t) => got.push(t); TB.whatsapp = (t) => got.push(t);
          for (const id of ["tcopy", "twa", "egwa"]) { const b = document.getElementById(id); if (b && !b.disabled) b.click(); }
          return got;
        });
        await p.close();
      }
      n++;
      const bad = [];
      if (res.en.errs.length || res.te.errs.length) bad.push("script errors: " + res.te.errs.concat(res.en.errs).join("; "));
      const a = nums(res.en.text.replace(/\d{4}-\d{2}/g, "")), b = nums(res.te.text.replace(/\d{4}-\d{2}/g, ""));
      if (a !== b) bad.push("figures differ\n  en: " + a.slice(0, 900) + "\n  hi: " + b.slice(0, 900));
      const left = res.te.nodes.filter((t) => /[A-Za-z]{4,}/.test(t.replace(OK, "").replace(/\([^)]*\)/g, "")) && !/[\u0C00-\u0C7F]/.test(t));
      if (left.length) bad.push("English left in the result: " + left.slice(0, 4).join(" | "));
      const shareLeft = [];
      for (const m of res.te.share || []) {
        const lines = m.replace(/https?:\/\/\S+/g, "").split("\n").map((l) => l.trim()).filter(Boolean);
        if (lines.length && !lines.some((l) => /[\u0C00-\u0C7F]/.test(l))) shareLeft.push(m.slice(0, 120));
        for (const l of lines) if (/[A-Za-z]{4,}/.test(l.replace(OK, "").replace(/\([^)]*\)/g, "")) && !/[\u0C00-\u0C7F]/.test(l)) shareLeft.push(l);
      }
      if (shareLeft.length) bad.push("English left in the copy or WhatsApp text: " + shareLeft.slice(0, 4).join(" | "));
      if (bad.length) { fail++; console.log("FAIL te/" + slug + "/ ?" + q + "\n  " + bad.join("\n  ")); }
    }
  }
  // The page chrome: html lang, the header bar, the footer note and the menu and footer link lists are in Telugu.
  for (const slug of Object.keys(CASES)) {
    const p = await browser.newPage();
    await p.goto(base + "te/" + slug + "/");
    await p.waitForTimeout(500);
    const c = await p.evaluate(() => ({ lang: document.documentElement.lang, menu: document.querySelector("details.menu summary").textContent,
      foot: document.querySelector("footer > .w > p").textContent, priv: document.querySelector("footer .tb-priv").textContent,
      links: [...document.querySelectorAll(".mp a, .mp b, footer nav.sitemap a, footer nav.sitemap h2")].map((a) => a.textContent.trim()) }));
    n++;
    const bad = [];
    if (c.lang !== "te") bad.push("html lang is " + c.lang);
    if (!/[\u0C00-\u0C7F]/.test(c.menu) || !/[\u0C00-\u0C7F]/.test(c.foot) || !/[\u0C00-\u0C7F]/.test(c.priv)) bad.push("header or footer not in Telugu: " + c.menu + " | " + c.foot.slice(0, 40) + " | " + c.priv.slice(0, 40));
    const en = c.links.filter((t) => MENU_EN.includes(t));
    if (en.length || !c.links.some((t) => /[\u0C00-\u0C7F]/.test(t))) bad.push("menu or footer links in English: " + en.join(", "));
    if (bad.length) { fail++; console.log("FAIL te/" + slug + "/ chrome\n  " + bad.join("\n  ")); }
    await p.close();
  }
  await browser.close(); srv.close();
  console.log(n + " input sets checked, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();

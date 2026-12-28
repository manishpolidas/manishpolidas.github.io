// Kashmiri (ks, tag ks-Arab, Perso-Arabic script). Each Kashmiri calculator page (ks/<slug>/, right to left) must show the same figures as its English page for the same
// inputs, with no English sentence left in its result panel, and "Copy result" and the WhatsApp message in Kashmiri.
// Adapted from tests/lang_ur.js (itself from tests/hindi.js).
// The input sets are the CASES of tests/hindi*.js (read from those files, so both languages run the same inputs).
//   node taxbachat/_src/tests/lang_ks.js        Build first, with ks enabled (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const EN = require("./en_cache")(__filename);   // shared English readings (off unless TB_EN_CACHE is set)
const CODE = "ks", TAG = "ks-Arab", SCRIPT = /[\u0600-\u06FF]/;
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
// The CASES of every tests/hindi*.js (hindi.js, hindi_calc21.js, ...): the same input sets as the Hindi pages.
const CASES = {};
for (const f of fs.readdirSync(__dirname).filter((x) => /^hindi[\w]*\.js$/.test(x))) {
  const src = fs.readFileSync(path.join(__dirname, f), "utf8"), i = src.indexOf("const CASES = {");
  if (i < 0) continue;
  Object.assign(CASES, new Function("ex", src.slice(i, src.indexOf("\n};", i) + 3) + "\nreturn CASES;")(ex));
}
const root = path.resolve(__dirname, "../.."), dir = path.join(root, CODE);
if (!fs.existsSync(dir)) { console.log("FAIL: no " + CODE + "/ pages: enable ks in tools/i18n/__init__.py LANGS and build"); process.exit(1); }
{
  const missing = fs.readdirSync(dir).filter((d) => fs.existsSync(path.join(dir, d, "index.html")) && !CASES[d] && !fs.existsSync(path.join(__dirname, "i18n_cases_" + d + ".json")) && !fs.existsSync(path.join(__dirname, "i18n_cases_" + d.replace(/-/g, "_") + ".json")));
  if (missing.length) { console.log("FAIL: Kashmiri page(s) with no input set: " + missing.join(", ")); process.exit(1); }
  // Only calculators this language has (tools/i18n/<code>/calc/<slug>.py): many Hindi pages are Hindi only.
  for (const s of Object.keys(CASES)) if (!fs.existsSync(path.resolve(__dirname, "../tools/i18n/" + CODE + "/calc/" + s.replace(/-/g, "_") + ".py"))) delete CASES[s];
  const notBuilt = Object.keys(CASES).filter((s) => !fs.existsSync(path.join(dir, s, "index.html")));
  if (notBuilt.length) { console.log("FAIL: Kashmiri page(s) not published: " + notBuilt.join(", ")); process.exit(1); }
}
const MENU_EN = ["Tax breaks", "Tax calendar", "Ask a question", "Tax myths", "Tax quiz", "Your home", "Home loan",
  "Tax breaks by state", "Ask TaxBachat"];
{
  const bad = [];
  const js = fs.readFileSync(path.join(root, "assets/i18n/" + CODE + ".js"), "utf8");
  if (!js.includes('"code":"ks"') || !js.includes('"dir":"rtl"') || !js.includes('"Tax calendar":"ٹیکس کیلنڈر"')) bad.push("assets/i18n/ks.js has no Kashmiri rtl table");
  for (const d of fs.readdirSync(dir)) {
    const f = path.join(dir, d, "index.html");
    if (!fs.existsSync(f)) continue;
    const h = fs.readFileSync(f, "utf8");
    if (h.length > 100 * 1024) bad.push(d + ": " + h.length + " bytes (over 100 KB)");
    if (!/<html[^>]*lang="ks-Arab"[^>]*dir="rtl"|<html[^>]*dir="rtl"[^>]*lang="ks-Arab"/.test(h)) bad.push(d + ": html is not lang=ks-Arab dir=rtl");
    // The shared table, then this page's own chunk (assets/i18n/ks/<key>.js) if it has one, then the runtime.
    if (!/<script src="[^"]*assets\/i18n\/ks\.js\?v=[0-9a-f]+" defer><\/script>(?:<script src="[^"]*assets\/i18n\/ks\/[a-z0-9-]+\.js\?v=[0-9a-f]+" defer><\/script>)?<script src="[^"]*assets\/i18n\.js\?v=[0-9a-f]+" defer>/.test(h))
      bad.push(d + ": does not load assets/i18n/ks.js (+ its chunk, assets/i18n/ks/<key>.js) then assets/i18n.js");
    if (/fonts\.googleapis|fonts\.gstatic|@font-face/.test(h)) bad.push(d + ": web font");
    if (/[\u06F0-\u06F9\u0660-\u0669]/.test(h.replace(/<(script|style)\b[\s\S]*?<\/\1>/g, ""))) bad.push(d + ": native digits");
    const text = new Set(h.replace(/<(script|style|noscript)\b[\s\S]*?<\/\1>/g, "").split(/<[^>]*>/).map((t) => t.trim()));
    const left = MENU_EN.filter((t) => text.has(t));
    if (left.length) bad.push(d + ": English labels left: " + left.join(", "));
  }
  {
    const off = path.join(root, "offline", CODE, "index.html");
    if (!fs.existsSync(off)) bad.push("no offline/ks/ page");
    else {
      const h = fs.readFileSync(off, "utf8"), t = (h.match(/<title>([^<]*)<\/title>/) || [])[1] || "", m = (h.match(/<meta name="description" content="([^"]*)"/) || [])[1] || "";
      if (!SCRIPT.test(t) || !SCRIPT.test(m)) bad.push("offline/ks/ title or description not in Kashmiri: " + t + " | " + m.slice(0, 60));
    }
  }
  if (bad.length) { console.log("FAIL: built Kashmiri pages\n  " + bad.join("\n  ")); process.exit(1); }
}
// Latin words that may stay inside Kashmiri text: terms, forms and abbreviations the site keeps in English.
const OK = /\b(80[A-Z]{1,6}|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|PPF|ELSS|LTA|PAN|FD|RD|UPI|AIS|ITR|CSV|PDF|Excel|WhatsApp|Form|TaxBachat|SIP|SWP|NAV|lakh|crore)\b/g;
const nums = (s) => (s.match(/[−-]?₹\d(?:[\d,]*\d)?(?:\.\d+)?|\d+(?:\.\d+)?%?/g) || []).sort().join(" ");
const english = (t) => /[A-Za-z]{4,}/.test(t.replace(/https?:\/\/\S+/g, "").replace(OK, "").replace(/\([^)]*\)/g, "")) && !SCRIPT.test(t);

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  for (const [slug, qs] of Object.entries(CASES)) {
    for (const q of qs) {
      const res = {};
      for (const [k, rel] of [["en", slug + "/"], [CODE, CODE + "/" + slug + "/"]]) {
        if (k === "en" && (res.en = EN.get(slug, q))) continue;
        const p = await browser.newPage();
        const errs = [];
        p.on("pageerror", (e) => errs.push(e.message));
        await p.goto(base + rel + (q ? "?" + q : ""));
        await p.waitForTimeout(400);
        res[k] = await p.evaluate(() => {
          const o = document.querySelector(".calc .out, #tout, .out");
          const nodes = [], w = document.createTreeWalker(o, NodeFilter.SHOW_TEXT);
          for (let t; (t = w.nextNode());) if (!t.parentElement.closest("script,style,noscript,[lang^=en]")) nodes.push(t.nodeValue.trim());
          const c = o.cloneNode(true);
          [...c.children].filter((x) => x.matches("p.small:not([id])")).forEach((x) => x.remove());
          c.querySelectorAll("[data-en-only]").forEach((x) => x.remove());   // a box shown on the English page only
          document.body.appendChild(c);
          const text = c.innerText;
          c.remove();
          // "Copy result" and WhatsApp: catch the text instead of using the clipboard or opening a window.
          const sent = {};
          window.TB.copyText = (s) => { sent.copy = s; };
          window.TB.whatsapp = (s) => { sent.wa = s; };
          for (const id of ["tcopy", "twa"]) { const b = document.getElementById(id); if (b && !b.disabled) b.click(); }
          return { text, nodes: nodes.filter(Boolean), sent };
        });
        res[k].errs = errs;
        if (k === "en") EN.put(slug, q, res.en);
        await p.close();
      }
      n++;
      const bad = [], u = res[CODE];
      if (res.en.errs.length || u.errs.length) bad.push("script errors: " + u.errs.concat(res.en.errs).join("; "));
      const a = nums(res.en.text.replace(/\d{4}-\d{2}/g, "")), b = nums(u.text.replace(/\d{4}-\d{2}/g, ""));
      if (a !== b) bad.push("figures differ\n  en: " + a.slice(0, 900) + "\n  ks: " + b.slice(0, 900));
      const left = u.nodes.filter(english);
      if (left.length) bad.push("English left in the result: " + left.slice(0, 4).join(" | "));
      for (const k of ["copy", "wa"]) {
        const s = u.sent[k];
        if (!s) continue;
        const lines = s.split("\n").map((x) => x.replace(/https?:\/\/\S+/g, "").trim()).filter(Boolean);
        const el = lines.map((x) => x.replace(/^[^:]*:\s*/, (m) => (SCRIPT.test(m) ? "" : m))).filter(english);
        if (el.length) bad.push((k === "copy" ? "Copy result" : "WhatsApp") + " text in English: " + el.slice(0, 3).join(" | "));
        if (res.en.sent[k] && nums(res.en.sent[k].replace(/https?:\/\/\S+/g, "").replace(/\d{4}-\d{2}/g, "")) !== nums(s.replace(/https?:\/\/\S+/g, "").replace(/\d{4}-\d{2}/g, "")))
          bad.push((k === "copy" ? "Copy result" : "WhatsApp") + " figures differ from English");
        if (/https?:\/\/\S+/.test(s) && !/\/ks\//.test(s)) bad.push((k === "copy" ? "Copy result" : "WhatsApp") + " link is not to the Kashmiri page");
      }
      if (bad.length) { fail++; console.log("FAIL ks/" + slug + "/ ?" + q + "\n  " + bad.join("\n  ")); }
    }
  }
  // The page chrome: html lang and dir, the header bar, the footer note and the menu and footer link lists are in Kashmiri;
  // the page mirrors (the menu button sits on the left in rtl) and nothing scrolls sideways at 390px or 1280px.
  for (const slug of Object.keys(CASES)) {
    for (const width of [390, 1280]) {
      const p = await browser.newPage({ viewport: { width, height: 900 } });
      await p.goto(base + CODE + "/" + slug + "/");
      await p.waitForTimeout(500);
      const c = await p.evaluate(() => ({ lang: document.documentElement.lang, dir: getComputedStyle(document.body).direction,
        menu: document.querySelector("details.menu summary").textContent,
        foot: document.querySelector("footer > .w > p").textContent, priv: document.querySelector("footer .tb-priv").textContent,
        links: [...document.querySelectorAll(".mp a, .mp b, footer nav.sitemap a, footer nav.sitemap h2")].map((a) => a.textContent.trim()),
        over: document.documentElement.scrollWidth - document.documentElement.clientWidth }));
      n++;
      const bad = [];
      if (c.lang !== TAG) bad.push("html lang is " + c.lang);
      if (c.dir !== "rtl") bad.push("direction is " + c.dir);
      if (c.over > 1) bad.push("page scrolls sideways by " + c.over + "px at " + width + "px");
      if (!SCRIPT.test(c.menu) || !SCRIPT.test(c.foot) || !SCRIPT.test(c.priv)) bad.push("header or footer not in Kashmiri: " + c.menu + " | " + c.foot.slice(0, 40) + " | " + c.priv.slice(0, 40));
      const en = c.links.filter((t) => MENU_EN.includes(t));
      if (en.length || !c.links.some((t) => SCRIPT.test(t))) bad.push("menu or footer links in English: " + en.join(", "));
      if (bad.length) { fail++; console.log("FAIL ks/" + slug + "/ chrome at " + width + "px\n  " + bad.join("\n  ")); }
      await p.close();
    }
  }
  await browser.close(); srv.close();
  console.log(n + " input sets checked, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();

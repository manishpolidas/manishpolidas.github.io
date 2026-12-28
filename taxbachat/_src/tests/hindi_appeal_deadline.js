// Round 64: the appeal deadline and fee calculator (Hindi page). Copy of tests/hindi.js's harness (as tests/hindi_calc21.js).
// Each Hindi calculator page must show the same figures as its English page for the same inputs, and no English
// sentence in its result panel for the sample inputs.   node taxbachat/_src/tests/hindi.js
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "appeal-deadline-and-fee-calculator": [ex("appeal-deadline-and-fee-calculator"), "", "sd=2026-02-30&when=2026-12-25", "sd=2026-12-10&wr=2026-12-20&when=2026-12-25", "sd=2026-12-10&wa=2026-12-01&when=2026-12-25", "fo=cit&ot=asmt&sd=2026-12-10&when=2027-01-09&ai=100000", "fo=cit&ot=tds&sd=2027-03-01&when=2027-03-05", "fo=cit&ot=pen&sd=2026-10-01&when=2026-12-25&ai=150000", "fo=cit&ot=asmt&sd=2026-12-10&when=2026-12-25&rf=yes&tr=50000&tp=30000&ai=900000", "fo=cit&ot=asmt&sd=2026-12-10&when=2026-12-25&rf=no&tr=50000", "fo=cit&ot=asmt&sd=2026-12-10&wa=2026-12-20&wr=2027-01-31&when=2027-02-01&ai=2500000", "fo=cit&ot=pen&sd=2026-12-10&wa=2026-12-20&when=2027-02-01", "fo=cit&ot=asmt&sd=2026-12-10&wa=2027-01-15&wr=2027-02-10&when=2027-02-11", "fo=cit&ot=intim&sd=2026-12-10&wa=2026-12-20&when=2026-12-25", "fo=cit&ot=rect&sd=2027-04-02&when=2027-04-02&ai=1", "fo=itat&sd=2027-01-15&when=2027-01-20&ai=100000", "fo=itat&sd=2026-12-31&when=2027-01-01&ai=150000", "fo=itat&sd=2026-12-05&when=2026-12-25&ai=345678", "fo=itat&sd=2026-12-05&when=2026-12-25&ai=5000000", "fo=itat&sd=2026-10-05&when=2027-01-10", "fo=cit&ot=asmt&sd=2026-12-10&when=2026-12-25&ai=-5"]
};
// The built files: each Hindi page is small (the table is in the shared, cached assets/i18n/hi.js, run by assets/i18n.js,
// not in the page), and the menu and footer labels are in Hindi.
const MENU_EN = ["Tax breaks", "Tax calendar", "Ask a question", "Tax myths", "Tax quiz", "Your home", "Home loan",
  "Tax breaks by state", "Ask TaxBachat"];
{
  const root = path.resolve(__dirname, "../.."), hiDir = path.join(root, "hi"), bad = [];
  const js = fs.readFileSync(path.join(root, "assets/i18n/hi.js"), "utf8");
  if (!js.includes('"code":"hi"') || !js.includes('"Tax calendar":"कर कैलेंडर"')) bad.push("assets/i18n/hi.js has no Hindi table");
  const sw = fs.readFileSync(path.join(root, "sw.js"), "utf8");
  for (const a of ["i18n/hi.js", "i18n.js"]) if (!new RegExp("assets/" + a.replace(/[./]/g, "\\$&") + "\\?v=").test(sw)) bad.push("sw.js does not precache assets/" + a);
  for (const d of fs.readdirSync(hiDir).concat(["../offline/hi"])) {
    const f = path.join(hiDir, d, "index.html");
    if (!fs.existsSync(f)) continue;
    const h = fs.readFileSync(f, "utf8");
    if (h.length > 100 * 1024) bad.push(d + ": " + h.length + " bytes (over 100 KB)");
    if (d !== "../offline/hi" && !/<script src="[^"]*assets\/i18n\/hi\.js\?v=[0-9a-f]+" defer><\/script>(?:<script src="[^"]*assets\/i18n\/hi\/[a-z0-9-]+\.js\?v=[0-9a-f]+" defer><\/script>)?<script src="[^"]*assets\/i18n\.js\?v=[0-9a-f]+" defer>/.test(h)) bad.push(d + ": does not load assets/i18n/hi.js then assets/i18n.js");
    const text = new Set(h.replace(/<(script|style|noscript)\b[\s\S]*?<\/\1>/g, "").split(/<[^>]*>/).map((t) => t.trim()));
    const left = MENU_EN.filter((t) => text.has(t));
    if (left.length) bad.push(d + ": English labels left: " + left.join(", "));
  }
  if (bad.length) { console.log("FAIL: built Hindi pages\n  " + bad.join("\n  ")); process.exit(1); }
}
// Words that may stay Latin inside Hindi text: terms, forms and abbreviations the site keeps in English.
const OK = /\b(80[A-Z]{1,6}|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|PPF|ELSS|LTA|PAN|FD|RD|UPI|AIS|ITR|CSV|PDF|Excel|WhatsApp|Form|TaxBachat|SIP|lakh|crore)\b/g;
const nums = (s) => (s.match(/[−-]?₹\d(?:[\d,]*\d)?(?:\.\d+)?|\d+(?:\.\d+)?%?/g) || []).sort().join(" ");

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  for (const [slug, qs] of Object.entries(CASES)) {
    for (const q of qs) {
      const res = {};
      for (const [k, rel] of [["en", slug + "/"], ["hi", "hi/" + slug + "/"]]) {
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
        await p.close();
      }
      n++;
      const bad = [];
      if (res.en.errs.length || res.hi.errs.length) bad.push("script errors: " + res.hi.errs.concat(res.en.errs).join("; "));
      const a = nums(res.en.text.replace(/\d{4}-\d{2}/g, "")), b = nums(res.hi.text.replace(/\d{4}-\d{2}/g, ""));
      if (a !== b) bad.push("figures differ\n  en: " + a.slice(0, 900) + "\n  hi: " + b.slice(0, 900));
      const left = res.hi.nodes.filter((t) => /[A-Za-z]{4,}/.test(t.replace(OK, "").replace(/\([^)]*\)/g, "")) && !/[ऀ-ॿ]/.test(t));
      if (left.length) bad.push("English left in the result: " + left.slice(0, 4).join(" | "));
      if (bad.length) { fail++; console.log("FAIL hi/" + slug + "/ ?" + q + "\n  " + bad.join("\n  ")); }
    }
  }
  // The page chrome: html lang, the header bar, the footer note and the menu and footer link lists are in Hindi.
  for (const slug of Object.keys(CASES)) {
    const p = await browser.newPage();
    await p.goto(base + "hi/" + slug + "/");
    await p.waitForTimeout(500);
    const c = await p.evaluate(() => ({ lang: document.documentElement.lang, menu: document.querySelector("details.menu summary").textContent,
      foot: document.querySelector("footer > .w > p").textContent, priv: document.querySelector("footer .tb-priv").textContent,
      links: [...document.querySelectorAll(".mp a, .mp b, footer nav.sitemap a, footer nav.sitemap h2")].map((a) => a.textContent.trim()) }));
    n++;
    const bad = [];
    if (c.lang !== "hi") bad.push("html lang is " + c.lang);
    if (!/[ऀ-ॿ]/.test(c.menu) || !/[ऀ-ॿ]/.test(c.foot) || !/[ऀ-ॿ]/.test(c.priv)) bad.push("header or footer not in Hindi: " + c.menu + " | " + c.foot.slice(0, 40) + " | " + c.priv.slice(0, 40));
    const en = c.links.filter((t) => MENU_EN.includes(t));
    if (en.length || !c.links.some((t) => /[ऀ-ॿ]/.test(t))) bad.push("menu or footer links in English: " + en.join(", "));
    if (bad.length) { fail++; console.log("FAIL hi/" + slug + "/ chrome\n  " + bad.join("\n  ")); }
    await p.close();
  }
  await browser.close(); srv.close();
  console.log(n + " input sets checked, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();

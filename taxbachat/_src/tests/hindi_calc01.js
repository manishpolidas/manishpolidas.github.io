// Chunk calc01 (hi-expansion): the salary-structure, restructuring, breakeven, report, bonus, payslip and allowance pages.
// Copy of tests/hindi.js's harness.
// Each Hindi calculator page must show the same figures as its English page for the same inputs, and no English
// sentence in its result panel for the sample inputs.   node taxbachat/_src/tests/hindi_calc01.js
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "salary-structure-optimiser": [ex("salary-structure-optimiser"), "", "ctc=800000", "ctc=1500000&regime=old",
    "ctc=3000000&regime=old&city=metro&rent=400000&meals=22&phone=1500&books=10000&lta=50000&car=30000&driver=1&c80=150000&ded=50000&pt=3000&other=50000",
    "ctc=6000000&regime=new&car=40000&rent=500000", "ctc=50000000&npsmax=1&pf=full", "ctc=300000&other=400000"],
  "pro-salary-restructuring": [ex("pro-salary-restructuring"), "", "ctc=1200000", "ctc=100000&basic=900000",
    "ctc=5000000&regime=old&enps=100000&meal=26400&phone=12000&lta=40000&car=200000&rent=600000&c80=150000&pt=3000",
    "ctc=1800000&regime=old&rent=300000&c80=150000"],
  "regime-breakeven-finder": [ex("regime-breakeven-finder"), "", "sal=1200000", "sal=30000", "sal=1500000",
    "sal=5000000&age=60&enps=100000&psen=1&rent=40000&city=other", "sal=1300000&age=80", "sal=10000000"],
  "professional-tax-planning": ["", "priv=1"],
  "bonus-tax-calculator": [ex("bonus-tax-calculator"), "", "salary=1500000", "salary=1100000&bonus=200000",
    "salary=1100000&bonus=200000&regime=old&nps=50000", "salary=4900000&bonus=500000", "salary=4900000&bonus=500000&regime=old&ded=200000&age=65",
    "salary=300000&bonus=10000", "salary=1500000&bonus=200000&nps=900000", "salary=600000&bonus=100000&regime=old"],
  "salary-slip-decoder": [ex("salary-slip-decoder"), "", "ctc=1800000", "basis=year&basic=600000&hra=240000&special=900000&meal=40000&ctc=2000000&tds=100000",
    "basic=50000&gross=200000&epfee=150000&pt=60000", "basic=100000&special=200000&meal=10000&meals=10&npser=5000&tds=90000",
    "basic=500000&special=900000&npser=1000000&epfer=900000"],
  "special-allowances-calculator": [ex("special-allowances-calculator"), "", "regime=new&ty_1=ha3&am_1=35000&mo_1=12&salary=1800000",
    "regime=old&ty_1=r1&am_1=10000&ty_2=cfa&am_2=15000&mo_2=6", "regime=old&ty_1=is2&am_1=20000", "regime=old&ty_1=is2&am_1=20000&basic=60000&mo_1=7",
    "regime=old&ty_1=run&am_1=30000&da_1=1", "regime=old&ty_1=run&am_1=30000", "regime=old&ty_1=hlp&am_1=5000",
    "regime=old&ty_1=acd&am_1=5000&sp_1=30000&salary=100000", "ty_1=r1&am_1=5000&mo_1=13", "regime=old&ty_1=r2&am_1=8000&ty_2=mfa&am_2=4000&salary=1200000"],
  "salary-allowances-tax-free-calculator": [ex("salary-allowances-tax-free-calculator"), "",
    "regime=new&lta=50000&prev=0&md_1=rail&co_1=20000&md_2=road&km_2=300&co_2=15000&md_3=air&co_3=30000&wh_3=y27&md_4=pub&co_4=5000&salary=1500000",
    "lta=50000&prev=1&done=2&md_1=air&co_1=30000", "lta=50000&md_1=air&co_1=30000&ab_1=1", "lta=50000&md_1=road&co_1=3000", "lta=40000",
    "cea_m=3000&cea_k=0&hs_m=9000&hs_k=1&hs_mo=6", "cea_m=3000&cea_mo=13", "ta_m=5000&ta_da=1000&ta_city=other", "ta_m=20000&ta_ok=1&ta_da=1000&ta_mo=10",
    "un_got=10000&tt_got=20000&tt_sp=15000&dl_got=5000&cv_got=6000&cv_free=1&salary=900000"]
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
    if (d !== "../offline/hi" && !/<script src="[^"]*assets\/i18n\/hi\.js\?v=[0-9a-f]+" defer><\/script>(?:<script src="[^"]*assets\/i18n\/hi\/[a-z0-9-]+\.js\?v=[0-9a-f]+" defer><\/script>)?<script src="[^"]*assets\/i18n\.js\?v=[0-9a-f]+" defer>/.test(h)) bad.push(d + ": does not load assets/i18n/hi.js (+ its chunk, assets/i18n/hi/<slug>.js) then assets/i18n.js");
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
          // pre[data-hr-text] is the plain-text note for the payroll team (professional-tax-planning): it stays in English.
          for (let t; (t = w.nextNode());) if (!t.parentElement.closest("script,style,noscript,pre[data-hr-text]")) english.push(t.nodeValue.trim());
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

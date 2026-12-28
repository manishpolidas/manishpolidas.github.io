// calc07 chunk: vehicle loans (EMI, eligibility, flat vs reducing, down payment, prepayment, balance transfer), the 2025-26
// return routes, the revised return checker and the family return tracker. Chart labels inside <svg> are skipped: static/i18n.js
// never enters SVG (known gaps in tests/i18n_known/hi.json). DUMP=1 lists every English text left.
// Each Hindi calculator page must show the same figures as its English page for the same inputs, and no English
// sentence in its result panel for the sample inputs.   node taxbachat/_src/tests/hindi_calc07.js
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "vehicle-loan-emi-calculator": [ex("vehicle-loan-emi-calculator"), "", "ex=1000000&dp=2000000", "ex=1000000&dp=150&dpu=pct", "ex=1000000&ltv=150",
    "ex=1000000&ltv=0", "ex=1000000&ten=0.4&unit=m", "ex=1000000&ten=15", "ex=1000000&rate=60", "ex=1000000&pf=150", "ex=1000000&dp=100000&pf=2000000&pfu=amt",
    "ex=1&ltv=10&rate=9&ten=3", "ex=80000&rto=8000&ins=6000&dp=20000&vt=two", "ex=1000000&dp=0&ltv=80&ltvon=ex&rate=9&ten=48&unit=m&pf=5000&pfu=amt&pfm=add",
    "ex=1000000&dp=10&dpu=pct&rate=10&ten=5&pf=1&pfm=sep&war=20000&oth=5000", "ex=1000000&rate=0&ten=3", "ex=900000&vt=used&rate=13&ten=1&dp=300000",
    "ex=2500000&vt=com&rate=11&ten=10&dp=500000&pf=0", "ex=1000000&rate=0.5&ten=1&dp=200000"],
  "vehicle-loan-eligibility-calculator": [ex("vehicle-loan-eligibility-calculator"), "", "inc=80000&foir=150", "inc=80000&ten=0.4&unit=m", "inc=80000&ten=15",
    "inc=80000&rate=60", "inc=80000&ltv=150", "inc=50000&emis=30000&foir=50", "inc=80000&co=40000&emis=8000&dp=300000&price=1500000",
    "inc=40000&vt=two&dp=20000&price=120000", "inc=150000&rate=9&ten=36&unit=m&ltv=90&dp=500000&price=900000&rdp=25&rten=3&rcap=15",
    "inc=80000&dp=1500000&price=1200000", "inc=60000&vt=used&price=600000&dp=100000", "inc=100000&vt=com&rate=0"],
  "flat-vs-reducing-rate-calculator": [ex("flat-vs-reducing-rate-calculator"), "", "amt=800000", "amt=800000&rate=7", "amt=800000&rate=7&ten=0.4&unit=m",
    "amt=800000&rate=7&ten=15", "amt=800000&rate=60&ten=5", "amt=100000&rate=7&ten=5&pf=100000&pfu=amt", "amt=800000&rate=12.5&ten=5&mode=red",
    "amt=800000&rate=12.5&ten=60&unit=m&mode=red&pf=5000&pfu=amt&oth=2000", "amt=150000&rate=8&ten=24&unit=m&pf=0&oth=0", "amt=500000&rate=0&ten=3&mode=red", "amt=500000&rate=6&ten=1"],
  "vehicle-down-payment-planner": [ex("vehicle-down-payment-planner"), "", "price=1200000", "price=1200000&mo=300", "price=1200000&mo=18&ten=0.4&unit=m",
    "price=1200000&mo=18&ten=15", "price=1200000&mo=18&rate=60", "price=1200000&mo=18&ltv=150", "price=1200000&mo=18&ret=60",
    "price=1200000&mo=0&sav=100000", "price=600000&mo=24&sav=400000&ms=20000&ret=6&infl=0", "price=100000&vt=two&mo=6&sav=100000&ms=5000",
    "price=1500000&infl=5&mo=36&sav=50000&ms=5000&ret=7&rate=10&ten=7&ltv=80&dpt=30", "price=1200000&mo=12&sav=0&ms=0&dpt=20", "price=1200000&mo=12&sav=500000&ms=10000&ltv=50&infl=8",
    "price=900000&when=2027-06-23&sav=100000&ms=20000&ret=6", "price=900000&mo=18&sav=100000&ms=20000&ret=0&infl=0"],
  "vehicle-loan-prepayment-calculator": [ex("vehicle-loan-prepayment-calculator"), "", "out=400000", "out=400000&left=36&rate=60", "src=orig&rate=10",
    "src=orig&rate=10&orig=600000&ten=1", "src=orig&rate=10&orig=600000&ten=60&paid=60", "out=400000&rate=10", "out=400000&rate=10&left=300", "out=500&rate=10&left=36",
    "out=400000&left=36&rate=10", "out=400000&left=36&rate=10&once=100000&fee=30", "out=400000&left=36&rate=10&fore=40", "out=400000&left=12&rate=10&once=100000&lock=20",
    "src=orig&orig=600000&ten=60&paid=24&rate=10&once=100000&fee=4&mode=emi", "out=400000&left=36&rate=10&mon=5000&yr=20000&fee=2&gst=18&mode=emi",
    "out=400000&left=36&rate=10&fore=12&fee=4&lock=6", "out=400000&left=36&rate=10&once=10000&at=33&fee=5", "out=400000&left=36&rate=10&once=100000&fee=0&ret=12",
    "out=400000&left=36&rate=10&once=100000&fee=4&ret=0", "out=400000&left=36&rate=10&once=100000&fee=4&ret=60", "out=400000&left=36&rate=0&once=100000&fee=1",
    "out=400000&left=36&rate=10&once=500000&fee=4", "out=400000&left=36&rate=10&once=100000&at=12&fee=4&lock=6&vt=two&type=two"],
  "vehicle-loan-balance-transfer-calculator": [ex("vehicle-loan-balance-transfer-calculator"), "", "out=400000", "out=400000&rate=12", "out=400000&rate=12&left=36",
    "out=400000&rate=12&left=36&nrate=60", "out=400000&rate=12&left=36&nrate=9.5&nten=300", "out=400000&rate=12&left=36&nrate=9.5&pf=20",
    "out=400000&rate=12&left=36&nrate=9.5&nten=60&pf=1&fc=3&oth=3000", "out=400000&rate=12&left=36&nrate=11.8&pf=1&fc=3&oth=3000",
    "out=400000&rate=12&left=36&nrate=9.5&fin=added&pf=1&fc=3", "out=100000&rate=12&left=6&nrate=11&pf=2&fc=5&oth=5000",
    "out=400000&rate=12&left=36&nrate=9.5&pf=0&fc=0&oth=0", "out=400000&rate=12&left=36&nrate=12&pf=0&fc=0&oth=0&nten=36",
    "out=400000&rate=12&left=36&nrate=10&nten=24&pf=1&fc=2&gst=0&type=comm"],
  "return-routes-2025-26": [ex("return-routes-2025-26"), "filed=no&when=2026-12-30", "filed=no&when=2026-12-31", "filed=no&when=2027-01-15", "filed=yes&fix=yes&when=2026-12-01",
    "filed=yes&fix=yes&when=2027-02-10", "filed=yes&fix=yes&when=2027-04-10", "filed=yes&fix=no&when=2027-02-10", "filed=yes&fix=no&when=2027-05-10", "filed=no&when=2026-11-01"],
  "revised-return-checker": [ex("revised-return-checker"), "", "yr=2025-26&status=filed&fix=less&sit=none&when=2027-02-10", "yr=2025-26&status=filed&fix=less&sit=none&when=2027-05-10",
    "yr=2024-25&status=filed&fix=less&when=2026-12-09", "yr=2024-25&status=filed&fix=more&when=2026-12-09", "yr=2025-26&status=filed&fix=more&when=2026-12-09",
    "yr=2025-26&status=filed&fix=more&when=2027-02-10", "yr=2020-21&status=filed&fix=more&when=2026-12-09", "yr=2025-26&status=late&fix=detail&when=2026-12-09",
    "yr=2023-24&status=filed&fix=detail&when=2026-12-09", "yr=2025-26&status=none&when=2026-12-09", "yr=2023-24&status=none&when=2026-12-09",
    "yr=2025-26&sit=defect&when=2026-12-09", "yr=2023-24&sit=defect&when=2026-12-09", "yr=2025-26&sit=reassess&when=2026-12-09", "yr=2025-26&sit=scrutiny&when=2026-12-09",
    "yr=2025-26&sit=intim&fix=more&when=2026-12-09", "yr=2023-24&sit=intim&fix=more&when=2026-12-09", "yr=2025-26&sit=intim&fix=less&when=2026-12-09",
    "yr=2023-24&sit=intim&fix=less&when=2026-12-09", "yr=2026-27&status=filed&fix=less&when=2026-12-09", "yr=2021-22&status=filed&fix=more&when=2027-05-01",
    "yr=2025-26&status=filed&fix=less&when=2026-10-09"],
  "family-return-tracker": ["", "nm_1=Ma&cat_1=sal&frm_1=ITR-2&st_1=docs", "nm_1=AB&cat_1=sal&frm_1=ITR-2&st_1=docs&nm_2=CD&cat_2=sal&frm_2=ITR-1&st_2=filed&fd_2=2026-12-10&nm_3=EF&cat_3=biz&frm_3=ITR-4&st_3=docs",
    "nm_1=AB&cat_1=aud&frm_1=ITR-3&st_1=filed&nm_2=CD&cat_2=tp&frm_2=other&st_2=ever&nm_3=EF&cat_3=sal&st_3=notice&nm_4=GH&cat_4=biz&st_4=refund&nm_5=IJ&cat_5=sal&st_5=proc",
    "nm_1=ABCDE1234F&cat_1=sal&st_1=docs", "nm_1=AB&cat_1=sal&st_1=filed&fd_1=2026-10-01", "nm_1=AB&cat_1=sal&st_1=filed&fd_1=2027-09-01&nm_2=CD&cat_2=biz&st_2=filed&fd_2=2026-12-20"]
};
// The built files: each Hindi page is small (the table is in the shared, cached assets/i18n/hi.js and the page's own
// chunk assets/i18n/hi/<slug>.js, run by assets/i18n.js, not in the page), and the menu and footer labels are in Hindi.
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
          for (let t; (t = w.nextNode());) if (!t.parentElement.closest("script,style,noscript,svg")) english.push(t.nodeValue.trim());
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
      if (left.length) bad.push("English left in the result: " + (process.env.DUMP ? left.join("\n    ") : left.slice(0, 4).join(" | ")));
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

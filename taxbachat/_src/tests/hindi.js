// Each Hindi calculator page must show the same figures as its English page for the same inputs, and no English
// sentence in its result panel for the sample inputs.   node taxbachat/_src/tests/hindi.js
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "old-vs-new": ["salary=1800000", "salary=600000", "salary=5500000", "", "gross=1200000", "gross=1275000&basic=500000&hra=200000&rent=300000&c80=150000", "gross=0", "gross=1275001", "gross=1275001&c80=150000", "gross=1500000&basic=600000&hra=300000&rent=0", "gross=1500000&basic=600000&nps1b=60000", "gross=1500000&basic=600000&c80=150000&nps1b=60000", "gross=800000&basic=0&hra=200000&rent=240000"],
  "income-tax-calculator": [ex("income-tax-calculator"), "salary=900000&tds=100000", "salary=3000000&tds=100", "salary=1275000", "salary=1500000&age=35", "salary=1200000&stcg111a=200000&ltcg112a=300000", "salary=6000000&biz=500000&home=200000&lrent=300000&mtax=20000&lint=100000", "salary=2500000&age=82&oth=100000&c80=150000&d80=50000", "salary=900000&year=2023-24&c80=150000", "salary=2400000&res=nr&tds=300000", "salary=60000000&tds=15000000", "salary=1275001", "salary=1600000&year=2025-26&c80=150000", "salary=0", "salary=0&tds=5000", "salary=1275001&age=82", "salary=1275001&res=nr", "salary=0&oth=500000&age=70", "salary=1500000&c80=250000&res=nr", "salary=1500000&basic=600000&nps1b=60000", "salary=1500000&basic=600000&c80=150000&nps1b=60000", "salary=1500000&basic=0&nps1b=60000"],
  "hra-calculator": [ex("hra-calculator"), "basic=600000&hra=300000&rent=360000&gross=1500000", "basic=500000&hra=0&rent=240000&gross=1200000", "basic=500000&da=50000&hra=250000&rent=300000&months=10", "basic=900000&hra=0&rent=240000", "basic=600000&hra=240000&rent=300000&city=other&salary=1200000", "basic=480000&hra=200000&rent=180000&months=7", "basic=800000&hra=320000&rent=60000&salary=1500000", "basic=600000&hra=300000&rent=200000", "basic=600000&hra=300000&rent=0", "basic=400000&hra=300000&rent=500000&city=metro", "basic=0&hra=0&rent=0", "basic=600000&hra=300000", "basic=0&hra=200000&rent=240000"],
  "in-hand-salary-calculator": [ex("in-hand-salary-calculator"), "ctc=1800000&varT=200000&state=Karnataka", "ctc=600000&regime=old", "ctc=4500000&varT=0", "ctc=1500000&state=DL", "ctc=900000&state=MH&woman=1", "ctc=0", "ctc=1275001", "ctc=1600000&rent=0", "ctc=1400000&regime=old&rent=0"],
  "march-tax-saver": [ex("march-tax-saver"), "sal=1500000&regime=old&c80=50000", "sal=1800000&regime=new", "sal=1400000&regime=old&c80=150000&basic=560000", "sal=0", "sal=1275001&regime=new", "sal=1500000&regime=old&c80=250000", "sal=1200000&regime=old&age=82&c80=200000", "sal=1500000&regime=old&basic=600000&nps=60000"],
  "advance-tax-calculator": [ex("advance-tax-calculator"), "tax=250000&tds=100000", "tax=250000&tds=250000", "tax=8000", "how=inc&salary=1800000&age=60&res=res", "tax=400000&tds=50000&p1=0&p2=20000", "tax=5000&tds=8000", "tax=0", "how=inc&salary=0", "how=inc&age=70&other=600000", "how=inc&age=82&other=1500000", "how=inc&salary=1275001", "how=inc&res=nr&other=900000", "how=inc&salary=1500000&res=nr"],
  "tds-rest-of-year-calculator": [ex("tds-rest-of-year-calculator"), "tax=120000&tds=80000", "tax=120000&tds=150000&months=3", "tax=120000&tds=120000&months=2", "tax=0&months=2", "tax=120000&tds=80000&months=0", "tax=120000&tds=150000&months=0", "tax=120000&tds=120000&months=0", "tax=120000&tds=80000&months=1", "tax=120000&tds=100000&months=3", "tax=120000&months=12", "tax=-5", "tax=100&months=13", "tax=100&months=1.5", ""],
  "tax-year-converter": [ex("tax-year-converter"), "by=date&when=2026-05-01", "by=date&when=2026-03-31", "by=date&when=1990-01-01", "by=fy&fy=2021-22", "by=fy&fy=2023-24", "by=fy&fy=2025-26", "by=fy&fy=2017-18", "by=fy&fy=1995-96", "by=fy&fy=2027-28", "by=fy&fy=abc", "by=fy&fy=", "by=date&when=", ""],
  "gratuity-calculator": [ex("gratuity-calculator"), "sector=cov&how=norm&joined=2016-01-01&left=2026-12-31&basic=30000&total=100000&rule50=1",
    "how=working&recv=500000&sal=2000000", "how=working", "sector=govt&joined=2016-01-01&left=2026-12-31", "sector=govt&joined=2016-01-01&left=2026-12-31&recv=900000",
    "joined=2016-01-01", "joined=2022-01-01&left=2021-01-01", "joined=2022-01-01&left=2026-06-30&basic=50000", "joined=2022-01-01&left=2026-08-30&basic=50000",
    "joined=2023-01-01&left=2026-06-30&basic=50000", "how=fixed&joined=2024-01-01&left=2026-06-30&basic=50000", "how=fixed&joined=2026-01-01&left=2026-06-30&basic=40000&regime=old&sal=3000000",
    "sector=not&joined=2010-01-01&left=2026-06-30&basic=50000&avg10=55000&prior=100000&recv=800000", "joined=1980-01-01&left=2026-06-30&basic=500000&sal=1500000",
    "joined=2026-06-30&left=2026-06-30&basic=500000", "how=death&joined=2026-01-01&left=2026-03-15&basic=50000", "joined=2020-01-01&left=2026-06-30",
    "joined=2010-01-01&left=2026-06-30&basic=60000&recv=3000000&prior=500000&regime=old&age=62&sal=1200000&oth=100000&ded=150000"],
  "ppf-ssy-keep-alive-checker": [ex("ppf-ssy-keep-alive-checker"), "", "ppf=1&ppf_miss=3", "ppf=1&ppf_miss=1&ssy=1&ssy_miss=1&ssy_yrs=1",
    "ssy=1&ssy_miss=1&ssy_yrs=16", "ssy=1&ssy_miss=0&ssy_yrs=16", "ppf=1&ssy=1&ssy_miss=2&ssy_yrs=16", "ssy=1&ssy_miss=1", "ssy=1&ssy_miss=5&ssy_yrs=2",
    "ssy=1&ssy_miss=16", "ssy=1&ssy_yrs=22", "ppf=1&ppf_miss=16", "ppf=1&ppf_miss=1.5", "ssy=1&ssy_miss=15&ssy_yrs=14"]
};
// Every built Hindi calculator page needs at least one input set above.
{
  const hiDir = path.resolve(__dirname, "../../hi");
  const missing = fs.readdirSync(hiDir).filter((d) => fs.existsSync(path.join(hiDir, d, "index.html")) && !CASES[d]);
  if (missing.length) { console.log("FAIL: Hindi calculator page(s) with no CASES entry in tests/hindi.js: " + missing.join(", ")); process.exit(1); }
}
// The built files: each Hindi page is small (the table is in the shared, cached assets/hi.js, not in the page), and the
// menu and footer labels are in Hindi.
const MENU_EN = ["Tax breaks", "Tax calendar", "Ask a question", "Tax myths", "Tax quiz", "Your home", "Home loan",
  "Tax breaks by state", "Ask TaxBachat"];
{
  const root = path.resolve(__dirname, "../.."), hiDir = path.join(root, "hi"), bad = [];
  const js = fs.readFileSync(path.join(root, "assets/hi.js"), "utf8");
  if (js.includes("/*HI_DICT*/") || !js.includes('"Tax calendar":"कर कैलेंडर"')) bad.push("assets/hi.js has no Hindi table");
  const sw = fs.readFileSync(path.join(root, "sw.js"), "utf8");
  if (!/assets\/hi\.js\?v=/.test(sw)) bad.push("sw.js does not precache assets/hi.js");
  for (const d of fs.readdirSync(hiDir).concat(["../offline/hi"])) {
    const f = path.join(hiDir, d, "index.html");
    if (!fs.existsSync(f)) continue;
    const h = fs.readFileSync(f, "utf8");
    if (h.length > 100 * 1024) bad.push(d + ": " + h.length + " bytes (over 100 KB)");
    if (d !== "../offline/hi" && !/<script src="[^"]*assets\/hi\.js\?v=[0-9a-f]+" defer>/.test(h)) bad.push(d + ": does not load assets/hi.js");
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
          for (let t; (t = w.nextNode());) if (!t.parentElement.closest("script,style,noscript")) english.push(t.nodeValue.trim());
          // The footnote of assumptions is worded differently on each page, so the figures are compared without it.
          const c = o.cloneNode(true);
          [...c.children].filter((x) => x.matches("p.small:not([id])")).forEach((x) => x.remove());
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

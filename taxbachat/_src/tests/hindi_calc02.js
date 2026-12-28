// Chunk calc02 (hi-expansion): nine salary calculators. Copy of tests/hindi.js's harness with this chunk's input sets.
// node taxbachat/_src/tests/hindi_calc02.js (build first)
// Each Hindi calculator page must show the same figures as its English page for the same inputs, and no English
// sentence in its result panel for the sample inputs.   node taxbachat/_src/tests/hindi.js
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "salary-hike-calculator": [ex("salary-hike-calculator"), "ctc=1300000", "ctc=1300000&mode=ctc", "ctc=1300000&mode=pct", "ctc=1300000&mode=ctc&newCtc=1300000", "ctc=1000000&mode=pct&pct=10&state=KA", "ctc=1800000&mode=pct&pct=15&state=MH&regime=old&rent=300000&city=metro", "ctc=1500000&mode=ctc&newCtc=1200000&state=DL", "ctc=1340000&mode=pct&pct=3&state=DL", "ctc=2000000&mode=pct&pct=20", "ctc=1400000&mode=ctc&newCtc=1300000&state=DL", "ctc=600000&mode=pct&pct=50&state=KA&pf=cap", "ctc=100&mode=pct&pct=10", "ctc=6000000&mode=pct&pct=10&state=TN&woman=1&ptx=2400&other80c=50000&dedOther=25000&regime=old", ""],
  "compare-job-offers": [ex("compare-job-offers"), "fixed_1=1200000", "fixed_1=1200000&fixed_2=1000000&vr_2=200000&pay_2=50&stock_2=100000&ben_2=50000&state_1=DL&state_2=DL", "fixed_1=1200000&fixed_2=1100000&join_2=200000&claw_2=12&pf_1=cap&state_1=KA&state_2=MH", "fixed_1=1500000&fixed_2=1500000", "fixed_1=1000000&fixed_2=1500000&fixed_3=1400000&join_3=300000&claw_3=24&regime=old&rent_1=240000&city_1=metro&other80c=50000", "fixed_1=100&fixed_2=1000000", "fixed_1=2000000&fixed_2=1800000&ben_1=100000&incl=0&ben_2=200000&stock_1=300000", ""],
  "first-job-tax-calculator": [ex("first-job-tax-calculator"), "ctc=600000", "ctc=1500000&month=0&state=KA", "ctc=1500000&month=0&regime=old&rent=200000&city=metro", "ctc=300000&month=8", "ctc=1800000&month=6&join=200000&other=50000&state=MH", "ctc=100&month=1", "ctc=900000&month=11&regime=old&other80c=50000&dedOther=10000", "ctc=2400000&month=2&regime=old", ""],
  "relocation-allowance-calculator": [ex("relocation-allowance-calculator"), "travel=1000&lump=500&lump_spent=600", "hotel=5000", "hotel=5000&hotel_days=400", "bonus=100&repaid=200", "kind=join&travel=40000&goods=60000&insur=5000&hotel=90000&hotel_days=10&lump=100000&salary=1800000", "mode=cash&bills=0&travel=40000&insur=5000&salary=1800000", "hotel=90000&hotel_days=20&salary=1800000", "hotel=90000&hotel_days=20", "kind=join&hotel=90000&hotel_days=20", "lump=100000&lump_spent=40000&brok=50000&deposit=150000&salary=900000", "deposit=300000", "deposit=300000&rate=9&deposit_months=6&salary=1800000&regime=old&ded=150000", "bonus=200000&repaid=100000&salary=1800000", "bonus=200000&salary=1800000", "travel=10000&salary=500000", ""],
  "it-employee-tax-planner": [ex("it-employee-tax-planner"), "fixed=100&basic=200", "fixed=1000&hra=2000", "fixed=1000&epf=2000", "fixed=1500000", "fixed=1800000&basic=720000&hra=300000&rent=360000&c80=50000&d80=10000&regime=old", "fixed=1800000&basic=720000&hra=300000&city=other", "fixed=6000000&bonus=1000000&rsu=2000000&esop=500000&basic=2400000&epf=288000&epfer=600000&enps=336000&home=200000&other=100000", "fixed=1200000&basic=0&rent=200000", "fixed=2500000&basic=1000000&hra=400000&rent=500000&home=300000&c80=150000&d80=25000&d80p=50000&parsen=yes&age=40&epf=120000&epfer=120000", ""],
  "payroll-investment-declaration": [ex("payroll-investment-declaration"), "", "salary=1800000", "salary=1800000&regime=old&hra=300000&rent=360000&months=4&paid=100000", "salary=1800000&regime=new&hra=300000&rent=360000&c80x=50000&nps=50000&d80=25000&months=6", "salary=1500000&regime=old&epf=100000&prin=100000&c80x=50000&nps=80000&basic=600000&months=3", "salary=2500000&regime=old&hra=400000&months=0", "salary=1800000&regime=old&hra=300000&months=5&d80=40000&sr=1&d80p=60000&srp=1&home=250000&lta=40000&enps=100000", "salary=1800000&months=13", "salary=900000&regime=old&months=12&paid=0", "salary=1200000&regime=old&rent=90000&hra=100000&city=other&months=1"],
  "pro-monthly-tax-plan": [ex("pro-monthly-tax-plan"), "gross=1800000", "gross=1800000&regime=new&bonus=300000&bmonth=6", "gross=1800000&regime=old&bonus=200000&bmonth=9&bknown=1&declMonth=10&rent=360000&hra=300000&basic=720000", "gross=1500000&monthsPaid=6&prevSalary=600000&prevTds=50000&regime=old", "gross=2400000&other=500000&otherTds=20000", "gross=1200000&other=100000&age=65&regime=old", "gross=1200000&other=60000", "gross=3000000&regime=old&c80=150000&nps1b=50000&d80self=25000&d80par=50000&parSenior=1&homeInt=200000&lta=30000&enps=100000&epf=100000", "gross=900000&monthsPaid=3&bonus=50000&bmonth=1"],
  "employer-perks-tax-checker": [ex("employer-perks-tax-checker"), "", "gifts=10000", "gifts=15000&salary=1200000", "cash=5000&mrate=31.2", "pu_1=o&bal_1=300000&rt_1=4&mo_1=12", "pu_1=o&bal_1=300000&rt_1=4&mo_1=6&bench=9&pu_2=d&bal_2=500000&salary=2000000", "pu_1=o&bal_1=150000&pu_2=d&bal_2=100000", "meals=22&mealv=150&salary=1000000", "edu=100000&kids=3&host=250000&hkids=3&regime=new&salary=1500000", "edu=50000&kids=2&host=100000&hkids=1&regime=old", "phone=24000&nobill=1&salary=1500000", "phone=24000"],
  "bulk-tax-calculator": ["csv=" + encodeURIComponent("name,gross salary,basic,HRA received,rent,80C,80D,NPS employee,employer NPS,home loan interest,age,metro yes/no\nRaj,1500000,600000,300000,0,0,0,0,0,0,34,yes\nBen,2000000,1000000,500000,600000,150000,25000,50000,0,200000,40,yes"), "", "csv=" + encodeURIComponent("name,age"), "csv=" + encodeURIComponent("name,gross salary\nA,abc\nB,-5\nC,1000000"), "csv=" + encodeURIComponent("name,gross salary,basic,HRA received,rent,80C,80D,NPS employee,employer NPS,home loan interest,age,metro yes/no\nRaj,1500000,600000,300000,0,200000,40000,80000,200000,300000,,maybe\nAli,900000,0,100000,100000,0,0,0,0,0,150,\nSam,1275000,500000,0,0,0,0,0,0,0,35,yes"), "csv=" + encodeURIComponent("x,y\n1,2"), "csv=" + encodeURIComponent("name,basic\nA,100"), "csv=" + encodeURIComponent("name,gross salary,foo,bar\nA,1200000,1,2\nB,2400000,3,4\n\"C,500000")]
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
const OK = /\b(80[A-Z]{1,6}|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|PPF|ELSS|LTA|PAN|FD|RD|UPI|AIS|ITR|CSV|PDF|Excel|WhatsApp|Form|TaxBachat|SIP|lakh|crore|Company)\b/g;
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
          for (let t; (t = w.nextNode());) if (!t.parentElement.closest('script,style,noscript,.out [lang="en-IN"]')) english.push(t.nodeValue.trim());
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

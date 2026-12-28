// Hindi expansion, chunk calc04: each of these Hindi calculator pages must show the same figures as its English page for
// the same inputs, and no English sentence in its result panel.   node taxbachat/_src/tests/hindi_calc04.js
// Build first (python3 taxbachat/_src/build.py). The harness is the one in tests/hindi.js.
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "epf-withdrawal-tax-calculator": [ex("epf-withdrawal-tax-calculator"), "", "yrs=6&ee=60000&er=25000&int=15000", "yrs=2&why=forced&ee=60000&er=25000", "yrs=3&ee=20000&er=10000&int=5000", "yrs=3&ee=60000&er=25000&int=15000&pan=n", "yrs=3&ee=60000&er=25000&int=15000&f15=y", "yrs=3&ee=600000&er=250000&int=150000&f15=y&sal=2000000", "yrs=3&ee=60000&er=25000&int=15000&pan=n&f15=y&regime=old&c80=30000&sal=900000"],
  "company-car-perquisite-calculator": [ex("company-car-perquisite-calculator"), "", "own=emp&use=work", "own=emp&use=priv&k=600000", "own=me&use=both&k=200000", "own=me&use=priv&k=200000", "own=emp&use=both&cc=big&drv=1&salary=300000", "own=emp&use=both&cc=small&salary=1500000&regime=old"],
  "employer-nps-calculator": [ex("employer-nps-calculator"), "", "basic=1200000&salary=2500000&regime=old&age=30", "basic=1200000&salary=2500000&regime=old&gov=1", "basic=3000000&salary=6000000&epfer=500000", "basic=0&salary=1000000", "basic=600000&salary=900000"],
  "payslip-checker": [ex("payslip-checker"), "", "month=2026-02&basic=50000&hra=20000&special=30000&pf=1800&pt=300&tds=0&net=97900&regime=old&state=KA&rent=300000", "month=2026-11&basic=10000&hra=5000&pf=500&pt=500&tds=1000&net=100", "month=2026-11&basic=200000&hra=80000&special=100000&pf=3000&pt=200&tds=10000&net=1000&state=DL", "month=2026-08&basic=50000&pf=6000&state=GJ&tds=50000&net=0", "month=2026-11&basic=50000&hra=20000&special=30000&pf=3000&pt=200&tds=9000&net=87800&regime=old&city=metro&rent=240000&bonus=100000&ded=150000&state=TG"],
  "rent-to-parents-calculator": [ex("rent-to-parents-calculator"), "", "basic=1200000&hra=600000&salary=3000000&rent=600000", "basic=600000&hra=0&salary=1200000&rent=240000", "basic=1200000&hra=600000&salary=3000000&rent=0", "basic=1200000&hra=600000&salary=3000000&rent=800000&page=50&ppen=2000000&pint=300000", "basic=500000&hra=200000&salary=900000&rent=300000&city=other&page=82"],
  "pro-life-events-plan": [ex("pro-life-events-plan"), "", "ctc=2400000", "ctc=2400000&evBonus=1&evBonusAmt=300000&evBonusFlex=1&evBonusRise=10&evBonusMonth=4", "ctc=2400000&regime=old&rent=360000&evMove=1&evMoveMonths=6&evMoveRent=480000&evMoveCity=other", "ctc=2400000&evMarry=1&evMarryInc=600000&evMarryAge=30", "ctc=2400000&evLeave=1&evLeaveMonths=8&evLeaveGrat=0&evLeaveYears=4.6&evLeaveBasic=80000&evLeaveCovered=1&evLeaveLeave=300000&evLeaveEpf=500000&evLeaveEpfTax=200000&evLeaveEpfYears=3&evLeaveArr=200000&evLeaveArrInc=1500000", "ctc=2400000&evAbroad=1&evAbroadMonths=5&evAbroadDays=150&evAbroadPrior=400&evAbroadCit=1&evAbroadFor=3000000", "ctc=2400000&evAbroad=1&evAbroadMonths=8&evAbroadDays=200&evAbroadPrior=1460&evAbroadFor=3000000", "ctc=2400000&evPar=1&evParPrem=50000&evParDdb=200000&evParRecv=50000&parSenior=1", "ctc=2400000&evJob=1&evJobMonths=4&evJobDecl=1&evJobNotice=50000", "ctc=900000&evChild=1&evChildGirl=1", "ctc=2400000&regime=new&evHome=1&evHomeLoan=5000000&evHomeRate=9&evHomeTenure=20&evHomeMonths=12&evHomeStamp=300000"],
  "pro-retirement-plan": [ex("pro-retirement-plan"), "", "age=35&retAge=60", "age=58&retAge=60&ctc=3000000&retGov=gov&retPension=20000&retCommuteLump=1000000&retCommutePct=33", "age=40&retAge=55&ctc=6000000&epf=800000&retSuper=200000&enps=500000&nps1b=50000&regime=old", "age=70&retAge=60", "age=30&retAge=60&ctc=1200000&regime=new&retEpfBal=0&retNpsBal=0"],
  "pro-scenario-compare": [ex("pro-scenario-compare"), "", "ctc=3000000", "ctc=3000000&sc1on=1&sc1name=X&sc1regime=old", "ctc=1500000&spouseIncome=800000&regime=new&sc1on=1&sc2on=1&sc3on=1"],
  "pro-plan-tracker": [ex("pro-plan-tracker"), "", "ctc=2400000", "ctc=2400000&trkMonths=10&trkTds=100000&regime=old&c80=150000&nps1b=50000&d80self=25000&homeInt=200000", "ctc=2400000&trkMonths=11&trkTds=300000&regime=new", "ctc=2400000&trkMonths=3&trkTds=0&regime=old&rent=360000&trkPaidRent=50000"]
};
// The menu labels that must not stay English (as in tests/hindi.js).
const MENU_EN = ["Tax breaks", "Tax calendar", "Ask a question", "Tax myths", "Tax quiz", "Your home", "Home loan",
  "Tax breaks by state", "Ask TaxBachat"];
// What the user typed (names, a PAN) is shown as typed, so a result text equal to an input value is not counted as English.
const typed = (q) => new Set(q.split("&").map((x) => decodeURIComponent(x.split("=")[1] || "").trim()).filter(Boolean));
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
      const tq = typed(q), left = res.hi.nodes.filter((t) => !tq.has(t) && /[A-Za-z]{4,}/.test(t.replace(OK, "").replace(/\([^)]*\)/g, "")) && !/[ऀ-ॿ]/.test(t));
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

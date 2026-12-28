// Hindi expansion, chunk calc03: each of these Hindi calculator pages must show the same figures as its English page for
// the same inputs, and no English sentence in its result panel.   node taxbachat/_src/tests/hindi_calc03.js
// Build first (python3 taxbachat/_src/build.py). The harness is the one in tests/hindi.js.
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "two-employers-tax-calculator": [ex("two-employers-tax-calculator"), "", "sal1=800000&sal2=900000&tds1=0&tds2=20000&left=4",
    "sal1=800000&sal2=800000&left=1&senior=1", "sal1=500000&sal2=300000&tds1=60000&tds2=40000", "sal1=600000&sal2=600000&tds1=10000&tds2=10000&regime=old&exempt=50000&ded=150000&other=50000",
    "sal1=900000&sal2=900000&pay=2026-12-01", "sal1=1500000&sal2=2000000&tds1=200000&tds2=100000&pay=2027-09-15", "sal1=700000&sal2=700000&tds1=56000&tds2=6900"],
  "employee-tax-briefing-pack": [ex("employee-tax-briefing-pack"), "", "company=Acme&contact=hr%40acme.in&declare=2027-01-10&proofs=2027-02-15&enps=1&meal=1&lta=1&car=1"],
  "leave-encashment-calculator": [ex("leave-encashment-calculator"), "", "avg=50000", "avg=50000&credit=100", "when=leave&sector=pvt&avg=50000&credit=100&years=2",
    "when=leave&sector=govt&avg=80000&credit=300&sal=1500000", "when=work&avg=60000&credit=20&sal=1200000", "when=leave&sector=pvt&avg=80000&recv=500000&prior=2400000&sal=1200000",
    "when=leave&sector=pvt&avg=100000&years=10&credit=300&perYear=30&availed=100&sal=3000000&regime=old&age=58", "when=leave&sector=pvt&avg=80000&recv=3000000&years=20&sal=1000000"],
  "full-and-final-settlement-calculator": [ex("full-and-final-settlement-calculator"), "", "gross=100000&dpaid=40&dmonth=30", "gross=100000&nreq=-1",
    "gross=100000&basic=40000&leaveD=10", "gross=100000&basic=40000&joined=2026-01-01&lastday=2025-01-01&leaveD=10",
    "emp=pvt&joined=2020-01-01&lastday=2026-12-31&gross=200000&basic=80000&dpaid=31&dmonth=31&leaveD=300&grat=500000&bonus=100000&npay=50000&sep=retr&sepAmt=600000&nreq=90&nserved=10&nbasis=gross&claw=200000&pf=9600&pt=200&tds=300000&sal=2000000",
    "emp=govt&joined=2000-01-01&lastday=2026-06-30&gross=150000&basic=90000&dpaid=30&leaveD=300&grat=2000000&sep=vrs&sepAmt=800000&sal=1000000&regime=old",
    "gross=30000&basic=12000&dpaid=2&nreq=90&nserved=0&nbasis=gross&claw=500000"],
  "salary-arrears-relief-calculator": [ex("salary-arrears-relief-calculator"), "", "yr_1=2025-26&arr_1=200000&inc_1=1000000",
    "sal=3000000&yr_1=2019-20&arr_1=300000&inc_1=600000&rg_1=new&yr_2=2022-23&arr_2=200000&inc_2=900000&rg_2=old",
    "sal=600000&yr_1=2024-25&arr_1=100000&inc_1=2500000&rg_1=old&regime=old&age=65"],
  "rent-receipt-generator": [ex("rent-receipt-generator"), "", "tenant=A&landlord=B&addr=C&rent=125000&from=2026-04&to=2026-04&mode=cash",
    "tenant=A&landlord=B&addr=C&rent=8000&from=2026-04&to=2026-08&style=quarter&when=start&mode=cheque",
    "tenant=A&landlord=B&addr=C&rent=30000&from=2026-04&to=2027-03", "tenant=A&landlord=B&addr=C&rent=30000&from=2026-04&to=2027-03&pan=XYZ",
    "tenant=A&landlord=B&addr=C&rent=30000&from=2027-01&to=2026-04", "tenant=A&landlord=B&addr=C&rent=10000&from=2025-04&to=2027-03",
    "tenant=A&landlord=B&addr=C&rent=10000000&from=2026-04&to=2026-05&pan=ABCDE1234F&mode=upi"],
  "pro-family-multi-year-plan": [ex("pro-family-multi-year-plan"), "", "ctc=1200000",
    "ctc=3000000&basic=1200000&hra=480000&rent=360000&famParHome=1&famRentMonths=10&parentsIncome=300000&parSenior=1&famMarried=yes&spouseIncome=1800000&spouseAge=62&homeJoint=1&famLoanInt=400000&famLoanPrin=250000&homeInt=200000&homePrin=125000&payRise=12&regime=old",
    "ctc=6000000&famMarried=yes&spouseIncome=500000&payRise=20"],
  "pro-other-income-plan": [ex("pro-other-income-plan"), "", "ctc=2000000&oiSav=20000&oiFd=200000&oiFdTds=20000",
    "ctc=2400000&oiDiv=50000&oiRent=360000&oiMuni=10000&oiRentInt=300000&oiEqSt=100000&oiEqLt=300000&oiEqUnreal=50000&oiOtherSt=50000&oiOtherLt=100000&oiStLoss=20000&oiLtLoss=10000&oiLossBook=30000&oiLossKind=lt&oiEsopPerq=400000&oiEsopGain=100000&oiEsopKind=lto&oiFee=1200000&oiFeeCost=100000&oiFeeTds=120000&oiVda=50000&oiVdaLoss=20000&oiVdaTds=500&regime=old",
    "oiFd=300000&oiFdTds=30000&age=65", "ctc=1500000&oiHoldGain=200000&oiHoldBuy=2026-06-01&oiHoldSell=2026-12-01&oiEqLt=50000",
    "ctc=1000000&oiFee=6000000&oiEsopPerq=100000&oiEsopIn=1&oiStLoss=500000", "oiFee=400000&oiFeeProf=no&oiLtLoss=50000&oiEqUnreal=100000"],
  "pro-investment-plan": [ex("pro-investment-plan"), "", "ctc=1200000&invAmt=100000&regime=new",
    "ctc=3000000&invAmt=500000&invYears=2&invRisk=low&invLiq=high&age=50&invHealthOk=1&regime=old&invVpfOk=1",
    "ctc=2400000&invAmt=400000&invYears=25&invRisk=high&invDaughter=1&invDaughterAge=12&invEnpsOk=1&invRPpf=7.5&d80self=5000&parSenior=1",
    "ctc=1800000&invAmt=0"]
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

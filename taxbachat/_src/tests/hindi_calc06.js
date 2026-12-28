// Chunk calc06 (hi-expansion): nine filing calculators (refund, late fee, updated return, notices, checklist, CA pack,
// forms). A copy of tests/hindi.js's harness with this chunk's input sets.
// Each Hindi calculator page must show the same figures as its English page for the same inputs, and no English
// sentence in its result panel for the sample inputs.   node taxbachat/_src/tests/hindi.js
// Build first (python3 taxbachat/_src/build.py).
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const serve = require("./serve");
const tools = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "refund-estimator": [ex("refund-estimator"), "yr=2025-26&tax=85000&tds=110000&filed=on&rdate=2026-10-01", "tax=85000&tds=110000", "tax=85000&tds=90000&rdate=2026-10-01", "tax=85000&tds=40000", "tax=85000&tds=85000", "sal=1500000&tds=150000&tcs=5000&adv=10000&sat=2000&rdate=2026-12-01", "sal=1500000&regime=old&ded=150000&age=62&oth=50000&tds2=20000&tds=150000", "tax=85000&tds=110000&filed=late&fdate=2026-11-01&rdate=2026-10-01", "tax=85000&tds=110000&filed=late", "tax=85000&tds=110000&filed=late&fdate=2026-09-01&rdate=2026-12-01", "tax=85000&tds=110000&rdate=2026-03-01", "yr=2026-27&sal=900000&tds=5000", "tds=5000", ""],
  "late-filing-fee-calculator": [ex("late-filing-fee-calculator"), "yr=2025-26&kind=sal&inc=1200000&unpaid=40000&fdate=2026-12-20", "inc=400000&fdate=2026-10-20", "inc=300000&fdate=2026-10-20&unpaid=5000", "inc=1200000&fdate=2026-07-20", "inc=1200000&fdate=2027-01-20&unpaid=40000", "kind=biz&inc=1200000&unpaid=40000&fdate=2026-12-20&pay=20000&payon=2026-10-05&loss=50000", "kind=aud&inc=1200000&unpaid=40000&fdate=2026-12-20&pay=20000", "inc=1200000&fdate=2026-12-20&oldr=1&loss=10000", "inc=1200000&fdate=2026-09-10", "yr=2026-27&inc=600000&must=1&fdate=2027-09-01&unpaid=10000", "inc=300000&must=1&fdate=2026-12-02", "inc=1200000&fdate=2026-12-20&pay=40000&payon=2026-07-01&unpaid=40000", ""],
  "updated-return-calculator": [ex("updated-return-calculator"), "yr=2023-24&regime=new&base=1500000&extra=200000&when=2026-12-09", "yr=2021-22&extra=200000&when=2026-12-09", "yr=2021-22&extra=200000&rate=30&when=2026-12-09", "yr=2021-22&taxk=50000&when=2027-12-09", "yr=2025-26&extra=200000&base=1000000&when=2026-12-09", "yr=2025-26&extra=200000&base=1000000&when=2027-02-09", "yr=2024-25&extra=200000&base=1000000&when=2026-12-09&nob=1&notice=1", "yr=2022-23&extra=100000&rate=20&when=2027-01-09&regime=old&age=65", "yr=2023-24&regime=old&base=1500000&extra=200000&when=2029-03-01", "yr=2023-24&taxk=1000&when=2025-03-01", "yr=2024-25&base=1500000&extra=200000&when=2030-03-01", ""],
  "notice-explainer": [ex("notice-explainer"), "n=adj-143-1-a", "n=int-nil", "n=int-refund", "n=int-demand", "n=defective", "n=inquiry-142-1", "n=scrutiny-143-2", "n=reassess-148a", "n=reassess-148", "n=demand-156", "n=setoff-245", "n=penalty-270a", "n=info-133-6", "n=ais-campaign", "n=rect-154", "n=best-judgment-144", "n=int-demand&act=old", "n=ais-campaign&act=old", "q=demand", "q=143(2)", "q=refund", "q=zzzz", "q=scrutiny%20notice", "q=148", ""],
  "intimation-143-1-checker": [ex("intimation-143-1-checker"), "res=demand&amt=14600", "pk_tax=1", "pk_tax=1&pk_ded=1&ded_r=5000", "pk_tax=1&tax_r=0&tax_i=54600&res=demand&amt=54600", "pk_paid=1&paid_r=60000&paid_i=40000&res=demand&amt=54600", "pk_inc=1&ti_r=1000000&ti_i=1100000", "pk_tax=1&tax_r=60000&tax_i=50000&pk_paid=1", "gi_r=1200000&ded_r=150000&ti_r=1050000&tax_r=0&paid_r=60000&gi_i=1200000&ded_i=100000&ti_i=1100000&tax_i=54600&paid_i=40000&res=demand&amt=14600", "gi_r=1200000&gi_i=1200000", "gi_r=1200000&gi_i=1300000&ded_r=100000&ded_i=150000&ti_r=1000000&ti_i=900000&tax_r=50000&tax_i=60000&int_r=0&int_i=3000&fee_r=0&fee_i=5000&paid_r=100000&paid_i=120000&res=refund&amt=30000&i244=500&rg=diff", "gi_r=1200000&gi_i=1100000&ti_r=1200000&ti_i=1100000&tax_r=60000&tax_i=60000&paid_r=80000&paid_i=80000&res=refund&amt=20000", "gi_r=1200000&gi_i=1200000&ti_r=1200000&ti_i=1200000&tax_r=60000&tax_i=70000&paid_r=60000&paid_i=60000&res=demand&amt=10000", "gi_r=1200000&gi_i=1200000&tax_r=60000&tax_i=60000&paid_r=60000&paid_i=60000&res=nil&amt=500", ""],
  "tax-notice-risk-checker": [ex("tax-notice-risk-checker"), "p_sal=1800000&p_int=20000&a_sal=1800000&a_int=60000&a_cg=250000&t_claim=205000&t_26as=190000&regime=old&d80c=150000&d80d=25000&d80g=30000&g_cash=1&f16=100000&hra=120000&rent=300000&x_cash=1200000&refund=70000", "p_sal=1000000&a_int=50000&a_div=30000&a_rent=200000&p_rent=100000&a_biz=500000&a_sal=1100000", "p_sal=1000000&d80c=100000&hra=50000", "p_sal=1000000&regime=old&d80c=200000&d80d=120000&hra=300000&rent=200000&f16=50000&proof=1&g_unv=1&d80g=5000", "p_sal=1000000&regime=old&d80d=80000", "p_sal=100000&regime=old&hra=200000&rent=500000&lpan=1", "p_sal=1000000&t_claim=50000&refund=80000", "p_sal=1000000&t_claim=0&refund=60000", "p_sal=1000000&t_claim=120000&refund=110000", "p_sal=500000&x_prop=5000000&x_forex=1500000&x_card=1200000&x_inv=1100000&x_cash=1000000", "p_sal=50000000&x_cash=1000000", "fa=1", "p_biz=500000&regime=old", "late=1", "prior=1", "emp=2&p_sal=1000000", "emp=2&std2=1&p_sal=1000000", "p_sal=1000000&a_sal=1000000", ""],
  "pre-filing-checklist": [ex("pre-filing-checklist"), "sal=1&int=1&inv=1&regime=old", "sal=1&jobs=1&rent=1&home=1&let=1&inv=1&don=1&cg=1&biz=1&fa=1&regime=old", "sal=1&rent=1&inv=1&don=1", "jobs=1&regime=old", "fa=1&regime=old", "sal=1&regime=unsure", "biz=1&regime=new", "int=1", ""],
  "ca-handoff-pack": ["cap_name=%E0%A4%86%E0%A4%B6%E0%A4%BE&cap_q=%E0%A4%95%E0%A5%8D%E0%A4%AF%E0%A4%BE%20%E0%A4%AE%E0%A5%88%E0%A4%82%20%E0%A4%B5%E0%A5%8D%E0%A4%AF%E0%A4%B5%E0%A4%B8%E0%A5%8D%E0%A4%A5%E0%A4%BE%20%E0%A4%AC%E0%A4%A6%E0%A4%B2%E0%A5%82%E0%A4%81%3F", "cap_pan=XYZ", "cap_anon=1", "s_profile=0&s_regime=0&s_scen=0&s_audit=0&s_saved=0&s_docs=0&s_q=0", ""],
  "old-to-new-form-finder": [ex("old-to-new-form-finder"), "q=16", "q=130", "q=26AS", "q=15G", "q=140", "q=1", "q=zzz", "q=Form%2016", "q=3CD", ""]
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

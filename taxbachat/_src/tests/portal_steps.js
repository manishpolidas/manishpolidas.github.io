// Checks on built pages: steps confirmed on the e-filing portal (17 Dec 2026). Run: node tests/portal_steps.js
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..", "..");
const read = (slug) => fs.readFileSync(slug.endsWith(".js") ? path.join(root, slug) : path.join(root, slug, "index.html"), "utf8");
const checks = [
  ["assets/t/ais-parse.js", (h) => !h.includes("not mine") || "ais-parse still names options"],
  ["pan-aadhaar-link-guide", (h) => !h.includes("30 days") || "PAN guide still says 30 days"],
  ["refund-estimator", (h) => h.includes("Refund Reissue") || "no Refund Reissue route"],
  ["refund-estimator", (h) => !h.includes("from the same place") || "old reissue wording"],
  ["rectification-request", (h) => h.includes("withdrawn") || "no withdrawal note"],
  ["rectification-request", (h) => h.includes("AO") || "no AO route"],
  ["advance-tax-calculator", (h) => h.includes("Challan Correction") || "no Challan Correction"],
  ["advance-tax-calculator", (h) => h.includes("7 days") || "no 7 days"],
  ["advance-tax-calculator", (h) => h.includes("30 days") || "no 30 days"],
  ["pay-self-assessment-tax-before-filing", (h) => h.includes("Challan Correction") || "no Challan Correction"],
  ["pay-self-assessment-tax-before-filing", (h) => h.includes("7 days") || "no 7 days"],
  ["pay-self-assessment-tax-before-filing", (h) => h.includes("30 days") || "no 30 days"],
  ["pre-filing-checklist", (h) => h.includes("Challan Correction") || "no Challan Correction"],
  ["pre-filing-checklist", (h) => h.includes("7 days") || "no 7 days"],
  ["pre-filing-checklist", (h) => h.includes("30 days") || "no 30 days"],
  ["ais-matcher", (h) => !h.includes("not mine") || "ais-matcher still names options"],
  ["ais-matcher", (h) => h.includes("JSON") || "no JSON format"],
  ["property-purchase-tds-calculator", (h) => h.includes("TRACES portal") || "no TRACES wording"],
  ["property-purchase-tds-calculator", (h) => !h.includes("gets a certificate from the portal") || "old certificate wording"],
  ["rent-tds-calculator", (h) => h.includes("TRACES portal") || "no TRACES wording"],
  ["presumptive-tax-for-professionals", (h) => h.includes("company director") || "no ITR-4 bars"],
  ["presumptive-tax-for-small-business", (h) => h.includes("company director") || "no ITR-4 bars"],
  ["presumptive-tax-for-goods-vehicles", (h) => h.includes("company director") || "no ITR-4 bars"],
  ["presumptive-tax-calculator", (h) => h.includes("company director") || "no ITR-4 bars"],
  ["tax-audit-checker", (h) => h.includes("30 September 2026") || "no AY 2026-27 audit date"],
  ["notice-explainer", (h) => h.includes("undisputed") || "no undisputed part"],
  ["notice-explainer", (h) => h.includes("confirmed") || "no confirmed demand"],
  ["notice-explainer", (h) => h.includes("5 MB") || "no 5 MB limit"],
  ["notice-explainer", (h) => !h.includes("15 days from the date of the notice") || "defective card still says 15 days from the date"],
  ["intimation-143-1-checker", (h) => h.includes("undisputed") || "no undisputed part"],
  ["itr-filing-guide", (h) => h.includes("139(9A)") || "no 139(9A) filing after condonation"],
  ["itr-filing-guide", (h) => h.includes("approved before") || "no approved-before note"],
  ["itr-filing-guide", (h) => { const m = h.match(/Filing after the delay is condoned[\s\S]*?<\/section>/); return (m && !/within[^<]{0,80}years/.test(m[0])) || "condonation section missing or states a time limit"; }],
  ["belated-return-2025-26", (h) => h.includes("filing after condonation") || "no condonation pointer"],
  ["refund-estimator", (h) => { const w = h.indexOf('id="waiting"'), l = h.indexOf('class="lede"'), f = h.indexOf("<input", l);
    return (l > 0 && f > 0 && w > l && w < f) || "#waiting missing or not between the lede and the form"; }],
  ["refund-estimator", (h) => (h.includes('id="status"') && h.includes('id="reissue"') && h.includes('href="#status"') && h.includes('href="#reissue"')) || "#waiting anchors missing"],
  ["refund-estimator", (h) => ["claim-a-tds-refund/", "reply-to-a-mismatch-notice/", "notice-explainer/"].every((u) => h.slice(h.indexOf('id="waiting"'), h.indexOf("</section>", h.indexOf('id="waiting"'))).includes(u)) || "#waiting links missing"],
  ["claim-a-tds-refund", (h) => h.includes('href="/taxbachat/refund-estimator/#waiting"') || "no link to #waiting"],
];
let bad = 0;
for (const [slug, fn] of checks) { const r = fn(read(slug)); if (r !== true) { bad++; console.log("FAIL", slug, r); } }
console.log(bad ? bad + " failed" : checks.length + " portal-step checks passed");
process.exit(bad ? 1 : 0);

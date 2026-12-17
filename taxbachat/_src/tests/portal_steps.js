// Checks on built pages: steps confirmed on the e-filing portal (17 Dec 2026). Run: node tests/portal_steps.js
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..", "..");
const read = (slug) => fs.readFileSync(path.join(root, slug, "index.html"), "utf8");
const checks = [
  ["pan-aadhaar-link-guide", (h) => !h.includes("30 days") || "PAN guide still says 30 days"],
  ["refund-estimator", (h) => h.includes("Refund Reissue") || "no Refund Reissue route"],
  ["refund-estimator", (h) => !h.includes("from the same place") || "old reissue wording"],
  ["rectification-request", (h) => h.includes("withdrawn") || "no withdrawal note"],
  ["rectification-request", (h) => h.includes("AO") || "no AO route"],
];
let bad = 0;
for (const [slug, fn] of checks) { const r = fn(read(slug)); if (r !== true) { bad++; console.log("FAIL", slug, r); } }
console.log(bad ? bad + " failed" : checks.length + " portal-step checks passed");
process.exit(bad ? 1 : 0);

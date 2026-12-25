// round-64 penalty-and-waiver-calculator: the input sets of the translated pages, read by tests/hindi.js (the slug in a
// tests/hindi_*.js), tests/lang_ur.js, lang_ks.js and lang_te.js (the CASES block below) and tests/i18n_lib.js. The same
// sets are in tests/i18n_cases_penalty-and-waiver-calculator.json. Running this file does nothing.
// Run or required on its own, ex() gives "@example" (tests/i18n_lib.js reads it as the example values).
function ex() { return "@example"; }
const CASES = {
  "penalty-and-waiver-calculator": [ex("penalty-and-waiver-calculator"), "", "yr=2026-27&kind=under&got=2026-12-10&inc=1400000&ass=2000000", "yr=2026-27&kind=g&got=2026-12-10&inc=1400000&ass=2000000", "yr=2026-27&kind=mis&got=2026-12-10&inc=1400000&ass=2000000&app=yes", "yr=2026-27&kind=mis&got=2026-12-10&inc=1400000&ass=2000000&paid=no", "yr=2026-27&kind=mis&got=2026-10-15&inc=1400000&ass=2000000", "yr=2025-26&kind=mis&got=2026-02-10&inc=1000000&ass=1500000&rg=old", "yr=2025-26&kind=g&inc=1000000&ass=1500000&rg=old", "yr=2024-25&kind=under&got=2026-12-20&inc=900000&ass=1300000", "yr=2026-27&kind=under&ret=no&ass=1000000&rg=old", "inc=1500000&ass=1500000"]
};
if (typeof module !== "undefined") module.exports = CASES;

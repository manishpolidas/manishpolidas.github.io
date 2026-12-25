// round-64 business-limits-meter: its input sets, for tests/hindi.js's "every Hindi calculator has a CASES entry"
// check and tests/i18n_lib.js cases(). The sets themselves are in tests/i18n_cases_business-limits-meter.json (every
// language); this file only names them. A data file: no browser here, so running it does nothing.
module.exports = {
  "business-limits-meter": require("./i18n_cases_business-limits-meter.json")["business-limits-meter"]
};

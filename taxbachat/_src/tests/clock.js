// Pinned date for the browser tests. With TB_TODAY=YYYY-MM-DD set (tests/all.py --date sets it), every browser
// context a test opens starts with its clock fixed at noon IST on that day. Tests that set their own clock still
// do; theirs wins. Without TB_TODAY the real clock is used. serve.js loads this, so every test gets it.
const pw = require("playwright");
const at = (day) => new Date(day + "T12:00:00+05:30");
const today = process.env.TB_TODAY || "";
if (today && !/^\d{4}-\d{2}-\d{2}$/.test(today)) throw new Error("TB_TODAY must be YYYY-MM-DD, got " + today);
if (today && !pw.chromium.__tbPinned) {
  pw.chromium.__tbPinned = true;
  const launch = pw.chromium.launch.bind(pw.chromium);
  pw.chromium.launch = async (...a) => {
    const b = await launch(...a), newContext = b.newContext.bind(b);
    b.newContext = async (...o) => { const c = await newContext(...o); await c.clock.setFixedTime(at(today)); return c; };
    b.newPage = async (...o) => { const c = await b.newContext(...o), p = await c.newPage(); p.on("close", () => c.close().catch(() => {})); return p; };
    return b;
  };
}
module.exports = { today, at };

/* Salary slip and offer letter decoder: the text reader. Pure functions on text (no DOM, no network), on TB.sd.
   It needs TB.doc.amount from doc-parse.js.

   TB.sd.parse(text) -> { fields: {key: {v, conf, unit, label}}, basis: "month"|"year", isSlip, notes: [], skipped: [], found }
   Keys: basic da hra lta special conv medical bonus meal tel gross epfer npser grat ins ctc epfee pt tds net.
   Every value is in `basis` (a month for a payslip, a year for an offer letter or a break-up given a year). conf is
   "ok" or "check": the figures are matched by the words next to them, then tested against the slip's own sums. */
(function () {
  var TB = (window.TB = window.TB || {});
  var D = TB.doc || {};
  var SD = (TB.sd = TB.sd || {});

  SD.KEYS = ["basic", "da", "hra", "lta", "special", "conv", "medical", "bonus", "meal", "tel", "gross", "epfer", "npser", "grat", "ins", "ctc", "epfee", "pt", "tds", "net"];
  var EARN = ["basic", "da", "hra", "lta", "special", "conv", "medical", "bonus", "meal", "tel"];
  var SUMMED = { special: 1, bonus: 1 };

  var MONTHS = /^(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec|january|february|march|april|june|july|august|september|october|november|december|fy|year|of|ay)\.?$/i;
  var NOTAMT_BEFORE = /^(section|sec|of|no|no\.|days?|day|month|year|fy|ay|part|form|row|serial|sl|sr|u\/s|for|in|on|at|to|from|and|the|per|under|paid|payable|worked|working|lop)$/i;
  var CUR = /(?:₹|\brs\.?|\binr)\s*(?=[\d(\-−])/gi;
  var UNIT_M = /per\s*month|\bp\.?\s?m\.?(?=\s|$)|monthly|\/\s*month|a\s+month|\bpm\b|per\s*mth|mthly/i;
  var UNIT_Y = /per\s*(?:annum|anum|year|yr)|\bp\.?\s?a\.?(?=\s|$)|annual|yearly|\/\s*(?:year|yr|annum)|\bpa\b|a\s+year/i;
  var SLIP = /pay\s?slip|salary\s+slip|pay\s+period|pay\s+date|net\s*pay|days\s*(?:paid|payable|worked)|salary\s+for\s+the\s+month|pay\s+for\s+the\s+month|paid\s+days/i;
  var HEAD_COLS = /per\s+month|current\s+month|this\s+month|monthly|per\s+annum|per\s+year|annually|annual|yearly|year\s+to\s+date|year-to-date|ytd|cumulative|\bpm\b|\bpa\b/gi;

  function colType(s) {
    s = s.toLowerCase();
    if (/month|\bpm\b|current/.test(s)) return "m";
    if (/ytd|cumulative|to\s+date|to-date/.test(s)) return "t";
    return "y";
  }

  // "12.5 LPA" -> "1250000 per annum"; "Rs. 12 lakh" -> "1200000"; "1.2 cr" -> "12000000"
  function expand(line) {
    if (!/lpa|lakh|lac|cr/i.test(line)) return line;
    return line.replace(/(\d{1,15}(?:\.\d{1,10})?)\s{0,8}(lpa|lakhs?|lacs?|lac|crores?|cr)\b\.?/gi, function (m, n, u) {
      var x = parseFloat(n), k = /^cr/i.test(u) ? 1e7 : 1e5;
      return Math.round(x * k) + (/^lpa$/i.test(u) ? " per annum" : "");
    });
  }

  function clean(line) {
    return expand(String(line == null ? "" : line).replace(/[   ]/g, " ").replace(/[|\t]+/g, "  ").replace(CUR, ""));
  }

  // One line to segments: [{label, amts}]. "Basic 50,000 PF 6,000" is two segments; "Basic 50,000 6,00,000" is one with two amounts.
  function segments(line) {
    var toks = line.split(/\s+/).filter(Boolean), segs = [], words = [], amts = [];
    var flush = function () { if (words.length || amts.length) segs.push({ label: words.join(" "), amts: amts }); words = []; amts = []; };
    toks.forEach(function (raw, i) {
      var t = raw.replace(/[;,:]+$/, "").replace(/\.$/, "");
      var a = /^[\d(\-−].*|^nil$|^-$|^–$|^—$/i.test(t) ? D.amount(t) : null;
      if (a != null) {
        var plain = /^\d{1,3}$/.test(t) && t !== "0";
        var prev = i ? toks[i - 1].replace(/[^\w./]/g, "") : "";
        if (/^(?:19|20)\d\d$/.test(t) && (MONTHS.test(prev) || !words.length)) a = null;
        else if (plain && (!words.length && !segs.length || NOTAMT_BEFORE.test(prev) || /^\d+[a-z]+$/i.test(prev))) a = null;
        else if (/^-$|^–$|^—$/.test(t) && !words.length) a = null;
      }
      if (a == null) { if (amts.length) flush(); words.push(raw.replace(/[;,]+$/, "")); }
      else amts.push(a);
    });
    flush();
    // an amount-only piece belongs to the segment before it ("Basic 50,000 | 6,00,000")
    var out = [];
    segs.forEach(function (s) {
      if (!s.label && out.length) out[out.length - 1].amts = out[out.length - 1].amts.concat(s.amts);
      else out.push(s);
    });
    return out;
  }

  // The label to a key. section is "earn", "ded", "er" or null.
  function classify(label, section) {
    var l = " " + label.toLowerCase().replace(/\b([a-z])\.(?=[a-z]\b)/g, "$1").replace(/\b([a-z])\.(?=\s|$)/g, "$1").replace(/[^a-z0-9%+ ]/g, " ").replace(/\s+/g, " ").trim() + " ";
    var has = function (re) { return re.test(l); };
    if (has(/ total (deductions?|recoveries) /) || has(/ deductions? total /)) return "skip";
    if (has(/ (arrears?|ytd|loan|advance|lwf|esi|esic|state insurance|welfare|encash\w*|notice|lop|loss of pay|overtime|reimbursement of) /)) return "skip";
    if (has(/ (joining|sign on|signing|retention|relocation) /)) return "joining";
    if (has(/ (net (pay|salary|payable|amount|take home|earnings?)|take home|in hand( salary| pay)?) /) && !has(/tax/)) return "net";
    if (has(/ net /) && !has(/ (tax|taxable|income|exempt|salary income) /)) return "net";
    if (has(/ (ctc|cost to company|total compensation|annual compensation|total package|total annual (package|compensation)) /)) return "ctc";
    var er = has(/ (employer|employers|employer s|company|er) /) || section === "er";
    if (has(/ (gross|total earnings?|earnings total|total salary|total monthly salary|total fixed) /) && !has(/ deduction/) && !er) return "gross";
    if (has(/ (pf|p f|epf|e p f|provident) /)) {
      if (has(/ (wages?|number|no|account|a c|uan|ceiling|limit|basic) /) && !has(/ contribution /) && !has(/ pf basic /)) return "skip";
      if (has(/ (vpf|voluntary) /)) return "skip";
      return er && !has(/ (employee|employees|ee) /) ? "epfer" : "epfee";
    }
    if (has(/ (nps|national pension) /)) return er && !has(/ (employee|employees|ee) /) ? "npser" : "skip";
    if (has(/ (professional tax|prof tax|ptax|pt|professional tax ptax) /)) return "pt";
    if (has(/ (tds|income tax|it tax|itax|i tax|tax deducted|tax at source|tax deduction|income tax deduction) /) && !has(/ (taxable|exempt|exemption|slab|regime|rebate) /)) return "tds";
    if (has(/ gratuity /)) return "grat";
    if (has(/ (insurance|mediclaim|group health|gmc|gpa|health cover) /)) return section === "ded" ? "skip" : "ins";
    if (has(/ (lta|leave travel|l t a) /)) return "lta";
    if (has(/ (hra|h r a|house rent) /) && !has(/ (exempt|exemption|rent paid) /)) return "hra";
    if (has(/ (dearness|da|d a) /) && !has(/ (basic da|basic and da) /)) return "da";
    if (has(/ basic /) && !has(/ (exempt|limit|wages?|pf) /)) return "basic";
    if (has(/ (meal|food|sodexo|pluxee|canteen) /)) return "meal";
    if (has(/ (telephone|mobile|phone|internet|broadband|communication) /)) return "tel";
    if (has(/ (conveyance|transport|vehicle|fuel) /)) return "conv";
    if (has(/ medical /)) return "medical";
    if (has(/ (bonus|variable|incentive|commission|ex gratia|performance) /)) return "bonus";
    if (has(/ (special|flexi|flexible|flex|allowances?|supplementary|personal pay|fixed allowance|other earnings?|other pay) /)) return "special";
    return null;
  }

  var HEAD_SECTION = /^\s*(earnings?|income|salary components?|components?|deductions?|recoveries|employer'?s? contributions?|company contributions?|statutory|benefits?|perquisites?|reimbursements?|retirals?)\b/i;
  function sectionOf(line) {
    var l = line.toLowerCase();
    if (/earn/.test(l) && /deduct/.test(l)) return null;
    if (/employer|company|retiral|benefit|perquisite/.test(l)) return "er";
    if (/deduct|recover/.test(l)) return "ded";
    return "earn";
  }

  var near12 = function (a, b) { return a > 0 && Math.abs(b / a - 12) < 0.05; }; // b is a year of a

  SD.MAXCHARS = 200000;
  SD.parse = function (text) {
    var raw = String(text == null ? "" : text), tooBig = raw.length > SD.MAXCHARS;
    if (tooBig) raw = raw.slice(0, SD.MAXCHARS);
    var isSlip = SLIP.test(raw);
    var lines = raw.split(/\r?\n/).slice(0, 5000).map(function (l) { return l.length > 1000 ? l.slice(0, 1000) : l; }), cols = [], section = null;
    var found = {}, skipped = [], notes = [], tally = { m: 0, y: 0 };

    lines.forEach(function (orig) {
      var L = clean(orig).trim();
      if (!L) return;
      var segs = segments(L);
      var any = segs.some(function (s) { return s.amts.length; });
      if (!any) {
        var m = L.match(HEAD_COLS);
        if (m && L.length < 130) cols = m.map(colType);
        if (HEAD_SECTION.test(L) && L.length < 80) section = sectionOf(L);
        return;
      }
      var lineM = UNIT_M.test(L), lineY = UNIT_Y.test(L), lineUnit = lineM && !lineY ? "m" : lineY && !lineM ? "y" : null;
      var withAmts = segs.filter(function (s) { return s.amts.length; });
      segs.forEach(function (s, si) {
        if (!s.amts.length || !s.label) return;
        var key = classify(s.label, section);
        if (key === "skip" || key == null) {
          if (key == null && /[a-z]{3}/i.test(s.label) && !/\b(date|id|no|number|days?|account|a\/c|pan|uan|ifsc|pin|phone|mobile|bank|name|year|month|period|designation|department|location|grade|esi|page|ref|code|age|leave|balance|taken|lop)\b/i.test(s.label) && s.amts[0] >= 100 && skipped.length < 8) skipped.push(s.label.replace(/\s+/g, " ").trim() + " " + s.amts[0]);
          return;
        }
        if (key === "joining") { notes.push("A joining or retention bonus on the document is left out: it is paid once, not every month."); return; }
        var k = s.amts.length, set = null, pi = withAmts.indexOf(s);
        if (cols.length === k && pi === 0) set = cols;
        else if (k >= 2 && withAmts.length > 1 && cols.length === k * withAmts.length) set = cols.slice(pi * k, pi * k + k);
        var amt, unit = lineUnit, pick = -1;
        if (set) {
          var im = set.indexOf("m"), iy = set.indexOf("y"), first = set.findIndex(function (c) { return c !== "t"; });
          pick = isSlip ? (im >= 0 ? im : iy >= 0 ? iy : first) : (iy >= 0 ? iy : im >= 0 ? im : first);
          if (pick < 0) return;
          amt = s.amts[pick]; if (!unit && set[pick] !== "t") unit = set[pick];
        } else if (k >= 2 && near12(s.amts[0], s.amts[1])) {
          amt = isSlip ? s.amts[0] : s.amts[1]; unit = unit || (isSlip ? "m" : "y");
        } else if (k >= 2 && near12(s.amts[1], s.amts[0])) {
          amt = isSlip ? s.amts[1] : s.amts[0]; unit = unit || (isSlip ? "m" : "y");
        } else amt = s.amts[0];
        if (key === "ctc" && !unit) unit = "y";
        if (amt == null || !isFinite(amt)) return;
        // A minus sign on pay, basic or net pay is not a payslip figure we can trust: leave it for the person to type.
        if (amt < 0 && /^(basic|gross|net|ctc)$/.test(key)) return;
        amt = Math.abs(amt);
        if (amt > 1e10) return;
        var f = found[key];
        if (!f) found[key] = { v: amt, unit: unit, conf: "ok", label: s.label.replace(/\s+/g, " ").trim(), n: 1 };
        else if (SUMMED[key] && f.unit === unit) { f.v += amt; f.n++; f.label += " + " + s.label.replace(/\s+/g, " ").trim(); }
        else if (f.v !== amt) f.conf = "check"; // the same label twice with different figures: keep the first, ask the person
      });
    });

    // The unit the figures are in: a month for a payslip, a year otherwise.
    Object.keys(found).forEach(function (k) { if (k !== "ctc" && found[k].unit) tally[found[k].unit]++; });
    var basis = tally.m > tally.y ? "month" : tally.y > tally.m ? "year" : (isSlip ? "month" : (/annual|lpa|per\s+annum|ctc|cost to company/i.test(raw) && !/per\s+month|monthly/i.test(raw) ? "year" : "month"));
    var fields = {};
    Object.keys(found).forEach(function (k) {
      var f = found[k], v = f.v;
      if (k === "ctc") v = f.unit === "m" ? v * 12 : v; // a CTC is always shown for a year
      else if (f.unit === "m" && basis === "year") v = v * 12;
      else if (f.unit === "y" && basis === "month") v = v / 12;
      fields[k] = { v: Math.round(v), conf: f.conf, unit: f.unit, label: f.label };
    });
    // a CTC with no unit-tagged partner is a year; in a monthly document show it as a month
    // checks against the document's own sums
    var sum = 0, nEarn = 0;
    EARN.forEach(function (k) { if (fields[k]) { sum += fields[k].v; nEarn++; } });
    if (fields.gross) {
      var d = fields.gross.v - sum;
      if (fields.bonus && Math.abs(fields.gross.v - (sum - fields.bonus.v)) <= Math.max(2, fields.gross.v * 0.0005)) d = 0; // variable pay sits outside the fixed gross
      if (nEarn >= 2 && Math.abs(d) > Math.max(2, fields.gross.v * 0.0005)) {
        fields.gross.conf = "check";
        if (d > 0) notes.push("The gross pay is " + Math.round(d).toLocaleString("en-IN") + " more than the parts we read add up to. Another earning may be missing: add it under special and other allowances.");
        else notes.push("The parts we read add up to " + Math.round(-d).toLocaleString("en-IN") + " more than the gross pay. A figure may be read twice or from the wrong column.");
      }
    }
    if (fields.net && fields.gross) {
      var exp = fields.gross.v - (fields.epfee ? fields.epfee.v : 0) - (fields.pt ? fields.pt.v : 0) - (fields.tds ? fields.tds.v : 0);
      if (Math.abs(exp - fields.net.v) > 2) {
        fields.net.conf = "check";
        notes.push("Gross less PF, professional tax and TDS is " + Math.round(exp).toLocaleString("en-IN") + ", not the net pay of " + Math.round(fields.net.v).toLocaleString("en-IN") + ". Other deductions on the slip would explain a gap.");
      }
    }
    // the same block pasted twice: figures would be added up twice
    var seenL = {}, dupL = 0, numL = 0;
    lines.forEach(function (l) {
      var k = l.replace(/\s+/g, " ").trim().toLowerCase();
      if (!/\d/.test(k) || k.length < 6) return;
      numL++; if (seenL[k]) dupL++; else seenL[k] = 1;
    });
    var duplicate = numL >= 6 && dupL >= 3 && dupL * 3 >= numL;
    
    return { fields: fields, basis: basis, isSlip: isSlip, duplicate: duplicate, truncated: tooBig, notes: notes, skipped: skipped, found: Object.keys(fields).length };
  };

  /* A made-up payslip for trying the page (no real person or employer). */
  SD.SAMPLE = "SAMPLE TECHNOLOGIES PRIVATE LIMITED\nPayslip for the month of November 2026\nPaid days 30\n\n" +
    "Earnings   Current Month   YTD   Deductions   Amount\n" +
    "Basic Salary   50,000.00   4,00,000.00   Provident Fund   3,000.00\n" +
    "House Rent Allowance   20,000.00   1,60,000.00   Professional Tax   200.00\n" +
    "Special Allowance   25,000.00   2,00,000.00   Income Tax (TDS)   6,500.00\n" +
    "Leave Travel Allowance   5,000.00   40,000.00\n" +
    "Gross Earnings   1,00,000.00   8,00,000.00   Total Deductions   9,700.00\n" +
    "Net Pay   90,300.00\n" +
    "Employer Contribution\nProvident Fund (Employer)   3,000.00\n";
})();

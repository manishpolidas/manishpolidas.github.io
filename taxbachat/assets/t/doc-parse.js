/* TaxBachat documents: the text readers shared by the Form 16 / Form 130 reader, the TDS reconciliation, the AIS
   matcher and the pro report import. Pure functions on text: no DOM, no network. They are on TB.doc so tests can call them.

   TB.doc.amount("1,23,456.00")        -> 123456 (or null)
   TB.doc.linesFromItems(items)        pdf.js text items -> text lines
   TB.doc.parseForm16(text)            Form 16 / Form 130 text -> { kind, fields: {key: {v, conf, note}}, tan, fy, ... }
   TB.doc.parseRows(text)              pasted deductor rows -> [{name, tan, sec, paid, tds}]
   TB.doc.reconcile(plan, as26, ais)   three lists of rows -> matched deductors, issues and totals
   TB.doc.SAMPLE                       a made-up Form 16 (no real person or employer) for trying the reader */
(function () {
  var TB = (window.TB = window.TB || {});
  var D = (TB.doc = TB.doc || {});

  /* ---------- amounts ---------- */
  var CUR = /(?:₹|\brs\.?|\binr)\s*(?=[\d(\-−])/gi;
  var BIG = /^[-−]?\d{1,3}(?:,\d{2,3})+(?:\.\d{1,2})?$|^[-−]?\d+\.\d{1,2}$|^[-−]?\d{4,}$/;
  var SMALL = /^[-−]?\d{1,3}$/;
  var STOP = /^(?:section|sections|sec|sec\.|u\/s|under|and|or|to|of|form|no|no\.|rule|chapter|item|para|line|schedule|clause|from|the|tax|year|quarter|q|pan|tan|row|serial|sr|sl|s\.no)$/i;

  // One token to a number: "1,23,456.00", "(10,000)", "-500", "₹75,000/-", "Nil". Null if it isn't an amount.
  D.amount = function (tok) {
    var t = String(tok == null ? "" : tok).replace(CUR, "").replace(/ /g, " ").trim().replace(/\/-$/, "");
    if (/^(?:nil|-|–|—)$/i.test(t)) return 0;
    var neg = false;
    var m = /^\((.+)\)$/.exec(t);
    if (m) { neg = true; t = m[1]; if (!/,|\.\d/.test(t) && t.replace(/\D/g, "").length < 4) return null; }
    if (!(BIG.test(t) || SMALL.test(t))) return null;
    if (/^[-−]/.test(t)) { neg = true; t = t.replace(/^[-−]/, ""); }
    var n = parseFloat(t.replace(/,/g, ""));
    return isNaN(n) ? null : neg ? -n : n;
  };

  // A line to its label and the amounts at its end: "(a) Section 80C   1,50,000.00  1,50,000.00" -> label + [150000, 150000].
  D.splitLine = function (line) {
    var s = String(line == null ? "" : line).replace(/ /g, " ").replace(CUR, "").replace(/\s+$/, "");
    var toks = s.split(/\s+/).filter(Boolean), amts = [], i = toks.length - 1;
    for (; i >= 0; i--) {
      var t = toks[i], a = D.amount(t);
      if (a == null) break;
      var small = SMALL.test(t.replace(/^\(|\)$/g, "")) && !/[,.]/.test(t) && t.replace(/\D/g, "").length < 4;
      if (small && t !== "0" && !/^(?:nil)$/i.test(t)) {
        // A small whole number is an amount only after real label words, not after "section" or at the line's start
        if (i === 0 || STOP.test(toks[i - 1].replace(/[^\w./]/g, "")) || /[,(]$/.test(toks[i - 1]) || /^\(?[a-z0-9]{1,3}[.)]$/i.test(toks[i - 1]) && i === 1) break;
      }
      if (t === "0" && i === 0) break;
      amts.unshift(a);
    }
    return { label: toks.slice(0, i + 1).join(" "), amts: amts };
  };

  /* ---------- pdf.js items to lines ---------- */
  // items: [{str, transform:[a,b,c,d,x,y], width, height}] from one page. Lines top to bottom, pieces left to right.
  D.linesFromItems = function (items) {
    var rows = [];
    items.forEach(function (it) {
      var s = it.str;
      if (s == null || s === "" || !it.transform) return;
      var x = it.transform[4], y = it.transform[5], h = Math.abs(it.height || it.transform[3] || 10) || 10;
      var row = null;
      for (var i = 0; i < rows.length; i++) if (Math.abs(rows[i].y - y) <= Math.max(2, h * 0.45)) { row = rows[i]; break; }
      if (!row) { row = { y: y, parts: [] }; rows.push(row); }
      row.parts.push({ x: x, w: it.width || 0, s: s, h: h });
    });
    rows.sort(function (a, b) { return b.y - a.y; });
    return rows.map(function (r) {
      r.parts.sort(function (a, b) { return a.x - b.x; });
      var out = "", end = null;
      r.parts.forEach(function (p) {
        if (end !== null) {
          var gap = p.x - end, sp = p.h * 0.25;
          out += gap > p.h * 1.5 ? "\t" : gap > sp && !/\s$/.test(out) && !/^\s/.test(p.s) ? " " : "";
        }
        out += p.s;
        end = p.x + p.w;
      });
      return out.replace(/[ \t]+$/, "");
    }).filter(function (l) { return l.trim() !== ""; });
  };

  // Text copied from a PDF sometimes puts each table cell on its own line: join amount-only lines to the label above.
  function mergeOrphans(lines) {
    var out = [];
    for (var i = 0; i < lines.length; i++) {
      var l = lines[i], sp = D.splitLine(l);
      if (sp.label === "" && sp.amts.length && out.length) {
        var prev = out[out.length - 1], ps = D.splitLine(prev);
        if (ps.label && (!ps.amts.length || ps.amts.length < 3 && out.orphan === out.length)) {
          out[out.length - 1] = prev + "\t" + l;
          out.orphan = out.length;
          continue;
        }
      }
      out.push(l);
    }
    return out;
  }

  function norm(label) {
    return String(label).toLowerCase().replace(/[ \t]+/g, " ").replace(/\(\s+/g, "(").replace(/\s+\)/g, ")")
      .replace(/u\/s\.?/g, "section").replace(/[‘’“”"]/g, "").replace(/\s+/g, " ").trim();
  }

  /* ---------- Form 16 / Form 130 ---------- */
  // key, label tests (all must match), label tests that rule it out. Old and new section numbers both work.
  var SPEC = [
    ["s171", [/17 ?\(1\)/, /salary/], [/perquisite|profits in lieu|total|exempt/]],
    ["perq", [/perquisite/, /17 ?\(2\)/], []],
    ["prof", [/profits in lieu/, /17 ?\(3\)/], []],
    ["hra", [/house rent allowance/], [/total/]],
    ["lta", [/leave travel (?:concession|allowance|assistance)|travel concession/], [/total/]],
    ["exempt", [/total amount of exemption|exemption claimed under section 10/], []],
    ["sal3", [/total amount of salary received from current employer/], []],
    ["std", [/standard deduction/], []],
    ["ptax", [/tax on employment|professional tax/], [/total/]],
    ["ded16", [/total amount of deductions under section 16|total deductions under section 16/], []],
    ["incSal", [/income chargeable under the head salaries/], []],
    ["hp", [/house property/], [/total|other sources/]],
    ["other", [/under the head other sources|other sources offered/], []],
    ["gti", [/gross total income/], []],
    ["c80c", [/section 80c(?![a-z])|section 123(?!\d)/], []],
    ["c80ccc", [/section 80ccc/], []],
    ["c80ccd1", [/section 80ccd ?\(1\)/], []],
    ["c80cce", [/80cce/], []],
    ["nps1b", [/80ccd ?\(1b\)/], []],
    ["nps2", [/80ccd ?\(2\)/], []],
    ["d80", [/section 80d(?![a-z])|section 126(?!\d)/], []],
    ["viaOther", [/section 80(?:e|ee|eea|eeb|g|gg|gga|ggc|tta|ttb|u|dd|ddb|jjaa|qqb|rrb|ccg|cch)(?![a-z])/], []],
    ["via", [/aggregate of deductible amount|total deductions? under chapter vi-?a|deductions? under chapter vi-?a.*total/], []],
    ["taxable", [/total taxable income|\btotal income\b/], [/chargeable|tax on/]],
    ["taxon", [/tax on total income/], []],
    ["rebate", [/rebate under section (?:87a|156)/], []],
    ["surch", [/surcharge/], [/rebate/]],
    ["cess", [/health and education cess/], []],
    ["taxpay", [/^(?:[\d.a-z()]{0,5} )?tax payable/], [/net/]],
    ["relief", [/relief under section (?:89|157)/], []],
    ["net", [/net tax payable/], []]
  ];
  function matches(spec, label) {
    for (var i = 0; i < spec[1].length; i++) if (!spec[1][i].test(label)) return false;
    for (var j = 0; j < spec[2].length; j++) if (spec[2][j].test(label)) return false;
    return true;
  }

  var MON = { jan: 1, feb: 2, mar: 3, apr: 4, may: 5, jun: 6, jul: 7, aug: 8, sep: 9, oct: 10, nov: 11, dec: 12 };
  var DATE = /\b\d{1,2}[-\/. ](?:\d{1,2}|[A-Za-z]{3,9})[-\/. ,]+\d{4}\b/g;
  // "2026-27" or "2026-2027" to the start year and a label
  function yearAfter(text, re) {
    var m = re.exec(text);
    return m ? +m[1] : null;
  }
  var yl = function (y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); };

  D.parseForm16 = function (text) {
    var raw = String(text == null ? "" : text);
    var lines = mergeOrphans(raw.split(/\r?\n/).map(function (l) { return l.replace(/\s+$/, ""); }).filter(function (l) { return l.trim() !== ""; }));
    var flat = raw.replace(/\s+/g, " ");
    var res = { kind: "unknown", fields: {}, tan: "", fy: "", yearLabel: "", period: "", from: "", to: "", regime: "", notes: [], found: 0 };
    if (/form\s*(?:no\.?)?\s*130\b/i.test(flat)) res.kind = "130";
    else if (/form\s*(?:no\.?)?\s*16\b/i.test(flat)) res.kind = "16";

    // TAN: on a line that says TAN, else the first TAN-shaped word
    var tanRe = /\b[A-Z]{4}\d{5}[A-Z]\b/;
    for (var i = 0; i < lines.length && !res.tan; i++) {
      if (/\bTAN\b/i.test(lines[i])) { var m = tanRe.exec(lines[i].toUpperCase()); if (m) res.tan = m[0]; }
    }
    if (!res.tan) { var m2 = tanRe.exec(raw.toUpperCase()); if (m2) res.tan = m2[0]; }

    // Year: "Tax year 2026-27" (Form 130) or "Assessment year 2026-27" (Form 16, income of the year before)
    var ty = yearAfter(flat, /\btax year\b[^0-9]{0,40}(20\d\d)\s*[-–\/]\s*\d{2,4}/i);
    var ay = yearAfter(flat, /assessment year[^0-9]{0,40}(20\d\d)\s*[-–\/]\s*\d{2,4}/i);
    if (ty != null && (res.kind === "130" || ay == null)) { res.fy = yl(ty); res.yearLabel = "Tax year " + yl(ty); }
    else if (ay != null) { res.fy = yl(ay - 1); res.yearLabel = "Assessment year " + yl(ay); }

    // Period with the employer: the first two dates after the label
    var pm = /period (?:with|of employment with|of employment)[^]{0,240}/i.exec(raw);
    if (pm) {
      var ds = pm[0].match(DATE);
      if (ds && ds.length >= 2) { res.from = ds[0]; res.to = ds[1]; res.period = ds[0] + " to " + ds[1]; }
    }

    // ---- BEGIN round-101 form-16-reader: a Form 130 with no year on it. The period with the employer gives the year; failing
    // that, 2026-27, the first year of the form. fyFrom says how the year was found ("" = it is printed on the form, or unknown).
    res.fyFrom = "";
    if (res.kind === "130" && !res.fy) {
      var dm = /[-\/. ](\d{1,2}|[A-Za-z]{3,9})[-\/. ,]+(\d{4})$/.exec(res.from), mo = dm ? +dm[1] || MON[dm[1].slice(0, 3).toLowerCase()] : 0;
      res.fyFrom = mo >= 1 && mo <= 12 ? "period" : "form";
      res.fy = res.fyFrom === "period" ? yl(+dm[2] - (mo < 4 ? 1 : 0)) : "2026-27";
      res.yearLabel = "Tax year " + res.fy;
    }
    // ---- END round-101 form-16-reader

    // Regime the employer used
    var rm = /opting out of taxation[^?]{0,60}\??\s*[:\-]?\s*(yes|no)\b/i.exec(flat);
    if (rm) res.regime = rm[1].toLowerCase() === "yes" ? "old" : "new";

    // Figures: for each line, the first spec its label fits. A label wrapped over two lines is read as one.
    var cand = {}, dup = {};
    lines.forEach(function (line, idx) {
      var sp = D.splitLine(line);
      if (!sp.amts.length) return;
      var labels = [norm(sp.label)];
      if (idx > 0) { var ps = D.splitLine(lines[idx - 1]); if (!ps.amts.length) labels.push(norm(ps.label + " " + sp.label)); }
      for (var k = 0; k < SPEC.length; k++) {
        var hit = false;
        for (var j = 0; j < labels.length && !hit; j++) hit = matches(SPEC[k], labels[j]);
        if (!hit) continue;
        var key = SPEC[k][0], val = sp.amts[sp.amts.length - 1];
        if (key === "viaOther") { cand[key] = (cand[key] || 0) + val; continue; }
        if (key in cand) { if (Math.abs(cand[key] - val) > 0.5) dup[key] = true; }
        else cand[key] = val;
        break;
      }
    });

    // Tax deducted: the Total row of the quarter table (paid or credited, deducted, deposited)
    var start = -1;
    for (var a = 0; a < lines.length; a++) { if (/amount of tax deducted|tax deducted at source|receipt numbers?/i.test(lines[a]) && D.splitLine(lines[a]).amts.length < 2) { start = a; break; } }
    for (var b = Math.max(start, 0); b < Math.min(lines.length, (start < 0 ? 0 : start) + 24); b++) {
      var tp = D.splitLine(lines[b]);
      if (start >= 0 && /^\W*total\b/i.test(tp.label) && tp.amts.length >= 2) {
        res.tds = tp.amts.length >= 3 ? tp.amts[1] : tp.amts[tp.amts.length - 1];
        res.deposited = tp.amts.length >= 3 ? tp.amts[2] : null;
        break;
      }
    }

    // The fields
    var F = res.fields, put = function (k, v, conf, note) { F[k] = { v: v, conf: conf || "ok" }; if (note) F[k].note = note; };
    Object.keys(cand).forEach(function (k) { if (k !== "c80c" && k !== "c80ccc" && k !== "c80ccd1" && k !== "c80cce" && k !== "viaOther") put(k, cand[k], dup[k] ? "check" : "ok", dup[k] ? "The form shows this twice with different figures." : ""); });
    // 80C and its companions share one limit; the form's own total (80CCE) is the best figure
    if ("c80cce" in cand) put("c80", cand.c80cce, "ok");
    else if ("c80c" in cand || "c80ccc" in cand || "c80ccd1" in cand) put("c80", (cand.c80c || 0) + (cand.c80ccc || 0) + (cand.c80ccd1 || 0), "ok");
    if ("viaOther" in cand) put("dother", cand.viaOther, "ok");
    if ("via" in cand && !("dother" in F)) {
      var known = (F.c80 ? F.c80.v : 0) + (F.nps1b ? F.nps1b.v : 0) + (F.nps2 ? F.nps2.v : 0) + (F.d80 ? F.d80.v : 0);
      if (cand.via - known > 0.5) put("dother", cand.via - known, "check", "Worked out as the total less the rows read above.");
    }
    if (F.s171 || F.perq || F.prof) {
      var g = (F.s171 ? F.s171.v : 0) + (F.perq ? F.perq.v : 0) + (F.prof ? F.prof.v : 0);
      put("gross", g, "ok");
    }
    if ("gross" in F && "sal3" in F && !("exempt" in F)) {
      var ex = F.gross.v - F.sal3.v;
      if (ex >= 0) put("exempt", ex, "check", "Worked out as gross salary less line 3 of the form.");
    }
    if ("tds" in res) put("tds", res.tds, res.deposited != null && Math.abs(res.deposited - res.tds) > 1 ? "check" : "ok",
      res.deposited != null && Math.abs(res.deposited - res.tds) > 1 ? "The form shows less tax deposited than deducted." : "");

    // Cross-checks: the form's own arithmetic. A line that doesn't add up is marked to check.
    var v = function (k) { return F[k] ? F[k].v : 0; }, flag = function (ks, note) {
      ks.forEach(function (k) { if (F[k] && F[k].conf === "ok") { F[k].conf = "check"; F[k].note = note; } });
      res.notes.push(note);
    };
    if (F.gross && F.sal3 && Math.abs(v("gross") - v("exempt") - v("sal3")) > 1)
      flag(["s171", "perq", "prof", "gross", "exempt"], "Gross salary less exempt allowances doesn’t equal line 3 of the form. Check those figures.");
    if (F.incSal && F.sal3 && (F.std || F.ptax) && Math.abs(v("sal3") - (F.ded16 ? v("ded16") : v("std") + v("ptax")) - v("incSal")) > 1)
      flag(["std", "ptax", "incSal"], "Salary less the section 16 deductions doesn’t equal ‘Income chargeable under the head Salaries’. Check them.");
    else if (F.ded16 && (F.std || F.ptax) && Math.abs(v("std") + v("ptax") - v("ded16")) > 1)
      flag(["std", "ptax"], "The standard deduction and professional tax don’t add up to the form’s total deductions under section 16 (an entertainment allowance would explain it). Check them.");
    if (F.taxable) {
      var base = F.incSal ? v("incSal") : F.gross ? v("gross") - v("exempt") - (F.ded16 ? v("ded16") : v("std") + v("ptax")) : null;
      var via = F.via ? v("via") : cand.via != null ? cand.via : v("c80") + v("nps1b") + v("nps2") + v("d80") + v("dother");
      if (base != null) {
        var calc = base + v("hp") + v("other") - via;
        if (Math.abs(calc - v("taxable")) > 10) flag(["taxable", "hp", "other"], "Salary income plus other income less deductions comes to " + Math.round(calc).toLocaleString("en-IN") + ", not the taxable income on the form. Check these figures.");
      }
    }
    if (cand.via != null) {
      var sum = v("c80") + v("nps1b") + v("nps2") + v("d80") + v("dother");
      if (Math.abs(sum - cand.via) > 1) flag(["c80", "nps1b", "nps2", "d80", "dother"], "The deductions read add up to " + Math.round(sum).toLocaleString("en-IN") + ", but the form’s total is " + Math.round(cand.via).toLocaleString("en-IN") + ". A row may be missing.");
    }
    res.found = Object.keys(F).length;
    return res;
  };

  /* ---------- rows of deductors ---------- */
  var TANRE = /^[A-Z]{4}\d{5}[A-Z]$/;
  var SECRE = /^(?:19[2-6][A-Z]{0,3}|206C[A-Z0-9()]*|206AA|39[2-5](?:\(\w+\))?|(?:TDS|TCS|SFT|OTH)[-_]?\d{1,3}[A-Z()0-9]*)$/i;
  var DATERE = /\b\d{1,2}[-\/](?:[A-Za-z]{3}|\d{1,2})[-\/]\d{2,4}\b/g;

  D.parseRows = function (text) {
    var out = [];
    String(text == null ? "" : text).split(/\r?\n/).forEach(function (line, n) {
      var s = line.replace(/ /g, " ").replace(DATERE, " ").replace(CUR, "").trim();
      if (!s || !/\d/.test(s)) return;
      s = s.replace(/[|;\t]+/g, "  ").replace(/,(?=\s|$)/g, " ").replace(/^\s*\d{1,3}[.)]?\s+(?=[A-Za-z])/, "");
      var toks = s.split(/\s+/).filter(Boolean), tan = "", sec = "", nums = [], words = [];
      toks.forEach(function (t, i) {
        var clean = t.replace(/^[("']+|[)"',:]+$/g, "");
        if (!tan && TANRE.test(clean.toUpperCase())) { tan = clean.toUpperCase(); return; }
        var a = D.amount(clean);
        if (a != null && !(SECRE.test(clean) && !sec && /[A-Za-z(]/.test(clean))) {
          if (!sec && SECRE.test(clean) && !/[,.]/.test(clean) && i < toks.length - 1 && !nums.length) { sec = clean.toUpperCase(); return; }
          nums.push(a); return;
        }
        if (SECRE.test(clean) && !sec) { sec = clean.toUpperCase().replace(/[_]/g, "-"); return; }
        if (/^[-–—]+$/.test(clean)) return;
        words.push(t);
      });
      if (!nums.length) return;
      var name = words.join(" ").replace(/[\s,;:|-]+$/, "").replace(/^[\s,;:|-]+/, "");
      out.push({ name: name, tan: tan, sec: sec, paid: nums[0], tds: nums.length > 1 ? nums[1] : 0, single: nums.length === 1, line: n + 1, raw: line.trim() });
    });
    return out;
  };

  /* ---------- what a row is, and what to do about it ---------- */
  var CATS = [
    // [test on section, test on text, key, label]
    [/^(?:192|392)/, /salary|pension/, "salary", "Salary"],
    [/^(?:194A)$/, /interest/, "interest", "Interest"],
    [/^193/, /securit/, "interest", "Interest on securities"],
    [/^194$/, /dividend/, "dividend", "Dividend"],
    [/^194I(?!A|B|C)|^194IB|^194IC/, /\brent/, "rent", "Rent"],
    [/^194IA/, /immovable|property/, "property", "Sale of property"],
    [/^194J|^194C|^194H|^194O|^194R|^194T/, /professional|technical|contract|commission|fees|freelanc|e-commerce/, "business", "Fees, commission or contract payment"],
    [/^194N/, /cash withdrawal/, "cash", "Cash withdrawal"],
    [/^194S/, /virtual|crypto/, "vda", "Crypto transfer"],
    [/^194DA|^194D$/, /insurance/, "insurance", "Insurance payout or commission"],
    [/^194B|^194BA|^194BB/, /lottery|game|winnings|horse/, "winnings", "Winnings"],
    [/^SFT/, /securit|mutual fund|shares|units|sale of/, "gains", "Sale of shares or units"],
    [/^SFT/, /interest/, "interest", "Interest"],
    [/^SFT/, /rent/, "rent", "Rent"],
    [/^TDS-?194A/, /./, "interest", "Interest"],
    [/^TDS-?194$/, /./, "dividend", "Dividend"],
    [/^TDS-?192/, /./, "salary", "Salary"],
    [/^TDS-?194I/, /./, "rent", "Rent"],
    [/^TDS-?194J|^TDS-?194C|^TDS-?194H/, /./, "business", "Fees, commission or contract payment"],
    [/^TDS-?194N/, /./, "cash", "Cash withdrawal"]
  ];
  D.category = function (row) {
    var sec = String(row.sec || "").toUpperCase(), txt = (String(row.name || "") + " " + String(row.raw || "")).toLowerCase();
    for (var i = 0; i < CATS.length; i++) if (CATS[i][0].test(sec) && (CATS[i][1].test(txt) || /^(?:19|39|TDS)/.test(sec))) return { key: CATS[i][2], label: CATS[i][3] };
    if (/dividend/.test(txt)) return { key: "dividend", label: "Dividend" };
    if (/interest/.test(txt)) return { key: "interest", label: "Interest" };
    if (/\brent/.test(txt)) return { key: "rent", label: "Rent" };
    if (/mutual fund|shares|securities|equity|demat|units/.test(txt)) return { key: "gains", label: "Sale of shares or units" };
    if (/salary|employer/.test(txt)) return { key: "salary", label: "Salary" };
    return { key: "other", label: "Other" };
  };
  // What to do when the AIS or 26AS shows income that the plan doesn't. Plain steps, by kind of income.
  var DECLARE = {
    salary: "Add it as salary. Your Form 16 or Form 130 from this employer should match; if it doesn’t, ask the employer.",
    interest: "Add it under income from other sources (interest). Interest on a savings account may get the ₹10,000 deduction (₹50,000 for seniors on all deposits).",
    dividend: "Add it under income from other sources (dividends). It is taxed at your slab rate; TDS, if any, is credited.",
    rent: "Add it as income from house property: rent less municipal tax, then 30% off, then home-loan interest.",
    property: "A sale of property is a capital gain. Work out the gain from the sale and purchase deeds and report it, not the sale price.",
    business: "Add it as business or professional income, or as income from other sources if it isn’t from your work, after your expenses.",
    cash: "TDS on a cash withdrawal is credit against your tax. Cash withdrawn isn’t income by itself; claim the TDS.",
    vda: "Crypto is taxed at 30% with no deductions except the cost. Report it in the virtual digital assets schedule.",
    insurance: "Check whether the payout is taxable (maturity of a policy above the premium limits, or commission). Report what is.",
    winnings: "Winnings are taxed at 30% without deductions. Report them.",
    gains: "AIS shows the sale value, not your gain. Report the gain from your broker’s capital gains statement, not the amount sold.",
    other: "Find out what it is. If it is yours and taxable, declare it. If it isn’t yours or is wrong, give feedback in the AIS."
  };
  D.declareText = function (key) { return DECLARE[key] || DECLARE.other; };

  /* ---------- reconcile ---------- */
  var DROP = /\b(?:private|pvt|limited|ltd|llp|the|and|co|company|corporation|corp|india|of|a|&)\b/g;
  var nameKey = function (n) { return String(n || "").toLowerCase().replace(/[^a-z0-9& ]+/g, " ").replace(DROP, " ").replace(/\s+/g, " ").trim(); };
  var sameName = function (a, b) {
    if (!a || !b) return false;
    if (a === b) return true;
    var A = a.split(" "), B = b.split(" "), sub = function (x, y) { return x.every(function (t) { return y.indexOf(t) >= 0; }); };
    return (A.length <= B.length ? sub(A, B) : sub(B, A)) && Math.min(A.length, B.length) >= 1 && Math.min(a.length, b.length) >= 4;
  };

  D.reconcile = function (plan, as26, ais, opt) {
    var tol = opt && opt.tol != null ? opt.tol : 1;
    var srcs = { plan: plan || [], as26: as26 || [], ais: ais || [] };
    var ents = [];
    function find(row) {
      var k = nameKey(row.name), i;
      if (row.tan) for (i = 0; i < ents.length; i++) if (ents[i].tan === row.tan) return ents[i];
      if (k) for (i = 0; i < ents.length; i++) if (sameName(ents[i].key, k) && (!row.tan || !ents[i].tan)) return ents[i];
      return null;
    }
    var passes = [function (r) { return !!r.tan; }, function (r) { return !r.tan; }];
    passes.forEach(function (ok) {
      ["plan", "as26", "ais"].forEach(function (src) {
        srcs[src].forEach(function (r) {
          if (!ok(r)) return;
          var e = find(r);
          if (!e) { e = { tan: r.tan || "", key: nameKey(r.name), name: r.name, plan: null, as26: null, ais: null, rows: [] }; ents.push(e); }
          if (r.tan && !e.tan) e.tan = r.tan;
          if (r.name && (!e.name || r.name.length > e.name.length)) { e.name = r.name; e.key = nameKey(r.name) || e.key; }
          var s = e[src] || (e[src] = { paid: 0, tds: 0, secs: [], n: 0, single: false });
          s.paid += r.paid || 0; s.tds += r.tds || 0; s.n++;
          if (r.sec && s.secs.indexOf(r.sec) < 0) s.secs.push(r.sec);
          if (r.single) s.single = true;
          e.rows.push(r);
        });
      });
    });
    var money = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
    var totals = { planPaid: 0, planTds: 0, as26Paid: 0, as26Tds: 0, aisPaid: 0, aisTds: 0, claimable: 0, extraCredit: 0, missingCredit: 0, undeclared: 0 };
    var out = ents.map(function (e) {
      var P = e.plan, T = e.as26, A = e.ais, issues = [];
      var cat = D.category({ sec: (A && A.secs[0]) || (T && T.secs[0]) || (P && P.secs[0]) || "", name: e.name, raw: e.rows.map(function (r) { return r.raw; }).join(" ") });
      var pp = P ? P.paid : 0, pt = P ? P.tds : 0, tt = T ? T.tds : 0, ap = A ? A.paid : 0, at = A ? A.tds : 0;
      if (P) { totals.planPaid += P.paid; totals.planTds += P.tds; }
      if (T) { totals.as26Paid += T.paid; totals.as26Tds += T.tds; }
      if (A) { totals.aisPaid += A.paid; totals.aisTds += A.tds; }
      // TDS credit: 26AS is the record. Claim the lower of the plan and 26AS; more in 26AS is credit you can add.
      if (T && tt > tol && (!P || pt < tt - tol)) {
        var more = tt - pt;
        issues.push({ code: P ? "claim-more" : "claim", amount: more,
          text: money(more) + " of TDS is in Form 26AS" + (P && pt > tol ? " beyond the " + money(pt) + " in your list" : " but not in your list") + ". Claim it, and declare the income it was cut from" + (P ? "" : ": this deductor isn’t in your plan") + "." });
        totals.extraCredit += more;
      }
      if (P && pt > tol && pt > tt + tol) {
        var miss = pt - tt;
        issues.push({ code: "tds-missing", amount: miss,
          text: T ? "Your list has " + money(pt) + " of TDS but Form 26AS shows " + money(tt) + ". Claim only what 26AS shows (" + money(tt) + "). Ask the deductor to correct their TDS return for the other " + money(miss) + "." :
            "TDS of " + money(pt) + " is in your list but not in Form 26AS. You can’t claim it until it shows there. Ask the deductor to file or correct their TDS return (often the PAN was wrong), and check Form 26AS again in a few weeks." });
        totals.missingCredit += miss;
      }
      totals.claimable += Math.min(pt, T ? tt : 0);
      if (A && A.paid > 0) {
        var isGain = cat.key === "gains" || cat.key === "property", isSal = cat.key === "salary";
        if (!P) {
          if (isGain) issues.push({ code: "ais-gains", amount: ap, text: "AIS shows " + money(ap) + " from sales of shares, units or property, and your list has nothing. " + D.declareText("gains") });
          else { issues.push({ code: "undeclared", amount: ap, text: "AIS shows " + money(ap) + (cat.key !== "other" ? " of " + cat.label.toLowerCase() : "") + " that your list doesn’t have. " + D.declareText(cat.key) + " If it is wrong or not yours, give feedback on it in the AIS." }); totals.undeclared += ap; }
        } else if (isGain) {
          issues.push({ code: "ais-gains", amount: ap, text: "AIS shows " + money(ap) + " as the value sold. Check your capital gains statement: the gain you report is the sale value less the cost, not " + money(ap) + "." });
        } else if (isSal && pp < ap - tol) {
          issues.push({ code: "info", amount: ap - pp, text: "AIS shows " + money(ap) + " of salary and your list has " + money(pp) + ". Salary in AIS is before exempt allowances and the standard deduction, so a gap equal to those is normal. If it isn’t explained by them, ask the employer." });
        } else if (pp < ap - tol) {
          issues.push({ code: "undeclared", amount: ap - pp, text: "AIS shows " + money(ap) + " but your list has " + money(pp) + ": " + money(ap - pp) + " short. Declare the rest, or give feedback in the AIS if the figure is wrong. " + D.declareText(cat.key) });
          totals.undeclared += ap - pp;
        } else if (pp > ap + tol) {
          issues.push({ code: "info", amount: pp - ap, text: "Your list has " + money(pp) + ", more than the " + money(ap) + " in AIS. That is fine if yours is right (AIS can lag), but keep the proof." });
        }
      }
      if (P && !A && pp > 0 && !T && cat.key !== "salary") issues.push({ code: "info", amount: pp, text: "In your list but not in AIS or Form 26AS. Declare it if it’s real income, and keep your proof." });
      if (A && T && Math.abs(at - tt) > tol && (at > 0 || tt > 0)) issues.push({ code: "ais-26as", amount: Math.abs(at - tt), text: "AIS shows TDS of " + money(at) + " and Form 26AS shows " + money(tt) + ". Claim what 26AS shows, and wait for the two to agree or ask the deductor." });
      return { name: e.name || "", tan: e.tan, plan: P, as26: T, ais: A, category: cat, issues: issues, ok: !issues.length };
    });
    out.sort(function (a, b) { return (b.issues.length > 0) - (a.issues.length > 0) || (b.as26 ? b.as26.tds : 0) - (a.as26 ? a.as26.tds : 0); });
    return { rows: out, totals: totals, issues: out.reduce(function (n, r) { return n + r.issues.length; }, 0) };
  };

  /* ---------- a made-up Form 16, for trying the reader ---------- */
  // Not a real person or employer: the names, PANs and TAN are invented. Old-regime figures, tax year 2025-26.
  D.SAMPLE = [
    "FORM NO. 16",
    "PART A",
    "Certificate under section 203 of the Income-tax Act, 1961 for tax deducted at source on salary paid to an employee under section 192",
    "Name and address of the Employer\tSAMPLE TECHNOLOGIES PRIVATE LIMITED, 1 SAMPLE ROAD, BENGALURU 560001",
    "PAN of the Deductor\tAAACS0000A\tTAN of the Deductor\tBLRS12345A\tPAN of the Employee\tABCDE1234F",
    "Assessment Year\t2026-27",
    "Period with the Employer\tFrom 01-Apr-2025\tTo 31-Mar-2026",
    "Summary of amount paid/credited and tax deducted at source thereon in respect of the employee",
    "Quarter\tReceipt Numbers of original quarterly statements of TDS\tAmount paid/credited\tAmount of tax deducted\tAmount of tax deposited/remitted",
    "Q1\tQAAAAAAA\t450000.00\t51300.00\t51300.00",
    "Q2\tQBBBBBBB\t450000.00\t51290.00\t51290.00",
    "Q3\tQCCCCCCC\t450000.00\t51290.00\t51290.00",
    "Q4\tQDDDDDDD\t450000.00\t51290.00\t51290.00",
    "Total (Rs.)\t1800000.00\t205170.00\t205170.00",
    "PART B (Refer Note 1)",
    "Details of salary paid and any other income and tax deducted",
    "1. Gross Salary",
    "(a) Salary as per provisions contained in section 17(1)\t1800000.00",
    "(b) Value of perquisites under section 17(2) (as per Form No. 12BA, wherever applicable)\t0.00",
    "(c) Profits in lieu of salary under section 17(3) (as per Form No. 12BA, wherever applicable)\t0.00",
    "(d) Total\t1800000.00",
    "(e) Reported total amount of salary received from other employer(s)\t0.00",
    "2. Less: Allowances to the extent exempt under section 10",
    "(a) Travel concession or assistance under section 10(5)\t0.00",
    "(e) House rent allowance under section 10(13A)\t240000.00",
    "(h) Total amount of exemption claimed under section 10 [2(a)+2(b)+2(c)+2(d)+2(e)+2(g)]\t240000.00",
    "3. Total amount of salary received from current employer [1(d)-2(h)]\t1560000.00",
    "4. Less: Deductions under section 16",
    "(a) Standard deduction under section 16(ia)\t50000.00",
    "(b) Entertainment allowance under section 16(ii)\t0.00",
    "(c) Tax on employment under section 16(iii)\t2400.00",
    "5. Total amount of deductions under section 16 [4(a)+4(b)+4(c)]\t52400.00",
    "6. Income chargeable under the head \"Salaries\" [(3+1(e))-5]\t1507600.00",
    "7. Add: Any other income reported by the employee under as per section 192 (2B)",
    "(a) Income (or admissible loss) from house property reported by employee offered for TDS\t0.00",
    "(b) Income under the head Other Sources offered for TDS\t0.00",
    "8. Total amount of other income reported by the employee [7(a)+7(b)]\t0.00",
    "9. Gross total income (6+8)\t1507600.00",
    "10. Deductions under Chapter VI-A\tGross amount\tQualifying amount\tDeductible amount",
    "(a) Section 80C\t150000.00\t150000.00\t150000.00",
    "(b) Section 80CCC\t0.00\t0.00\t0.00",
    "(c) Section 80CCD (1)\t0.00\t0.00\t0.00",
    "Section 80CCE (aggregate of 80C, 80CCC and 80CCD(1), limited to Rs. 1,50,000)\t150000.00",
    "(d) Section 80CCD (1B)\t50000.00\t50000.00\t50000.00",
    "(e) Section 80CCD (2)\t0.00\t0.00\t0.00",
    "(f) Section 80D\t25000.00\t25000.00\t25000.00",
    "11. Aggregate of deductible amount under Chapter VI-A\t225000.00",
    "12. Total taxable income (9-11)\t1282600.00",
    "13. Tax on total income\t197280.00",
    "14. Rebate under section 87A, if applicable\t0.00",
    "15. Surcharge, wherever applicable\t0.00",
    "16. Health and education cess\t7891.00",
    "17. Tax payable (13+15+16-14)\t205170.00",
    "18. Less: Relief under section 89 (attach details)\t0.00",
    "19. Net tax payable (17-18)\t205170.00",
    "Whether opting out of taxation under section 115BAC(1A)?\tYes"
  ].join("\n");
})();

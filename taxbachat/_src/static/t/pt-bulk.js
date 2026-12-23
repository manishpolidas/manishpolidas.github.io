/* Bulk tax calculator: a table of salaries in, every row's tax in both regimes out.
   The sums use TB.tax.compute (slabs, rebate, surcharge, cess); this file only reads the table, works out the
   deductions each row is allowed, and adds up. Nothing leaves the page.
     TB.pt.parseTable(text)       -> { rows: [[cells]], delim }
     TB.pt.num(text)              -> { ok, v } for "12,50,000", "₹15 lakh", "75k", "1.2 cr", ""
     TB.pt.analyse(text, sort)    -> { records, errors, total, capped, fatal, ... }
     TB.pt.rowTax(record)         -> the figures for one employee */
(function () {
  var T = TB.T, PT = (TB.pt = TB.pt || {}), MAXROWS = 2000;

  var ORDER = ["name", "gross", "basic", "hra", "rent", "c80", "d80", "nps", "enps", "loan", "age", "metro"];
  var LABEL = { d80p: "Parents’ 80D", gross: "Gross salary", basic: "Basic", hra: "HRA received", rent: "Rent", c80: "80C", d80: "80D", nps: "NPS employee", enps: "Employer NPS", loan: "Home loan interest", age: "Age", metro: "Metro" };
  var SYN = {
    name: "name employeename empname employee fullname staffname nameorid",
    id: "id empid employeeid empcode employeecode staffid code",
    gross: "gross grosssalary annualgross grossannual annualgrosssalary grosspay salary annualsalary grosssalaryannual",
    basic: "basic basicsalary basicpay basicda basicannual basicpayannual",
    hra: "hra hrareceived houserentallowance hrareceivedannual",
    rent: "rent rentpaid annualrent rentpaidannual",
    c80: "80c c80 section80c 80cinvestments 80cdeduction 80cclaimed 80cdeclared",
    d80: "80d d80 section80d 80dpremium healthinsurance mediclaim",
    d80p: "parents80d d80p 80dparents parentshealthinsurance parentsmediclaim parentspremium",
    parsen: "parentsenior parent60 parent60plus seniorparent parentsenior60 parentage60",
    nps: "npsemployee employeenps nps npsself 80ccd1b npsown npsemployeecontribution",
    enps: "employernps npsemployer employernpscontribution 80ccd2",
    loan: "homeloaninterest homeloan loaninterest housingloaninterest interestonhomeloan 24b",
    age: "age",
    metro: "metro metrocity metroyesno metroyn ismetro"
  };
  var KEY = {};
  Object.keys(SYN).forEach(function (f) { SYN[f].split(" ").forEach(function (k) { KEY[k] = f; }); });
  var norm = function (s) { return String(s == null ? "" : s).toLowerCase().replace(/[^a-z0-9]/g, ""); };

  // ---- reading the table: quotes, commas inside quotes, tabs from Excel, CRLF, a BOM
  PT.parseTable = function (text, limit) {
    text = String(text || "").replace(/^﻿/, "");
    var lines = text.split(/\r\n|\n|\r/), firstLine = "";
    for (var k = 0; k < lines.length; k++) if (lines[k].trim()) { firstLine = lines[k]; break; }
    var d = firstLine.indexOf("\t") >= 0 ? "\t" : firstLine.indexOf(",") < 0 && firstLine.indexOf(";") >= 0 ? ";" : ",";
    var rows = [], row = [], cell = "", q = false, i, c, rest = "";
    for (i = 0; i < text.length; i++) {
      c = text.charAt(i);
      if (q) {
        if (c === '"') { if (text.charAt(i + 1) === '"') { cell += '"'; i++; } else q = false; } else cell += c;
      } else if (c === '"' && cell.trim() === "") { q = true; cell = ""; }
      else if (c === d) { row.push(cell); cell = ""; }
      else if (c === "\n" || c === "\r") {
        if (c === "\r" && text.charAt(i + 1) === "\n") i++;
        row.push(cell); rows.push(row); row = []; cell = "";
        if (limit && rows.length >= limit) { rest = text.slice(i + 1); break; }
      }
      else cell += c;
    }
    var open = q;
    if (cell !== "" || row.length) { row.push(cell); rows.push(row); }
    var more = 0;
    if (rest) rest.split(/\r\n|\n|\r/).forEach(function (l) { if (l.trim()) more++; });
    return { rows: rows, delim: d, unclosed: open, more: more };
  };

  // ---- numbers: "12,50,000", "₹15 lakh", "75k", "1.2 cr"; blank is zero
  PT.num = function (s) {
    var t = String(s == null ? "" : s).trim();
    if (t === "") return { ok: true, v: 0, blank: true };
    t = t.replace(/^(₹|rs\.?|inr)\s*/i, "").replace(/\s+/g, " ");
    var m = /^(-?)\s*(\d[\d,]*(?:\.\d+)?(?:e\d{1,2})?|\.\d+)\s*(k|l|lac|lacs|lakh|lakhs|cr|crore|crores)?$/i.exec(t);
    if (!m) return { ok: false, v: 0 };
    var x = parseFloat(m[2].replace(/,/g, "")), u = (m[3] || "").toLowerCase();
    if (u === "k") x *= 1e3; else if (u && u.charAt(0) === "l") x *= 1e5; else if (u && u.charAt(0) === "c") x *= 1e7;
    if (!isFinite(x)) return { ok: false, v: 0 };
    if (x > 1e10) return { ok: true, v: m[1] ? -1e10 : 1e10, capped: true };
    return { ok: true, v: m[1] ? -x : x };
  };
  var yes = function (s) {
    var t = norm(s);
    if (!t) return null;
    if (/^(yes|y|true|1|metro|m|ismetro)$/.test(t)) return true;
    if (/^(no|n|false|0|nonmetro|other|non)$/.test(t)) return false;
    return undefined;
  };

  // ---- one employee's tax in both regimes
  PT.rowTax = function (r) {
    var L = TB.tax.L, senior = r.age >= 60, notes = [];
    // Employee NPS: TB.tax.npsOwn, the rule every page shares. Over ₹50,000 it counts under 80CCD(1), up to 10% of basic,
    // inside the 80C limit (so c80 below includes that part).
    var own = TB.tax.npsOwn(r.nps, L.enpsOld * r.basic, r.c80);
    var c80 = own.c80, d80 = Math.min(r.d80, senior ? L.d80Senior : L.d80), n1b = own.b1;
    var enpsNew = Math.min(r.enps, L.enpsNew * r.basic), enpsOld = Math.min(r.enps, L.enpsOld * r.basic);
    var parLim = r.parsen ? L.d80Senior : L.d80, d80p = Math.min(r.d80p || 0, parLim);
    if ((r.d80p || 0) > parLim) notes.push("Parents’ 80D capped at " + T.money(parLim));
    d80 += d80p;
    var loan = Math.min(r.loan, L.home24b);
    var a = r.hra, b = Math.max(0, r.rent - 0.1 * r.basic), c = (r.metro ? 0.5 : 0.4) * r.basic;
    var hraEx = Math.min(a, b, c);
    if (r.c80 > L.c80) notes.push("80C capped at " + T.money(L.c80));
    if (r.d80 > (senior ? L.d80Senior : L.d80)) notes.push("80D capped at " + T.money(senior ? L.d80Senior : L.d80));
    if (own.ccd1In > 0) notes.push("NPS over " + T.money(L.nps1b) + ": " + T.money(own.ccd1In) + " counted under 80CCD(1), within the 80C limit");
    if (r.nps > n1b + own.ccd1In + 0.5) notes.push("NPS capped at " + T.money(n1b + own.ccd1In));
    if (r.enps > enpsOld + 0.5) notes.push("Employer NPS above " + T.pct(L.enpsOld) + " of basic in the old regime" + (r.enps > enpsNew + 0.5 ? " and " + T.pct(L.enpsNew) + " in the new" : ""));
    if (r.loan > L.home24b) notes.push("Loan interest capped at " + T.money(L.home24b));
    if (r.hra > 0 && r.rent === 0) notes.push("No rent given, so no HRA exemption");
    if (r.hra > 0 && r.rent > 0 && !r.basic) notes.push("No basic pay given, so no HRA exemption");
    if (r.hra > 0 && r.rent > 0 && r.metroBlank) notes.push("Metro not given: treated as no");
    if (r.ageBlank) notes.push("Age not given: treated as under 60");
    var nw = TB.tax.compute({ regime: "new", salary: r.gross, age: r.age, dedNew: enpsNew });
    var od = TB.tax.compute({ regime: "old", salary: Math.max(0, r.gross - hraEx), age: r.age, hp: -loan, dedOld: c80 + d80 + n1b + enpsOld });
    var best = od.total < nw.total ? "Old" : nw.total < od.total ? "New" : "Same";
    var low = Math.min(nw.total, od.total);
    return {
      newTax: nw.total, oldTax: od.total, better: best, best: low, saving: Math.abs(nw.total - od.total),
      tdsNew: Math.round(nw.total / 12), tdsOld: Math.round(od.total / 12), tds: Math.round(low / 12),
      hraEx: Math.round(hraEx), c80: c80, d80: d80, nps: n1b, enpsNew: Math.round(enpsNew), enpsOld: Math.round(enpsOld), loan: loan,
      newTI: nw.ti, oldTI: od.ti, notes: notes
    };
  };

  // ---- the whole table
  PT.analyse = function (text, sort) {
    var P = PT.parseTable(text, MAXROWS + 200), rows = P.rows, out = { records: [], errors: [], total: 0, capped: 0, fatal: "", map: {}, ignored: [] };
    var h = -1, i;
    for (i = 0; i < rows.length; i++) if (rows[i].some(function (x) { return String(x).trim() !== ""; })) { h = i; break; }
    if (h < 0) { out.fatal = "Add your rows (paste them in) to see the results."; return out; }
    var hdr = rows[h], map = {}, known = 0;
    hdr.forEach(function (x, ix) {
      var f = KEY[norm(x)];
      if (f && map[f] == null) { map[f] = ix; known++; } else if (String(x).trim()) out.ignored.push(String(x).trim());
    });
    var start;
    if (known >= 2 && map.gross != null) start = h + 1;
    else if (known >= 2) { out.fatal = "I could not find a gross salary column. Name it “gross salary” in the first row."; return out; }
    else {
      // No header: take the columns in the order the sample uses.
      var n0 = PT.num(hdr[1]);
      if (hdr.length < 2 || !n0.ok || n0.blank) { out.fatal = "The first row should be the column names, such as name, gross salary, basic. Use “Download sample CSV” for the layout."; return out; }
      map = {}; ORDER.forEach(function (f, ix) { if (ix < hdr.length) map[f] = ix; });
      out.ignored = []; start = h;
    }
    out.map = map; out.capped = P.more || 0;
    var width = hdr.length, seen = 0;
    for (i = start; i < rows.length; i++) {
      var cells = rows[i];
      if (!cells.some(function (x) { return String(x).trim() !== ""; })) continue;
      seen++;
      if (seen > MAXROWS) { out.capped++; continue; }
      out.total++;
      var rowNo = i + 1, errs = [], rec = { row: rowNo, line: i };
      var get = function (f) { var x = map[f] != null ? cells[map[f]] : ""; return x == null ? "" : x; };
      var nm = String(get("name")).trim(), id = String(get("id")).trim();
      rec.name = nm && id ? nm + " (" + id + ")" : nm || id || "Row " + rowNo;
      var extra = cells.slice(width).some(function (x) { return String(x).trim() !== ""; });
      if (extra) errs.push("More columns than the header. Put numbers with commas, like “12,50,000”, in quotes");
      ["gross", "basic", "hra", "rent", "c80", "d80", "d80p", "nps", "enps", "loan"].forEach(function (f) {
        var p = PT.num(get(f));
        if (!p.ok) { errs.push(LABEL[f] + " is not a number: “" + String(get(f)).trim().slice(0, 20) + "”"); rec[f] = 0; }
        else if (p.v < 0) { errs.push(LABEL[f] + " is negative"); rec[f] = 0; }
        else if (p.capped) { errs.push(LABEL[f] + " is larger than we can work with (more than 10,000 crore)"); rec[f] = 0; }
        else rec[f] = p.v;
      });
      if (String(get("gross")).trim() === "") errs.push("Gross salary is missing");
      else if (rec.gross === 0 && PT.num(get("gross")).ok && PT.num(get("gross")).v === 0) errs.push("Gross salary is zero");
      if (rec.gross > 0 && rec.basic > rec.gross) errs.push("Basic is more than gross salary");
      if (rec.gross > 0 && rec.hra > rec.gross) errs.push("HRA is more than gross salary");
      if (rec.gross > 0 && rec.enps > rec.gross) errs.push("Employer NPS is more than gross salary");
      var ag = PT.num(get("age"));
      if (!ag.ok || ag.v < 0) { errs.push("Age is not a number: “" + String(get("age")).trim().slice(0, 12) + "”"); rec.age = 30; }
      else if (ag.blank) { rec.age = 30; rec.ageBlank = true; }
      else if (ag.v < 18 || ag.v > 100) { errs.push("Age should be between 18 and 100"); rec.age = 30; }
      else rec.age = Math.floor(ag.v);
      var ps = yes(get("parsen"));
      if (ps === undefined) { errs.push("Parent 60 or older should be yes or no, not “" + String(get("parsen")).trim().slice(0, 12) + "”"); ps = false; }
      rec.parsen = !!ps;
      var mt = yes(get("metro"));
      if (mt === null && String(get("metro")).trim() !== "") mt = undefined;
      if (mt === undefined) { errs.push("Metro should be yes or no, not “" + String(get("metro")).trim().slice(0, 12) + "”"); mt = false; }
      rec.metro = !!mt; rec.metroBlank = mt === null;
      if (errs.length) { out.errors.push({ row: rowNo, name: rec.name, problems: errs }); continue; }
      var t = PT.rowTax(rec);
      Object.keys(t).forEach(function (k) { rec[k] = t[k]; });
      out.records.push(rec);
    }
    if (P.unclosed) out.errors.push({ row: rows.length, name: "End of data", problems: ["A quote was opened and never closed, so the last row may be wrong"] });

    var s = out.records.slice();
    var by = {
      name: function (a, b) { return a.name.toLowerCase() < b.name.toLowerCase() ? -1 : a.name.toLowerCase() > b.name.toLowerCase() ? 1 : 0; },
      gross: function (a, b) { return b.gross - a.gross; }, tax: function (a, b) { return b.best - a.best; },
      saving: function (a, b) { return b.saving - a.saving; }, tds: function (a, b) { return b.tds - a.tds; }
    }[sort];
    if (by) s.sort(function (a, b) { return by(a, b) || a.row - b.row; });
    out.records = s;
    var sum = function (k) { return s.reduce(function (x, r) { return x + r[k]; }, 0); };
    out.sum = {
      count: s.length, gross: sum("gross"), newTax: sum("newTax"), oldTax: sum("oldTax"), best: sum("best"), saving: sum("saving"),
      tds: sum("tds"), tdsNew: sum("tdsNew"), tdsOld: sum("tdsOld"), oldWins: s.filter(function (r) { return r.better === "Old"; }).length,
      newWins: s.filter(function (r) { return r.better === "New"; }).length, same: s.filter(function (r) { return r.better === "Same"; }).length
    };
    return out;
  };

  var CSVHEAD = ["Row", "Name", "Gross salary", "Basic", "HRA received", "Rent", "HRA exempt (old)", "80C used", "80D used", "NPS used (80CCD(1B))",
    "Employer NPS allowed (new)", "Employer NPS allowed (old)", "Home loan interest used", "Age", "Metro", "Tax, new regime", "Tax, old regime",
    "Better regime", "Saving", "Monthly TDS, new", "Monthly TDS, old", "Monthly TDS, better regime", "Notes"];

  TB.tool({
    init: function (ctx) {
      var form = ctx.form, ta = document.getElementById("csv"), file = form.querySelector(".pt-file"), btn = form.querySelector(".pt-sample");
      if (!ta) return;
      var fire = function () { ta.dispatchEvent(new Event("input", { bubbles: true })); };
      if (btn) btn.addEventListener("click", function () { ta.value = (T.data().sample || "").replace(/\r\n/g, "\n"); fire(); });
      if (file) file.addEventListener("change", function () {
        var f = file.files && file.files[0];
        if (!f) return;
        var note = form.querySelector(".pt-filenote");
        if (!note) { note = document.createElement("p"); note.className = "small pt-filenote"; note.setAttribute("role", "alert"); note.hidden = true; file.parentNode.insertBefore(note, file.nextSibling); }
        note.hidden = true;
        if (f.size > 25e6) { note.textContent = "That file is over 25 MB. Split it into smaller files, or use the first few thousand rows (this page reads 2,000 rows)."; note.hidden = false; file.value = ""; return; }
        var rd = new FileReader();
        rd.onload = function () {
          var txt = String(rd.result || "");
          if (/\ufffd/.test(txt.slice(0, 20000)) && !rd.again) { rd.again = true; rd.readAsText(f, "windows-1252"); return; }
          ta.value = txt; fire();
        };
        rd.onerror = function () { ta.value = ""; fire(); };
        rd.readAsText(f);
      });
    },
    calc: function (v) {
      var A = PT.analyse(v.csv || "", v.sort);
      if (A.fatal) return { empty: true, emptySub: A.fatal };
      if (!A.total && !A.errors.length) return { empty: true, emptySub: "No rows found under the column names." };
      var S = A.sum, R = A.records, esc = TB.esc;
      var ok = R.length > 0;
      var html = "";
      if (A.errors.length) {
        html += '<h3 class="pt-sec">' + A.errors.length + (A.errors.length === 1 ? " row needs fixing" : " rows need fixing") +
          '</h3><p class="small">These rows are left out of the figures above. Fix them in your file and paste again.</p>' +
          T.table({ cls: "pt-err", head: ["Row in file", "Name", "Problem"], rows: A.errors.map(function (e) { return [String(e.row), esc(e.name), esc(e.problems.join(". "))]; }) });
      }
      var notes = [];
      if (A.capped) notes.push("<b>Only the first " + MAXROWS.toLocaleString("en-IN") + " rows were calculated.</b> " + A.capped.toLocaleString("en-IN") + " more were left out. Split the file to do the rest.");
      if (A.ignored.length) notes.push("Columns not used: " + esc(A.ignored.slice(0, 8).join(", ")) + (A.ignored.length > 8 ? " and " + (A.ignored.length - 8) + " more" : "") + ".");
      var csv = [CSVHEAD].concat(R.map(function (r) {
        return [r.row, r.name, r.gross, r.basic, r.hra, r.rent, r.hraEx, r.c80, r.d80, r.nps, r.enpsNew, r.enpsOld, r.loan, r.age, r.metro ? "Yes" : "No",
          r.newTax, r.oldTax, r.better, r.saving, r.tdsNew, r.tdsOld, r.tds, r.notes.join("; ")];
      }));
      csv.push(["", "Total", S.gross, "", "", "", "", "", "", "", "", "", "", "", "", S.newTax, S.oldTax, "", S.saving, S.tdsNew, S.tdsOld, S.tds, S.count + " employees"]);
      if (A.errors.length) {
        csv.push([], ["Rows left out", "Row in file", "Name", "Problem"]);
        A.errors.forEach(function (e) { csv.push(["", e.row, e.name, e.problems.join(". ")]); });
      }
      var n = { count: S.count, errors: A.errors.length, capped: A.capped, gross: S.gross, newTax: S.newTax, oldTax: S.oldTax, best: S.best, saving: S.saving,
        tds: S.tds, oldWins: S.oldWins, newWins: S.newWins, same: S.same, bestVsNew: S.newTax - S.best };
      if (!ok) {
        return { verdict: "No row could be calculated", sub: A.errors.length + " rows have a problem. They are listed below.", html: html, notes: notes, n: n, text: "No row could be calculated." };
      }
      var table = {
        head: ["Row", "Name", "Gross salary", "New regime", "Old regime", "Better", "Saves", "Monthly TDS", "Notes"],
        rows: R.map(function (r) { return [String(r.row), esc(r.name), r.gross, r.newTax, r.oldTax, r.better, r.saving, r.tds, esc(r.notes.join("; "))]; }),
        foot: ["", "Total, " + S.count + (S.count === 1 ? " employee" : " employees"), S.gross, S.newTax, S.oldTax, S.oldWins + " old, " + S.newWins + " new", S.saving, S.tds, ""]
      };
      var cmp = [
        { label: "Everyone in the new regime", value: S.newTax, rows: [["Per month", Math.round(S.newTax / 12)]] },
        { label: "Everyone in the old regime", value: S.oldTax, rows: [["Per month", Math.round(S.oldTax / 12)]] },
        { label: "Each person picks the cheaper", value: S.best, win: true, rows: [["Monthly TDS", S.tds]] }];
      var sub = S.oldWins + " of " + S.count + " are better off in the old regime and " + S.newWins + " in the new" + (S.same ? ", and " + S.same + " pay the same either way" : "") +
        ". Choosing well saves " + T.money(S.newTax - S.best) + " compared with putting everyone in the new regime.";
      return {
        verdict: "Tax of <em>" + T.money(S.best) + "</em> for " + S.count + (S.count === 1 ? " employee" : " employees") + (A.capped ? " (first " + MAXROWS.toLocaleString("en-IN") + " rows only; " + A.capped.toLocaleString("en-IN") + " more left out)" : "") + ", with each in the cheaper regime",
        sub: sub, cmp: cmp, table: table, html: html, notes: notes, csv: csv, n: n,
        text: "Bulk tax, tax year 2026-27: " + S.count + " employees, total tax " + T.money(S.best) + " in the cheaper regime for each; monthly TDS " + T.money(S.tds) + ".",
        share: "Bulk tax calculator for HR teams and CAs: tax for a whole payroll in both regimes."
      };
    }
  });
})();

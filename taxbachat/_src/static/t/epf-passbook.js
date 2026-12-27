/* EPF passbook reconciler. The passbook (pasted, typed or read from a CSV with FileReader) is read with TB.cgi from
   cgi-core.js, its columns found from their names (wage month, date credited, employee, employer and pension share) or
   picked by the reader, and the employee share for each wage month is matched with the PF cut on the payslip.
   Missing, short and more-than-payslip months; late months only when the reader gives the day the deposit should be in
   (no EPF due date is held here); the employer's share when the reader gives it. Two letters and an evidence sheet.
   No tax figure and no EPF rate is used. Nothing is uploaded or saved. */
(function () {
  var T = TB.T, M = T.money, C = TB.cgi, esc = TB.esc, R = Math.round;
  var MN = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"];
  var MW = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var COLS = ["wm", "dt", "ee", "er", "ps"];
  function key(y, m) { return y + "-" + (m < 10 ? "0" : "") + m; }
  function shift(k, n) { var y = +k.slice(0, 4), m = +k.slice(5, 7) - 1 + n; return key(y + Math.floor(m / 12), ((m % 12) + 12) % 12 + 1); }
  function label(k) { return MW[+k.slice(5, 7) - 1] + " " + k.slice(0, 4); }
  function list(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }
  function yr(y) { y = +y; return y < 100 ? 2000 + y : y; }

  // A wage month from "Apr-2026", "APR 26", "042026", "04/2026", "2026-04", a full date, or "Cont. For Due-Month 052026"
  // (a due month is read as the month after the wage month).
  function monthOf(s) {
    s = String(s == null ? "" : s).trim();
    if (!s) return null;
    var m = /due.?month\D*(\d{1,2})[-\/ ]?(\d{4})/i.exec(s);
    if (m && +m[1] >= 1 && +m[1] <= 12) return shift(key(+m[2], +m[1]), -1);
    if ((m = /^(\d{4})[-\/.](\d{1,2})$/.exec(s)) && +m[2] >= 1 && +m[2] <= 12) return key(+m[1], +m[2]);
    if ((m = /^(\d{1,2})[-\/.](\d{4})$/.exec(s)) && +m[1] >= 1 && +m[1] <= 12) return key(+m[2], +m[1]);
    if ((m = /^(\d{2})(\d{4})$/.exec(s)) && +m[1] >= 1 && +m[1] <= 12) return key(+m[2], +m[1]);
    var d = C.date(s);
    if (d != null) return C.iso(d).slice(0, 7);
    if ((m = /\b([A-Za-z]{3,9})\.?[-'\/ ]*(\d{4}|\d{2})\b/.exec(s)) && MN.indexOf(m[1].slice(0, 3).toLowerCase()) >= 0)
      return key(yr(m[2]), MN.indexOf(m[1].slice(0, 3).toLowerCase()) + 1);
    return null;
  }
  // "Oct 6,000", "2026-10 6000", "October 2026: 6,000" -> {"2026-10": 6000}. Year from the tax year when not given.
  function months(text, y0) {
    var o = {};
    String(text || "").split(/\n/).forEach(function (ln) {
      var m = /^\s*(?:(\d{4})[-\/](\d{1,2})|([A-Za-z]{3,9})\.?\s*(\d{4})?)\s*[:=\-]?\s*(.+)$/.exec(ln);
      if (!m) return;
      var mo = m[2] ? +m[2] : MN.indexOf(m[3].slice(0, 3).toLowerCase()) + 1, amt = C.num(m[5]);
      if (!(mo >= 1 && mo <= 12) || !(amt >= 0)) return;
      o[key(m[1] ? +m[1] : m[4] ? +m[4] : (mo >= 4 ? y0 : y0 + 1), mo)] = amt;
    });
    return o;
  }
  function guess(head) {
    var g = { wm: -1, dt: -1, ee: -1, er: -1, ps: -1 };
    head.forEach(function (c, i) {
      c = String(c || "").trim().toLowerCase();
      var k = /pension|\beps\b/.test(c) ? "ps" : /employer|\ber\b/.test(c) ? "er" : /employee|\bee\b|member|worker/.test(c) ? "ee"
        : /wage|month|particular/.test(c) ? "wm" : /date/.test(c) ? "dt" : "";
      if (k && g[k] < 0) g[k] = i;
    });
    return g;
  }

  function calc(v) {
    var text = String(v.pb || "");
    if (!text.trim()) return { empty: true, emptySub: "Enter your passbook lines, choose a CSV, or try the example." };
    if (/^%PDF/.test(text)) return { empty: true, emptySub: "Enter the lines as text: that is a PDF. Open it, copy the table and paste it here." };
    var rows = C.csv(text).rows, hi = -1;
    for (var i = 0; i < Math.min(rows.length, 30); i++) {
      var r0 = rows[i].map(function (c) { return String(c || "").toLowerCase(); });
      if (r0.some(function (c) { return /wage|month|particular/.test(c); }) && r0.some(function (c) { return /share|employee|employer|\bee\b|amount/.test(c); })) { hi = i; break; }
    }
    var head = hi >= 0 ? rows[hi] : null, g = head ? guess(head) : { wm: 0, dt: 1, ee: 2, er: 3, ps: 4 }, m = {};
    COLS.forEach(function (k) { var s = String(v["c_" + k] == null ? "" : v["c_" + k]); m[k] = s !== "" && isFinite(+s) ? +s : g[k]; });
    if (m.wm < 0 || m.ee < 0) return { empty: true, head: head, emptySub: "Pick the wage month and employee share columns under “Check the columns”." };
    var pb = {}, found = 0;
    for (i = hi + 1; i < rows.length; i++) {
      var r = rows[i], k = monthOf(r[m.wm]);
      if (!k) continue;
      var ee = C.num(r[m.ee]) || 0, er = m.er >= 0 ? C.num(r[m.er]) || 0 : 0, ps = m.ps >= 0 ? C.num(r[m.ps]) || 0 : 0;
      if (!ee && !er && !ps) continue;
      var d = m.dt >= 0 ? C.date(r[m.dt]) : null, e = pb[k] || (pb[k] = { ee: 0, er: 0, ps: 0, n: 0, last: null });
      e.ee += ee; e.er += er; e.ps += ps; e.n++; found++;
      if (d != null && (e.last == null || d > e.last)) e.last = d;
    }
    if (!found) return { empty: true, head: head, emptySub: "Enter lines with a wage month and an amount, or check the columns." };

    var y0 = v.yr && v.yr !== "all" ? +v.yr.slice(0, 4) : null, keys = [];
    if (y0) for (i = 0; i < 12; i++) keys.push(shift(key(y0, 4), i));
    else {
      keys = Object.keys(pb).sort();
      y0 = +keys[0].slice(0, 4) - (+keys[0].slice(5, 7) < 4 ? 1 : 0);
    }
    var ex = months(v.pfx, y0), today = TB.todayIST(), now = today.slice(0, 7), tday = C.date(today);
    if (v.yr === "all") Object.keys(ex).forEach(function (k) { if (keys.indexOf(k) < 0) keys.push(k); });
    keys.sort();
    var due = v._given.due ? Math.max(1, Math.min(31, R(+v.due || 0))) : null;
    function dueOf(k) { var n = shift(k, 1), y = +n.slice(0, 4), mo = +n.slice(5, 7), last = new Date(Date.UTC(y, mo, 0)).getUTCDate(); return C.day(y, mo, Math.min(due, last)); }

    var n = { months: 0, missing: 0, short: 0, more: 0, late: 0, erShort: 0, pay: 0, ee: 0, er: 0, ps: 0 }, issues = [], bad = 0;
    var tbl = keys.map(function (k) {
      var e = pb[k] || { ee: 0, er: 0, ps: 0, n: 0, last: null }, pay = ex[k] != null ? ex[k] : v._given.pf ? +v.pf : null;
      var st, gap = pay == null ? null : R((e.ee - pay) * 100) / 100, flag = false;
      var notYet = k >= now || (k === shift(now, -1) && !e.n && (due == null || tday <= dueOf(k)));
      n.ee += e.ee; n.er += e.er; n.ps += e.ps;
      if (!e.n && notYet) st = k >= now ? "Not due yet: the month is not over" : "Not in the passbook yet: check again later";
      else {
        n.months++;
        if (pay != null) n.pay += pay;
        if (pay == null) st = e.n ? "No payslip figure entered" : "No payslip figure entered; nothing in the passbook";
        else if (!pay && !e.ee) st = "No PF cut: nothing expected";
        else if (!e.ee) { st = "Missing: cut from pay, not in the passbook"; n.missing++; flag = true; issues.push(label(k) + ": " + M(pay) + " cut, nothing in the passbook"); }
        else if (e.ee < pay - 1) { st = "Short by " + M(pay - e.ee); n.short++; flag = true; issues.push(label(k) + ": " + M(pay) + " cut, " + M(e.ee) + " in the passbook"); }
        else if (e.ee > pay + 1) { st = "More than the payslip: arrears, a catch-up or voluntary PF"; n.more++; }
        else st = "Matches";
        if (due != null && e.last != null && e.last > dueOf(k)) {
          st += "; credited late, on " + C.nice(e.last); n.late++; flag = true;
          issues.push(label(k) + ": credited on " + C.nice(e.last) + ", after " + C.nice(dueOf(k)));
        }
        if (v._given.er && e.n && pay) {
          var got = e.er + e.ps;
          if (got < +v.er - 1) { st += "; employer share short by " + M(+v.er - got); n.erShort++; flag = true; issues.push(label(k) + ": employer share " + M(got) + " against " + M(+v.er)); }
        }
      }
      if (flag) bad++;
      return [label(k), pay == null ? "" : pay, e.n ? e.ee : 0, gap == null ? "" : gap, e.last != null ? C.nice(e.last) : "", st];
    });
    n.bad = bad;
    ["pay", "ee", "er", "ps"].forEach(function (x) { n[x] = R(n[x] * 100) / 100; });

    var o = { n: n, head: head, map: m }, hasPay = v._given.pf || Object.keys(ex).length;
    o.verdict = !hasPay ? "PF in your passbook: <em>" + M(n.ee) + "</em> of your own"
      : bad ? "<em>" + bad + "</em> month" + (bad === 1 ? "" : "s") + " need" + (bad === 1 ? "s" : "") + " a look" : "Every month matches your payslips";
    o.sub = !hasPay ? "Enter the PF cut on your payslip to compare month by month."
      : [n.missing && n.missing + " missing", n.short && n.short + " short", n.late && n.late + " late", n.erShort && n.erShort + " with the employer share short"].filter(Boolean).join(", ") ||
        (due == null ? "Enter the day it should be in the passbook to check for late deposits." : "None missing, short or late.");
    o.rows = [["Your own PF in the passbook", n.ee]];
    if (hasPay) o.rows.push(["PF cut on payslips, months checked", n.pay], ["Passbook less payslips", R((n.ee - n.pay) * 100) / 100]);
    if (n.er || n.ps) o.rows.push(["Employer share (EPF) in the passbook", n.er], ["Pension share (EPS) in the passbook", n.ps]);
    var H = ["Wage month", "Payslip PF", "Passbook (yours)", "Gap", "Credited on", "What it shows"];
    o.table = { head: H, rows: tbl, cls: "ep-t" };
    o.csv = [H].concat(tbl);

    var h = "";
    if (issues.length) {
      var who = String(v.emp || "").trim() || "[employer’s name]", nm = [];
      tbl.forEach(function (r) { if (/Missing|Short|late|employer share short/.test(r[5])) nm.push(r[0]); });
      var l1 = "Subject: PF deposits to check for " + list(nm) + "\n\nDear Payroll team,\n\nMy payslips show PF deducted from my salary, but my EPF passbook does not match for these months:\n" +
        issues.map(function (x) { return "- " + x; }).join("\n") +
        "\n\nCould you please check the deposits for these months and share the challan (ECR) details, or arrange the deposit if it was missed? I attach my payslips and the passbook extract.\n\nThank you,\n[Your name]\nEmployee ID: [ID]\nUAN: [your UAN]";
      var l2 = "Subject: Reminder: PF deposits still not in my passbook\n\nDear Head of HR, " + who + ",\n\nI wrote to payroll on [date] about PF deducted from my pay that is not in my EPF passbook:\n" +
        issues.map(function (x) { return "- " + x; }).join("\n") +
        "\n\nThe passbook still does not show these credits. Please could you look into it and let me know by [date] when they will be deposited. If it cannot be sorted out, I may need to raise a grievance with EPFO.\n\nThank you,\n[Your name]\nUAN: [your UAN]";
      function box(id, title, txt) {
        return "<p><b>" + title + "</b></p><textarea id=\"" + id + "\" class=\"ep-m\" readonly>" + esc(txt) + "</textarea>" +
          '<p><button type="button" class="btn ghost small" data-copy-from="' + id + '">Copy</button></p>';
      }
      h += "<p><b>Evidence to keep</b></p><ul class=\"ep-l\"><li>Payslips for " + esc(list(nm)) + "</li><li>The passbook, saved as PDF on the day you checked</li>" +
        "<li>This page’s table (Download CSV)</li><li>Any reply from payroll or HR, with its date</li></ul>";
      h += box("ep-l1", "Letter 1: to payroll", l1) + box("ep-l2", "Letter 2: if nothing changes", l2);
      o.next = '<div class="nx"><p><b>Next steps</b></p><ul class="ep-l"><li>Send letter 1 to payroll with the evidence.</li>' +
        "<li>Check the passbook again after their reply; deposits made late show with a later date.</li>" +
        "<li>If nothing changes, send letter 2.</li><li>If it is still not fixed, EPFO takes grievances online through its grievance " +
        "portal (EPFiGMS); check the EPFO site for the current route.</li></ul></div>";
    } else if (hasPay) h += "<p>Every month checked matches your payslips. Keep the passbook PDF with your payslips.</p>";
    o.html = h;
    o.notes = ["Your passbook was read in this browser only. Nothing was uploaded or saved; close the tab to clear it."];
    if (due == null) o.notes.push("No late check: this page holds no EPF due date. Enter the day your employer or EPFO gives.");
    o.share = "I matched my EPF passbook with my payslips.";
    return o;
  }

  var shown = "";
  function render(r, v, ctx) {
    var f = document.getElementById("tf"), sig = r.head ? r.head.join("\u0001") : "";
    if (sig !== shown) {
      shown = sig;
      COLS.forEach(function (k) {
        var s = document.getElementById("c_" + k); if (!s) return;
        var keep = s.value;
        while (s.options.length > 1) s.remove(1);
        (r.head || []).forEach(function (c, i) { var o = document.createElement("option"); o.value = String(i); o.textContent = String(c || "Column " + (i + 1)); s.appendChild(o); });
        s.value = r.head && +keep < r.head.length ? keep : "";
      });
    }
    if (r.map && r.head) COLS.forEach(function (k) {
      var s = document.getElementById("c_" + k), lab = s && s.options[0];
      if (lab) lab.textContent = r.map[k] >= 0 && r.head[r.map[k]] != null ? "Found: " + r.head[r.map[k]] : "Find it for me";
    });
    if (!f || f.epBound) return;
    f.epBound = true;
    var area = document.getElementById("pb"), inp = f.querySelector(".ep-in"), st = f.querySelector(".ep-st");
    if (inp) inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; if (!file) return;
      var rd = new FileReader();
      rd.onload = function () { area.value = String(rd.result || ""); st.textContent = "Read " + file.name + " in this browser. Nothing was uploaded."; inp.value = ""; ctx.update(); };
      rd.onerror = function () { st.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
      rd.readAsText(file);
    });
    var clr = f.querySelector(".ep-clear");
    if (clr) clr.addEventListener("click", function () {
      area.value = ""; st.textContent = "Cleared.";
      COLS.forEach(function (k) { var s = document.getElementById("c_" + k); if (s) s.value = ""; });
      ctx.update();
    });
  }

  TB.calc["epf-passbook-reconciler"] = calc;
  TB.tool({ calc: calc, render: render });
})();

/* Salary credit reconciler. The bank statement is read and its columns found by the bank statement sifter
   (TB.calc["bank-statement-tax-sifter"] in bank-sifter.js, which uses TB.cgi from cgi-core.js); this page keeps the
   credits tagged as salary or naming the employer, and the reader can add or drop a line (hidden field "ov", the
   sifter's own fingerprint:tag list, "sal" or ""). Month by month against the payslip net pay, and the year against
   Form 16: gross less TDS less other payroll deductions. No tax figure is used. Nothing is uploaded or saved. */
(function () {
  var T = TB.T, M = T.money, C = TB.cgi, esc = TB.esc, R = Math.round;
  var MN = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"];
  var MW = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var KIND = [["arrears", /arrear/i], ["bonus", /bonus|incentive|variable pay|ex.?gratia/i], ["reimbursement", /reimb|\bclaim\b|expense|travel|conveyance/i],
    ["final settlement", /f\s*&\s*f|\bfnf\b|full and final|settlement|gratuity|leave encash/i]];
  function kindOf(desc) { for (var i = 0; i < KIND.length; i++) if (KIND[i][1].test(desc)) return KIND[i][0]; return ""; }
  function label(ym) { return MW[+ym.slice(5, 7) - 1] + " " + ym.slice(0, 4); }
  function list(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }

  // "Feb 91,412", "2027-02 91412", "February 2027: 91,412" -> {"2027-02": 91412}. Year from the tax year when not given.
  function months(text, y0) {
    var o = {};
    String(text || "").split(/\n/).forEach(function (ln) {
      var m = /^\s*(?:(\d{4})[-\/](\d{1,2})|([A-Za-z]{3,9})\.?\s*(\d{4})?)\s*[:=\-]?\s*(.+)$/.exec(ln);
      if (!m) return;
      var mo = m[2] ? +m[2] : MN.indexOf(m[3].slice(0, 3).toLowerCase()) + 1, amt = C.num(m[5]);
      if (!(mo >= 1 && mo <= 12) || !(amt >= 0)) return;
      var y = m[1] ? +m[1] : m[4] ? +m[4] : (mo >= 4 ? y0 : y0 + 1);
      o[y + "-" + (mo < 10 ? "0" : "") + mo] = amt;
    });
    return o;
  }

  function calc(v) {
    var text = String(v.csv || "");
    if (!text.trim()) return { empty: true, emptySub: "Choose your statement CSV, paste it, or try the example." };
    var s = TB.calc["bank-statement-tax-sifter"](v);
    if (s.empty) return { empty: true, head: s.head, emptySub: s.emptySub };
    var ov = {};
    String(v.ov || "").split(",").forEach(function (p) { var q = p.split(":"); if (q[0]) ov[q[0]] = q[1] || ""; });
    var emps = String(v.emp || "").split(",").map(function (x) { return x.trim().toLowerCase(); }).filter(Boolean);
    function empOf(desc) { var d = desc.toLowerCase(); for (var i = 0; i < emps.length; i++) if (d.indexOf(emps[i]) >= 0) return emps[i]; return ""; }
    var sal = [], other = [], payers = {};
    s.lines.forEach(function (l) {
      if (!l.cr) return;
      var e = empOf(l.desc), mine = Object.prototype.hasOwnProperty.call(ov, l.id);
      l.sal = mine ? ov[l.id] === "sal" : (l.tag === "sal" || (!!e && !l.tag));
      l.kind = kindOf(l.desc); l.emp = e;
      if (l.sal) { sal.push(l); if (e) payers[e] = 1; } else other.push(l);
    });

    var y0 = v.yr && v.yr !== "all" ? +v.yr.slice(0, 4) : null, keys = [];
    if (y0) for (var i = 0; i < 12; i++) { var mo = (i + 3) % 12 + 1, yy = mo >= 4 ? y0 : y0 + 1; keys.push(yy + "-" + (mo < 10 ? "0" : "") + mo); }
    var bank = {}, cnt = {}, kinds = {}, who = {};
    sal.forEach(function (l) {
      var k = l.d != null ? C.iso(l.d).slice(0, 7) : "?";
      bank[k] = (bank[k] || 0) + l.cr; cnt[k] = (cnt[k] || 0) + 1;
      if (l.kind) (kinds[k] = kinds[k] || {})[l.kind] = (kinds[k][l.kind] || 0) + l.cr;
      if (l.emp) (who[k] = who[k] || {})[l.emp] = 1;
      if (!y0 && keys.indexOf(k) < 0 && k !== "?") keys.push(k);
    });
    keys.sort();
    if (!y0 && keys.length) y0 = +keys[0].slice(0, 4) - (+keys[0].slice(5, 7) < 4 ? 1 : 0);
    var ex = months(v.netx, y0 || 0), hasNet = v._given.net || Object.keys(ex).length;
    var pay = {}, diff = {};
    keys.forEach(function (k) { pay[k] = ex[k] != null ? ex[k] : v._given.net ? v.net : null; diff[k] = pay[k] == null ? null : R(((bank[k] || 0) - pay[k]) * 100) / 100; });
    function tol(k) { return Math.max(10, (pay[k] || 0) * 0.005); }
    var off = 0, rows = keys.map(function (k, i) {
      var b = bank[k] || 0, p = pay[k], d = diff[k], why;
      var prev = i ? diff[keys[i - 1]] : null, next = i < keys.length - 1 ? diff[keys[i + 1]] : null;
      var kd = kinds[k] ? Object.keys(kinds[k]) : [], two = who[k] && Object.keys(who[k]).length > 1;
      if (p == null) why = "No payslip figure entered";
      else if (Math.abs(d) <= tol(k)) why = "Matches";
      else if (!b) why = next != null && next > tol(k) ? "Timing: paid next month" : prev != null && prev > tol(k) ? "Timing: paid in the month before"
        : "No salary credit: paid another way, a line not picked as salary, or a month without pay";
      else if (d > 0) why = kd.length ? "Includes " + list(kd.map(function (x) { return x + " " + M(kinds[k][x]); }))
        : two ? "Two employers paid this month" : prev != null && Math.abs(prev + d) <= tol(k) ? "Timing: part of last month’s pay"
        : cnt[k] > 1 ? "Two or more credits: a late salary, bonus, reimbursement or arrears" : "More than the payslip: arrears, a bonus or a reimbursement paid with salary";
      else why = next != null && Math.abs(next + d) <= tol(k) ? "Timing: part paid next month"
        : "Less than the payslip: a loan or advance recovered, notice pay, or a deduction made after the payslip";
      if (p != null && why !== "Matches") off++;
      return [label(k), b, p == null ? "" : p, d == null ? "" : d, why];
    });

    var bt = R(sal.reduce(function (a, l) { return a + l.cr; }, 0) * 100) / 100;
    var pt = keys.reduce(function (a, k) { return a + (pay[k] || 0); }, 0);
    var n = { lines: sal.length, bank: bt, pay: pt, off: off, months: keys.length, payers: Object.keys(payers).length };
    var o = { n: n, head: s.head, map: s.map };
    if (!sal.length) {
      o.verdict = "No salary credits found";
      o.sub = "Enter your employer’s name as it shows in the statement, or mark a line as salary below.";
    } else {
      o.verdict = hasNet ? (off ? "<em>" + off + "</em> month" + (off === 1 ? "" : "s") + " differ from your payslips" : "Every month matches your payslips")
        : "Salary credits for the year: <em>" + M(bt) + "</em>";
      o.sub = sal.length + " salary credit" + (sal.length === 1 ? "" : "s") + " picked, " + M(bt) + " in all" + (hasNet ? "; payslips " + M(pt) : ". Enter your payslip net pay to compare month by month") + ".";
    }
    o.rows = [["Salary credits in the bank", bt]];
    if (hasNet) o.rows.push(["Payslip net pay, months shown", pt], ["Bank less payslips", R((bt - pt) * 100) / 100]);
    var h = "", why16 = [];
    if (v._given.f16g) {
      var f16 = v.f16g - (v.f16t || 0) - (v.f16d || 0), g = R((bt - f16) * 100) / 100, all = {};
      Object.keys(kinds).forEach(function (k) { Object.keys(kinds[k]).forEach(function (x) { all[x] = (all[x] || 0) + kinds[k][x]; }); });
      n.f16net = f16; n.gap16 = g;
      o.rows.push(["Form 16 gross salary", v.f16g], ["Less TDS", -(v.f16t || 0)], ["Less other payroll deductions", -(v.f16d || 0)], ["Net pay by Form 16", f16], ["Bank less Form 16 net", g]);
      if (Math.abs(g) > Math.max(10, f16 * 0.005)) {
        if (g > 0) {
          Object.keys(all).forEach(function (x) { why16.push(x.charAt(0).toUpperCase() + x.slice(1) + " credits of " + M(all[x]) + ": a reimbursement is often not salary in Form 16; arrears and bonus should be in it."); });
          why16.push("Last year’s March pay credited in April of this year.");
          if (n.payers > 1) why16.push("Two employers: add the second Form 16’s totals.");
          else why16.push("A second employer whose Form 16 is not entered.");
        } else {
          why16.push("Perquisites taxed but not paid in cash: shares from your employer, a car, a flat.");
          why16.push("This year’s March pay credited in April, after the year ends.");
          why16.push("Deductions not entered: a loan or advance recovered, insurance, canteen, a voluntary PF.");
          why16.push("Part of the pay went to another account.");
        }
        h += "<p><b>Bank " + (g > 0 ? "above" : "below") + " Form 16 by " + M(Math.abs(g)) + "</b>: likely reasons</p><ul class=\"sc-l\">" + why16.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
      } else h += "<p><b>The year matches Form 16</b>: gross less TDS less deductions is what reached your bank.</p>";
    }
    if (n.payers > 1) h += "<p class=\"small\">Two employers this year: each gives its own Form 16, and the salary and TDS of both go in your return.</p>";
    if (rows.length) o.table = { head: ["Month", "Bank", "Payslip", "Gap", "Likely reason"], rows: rows, cls: "sc-t" };
    function row(l) {
      return "<tr><td>" + esc(l.d != null ? C.nice(l.d) : l.raw) + "</td><td>" + esc(l.desc) + '</td><td class="n">' + M(l.cr) +
        '</td><td><select class="sc-tag" data-id="' + l.id + '" aria-label="Is this line salary?"><option value="sal"' + (l.sal ? " selected" : "") +
        '>Salary</option><option value=""' + (l.sal ? "" : " selected") + ">Not salary</option></select></td></tr>";
    }
    var hd = "<tr><th>Date</th><th>Description</th><th>Amount</th><th>Counted as</th></tr>";
    if (sal.length) h += "<p><b>Lines counted as salary</b>: change any that is wrong</p><div class=\"sc-w\"><table class=\"sc-t\">" + hd + sal.slice(0, 200).map(row).join("") + "</table></div>";
    var big = other.sort(function (a, b) { return b.cr - a.cr; }).slice(0, 10);
    if (big.length) h += "<p><b>Other money in</b>, largest first: mark any that is salary</p><div class=\"sc-w\"><table class=\"sc-t\">" + hd + big.map(row).join("") + "</table></div>";
    o.html = h;
    o.csv = [["Month", "Bank", "Payslip", "Gap", "Likely reason"]].concat(rows);
    o.notes = ["Your statement was read in this browser only. Nothing was uploaded or saved; close the tab to clear it.",
      "A gap within ₹10 or half a percent of the payslip is taken as a match."];
    o.share = "I matched my salary credits with my payslips and Form 16.";
    return o;
  }

  var shown = "";
  function render(r, v, ctx) {
    var f = document.getElementById("tf"), sig = r.head ? r.head.join("\u0001") : "";
    if (sig !== shown) {
      shown = sig;
      ["c_date", "c_desc", "c_dr", "c_cr", "c_amt"].forEach(function (id) {
        var s = document.getElementById(id); if (!s) return;
        var keep = s.value;
        while (s.options.length > 1) s.remove(1);
        (r.head || []).forEach(function (c, i) { var o = document.createElement("option"); o.value = String(i); o.textContent = String(c || "Column " + (i + 1)); s.appendChild(o); });
        s.value = r.head && +keep < r.head.length ? keep : "";
      });
    }
    if (r.map) ["date", "desc", "dr", "cr", "amt"].forEach(function (k) {
      var s = document.getElementById("c_" + k), lab = s && s.options[0];
      if (lab) lab.textContent = r.map[k] >= 0 && r.head[r.map[k]] != null ? "Found: " + r.head[r.map[k]] : "Find it for me";
    });
    if (!f || f.scBound) return;
    f.scBound = true;
    var ov = document.getElementById("ov"), area = document.getElementById("csv");
    (document.getElementById("tout") || document).addEventListener("change", function (e) {
      var s = e.target;
      if (!s.classList || !s.classList.contains("sc-tag")) return;
      var map = {};
      String(ov.value || "").split(",").forEach(function (p) { var q = p.split(":"); if (q[0]) map[q[0]] = q[1] || ""; });
      map[s.getAttribute("data-id")] = s.value;
      ov.value = Object.keys(map).map(function (k) { return k + ":" + map[k]; }).join(",");
      ctx.update();
    });
    var inp = f.querySelector(".sc-in"), st = f.querySelector(".sc-st");
    if (inp) inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; if (!file) return;
      var rd = new FileReader();
      rd.onload = function () { area.value = String(rd.result || ""); ov.value = ""; st.textContent = "Read " + file.name + " in this browser. Nothing was uploaded."; inp.value = ""; ctx.update(); };
      rd.onerror = function () { st.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
      rd.readAsText(file);
    });
    var clr = f.querySelector(".sc-clear");
    if (clr) clr.addEventListener("click", function () {
      area.value = ""; ov.value = ""; st.textContent = "Cleared.";
      ["c_date", "c_desc", "c_dr", "c_cr", "c_amt"].forEach(function (id) { var s = document.getElementById(id); if (s) s.value = ""; });
      ctx.update();
    });
  }

  TB.calc["salary-credit-reconciler"] = calc;
  TB.tool({ calc: calc, render: render });
})();

/* Advance tax payment log. The dates (15 June, 15 September, 15 December, 15 March), the 15/45/75/100 split, the single payment by
   15 March under the presumptive scheme and the ₹10,000 threshold are copied from TB.biz.advance (biz-common.js, which is for 2026-27 only)
   and tools/tax_calendar.py (section 408). The same dates fall in every tax year. TB.advlog.compute is pure: dates are "YYYY-MM-DD"
   strings and today is passed in, so tests can fix it. No interest is worked out here (see interest-234-calculator). */
(function () {
  var T = TB.T, esc = TB.esc;
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var THRESHOLD = 10000;   // advance tax is due only if the year's tax after TDS is ₹10,000 or more
  var SPLIT = [[6, 15, 15], [9, 15, 45], [12, 15, 75], [3, 15, 100]];   // month, day, cumulative %
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1900 && +m[1] <= 2200;
  };
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var money = function (n) { return T.money(n); };

  // year is "2026-27". Returns the instalment dates and cumulative percentages.
  function schedule(year, pres) {
    var y = +String(year).slice(0, 4);
    var all = SPLIT.map(function (s) { return { date: (s[0] >= 4 ? y : y + 1) + "-" + p2(s[0]) + "-" + p2(s[1]), pct: s[2] }; });
    return pres ? [all[3]] : all;
  }

  function compute(o, today) {
    var year = o.year || "2026-27", est = Math.max(0, Math.round(+o.est || 0)), pres = !!o.pres;
    var y = +year.slice(0, 4), start = y + "-04-01", end = (y + 1) + "-03-31";
    var pays = [], skipped = 0;
    (o.rows || []).forEach(function (r, i) {
      var amt = Math.max(0, Math.round(+(r && r.amt) || 0));
      if (!r || !valid(r.dt) || !amt) { if (r && (r.dt || r.amt || r.ref)) skipped++; return; }
      pays.push({ i: i, date: r.dt, amt: amt, ref: String(r.ref || "").trim() });
    });
    pays.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : a.i - b.i; });
    var R = { year: year, estimate: est, pres: pres, payments: pays, skipped: skipped, none: false, empty: false, due: [], next: null };
    if (!est && !pays.length) { R.empty = true; return R; }
    var sch = schedule(year, pres);
    var inYear = pays.filter(function (p) { return p.date >= start; });
    R.total = inYear.reduce(function (s, p) { return s + p.amt; }, 0);
    var last = sch[sch.length - 1].date;
    pays.forEach(function (p) {
      var d = sch.filter(function (s) { return s.date >= p.date; })[0];
      if (p.date < start) p.counted = null, p.note = "Paid before this tax year began, so not counted here";
      else if (d) p.counted = d.date, p.note = "Counted for the instalment due on " + fmt(d.date);
      else if (p.date <= end) p.counted = null, p.note = "After the last instalment date; paid by 31 March it still counts as advance tax for the 90% test";
      else p.counted = null, p.note = "After the tax year ended, so not advance tax for this year";
    });
    if (est < THRESHOLD) { R.none = true; return R; }
    R.due = sch.map(function (s) {
      var target = Math.round(est * s.pct / 100);
      var paid = inYear.filter(function (p) { return p.date <= s.date; }).reduce(function (a, p) { return a + p.amt; }, 0);
      var diff = paid - target;
      return { date: s.date, pct: s.pct, target: target, paid: paid, diff: diff, ok: diff >= 0,
        status: diff >= 0 ? (diff ? "On time, " + money(diff) + " ahead" : "On time") : "Short by " + money(-diff) };
    });
    if (today && valid(today)) {
      var paidNow = inYear.filter(function (p) { return p.date <= today; }).reduce(function (a, p) { return a + p.amt; }, 0);
      for (var k = 0; k < R.due.length; k++) {
        var d = R.due[k];
        if (d.date >= today && paidNow < d.target) { R.next = { date: d.date, pct: d.pct, amount: d.target - paidNow }; break; }
      }
      R.allMet = !R.next && R.due.some(function (d) { return d.date >= today; });
      R.allPast = !R.due.some(function (d) { return d.date >= today; });
    }
    return R;
  }

  function todayISO() { var d = new Date(); return d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate()); }
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  function calc(v) {
    var rows = T.list(v, "al").map(function (r) { return { dt: r.dt, amt: TB.tax.parse(r.amt, {}), ref: r.ref }; });
    var year = TB.year(), R = compute({ year: year, est: v.est, pres: v.pres, rows: rows }, todayISO());
    if (R.empty) return { empty: true, emptySub: "Enter your estimate of the year's tax after TDS, and the date and amount of each payment." };
    var notes = ["This page does no interest sums. A shortfall at a date can cost interest, and the " + a("interest-234-calculator", "interest calculator") +
      " works it out. Under 90% paid by 31 March matters most, since interest then runs from 1 April.",
      "Dates and the split are the ones in section 408 of the Income-tax Act, 2025. A payment counts for the first date on or after the day it was paid.",
      "Update the estimate if your income changes: " + a("advance-tax-calculator", "advance tax calculator") + ". Business or freelance income: " + a("business-cash-flow-planner", "set-aside planner") + "."];
    var payHtml = R.payments.length ? "<h3>Your payments</h3><ul class=\"al-pay\">" + R.payments.map(function (p) {
      return "<li><b>" + fmt(p.date) + "</b>: " + money(p.amt) + (p.ref ? " (" + esc(p.ref) + ")" : "") + ". " + esc(p.note) + ".</li>";
    }).join("") + "</ul>" : "";
    var csv = [["Date", "Amount", "Challan reference", "Counted for"]].concat(R.payments.map(function (p) {
      return [p.date, p.amt, p.ref, p.counted || p.note];
    }));
    var base = { notes: notes, hint: "Information, not advice. Your log stays in this browser.", html: payHtml, csv: csv, R: R };
    if (R.skipped) notes.push(R.skipped + " row" + (R.skipped > 1 ? "s were" : " was") + " left out for a missing or invalid date or amount.");
    if (R.none) {
      base.verdict = "No advance tax is due"; base.sub = "Your estimate of " + money(R.estimate) + " is under ₹10,000. Advance tax is due only if the year's tax after TDS is ₹10,000 or more. Paid so far in this log: " + money(R.total) + ".";
      base.text = "No advance tax is due. Estimate " + money(R.estimate) + " is under ₹10,000.";
      return base;
    }
    if (!R.estimate) { base.verdict = "Enter your estimate"; base.sub = "Payments are listed below. Add the year's tax after TDS to see the targets."; base.text = base.sub; return base; }
    var short = R.due.filter(function (d) { return !d.ok && d.date < todayISO(); }).length;
    base.verdict = "Paid <em>" + money(R.total) + "</em> of " + money(R.estimate);
    var nx = R.next ? "Next: pay <b>" + money(R.next.amount) + "</b> by <b>" + fmt(R.next.date) + "</b> to reach " + R.next.pct + "%." :
      R.allPast ? "All the dates for this year have passed." : "Your payments so far meet every date still to come.";
    base.sub = nx + (short ? " " + short + " earlier date" + (short > 1 ? "s were" : " was") + " short." : "");
    base.table = { head: ["Due by", "Target (running)", "Target amount", "Paid by then", "Shortfall or surplus", "Status"],
      rows: R.due.map(function (d) { return { cls: d.ok ? "" : "hi", cells: [fmt(d.date), d.pct + "%", money(d.target), money(d.paid), d.diff < 0 ? "Short " + money(-d.diff) : d.diff ? "Surplus " + money(d.diff) : "Nil", d.status] }; }), cls: "al-t" };
    base.csv = [["Due by", "Target %", "Target amount", "Paid by then", "Difference", "Status"]].concat(R.due.map(function (d) { return [d.date, d.pct, d.target, d.paid, d.diff, d.status]; })).concat([[]], csv);
    base.text = base.verdict.replace(/<[^>]+>/g, "") + ". " + base.sub.replace(/<[^>]+>/g, "");
    return base;
  }

  TB.advlog = { compute: compute, schedule: schedule };

  TB.tool({
    followYear: true,
    calc: calc,
    init: function (ctx) {
      var form = ctx.form, $ = function (id) { return document.getElementById(id); }, msg = function (t) { var m = $("al-msg"); if (m) m.textContent = t; };
      var setv = function (el, val) { if (!el) return; el.value = val; el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); };
      var rowsEl = function () { return [].slice.call(form.querySelectorAll(".reprow")); };
      var fieldOf = function (r, k) { return r.querySelector("[id^=\"" + k + "_\"]"); };
      var exp = $("al-exp");
      if (exp) exp.addEventListener("click", function () {
        var v = T.read(form), list = T.list(v, "al").filter(function (r) { return valid(r.dt); }).map(function (r) { return { dt: r.dt, amt: r.amt || 0, ref: r.ref || "" }; });
        var a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([JSON.stringify({ v: 1, est: v.est || 0, pres: !!v.pres, rows: list }, null, 1)], { type: "application/json" }));
        a.download = "advance-tax-log.json"; document.body.appendChild(a); a.click(); a.remove();
        msg(list.length + " payments downloaded. The file holds the references you typed, so keep it private.");
      });
      var file = $("al-file");
      if (file) file.addEventListener("change", function () {
        var f = file.files && file.files[0]; if (!f) return;
        var rd = new FileReader();
        rd.onload = function () {
          var o; try { o = JSON.parse(rd.result); } catch (e) { msg("That file is not a log from this page."); return; }
          var list = o && Array.isArray(o.rows) ? o.rows.filter(function (r) { return r && valid(r.dt); }).slice(0, 40)
            .map(function (r) { return { dt: r.dt, amt: Math.max(0, +r.amt || 0), ref: String(r.ref || "").slice(0, 40) }; }) : null;
          if (!list || !list.length) { msg("That file has no payments this page can use."); return; }
          var keys = {}; list.forEach(function (x, i) { keys["dt_" + (i + 1)] = x.dt; });
          T.setRows(keys); var rs = rowsEl();
          list.forEach(function (x, i) { setv(fieldOf(rs[i], "dt"), x.dt); setv(fieldOf(rs[i], "amt"), x.amt ? String(x.amt) : ""); setv(fieldOf(rs[i], "ref"), x.ref); });
          setv($("est"), o.est ? String(Math.max(0, +o.est || 0)) : ""); var p = $("pres"); if (p) { p.checked = !!o.pres; p.dispatchEvent(new Event("change", { bubbles: true })); }
          msg("Loaded " + list.length + " payments, replacing the log above."); file.value = "";
        };
        rd.readAsText(f);
      });
    }
  });
})();

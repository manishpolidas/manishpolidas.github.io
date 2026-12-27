/* TDS ledger for payers. The rows (rate, limit, limit type, sections) are the TDS rate finder's rows, passed in by the page; the dates are
   the deposit by the 7th of the next month (30 April for March), Form 140 by 31 July, 31 October, 31 January and 31 May, and Form 131
   within 15 days of that. TB.ledger.compute is pure: dates are "YYYY-MM-DD" strings and today is passed in, so tests can fix it. */
(function () {
  var T = TB.T, esc = TB.esc;
  var D = T.data() || { rows: [] };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1990 && +m[1] <= 2200;
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var days = function (iso) { var m = iso.split("-"); return Math.round(Date.UTC(+m[0], +m[1] - 1, +m[2]) / 864e5); };
  var panLike = function (s) { return /[A-Za-z]{5}\d{4}[A-Za-z]/.test(String(s || "").replace(/[\s-]/g, "")); };
  var aadhaarLike = function (s) { return /\d{12}/.test(String(s || "").replace(/[\s-]/g, "")); };
  function find(id, rows) { var L = rows || D.rows; for (var i = 0; i < L.length; i++) if (L[i].id === id) return L[i]; return null; }

  // Deposit date for a payment in month key "YYYY-MM": the 7th of the next month, 30 April for March.
  function depositDue(ym) {
    var y = +ym.slice(0, 4), m = +ym.slice(5, 7);
    if (m === 3) return y + "-04-30";
    return (m === 12 ? y + 1 : y) + "-" + p2(m === 12 ? 1 : m + 1) + "-07";
  }
  // Quarter of the tax year that starts in April of year ys: 1 = Apr-Jun ... 4 = Jan-Mar. Form 140 due date and Form 131 date.
  function quarterOf(ym) { var m = +ym.slice(5, 7); return m >= 4 && m <= 6 ? 1 : m >= 7 && m <= 9 ? 2 : m >= 10 ? 3 : 4; }
  function quarterDates(q, ys) {
    return [null, { ret: ys + "-07-31", cert: ys + "-08-15", label: "April to June " + ys },
      { ret: ys + "-10-31", cert: ys + "-11-15", label: "July to September " + ys },
      { ret: (ys + 1) + "-01-31", cert: (ys + 1) + "-02-15", label: "October to December " + ys },
      { ret: (ys + 1) + "-05-31", cert: (ys + 1) + "-06-15", label: "January to March " + (ys + 1) }][q];
  }

  function monthly(row) { return row.id === "rent-bld" || row.id === "rent-mach"; }
  // The TDS on one payment. g = {total, dbase} before this payment: the year's payments to this person for this kind, and the amount
  // TDS has already been worked on. Returns {base, why, catchup}.
  function work(row, amt, g) {
    var prior = g.total, total = prior + amt, base = 0, why = "", thr = row.thr;
    if (monthly(row)) { // settled-tds: "₹ 50,000 for a month or part of a month" (393(1) Table Sl. 2(ii)); g holds this month's rent only
      thr = thr / 12;
      if (total > thr) { base = total - g.dbase; why = "The month's rent to this person, " + T.money(total) + ", is above " + T.money(thr) + ", so TDS is on all of it. If the payment covers several months, enter how many"; }
      else why = "Below the limit: the month's rent " + T.money(total) + " is within " + T.money(thr);
      return { base: base, why: why, catchup: Math.max(0, base - amt) };
    }
    if (row.mode === "none" || (row.mode === "all" && thr === 0)) { base = amt; why = "No limit: TDS from the first rupee"; }
    else if (row.mode === "single") {
      if (amt > thr) { base = amt; why = "This payment is above the " + T.money(thr) + " limit for one payment"; }
      else why = "Below the limit: this payment is within " + T.money(thr);
    } else if (row.mode === "excess") {
      base = Math.max(0, total - thr) - Math.max(0, prior - thr);
      why = base ? "Only the part of the year's total above " + T.money(thr) + " is taxed" : "Below the limit: the year's total " + T.money(total) + " is within " + T.money(thr);
    } else if (row.mode === "cont") {
      if (prior > thr) { base = amt; why = "The " + T.money(thr) + " limit for the year was already crossed"; }
      else if (total > thr) { base = total - g.dbase; why = "The year's total to this person passed " + T.money(thr) + ", so TDS is on all of it"; }
      else if (amt > 30000) { base = amt; why = "This single payment is above ₹30,000"; }
      else why = "Below the limit: this payment is within ₹30,000 and the year's total is within " + T.money(thr);
    } else {
      if (prior > thr) { base = amt; why = "The year's limit of " + T.money(thr) + " was already crossed"; }
      // EPF (392(7)) applies from the limit itself ("₹ 50000 or more"); the other rows above it.
      else if (row.id === "epf" ? total >= thr : total > thr) { base = total - g.dbase; why = "The year's total to this person reached " + T.money(total) + ", " + (total > thr ? "over" : "at") + " the " + T.money(thr) + " limit, so TDS is on all of it"; }
      else why = "Below the limit: the year's total " + T.money(total) + " is within " + T.money(thr);
    }
    return { base: base, why: why, catchup: Math.max(0, base - amt) };
  }

  // ---- BEGIN round-88 rent for several months: the limit is "for a month or part of a month" (393(1) Table Sl. 2(ii)), so one payment
  // for n months is n equal months of rent, each tested in its own month with any other rent to that person for it.
  function addMonths(ym, k) { var t = +ym.slice(0, 4) * 12 + (+ym.slice(5, 7) - 1) + k; return Math.floor(t / 12) + "-" + p2(t % 12 + 1); }
  function monName(ym) { return MON[+ym.slice(5, 7) - 1] + " " + ym.slice(0, 4); }
  function workMonths(row, amt, n, from, grpOf) {
    var share = amt / n, lim = row.thr / 12, base = 0, hit = [];
    for (var i = 0; i < n; i++) {
      var ym = addMonths(from, i), g = grpOf(ym), total = g.total + share, b = total > lim + 0.005 ? total - g.dbase : 0;
      if (b) hit.push(monName(ym));
      g.total = total; g.dbase += b; base += b;
    }
    base = Math.round(base * 100) / 100;
    var span = n + " months' rent (" + monName(from) + " to " + monName(addMonths(from, n - 1)) + "), " + T.money(share) + " a month";
    return { base: base, catchup: Math.max(0, base - amt), why: !hit.length ? "Below the limit: " + span + ", within " + T.money(lim) + " for each month"
      : span + ". " + (hit.length === n ? "Each month is" : "Only " + hit.join(", ") + (hit.length > 1 ? " are" : " is")) + " above " + T.money(lim) + ", counting other rent to this person for the month" };
  }
  // ---- END round-88

  // rows: [{dt, nm, nat, amt, pan, mon, rfrom}]; mon (months of rent the payment covers) and rfrom (a date in the first one) are optional. ys: first year of the tax year (2026 for 2026-27); today: "YYYY-MM-DD".
  function compute(rows, ys, today, tab) {
    var items = [], skipped = 0, flagged = 0, order = 0;
    (rows || []).forEach(function (r, i) {
      if (!r) return;
      var row = find(r.nat, tab), amt = Math.max(0, +r.amt || 0);
      if (!row || !valid(r.dt) || !amt) { if (r.dt || r.amt) skipped++; return; }
      if (r.dt < ys + "-04-01" || r.dt > (ys + 1) + "-03-31") { skipped++; return; }
      var nm = String(r.nm || "").trim();
      if (panLike(nm) || aadhaarLike(nm)) { nm = ""; flagged++; }
      items.push({ i: order++, dt: r.dt, nm: nm, nat: r.nat, row: row, amt: amt, pan: r.pan !== "n",
        mon: monthly(row) ? Math.max(1, Math.min(120, Math.floor(+r.mon || 1))) : 1, from: (monthly(row) && valid(r.rfrom) ? r.rfrom : r.dt).slice(0, 7) });
    });
    items.sort(function (a, b) { return a.dt < b.dt ? -1 : a.dt > b.dt ? 1 : a.i - b.i; });
    var grp = {};
    items.forEach(function (x) {
      var grpOf = function (ym) { var k = x.nat + "|" + x.nm.toLowerCase() + (ym ? "|" + ym : ""); return grp[k] || (grp[k] = { total: 0, dbase: 0 }); };
      var many = x.mon > 1, g = many ? null : grpOf(monthly(x.row) ? x.from : "");
      var w = many ? workMonths(x.row, x.amt, x.mon, x.from, grpOf) : work(x.row, x.amt, g);
      var rate = x.row.rate === null ? 0 : (x.pan ? x.row.rate : (x.row.np === null ? x.row.rate : Math.max(x.row.np, x.row.rate)));
      x.rate = rate; x.base = w.base; x.why = w.why; x.catchup = w.catchup; x.tds = Math.round(w.base * rate);
      x.name = x.row.name; x.sec = x.row.n25; x.old = x.row.old; x.ym = x.dt.slice(0, 7);
      if (!x.pan && w.base && x.row.rate !== null) x.why += ". No PAN: " + (rate * 100) + "% instead of " + (x.row.rate * 100) + "%";
      if (g) { g.total += x.amt; g.dbase += w.base; }
    });
    var months = [], mi = {}, qs = [], qi = {}, secs = [], si = {};
    items.forEach(function (x) {
      if (!x.tds) return;
      var m = mi[x.ym] || (mi[x.ym] = { ym: x.ym, label: MON[+x.ym.slice(5, 7) - 1] + " " + x.ym.slice(0, 4), due: depositDue(x.ym), tds: 0, n: 0 });
      if (m.n === 0) months.push(m); m.tds += x.tds; m.n++;
      var q = quarterOf(x.ym), d = quarterDates(q, ys), Q = qi[q] || (qi[q] = { q: q, label: d.label, ret: d.ret, cert: d.cert, tds: 0, n: 0 });
      if (Q.n === 0) qs.push(Q); Q.tds += x.tds; Q.n++;
      var s = si[x.sec] || (si[x.sec] = { n25: x.sec, old: x.old, name: x.name, tds: 0, n: 0 });
      if (s.n === 0) secs.push(s); s.tds += x.tds; s.n++;
    });
    months.sort(function (a, b) { return a.ym < b.ym ? -1 : 1; }); qs.sort(function (a, b) { return a.q - b.q; });
    var total = items.reduce(function (s, x) { return s + x.tds; }, 0);
    // The next date on the ledger that has not passed: a deposit or a quarterly statement.
    var cand = [];
    months.forEach(function (m) { cand.push({ iso: m.due, kind: "deposit", tds: m.tds, text: "Deposit " + T.money(m.tds) + " by " + fmt(m.due) }); });
    qs.forEach(function (Q) { cand.push({ iso: Q.ret, kind: "return", tds: Q.tds, text: "File Form 140 for " + Q.label + " by " + fmt(Q.ret) }); });
    cand.sort(function (a, b) { return a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : a.kind === "deposit" ? -1 : 1; });
    var nx = cand.filter(function (c) { return !today || c.iso >= today; })[0] || null;
    return { items: items, months: months, quarters: qs, sections: secs, total: total, skipped: skipped, flagged: flagged, next: nx, events: cand,
             overdue: cand.filter(function (c) { return today && c.iso < today; }).length };
  }

  // Calendar file: one all-day event for each deposit date and each quarterly statement that has TDS. Each event gets its own UID.
  function ics(R) {
    var ev = (R.events || []).map(function (c) {
      var dep = c.kind === "deposit";
      return { iso: c.iso, slug: "tds-deductor-ledger", name: dep ? "Deposit TDS " + T.money(c.tds).replace(/₹/, "Rs ") : "Form 140 quarterly TDS statement",
        line: dep ? "TDS deducted in the month is due to be deposited, by the date on your ledger. Check the amount on your own records."
          : "The quarterly TDS statement (Form 140) is due. TDS in the quarter: " + T.money(c.tds).replace(/₹/, "Rs ") + "." };
    });
    if (!ev.length) return "";
    var k = 0;
    return TB.icsText(ev).replace(/\r\n /g, "").split("\r\n").map(function (l) {
      if (l.indexOf("UID:") === 0) l = "UID:tdsledger-" + (++k) + "-" + /\d{8}/.exec(l)[0] + "@taxbachat";
      return TB.icsFold(l);
    }).join("\r\n");
  }

  function todayISO() { var d = new Date(); return d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate()); }
  var a = function (s, t) { return "<a href=\"/taxbachat/" + s + "/\">" + t + "</a>"; };
  var money = function (n) { return T.money(n); };

  function calc(v) {
    var yr = TB.year ? TB.year() : "2026-27";
    if (yr !== "2026-27") return { empty: true, emptySub: "The rates and limits here are for 2026-27 only. Change the tax year at the top of the page to 2026-27 to use this ledger." };
    var rows = T.list(v, "tl").map(function (r) { return { dt: r.dt, nm: r.nm, nat: r.nat, amt: r.amt, pan: r.pan, mon: r.mon, rfrom: r.rfrom }; });
    var R = compute(rows, 2026, todayISO());
    if (!R.items.length) return { empty: true, emptySub: R.skipped ? "Rows need a date inside tax year 2026-27 (1 April 2026 to 31 March 2027) and an amount. " + R.skipped + " row(s) were left out." : "Add the date, what the payment was for and the amount." };
    var cnt = R.items.filter(function (x) { return x.tds; }).length;
    var verdict = R.total ? "TDS to deduct: <em>" + money(R.total) + "</em> on " + cnt + " of " + R.items.length + " payments" : "No TDS on these <em>" + R.items.length + "</em> payments yet";
    var sub = R.next ? "Next: <b>" + esc(R.next.text) + "</b>." : (R.total ? "Every date on this ledger has passed. If you have not deposited or filed, do it now and ask your accountant about interest and the late fee." : "Payments are below their limits. Keep adding as you pay: the limit is counted through the year.");
    var tr = R.items.map(function (x) {
      return { cls: x.tds ? "hi" : "", cells: [fmt(x.dt), (x.nm ? esc(x.nm) + ", " : "") + esc(x.name) + " (" + x.old + ")", money(x.amt), x.tds ? money(x.tds) : "–", esc(x.why)] };
    });
    var h = "<h3>To deposit, month by month</h3>" + (R.months.length ? "<ul class=\"tl-sum\">" + R.months.map(function (m) {
      return "<li>TDS deducted in " + m.label + ": <b>" + money(m.tds) + "</b>, deposit by <b>" + fmt(m.due) + "</b> (" + m.n + " payment" + (m.n > 1 ? "s" : "") + ")</li>";
    }).join("") + "</ul>" : "<p>No month has TDS to deposit.</p>");
    h += "<h3>Quarterly statement (Form 140) and certificate (Form 131)</h3>" + (R.quarters.length ? "<ul class=\"tl-sum\">" + R.quarters.map(function (q) {
      return "<li>" + q.label + ": TDS " + money(q.tds) + ". Form 140 by <b>" + fmt(q.ret) + "</b>; Form 131 to each payee within 15 days of that, by " + fmt(q.cert) + ".</li>";
    }).join("") + "</ul>" : "<p>No quarter has TDS, so no statement is due from this ledger.</p>");
    h += "<h3>By section</h3>" + (R.sections.length ? "<ul class=\"tl-sum\">" + R.sections.map(function (s) {
      return "<li>Section " + esc(s.n25) + " (old " + esc(s.old) + "), " + esc(s.name) + ": <b>" + money(s.tds) + "</b></li>";
    }).join("") + "</ul>" : "<p>Nothing yet.</p>");
    var notes = ["Information, not advice. This ledger is not linked to TRACES or the income tax portal: you still deposit the TDS and file the statement yourself or through your accountant.",
      "A payee with a lower deduction certificate or a Form 121 declaration may need a different rate or none. See " + a("lower-tds-certificate", "the lower TDS certificate page") + ".",
      "Salary, non-resident payees, house rent by an individual, property purchase, cash withdrawals and e-commerce sales are not here. See the " + a("tds-rate-finder", "TDS rate finder") + " (non-resident rows), the " + a("rent-tds-calculator", "rent TDS calculator") + " and the " + a("property-purchase-tds-calculator", "property purchase TDS calculator") + ".",
      "To plan the cash for the deposits, see the " + a("business-cash-flow-planner", "business cash flow planner") + ". Interest and late fees are not worked out here."];
    if (R.items.some(function (x) { return x.mon > 1; })) notes.push("Rent for several months is split equally and each month is tested against the limit for a month. That is this page's reading of the words “for a month or part of a month” in section 393(1). If the rent changed between the months, enter each month on its own row.");
    if (R.skipped) notes.push(R.skipped + " row(s) were left out: no date in 2026-27, no amount or no kind of payment.");
    if (R.flagged) notes.push("A name that looked like a PAN or Aadhaar number was dropped. Use a name or initials only.");
    var seen = {}; R.items.forEach(function (x) { if (x.row.note && !seen[x.nat]) { seen[x.nat] = 1; notes.push(esc(x.name) + ": " + esc(x.row.note) + " Limit: " + esc(x.row.tt) + "."); } });
    var csv = [["Date", "Paid to", "Section (2025 Act)", "Section (1961 Act)", "Amount", "Rate", "TDS", "Why"]].concat(R.items.map(function (x) {
      return [x.dt, x.nm, x.sec, x.old, x.amt, (x.rate * 100) + "%", x.tds, x.why];
    }));
    var txt = verdict.replace(/<[^>]+>/g, "") + ". " + sub.replace(/<[^>]+>/g, "");
    return { verdict: verdict, sub: sub, table: { head: ["Date", "Payment", "Amount", "TDS", "Why"], rows: tr, cls: "tl-t" },
      html: h, notes: notes, hint: "Information, not advice. Your ledger stays in this browser.", csv: csv, events: R.events, ledger: R,
      n: { total: R.total, payments: R.items.length, withTds: cnt, months: R.months.length, quarters: R.quarters.length },
      text: txt };
  }

  TB.ledger = { compute: compute, ics: ics, depositDue: depositDue, panLike: panLike, work: work };
  // ---- BEGIN round-81 tcs-seller-ledger: share the dates; run the form only on the TDS ledger page
  TB.ledger.quarterOf = quarterOf; TB.ledger.quarterDates = quarterDates; TB.ledger.idLike = function (s) { return panLike(s) || aadhaarLike(s); };
  var f81 = document.getElementById("tf");
  if (f81 && f81.getAttribute("data-tool") && f81.getAttribute("data-tool") !== "tds-deductor-ledger") return;
  // ---- END round-81 tcs-seller-ledger

  TB.tool({
    calc: calc,
    init: function (ctx) {
      var form = ctx.form, $ = function (id) { return document.getElementById(id); }, msg = function (t) { var m = $("tl-msg"); if (m) m.textContent = t; };
      var setv = function (el, val) { if (!el) return; el.value = val; el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); };
      var rowsEl = function () { return [].slice.call(form.querySelectorAll(".reprow")); };
      var fieldOf = function (r, k) { return r.querySelector("[id^=\"" + k + "_\"]"); };
      var KEYS = ["dt", "nm", "nat", "amt", "pan", "mon", "rfrom"];
      var blank = function (r) { return !(fieldOf(r, "amt").value || fieldOf(r, "dt").value || fieldOf(r, "nm").value); };
      var fill = function (r, o) { KEYS.forEach(function (k) { setv(fieldOf(r, k), o[k] == null ? "" : String(o[k])); }); };
      // Never keep a PAN or Aadhaar number: clear the name box as soon as it looks like one.
      form.addEventListener("change", function (e) {
        var el = e.target;
        if (el && /^nm_/.test(el.id || "") && (panLike(el.value) || aadhaarLike(el.value))) { setv(el, ""); msg("That looked like a PAN or Aadhaar number, so it was cleared. Use a name or initials only."); }
      });
      var down = function (name, type, text) {
        var l = document.createElement("a"); l.href = URL.createObjectURL(new Blob([text], { type: type })); l.download = name;
        document.body.appendChild(l); l.click(); l.remove();
      };
      var exp = $("tl-exp");
      if (exp) exp.addEventListener("click", function () {
        var v = T.read(form), list = T.list(v, "tl").filter(function (r) { return valid(r.dt) && r.amt; })
          .map(function (r) { return { dt: r.dt, nm: panLike(r.nm) || aadhaarLike(r.nm) ? "" : String(r.nm || ""), nat: r.nat, amt: +r.amt || 0, pan: r.pan === "n" ? "n" : "y", mon: +r.mon || "", rfrom: valid(r.rfrom) ? r.rfrom : "" }; });
        down("tds-ledger.json", "application/json", JSON.stringify({ v: 1, rows: list }, null, 1));
        msg(list.length + " rows downloaded. The file holds the names you typed, so keep it private.");
      });
      var file = $("tl-file");
      if (file) file.addEventListener("change", function () {
        var f = file.files && file.files[0]; if (!f) return;
        var rd = new FileReader();
        rd.onload = function () {
          var o; try { o = JSON.parse(rd.result); } catch (e) { msg("That file is not a ledger from this page."); return; }
          var list = o && Array.isArray(o.rows) ? o.rows.filter(function (r) { return r && find(r.nat) && valid(r.dt); }).slice(0, 200)
            .map(function (r) { var nm = String(r.nm || "").slice(0, 60); return { dt: r.dt, nm: panLike(nm) || aadhaarLike(nm) ? "" : nm, nat: r.nat, amt: Math.max(0, +r.amt || 0), pan: r.pan === "n" ? "n" : "y", mon: +r.mon > 0 ? +r.mon : "", rfrom: valid(r.rfrom) ? r.rfrom : "" }; }) : null;
          if (!list || !list.length) { msg("That file has no rows this page can use."); return; }
          var keys = {}; list.forEach(function (x, i) { keys["nat_" + (i + 1)] = x.nat; });
          T.setRows(keys); var rs = rowsEl(); list.forEach(function (x, i) { fill(rs[i], x); });
          msg("Loaded " + list.length + " rows, replacing the ledger above."); file.value = "";
        };
        rd.readAsText(f);
      });
      var k = $("tl-exp");
      function btn(id, label, fn) {
        var b = document.createElement("button"); b.type = "button"; b.className = "lnk"; b.id = id; b.textContent = label;
        if (k && k.parentNode) k.parentNode.insertBefore(b, k); b.addEventListener("click", fn);
      }
      btn("tl-ics", "Download calendar file (.ics)", function () {
        var r = ctx.last, text = r && r.ledger ? ics(r.ledger) : "";
        if (!text) { msg("There is no TDS to deposit yet, so there is no calendar file to make."); return; }
        down("tds-deposit-dates.ics", "text/calendar", text);
      });
    }
  });
})();

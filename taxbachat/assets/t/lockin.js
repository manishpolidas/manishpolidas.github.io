/* Tax-saver lock-in and maturity tracker. The date rules are the ones the scheme pages state (ELSS: three years from each purchase;
   PPF: end of the 15th full tax year after the year it opened; NSC, tax-saver FD, SCSS: five years; Sukanya Samriddhi: 21 years from opening;
   NPS: normal exit at 60). TB.lockin.compute is pure: dates are "YYYY-MM-DD" strings and today is passed in, so tests can fix it. */
(function () {
  var T = TB.T, esc = TB.esc;
  var NAME = { elss: "ELSS", ppf: "PPF", nsc: "NSC", fd: "Tax-saver FD", scss: "SCSS", ssy: "Sukanya Samriddhi", nps: "NPS" };
  var YEARS = { elss: 3, nsc: 5, fd: 5, scss: 5, ssy: 21, nps: 60 };
  var SLUG = { elss: "elss-calculator", ppf: "ppf-calculator", nsc: "nsc-calculator", fd: "tax-saver-fd-calculator", scss: "scss-calculator",
    ssy: "sukanya-samriddhi-calculator", nps: "nps-calculator" };
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1900 && +m[1] <= 2200;
  };
  var days = function (iso) { var m = iso.split("-"); return Math.round(Date.UTC(+m[0], +m[1] - 1, +m[2]) / 864e5); };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var dim = function (y, mo) { return new Date(Date.UTC(y, mo, 0)).getUTCDate(); };
  // Same day n years on. 29 February in a year with no 29 February becomes 1 March (the later day).
  function addYears(iso, n) {
    var m = iso.split("-"), y = +m[0] + n, mo = +m[1], d = +m[2];
    if (d > dim(y, mo)) { d = 1; mo += 1; if (mo > 12) { mo = 1; y += 1; } }
    return y + "-" + p2(mo) + "-" + p2(d);
  }
  // Same day n months on; a day that month does not have becomes its last day (a SIP on the 31st).
  function addMonths(iso, n) {
    var m = iso.split("-"), t = (+m[0]) * 12 + (+m[1] - 1) + n, y = Math.floor(t / 12), mo = t % 12 + 1;
    return y + "-" + p2(mo) + "-" + p2(Math.min(+m[2], dim(y, mo)));
  }
  function unlockOf(sch, iso) {
    if (sch === "ppf") { var m = iso.split("-"), s = +m[1] >= 4 ? +m[0] : +m[0] - 1; return (s + 16) + "-03-31"; }
    return YEARS[sch] ? addYears(iso, YEARS[sch]) : null;
  }
  var STAT = { locked: "Locked", soon: "Unlocks within 90 days", free: "Free now", pending: "Not started: date is in the future" };

  // rows: [{sch, amt, dt, lbl}]; today: "YYYY-MM-DD". Rows with no valid scheme or date are skipped.
  function compute(rows, today) {
    var t0 = days(today), items = [];
    (rows || []).forEach(function (r, i) {
      if (!r || !NAME[r.sch] || !valid(r.dt)) return;
      var un = unlockOf(r.sch, r.dt), left = days(un) - t0, st;
      if (days(r.dt) > t0 && r.sch !== "nps") st = "pending";
      else if (left <= 0) st = "free";
      else if (left <= 90) st = "soon";
      else st = "locked";
      items.push({ i: i, sch: r.sch, name: NAME[r.sch], label: String(r.lbl || "").trim(), amt: +r.amt || 0, from: r.dt, unlock: un, left: left, status: st, statusText: STAT[st] });
    });
    items.sort(function (a, b) { return a.unlock < b.unlock ? -1 : a.unlock > b.unlock ? 1 : a.i - b.i; });
    var nxt = items.filter(function (x) { return x.left > 0 && x.left <= 365; });
    var tot = nxt.reduce(function (s, x) { return s + x.amt; }, 0);
    return { items: items, next12: nxt, next12Amount: tot, open: items.filter(function (x) { return x.status !== "free"; }) };
  }

  // Calendar file: one all-day event for each row that has not unlocked yet. TB.icsText words its events as deadlines,
  // so the wording is changed and each event gets its own UID (two rows can unlock on one day).
  function ics(items) {
    var ev = items.filter(function (x) { return x.left > 0; }).map(function (x) {
      return { iso: x.unlock, slug: "lock-in-tracker", name: x.name + (x.label ? " (" + x.label + ")" : ""),
        line: x.name + (x.label ? " (" + x.label + ")" : "") + " is due to unlock, by the rule on its scheme page. Check your own statement." };
    });
    if (!ev.length) return "";
    var raw = TB.icsText(ev).replace(/\r\n /g, "").split("\r\n"), k = 0;
    return raw.map(function (l) {
      if (l.indexOf("UID:") === 0) l = "UID:lockin-" + (++k) + "-" + /\d{8}/.exec(l)[0] + "@taxbachat";
      l = l.replace("SUMMARY:Last day: ", "SUMMARY:Unlocks: ").replace(/ is due in a week/, " unlocks in a week").replace(/ is due tomorrow/, " unlocks tomorrow");
      return TB.icsFold(l);
    }).join("\r\n");
  }

  function todayISO() { var d = new Date(); return d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate()); }
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  function who(x) { return esc(x.name) + (x.label ? ", " + esc(x.label) : ""); }

  function calc(v) {
    var rows = T.list(v, "lk").map(function (r) { return { sch: r.sch, amt: r.amt, dt: r.dt, lbl: r.lbl }; });
    var R = compute(rows, todayISO());
    if (!R.items.length) return { empty: true, emptySub: "Add the scheme and the date of each investment. Rows with no date are left out." };
    var open = R.open.length, soon = R.items.filter(function (x) { return x.status === "soon"; }).length;
    var verdict = open ? "<em>" + open + "</em> of " + R.items.length + " still locked" : "All <em>" + R.items.length + "</em> free now";
    var first = R.items.filter(function (x) { return x.left > 0; })[0];
    var sub = first ? "Next to unlock: " + who(first) + " on <b>" + fmt(first.unlock) + "</b> (" + first.left + " days)." +
      (soon ? " " + soon + " unlock within 90 days." : "") : "Nothing is locked on the dates you entered.";
    var tr = R.items.map(function (x) {
      return { cls: x.status === "soon" ? "hi" : "", cells: [who(x), x.amt || "–", x.from, fmt(x.unlock), x.left > 0 ? String(x.left) : "0", x.statusText] };
    });
    tr.forEach(function (r, k) { r.cells[2] = (R.items[k].sch === "nps" ? "Born " : "") + fmt(R.items[k].from); });
    var sum = R.next12.length ? "<h3>Unlocking in the next 12 months</h3><ul class=\"lk-sum\">" + R.next12.map(function (x) {
      return "<li><b>" + fmt(x.unlock) + "</b>: " + who(x) + (x.amt ? ", " + T.money(x.amt) + " put in" : "") + " (" + x.statusText.toLowerCase() + ")</li>";
    }).join("") + "</ul>" + (R.next12Amount ? "<p>Put in across these: " + T.money(R.next12Amount) + ".</p>" : "")
      : "<h3>Unlocking in the next 12 months</h3><p>Nothing on your list unlocks in the next 12 months.</p>";
    var links = {}; R.items.forEach(function (x) { links[x.sch] = 1; });
    var notes = ["Dates follow the rules on the scheme pages, counted from the date you entered. Your certificate, passbook or statement decides the real date.",
      "Leaving early can undo an old-regime deduction you claimed on the money. The rules differ by scheme and year, so check before you exit. See the " + a("march-tax-saver", "March tax-saver page") + ".",
      "See: " + Object.keys(links).map(function (s) { return a(SLUG[s], NAME[s] + " page"); }).join(", ") + "."];
    if (R.items.some(function (x) { return x.sch === "ppf"; })) notes.push("PPF: the date shown is the end of the 15th full tax year after the year you opened the account. Extension rules are on the " + a("ppf-calculator", "PPF page") + "; check your passbook.");
    if (R.items.some(function (x) { return x.sch === "nps"; })) notes.push("NPS: the date shown is your 60th birthday, when normal exit opens. What you can take then is on the " + a("nps-calculator", "NPS page") + ".");
    if (R.items.some(function (x) { return x.status === "pending"; })) notes.push("A row whose date is in the future has not started: it is still locked after that date.");
    var csv = [["Scheme", "Label", "Amount", "Date", "Unlocks", "Days left", "Status"]].concat(R.items.map(function (x) {
      return [x.name, x.label, x.amt, x.from, x.unlock, Math.max(0, x.left), x.statusText];
    }));
    return { verdict: verdict, sub: sub, table: { head: ["Investment", "Put in", "Date", "Unlocks", "Days left", "Status"], rows: tr, cls: "lk-t" },
      html: sum, notes: notes, hint: "Information, not advice. Your list stays in this browser.", csv: csv, items: R.items,
      n: { total: R.items.length, open: open, next12: R.next12.length },
      text: verdict.replace(/<[^>]+>/g, "") + ". " + sub.replace(/<[^>]+>/g, "") };
  }

  TB.lockin = { compute: compute, ics: ics, addYears: addYears, addMonths: addMonths, unlockOf: unlockOf };

  TB.tool({
    calc: calc,
    init: function (ctx) {
      var form = ctx.form, $ = function (id) { return document.getElementById(id); }, msg = function (t) { var m = $("lk-msg"); if (m) m.textContent = t; };
      var setv = function (el, val) { if (!el) return; el.value = val; el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); };
      var rowsEl = function () { return [].slice.call(form.querySelectorAll(".reprow")); };
      var fieldOf = function (r, k) { return r.querySelector("[id^=\"" + k + "_\"]"); };
      var blank = function (r) { return !(fieldOf(r, "amt").value || fieldOf(r, "dt").value || fieldOf(r, "lbl").value); };
      var fill = function (r, o) { setv(fieldOf(r, "sch"), o.sch); setv(fieldOf(r, "amt"), o.amt ? String(o.amt) : ""); setv(fieldOf(r, "dt"), o.dt); setv(fieldOf(r, "lbl"), o.lbl || ""); };
      function put(list) {   // adds the rows, reusing a blank one first; returns how many were added
        var n = 0;
        list.forEach(function (o) {
          var r = rowsEl().filter(blank)[0];
          if (!r) { form.querySelector(".repadd").click(); var all = rowsEl(); r = all[all.length - 1]; if (!r || !blank(r)) return; }
          fill(r, o); n++;
        });
        return n;
      }
      var sip = $("lk-sip");
      if (sip) sip.addEventListener("click", function () {
        var amt = TB.tax.parse($("sipamt").value, {}), d = $("sipdt").value;
        if (!valid(d)) { msg("Enter the date of the first instalment."); return; }
        var list = []; for (var k = 0; k < 12; k++) list.push({ sch: "elss", amt: amt || 0, dt: addMonths(d, k), lbl: "SIP" });
        var n = put(list); msg(n === 12 ? "Added 12 instalments. Each unlocks three years after its own date." : "Added " + n + " of 12: the list is full at 60 rows.");
      });
      var exp = $("lk-exp");
      if (exp) exp.addEventListener("click", function () {
        var v = T.read(form), list = T.list(v, "lk").filter(function (r) { return valid(r.dt); }).map(function (r) { return { sch: r.sch, amt: r.amt || 0, dt: r.dt, lbl: r.lbl || "" }; });
        var a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([JSON.stringify({ v: 1, rows: list }, null, 1)], { type: "application/json" }));
        a.download = "lock-in-list.json"; document.body.appendChild(a); a.click(); a.remove();
        msg(list.length + " rows downloaded. The file holds the labels you typed, so keep it private.");
      });
      var file = $("lk-file");
      if (file) file.addEventListener("change", function () {
        var f = file.files && file.files[0]; if (!f) return;
        var rd = new FileReader();
        rd.onload = function () {
          var o; try { o = JSON.parse(rd.result); } catch (e) { msg("That file is not a list from this page."); return; }
          var list = o && Array.isArray(o.rows) ? o.rows.filter(function (r) { return r && NAME[r.sch] && valid(r.dt); }).slice(0, 60)
            .map(function (r) { return { sch: r.sch, amt: Math.max(0, +r.amt || 0), dt: r.dt, lbl: String(r.lbl || "").slice(0, 40) }; }) : null;
          if (!list || !list.length) { msg("That file has no rows this page can use."); return; }
          var keys = {}; list.forEach(function (x, i) { keys["sch_" + (i + 1)] = x.sch; });
          T.setRows(keys); var rs = rowsEl(); list.forEach(function (x, i) { fill(rs[i], x); });
          msg("Loaded " + list.length + " rows, replacing the list above."); file.value = "";
        };
        rd.readAsText(f);
      });
      var b = document.createElement("button"); b.type = "button"; b.className = "lnk"; b.id = "lk-ics"; b.textContent = "Download calendar file (.ics)";
      var k = $("lk-exp"); if (k && k.parentNode) k.parentNode.insertBefore(b, k);
      b.addEventListener("click", function () {
        var r = ctx.last, text = r && r.items ? ics(r.items) : "";
        if (!text) { msg("Nothing is locked, so there is no calendar file to make."); return; }
        var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/calendar" }));
        a.download = "lock-in-unlock-dates.ics"; document.body.appendChild(a); a.click(); a.remove();
      });
    }
  });
})();

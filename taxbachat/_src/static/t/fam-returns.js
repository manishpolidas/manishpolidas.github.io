/* Family return filing tracker. Dates are for tax year 2026-27 and are copied from taxbachat/_src/tools/tax_calendar.py
   (ids itr12-ty2627, itr34-ty2627, itr-audit-ty2627, itr-tp-ty2627, belated-ty2627, revised-ty2627), with the calendar's own status:
   "set" = set by law or notice, "usual" = usual date, confirm on the portal. family_returns.py stops the build if the calendar moves.
   E-verify: within 30 days of filing (data/basics.py; portal FAQ cited on the page). Counting: the filing day is day 0, so filing on
   1 July gives 31 July as the last day. TB.fam.compute is pure: dates are "YYYY-MM-DD" strings and today is passed in. */
(function () {
  var T = TB.T, esc = TB.esc;
  var DUES = {
    sal: { iso: "2027-07-31", st: "set", who: "salary, pension or investments, no business" },
    biz: { iso: "2027-08-31", st: "usual", who: "business or profession, no audit" },
    aud: { iso: "2027-10-31", st: "usual", who: "audit case" },
    tp: { iso: "2027-11-30", st: "usual", who: "transfer pricing case" }
  };
  var BELATED = "2027-12-31", REVISED = "2028-03-31", VDAYS = 30;
  var LABEL = { set: "set by law or notice", usual: "usual date: confirm on the portal" };
  var STATNAME = { docs: "Documents pending", filed: "Filed, not e-verified", ever: "E-verified", proc: "Processed", refund: "Refund received", notice: "Notice received" };
  var CATNAME = { sal: "Salary, pension or investments", biz: "Business or profession, no audit", aud: "Audit case", tp: "Transfer pricing" };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 2000 && +m[1] <= 2100;
  };
  var days = function (iso) { var m = iso.split("-"); return Math.round(Date.UTC(+m[0], +m[1] - 1, +m[2]) / 864e5); };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var plus = function (iso, n) { var d = new Date((days(iso) + n) * 864e5); return d.getUTCFullYear() + "-" + p2(d.getUTCMonth() + 1) + "-" + p2(d.getUTCDate()); };
  // A PAN looks like five letters, four digits, one letter. Looked for anywhere in the text, spaces ignored.
  var panLike = function (s) { return /[A-Za-z]{5}\d{4}[A-Za-z]/.test(String(s || "").replace(/[\s-]/g, "")); };
  var aadhaarLike = function (s) { return /\d{12}/.test(String(s || "").replace(/[\s-]/g, "")); };

  // rows: [{nm, cat, frm, st, fd, nt}]; today "YYYY-MM-DD". Returns items sorted by the earliest pending deadline.
  function compute(rows, today) {
    var t0 = days(today), items = [];
    (rows || []).forEach(function (r, i) {
      if (!r || !DUES[r.cat] || !STATNAME[r.st]) return;
      var raw = String(r.nm || "").trim(), flag = panLike(raw) || aadhaarLike(raw);
      var d = DUES[r.cat], x = { i: i, name: flag ? "Person " + (i + 1) : raw || "Person " + (i + 1), nameWarn: flag, cat: r.cat, catName: CATNAME[r.cat],
        form: r.frm || "", st: r.st, statName: STATNAME[r.st], filed: valid(r.fd) ? r.fd : "", note: String(r.nt || "").trim(),
        due: d.iso, dueStatus: d.st, dueLabel: LABEL[d.st], dl: null, dlKind: "", left: null, action: "", late: false, notice: r.st === "notice", done: false, links: [] };
      if (r.st === "refund" || r.st === "proc") { x.done = true; x.action = "Done"; }
      else if (r.st === "ever") { x.action = "Nothing due from you now. The department processes the return; check the portal."; }
      else if (r.st === "notice") { x.action = "Read the notice and note its reply date"; x.links = ["notice-explainer"]; }
      else if (r.st === "docs") {
        if (t0 <= days(d.iso)) { x.dl = d.iso; x.dlKind = "file"; x.action = "File by " + fmt(d.iso); x.links = ["which-itr-form", "pre-filing-checklist"]; }
        else if (t0 <= days(BELATED)) { x.dl = BELATED; x.dlKind = "belated"; x.late = true; x.action = "Late: file a belated return by " + fmt(BELATED); x.links = ["late-filing-fee-calculator", "itr-filing-guide"]; }
        else { x.late = true; x.action = "The late-return date on this page has passed. See the filing guide"; x.links = ["itr-filing-guide"]; }
      } else {   // filed, not yet e-verified
        if (x.filed) {
          x.late = days(x.filed) > days(d.iso);
          var ev = plus(x.filed, VDAYS);
          if (days(ev) >= t0) { x.dl = ev; x.dlKind = "verify"; x.action = "E-verify by " + fmt(ev); }
          else x.action = "The 30 days to e-verify ended on " + fmt(ev) + ". See the filing guide";
          x.links = ["itr-filing-guide"];
          if (x.late) x.links.push("late-filing-fee-calculator");
        } else { x.action = "Enter the date you filed to see the e-verify date"; x.links = ["itr-filing-guide"]; }
      }
      if (x.filed && days(x.filed) > days(d.iso) && x.links.indexOf("late-filing-fee-calculator") < 0) { x.late = true; x.links.push("late-filing-fee-calculator"); }
      if (x.dl) x.left = days(x.dl) - t0;
      items.push(x);
    });
    items.sort(function (a, b) {
      var ra = a.dl ? 0 : a.notice ? 1 : a.done ? 3 : 2, rb = b.dl ? 0 : b.notice ? 1 : b.done ? 3 : 2;
      if (ra !== rb) return ra - rb;
      if (a.dl && b.dl && a.dl !== b.dl) return a.dl < b.dl ? -1 : 1;
      return a.i - b.i;
    });
    return { items: items, pending: items.filter(function (x) { return !!x.dl; }), warn: items.filter(function (x) { return x.nameWarn; }).length };
  }

  // Calendar file: one all-day event per pending deadline. Own UID, own wording (TB.icsText words events as "Last day").
  function ics(items) {
    var ev = items.filter(function (x) { return x.dl; }).map(function (x) {
      var what = x.dlKind === "verify" ? "E-verify the return" : x.dlKind === "belated" ? "File a belated return" : "File the return";
      var note = x.dlKind === "file" ? " (" + x.dueLabel + ")" : "";
      return { iso: x.dl, slug: "family-return-tracker", name: what + " for " + x.name,
        line: what + " for " + x.name + note + ", by the date this tracker shows. Confirm on the income tax portal." };
    });
    if (!ev.length) return "";
    var raw = TB.icsText(ev).replace(/\r\n /g, "").split("\r\n"), k = 0;
    return raw.map(function (l) {
      if (l.indexOf("UID:") === 0) l = "UID:famreturn-" + (++k) + "-" + /\d{8}/.exec(l)[0] + "@taxbachat";
      l = l.replace("SUMMARY:Last day: ", "SUMMARY:").replace(/ is due in a week/, " is due in a week").replace(/ is due tomorrow/, " is due tomorrow");
      return TB.icsFold(l);
    }).join("\r\n");
  }

  function todayISO() { var d = new Date(); return d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate()); }
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var LN = { "which-itr-form": "Which ITR form?", "pre-filing-checklist": "Pre-filing checklist", "itr-filing-guide": "Filing guide",
    "refund-estimator": "Refund estimator", "late-filing-fee-calculator": "Late filing fee calculator", "revised-return-checker": "Revised return checker",
    "notice-explainer": "Notice explainer" };

  function calc(v) {
    var yr = TB.year ? TB.year() : "2026-27";
    var rows = T.list(v, "fr").map(function (r) { return { nm: r.nm, cat: r.cat, frm: r.frm, st: r.st, fd: r.fd, nt: r.nt }; })
      .filter(function (r) { return String(r.nm || "").trim() || r.fd || (r.st && r.st !== "docs") || String(r.nt || "").trim(); });
    if (yr !== "2026-27") return { empty: true, emptySub: "Dates for 2026-27 only. Change the tax year at the top of the page to 2026-27 to use this tracker." };
    var R = compute(rows, todayISO());
    if (!R.items.length) return { empty: true, emptySub: "Add a name or initials and a status for each person." };
    var np = R.pending.length, first = R.pending[0];
    var verdict = np ? "<em>" + np + "</em> deadline" + (np > 1 ? "s" : "") + " pending" : "No dated deadline pending";
    var sub = first ? "Next: " + esc(first.name) + ". " + esc(first.action) + (first.left >= 0 ? " (" + first.left + " days left)." : " (" + (-first.left) + " days ago).")
      : "Nothing has a date from you right now.";
    var tr = R.items.map(function (x) {
      return { cls: x.late || (x.left !== null && x.left < 0) ? "hi" : "", cells: [esc(x.name) + (x.form ? " (" + esc(x.form === "other" ? "other form" : x.form) + ")" : ""), x.statName,
        fmt(x.due) + " (" + x.dueLabel + ")", x.dl ? fmt(x.dl) : "–", x.left === null ? "–" : x.left < 0 ? "Passed by " + (-x.left) : String(x.left), esc(x.action) + (x.late && x.st !== "docs" ? " Filed after the due date." : "")] };
    });
    var links = {}; R.items.forEach(function (x) { x.links.forEach(function (s) { links[s] = 1; }); });
    ["refund-estimator", "revised-return-checker"].forEach(function (s) { links[s] = 1; });
    var notes = ["Not linked to the income tax portal; you update the status yourself.",
      "Dates are for tax year 2026-27 from this site's tax calendar. A usual date is not law: confirm it on the portal.",
      "E-verify: within 30 days of filing, by Aadhaar OTP or net banking. The filing day is counted as day 0.",
      "See: " + Object.keys(links).map(function (s) { return a(s, LN[s]); }).join(", ") + "."];
    if (R.warn) notes.unshift("A name looked like a PAN or Aadhaar number, so it is shown as \"Person N\" and not kept. Use initials only.");
    if (R.items.some(function (x) { return x.late; })) notes.push("Filed after the due date? See the " + a("late-filing-fee-calculator", "late filing fee calculator") + ".");
    if (R.items.some(function (x) { return x.notice; })) notes.push("A notice has its own reply date on the notice. See the " + a("notice-explainer", "notice explainer") + ".");
    var csv = [["Person", "Category", "Form", "Status", "Filed", "Due date", "Date label", "Next deadline", "Days left", "Next step"]].concat(R.items.map(function (x) {
      return [x.name, x.catName, x.form, x.statName, x.filed, x.due, x.dueLabel, x.dl || "", x.left === null ? "" : x.left, x.action];
    }));
    return { verdict: verdict, sub: sub, table: { head: ["Person", "Status", "Due date", "Next deadline", "Days left", "Next step"], rows: tr, cls: "fr-t" },
      html: "", notes: notes, hint: "Information, not advice. Your list stays in this browser.", csv: csv, items: R.items,
      n: { total: R.items.length, pending: np },
      text: verdict.replace(/<[^>]+>/g, "") + ". " + sub.replace(/<[^>]+>/g, "") };
  }

  TB.fam = { compute: compute, ics: ics, panLike: panLike, plus: plus };

  TB.tool({
    calc: calc,
    init: function (ctx) {
      var form = ctx.form, $ = function (id) { return document.getElementById(id); }, msg = function (t) { var m = $("fr-msg"); if (m) m.textContent = t; };
      var setv = function (el, val) { if (!el) return; el.value = val; el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); };
      var rowsEl = function () { return [].slice.call(form.querySelectorAll(".reprow")); };
      var fieldOf = function (r, k) { return r.querySelector("[id^=\"" + k + "_\"]"); };
      // Never keep a PAN or Aadhaar number: clear the name box as soon as it looks like one.
      form.addEventListener("change", function (e) {
        var el = e.target;
        if (el && /^nm_/.test(el.id || "") && (panLike(el.value) || aadhaarLike(el.value))) { setv(el, ""); msg("That looked like a PAN or Aadhaar number, so it was cleared. Use a name or initials only."); }
      });
      var KEYS = ["nm", "cat", "frm", "st", "fd", "nt"];
      var exp = $("fr-exp");
      if (exp) exp.addEventListener("click", function () {
        var v = T.read(form), list = T.list(v, "fr").filter(function (r) { return r.nm || r.fd || r.nt; })
          .map(function (r) { return { nm: panLike(r.nm) ? "" : String(r.nm || ""), cat: r.cat, frm: r.frm || "", st: r.st, fd: valid(r.fd) ? r.fd : "", nt: String(r.nt || "") }; });
        var el = document.createElement("a");
        el.href = URL.createObjectURL(new Blob([JSON.stringify({ v: 1, year: "2026-27", rows: list }, null, 1)], { type: "application/json" }));
        el.download = "family-returns.json"; document.body.appendChild(el); el.click(); el.remove();
        msg(list.length + " rows downloaded. The file holds the names and notes you typed, so keep it private.");
      });
      var file = $("fr-file");
      if (file) file.addEventListener("change", function () {
        var f = file.files && file.files[0]; if (!f) return;
        var rd = new FileReader();
        rd.onload = function () {
          var o; try { o = JSON.parse(rd.result); } catch (e) { msg("That file is not a list from this page."); return; }
          var list = o && Array.isArray(o.rows) ? o.rows.filter(function (r) { return r && DUES[r.cat] && STATNAME[r.st]; }).slice(0, 30)
            .map(function (r) { return { nm: panLike(r.nm) || aadhaarLike(r.nm) ? "" : String(r.nm || "").slice(0, 40), cat: r.cat, frm: String(r.frm || "").slice(0, 10), st: r.st, fd: valid(r.fd) ? r.fd : "", nt: String(r.nt || "").slice(0, 80) }; }) : null;
          if (!list || !list.length) { msg("That file has no rows this page can use."); return; }
          var keys = {}; list.forEach(function (x, i) { keys["cat_" + (i + 1)] = x.cat; });
          T.setRows(keys); var rs = rowsEl();
          list.forEach(function (x, i) { KEYS.forEach(function (k) { setv(fieldOf(rs[i], k), x[k]); }); });
          msg("Loaded " + list.length + " rows, replacing the list above."); file.value = "";
        };
        rd.readAsText(f);
      });
      var b = document.createElement("button"); b.type = "button"; b.className = "lnk"; b.id = "fr-ics"; b.textContent = "Download calendar file (.ics)";
      var k = $("fr-exp"); if (k && k.parentNode) k.parentNode.insertBefore(b, k);
      b.addEventListener("click", function () {
        var r = ctx.last, text = r && r.items ? ics(r.items) : "";
        if (!text) { msg("Nothing has a pending date, so there is no calendar file to make."); return; }
        var el = document.createElement("a"); el.href = URL.createObjectURL(new Blob([text], { type: "text/calendar" }));
        el.download = "family-return-deadlines.ics"; document.body.appendChild(el); el.click(); el.remove();
      });
    }
  });
})();

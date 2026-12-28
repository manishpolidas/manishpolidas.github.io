/* Shared helpers for the leaving-a-job calculators: service length, and the extra tax a lump sum causes. */
(function () {
  var TB = window.TB;
  var L = (TB.leave = {});

  var DAY = 86400000;
  function parse(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) : null;
  }
  // Service between two dates, counting the last day too: 1 Jan 2020 to 31 Dec 2025 is exactly 6 years.
  // Returns {y, m, d, days} or null if a date is missing or the order is wrong.
  L.service = function (from, to) {
    var a = parse(from), b = parse(to);
    if (a == null || b == null || b < a) return null;
    var s = new Date(a), e = new Date(b + DAY);
    var y = e.getUTCFullYear() - s.getUTCFullYear(), m = e.getUTCMonth() - s.getUTCMonth(), d = e.getUTCDate() - s.getUTCDate();
    if (d < 0) { m -= 1; d += new Date(Date.UTC(e.getUTCFullYear(), e.getUTCMonth(), 0)).getUTCDate(); }
    if (m < 0) { y -= 1; m += 12; }
    return { y: y, m: m, d: d, days: Math.round((b + DAY - a) / DAY) };
  };
  // A part year counts as a full year only if it is more than six months.
  L.rounded = function (s) { return s.y + (s.m > 6 || (s.m === 6 && s.d > 0) ? 1 : 0); };
  // The same rules for service typed as years (4.9 = 4 years and about 11 months), as the planners take it: an employer
  // covered by the gratuity law counts a part year over six months as a full year (5.5 is exactly six months, so 5);
  // one not covered counts completed years only.
  L.yearsCounted = function (years, covered) {
    var x = Math.max(0, Math.round((+years || 0) * 1e6) / 1e6), y = Math.floor(x);
    return covered ? y + (x - y > 0.5 ? 1 : 0) : y;
  };
  // Service as years with a fraction (5 years 6 months = 5.5), for the leave limit of 30 days for each year of service.
  L.decimal = function (s) { return s.y + s.m / 12 + s.d / 365; };
  L.words = function (s) {
    var p = [];
    if (s.y) p.push(s.y + (s.y === 1 ? " year" : " years"));
    if (s.m) p.push(s.m + (s.m === 1 ? " month" : " months"));
    if (s.d) p.push(s.d + (s.d === 1 ? " day" : " days"));
    return p.length ? p.join(", ") : "less than a day";
  };
  L.fmtDate = function (t) {
    var M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    var d = new Date(t);
    return d.getUTCDate() + " " + M[d.getUTCMonth()] + " " + d.getUTCFullYear();
  };
  // The date n working days after a date (Saturdays and Sundays skipped; holidays are not known).
  L.addWorking = function (iso, n) {
    var t = parse(iso);
    if (t == null) return null;
    while (n > 0) { t += DAY; var w = new Date(t).getUTCDay(); if (w !== 0 && w !== 6) n--; }
    return t;
  };

  // Leave encashed on retirement or resignation, private employer (section 10(10AA), now section 19): the tax-free part is the
  // lowest of four limits. o: recv (cash received), days (leave at credit, 0 if not known), avg (average monthly salary),
  // years (service, decimals allowed), perYear (leave given each year; the law counts at most 30), availed (days taken or
  // encashed earlier), prior (tax-free leave encashment used earlier in the career).
  var LEAVE_CAP = 2500000;
  // Career limits on the tax-free part on leaving a job: gratuity (also the legal ceiling for an employer covered by the
  // gratuity law) and leave encashment from a private employer. Ask (ask-core.js) reads these too.
  L.CAP = { gratuity: 2000000, leave: LEAVE_CAP };
  L.leaveLimits = function (o) {
    var days = o.days || 0, avg = o.avg || 0;
    var perYear = Math.min(o.perYear || 30, 30);
    var maxDays = Math.max(0, perYear * (o.years || 0) - (o.availed || 0));
    var allowedDays = Math.min(days, maxDays);
    var lim = {
      cash: o.recv || 0,
      cap: Math.max(0, LEAVE_CAP - (o.prior || 0)),
      ten: 10 * avg,
      due: days ? allowedDays / 30 * avg : Infinity
    };
    var exempt = Math.min(lim.cash, lim.cap, lim.ten, lim.due);
    return { lim: lim, exempt: exempt, low: Object.keys(lim).filter(function (k) { return lim[k] === exempt; })[0],
      perYear: perYear, maxDays: maxDays, allowedDays: allowedDays };
  };

  // Tax for 2026-27 on salary v.sal (plus other income v.oth), with and without an extra lump sum taxed as salary.
  // v.regime, v.age and v.ded (old regime deductions) come from the form. The form says the deductions are ignored in
  // the new regime, so they go in as dedOld only (TB.tax.compute takes a plain `ded` in both regimes).
  L.extraTax = function (v, extra) {
    var o = { regime: v.regime === "old" ? "old" : "new", age: v.age, salary: v.sal || 0, other: v.oth || 0, dedOld: v.ded || 0, dedNew: 0 };
    var a = TB.tax.compute(o);
    var b = TB.tax.compute(Object.assign({}, o, { salary: o.salary + Math.max(0, extra) }));
    return { without: a, withIt: b, tax: b.total - a.total };
  };

  // ---- BEGIN round-104 H4, H11, H16: the shorter forms (tools/leaving.py). Nothing here changes a figure.
  // need: ids of boxes this answer asks for; the fold around one opens when the answer starts to ask for it, and can be shut again.
  // tip: words for the line under the tax fold, shown while the salary box is blank ("" hides it). English on every page.
  var asked = {};
  L.ease = function (need, tip) {
    var now = {}, p = document.getElementById("lv-sal");
    need.forEach(function (id) {
      var e = document.getElementById(id), d = e && e.closest("details");
      now[id] = 1;
      if (d && !asked[id]) d.open = true;
    });
    asked = now;
    if (p) { p.hidden = !tip; p.textContent = tip || ""; }
  };
  // ---- END round-104
})();

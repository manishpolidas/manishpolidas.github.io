/* Shared sums for the crypto, ESOP, RSU and foreign-shares calculators (global_equity.py), tax year 2026-27.

   TB.gle.pos(x)                      a number, never below zero
   TB.gle.date(s)                     "YYYY-MM-DD" -> Date (UTC), or null
   TB.gle.addMonths(d, n)             the same day n months later
   TB.gle.iso(d), TB.gle.words(iso)   Date -> "2027-03-31"; "2027-03-31" -> "31 March 2027"
   TB.gle.fy(iso)                     the tax year a date falls in: "2026-27"
   TB.gle.longTerm(from, to, months)  held for more than `months` months?
   TB.gle.base(v)                     the person's other income, as TB.tax.compute takes it
   TB.gle.tax(b, add, year)           tax with the extra income in `add` (salary, stcg111a, ltcg112a, ltcg112, other, div,
                                      vda); a perquisite goes in `salary`, so the standard deduction applies to it
   TB.gle.extra(b, add, year)         the tax those extras add to the base
   TB.gle.ftcDiv(b, add, div, ftax, year)  credit for foreign tax on a dividend: TB.tax.ftc with `add` and the dividend
   Tax itself is never worked out here: TB.tax.compute does it. */
(function () {
  var T = TB.T;
  var G = (TB.gle = {});
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  G.pos = function (x) { return Math.max(0, +x || 0); };
  G.date = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    if (!m) return null;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return isNaN(d) ? null : d;
  };
  G.addMonths = function (d, n) {
    var y = d.getUTCFullYear(), m = d.getUTCMonth() + n, day = d.getUTCDate();
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return new Date(Date.UTC(y, m, Math.min(day, last)));
  };
  G.addDays = function (d, n) { return new Date(d.getTime() + n * 864e5); };
  G.iso = function (d) { return d.toISOString().slice(0, 10); };
  G.words = function (iso) { return +iso.slice(8) + " " + MONTHS[+iso.slice(5, 7) - 1] + " " + iso.slice(0, 4); };
  G.fy = function (iso) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7), s = m >= 4 ? y : y - 1;
    return s + "-" + String((s + 1) % 100).padStart(2, "0");
  };
  // The engine knows 2023-24 to 2026-27; any other year is worked at the 2026-27 slabs.
  G.engineYear = function (fy) { return /^(2023-24|2024-25|2025-26|2026-27)$/.test(fy) ? fy : "2026-27"; };
  G.longTerm = function (from, to, months) { return to > G.addMonths(from, months); };
  // The first day on which a sale is long-term.
  G.ltFrom = function (from, months) { return G.addDays(G.addMonths(from, months), 1); };

  G.base = function (v) {
    return { regime: v.regime === "old" ? "old" : "new", age: G.pos(v.age), resident: true,
      salary: G.pos(v.salary), other: G.pos(v.other), ded: G.pos(v.ded) };
  };
  G.input = function (b, add, year) {
    add = add || {};
    var o = { regime: b.regime, year: G.engineYear(year || "2026-27"), age: b.age, resident: true, salary: b.salary + G.pos(add.salary),
      other: b.other + G.pos(add.other), div: G.pos(add.div), stcg111a: G.pos(add.stcg111a), ltcg112a: G.pos(add.ltcg112a),
      ltcg112: G.pos(add.ltcg112), vda: G.pos(add.vda) };
    if (b.regime === "old") o.dedOld = b.ded;
    return o;
  };
  G.tax = function (b, add, year) { return TB.tax.compute(G.input(b, add, year)); };
  // The foreign tax credit on dividends (Rule 76(7)(a)), the same sum as foreign-tax-credit-calculator: the dividend is
  // added to `add`, and its Indian tax is the average rate on income at slab rates times the dividend (TB.tax.ftc).
  G.ftcDiv = function (b, add, div, ftax, year) {
    var r = TB.tax.ftc(G.input(b, Object.assign({}, add, { div: G.pos(add && add.div) + div }), year), [{ kind: "slab", amt: div, ftax: ftax }]);
    return { india: r.rows[0].india, credit: r.credit, avg: r.avg * r.squeeze };
  };
  G.extra = function (b, add, year) { return G.tax(b, add, year).total - G.tax(b, {}, year).total; };
  G.marginal = function (b, year, step) {
    var o = { regime: b.regime, year: G.engineYear(year || "2026-27"), age: b.age, resident: true, salary: b.salary, other: b.other };
    if (b.regime === "old") o.dedOld = b.ded;
    return TB.tax.marginal(o, step || 10000);
  };
  // ---- BEGIN round-96 F40, F22: show only what an answer needs. <div class="ge-if" data-if="a|b"> shows for those answers, or
  // when a box inside already holds something, so a figure from a link or a saved visit is never counted out of sight.
  // A fold inside opens when the answer changes to one that asks for it (list in `open`).
  G.only = function (ans, open) {
    var form = document.getElementById("tf"), box = "input,select,textarea,.seg[data-seg]";
    function typed(el) {
      if (el.type === "checkbox") return el.checked !== el.defaultChecked;
      if (el.tagName === "SELECT") { var o = el.querySelector("option[selected]") || el.options[0]; return !!o && el.value !== o.value; }
      if (el.classList.contains("seg")) { var d = el.querySelector("[data-default]") || el.querySelector("button"); return !!d && d.getAttribute("aria-pressed") !== "true"; }
      return el.value !== el.defaultValue;
    }
    form.querySelectorAll(".ge-if").forEach(function (d) {
      d.hidden = d.getAttribute("data-if").split("|").indexOf(ans) < 0 && ![].some.call(d.querySelectorAll(box), typed);
    });
    if (G.was !== ans) (open[ans] || []).forEach(function (id) { var e = document.getElementById(id), x = e && e.closest("details"); if (x) x.open = true; });
    G.was = ans;
  };
  // ---- END round-96
  G.M = function (n) { return T.money(Math.round(n)); };
  G.usd = function (n, cur) { return (cur || "$") + Number(n).toLocaleString("en-US", { maximumFractionDigits: 2 }); };

  // A calendar file of one-day events with reminders, made in the browser. TB.ics words every event "Last day: ...",
  // which is wrong for vesting dates, so this builds its own.
  G.ics = function (events, filename) {
    var esc = function (s) { return String(s).replace(/[\\,;]/g, "\\$&").replace(/\n/g, "\\n"); };
    var stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//EN", "CALSCALE:GREGORIAN"];
    events.forEach(function (e, i) {
      var d = e.iso.replace(/-/g, ""), n = G.iso(G.addDays(G.date(e.iso), 1)).replace(/-/g, "");
      L.push("BEGIN:VEVENT", "UID:" + e.slug + "-" + d + "-" + i + "@taxbachat", "DTSTAMP:" + stamp,
        "DTSTART;VALUE=DATE:" + d, "DTEND;VALUE=DATE:" + n, "SUMMARY:" + esc(e.name), "DESCRIPTION:" + esc(e.line),
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e.name + " is in a week"), "TRIGGER:-P7D", "END:VALARM",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e.name + " is tomorrow"), "TRIGGER:-P1D", "END:VALARM", "END:VEVENT");
    });
    L.push("END:VCALENDAR");
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([L.map(TB.icsFold).join("\r\n") + "\r\n"], { type: "text/calendar" }));
    a.download = filename || "taxbachat.ics";
    document.body.appendChild(a);
    a.click();
    a.remove();
  };
})();

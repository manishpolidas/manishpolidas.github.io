/* GST return calendar for tax year 2026-27 (returns for April 2026 to March 2027), filtered by taxpayer type and state:
   the next three due dates, the whole year under a closed line, and one calendar file. Dates are the ones in the CGST Rules; an extension notified
   for a particular month is not known to this page. */
(function () {
  var T = TB.T, G = TB.gstb;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var G1 = ["CT", "MP", "GJ", "MH", "KA", "GA", "KL", "TN", "TG", "AP", "DH", "PY", "AN", "LD"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var iso = function (y, mo, d) { return y + "-" + p2(mo) + "-" + p2(d); };
  var words = function (s) { var a = s.split("-"); return +a[2] + " " + MON[+a[1] - 1] + " " + a[0]; };
  var short = function (s) { var a = s.split("-"); return +a[2] + "\u00a0" + MON[+a[1] - 1].slice(0, 3) + "\u00a0" + a[0]; };
  var today = function () { var d = new Date(Date.now() + 5.5 * 36e5); return d.toISOString().slice(0, 10); };
  var days = function (a, b) { return Math.round((Date.parse(b + "T00:00:00Z") - Date.parse(a + "T00:00:00Z")) / 864e5); };
  // The month after (y, m) as [year, month 1-12].
  var nxt = function (y, mo) { return mo === 12 ? [y + 1, 1] : [y, mo + 1]; };

  function build(v, grp) {
    var ev = [], k = v.kind, big = v.size === "big";
    var add = function (y, mo, d, form, what, period, slug) { ev.push({ iso: iso(y, mo, d), form: form, what: what, period: period, slug: slug }); };
    for (var i = 0; i < 12; i++) {
      var y = 2026 + (i + 3 > 11 ? 1 : 0), mo = ((i + 3) % 12) + 1, n = nxt(y, mo), per = MON[mo - 1] + " " + y;
      var q = (mo === 6 || mo === 9 || mo === 12 || mo === 3), qp = MON[mo - 3] + " to " + MON[mo - 1] + " " + y;
      if (k === "reg") {
        add(n[0], n[1], 11, "GSTR-1", "Sales and other outward supplies", per);
        add(n[0], n[1], 20, "GSTR-3B", "Summary return and payment of tax", per);
      } else if (k === "qrmp") {
        if (q) {
          add(n[0], n[1], 13, "GSTR-1", "Quarterly return of outward supplies", qp);
          add(n[0], n[1], grp === 1 ? 22 : 24, "GSTR-3B", "Quarterly summary return and payment", qp);
        } else {
          add(n[0], n[1], 13, "IFF", "Optional invoice furnishing facility (B2B sales) for month " + (mo % 3 === 1 ? 1 : 2) + " of the quarter", per);
          add(n[0], n[1], 25, "PMT-06", "Pay the tax for the month in cash or by credit (fixed sum or self-assessed method)", per);
        }
      } else if (k === "comp") {
        if (q) add(n[0], n[1], 18, "CMP-08", "Quarterly statement and payment of tax at the composition rate", qp);
      } else if (k === "tds") add(n[0], n[1], 10, "GSTR-7", "Return for tax deducted at source (government and notified bodies)", per);
      else if (k === "ecom") add(n[0], n[1], 10, "GSTR-8", "Return for tax collected at source by an e-commerce operator", per);
      else if (k === "nonres") add(n[0], n[1], 20, "GSTR-5", "Return of a non-resident taxable person", per);
      else if (k === "isd") add(n[0], n[1], 13, "GSTR-6", "Return of an input service distributor", per);
      if (v.jw && (k === "reg" || k === "qrmp") && q) {
        if (big || mo === 9 || mo === 3) add(n[0], n[1], 25, "ITC-04", "Goods sent for job work and received back" + (big ? "" : ", half-yearly"), big ? qp : (mo === 9 ? "April to September " + y : "October " + (y - 1 + (mo === 3 ? 0 : 0)) + " to March " + y), "itc04");
      }
    }
    if (k === "comp") add(2026, 6, 30, "GSTR-4", "Annual return of a composition taxpayer for 2025-26", "Year 2025-26"), add(2027, 6, 30, "GSTR-4", "Annual return of a composition taxpayer for 2026-27", "Year 2026-27");
    if (k === "reg" || k === "qrmp") {
      add(2026, 12, 31, "GSTR-9", "Annual return for 2025-26 (optional up to ₹2 crore turnover)", "Year 2025-26");
      if (big) add(2026, 12, 31, "GSTR-9C", "Reconciliation statement for 2025-26 (turnover above ₹5 crore)", "Year 2025-26");
    }
    ev.sort(function (a, b) { return a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : a.form < b.form ? -1 : 1; });
    return ev;
  }

  TB.tool({
    init: function (ctx) {
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-gstx-ics]");
        if (b && ctx.last && ctx.last.ics && ctx.last.ics.length) TB.ics(ctx.last.ics, "gst-due-dates-2026-27.ics");
      });
    },
    calc: function (v) {
      var k = v.kind || "reg", grp = G1.indexOf(v.state) >= 0 ? 1 : 2;
      if (k === "qrmp" && v.size === "big") return { empty: true, emptySub: "Quarterly filing (QRMP) is only for turnover up to ₹5 crore. Choose the regular monthly return, or change the turnover." };
      if (k === "qrmp" && !v.state) return { empty: true, emptySub: "Pick your state: the quarterly GSTR-3B is due on the 22nd or the 24th depending on it." };
      var now = /^\d{4}-\d\d-\d\d$/.test(v.asof || "") ? v.asof : today(), ev = build(v, grp), nextI = -1;
      ev.forEach(function (e, i) { e.left = days(now, e.iso); if (nextI < 0 && e.left >= 0) nextI = i; });
      var rows = ev.map(function (e, i) {
        return { cls: i === nextI ? "hi" : e.left < 0 ? "mu" : "", cells: [words(e.iso), e.form, e.period, e.left < 0 ? "Passed" : e.left === 0 ? "Today" : e.left + (e.left === 1 ? " day" : " days")] };
      });
      // round-96 F38: the table holds the next three days something is due (two returns can share a day).
      var on3 = [], soon = [];
      ev.forEach(function (e, i) {
        if (e.left < 0) return;
        if (on3.indexOf(e.iso) < 0) { if (on3.length === 3) return; on3.push(e.iso); }
        soon.push({ cls: rows[i].cls, cells: [short(e.iso), e.form, e.period, rows[i].cells[3]] });
      });
      var head = ["Due date", "Return", "For", "From " + words(now)];
      var nx = nextI >= 0 ? ev[nextI] : null, same = nx ? ev.filter(function (e) { return e.iso === nx.iso; }) : [];
      var ics = ev.filter(function (e) { return e.left >= 0; }).map(function (e) {
        return { iso: e.iso, slug: "gst-due-dates", name: e.form + " for " + e.period, line: e.what + "." };
      });
      var verdict = nx ? "Next due: <em>" + same.map(function (e) { return e.form; }).join(" and ") + "</em> on " + words(nx.iso) :
        "No more dates in the 2026-27 calendar after " + words(now);
      var sub = nx ? (nx.left === 0 ? "That is today." : nx.left === 1 ? "That is tomorrow." : "That is " + nx.left + " days away.") +
        " Late filing costs a fee for every day and 18% a year interest on tax paid late." : "";
      if (same.some(function (e) { return e.form === "GSTR-9"; }) && v.size !== "big") sub += " GSTR-9 is optional up to ₹2 crore turnover.";
      if (same.some(function (e) { return e.form === "IFF"; })) sub += " IFF is optional.";
      var q2 = k === "qrmp" ? "Quarterly GSTR-3B for your state falls on the " + (grp === 1 ? "22nd" : "24th") + " (" + (grp === 1 ? "group 1" : "group 2") + " states)." : "";
      return {
        verdict: verdict, sub: sub + (q2 ? " " + q2 : ""),
        table: soon.length ? { head: ["Due date", "Return", "For", "Left"], rows: soon } : null,
        html: (ics.length ? '<p><button type="button" class="btn" data-gstx-ics="1">Add ' + (ics.length === 1 ? "this date" : "all " + ics.length + " dates") + ' to my calendar</button></p>' : "") +
          '<details class="opt2"><summary>All ' + ev.length + " dates for 2026-27</summary>" + T.table({ head: head, rows: rows }) + "</details>",
        notes: ["Dates are the statutory ones. If a due date is a holiday the portal doesn’t move it by itself, so file before it. The government sometimes extends a date for a month by notification; check the GST portal news before relying on a late date."],
        ics: ics,
        n: { count: ev.length, left: nx ? nx.left : -1, group: grp, next: nx ? nx.iso : "", shown: on3.length, third: on3[on3.length - 1] || "", first: ev.length ? ev[0].iso : "", last: ev.length ? ev[ev.length - 1].iso : "" },
        csv: [["Due date", "Return", "For", "What"]].concat(ev.map(function (e) { return [e.iso, e.form, e.period, e.what]; })),
        share: nx ? "My next GST due date: " + nx.form + " on " + words(nx.iso) + "." : ""
      };
    },
    render: function (r, v, ctx) {
      [].forEach.call(ctx.form.querySelectorAll("[data-gst-for]"), function (el) {
        el.hidden = (" " + el.getAttribute("data-gst-for") + " ").indexOf(" " + (v.kind || "reg") + " ") < 0;
      });
    }
  });
})();

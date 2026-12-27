/* TDS and TCS certificates a deductor must give (tools/tds_cert_issue.py). Income-tax Rules, 2026, rules 215(1) and 219(4), (5); daily penalty
   section 465(2)(g), (3)(b) of the Income-tax Act, 2025. The kinds, forms and daily amount come from the page data. Nothing is saved. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, SLUG = "tds-certificate-issue-planner", DAY = 864e5, START = Date.UTC(2026, 3, 1);
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function pd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]);
    return iso(t) === m[0] ? t : null;
  }
  function iso(t) { return new Date(t).toISOString().slice(0, 10); }
  function words(t) { var d = new Date(t); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); }
  function days(n) { return n + (n === 1 ? " day" : " days"); }
  function certs(n) { return n + (n === 1 ? " certificate" : " certificates"); }

  // The period a deduction falls in, the date its statement is due and the date the certificate is due.
  function period(t, per) {
    var d = new Date(t), y = d.getUTCFullYear(), m = d.getUTCMonth(), ys = m >= 3 ? y : y - 1;
    if (per === "month") { var st = Date.UTC(y, m + 1, 0) + 30 * DAY; return { label: MON[m] + " " + y, st: st, due: st + 15 * DAY }; }
    var q = Math.floor((m + 9) % 12 / 3), sd = [Date.UTC(ys, 6, 31), Date.UTC(ys, 9, 31), Date.UTC(ys + 1, 0, 31), Date.UTC(ys + 1, 4, 31)];
    if (per === "year") return { label: "Tax year " + ys + "-" + String(ys + 1).slice(2), st: sd[3], due: Date.UTC(ys + 1, 5, 15) };
    return { label: ["April to June ", "July to September ", "October to December ", "January to March "][q] + (q === 3 ? ys + 1 : ys), st: sd[q], due: sd[q] + 15 * DAY };
  }

  function calc(v) {
    var D = T.data(), now = pd(v.asof) || pd(v._today || TB.todayIST()), by = {}, L = [], old = 0, future = 0, bad = 0;
    T.list(v, "ci").forEach(function (r, i) {
      var t = pd(r.dd), k = D.kinds[r.kd] ? r.kd : "oth", K = D.kinds[k], g = pd(r.gv);
      if (t === null) return;
      if (t < START) { old++; return; }
      if (t > now) { future++; return; }
      if (g !== null && (g < t || g > now)) { bad++; g = null; }
      var nm = String(r.nm || "").trim();
      if (/[A-Za-z]{5}\d{4}[A-Za-z]|\d{12}/.test(nm.replace(/[\s-]/g, ""))) nm = "";
      var p = period(t, K.per), key = [nm ? nm.toLowerCase() : "#" + i, K.form, K.per === "month" ? k : "", p.label].join("|");
      var c = by[key];
      if (!c) { c = by[key] = { nm: nm || "Person " + (i + 1), kind: K.name, form: K.form, per: p.label, due: p.due, st: p.st, tax: 0, blank: 0, given: 0, open: 0 }; L.push(c); }
      var x = r.tx > 0 && r.tx <= 1e12 ? Math.round(r.tx) : 0;
      c.tax += x; if (!x) c.blank++;
      if (g === null) c.open++; else c.given = Math.max(c.given, g);
    });
    if (!L.length) {
      return { empty: true, emptySub: old ? "Enter a deduction from 1 April 2026. Earlier ones are under the 1961 Act." :
        future ? "Enter a deduction made on or before the date you are checking." : "Enter the date you deducted or collected the tax." };
    }
    L.sort(function (a, b) { return a.due - b.due || (a.nm < b.nm ? -1 : 1); });
    var n = { certs: L.length, late: 0, ahead: 0, given: 0, pen: 0 }, noTax = 0, dates = {}, next = null;
    L.forEach(function (c) {
      c.done = !c.open;
      c.late = Math.max(0, Math.round(((c.done ? c.given : now) - c.due) / DAY));
      c.pen = c.late && !c.blank ? Math.min(c.late * D.day, c.tax) : 0;
      if (c.late && c.blank) noTax++;
      n.pen += c.pen;
      if (c.done) n.given++; else if (c.late) n.late++;
      else { n.ahead++; if (!next) next = c; (dates[iso(c.due)] = dates[iso(c.due)] || []).push(c); }
      c.status = c.done ? (c.late ? "Given " + days(c.late) + " late" : "Given on time") : c.late ? days(c.late) + " late" : c.due === now ? "Due today" : "To give";
    });
    if (next) n.next = +iso(next.due).replace(/-/g, "");

    var o = { n: n, notes: [] };
    o.verdict = n.late ? "<em>" + certs(n.late) + "</em> overdue" : next ? "Next certificate due by <em>" + words(next.due) + "</em>" : "All certificates <em>given</em>";
    o.sub = n.late ? "Issue " + (n.late === 1 ? "it" : "them") + " now: the possible penalty grows by " + M(D.day) + " a day for each, up to the tax on it." :
      next ? "Form " + next.form + " to " + esc(next.nm) + ", for " + next.per.replace("Tax", "tax") + "." : "Keep proof of the date you gave each one.";
    o.rows = [["Certificates in all", String(n.certs)], ["Overdue", String(n.late)], ["Still to give, in time", String(n.ahead)], ["Given", String(n.given)],
      ["Most the penalty can be so far", M(n.pen) + (noTax ? ", plus " + certs(noTax) + " with no tax entered" : "")]];
    o.table = { head: ["Give to", "Certificate", "Last date", "Status", "Most the penalty can be"], rows: L.map(function (c) {
      return { cls: !c.done && c.late ? "hi" : "", cells: [esc(c.nm) + " (" + c.kind + ")", "Form " + c.form + ", " + c.per.replace("Tax", "tax"), words(c.due), c.status,
        c.late ? (c.blank ? "Enter the tax" : M(c.pen)) : "None"] };
    }) };
    var ds = Object.keys(dates).sort();
    if (ds.length) {
      o.html = "<p><b>Add to your calendar</b></p><p>" + ds.map(function (d) {
        var ev = { iso: d, slug: SLUG, name: "Give TDS or TCS certificates: " + dates[d].map(function (c) { return "Form " + c.form + " to " + c.nm; }).join(", "),
          line: "Download each one from the TDS portal and give it by this date." };
        return '<button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(ev)) + '" data-file="tds-certificates-' + d + '.ics">' + words(pd(d)) + "</button>";
      }).join(" ") + "</p>";
    }
    if (n.pen) o.notes.push("The penalty is not automatic, and none is due if you prove a reasonable cause. The figure is a ceiling.");
    if (L.some(function (c) { return c.open && c.given; })) o.notes.push("Some deductions on one certificate have a given date and some do not. That certificate is treated as not given.");
    if (old) o.notes.push("Deductions before 1 April 2026 are left out. They are under the 1961 Act.");
    if (future) o.notes.push("Deductions after the date you are checking are left out.");
    if (bad) o.notes.push("A given date before the deduction, or after the date you are checking, was ignored.");
    var todo = [];
    if (n.late || n.ahead) {
      todo.push("File the statement for the period first. The certificate is built from it.", "Download the certificate from the TDS portal, and check the PAN and the tax on it.",
        "Send it, and keep proof of the date.");
    } else todo.push("Keep the emails or receipts that show when each was given.");
    if (n.late) todo.push("Write down why it is late, with proof, in case you are asked.");
    o.next = "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>";
    o.csv = [["Give to", "On", "Form", "Period", "Last date", "Status", "Tax", "Most the penalty can be"]].concat(L.map(function (c) {
      return [c.nm, c.kind, "Form " + c.form, c.per, iso(c.due), c.status, c.tax, c.pen];
    }));
    o.text = certs(n.certs) + " to give: " + n.given + " given, " + n.late + " overdue, " + n.ahead + " still in time.";
    return o;
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

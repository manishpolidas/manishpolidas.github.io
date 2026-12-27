/* TDS certificate tracker: due dates of Form No. 130 / 131 / 133 for each deductor and quarter (rules 215 and 219 of
   the Income-tax Rules, 2026), what is overdue on a date, a request note and .ics reminders. Labels come from
   tools/tds_cert_tracker.py through TB.T.data(). No network calls; inputs are not saved; typed names are escaped. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var QN = ["April to June", "July to September", "October to December", "January to March"];
  function words(iso) {
    var p = iso.split("-"), M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    return +p[2] + " " + M[+p[1] - 1] + " " + p[0];
  }
  // Due dates for tax year y (start year): statements 31 Jul / 31 Oct / 31 Jan / 31 May (rule 219(4)), +15 days.
  function qdue(y) { return [y + "-08-15", y + "-11-15", (y + 1) + "-02-15", (y + 1) + "-06-15"]; }

  function calc(v) {
    var ty = /^\d{4}-\d{2}$/.test(v.ty || "") ? v.ty : "2026-27", y = +ty.slice(0, 4);
    var asof = /^\d{4}-\d{2}-\d{2}$/.test(v.asof || "") ? v.asof : TB.todayIST();
    var items = [], who = [];
    for (var i = 1; i <= D.n; i++) {
      var k = v["k" + i];
      if (!D.form[k]) continue;
      var nm = String(v["n" + i] || "").trim() || "Deductor " + i, got = Math.max(0, Math.min(4, +v["g" + i] || 0));
      who.push(nm);
      if (k === "sal") items.push({ who: nm, form: D.form[k], per: "Tax year " + ty, due: (y + 1) + "-06-15", have: got > 0 });
      else qdue(y).forEach(function (d, q) { items.push({ who: nm, form: D.form[k], per: QN[q] + " (Q" + (q + 1) + ")", due: d, have: q < got }); });
    }
    if (!items.length) return { empty: true, emptySub: "Add a deductor: pick who they are and the certificate they send." };
    var over = [], soon = [], have = 0;
    items.forEach(function (it) {
      if (it.have) { it.st = "Received"; have++; }
      else if (it.due < asof) { it.st = "Overdue since " + words(it.due); over.push(it); }
      else { it.st = "Due by " + words(it.due); soon.push(it); }
    });
    soon.sort(function (a, b) { return a.due < b.due ? -1 : a.due > b.due ? 1 : 0; });
    var n = { items: items.length, have: have, overdue: over.length, upcoming: soon.length, next: soon.length ? soon[0].due : "" };
    var o = { n: n };
    o.verdict = over.length ? "<em>" + over.length + "</em> certificate" + (over.length > 1 ? "s" : "") + " overdue" : "Nothing overdue";
    o.sub = (over.length ? "Ask for them with the note below. " : "") +
      (soon.length ? "Next due: " + soon[0].form + " from " + esc(soon[0].who) + " by " + words(soon[0].due) + "." : "No more certificates due for " + ty + ".");
    o.rows = [["Certificates for " + ty, String(items.length)], ["Received", String(have)], ["Overdue on " + words(asof), String(over.length)], ["Not due yet", String(soon.length)]];

    var tb = '<table class="tc-t"><thead><tr><th>Deductor</th><th>Certificate</th><th>Period</th><th>Status</th></tr></thead><tbody>' +
      items.map(function (it) {
        return "<tr><td>" + esc(it.who) + "</td><td>" + it.form + "</td><td>" + it.per + '</td><td' + (it.st.indexOf("Overdue") === 0 ? ' class="tc-o"' : "") + ">" + it.st + "</td></tr>";
      }).join("") + "</tbody></table>";
    var h = tb, me = String(v.you || "").trim() || "[your name]";
    // One request note per deductor with something overdue.
    var by = {};
    over.forEach(function (it) { (by[it.who] = by[it.who] || []).push(it); });
    Object.keys(by).forEach(function (w, j) {
      var L = "Dear " + w + ",\n\nSubject: Request for TDS/TCS certificate(s) for tax year " + ty + "\n\nI have not yet received:\n" +
        by[w].map(function (it) { return "- " + it.form + " for " + it.per + ", due by " + words(it.due); }).join("\n") +
        "\n\nThe certificate is to be issued within the time prescribed in rule 215 of the Income-tax Rules, 2026 (section 395(4) of the Income-tax Act, 2025). Please send it, or tell me if the statement for the period has not been filed yet.\n\nThank you,\n" + me;
      var id = "tc-m" + j;
      h += "<p><b>Request to " + esc(w) + "</b></p><textarea id=\"" + id + "\" class=\"tc-m\" readonly>" + esc(L) + "</textarea>" +
        '<p class="tc-k"><button type="button" class="btn ghost small" data-copy-from="' + id + '">Copy</button></p>';
    });
    // Reminders: one per due date still ahead, the day after it is due.
    var dates = {};
    soon.forEach(function (it) { (dates[it.due] = dates[it.due] || []).push(it.form + " from " + it.who); });
    var ds = Object.keys(dates).sort();
    if (ds.length) {
      h += "<p><b>Reminders</b>: " + ds.map(function (d, j) {
        var ev = { iso: d, slug: "tds-certificate-tracker", name: "TDS certificates due: " + dates[d].join(", "), line: "Check you have them; if not, send a request (TDS certificate tracker)." };
        return '<button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(ev)) + '" data-file="tds-certificate-' + (j + 1) + '.ics">Add ' + words(d) + "</button>";
      }).join(" ") + "</p>";
    }
    o.html = h;
    var nx = [];
    if (over.length) nx.push("Check Form 26AS and the AIS first: if the TDS is there, you can file with those figures while you wait.");
    if (over.length) nx.push("Send the note. If the TDS is missing from Form 26AS too, use the Missing TDS chaser.");
    nx.push("Match each certificate with Form 26AS before you file.");
    o.next = '<div class="nx"><p><b>Next steps</b></p><ul class="tc-l">' + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    o.share = over.length + " TDS certificate(s) overdue for " + ty;
    return o;
  }
  TB.calc["tds-certificate-tracker"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "tds-certificate-tracker") TB.tool({ calc: calc });
})();

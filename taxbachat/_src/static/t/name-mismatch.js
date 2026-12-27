/* Name mismatch checker: compares name, date of birth and father's name across PAN, Aadhaar, bank, EPF and Form 16,
   letter by letter (longest common subsequence), classifies each difference and suggests which record to fix first.
   Document list from tools/name_mismatch.py through TB.T.data(). No network calls; nothing saved (data-nosave);
   every typed letter is escaped before it is shown. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var MON = { JAN: 1, FEB: 2, MAR: 3, APR: 4, MAY: 5, JUN: 6, JUL: 7, AUG: 8, SEP: 9, OCT: 10, NOV: 11, DEC: 12 };
  var pad = function (x) { return (x < 10 ? "0" : "") + x; };

  var normName = function (s) { return String(s || "").toUpperCase().replace(/[.,'’]/g, " ").replace(/\s+/g, " ").trim(); };
  // Date of birth in any common Indian format to YYYY-MM-DD; a bare year stays a year.
  function normDate(s) {
    s = String(s || "").trim().toUpperCase();
    if (!s) return "";
    var m;
    if ((m = s.match(/^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})$/))) return m[1] + "-" + pad(+m[2]) + "-" + pad(+m[3]);
    if ((m = s.match(/^(\d{1,2})[-\/. ](\d{1,2})[-\/. ](\d{4})$/))) return m[3] + "-" + pad(+m[2]) + "-" + pad(+m[1]);
    if ((m = s.match(/^(\d{1,2})[-\/. ]?([A-Z]{3})[A-Z]*[-\/. ,]*(\d{4})$/)) && MON[m[2]]) return m[3] + "-" + pad(MON[m[2]]) + "-" + pad(+m[1]);
    if ((m = s.match(/^(\d{4})$/))) return m[1];
    return s;
  }

  // Letter-by-letter: marks letters of b that are not in the longest common subsequence with a.
  function diff(a, b) {
    var n = a.length, m = b.length, L = [], i, j;
    for (i = 0; i <= n; i++) { L.push(new Array(m + 1).fill(0)); }
    for (i = n - 1; i >= 0; i--) for (j = m - 1; j >= 0; j--) L[i][j] = a[i] === b[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
    var out = "", run = "", on = false, flush = function () { if (run) out += on ? "<mark>" + esc(run) + "</mark>" : esc(run); run = ""; };
    i = 0; j = 0;
    while (j < m) {
      var keep = i < n && a[i] === b[j];
      if (keep) { i++; } else if (i < n && L[i + 1][j] >= L[i][j + 1]) { i++; continue; }
      if (keep === on) flush();
      on = !keep; run += b[j]; j++;
    }
    flush();
    return out;
  }

  // What kind of difference a name has from the reference.
  function kindName(ref, x) {
    if (x === ref) return "same";
    var A = ref.split(" "), B = x.split(" ");
    if (A.slice().sort().join(" ") === B.slice().sort().join(" ")) return "order";
    if (ref.replace(/ /g, "") === x.replace(/ /g, "")) return "spacing";
    // Initials: every word of the shorter version matches a word, or the first letter of a word, of the longer one, in order.
    function fits(s, l) {
      var k = 0, ok = true, init = false;
      s.forEach(function (w) {
        while (k < l.length && !(l[k] === w || (w.length === 1 && l[k][0] === w))) k++;
        if (k >= l.length) ok = false; else { if (w !== l[k]) init = true; k++; }
      });
      return ok && (init || s.length < l.length);
    }
    return fits(A, B) || fits(B, A) ? "initials" : "spelling";
  }
  var KN = { same: "Matches", order: "Words in a different order", spacing: "Spacing only", initials: "Initials or a missing word",
    spelling: "Spelling differs", date: "Different date", year: "Year only", bad: "Not a date we can read" };

  function pickRef(vals) {
    // Most common value; ties go to the earlier document (PAN first).
    var c = {}, best = null;
    vals.forEach(function (v) { if (v.v) c[v.v] = (c[v.v] || 0) + 1; });
    vals.forEach(function (v) { if (v.v && (best === null || c[v.v] > c[best])) best = v.v; });
    return best;
  }

  var calc = function (v) {
    var docs = D.docs, fields = [["n", "Name"], ["d", "Date of birth"], ["f", "Father’s name"]];
    var filled = docs.filter(function (d) { return String(v[d[0] + "_n"] || "").trim() || String(v[d[0] + "_d"] || "").trim(); });
    if (filled.length < 2) return { empty: true, emptySub: "Fill the name or date of birth from at least two documents." };
    var n = { docs: filled.length, bad: 0, kinds: {}, first: "" }, badDocs = {};
    var html = "", rows = [];
    fields.forEach(function (f) {
      var vals = docs.map(function (d) {
        var raw = String(v[d[0] + "_" + f[0]] || "").trim();
        return { k: d[0], lab: d[1], raw: raw, v: f[0] === "d" ? normDate(raw) : normName(raw) };
      }).filter(function (x) { return x.v; });
      if (vals.length < 2) return;
      var ref = pickRef(vals), mis = 0;
      var tr = vals.map(function (x) {
        var kd;
        if (f[0] === "d") kd = x.v === ref ? "same" : /^\d{4}$/.test(x.v) || /^\d{4}$/.test(ref) ? (ref.slice(0, 4) === x.v.slice(0, 4) ? "year" : "date") : /^\d{4}-\d{2}-\d{2}$/.test(x.v) ? "date" : "bad";
        else kd = kindName(ref, x.v);
        if (kd !== "same") { mis++; n.bad++; n.kinds[kd] = (n.kinds[kd] || 0) + 1; (badDocs[x.k] = badDocs[x.k] || []).push(f[1].toLowerCase()); }
        return "<tr><td>" + esc(x.lab) + '</td><td class="nm-x">' + (kd === "same" ? esc(x.v) : diff(ref, x.v)) + "</td><td>" + KN[kd] + "</td></tr>";
      }).join("");
      rows.push([f[1], mis ? mis + " of " + vals.length + " differ" : "All " + vals.length + " match"]);
      html += "<p><b>" + f[1] + "</b>: compared with <span class=\"nm-x\">" + esc(ref) + "</span> (the most common)</p>" +
        '<table class="nm-t"><thead><tr><th>Document</th><th>As typed (differences marked)</th><th>Difference</th></tr></thead><tbody>' + tr + "</tbody></table>";
    });

    // Order of fixes: PAN or Aadhaar first (they must match to link), then bank, EPF, Form 16.
    var order = ["pan", "aad", "bank", "epf", "f16"], lab = {};
    docs.forEach(function (d) { lab[d[0]] = d[1]; });
    var todo = order.filter(function (k) { return badDocs[k]; });
    n.first = todo[0] || "";
    var o = { n: n };
    if (!n.bad) {
      o.verdict = "Your records <em>match</em>";
      o.sub = "Every field you typed is the same in each document (ignoring capitals, dots and extra spaces).";
    } else {
      o.verdict = "<em>" + n.bad + "</em> difference" + (n.bad > 1 ? "s" : "") + " found";
      o.sub = "Suggested first fix: " + lab[n.first] + " (" + badDocs[n.first].join(", ") + "). The order is our suggestion, not a rule.";
    }
    o.rows = rows;
    var steps = todo.map(function (k) {
      var how = { pan: "through Protean or UTIITSL", aad: "through UIDAI", bank: "with your bank branch or app", epf: "through your employer in the EPFO records", f16: "with your employer’s payroll" }[k];
      return lab[k] + ": correct the " + badDocs[k].join(", ") + " " + how + ".";
    });
    o.html = html + (steps.length ? "<p><b>Suggested order of fixes</b></p><ul class=\"nm-l\">" + steps.map(function (s) { return "<li>" + esc(s) + "</li>"; }).join("") + "</ul>" : "") +
      "<p class=\"small\">Use Print to keep this note. Capitals, dots and extra spaces are ignored; everything else is compared letter by letter.</p>";
    o.notes = [];
    if (badDocs.pan && badDocs.aad) o.notes.push("PAN and Aadhaar both differ from your other records: the e-filing portal says to correct either so both match.");
    if (n.kinds.initials) o.notes.push("Initials are marked, not treated as a spelling error. Whether an office accepts them is its own decision.");
    o.share = n.bad ? n.bad + " name or date of birth differences across my documents" : "My documents match";
    return o;
  };
  TB.calc["name-mismatch-checker"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "name-mismatch-checker") TB.tool({ calc: calc });
})();

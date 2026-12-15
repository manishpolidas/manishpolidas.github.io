/* Old to new tax form numbers: finds a form in either direction from the table on the page. Information, not advice. */
(function () {
  var T = TB.T, rows = [];
  var norm = function (s) { return String(s).toLowerCase().replace(/\b(forms?|nos?|number)\b/g, " ").replace(/[^a-z0-9]/g, ""); };
  var tab = function () { return document.getElementById("fftab"); };
  function load() {
    if (rows.length || !tab()) return;
    [].forEach.call(tab().querySelectorAll("tbody tr"), function (r) {
      rows.push({ el: r, o: (r.getAttribute("data-o") || "").split(" ").filter(Boolean), n: r.getAttribute("data-n"),
        t: " " + r.textContent.toLowerCase().replace(/[^a-z0-9]+/g, " ") + " " });
    });
  }
  // 0 exact number, 1 a number that starts with it and then only letters (16 -> 16A), 2 a word in the description
  function rank(r, q, words) {
    var toks = r.o.concat([r.n]);
    if (toks.indexOf(q) >= 0) return 0;
    if (/\d/.test(q) && toks.some(function (t) { return t.indexOf(q) === 0 && /^[a-z]+$/.test(t.slice(q.length)); })) return 1;
    if (!/\d/.test(q) && words.length && words.every(function (w) { return w.length >= 3 && r.t.indexOf(" " + w) >= 0; })) return 2;
    return -1;
  }
  TB.tool({
    calc: function (v) {
      load();
      var raw = String(v.q || "").trim();
      var q = norm(raw);
      if (!q) return { empty: true, emptySub: "" };
      var words = raw.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
      var hits = [];
      rows.forEach(function (r, i) { var k = rank(r, q, words); if (k >= 0) hits.push({ r: r, k: k, i: i }); });
      hits.sort(function (a, b) { return a.k - b.k || a.i - b.i; });
      var n = { total: hits.length, order: hits.map(function (h) { return h.r.n; }).join(","), exact: hits.filter(function (h) { return !h.k; }).length };
      if (!hits.length) {
        return { verdict: "<em>No form found</em> for “" + TB.esc(raw) + "”", sub: "Try the number alone, like 16 or 26AS, or a word like salary. This list holds only the forms this site explains, so a form missing here may still exist.",
          n: n, text: "Form finder: no match for " + raw, csv: [["Search"], [raw]] };
      }
      var top = hits[0].r, cells = function (r) { return r.el.cells; };
      var vd;
      if (!hits[0].k) {
        var c = cells(top), oldTxt = c[0].textContent.trim(), newTxt = c[1].textContent.trim();
        var asNew = top.n === q;
        vd = asNew ? "<em>" + TB.esc(newTxt) + "</em> was " + (top.o.length ? TB.esc(oldTxt.replace(/^Form /, "Form ")) : "an old number we have not confirmed: check")
                   : "<em>" + TB.esc(oldTxt) + "</em> is now " + TB.esc(newTxt);
      } else vd = "<em>" + hits.length + " form" + (hits.length > 1 ? "s" : "") + "</em> match";
      var html = "<div class=\"ff-wrap\"><table class=\"ff-tab\"><thead><tr><th>Old form</th><th>New form</th><th>What it is</th><th>Who files it or gets it</th><th>On this site</th><th>Source</th></tr></thead><tbody>" +
        hits.map(function (h) { return "<tr>" + h.r.el.innerHTML + "</tr>"; }).join("") + "</tbody></table></div>";
      var lines = hits.map(function (h) { var c = cells(h.r); return c[0].textContent.trim() + " -> " + c[1].textContent.trim() + ": " + c[2].textContent.trim().replace(/\s+/g, " "); });
      return {
        verdict: vd,
        sub: hits.length > 1 && !hits[0].k ? "Closest first. Numbers that begin the same way follow the exact match." : "Old numbers apply up to tax year 2025-26; the new ones from 2026-27.",
        html: html,
        hint: "Information, not advice. Check the form itself on the e-filing portal before you file it.",
        n: n,
        text: "Old to new form numbers for “" + raw + "”:\n" + lines.join("\n"),
        csv: [["Old form", "New form", "What it is", "Who files it or gets it"]].concat(hits.map(function (h) { var c = cells(h.r); return [c[0].textContent.trim(), c[1].textContent.trim(), c[2].textContent.trim(), c[3].textContent.trim()]; }))
      };
    }
  });
})();

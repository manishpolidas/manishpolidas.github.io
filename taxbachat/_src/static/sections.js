/* TaxBachat: find a section's new number in the Income-tax Act, 2025. */
(function () {
  var q = document.getElementById("sq");
  var rows = Array.prototype.slice.call(document.querySelectorAll("#stab tbody tr"));
  var none = document.getElementById("snone");
  // How many rows match, said by screen readers as you type (the table itself changes silently).
  var say = document.createElement("p");
  say.className = "vh"; say.id = "ssay"; say.setAttribute("aria-live", "polite");
  q.parentNode.parentNode.insertBefore(say, q.parentNode.nextSibling);
  var strip = function (s) { return s.toLowerCase().replace(/^\s*(section|sec\.?|u\/s|§)\s*/, "").replace(/[^a-z0-9]/g, ""); };
  rows.forEach(function (r, i) {
    r._i = i;
    r._c = Array.prototype.map.call(r.cells, function (c) { return strip(c.textContent); });
    r._t = " " + r.textContent.toLowerCase().replace(/\s+/g, " ") + " ";
  });
  function run() {
    var v = strip(q.value), words = q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    rows.forEach(function (r) {
      // each cell on its own (so 80C never matches across two cells), with punctuation ignored; or every typed word somewhere in the row
      var ok = !v || r._c.some(function (c) { return c.indexOf(v) >= 0; }) || words.every(function (w) { return r._t.indexOf(w) >= 0; });
      r.hidden = !ok;
      if (ok) n++;
    });
    // Best matches first: rows whose section number starts with what was typed, then other cell matches, then rows that only mention it.
    var rank = function (r) { return !v ? 0 : r._c[0].indexOf(v) === 0 || r._c[1].indexOf(v) === 0 ? 0 : r._c.some(function (c) { return c.indexOf(v) >= 0; }) ? 1 : 2; };
    var body = rows[0] && rows[0].parentNode;
    if (body) rows.slice().sort(function (a, b) { return rank(a) - rank(b) || a._i - b._i; }).forEach(function (r) { body.appendChild(r); });
    none.hidden = n > 0;
    say.textContent = !q.value.trim() ? "" : n ? n + (n === 1 ? " section matches." : " sections match.") : "No section matches.";
    history.replaceState(null, "", location.pathname + (q.value ? "?q=" + encodeURIComponent(q.value) : ""));
  }
  q.addEventListener("input", run);
  var P = new URLSearchParams(location.search);
  if (P.get("q")) q.value = P.get("q");
  run();
})();

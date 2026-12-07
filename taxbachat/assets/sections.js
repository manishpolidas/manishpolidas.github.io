/* TaxBachat: find a section's new number in the Income-tax Act, 2025. */
(function () {
  var q = document.getElementById("sq");
  var rows = Array.prototype.slice.call(document.querySelectorAll("#stab tbody tr"));
  var none = document.getElementById("snone");
  var norm = function (s) { return s.toLowerCase().replace(/^(section|sec\.?|u\/s|§)\s*/, "").replace(/\s+/g, ""); };
  rows.forEach(function (r) { r._t = norm(r.textContent) + " " + r.textContent.toLowerCase(); });
  function run() {
    var v = norm(q.value), n = 0;
    rows.forEach(function (r) {
      var ok = !v || r._t.indexOf(v) >= 0;
      r.hidden = !ok;
      if (ok) n++;
    });
    none.hidden = n > 0;
    history.replaceState(null, "", location.pathname + (q.value ? "?q=" + encodeURIComponent(q.value) : ""));
  }
  q.addEventListener("input", run);
  var P = new URLSearchParams(location.search);
  if (P.get("q")) q.value = P.get("q");
  run();
})();

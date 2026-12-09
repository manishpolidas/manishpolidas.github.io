/* What changed: filter the list by status and topic. */
(function () {
  var st = "all", tp = "all";
  var lis = [].slice.call(document.querySelectorAll(".chg-i"));
  function apply() {
    var n = 0;
    lis.forEach(function (li) {
      var ok = (st === "all" || li.getAttribute("data-st") === st) && (tp === "all" || li.getAttribute("data-tp").split(" ").indexOf(tp) >= 0);
      li.hidden = !ok;
      if (ok) n++;
    });
    document.getElementById("chg-count").textContent = n === 0 ? "Nothing here yet for this filter." : n + (n === 1 ? " change" : " changes");
  }
  document.addEventListener("click", function (e) {
    var c = e.target.closest(".chg-chip");
    if (!c) return;
    var key = c.hasAttribute("data-st") ? "st" : "tp";
    var val = c.getAttribute("data-" + key);
    if (key === "st") st = val; else tp = val;
    [].forEach.call(c.parentNode.querySelectorAll(".chg-chip"), function (b) { b.setAttribute("aria-pressed", b === c ? "true" : "false"); });
    apply();
  });
  apply();
})();

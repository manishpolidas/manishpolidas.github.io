/* Tax myths: filter by group and search; opens and highlights the myth named in the link. */
(function () {
  var g = "all", q = "";
  var items = [].slice.call(document.querySelectorAll(".learn-m"));
  var secs = [].slice.call(document.querySelectorAll(".learn-g"));
  var chips = [].slice.call(document.querySelectorAll("#learn-chips .learn-chip"));
  var cnt = document.getElementById("learn-cnt"), none = document.getElementById("learn-none");
  var find = document.getElementById("learn-find");
  items.forEach(function (li) { li._t = li.textContent.toLowerCase(); });

  function apply() {
    var words = q.toLowerCase().split(/\s+/).filter(Boolean), shown = 0;
    items.forEach(function (li) {
      var ok = (g === "all" || li.getAttribute("data-g") === g) && words.every(function (w) { return li._t.indexOf(w) >= 0; });
      li.hidden = !ok;
      if (ok) shown++;
    });
    secs.forEach(function (s) { s.hidden = !s.querySelector(".learn-m:not([hidden])"); });
    cnt.textContent = shown + (shown === 1 ? " myth shown" : " myths shown");
    none.hidden = shown > 0;
  }
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      g = c.getAttribute("data-g");
      chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
      apply();
    });
  });
  find.addEventListener("input", function () { q = find.value; apply(); });

  // A link to one myth must show it even if a filter would hide it.
  function toHash() {
    var id = (function () { try { return decodeURIComponent(location.hash.slice(1)); } catch (e) { return ""; } })(), el = id && document.getElementById(id);
    if (!el || !el.classList.contains("learn-m")) return;
    g = "all"; q = ""; find.value = "";
    chips.forEach(function (x) { x.setAttribute("aria-pressed", x.getAttribute("data-g") === "all" ? "true" : "false"); });
    apply();
    el.scrollIntoView();
  }
  addEventListener("hashchange", toHash);
  apply();
  toHash();
})();

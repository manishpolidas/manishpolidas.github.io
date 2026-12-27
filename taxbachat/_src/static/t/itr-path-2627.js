/* itr-filing-guide, "Your first return under the new Act" (tools/itr_guide.py, round-92 E22): shows only the steps for the
   kinds of income ticked. The steps are all in the page, so they can be read without this script. Nothing is saved. */
(function () {
  var box = document.getElementById("y26"); if (!box) return;
  function paint() {
    var on = {}, any = false;
    box.querySelectorAll("input[data-y]").forEach(function (c) { if (c.checked) { on[c.getAttribute("data-y")] = 1; any = true; } });
    box.querySelectorAll("[data-for]").forEach(function (e) {
      e.hidden = !e.getAttribute("data-for").split(" ").some(function (k) { return k.charAt(0) === "!" ? !on[k.slice(1)] : on[k]; });
    });
    var m = document.getElementById("y26-n");
    m.textContent = (any ? "" : "Tick what you had to add its steps. ") + box.querySelectorAll("ol > li:not([hidden])").length + " steps shown.";
  }
  box.addEventListener("change", paint);
  document.getElementById("y26-pick").hidden = false;
  paint();
})();

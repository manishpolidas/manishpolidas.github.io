/* Refund estimator: tax against what has been paid, and interest on the refund. The sums are in ret-core.js. */
(function () {
  // round-101: "Estimate my refund" or "I have already filed". It only shows or hides the waiting block and opens the dates;
  // every box stays, and the choice is not saved or shared. A translated page has neither the buttons nor the block.
  function ask() {
    var w = document.getElementById("waiting"), bs = document.querySelectorAll(".ret-ask button"), d = document.getElementById("rdate");
    if (!w || !bs.length) return;
    function pick(k) {
      [].forEach.call(bs, function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-ret") === k ? "true" : "false"); });
      w.hidden = k !== "filed";
      if (k === "filed" && d && d.closest("details")) d.closest("details").open = true;
    }
    [].forEach.call(bs, function (b) { b.addEventListener("click", function () { pick(b.getAttribute("data-ret")); }); });
    function hash() {
      var h = location.hash;
      if (h !== "#waiting" && h !== "#rstatus") return;
      pick("filed");
      document.getElementById(h.slice(1)).scrollIntoView();
    }
    window.addEventListener("hashchange", hash);
    hash();
  }
  TB.tool({ calc: TB.ret.refund, init: ask });
})();

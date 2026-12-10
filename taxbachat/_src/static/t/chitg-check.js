/* Chit fund safety checklist: ticks saved in this browser, with a score. */
(function () {
  window.TB = window.TB || {};
  var KEY = "tb-chit-safety";
  var C = TB.chit = TB.chit || {};
  /* ok: keys of safeguards ticked; flags: keys of red flags ticked; total: number of safeguards. */
  C.score = function (ok, flags, total) {
    var n = ok.length, f = flags.length, cls = "", msg;
    if (f) { cls = "cg-bad"; msg = f + " red flag" + (f > 1 ? "s" : "") + " ticked. Do not pay until each is cleared with the Registrar."; }
    else if (n === total) { cls = "cg-good"; msg = "every safeguard checked. Keep your receipts."; }
    else if (n >= total - 2) msg = "safeguards checked. Close the gaps before you pay.";
    else msg = "safeguards checked. Too many are open to join yet.";
    return { n: n, f: f, cls: cls, msg: msg };
  };
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function init() {
    var boxes = document.querySelectorAll("input[data-k]");
    if (!boxes.length) return;
    var total = 0, i, st = load();
    for (i = 0; i < boxes.length; i++) { if (boxes[i].getAttribute("data-t") === "ok") total++; boxes[i].checked = !!st[boxes[i].getAttribute("data-k")]; }
    function update() {
      var ok = [], fl = [], s = {};
      for (var j = 0; j < boxes.length; j++) {
        var k = boxes[j].getAttribute("data-k");
        if (boxes[j].checked) { s[k] = 1; (boxes[j].getAttribute("data-t") === "ok" ? ok : fl).push(k); }
      }
      save(s);
      var r = C.score(ok, fl, total), box = document.getElementById("cg-score");
      document.getElementById("cg-n").textContent = r.n + " of " + total;
      document.getElementById("cg-msg").textContent = r.msg;
      box.className = "cg-score " + r.cls;
    }
    for (i = 0; i < boxes.length; i++) boxes[i].addEventListener("change", update);
    document.getElementById("cg-reset").addEventListener("click", function () {
      for (var j = 0; j < boxes.length; j++) boxes[j].checked = false;
      update();
    });
    update();
  }
  document.addEventListener("DOMContentLoaded", init);
})();

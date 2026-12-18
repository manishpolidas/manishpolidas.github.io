// Before 31 March checklist (tools/year_end_checklist.py): show the items for the situations ticked. Dates are left to
// site.js ([data-until] items are removed after their day, India time); this only filters by situation and keeps the
// choice in the address (?who=sal,inv), so it can be bookmarked or sent. Nothing is stored.
(function () {
  var boxes = [].slice.call(document.querySelectorAll('input[name="ye-who"]'));
  if (!boxes.length) return;
  var out = document.querySelector(".ye-out"), ask = document.querySelector(".ye-ask");
  var valid = boxes.map(function (b) { return b.value; });
  var q = new URLSearchParams(location.search).get("who") || "";
  q.split(",").forEach(function (w) { if (valid.indexOf(w) >= 0) boxes[valid.indexOf(w)].checked = true; });

  function live(el) {   // still before or on its day, India time (site.js removes it after)
    var d = el.getAttribute("data-until");
    return el.isConnected && (!d || TB.daysLeft(d) >= 0);
  }
  function paint() {
    var on = boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.value; });
    out.classList.toggle("ye-off", !on.length);
    ask.classList.toggle("ye-off", !!on.length);
    document.querySelectorAll(".ye-sec").forEach(function (sec) {
      var shown = 0;
      sec.querySelectorAll(".ye-it").forEach(function (li) {
        var hit = li.getAttribute("data-who").split(" ").some(function (w) { return on.indexOf(w) >= 0; });
        li.classList.toggle("ye-off", !hit);
        if (hit && live(li)) shown++;
      });
      var none = sec.querySelector(".ye-none"), open = [].some.call(sec.querySelectorAll(".ye-it"), live);
      if (none) none.hidden = !(open && !shown);
    });
    history.replaceState(null, "", location.pathname + (on.length ? "?who=" + on.join(",") : "") + location.hash);
  }
  boxes.forEach(function (b) { b.addEventListener("change", paint); });
  paint();
})();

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
    var d = el.getAttribute("data-until"), sec = el.closest(".ye-sec"), f = sec && sec.getAttribute("data-from");
    return el.isConnected && (!d || TB.daysLeft(d) >= 0) && (!f || TB.daysLeft(f) <= 0);   // next year's list: not before its day
  }
  // One polite status line: after a tick or untick, say how many items are now listed (not on page load).
  var status = document.getElementById("ye-status");
  function say(on) {
    if (!status) return;
    var n = 0;
    document.querySelectorAll(".ye-it").forEach(function (li) { if (live(li) && !li.classList.contains("ye-off")) n++; });
    var names = boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.parentNode.textContent.trim(); });
    status.textContent = !on.length ? "Pick at least one situation to see your list."
      : n ? n + (n === 1 ? " item" : " items") + " listed for " + names.join(", ") + "."
      : "Nothing listed for " + names.join(", ") + " by these dates.";
  }
  function paint(e) {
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
    if (e) say(on);
  }
  boxes.forEach(function (b) { b.addEventListener("change", paint); });
  paint(null);
})();

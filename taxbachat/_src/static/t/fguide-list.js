/* Pre-filing checklist: TB.fguide.list in fguide-lib.js builds the list. This script keeps the ticks in this
   browser (localStorage, never sent anywhere) and shows how many are done. */
(function () {
  var KEY = "tb-fguide-ticks";
  var get = function () { try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { return {}; } };
  var put = function (o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} };
  var box = function () { return document.getElementById("tx"); };
  var paint = function () {
    var el = box(), t = get(), all, done = 0;
    if (!el) return;
    all = el.querySelectorAll("input[data-k]");
    all.forEach(function (c) {
      c.checked = !!t[c.getAttribute("data-k")];
      if (c.checked) done++;
      c.closest("li").classList.toggle("fguide-done", c.checked);
    });
    var p = el.querySelector(".fguide-prog b");
    if (p) p.textContent = done + " of " + all.length + " done";
  };
  TB.tool({
    calc: TB.fguide.list,
    init: function () {
      var el = box();
      if (!el) return;
      el.addEventListener("change", function (e) {
        var c = e.target.closest("input[data-k]");
        if (!c) return;
        var t = get(), k = c.getAttribute("data-k");
        if (c.checked) t[k] = 1; else delete t[k];
        put(t);
        paint();
      });
      el.addEventListener("click", function (e) {
        if (!e.target.closest(".fguide-clear")) return;
        e.preventDefault();
        put({});
        paint();
      });
    },
    render: paint
  });
})();

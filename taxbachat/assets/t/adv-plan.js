/* Tax-saving plan. The sums are TB.adv.plan, in adv-core.js; this file adds the search, the quick-add buttons,
   a sensible amount for each newly picked break, and the calendar file. */
(function () {
  var D = document;
  TB.tool({
    calc: TB.adv.plan,
    init: function (ctx) {
      var form = ctx.form, data = TB.T.data() || {}, list = data.list || [];
      var q = form.querySelector(".adv-q input"), box = form.querySelector(".adv-res"), fs = form.querySelector('[data-rep="p"]');
      if (!fs) return;
      var rows = function () { return fs.querySelectorAll(".reprow"); };
      // Put a suggested amount in a row whose amount is still blank.
      function fill(sel) {
        var row = sel.closest(".reprow"), amt = row && row.querySelector('input[id^="amt_"]');
        if (!amt || amt.value.trim() || !sel.value) return;
        var n = TB.adv.suggest(sel.value, TB.T.read(form));
        if (n > 0) amt.value = n.toLocaleString("en-IN");
      }
      // Add a break: into the first empty row, or a new one.
      function add(slug) {
        var row = null;
        rows().forEach(function (r) { var s = r.querySelector("select"); if (!row && s && !s.value) row = r; });
        if (!row) {
          var had = rows().length, more = fs.querySelector(".repadd");
          if (more) more.click();
          if (rows().length === had) return;
          row = rows()[rows().length - 1];
        }
        var sel = row.querySelector("select");
        sel.value = slug;
        fill(sel);
        ctx.update();
        var amt = row.querySelector('input[id^="amt_"]');
        if (amt) amt.focus();
      }
      function show() {
        if (!q || !box) return;
        var s = q.value.trim().toLowerCase();
        if (!s) { box.innerHTML = ""; box.hidden = true; return; }
        var words = s.split(/\s+/);
        var hits = list.filter(function (b) { return words.every(function (w) { return b[3].indexOf(w) >= 0; }); }).slice(0, 8);
        box.hidden = false;
        box.innerHTML = hits.length ? hits.map(function (b) {
          return '<button type="button" class="adv-add" data-add="' + TB.esc(b[0]) + '"><b>' + TB.esc(b[1]) + "</b><small>" + TB.esc(b[2]) + "</small></button>";
        }).join("") : '<p class="small">No tax break matches “' + TB.esc(q.value.trim()) + "”. Try a section number, like 80D.</p>";
      }
      if (q) {
        q.addEventListener("input", show);
        q.addEventListener("keydown", function (e) {
          if (e.key !== "Enter") return;
          e.preventDefault();
          var b = box && box.querySelector("[data-add]");
          if (b) { add(b.getAttribute("data-add")); q.value = ""; show(); }
        });
      }
      form.addEventListener("click", function (e) {
        var b = e.target.closest("[data-add]");
        if (!b || !form.contains(b)) return;
        e.preventDefault();
        add(b.getAttribute("data-add"));
        if (q && box && box.contains(b)) { q.value = ""; show(); }
      });
      form.addEventListener("change", function (e) {
        if (e.target.matches && e.target.matches('select[id^="b_"]')) { fill(e.target); ctx.update(); }
      });
      D.addEventListener("click", function (e) {
        var b = e.target.closest(".adv-ics");
        if (!b) return;
        e.preventDefault();
        var r = ctx.last;
        if (r && r.cal && r.cal.length) TB.ics(r.cal, "tax-saving-plan-2026-27.ics");
      });
    }
  });
})();

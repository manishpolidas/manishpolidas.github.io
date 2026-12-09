/* Income heads finder: TB.fguide.heads in fguide-lib.js does the work. This script also narrows the tick
   boxes to the ones that match the search, opening the groups that hold them. */
(function () {
  TB.tool({
    calc: TB.fguide.heads,
    render: function (r, v, ctx) {
      var words = TB.fguide.words(v.q), items = TB.fguide.items();
      ctx.form.querySelectorAll("details.opt2").forEach(function (d) {
        var shown = 0;
        d.querySelectorAll(".fld.ck").forEach(function (f) {
          var box = f.querySelector("input"), it = items[box.id.slice(2)];
          var ok = !words.length || box.checked || (it && TB.fguide.match(it, words));
          f.classList.toggle("fguide-off", !ok);
          if (ok) shown++;
        });
        d.classList.toggle("fguide-off", !!words.length && !shown);
        if (words.length && shown) d.open = true;
      });
    }
  });
})();

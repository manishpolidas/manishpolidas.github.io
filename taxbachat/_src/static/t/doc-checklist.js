/* Documents checklist: the papers you need, from the questions you tick. Ticks on the list are kept in this browser. */
(function () {
  var T = TB.T;
  var KEY = "tb-doc-ticks";
  var esc = TB.esc || function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var ticks = function () { try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { return {}; } };
  var setTicks = function (o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} };

  function need(v, it) {
    if (!it.when.length) return true;
    return it.when.some(function (k) { return !!v[k]; });
  }

  TB.tool({
    calc: function (v) {
      var data = T.data() || { items: [], groups: [] };
      var list = data.items.filter(function (it) { return need(v, it); });
      if (!list.length) return { empty: true, emptySub: "Choose at least one thing that applies to you." };
      var tk = ticks(), done = list.filter(function (it) { return tk[it.id]; }).length;
      var html = data.groups.map(function (g) {
        var its = list.filter(function (it) { return it.group === g; });
        if (!its.length) return "";
        return '<div class="doc-grp"><h3>' + esc(g) + '</h3><ul class="doc-list">' + its.map(function (it) {
          return '<li' + (tk[it.id] ? ' class="done"' : "") + '><label><input type="checkbox" data-id="' + it.id + '"' + (tk[it.id] ? " checked" : "") + '><span><b>' + esc(it.title) + "</b>" +
            "<small>Where: " + esc(it.where) + "</small>" + (it.tip ? "<small>" + esc(it.tip) + "</small>" : "") +
            (it.brk ? '<small><a href="' + it.brk.url + '">' + esc(it.brk.name) + "</a></small>" : "") + "</span></label></li>";
        }).join("") + "</ul></div>";
      }).join("");
      html += '<p class="small">Also useful: ' + '<a href="' + data.tools.reader + '">Form 16 reader</a> and <a href="' + data.tools.recon + '">TDS reconciliation</a>.</p>';
      var text = "My documents for filing:\n" + list.map(function (it) { return (tk[it.id] ? "[x] " : "[ ] ") + it.title + " (" + it.where + ")"; }).join("\n");
      return {
        verdict: "<em>" + list.length + "</em> document" + (list.length === 1 ? "" : "s") + " to collect",
        sub: done + " of " + list.length + " ticked.",
        html: html, text: text,
        n: { count: list.length, ticked: done },
        share: "A checklist of the documents I need to file my income tax return, from TaxBachat.",
        csv: [["Done", "Group", "Document", "Where to get it", "Note"]].concat(list.map(function (it) { return [tk[it.id] ? "yes" : "", it.group, it.title, it.where, it.tip]; }))
      };
    },
    render: function (r, v, ctx) {
      var box = document.getElementById("tx");
      if (!box || r.empty) return;
      box.querySelectorAll('input[type="checkbox"][data-id]').forEach(function (cb) {
        cb.addEventListener("change", function () {
          var tk = ticks();
          if (cb.checked) tk[cb.getAttribute("data-id")] = 1; else delete tk[cb.getAttribute("data-id")];
          setTicks(tk);
          cb.closest("li").className = cb.checked ? "done" : "";
          var all = box.querySelectorAll('input[type="checkbox"][data-id]'), n = 0;
          all.forEach(function (c) { if (c.checked) n++; });
          var sub = document.getElementById("tsub"); if (sub) sub.textContent = n + " of " + all.length + " ticked.";
          if (ctx.last && ctx.last.n) ctx.last.n.ticked = n;
        });
      });
    }
  });
})();

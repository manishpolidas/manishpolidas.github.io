/* Family money talk sheet: shows one question at a time (Back / Next / Show all), and turns the Yes / No / Not sure
   answers of one or two people into a to-do and to-find list per person with the tools to use next. Questions, items and
   tool links come from tools/family_talk.py; only those fixed words go into the result. */
(function () {
  var T = TB.T, D = T.data(), QS = D.qs, LK = D.links;

  function li(a) { return '<ul class="ft-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; }

  var cfg = {
    calc: function (v) {
      var two = v.ppl === "2", P = two ? [1, 2] : [1], n = { answered: 0, find: 0, todo: 0, tools: 0 }, used = {}, h = "";
      P.forEach(function (p) {
        var find = [], todo = [];
        QS.forEach(function (q) {
          var a = v[q.k + "_" + p];
          if (!a) return;
          n.answered++;
          var item = q.item + " (" + LK[q.tool] + ")";
          if (a === "ns") { find.push(q.q + " (" + LK[q.tool] + ")"); used[q.tool] = 1; }
          else if ((q.kind === "good" && a === "n") || (q.kind === "has" && a === "y")) { todo.push(item); used[q.tool] = 1; if (q.k === "notice") used["tax-message-scam-checker"] = 1; }
        });
        n.find += find.length; n.todo += todo.length;
        n["find" + p] = find.length; n["todo" + p] = todo.length;
        h += '<div class="ft-sheet"><h3>Person ' + p + ": " + (D.who[v["w" + p]] || "") + "</h3>" +
          (todo.length ? "<p><b>To do</b></p>" + li(todo) : "") +
          (find.length ? "<p><b>To find out</b></p>" + li(find) : "") +
          (todo.length || find.length ? "" : "<p>Nothing to find or do from the answers so far.</p>") + "</div>";
      });
      if (!n.answered) return { empty: true, emptySub: "Choose an answer to at least one question." };
      var ks = Object.keys(used).sort();
      n.tools = ks.length;
      if (ks.length) h += '<div class="ft-sheet"><h3>Pages to use next</h3>' + li(ks.map(function (s) { return LK[s]; })) + "</div>";
      return {
        verdict: "<em>" + n.todo + "</em> to do and <em>" + n.find + "</em> to find out",
        sub: n.answered + " answers for " + (two ? "two people" : "one person") + ". Print this page to keep the list.",
        rows: [["Answers", String(n.answered)], ["To do", String(n.todo)], ["To find out", String(n.find)]],
        html: h, n: n, share: "Family money talk: " + n.todo + " to do, " + n.find + " to find out."
      };
    },
    init: function () {
      document.body.classList.add("ft-pg");
      var f = document.getElementById("tf"), qs = f.querySelectorAll(".ft-q"), at = 0, all = false;
      var back = document.getElementById("ft_back"), next = document.getElementById("ft_next"), allB = document.getElementById("ft_all"), lab = document.getElementById("ft_at");
      function ppl() { var b = f.querySelector('[data-seg="ppl"] [aria-pressed="true"]'); return b ? b.getAttribute("data-v") : "1"; }
      function show() {
        var two = ppl() === "2";
        f.querySelectorAll(".ft-p2").forEach(function (el) { el.hidden = !two; });
        qs.forEach(function (q, i) { q.hidden = !all && i !== at; });
        back.hidden = next.hidden = all;
        back.disabled = at === 0; next.disabled = at === qs.length - 1;
        allB.textContent = all ? "One question at a time" : "Show all questions";
        lab.textContent = all ? "" : "Question " + (at + 1) + " of " + qs.length;
      }
      back.addEventListener("click", function () { if (at > 0) { at--; show(); } });
      next.addEventListener("click", function () { if (at < qs.length - 1) { at++; show(); } });
      allB.addEventListener("click", function () { all = !all; show(); });
      f.addEventListener("click", function (e) { if (e.target.closest && e.target.closest('[data-seg="ppl"]')) setTimeout(show, 0); });
      show();
    }
  };
  TB.calc["family-money-talk-sheet"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "family-money-talk-sheet") TB.tool(cfg);
})();

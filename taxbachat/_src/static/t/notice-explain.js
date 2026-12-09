/* Income tax notice explainer: finds a notice in the catalogue (TB.T.data().notices) by words or section, and shows it. */
(function () {
  var T = TB.T;
  var norm = function (s) { return String(s || "").toLowerCase().replace(/[^a-z0-9()]+/g, " ").trim(); };
  var squash = function (s) { return String(s || "").toLowerCase().replace(/[\s.]/g, "").replace(/^(section|sec|u\/s|us)/, ""); };

  function score(n, q) {
    var words = norm(q).split(" ").filter(Boolean), hay = norm(n.name + " " + n.kw + " " + n.old + " " + n.new), s = 0;
    var sq = squash(q);
    var secs = (n.old + "," + n.new).toLowerCase().replace(/\s/g, "").split(",");
    if (sq && secs.some(function (x) { return x === sq; })) s += 10;
    else if (sq.length > 2 && secs.some(function (x) { return x.indexOf(sq) === 0; })) s += 4;
    words.forEach(function (w) { if (w.length > 1 && hay.indexOf(w) >= 0) s += norm(n.name).indexOf(w) >= 0 ? 3 : 2; });
    return s;
  }
  function find(v, list) {
    if (v.n) return { best: list.filter(function (n) { return n.id === v.n; })[0], others: [] };
    if (!norm(v.q)) return { best: null, others: [] };
    var sc = list.map(function (n) { return { n: n, s: score(n, v.q) }; }).filter(function (x) { return x.s > 0; })
      .sort(function (a, b) { return b.s - a.s; });
    return { best: sc.length ? sc[0].n : null, others: sc.slice(1, 4).map(function (x) { return x.n; }) };
  }
  var ol = function (a) { return '<ol class="steps">' + a.map(function (x) { return "<li><div><span>" + x + "</span></div></li>"; }).join("") + "</ol>"; };
  var ul = function (a) { return '<ul class="bullets">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var LV = { 1: ["Low", "notice-l1"], 2: ["Act soon", "notice-l2"], 3: ["Act now", "notice-l3"] };

  TB.tool({
    calc: function (v) {
      var d = T.data(), list = d.notices || [];
      var f = find(v, list), n = f.best;
      if (!n) return norm(v.q) ? { empty: true, emptySub: "No notice matches those words. Try the section number or a word like demand, scrutiny or refund." } : { empty: true, emptySub: "Pick a notice or type a few words from it." };
      var both = v.act !== "old";
      var sec = both && n.new !== n.old ? n.old + " (1961 Act), now " + n.new + " (2025 Act)" : n.old;
      var html = '<div class="notice-card">' +
        '<p><span class="notice-lvl ' + LV[n.level][1] + '">' + LV[n.level][0] + "</span> " + n.why + "</p>" +
        "<h4>What it means</h4><p>" + n.what + "</p>" +
        "<h4>Deadline</h4><p>" + n.deadline + "</p>" +
        "<h4>What to do on the e-filing portal</h4>" + ol(n.steps) +
        "<h4>Keep ready</h4>" + ul(n.docs) +
        "<h4>When to get a chartered accountant</h4><p>" + n.ca + "</p>" +
        "<h4>If you ignore it</h4><p>" + n.ignore + "</p>";
      var links = (n.tools || []).map(function (t) { return '<a href="../' + t[0] + '/">' + t[1] + "</a>"; })
        .concat((n.brk || []).map(function (b) { return '<a href="../' + b + '/">Related tax break</a>'; }));
      if (links.length) html += "<h4>Related</h4><p>" + links.join(" · ") + "</p>";
      html += '<h4>Is it genuine?</h4><p>Check the Document Identification Number on the notice using Authenticate notice/order issued by ITD on the <a href="https://www.incometax.gov.in/iec/foportal/" rel="noopener">e-filing portal</a>. Never pay through a link in a message.</p></div>';
      var more = f.others.length ? ["Other possible matches: " + f.others.map(function (o) { return TB.esc(o.name); }).join("; ") + ". Pick one above to see it."] : [];
      return {
        verdict: "<em>" + n.name + "</em>",
        sub: "Section " + sec + ".",
        html: html,
        notes: more,
        n: { level: n.level, matched: list.indexOf(n) },
        text: n.name + " (section " + sec + ")\nDeadline: " + T.strip(n.deadline) + "\nMeans: " + T.strip(n.what),
        share: "Income tax notice: " + n.name + ". Deadline: " + T.strip(n.deadline)
      };
    }
  });
})();

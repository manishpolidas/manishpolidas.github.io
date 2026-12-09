/* Tax quiz: three rounds of ten, one question at a time, instant feedback, score, WhatsApp share (text only).
   Progress lives in sessionStorage only. */
(function () {
  var D = JSON.parse(document.getElementById("tb-data").textContent);
  var R = D.rounds, KEY = "tb-quiz-v1";
  var app = document.getElementById("learn-app");
  var st = load();
  var cur = null; // round index in play

  function load() {
    try {
      var s = JSON.parse(sessionStorage.getItem(KEY));
      if (s && s.ans && s.ans.length === R.length) return s;
    } catch (e) { /* private mode or bad data: start fresh */ }
    return { ans: R.map(function () { return []; }) };
  }
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(st)); } catch (e) { /* ignore */ } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function score(r) { return st.ans[r].reduce(function (n, a, i) { return n + (a === R[r].qs[i].a ? 1 : 0); }, 0); }
  function answered(r) { return st.ans[r].length; }
  function isDone(r) { return answered(r) >= R[r].qs.length; }
  function total() { return R.reduce(function (n, _, i) { return n + score(i); }, 0); }
  function maxScore() { return R.reduce(function (n, r) { return n + r.qs.length; }, 0); }

  function home() {
    var h = '<div class="learn-rounds">';
    R.forEach(function (r, i) {
      var n = answered(i), done = isDone(i);
      var status = done ? '<span class="learn-score">Score ' + score(i) + ' of ' + r.qs.length + '</span>'
        : n ? '<span class="learn-score">' + n + ' of ' + r.qs.length + ' answered</span>' : "";
      var label = done ? "See result" : n ? "Continue" : "Start";
      h += '<div class="learn-round"><div><h2>Round ' + (i + 1) + ': ' + esc(r.name) + '</h2><p>' + esc(r.blurb) + ' ' + r.qs.length + ' questions.</p></div>' +
        '<div>' + status + ' <button type="button" class="btn" data-go="' + i + '">' + label + '</button>' +
        (n ? ' <button type="button" class="btn ghost" data-redo="' + i + '">Start over</button>' : "") + '</div></div>';
    });
    h += "</div>";
    if (R.every(function (_, i) { return isDone(i); })) {
      h += '<p class="plate learn-q"><b>All three rounds: ' + total() + ' of ' + maxScore() + '.</b> ' +
        '<button type="button" class="btn ghost" data-share="all">Share on WhatsApp</button></p>';
    }
    app.innerHTML = h;
  }

  function question() {
    var r = R[cur], i = st.ans[cur].length, q = r.qs[i];
    if (!q) return done();
    var pct = Math.round(100 * i / r.qs.length);
    var h = '<section class="plate learn-q" aria-labelledby="learn-qh">' +
      '<div class="learn-bar" aria-hidden="true"><i style="width:' + pct + '%"></i></div>' +
      '<p class="learn-meta">Round ' + (cur + 1) + ': ' + esc(r.name) + ' &middot; Question ' + (i + 1) + ' of ' + r.qs.length + '</p>' +
      '<h2 id="learn-qh" tabindex="-1">' + esc(q.q) + '</h2><div class="learn-opts" role="group" aria-labelledby="learn-qh">';
    q.o.forEach(function (o, k) {
      h += '<button type="button" class="learn-opt" data-k="' + k + '"><span class="learn-mark" aria-hidden="true"></span>' + esc(o) + '</button>';
    });
    h += '</div><div id="learn-fb" role="status"></div></section>' +
      '<p><button type="button" class="btn ghost" data-home="1">Back to the rounds</button></p>';
    app.innerHTML = h;
    var hd = document.getElementById("learn-qh");
    if (hd) hd.focus({ preventScroll: true });
  }

  function pick(k) {
    var r = R[cur], i = st.ans[cur].length, q = r.qs[i];
    if (!q) return;
    st.ans[cur].push(k);
    save();
    var ok = k === q.a;
    [].forEach.call(app.querySelectorAll(".learn-opt"), function (b) {
      var n = +b.getAttribute("data-k");
      b.disabled = true;
      if (n === q.a) { b.classList.add("learn-right"); b.querySelector(".learn-mark").textContent = "✓"; }
      else if (n === k) { b.classList.add("learn-wrong"); b.querySelector(".learn-mark").textContent = "✗"; }
    });
    var last = i + 1 >= r.qs.length;
    var fb = document.getElementById("learn-fb");
    fb.innerHTML = '<div class="learn-fb ' + (ok ? "learn-yes" : "learn-no") + '"><b>' + (ok ? "Correct." : "Not quite. The answer is: " + esc(q.o[q.a])) + '</b>' +
      '<p>' + esc(q.why) + '</p><p><a class="lnk" href="' + esc(q.href) + '">' + esc(q.lt) + '</a></p></div>' +
      '<div class="learn-next"><button type="button" class="btn" id="learn-nextb" data-next="1">' + (last ? "See your score" : "Next question") + '</button></div>';
    document.getElementById("learn-nextb").focus();
  }

  function done() {
    var r = R[cur], s = score(cur), n = r.qs.length;
    var verdict = s === n ? "Full marks." : s >= n * 0.8 ? "Very good." : s >= n * 0.5 ? "A fair start." : "Worth a read.";
    var miss = [], seen = {};
    r.qs.forEach(function (q, i) {
      if (st.ans[cur][i] !== q.a && !seen[q.href]) { seen[q.href] = 1; miss.push(q); }
    });
    var h = '<section class="plate learn-q" aria-labelledby="learn-qh"><p class="learn-meta">Round ' + (cur + 1) + ': ' + esc(r.name) + '</p>' +
      '<h2 id="learn-qh" tabindex="-1">Your score</h2><p class="learn-big">' + s + ' of ' + n + '</p><p>' + verdict + '</p>';
    if (miss.length) {
      h += '<p><b>Read next</b>, for the ones you missed:</p><ul class="learn-read">';
      miss.forEach(function (q) { h += '<li><a href="' + esc(q.href) + '">' + esc(q.lt) + '</a></li>'; });
      h += "</ul>";
    } else {
      h += '<p>Nothing missed. Try <a href="' + location.pathname.replace(/quiz\/?$/, "") + 'myths/">the tax myths</a> next.</p>';
    }
    h += '<div class="learn-next"><button type="button" class="btn" data-share="' + cur + '">Share on WhatsApp</button>';
    if (cur + 1 < R.length) h += '<button type="button" class="btn ghost" data-go="' + (cur + 1) + '">Next round</button>';
    h += '<button type="button" class="btn ghost" data-redo="' + cur + '">Try this round again</button>' +
      '<button type="button" class="btn ghost" data-home="1">All rounds</button></div></section>';
    app.innerHTML = h;
    var hd = document.getElementById("learn-qh");
    if (hd) hd.focus({ preventScroll: true });
  }

  function share(w) {
    var url = (TB.site || "https://manishpolidas.github.io/taxbachat") + "/quiz/", text;
    if (w === "all") {
      text = "I scored " + total() + " of " + maxScore() + " on the TaxBachat tax quiz for 2026-27. How much do you know? " + url;
    } else {
      text = "I scored " + score(+w) + " of " + R[+w].qs.length + " in Round " + (+w + 1) + " (" + R[+w].name + ") of the TaxBachat tax quiz. Try it: " + url;
    }
    TB.whatsapp(text);
  }

  app.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("button");
    if (!b) return;
    var nav = true;
    if (b.hasAttribute("data-k")) { pick(+b.getAttribute("data-k")); nav = false; }
    else if (b.hasAttribute("data-next")) { if (st.ans[cur].length >= R[cur].qs.length) done(); else question(); }
    else if (b.hasAttribute("data-go")) { cur = +b.getAttribute("data-go"); if (isDone(cur)) done(); else question(); }
    else if (b.hasAttribute("data-redo")) { cur = +b.getAttribute("data-redo"); st.ans[cur] = []; save(); question(); }
    else if (b.hasAttribute("data-home")) home();
    else if (b.hasAttribute("data-share")) { share(b.getAttribute("data-share")); nav = false; }
    else nav = false;
    if (nav) window.scrollTo({ top: Math.max(0, app.getBoundingClientRect().top + window.scrollY - 80) });
  });

  // Resume where this tab left off.
  var open = -1;
  R.forEach(function (_, i) { if (open < 0 && answered(i) > 0 && !isDone(i)) open = i; });
  if (open >= 0) { cur = open; question(); } else home();
})();

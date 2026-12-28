/* The search on a language's own page (/hi/, /ur/ ...): finds the calculators listed on that page, by their names in the
   language or the English words in their addresses. ledger P2; markup in tools/languages.py. Nothing leaves the page. */
(function () {
  var D = document, q = D.getElementById("hq"), box = D.getElementById("hres"), sec = D.getElementById("calculators");
  if (!q || !box || !sec) return;
  var norm = function (s) { return s.normalize("NFC").toLowerCase().replace(/[\s\-/()\[\]:,.–—]+/g, " ").trim(); };
  var cards = [].slice.call(sec.querySelectorAll(".tcards a")).map(function (a) {
    return { a: a, t: norm(a.textContent + " " + a.getAttribute("href").split("/").slice(-2)[0]), n: norm(a.querySelector("b").textContent) };
  });
  var say = D.getElementById("hsay"), timer = 0;
  function draw() {
    clearTimeout(timer);
    say.textContent = "";
    var ws = norm(q.value).split(" ").filter(Boolean);
    box.textContent = "";
    box.hidden = !ws.length;
    if (!ws.length) return;
    var all = function (s) { return ws.every(function (w) { return s.indexOf(w) >= 0; }); };
    var hit = cards.filter(function (c) { return all(c.t); });
    hit.sort(function (x, y) { return all(y.n) - all(x.n) || cards.indexOf(x) - cards.indexOf(y); });
    var ul = D.createElement("ul");
    hit.slice(0, 8).forEach(function (c) { ul.appendChild(D.createElement("li")).appendChild(c.a.cloneNode(true)); });
    if (hit.length !== 1) {
      var m = D.createElement("a");   // every calculator, in the language's own words
      m.className = "hall";
      m.href = "#calculators";
      m.innerHTML = sec.querySelector("h2").innerHTML;
      ul.appendChild(D.createElement("li")).appendChild(m);
    }
    box.appendChild(ul);
    timer = setTimeout(function () { say.textContent = hit.length; }, 600);
  }
  q.addEventListener("input", draw);
  q.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && q.value) { q.value = ""; draw(); e.preventDefault(); }
    if (e.key === "ArrowDown") { var a = box.querySelector("a"); if (a) { a.focus(); e.preventDefault(); } }
  });
  q.form.addEventListener("submit", function (e) {
    e.preventDefault();
    draw();
    var a = box.querySelector("a");
    if (a) a.focus(); else location.hash = "#calculators";
  });
  function here() { if (location.hash === "#find") q.focus(); }
  window.addEventListener("hashchange", here);
  here();
  if (q.value) draw();
})();

/* The deadline widget page: audience picker, live preview and the copyable iframe code. */
(function () {
  var who = document.getElementById("pt-who"), num = document.getElementById("pt-n"), frame = document.getElementById("pt-frame"),
    code = document.getElementById("pt-code"), copy = document.getElementById("pt-copy"), ok = document.getElementById("pt-ok");
  if (!who || !frame) return;
  var data = JSON.parse(document.getElementById("tb-data").textContent);
  var HEIGHT = { 1: 130, 2: 215, 3: 300 };
  var NAME = { salaried: "salaried people", business: "business owners", senior: "senior citizens", all: "everyone" };

  function src(abs) {
    var base = abs ? document.documentElement.getAttribute("data-site") + "/" : document.documentElement.getAttribute("data-base");
    return base + data.embed + "?who=" + who.value + "&n=" + num.value;
  }
  function snippet() {
    return '<iframe src="' + src(true) + '"\n  title="Next income tax deadlines for ' + NAME[who.value] + ', from TaxBachat"\n  width="100%" height="' +
      HEIGHT[num.value] + '" style="border:0;max-width:420px" loading="lazy"></iframe>';
  }
  function update() {
    var u = src(false), h = HEIGHT[num.value];
    if (frame.getAttribute("src") !== u) frame.setAttribute("src", u);
    frame.style.height = h + "px";
    code.value = snippet();
    ok.textContent = "";
  }
  who.addEventListener("change", update);
  num.addEventListener("change", update);
  copy.addEventListener("click", function () {
    var done = function () { ok.textContent = "Copied."; };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(code.value).then(done, function () { code.select(); document.execCommand("copy"); done(); });
    else { code.select(); try { document.execCommand("copy"); done(); } catch (e) { ok.textContent = "Select the code and copy it."; } }
  });
  var P = new URLSearchParams(location.search);
  if (AUD(P.get("who"))) who.value = P.get("who");
  if (/^[123]$/.test(P.get("n") || "")) num.value = P.get("n");
  function AUD(x) { return x === "salaried" || x === "business" || x === "senior" || x === "all"; }
  update();
  window.TBWidget = { snippet: snippet, update: update };
})();

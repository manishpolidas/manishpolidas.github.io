/* TaxBachat: My list. Kept in this browser; a link carries it to another device. */
(function () {
  var TB = window.TB;
  var box = document.getElementById("mylist");
  var keep = document.getElementById("keep");
  var D = JSON.parse(document.getElementById("tb-list").textContent);
  var B = D.breaks, DL = D.deadlines;
  var ORDER = { dec15: 1, dec31: 2, mar15: 3, mar31: 4, itr: 5, event: 6, "": 9 };
  var msg = "";

  // A shared link: #l=slug,slug adds those breaks to this browser's list.
  var m = /#l=([\w,-]+)/.exec(location.hash);
  if (m) {
    var added = 0;
    m[1].split(",").forEach(function (s) {
      if (B[s] && TB.list.indexOf(s) < 0) { TB.list.push(s); added++; }
    });
    TB.saveList();
    history.replaceState(null, "", location.pathname);
    msg = added ? "Added " + added + (added === 1 ? " break" : " breaks") + " from the link you opened." : "Everything in that link was already on your list.";
  }

  function items() {
    return TB.list.filter(function (s) { return B[s]; }).map(function (s) {
      var b = B[s];
      return { s: s, name: b[0], line: b[1], d: b[2], up: b[3], st: b[4], rg: b[5] };
    }).sort(function (a, b) { return ORDER[a.d] - ORDER[b.d] || b.up - a.up; });
  }
  function shareUrl(list) {
    return TB.site + "/my-list/#l=" + list.map(function (x) { return x.s; }).join(",");
  }
  function render() {
    var n = items();
    if (!n.length) {
      box.innerHTML = '<p class="none">Nothing saved yet. Press Save on any break.' + (msg ? " " + TB.esc(msg) : "") + "</p>";
      keep.innerHTML = "";
      keep.hidden = true;
      return;
    }
    var dated = n.filter(function (x) { return DL[x.d] && DL[x.d].iso && x.st === "open" && TB.daysLeft(DL[x.d].iso) >= 0; });
    box.innerHTML = (msg ? '<p class="small" role="status">' + TB.esc(msg) + "</p>" : "") +
      '<div class="acts2">' +
      (dated.length ? '<button class="btn" id="ics">Add ' + dated.length + (dated.length === 1 ? " deadline" : " deadlines") + " to my calendar</button>" : "") +
      '<button class="btn ghost" id="cp">Copy for my agent</button>' +
      '<button class="btn ghost" id="wa">Share on WhatsApp</button></div>' +
      (dated.length ? '<p class="small">The calendar file reminds you a week before each deadline and the day before. Breaks without a date stay off it.</p>' : "") +
      '<div class="hl" style="margin-top:18px">' + n.map(function (x) {
        var right = x.up ? TB.inr(x.up) : DL[x.d] ? (DL[x.d].iso ? "By " : "") + DL[x.d].label : "Any time";
        return '<div class="hr"><a href="' + TB.base + x.s + '/"' + (x.st === "ended" ? ' class="ended"' : "") + "><b>" + TB.esc(x.name) +
          "</b><i>" + TB.esc(x.line) + "</i><span" + (x.up ? "" : ' class="m"') + ">" + right + "</span></a>" +
          '<button class="x" data-rm="' + x.s + '">Remove</button></div>';
      }).join("") + "</div>";
    keep.hidden = false;
    keep.innerHTML = "<h2>Keep this list</h2><p>Nothing is stored on a server: your list lives in this browser. To open it on your phone or send it to family or your CA, use this link.</p>" +
      '<div class="acts2"><button class="btn" id="cl">Copy the link</button></div><p class="small" style="overflow-wrap:anywhere">' + TB.esc(shareUrl(n)) + "</p>";

    var ics = document.getElementById("ics");
    if (ics) ics.onclick = function () {
      TB.ics(dated.map(function (x) { return { slug: x.s, name: x.name, line: x.line, iso: DL[x.d].iso }; }), "my-tax-breaks.ics");
    };
    document.getElementById("cp").onclick = function () {
      TB.copyText("I'm attaching last year's ITR, my Form 16 (now Form 130) and my AIS. These are tax breaks I'm considering for tax year 2026-27 in India. " +
        "For each, tell me whether it fits me, what it's worth on my numbers, whether it works in the regime that suits me, and exactly what to do; read its page for the rules.\n\n" +
        n.map(function (x) { return "- " + x.name + ": " + x.line + " " + TB.site + "/" + x.s + "/"; }).join("\n"), this);
    };
    document.getElementById("wa").onclick = function () {
      TB.whatsapp("My tax-saving list for 2026-27:\n" + n.map(function (x) { return "• " + x.name; }).join("\n") + "\n\nOpen it: " + shareUrl(n));
    };
    document.getElementById("cl").onclick = function () { TB.copyText(shareUrl(n), this); };
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("[data-rm]");
    if (!b) return;
    TB.toggle(b.getAttribute("data-rm"));
    msg = "";
    render();
  });
  TB.onFresh.push(render);
  render();
})();

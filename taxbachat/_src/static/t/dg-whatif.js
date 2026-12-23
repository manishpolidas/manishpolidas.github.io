/* TaxBachat: one-click what-if chips for the salary simulator and the old vs new calculator.
   The page hands over a backend: run(id) works the chip out on a COPY of the person's numbers and returns
   { old: {tax0, tax1, dTax, dHand, put}, new: {...}, lines: [[what, from, to]], keep: function | null }.
   Nothing the person typed changes until they press "Keep these values". */
(function () {
  var TB = window.TB;
  var W = TB.whatifUI = {};
  var inr = function (n) { return TB.inr(n, true); };

  // The chips, in the order shown. "undo" clears the chip.
  W.CHIPS = [
    ["c80", "Max 80C"],
    ["nps", "Add NPS ₹50,000"],
    ["d80", "Add 80D"],
    ["combo", "Max 80C + NPS + 80D"],
    ["home", "Add home loan ₹2 lakh interest"],
    ["enps", "Employer NPS 14%"],
    ["undo", "Undo"]
  ];

  // A change as a signed amount: −₹46,800, +₹5,000, or ±0.
  W.signed = function (n) {
    n = Math.round(n);
    return n === 0 ? "±0" : (n < 0 ? "−" : "+") + inr(Math.abs(n));
  };

  // The one-line summary: "Old regime −₹46,800, new regime ±0 in tax".
  W.summary = function (r) {
    return "Old regime " + W.signed(r.old.dTax) + ", new regime " + W.signed(r.new.dTax) + " in tax";
  };

  // The change in tax and take-home for one regime.
  // Take-home is salary and other income less tax, before any savings you choose to make;
  // pay your employer moves into NPS (mv) comes out of it too.
  W.shape = function (tax0, tax1, mv, put) {
    var dTax = tax1 - tax0;
    return { tax0: tax0, tax1: tax1, dTax: dTax, dHand: -dTax - (mv || 0), put: put || 0, mv: mv || 0 };
  };

  function css() {
    if (document.getElementById("wi-css")) return;
    var s = document.createElement("style");
    s.id = "wi-css";
    s.textContent =
      ".wi{margin:20px 0 0;padding:14px;border:1px solid var(--rule);background:var(--face)}" +
      ".wi h3{margin:0 0 4px;font-size:1.05rem}.wi>p{margin:0 0 10px;color:var(--muted);font-size:.9rem}" +
      ".wi-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}" +
      ".wi-chips button{min-height:40px;padding:6px 12px;border:1px solid var(--rule);background:var(--paper);color:var(--ink);font:inherit;font-size:.9rem;cursor:pointer}" +
      ".wi-chips button[aria-pressed=true]{background:var(--ink);color:var(--onInk);border-color:var(--ink)}" +
      ".wi-chips button:disabled{opacity:.5;cursor:default}" +
      ".wi-res[hidden]{display:none}.wi-sum{margin:0 0 8px;font-weight:600}" +
      ".wi-two{display:grid;grid-template-columns:1fr 1fr;gap:10px}" +
      ".wi-two>div{border:1px solid var(--hair);padding:10px;background:var(--paper)}" +
      ".wi-two small{display:block;color:var(--muted)}.wi-two b{font-size:1.15rem}" +
      ".wi-two p{margin:6px 0 0;font-size:.88rem}" +
      ".wi-neg b{color:var(--green)}.wi-pos b{color:var(--red)}" +
      ".wi-ch{margin:10px 0 0;font-size:.88rem;color:var(--muted)}" +
      ".wi-act{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 0}" +
      "@media(max-width:520px){.wi-two{grid-template-columns:1fr}}";
    document.head.appendChild(s);
  }

  function box(name, x) {
    var cls = x.dTax < 0 ? "wi-neg" : x.dTax > 0 ? "wi-pos" : "";
    var h = "<div><small>" + name + "</small><p class=\"" + cls + "\" style=\"margin:0\">Tax <b>" + W.signed(x.dTax) + "</b></p>" +
      "<p>Take-home <b>" + W.signed(x.dHand) + "</b> a year</p>" +
      "<p><small>Tax " + inr(x.tax0) + " to " + inr(x.tax1) + "</small></p>";
    if (x.put > 0) h += "<p><small>You put in " + inr(x.put) + " of your own money</small></p>";
    else if (x.mv > 0) h += "<p><small>" + inr(x.mv) + " of your pay goes into NPS</small></p>";
    return h + "</div>";
  }

  // Put the panel after opts.after. opts: {after, run(id), ready(): bool, keepLabel}
  // Returns {refresh(): redraw the active chip against the current numbers}.
  W.mount = function (opts) {
    css();
    var host = document.createElement("section");
    host.className = "wi";
    host.setAttribute("aria-label", "What if");
    host.innerHTML = "<h3>What if you…</h3><p>Try one change at a time. Your numbers above stay as they are until you keep it.</p>" +
      '<div class="wi-chips" role="group" aria-label="What-if changes">' +
      W.CHIPS.map(function (c) { return '<button type="button" data-wi="' + c[0] + '" aria-pressed="false">' + c[1] + "</button>"; }).join("") +
      '</div><div class="wi-res" aria-live="polite" hidden></div>';
    opts.after.parentNode.insertBefore(host, opts.after.nextSibling);
    var res = host.querySelector(".wi-res"), active = null;
    // Inside the calculator's own live result (old-vs-new), that region already reads the answer out: a second live
    // region nested in it would say it twice.
    if (host.parentNode.closest('[aria-live]:not([aria-live="off"]),[role=status],[role=alert],[role=log]')) res.removeAttribute("aria-live");

    function draw() {
      host.querySelectorAll(".wi-chips [data-wi]").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-wi") === active));
        b.disabled = !opts.ready() && b.getAttribute("data-wi") !== "undo";
      });
      if (!active || !opts.ready()) { res.hidden = true; res.innerHTML = ""; return; }
      var r = opts.run(active);
      res.hidden = false;
      var h = '<p class="wi-sum">' + TB.esc(W.summary(r)) + ".</p><div class=\"wi-two\">" + box("Old regime", r.old) + box("New regime", r.new) + "</div>";
      if (r.lines && r.lines.length) {
        h += '<p class="wi-ch">What changes in this copy: ' + r.lines.map(function (l) {
          return TB.esc(l[0]) + " " + inr(l[1]) + " to " + inr(l[2]);
        }).join("; ") + ".</p>";
      }
      if (r.note) h += '<p class="wi-ch">' + TB.esc(r.note) + "</p>";
      h += '<p class="wi-ch">Take-home is salary and other income less tax, before what you choose to save.</p>';
      h += '<div class="wi-act">' + (r.keep ? '<button type="button" class="btn" data-wik="1">' + TB.esc(opts.keepLabel || "Keep these values") + "</button>" : "") +
        '<button type="button" class="btn ghost" data-wi="undo">Undo</button></div>';
      res.innerHTML = h;
    }
    host.addEventListener("click", function (e) {
      var k = e.target.closest("[data-wik]");
      if (k) {
        var r = active && opts.run(active);
        if (r && r.keep) r.keep();
        active = null; draw();
        return;
      }
      var b = e.target.closest("[data-wi]");
      if (!b || b.disabled) return;
      active = b.getAttribute("data-wi") === "undo" ? null : b.getAttribute("data-wi");
      draw();
    });
    draw();
    return { refresh: draw };
  };
})();

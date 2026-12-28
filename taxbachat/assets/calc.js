/* TaxBachat: old regime or new regime, for tax year 2026-27 (resident individuals). */
(function () {
  var TB = window.TB;
  var $ = function (s) { return document.querySelector(s); };

  var totalTax = TB.tax.total, num = TB.tax.num, L = TB.tax.L;

  var F = {}, ids = ["gross", "basic", "other", "enps", "hra", "rent", "c80", "nps1b", "d80", "d80p", "lta", "home", "e80", "g80", "oth", "pt"];
  ids.forEach(function (id) { F[id] = document.getElementById(id); });
  var state = { age: 0, emp: "pvt", city: "big", parsen: "no" };

  // A field holds a figure (0 included), not blank and not something the parser can't read.
  function given(el) { var info = {}; TB.tax.parse(el.value, { info: info }); return el.value.trim() !== "" && !info.bad; }
  function read() {
    var v = {};
    ids.forEach(function (id) { v[id] = num(F[id].value); });
    v.basicGiven = given(F.basic);   // a typed 0 is 0: no HRA exemption, no employer NPS room
    return v;
  }
  // Basic pay: as typed, 0 included; blank (or not passed) is half the salary.
  function basicOf(v) { return v.basicGiven || v.basic ? v.basic : Math.round(v.gross * 0.5); }
  function compute(v, st) {
    st = st || state;
    var age = st.age;
    var hasSalary = v.gross > 0;
    var basic = basicOf(v);
    var npsNew = Math.min(v.enps, Math.round(basic * 0.14));
    var npsOld = Math.min(v.enps, Math.round(basic * (st.emp === "govt" ? 0.14 : 0.1)));
    var hraEx = Math.max(0, Math.min(v.hra, Math.max(0, v.rent - basic * 0.1), basic * (st.city === "big" ? 0.5 : 0.4)));
    // Your own NPS over ₹50,000 counts under 80CCD(1), up to 10% of basic, inside the 80C limit (TB.tax.npsOwn).
    var nps = TB.tax.npsOwn(v.nps1b, basic * 0.1, v.c80);
    var oldDed = {
      "Standard deduction": hasSalary ? Math.min(L.stdOld, v.gross) : 0,
      "Professional tax": Math.min(v.pt, 2500),
      "HRA exemption": Math.round(hraEx),
      "80C": Math.min(v.c80, L.c80),
      "NPS, 80CCD(1B)": nps.b1,
      "NPS over ₹50,000, 80CCD(1), within the 80C limit": Math.round(nps.ccd1In),
      "Health insurance, 80D (you and family)": Math.min(v.d80, age >= 60 ? L.d80Senior : L.d80),
      "Health insurance, 80D (parents)": Math.min(v.d80p || 0, st.parsen === "yes" ? L.d80Senior : L.d80),
      "Leave travel allowance": v.lta || 0,
      "Home loan interest": Math.min(v.home, L.home24b),
      "Education loan, 80E": v.e80,
      "Donations, 80G": v.g80,
      "Other deductions": v.oth,
      "Employer NPS, 80CCD(2)": npsOld
    };
    var newDed = {
      "Standard deduction": hasSalary ? Math.min(L.stdNew, v.gross) : 0,
      "Employer NPS, 80CCD(2)": npsNew
    };
    var sum = function (o) { return Object.keys(o).reduce(function (a, k) { return a + o[k]; }, 0); };
    var income = v.gross + v.other;
    var oldTI = Math.max(0, income - sum(oldDed)), newTI = Math.max(0, income - sum(newDed));
    var oldTax = totalTax(oldTI, "old", age), newTax = totalTax(newTI, "new", age);
    // Old-regime deductions (beyond the standard deduction) at which the two cost the same.
    var fixedOld = oldDed["Standard deduction"];
    var be = null;
    if (totalTax(Math.max(0, income - fixedOld), "old", age) > newTax) {
      var lo = 0, hi = income;
      if (totalTax(Math.max(0, income - fixedOld - hi), "old", age) <= newTax) {
        for (var i = 0; i < 40; i++) {
          var mid = (lo + hi) / 2;
          if (totalTax(Math.max(0, income - fixedOld - mid), "old", age) > newTax) lo = mid; else hi = mid;
        }
        be = Math.ceil(hi - 1e-6);
        if (be % 1000 === 999) be += 1;   // same rounding as the salary pages and the breakeven finder
      }
    } else be = 0;
    return { oldDed: oldDed, newDed: newDed, oldTI: oldTI, newTI: newTI, oldTax: oldTax, newTax: newTax,
      oldClaim: sum(oldDed) - fixedOld, be: be, income: income };
  }
  // ---- round 96 F8: deductions are asked for only when they can change which regime is cheaper. They can't when the
  // new regime's tax is already nil, or when the old regime wins with none. Anything already typed there stays in view.
  var DED = ["hra", "rent", "c80", "nps1b", "d80", "d80p", "lta", "home", "e80", "g80", "oth", "pt"], PAY = ["other", "basic", "enps"];
  function filled(a) { return a.some(function (id) { return F[id].value.trim() !== ""; }); }
  // Round 102 G1: a choice changed from its first answer counts as filled in too, so it is never out of sight.
  function dedFilled() { return filled(DED) || state.city !== "big" || state.parsen !== "no"; }
  function askDed(r) {
    var d = $("#cded");
    if (d) d.hidden = !(r.income && r.newTax > 0 && r.be !== 0) && !dedFilled() && !d.contains(document.activeElement);
  }
  // Round 102 G1: beside the closed deductions, how much the old regime needs. Figures are compute()'s own (r.be,
  // r.oldClaim), the ones in the hint under the answer. In English on every language version (lang="en-IN" on #cbe).
  function needLine(r) {
    var p = $("#cbe");
    if (!p) return;
    p.hidden = !(r.income && r.newTax > 0 && r.be);
    p.textContent = p.hidden ? "" : "The old regime wins only if your deductions pass " + TB.inr(r.be, true) + ", beyond the standard deduction. " +
      (r.oldClaim ? "Yours come to " + TB.inr(r.oldClaim, true) + "." : "Not close? Skip this part.");
  }
  function openFilled() {
    var d = $("#cded"), p = $("#cpay");
    if (d) d.open = dedFilled();
    if (p) p.open = filled(PAY) || state.emp !== "pvt";
  }
  // ---- end round 96
  function dl(o) {
    return Object.keys(o).filter(function (k) { return o[k]; }).map(function (k) {
      return "<dt>" + TB.esc(k) + "</dt><dd>" + TB.inr(o[k], true) + "</dd>";
    }).join("");
  }
  // "How we worked it out": each regime from income to tax, then the difference, which is the headline figure.
  function work(r, win, diff) {
    var w = $("#cworkw"), v = read();
    if (!w) return;
    w.hidden = !r.income;
    if (w.hidden) return;
    var amt = function (n) { return n <= -0.5 ? "−" + TB.inr(-n, true) : TB.inr(n, true); };
    var steps = [];
    [["old", r.oldDed, r.oldTI, r.oldTax], ["new", r.newDed, r.newTI, r.newTax]].forEach(function (x) {
      steps.push([x[0] === "old" ? "Old regime" : "New regime", "", ""]);
      if (v.gross) steps.push(["Gross salary", "", v.gross]);
      if (v.other) steps.push(["Other income", "", v.other]);
      Object.keys(x[1]).forEach(function (k) { if (x[1][k]) steps.push([k, "", -x[1][k]]); });
      steps.push(["Taxable income", "", x[2]], ["Tax in the " + x[0] + " regime", "With the rebate, surcharge and 4% cess", x[3]]);
    });
    steps.push(win ? ["Saving in the " + win + " regime", "The difference between the two", diff] : ["Difference", "Both regimes cost the same", 0]);
    $("#cwork").innerHTML = steps.map(function (s) {
      return "<li><b>" + TB.esc(s[0]) + "</b>" + (s[1] ? "<span>" + s[1] + "</span>" : "") + (s[2] !== "" ? "<em>" + amt(s[2]) + "</em>" : "") + "</li>";
    }).join("");
  }
  function render() {
    var v = read();
    var r = compute(v);
    askDed(r);
    needLine(r);
    var diff = Math.abs(r.oldTax - r.newTax);
    var win = r.oldTax < r.newTax ? "old" : r.newTax < r.oldTax ? "new" : "";
    $("#verdict").innerHTML = !r.income ? "Enter your salary to compare."
      : win ? "The <em>" + win + " regime</em> saves you " + TB.inr(diff, true) + " a year."
      : "Both regimes cost the same.";
    $("#verdict").parentNode.toggleAttribute("data-empty", !r.income);   // no answer yet: no buttons or small print (site.css)
    $("#sub").textContent = !r.income ? "" : "That is " + TB.inr(Math.round(diff / 12), true) + " a month of TDS. Tax year " + TB.year() + ", including 4% cess" +
      (r.income > 5e6 ? " and surcharge" : "") + ".";
    var max = Math.max(r.oldTax, r.newTax, 1);
    $("#oldBox").className = win === "old" ? "win" : "";
    $("#newBox").className = win === "new" ? "win" : "";
    // Round 62: nothing typed yet shows a dash, not a ₹0 tax (as the other calculators' empty state).
    $("#oldTax").textContent = r.income ? TB.inr(r.oldTax, true) : "—";
    $("#newTax").textContent = r.income ? TB.inr(r.newTax, true) : "—";
    $("#oldBar").style.width = (r.oldTax / max) * 100 + "%";
    $("#newBar").style.width = (r.newTax / max) * 100 + "%";
    $("#oldDl").innerHTML = !r.income ? "" : dl(r.oldDed) + "<dt><b>Taxable income</b></dt><dd><b>" + TB.inr(r.oldTI, true) + "</b></dd>";
    $("#newDl").innerHTML = !r.income ? "" : dl(r.newDed) + "<dt><b>Taxable income</b></dt><dd><b>" + TB.inr(r.newTI, true) + "</b></dd>";
    var hint = "";
    if (r.income) {
      // Round 96: with no tax in the new regime the old one can only match it, so there is no break-even to name.
      if (!r.newTax && r.be !== 0 && !win) hint = "";
      else if (r.be === null || !r.newTax && r.be !== 0) hint = "<b>At this income the new regime wins whatever you claim.</b> Even deductions as large as your income would not make the old regime cheaper.";
      else if (r.be === 0) hint = "<b>The old regime is no dearer even with no deductions</b> at this income.";
      else if (win === "old") hint = "<b>Your old-regime deductions of " + TB.inr(r.oldClaim, true) + " beat the break-even point of " + TB.inr(r.be, true) + ".</b> Choose the old regime when you file, by the due date.";
      else hint = "<b>The old regime wins once your deductions pass " + TB.inr(r.be, true) + "</b> (beyond the standard deduction). You claim " + TB.inr(r.oldClaim, true) +
        (r.be - r.oldClaim > 0 ? ", " + TB.inr(r.be - r.oldClaim, true) + " short." : ".");
    }
    $("#hint").innerHTML = hint;
    $("#hint").hidden = !hint;
    work(r, win, diff);
    var cardBtn = $("#egcard");
    if (!cardBtn) {
      var wrap = document.createElement("div");
      wrap.className = "acts2";
      wrap.innerHTML = '<button type="button" class="btn ghost" id="egcard">Make a share card</button> <button type="button" class="btn ghost" id="egcopy">Copy result</button>' +
        ' <button type="button" class="btn ghost" id="egwa">Share on WhatsApp</button>';
      // The actions go straight under the headline, as on the tools.js calculators.
      var at = $("#sub");
      at.parentNode.insertBefore(wrap, at.nextSibling);
      cardBtn = $("#egcard");
      cardBtn.addEventListener("click", function () {
        var v2 = read(), r2 = compute(v2), w2 = r2.oldTax < r2.newTax ? "old" : "new";
        var o = r2.income && TB.card.saving(Math.abs(r2.oldTax - r2.newTax), "by choosing the " + (w2 === "new" ? "New" : "Old") + " regime", w2);
        if (o) TB.card(o);
      });
      $("#egcopy").addEventListener("click", function () {
        var t = $("#verdict").textContent + " " + $("#sub").textContent + " Old regime " + $("#oldTax").textContent + ", new regime " + $("#newTax").textContent + ". From TaxBachat: " + shareLink();
        TB.copyText(t, $("#egcopy"));
      });
      $("#egwa").addEventListener("click", function () { TB.whatsapp($("#verdict").textContent + " " + shareLink()); });
    }
    cardBtn.parentNode.hidden = !(r.income && diff > 0);
    if (TB.whatifPanel) TB.whatifPanel.refresh();
    try {
      var keep = { s: state };
      ids.forEach(function (id) { keep[id] = F[id].value; });
      var ks = JSON.stringify(keep);
      if (ks !== savedStr) { localStorage.setItem("tb-calc", ks); savedStr = ks; }
      TB.recent("old-vs-new", r.income > 0 ? keep : null, $("#verdict").textContent, ks !== lastRec);
      lastRec = ks;
    } catch (e) {}
  }
  var savedStr = null, lastRec = null;
  try { savedStr = lastRec = localStorage.getItem("tb-calc"); } catch (e) {}
  // The page address with what is typed, as the other calculators' "Copy link" builds it.
  function shareLink() {
    var p = [];
    ids.forEach(function (id) { var n = num(F[id].value); if (n || id === "basic" && given(F[id])) p.push((id === "gross" ? "salary" : id) + "=" + n); });
    ["age", "emp", "city", "parsen"].forEach(function (k) {
      var d = document.querySelector('[data-seg="' + k + '"] button');
      if (d && String(state[k]) !== d.getAttribute("data-v")) p.push(k + "=" + encodeURIComponent(state[k]));
    });
    return location.origin + location.pathname + (p.length ? "#?" + p.join("&") : "");
  }
  if ($("#clink")) $("#clink").addEventListener("click", function () { TB.copyText(shareLink(), this); });

  // ---- What-if chips. Each works on a COPY of what is typed and returns the change in tax and take-home in both regimes.
  // TB.whatifCalc(v, st, id): v the fields (numbers), st {age, emp, city}, id one of c80 nps d80 combo home enps.
  var WI_LABEL = { c80: "80C", nps1b: "Your own NPS", d80: "80D", home: "Home-loan interest", enps: "Employer NPS" };
  TB.whatifCalc = function (v, st, id) {
    var W = TB.whatifUI, w = {}, k;
    for (k in v) w[k] = v[k];
    var basic = basicOf(v);
    var d80Lim = st.age >= 60 ? L.d80Senior : L.d80;
    var want = {};
    if (id === "c80" || id === "combo") want.c80 = Math.max(v.c80, L.c80);
    if (id === "nps" || id === "combo") want.nps1b = Math.max(v.nps1b, L.nps1b);
    if (id === "d80" || id === "combo") want.d80 = Math.max(v.d80, d80Lim);
    if (id === "home") want.home = Math.max(v.home, L.home24b);
    if (id === "enps") want.enps = Math.max(v.enps, Math.round(basic * 0.14));
    var lines = [];
    Object.keys(want).forEach(function (f) { if (want[f] !== v[f]) { w[f] = want[f]; lines.push([WI_LABEL[f] || f, v[f], want[f]]); } });
    var a = compute(v, st), b = compute(w, st);
    var capO = Math.round(basic * (st.emp === "govt" ? 0.14 : 0.1)), capN = Math.round(basic * 0.14);
    var put = 0;
    ["c80", "nps1b", "d80"].forEach(function (f) {
      var c = f === "c80" ? L.c80 : f === "nps1b" ? L.nps1b : d80Lim;
      put += Math.max(0, Math.min(w[f], c) - Math.min(v[f], c));
    });
    var mvN = Math.max(0, Math.min(w.enps, capN) - Math.min(v.enps, capN)), mvO = Math.max(0, Math.min(w.enps, capO) - Math.min(v.enps, capO));
    var out = { old: W.shape(a.oldTax, b.oldTax, mvO, put), new: W.shape(a.newTax, b.newTax, mvN, 0), lines: lines, keep: lines.length ? "calc" : null };
    if (!lines.length) out.note = "You have already entered this much, so nothing changes.";
    else if (id !== "enps" && id !== "home") out.note = "The new regime has no deduction for this, so it stays as it is.";
    else if (id === "home") out.note = "Interest on a home you live in comes off only in the old regime. This assumes you pay at least ₹2 lakh of interest.";
    else out.note = "The new regime allows up to 14% of basic; the old allows " + (st.emp === "govt" ? "14%" : "10%") + ", so the old regime counts " + (st.emp === "govt" ? "all" : "less") + " of it.";
    out.want = want;
    return out;
  };
  (function mountWhatIf() {
    var base = document.currentScript && document.currentScript.src ? document.currentScript.src.replace(/[^\/]*$/, "") : TB.base + "assets/";
    var s = document.createElement("script");
    s.src = base + "t/dg-whatif.js?v=1bd8d010";
    s.onload = function () {
      var panel = TB.whatifUI.mount({
        after: $("#cworkw") || $("#hint"),
        ready: function () { return compute(read()).income > 0; },
        run: function (id) {
          var r = TB.whatifCalc(read(), state, id);
          if (r.keep) r.keep = function () {
            Object.keys(r.want).forEach(function (f) { F[f].value = r.want[f].toLocaleString("en-IN"); });
            render();
            // Round 102 G1: the fold that now holds the figure opens.
            [["#cded", DED], ["#cpay", PAY]].forEach(function (x) { var d = $(x[0]); if (d && filled(x[1])) d.open = true; });
          };
          return r;
        }
      });
      TB.whatifPanel = panel;
    };
    document.head.appendChild(s);
  })();

  function seg(name, val) {
    state[name] = name === "age" ? +val : val;
    document.querySelectorAll('[data-seg="' + name + '"] button').forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(val));
    });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-seg] button");
    if (!b) return;
    e.preventDefault();
    seg(b.parentNode.getAttribute("data-seg"), b.getAttribute("data-v"));
    render();
  });
  // ---- round 62 (result consistency): text the parser can't read gets the same note as on every tools.js calculator
  // (tools.js T.read): "Not understood: ...", under the field, tied to it with aria-describedby. Cleared once it reads.
  function badNote(el) {
    if (!el || !el.parentNode) return;
    var info = {}, h = el.parentNode.querySelector(".fhint");
    TB.tax.parse(el.value, { info: info });
    if (!info.bad && !h) return;
    if (!h) { h = document.createElement("small"); h.className = "fhint"; h.id = el.id + "-hint"; el.parentNode.appendChild(h); }
    var msg = info.bad ? "Not understood: type a number like 12,00,000 or 12 lakh. Minus signs are not accepted here." : "";
    h.textContent = msg; h.hidden = !msg;
    el.setAttribute("aria-invalid", msg ? "true" : "false");
    var db = (el.getAttribute("aria-describedby") || "").split(/\s+/).filter(Boolean);
    if (msg && db.indexOf(h.id) < 0) el.setAttribute("aria-describedby", db.concat(h.id).join(" "));
  }
  // ---- end round 62
  ids.forEach(function (id) {
    F[id].addEventListener("input", render);
    F[id].addEventListener("input", function () { badNote(F[id]); });
    F[id].addEventListener("blur", function () {
      if (!given(F[id]) && F[id].value.trim()) return;   // keep what can't be read, with its note, so it can be fixed
      var n = num(F[id].value);
      // A typed 0 for basic pay stays 0 (blank means half the salary); elsewhere 0 and blank are the same.
      F[id].value = n ? n.toLocaleString("en-IN") : id === "basic" && given(F[id]) ? "0" : "";
    });
  });
  $("#reset").addEventListener("click", function (e) {
    e.preventDefault();
    ids.forEach(function (id) { F[id].value = ""; badNote(F[id]); });
    seg("age", 0); seg("emp", "pvt"); seg("city", "big"); seg("parsen", "no");
    render();
    openFilled();
    try { localStorage.removeItem("tb-calc"); savedStr = lastRec = null; } catch (x) {}
    TB.recent("old-vs-new", null);
  });
  try {
    var saved = JSON.parse(localStorage.getItem("tb-calc") || "null");
    if (saved) {
      ids.forEach(function (id) { if (saved[id] != null) F[id].value = saved[id]; });
      if (saved.s) { seg("age", saved.s.age || 0); seg("emp", saved.s.emp || "pvt"); seg("city", saved.s.city || "big"); seg("parsen", saved.s.parsen || "no"); }
    }
  } catch (e) {}
  // A shared link: its figures go over what was saved; anything that is not a plain amount or a known choice is ignored.
  if (location.search) {
    var P = new URLSearchParams(location.search);
    ids.forEach(function (id) {
      var x = id === "gross" ? (P.get("salary") != null ? P.get("salary") : P.get("gross")) : P.get(id);
      if (x != null && /^\d{1,12}(\.\d+)?$/.test(x.trim()) && (+x > 0 || id === "basic")) F[id].value = Math.round(+x).toLocaleString("en-IN");
    });
    ["age", "emp", "city", "parsen"].forEach(function (k) {
      var x = P.get(k);
      if (x != null && /^[a-z0-9]{1,8}$/.test(x) && document.querySelector('[data-seg="' + k + '"] button[data-v="' + x + '"]')) seg(k, x);
    });
    try { history.replaceState(null, "", location.pathname + location.hash); } catch (e) {}
  }
  document.addEventListener("tb-year", render);
  render();
  openFilled();
  TB.printWire($("#cf"), $("#verdict").parentNode, $("#cprint"));
  // "How we worked it out" prints open, as on the tools.js calculators; it closes again after if it was closed.
  var wasOpen = null;
  window.addEventListener("beforeprint", function () { var w = $("#cworkw"); if (w && !w.hidden) { wasOpen = w.open; w.open = true; } });
  window.addEventListener("afterprint", function () { var w = $("#cworkw"); if (w && wasOpen === false) w.open = false; wasOpen = null; });
})();

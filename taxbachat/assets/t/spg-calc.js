/* Income tax on a salary: the small calculator at the top of each salary page. Runs TB.tax for both regimes.
   Prefilled from the page (data-salary); nothing leaves the browser. */
(function () {
  var f = document.getElementById("spg-f"), out = document.getElementById("spg-res");
  if (!f || !out || !window.TB || !TB.tax) return;
  var sal = document.getElementById("spg-sal"), set = document.getElementById("spg-set"),
    oth = document.getElementById("spg-oth"), age = document.getElementById("spg-age");
  // The sets of old-regime deductions the page tests, from TB.tax.L (as tools/salary_pages.py deduction_sets()):
  // 80C; 80C, 80D and own NPS under 80CCD(1B); and those with home-loan interest at the section 24(b) limit.
  var L = TB.tax.L, DN = L.c80 + L.d80 + L.nps1b;
  var SETS = { none: 0, c80: L.c80, c80dn: DN, loan: DN };
  var inr = function (n) { return TB.inr(n, true); };
  var PF = 0.06; // 12% of a basic pay assumed to be 50% of gross

  function cell(t) { var td = document.createElement("td"); td.textContent = t; return td; }
  function row(label, a, b) {
    var tr = document.createElement("tr"), th = document.createElement("th");
    th.scope = "row"; th.textContent = label;
    tr.appendChild(th); tr.appendChild(cell(a)); tr.appendChild(cell(b));
    return tr;
  }

  // Links to other tools carry the salary in their query (data-spg-q names the field); keep them in step.
  var cmp = document.getElementById("spg-cmp");
  function lakh(s) { return s >= 1e7 ? "₹" + +(s / 1e7).toFixed(2) + " crore" : "₹" + +(s / 1e5).toFixed(2) + " lakh"; }
  function links(s) {
    document.querySelectorAll("a[data-spg-q]").forEach(function (a) {
      a.href = a.href.split(/#?\?/)[0] + "#?" + a.getAttribute("data-spg-q") + "=" + s;
    });
    if (cmp) cmp.textContent = "Compare old and new regime at " + lakh(s);
  }

  function calc() {
    var s = TB.tax.parse(sal.value), extra = TB.tax.parse(oth.value);
    if (s) links(Math.round(s));
    out.textContent = "";
    if (!s) {
      var e = document.createElement("p"); e.className = "small"; e.textContent = "Enter a gross salary to see both regimes.";
      out.appendChild(e); return;
    }
    var k = set.value;
    var b = TB.tax.both({ salary: s, year: "2026-27", age: +age.value || 30, dedOld: (SETS[k] || 0) + extra, hp: k === "loan" ? -L.home24b : 0 });
    var n = b["new"], o = b.old, pf = Math.round(s * PF);
    var v = document.createElement("p"); v.className = "verdict";
    var em = document.createElement("em");
    em.textContent = n.total ? inr(n.total) : "Nil";
    v.appendChild(document.createTextNode("New regime tax: ")); v.appendChild(em);
    var sub = document.createElement("p"); sub.className = "small";
    sub.textContent = b.diff === 0 ? "Both regimes cost the same."
      : (b.best === "new" ? "The new regime costs " + inr(b.diff) + " less than the old regime here."
        : "The old regime costs " + inr(b.diff) + " less than the new regime here.");
    var tb = document.createElement("tbody");
    tb.appendChild(row("Taxable income", inr(n.ti), inr(o.ti)));
    tb.appendChild(row("Income tax with 4% cess", inr(n.total), inr(o.total)));
    tb.appendChild(row("Tax deducted each month, about", inr(n.total / 12), inr(o.total / 12)));
    tb.appendChild(row("Monthly take-home after tax and EPF", inr((s - n.total - pf) / 12), inr((s - o.total - pf) / 12)));
    var th = document.createElement("thead"), hr = document.createElement("tr");
    ["", "New regime", "Old regime"].forEach(function (t) { var h = document.createElement("th"); h.textContent = t; hr.appendChild(h); });
    th.appendChild(hr);
    var tbl = document.createElement("table"); tbl.className = "tt"; tbl.appendChild(th); tbl.appendChild(tb);
    var sc = document.createElement("div"); sc.className = "tscroll"; sc.appendChild(tbl);
    var note = document.createElement("p"); note.className = "small";
    note.textContent = "Take-home assumes your basic pay is 50% of gross and you pay 12% of it to EPF (" + inr(pf) + " a year). Professional tax and employer contributions are left out.";
    [v, sub, sc, note].forEach(function (x) { out.appendChild(x); });
  }

  // Round 62 (result consistency): text the parser can't read gets the same note as on the tools.js calculators.
  function badNote(el) {
    var info = {}, h = el.parentNode && el.parentNode.querySelector(".fhint");
    TB.tax.parse(el.value, { info: info });
    if (!el.parentNode || (!info.bad && !h)) return;
    if (!h) { h = document.createElement("small"); h.className = "fhint"; h.id = el.id + "-hint"; el.parentNode.appendChild(h); }
    var msg = info.bad ? "Not understood: type a number like 12,00,000 or 12 lakh. Minus signs are not accepted here." : "";
    h.textContent = msg; h.hidden = !msg;
    el.setAttribute("aria-invalid", msg ? "true" : "false");
    var db = (el.getAttribute("aria-describedby") || "").split(/\s+/).filter(Boolean);
    if (msg && db.indexOf(h.id) < 0) el.setAttribute("aria-describedby", db.concat(h.id).join(" "));
  }
  [sal, set, oth, age].forEach(function (el) { el.addEventListener("input", calc); el.addEventListener("change", calc); });
  [sal, oth].forEach(function (el) {
    el.addEventListener("input", function () { badNote(el); });
    el.addEventListener("blur", function () {
      var info = {}; TB.tax.parse(el.value, { info: info });
      if (info.bad) return;   // keep what can't be read, with its note, so it can be fixed
      var n = TB.tax.parse(el.value);
      el.value = n ? n.toLocaleString("en-IN") : "";
    });
  });
  var n0 = TB.tax.parse(sal.value);
  if (n0) sal.value = n0.toLocaleString("en-IN");
  calc();
  TB.printWire(f, document.getElementById("spg-out"), document.getElementById("spg-print"));
})();

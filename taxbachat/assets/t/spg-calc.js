/* Income tax on a salary: the small calculator at the top of each salary page. Runs TB.tax for both regimes.
   Prefilled from the page (data-salary); nothing leaves the browser. */
(function () {
  var f = document.getElementById("spg-f"), out = document.getElementById("spg-res");
  if (!f || !out || !window.TB || !TB.tax) return;
  var sal = document.getElementById("spg-sal"), set = document.getElementById("spg-set"),
    oth = document.getElementById("spg-oth"), age = document.getElementById("spg-age");
  var SETS = { none: 0, c80: 150000, c80dn: 225000, loan: 225000 };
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
      a.href = a.href.split("?")[0] + "?" + a.getAttribute("data-spg-q") + "=" + s;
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
    var b = TB.tax.both({ salary: s, year: "2026-27", age: +age.value || 30, dedOld: (SETS[k] || 0) + extra, hp: k === "loan" ? -200000 : 0 });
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

  [sal, set, oth, age].forEach(function (el) { el.addEventListener("input", calc); el.addEventListener("change", calc); });
  [sal, oth].forEach(function (el) {
    el.addEventListener("blur", function () {
      var n = TB.tax.parse(el.value);
      el.value = n ? n.toLocaleString("en-IN") : "";
    });
  });
  var n0 = TB.tax.parse(sal.value);
  if (n0) sal.value = n0.toLocaleString("en-IN");
  calc();
  TB.printWire(f, document.getElementById("spg-out"), document.getElementById("spg-print"));
})();

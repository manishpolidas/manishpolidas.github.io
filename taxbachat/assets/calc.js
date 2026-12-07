/* TaxBachat: old regime or new regime, for tax year 2026-27 (resident individuals). */
(function () {
  var TB = window.TB;
  var $ = function (s) { return document.querySelector(s); };

  var NEW = [[4e5, 0], [8e5, 0.05], [12e5, 0.1], [16e5, 0.15], [20e5, 0.2], [24e5, 0.25], [Infinity, 0.3]];
  function OLD(age) {
    if (age >= 80) return [[5e5, 0], [10e5, 0.2], [Infinity, 0.3]];
    return [[age >= 60 ? 3e5 : 2.5e5, 0], [5e5, 0.05], [10e5, 0.2], [Infinity, 0.3]];
  }
  function slabTax(inc, slabs) {
    var tax = 0, prev = 0;
    for (var i = 0; i < slabs.length; i++) {
      var top = slabs[i][0], r = slabs[i][1];
      if (inc > prev) tax += (Math.min(inc, top) - prev) * r;
      prev = top;
    }
    return tax;
  }
  // Tax before surcharge and cess, after the section 87A rebate (156 in the 2025 Act).
  function baseTax(inc, regime, age) {
    var tax = slabTax(inc, regime === "new" ? NEW : OLD(age));
    if (regime === "new") tax = inc <= 12e5 ? 0 : Math.min(tax, inc - 12e5);
    else if (inc <= 5e5) tax = Math.max(0, tax - 12500);
    return tax;
  }
  function sRate(inc, regime) {
    if (inc > 5e7 && regime === "old") return 0.37;
    if (inc > 2e7) return 0.25;
    if (inc > 1e7) return 0.15;
    if (inc > 5e6) return 0.1;
    return 0;
  }
  // Total tax with surcharge (and marginal relief on it) and 4% cess.
  function totalTax(inc, regime, age) {
    inc = Math.max(0, inc);
    var t = baseTax(inc, regime, age) * (1 + sRate(inc, regime));
    var lines = regime === "new" ? [5e6, 1e7, 2e7] : [5e6, 1e7, 2e7, 5e7];
    var th = lines.filter(function (x) { return inc > x; }).pop();
    if (th) t = Math.min(t, baseTax(th, regime, age) * (1 + sRate(th, regime)) + (inc - th));
    return Math.round(t * 1.04);
  }
  TB.totalTax = totalTax;

  function num(v) {
    if (v == null) return 0;
    var s = String(v).toLowerCase().replace(/[₹,\s]/g, "");
    var m = /^([\d.]+)(cr|crore|crores|l|lakh|lakhs|lac|lacs|k)?$/.exec(s);
    if (!m) return 0;
    var n = parseFloat(m[1]) || 0, u = m[2] || "";
    if (u[0] === "c") n *= 1e7;
    else if (u[0] === "l") n *= 1e5;
    else if (u === "k") n *= 1e3;
    return Math.round(n);
  }
  var F = {}, ids = ["gross", "basic", "other", "enps", "hra", "rent", "c80", "nps1b", "d80", "home", "e80", "g80", "oth", "pt"];
  ids.forEach(function (id) { F[id] = document.getElementById(id); });
  var state = { age: 0, emp: "pvt", city: "big" };

  function read() {
    var v = {};
    ids.forEach(function (id) { v[id] = num(F[id].value); });
    return v;
  }
  function compute(v) {
    var age = state.age;
    var hasSalary = v.gross > 0;
    var basic = v.basic || Math.round(v.gross * 0.4);
    var npsNew = Math.min(v.enps, Math.round(basic * 0.14));
    var npsOld = Math.min(v.enps, Math.round(basic * (state.emp === "govt" ? 0.14 : 0.1)));
    var hraEx = Math.max(0, Math.min(v.hra, Math.max(0, v.rent - basic * 0.1), basic * (state.city === "big" ? 0.5 : 0.4)));
    var oldDed = {
      "Standard deduction": hasSalary ? Math.min(50000, v.gross) : 0,
      "Professional tax": Math.min(v.pt, 2500),
      "HRA exemption": Math.round(hraEx),
      "80C": Math.min(v.c80, 150000),
      "NPS, 80CCD(1B)": Math.min(v.nps1b, 50000),
      "Health insurance, 80D": Math.min(v.d80, 100000),
      "Home loan interest": Math.min(v.home, 200000),
      "Education loan, 80E": v.e80,
      "Donations, 80G": v.g80,
      "Other deductions": v.oth,
      "Employer NPS, 80CCD(2)": npsOld
    };
    var newDed = {
      "Standard deduction": hasSalary ? Math.min(75000, v.gross) : 0,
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
        be = Math.ceil(hi / 100 - 1e-6) * 100;
      }
    } else be = 0;
    return { oldDed: oldDed, newDed: newDed, oldTI: oldTI, newTI: newTI, oldTax: oldTax, newTax: newTax,
      oldClaim: sum(oldDed) - fixedOld, be: be, income: income };
  }
  function dl(o) {
    return Object.keys(o).filter(function (k) { return o[k]; }).map(function (k) {
      return "<dt>" + TB.esc(k) + "</dt><dd>" + TB.inr(o[k], true) + "</dd>";
    }).join("");
  }
  function render() {
    var v = read();
    var r = compute(v);
    var diff = Math.abs(r.oldTax - r.newTax);
    var win = r.oldTax < r.newTax ? "old" : r.newTax < r.oldTax ? "new" : "";
    $("#verdict").innerHTML = !r.income ? "Enter your salary to compare."
      : win ? "The <em>" + win + " regime</em> saves you " + TB.inr(diff, true) + " a year."
      : "Both regimes cost the same.";
    $("#sub").textContent = !r.income ? "" : "That is " + TB.inr(Math.round(diff / 12), true) + " a month of TDS. Tax year 2026-27, including 4% cess" +
      (r.income > 5e6 ? " and surcharge" : "") + ".";
    var max = Math.max(r.oldTax, r.newTax, 1);
    $("#oldBox").className = win === "old" ? "win" : "";
    $("#newBox").className = win === "new" ? "win" : "";
    $("#oldTax").textContent = TB.inr(r.oldTax, true);
    $("#newTax").textContent = TB.inr(r.newTax, true);
    $("#oldBar").style.width = (r.oldTax / max) * 100 + "%";
    $("#newBar").style.width = (r.newTax / max) * 100 + "%";
    $("#oldDl").innerHTML = dl(r.oldDed) + "<dt><b>Taxable income</b></dt><dd><b>" + TB.inr(r.oldTI, true) + "</b></dd>";
    $("#newDl").innerHTML = dl(r.newDed) + "<dt><b>Taxable income</b></dt><dd><b>" + TB.inr(r.newTI, true) + "</b></dd>";
    var hint = "";
    if (r.income) {
      if (r.be === null) hint = "<b>At this income the new regime wins whatever you claim.</b> Even deductions as large as your income would not make the old regime cheaper.";
      else if (r.be === 0) hint = "<b>The old regime is no dearer even with no deductions</b> at this income.";
      else if (win === "old") hint = "<b>Your old-regime deductions of " + TB.inr(r.oldClaim, true) + " beat the break-even point of " + TB.inr(r.be, true) + ".</b> Choose the old regime when you file, by the due date.";
      else hint = "<b>The old regime wins once your deductions pass " + TB.inr(r.be, true) + "</b> (beyond the standard deduction). You claim " + TB.inr(r.oldClaim, true) +
        (r.be - r.oldClaim > 0 ? ", " + TB.inr(r.be - r.oldClaim, true) + " short." : ".");
    }
    $("#hint").innerHTML = hint;
    $("#hint").hidden = !hint;
    try {
      var keep = { s: state };
      ids.forEach(function (id) { keep[id] = F[id].value; });
      localStorage.setItem("tb-calc", JSON.stringify(keep));
    } catch (e) {}
  }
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
  ids.forEach(function (id) {
    F[id].addEventListener("input", render);
    F[id].addEventListener("blur", function () {
      var n = num(F[id].value);
      F[id].value = n ? n.toLocaleString("en-IN") : "";
    });
  });
  $("#reset").addEventListener("click", function (e) {
    e.preventDefault();
    ids.forEach(function (id) { F[id].value = ""; });
    seg("age", 0); seg("emp", "pvt"); seg("city", "big");
    render();
  });
  try {
    var saved = JSON.parse(localStorage.getItem("tb-calc") || "null");
    if (saved) {
      ids.forEach(function (id) { if (saved[id] != null) F[id].value = saved[id]; });
      if (saved.s) { seg("age", saved.s.age || 0); seg("emp", saved.s.emp || "pvt"); seg("city", saved.s.city || "big"); }
    }
  } catch (e) {}
  var P = new URLSearchParams(location.search);
  if (P.get("salary")) F.gross.value = num(P.get("salary")).toLocaleString("en-IN");
  render();
})();

/* Shared by the allowance, rent and home-loan calculators (allow-*.js, built from tools/allowances.py).
   TB.allow.hra     the HRA exemption for one stretch of time (Schedule III item 11 of the Income-tax Act, 2025,
                    with rule 279 of the Income-tax Rules, 2026; the old section 10(13A) and rule 2A)
   TB.allow.toggle  shows only the fields that apply: <div class="allow-if" data-if="use=let|both"> */
(function () {
  var A = (TB.allow = {});

  // The least of: the HRA received, rent paid over 10% of salary, and 50% of salary in the eight cities
  // (Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad) or 40% elsewhere.
  // Salary is basic pay plus DA that the terms of employment count as salary, for the same stretch of time.
  A.hra = function (sal, hra, rent, city) {
    sal = Math.max(0, sal || 0);
    var a = Math.max(0, hra || 0), b = Math.max(0, (rent || 0) - 0.1 * sal), c = (city === "other" ? 0.4 : 0.5) * sal;
    var ex = Math.min(a, b, c);
    return { a: a, b: b, c: c, ex: ex, by: ex === a ? "hra" : ex === b ? "rent" : "city" };
  };
  A.pct = function (city) { return city === "other" ? "40%" : "50%"; };
  A.where = function (city) {
    return city === "other" ? "40% of salary outside the eight big cities" :
      "50% of salary in Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Ahmedabad";
  };
  A.name = function (rg) { return rg === "old" ? "old regime" : "new regime"; };

  // Tax in both regimes for the same income, with deductions per regime.
  A.both = function (o, dedOld, dedNew) {
    var n = TB.tax.compute(Object.assign({}, o, { regime: "new", dedNew: dedNew || 0 }));
    var d = TB.tax.compute(Object.assign({}, o, { regime: "old", dedOld: dedOld || 0 }));
    return { "new": n, old: d, best: d.total < n.total ? "old" : "new", low: Math.min(n.total, d.total) };
  };

  A.toggle = function (v) {
    document.querySelectorAll(".allow-if").forEach(function (el) {
      var m = /^(\w+)(!?)=(.*)$/.exec(el.getAttribute("data-if") || "");
      if (!m) return;
      var hit = m[3].split("|").indexOf(String(v[m[1]])) >= 0;
      el.hidden = m[2] ? hit : !hit;
    });
  };
})();

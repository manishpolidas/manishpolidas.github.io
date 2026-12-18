/* Vehicle ownership: sums shared by the buy-lease-or-cash, EV-or-petrol and total-cost-of-ownership calculators.
   TB.vo.TYPES            the four vehicle kinds and the example values that change with each (examples, not quotes)
   TB.vo.kind(v)          the kind picked in a form
   TB.vo.ratesBad(v, keys) a message if a typed yearly fall in value is outside 0 to 100%
   TB.vo.retain(rates, t) the share of the price left after t years, from yearly depreciation rates in per cent
   TB.vo.pv(flows, r)     today's value of month-by-month payments (index 0 is today) at r per cent a year
   TB.vo.loan(o)          what a loan costs inside a time window: payments, the balance and closing charge at the end
   TB.vo.donut(parts)     an SVG ring for how a total splits up
   Pure functions; no storage, no requests. Loan sums come from loan-lib.js. */
(function () {
  var T = TB.T, L = TB.loan;
  var V = (TB.vo = {});

  // Example values only. dep: yearly fall in value, % of what is left, for year 1, year 2 and each later year.
  V.TYPES = {
    car: { name: "car", ten: 5, rate: "9.5", dep: [15, 12, 10] },
    two: { name: "two-wheeler", ten: 3, rate: "11", dep: [12, 10, 9] },
    comm: { name: "commercial vehicle", ten: 5, rate: "11", dep: [15, 12, 12] },
    used: { name: "used vehicle", ten: 3, rate: "12", dep: [10, 9, 8] }
  };
  V.kind = function (v) { return V.TYPES[v.type] || V.TYPES.car; };

  // The share of the price left after t years (t may be fractional); rates[min(year, last)] % a year.
  V.retain = function (rates, t) {
    var f = 1;
    for (var i = 1; i <= Math.ceil(t - 1e-9); i++) {
      var d = rates[Math.min(i - 1, rates.length - 1)] / 100, part = Math.min(1, t - (i - 1));
      f *= Math.pow(1 - d, part);
    }
    return f;
  };
  // The three yearly rates: what the user typed, else the example for the kind.
  V.rates = function (v, kind, keys) {
    return keys.map(function (k, i) { return v._given[k] ? v[k] : kind.dep[i]; });
  };
  // A message if a typed fall in value is outside 0 to 100% (above 100 would leave a negative value), else "".
  V.ratesBad = function (v, keys) {
    return keys.some(function (k) { return v._given[k] && !(v[k] >= 0 && v[k] <= 100); }) ?
      "Enter the fall in value each year as a percentage from 0 to 100, such as 15." : "";
  };

  // Today's value of payments: flows[k] is paid k months from now. r is a rate a year in per cent.
  V.pv = function (flows, r) {
    var m = Math.pow(1 + r / 100, 1 / 12), d = 1, s = 0;
    for (var k = 0; k < flows.length; k++) { s += flows[k] * d; d /= m; }
    return s;
  };
  V.sum = function (a) { return a.reduce(function (x, y) { return x + y; }, 0); };

  // A loan looked at for H years: o.P, o.pct, o.n (months), o.H (months), o.fee (% of the loan), o.fore (% of the balance
  // paid off early). Returns {emi, pay: [month 1.. H], interest, bal, fore, fee, rows, sched}.
  V.loan = function (o) {
    var s = L.schedule({ P: o.P, pct: o.pct, n: o.n });
    var pay = [], interest = 0, bal = 0, k;
    for (k = 1; k <= o.H; k++) {
      var r = s.rows[k - 1];
      if (!r) { pay.push(0); continue; }
      pay.push(r.emi); interest += r.interest; bal = r.close;
    }
    var early = s.rows.length > o.H;
    return { emi: s.emi, pay: pay, interest: interest, bal: early ? bal : 0, fore: early ? bal * (o.fore || 0) / 100 : 0,
      fee: o.P * (o.fee || 0) / 100, sched: s };
  };

  var COL = ["#3b6ea5", "#c9632b", "#5a9a6b", "#b8913a", "#8a5fa8", "#c2566f", "#5e8f96", "#8b8b8b"];
  V.col = function (i) { return COL[i % COL.length]; };
  // A ring: parts [{label, value}]; colours match the legend swatches made with V.col.
  V.donut = function (parts, label) {
    var tot = V.sum(parts.map(function (p) { return Math.max(0, p.value); })) || 1, R = 70, C = 2 * Math.PI * R, off = 0;
    var svg = '<svg class="vo-ring" viewBox="0 0 180 180" width="180" height="180" role="img" aria-label="' + TB.esc(label || "") + '">' +
      '<circle cx="90" cy="90" r="' + R + '" fill="none" stroke="var(--hair)" stroke-width="26"></circle>';
    parts.forEach(function (p, i) {
      var len = Math.max(0, p.value) / tot * C;
      if (len <= 0) return;
      svg += '<circle cx="90" cy="90" r="' + R + '" fill="none" stroke="' + V.col(i) + '" stroke-width="26" stroke-dasharray="' +
        len.toFixed(2) + " " + (C - len).toFixed(2) + '" stroke-dashoffset="' + (-off).toFixed(2) + '" transform="rotate(-90 90 90)"></circle>';
      off += len;
    });
    return svg + "</svg>";
  };
  V.legend = function (parts) {
    var tot = V.sum(parts.map(function (p) { return Math.max(0, p.value); })) || 1;
    return '<ul class="vo-lg">' + parts.map(function (p, i) {
      return '<li><i style="background:' + V.col(i) + '"></i>' + p.label + " <b>" + T.money(p.value) + "</b> <span>" +
        Math.round(Math.max(0, p.value) / tot * 100) + "%</span></li>";
    }).join("") + "</ul>";
  };
  // Sets the grey example text in fields: map {id: text}.
  V.eg = function (map) {
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) el.setAttribute("placeholder", map[id]); });
  };
  V.link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  V.yrs = function (n) { return n + (n === 1 ? " year" : " years"); };
})();

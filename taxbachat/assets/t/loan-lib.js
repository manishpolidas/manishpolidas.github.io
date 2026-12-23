/* Loans and homes: sums shared by the EMI, prepayment, rent-or-buy, car-loan and EV calculators.
   TB.loan.emi(P, pct, n)        the EMI on P over n months at pct a year, monthly reducing balance
   TB.loan.schedule(o)           month by month: interest, principal, prepayments and the balance
   TB.loan.years(rows, start)    the months grouped into loan years, or tax years from a first-EMI date
   TB.loan.perq(big, employerPays, chauffeur)  the perquisite a month for a company car (rule 15(3))
   TB.loan.carPerkFree(salary)   true when a car from the employer isn't a taxable perk at that salary (₹4 lakh line)
   TB.loan.bizCar(o)             interest, depreciation and running costs on a car used for work, year by year
   TB.loan.chart(el, o)          a line chart drawn to fit el
   TB.loan.pv(e, pct, n)         the loan an EMI of e repays over n months (inverse of emi)
   TB.loan.foir(o)               the largest EMI and loan an EMI-to-income limit (FOIR) allows
   Pure functions apart from chart(); no storage, no requests. */
(function () {
  var T = TB.T;
  var L = (TB.loan = {});
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  // EMI on a loan of P repaid over n months at pct per cent a year, interest monthly on the reducing balance.
  L.emi = function (P, pct, n) {
    if (!(P > 0) || !(n > 0)) return 0;
    var i = pct / 1200;
    if (!i) return P / n;
    var f = Math.pow(1 + i, n);
    return (P * i * f) / (f - 1);
  };

  // Months to repay P with an EMI of e at pct a year (Infinity if the EMI doesn't cover the interest).
  L.nper = function (P, pct, e) {
    if (!(P > 0)) return 0;
    var i = pct / 1200;
    if (!i) return P / e;
    if (e <= P * i) return Infinity;
    var k = -Math.log(1 - (P * i) / e) / Math.log(1 + i);
    return Math.abs(k - Math.round(k)) < 1e-6 ? Math.round(k) : Math.ceil(k);
  };

  // ---- BEGIN round-61 home-loan-eligibility (shared with the vehicle loan eligibility page)
  // The loan an EMI of e repays over n months at pct a year: e × (1 − (1 + r)^−n) ÷ r. The inverse of L.emi.
  L.pv = function (e, pct, n) {
    if (!(e > 0) || !(n > 0)) return 0;
    var i = pct / 1200;
    if (!i) return e * n;
    return (e * (1 - Math.pow(1 + i, -n))) / i;
  };
  // What income supports under a lender's EMI-to-income limit (FOIR, fixed obligations to income ratio):
  //   o.inc (net monthly income counted), o.foir (% of it allowed for all EMIs), o.emis (EMIs already paid), o.pct, o.n
  // Returns {room: inc × foir%, maxEmi: room less existing EMIs (not below 0), maxLoan: the loan that EMI repays}.
  L.foir = function (o) {
    var room = ((o.inc || 0) * (o.foir || 0)) / 100, maxEmi = Math.max(0, room - (o.emis || 0));
    return { room: room, maxEmi: maxEmi, maxLoan: L.pv(maxEmi, o.pct, o.n) };
  };
  // ---- END round-61 home-loan-eligibility

  // A month-by-month schedule.
  //   o.P       the loan (or what is left of it today)
  //   o.pct     the rate, % a year
  //   o.n       months to repay
  //   o.extra   function (m) -> prepayment made after EMI m (m = 0: before the first EMI)
  //   o.mode    "ten": the EMI stays and the loan ends sooner (what banks do by default); "emi": the EMI falls
  //   o.change  {at: first month at the new rate, pct, keep: "emi" | "ten"}
  // Returns {rows: [{m, open, pct, emi, interest, principal, extra, close}], emi (the first), months, interest,
  //   paid (EMIs), extra (prepaid), stuck (true if a new rate left the EMI short of the interest)}
  L.schedule = function (o) {
    var bal = Math.max(0, o.P), pct = o.pct, i = pct / 1200, end = o.n, mode = o.mode === "emi" ? "emi" : "ten";
    var emi = L.emi(bal, pct, end), first = emi, stuck = false;
    var out = { rows: [], months: 0, interest: 0, paid: 0, extra: 0 };
    var e0 = o.extra ? Math.min(bal, Math.max(0, o.extra(0) || 0)) : 0;
    if (e0) {
      bal -= e0; out.extra += e0;
      if (mode === "emi") emi = first = L.emi(bal, pct, end);
    }
    out.extra0 = e0;
    for (var m = 1; bal > 0.005 && m <= 1200; m++) {
      if (o.change && m === o.change.at && o.change.pct !== pct) {
        // Months still to go at the old rate: the original end, or sooner after prepayments that cut the tenure.
        var left = mode === "emi" ? end - m + 1 : Math.min(end - m + 1, L.nper(bal, pct, emi));
        pct = o.change.pct; i = pct / 1200;
        if (o.change.keep === "ten") emi = L.emi(bal, pct, Math.max(1, left));
        else if (emi <= bal * i + 0.005) { emi = L.emi(bal, pct, Math.max(1, left)); stuck = true; }
        end = m - 1 + L.nper(bal, pct, emi);
      }
      // The last scheduled EMI clears whatever rounding has left (a rupee or so on a very large loan), not a month more.
      var open = bal, int = bal * i, pay = m === end ? bal + int : Math.min(emi, bal + int), prin = pay - int;
      bal = Math.max(0, bal - prin);
      if (bal < 0.005) bal = 0;
      var ex = o.extra && bal > 0 ? Math.min(bal, Math.max(0, o.extra(m) || 0)) : 0;
      if (ex) {
        bal -= ex;
        if (bal < 0.005) bal = 0;
        if (mode === "emi" && bal > 0) emi = L.emi(bal, pct, Math.max(1, end - m));
      }
      out.rows.push({ m: m, open: open, pct: pct, emi: pay, interest: int, principal: prin, extra: ex, close: bal });
      out.interest += int; out.paid += pay; out.extra += ex;
    }
    out.months = out.rows.length;
    out.emi = first;
    out.stuck = stuck;
    return out;
  };

  // "2026-05-05" -> {y: 2026, mo: 4} (months from 0), or null.
  L.ym0 = function (iso) {
    var x = /^(\d{4})-(\d{2})/.exec(iso || "");
    return x ? { y: +x[1], mo: +x[2] - 1 } : null;
  };
  // The calendar month of EMI m, as "May 2041".
  L.monthOf = function (start, m) {
    var s = L.ym0(start);
    if (!s) return "";
    var k = s.mo + m - 1;
    return MON[((k % 12) + 12) % 12] + " " + (s.y + Math.floor(k / 12));
  };
  // Months as words: "12 years 4 months".
  L.span = function (months) {
    months = Math.round(months);
    var y = Math.floor(months / 12), m = months % 12, a = [];
    if (y) a.push(y + (y === 1 ? " year" : " years"));
    if (m || !y) a.push(m + (m === 1 ? " month" : " months"));
    return a.join(" ");
  };
  // Rows grouped by loan year, or by tax year (April to March) when start (the first EMI's date) is given.
  L.years = function (rows, start) {
    var s = L.ym0(start), out = [], by = {};
    rows.forEach(function (r) {
      var key, label;
      if (s) {
        var k = s.mo + r.m - 1, y = s.y + Math.floor(k / 12), mo = ((k % 12) + 12) % 12, fy = mo >= 3 ? y : y - 1;
        key = fy; label = fy + "-" + String((fy + 1) % 100).padStart(2, "0");
      } else {
        key = Math.ceil(r.m / 12); label = "Year\u00a0" + key;
      }
      var g = by[key];
      if (!g) { g = by[key] = { key: key, label: label, emis: 0, paid: 0, interest: 0, principal: 0, extra: 0, close: 0 }; out.push(g); }
      g.emis++; g.paid += r.emi; g.interest += r.interest; g.principal += r.principal; g.extra += r.extra; g.close = r.close;
    });
    return out;
  };

  // A car used for a business or profession, year by year (tax year = loan year).
  //   o.cost (depreciable cost), o.rows (loan schedule rows or []), o.share (0 to 1), o.run (running costs a year),
  //   o.rate (depreciation rate on the written-down value), o.half (first year at half the rate),
  //   o.years, o.inc (profit before the car; 0 to skip the tax), o.regime
  // The written-down value falls by the full depreciation; the business share of it is claimed.
  L.bizCar = function (o) {
    var wdv = o.cost, out = [], tot = { interest: 0, dep: 0, run: 0, ded: 0, saved: 0 };
    var base = o.inc > 0 ? TB.tax.compute({ regime: o.regime, other: o.inc }).total : 0;
    for (var y = 1; y <= o.years; y++) {
      var int = 0;
      for (var k = 12 * (y - 1); k < 12 * y && k < o.rows.length; k++) int += o.rows[k].interest;
      var dep = wdv * o.rate * (y === 1 && o.half ? 0.5 : 1), open = wdv;
      wdv -= dep;
      var r = { y: y, open: open, interest: int * o.share, dep: dep * o.share, run: o.run * o.share, close: wdv };
      r.ded = r.interest + r.dep + r.run;
      r.saved = o.inc > 0 ? base - TB.tax.compute({ regime: o.regime, other: Math.max(0, o.inc - r.ded) }).total : 0;
      ["interest", "dep", "run", "ded", "saved"].forEach(function (k) { tot[k] += r[k]; });
      out.push(r);
    }
    return { rows: out, tot: tot, base: base };
  };

  // The perquisite a month for a car the employer owns or hires and you use partly for work, partly privately
  // (Income-tax Rules, 2026, rule 15(3), Table II, Sl. No. 1(c)): ₹5,000 for an engine up to 1.6 litres or an
  // electric car, ₹7,000 above that, when the employer pays the running costs; ₹2,000 and ₹3,000 when you pay for
  // the private running. A chauffeur the employer provides adds ₹3,000.
  L.perq = function (big, employerPays, chauffeur) {
    return (employerPays ? (big ? 7000 : 5000) : (big ? 3000 : 2000)) + (chauffeur ? 3000 : 0);
  };

  // A car from the employer isn't a taxable perk for an employee whose salary is ₹4 lakh or less (rule 17), unless a
  // director of the company or someone with a substantial interest in it. A salary left blank (0) doesn't count.
  L.PERQ_FREE_UPTO = 400000;
  L.carPerkFree = function (salary) { return salary > 0 && salary <= L.PERQ_FREE_UPTO; };

  // Rounds money for tests and display: whole rupees.
  L.r = function (n) { return Math.round(n); };

  // A line chart drawn at the width of el, so text stays readable on a phone.
  //   o.series [{name, cls, pts: [[x, y], ...]}], o.mark {x, text}, o.label (for screen readers),
  //   o.xText (function (x) -> tick label)
  L.chart = function (el, o) {
    if (!el) return;
    var W = Math.max(280, Math.round(el.clientWidth || 600)), H = Math.round(Math.max(220, Math.min(320, W * 0.55)));
    var pl = 70, pr = 14, pt = 18, pb = 30, iw = W - pl - pr, ih = H - pt - pb;
    var xs = [], ys = [];
    o.series.forEach(function (s) { s.pts.forEach(function (p) { xs.push(p[0]); ys.push(p[1]); }); });
    if (!xs.length) { el.innerHTML = ""; return; }
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs);
    var lo = Math.min(0, Math.min.apply(null, ys)), hi = Math.max.apply(null, ys);
    if (hi <= lo) hi = lo + 1;
    var raw = (hi - lo) / 4, mag = Math.pow(10, Math.floor(Math.log10(raw))), step = mag;
    [1, 2, 2.5, 5, 10].some(function (f) { step = f * mag; return step >= raw; });
    lo = Math.floor(lo / step) * step; hi = Math.ceil(hi / step) * step;
    var X = function (x) { return pl + (x1 > x0 ? ((x - x0) / (x1 - x0)) * iw : iw / 2); };
    var Y = function (y) { return pt + ih - ((y - lo) / (hi - lo)) * ih; };
    var f = function (n) { return n.toFixed(1); };
    var svg = '<svg class="loan-svg" viewBox="0 0 ' + W + " " + H + '" width="' + W + '" height="' + H + '" role="img" aria-label="' + TB.esc(o.label || "") + '">';
    for (var v = lo; v <= hi + step / 2; v += step) {
      svg += '<line class="g" x1="' + pl + '" x2="' + (W - pr) + '" y1="' + f(Y(v)) + '" y2="' + f(Y(v)) + '"></line>' +
        '<text class="t" x="' + (pl - 8) + '" y="' + f(Y(v) + 4) + '" text-anchor="end">' + (Math.abs(v) < step / 2 ? "0" : T.lakh(v)) + "</text>";
    }
    var span = x1 - x0, every = span <= 6 ? 1 : span <= 12 ? 2 : span <= 30 ? 5 : 10;
    for (var x = x0; x <= x1; x++) {
      if ((x - x0) % every && x !== x1) continue;
      if (x !== x1 && x1 - x < every / 2) continue;
      svg += '<text class="t" x="' + f(X(x)) + '" y="' + (H - 9) + '" text-anchor="middle">' + (o.xText ? o.xText(x) : x) + "</text>";
    }
    if (o.mark && o.mark.x >= x0 && o.mark.x <= x1) {
      var mx = f(X(o.mark.x));
      svg += '<line class="mk" x1="' + mx + '" x2="' + mx + '" y1="' + pt + '" y2="' + (pt + ih) + '"></line>' +
        '<text class="mt" x="' + mx + '" y="' + (pt - 5) + '" text-anchor="' + (X(o.mark.x) > W - 90 ? "end" : X(o.mark.x) < pl + 60 ? "start" : "middle") + '">' + TB.esc(o.mark.text) + "</text>";
    }
    o.series.forEach(function (s) {
      svg += '<polyline class="' + s.cls + '" points="' + s.pts.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); }).join(" ") + '"></polyline>';
    });
    // The last value of each line, kept apart so the labels don't overlap.
    var ends = o.series.map(function (s) { var p = s.pts[s.pts.length - 1]; return { s: s, x: X(p[0]), y: Y(p[1]), v: p[1] }; });
    ends.sort(function (a, b) { return a.y - b.y; });
    ends.forEach(function (e, k) {
      var ty = k === 0 ? e.y - 8 : e.y + 16;
      if (k && ty - (ends[k - 1].ty || 0) < 14) ty = ends[k - 1].ty + 14;
      e.ty = Math.max(pt + 10, Math.min(H - pb - 4, ty));
      svg += '<circle class="' + e.s.cls + '" cx="' + f(e.x) + '" cy="' + f(e.y) + '" r="3.5"></circle>' +
        '<text class="v" x="' + f(e.x - 6) + '" y="' + f(e.ty) + '" text-anchor="end">' + TB.esc(e.s.name) + " " + T.lakh(e.v) + "</text>";
    });
    el.innerHTML = svg + "</svg>";
  };
})();

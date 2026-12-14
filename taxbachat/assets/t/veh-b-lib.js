/* Vehicle loans, the basics: sums and drawing shared by the four calculators here.
   TB.vehb.TYPES                example defaults for each kind of vehicle (editable examples, not market quotes)
   TB.vehb.defaults(kind)       the example rate, tenure and loan-to-value for a kind of vehicle
   TB.vehb.pv(emi, pct, n)      the loan an EMI of emi can service over n months at pct a year
   TB.vehb.solveRate(P, emi, n) the yearly % at which P is repaid by n EMIs of emi (bisection), 0 if emi * n <= P
   TB.vehb.eff(pct)             the effective yearly rate, % (monthly compounding of pct a year)
   TB.vehb.schedTable(...)      the month-by-month table with a subtotal row for each year
   TB.vehb.splitChart(groups)   principal and interest for each year as stacked bars (plain SVG)
   TB.vehb.chips(list)          "what if" buttons; clicking one fills a field of the form
   TB.vehb.wire(ctx, defaults)  once per page: makes the buttons work and shows the example values as hints
   Pure functions apart from wire(); no storage, no requests. Uses TB.loan from loan-lib.js. */
(function () {
  var T = TB.T, L = TB.loan;
  var V = (TB.vehb = {});

  // Example values only: lenders and products differ, so these are starting points to overwrite.
  V.TYPES = {
    car: { name: "Car", rate: 9.5, ten: 60, ltv: 85 },
    two: { name: "Two-wheeler", rate: 12, ten: 36, ltv: 90 },
    com: { name: "Commercial vehicle", rate: 11, ten: 48, ltv: 80 },
    used: { name: "Used vehicle", rate: 12.5, ten: 36, ltv: 70 }
  };
  V.defaults = function (k) { return V.TYPES[k] || V.TYPES.car; };

  V.pv = function (emi, pct, n) {
    if (!(emi > 0) || !(n > 0)) return 0;
    var i = pct / 1200;
    if (!i) return emi * n;
    return (emi * (1 - Math.pow(1 + i, -n))) / i;
  };

  // The yearly rate (% , monthly reducing balance) at which n EMIs of emi repay P.
  V.solveRate = function (P, emi, n) {
    if (!(P > 0) || !(n > 0) || !(emi > 0) || emi * n <= P * (1 + 1e-12)) return 0;
    var lo = 0, hi = 1000;
    for (var k = 0; k < 200; k++) {
      var mid = (lo + hi) / 2;
      if (L.emi(P, mid, n) > emi) hi = mid; else lo = mid;
    }
    return (lo + hi) / 2;
  };

  V.eff = function (pct) { return (Math.pow(1 + pct / 1200, 12) - 1) * 100; };
  V.rt = function (x, d) { return +(+x).toFixed(d == null ? 2 : d) + "%"; };
  V.lk = function (n) { return n >= 1e5 ? T.lakh(n) : T.money(n); };
  V.c2 = function (x) { return Math.round(x * 100) / 100; };

  // Months from the form: v.ten in years or months, or the example for the kind of vehicle if left blank.
  V.months = function (v, d) {
    if (!v._given.ten || !(v.ten > 0)) return { n: d.ten, given: false };
    return { n: Math.round(v.unit === "m" ? v.ten : v.ten * 12), given: true };
  };

  // The month-by-month schedule as a table, with a subtotal row after each loan year.
  V.schedTable = function (rows, start) {
    var out = [], tot = { paid: 0, interest: 0, principal: 0 }, g = null;
    var close = function () {
      if (!g) return;
      out.push({ cls: "hi", cells: ["Year " + g.y + " total", "", g.paid, g.interest, g.principal, g.close] });
    };
    rows.forEach(function (r) {
      var y = Math.ceil(r.m / 12);
      if (!g || g.y !== y) { close(); g = { y: y, paid: 0, interest: 0, principal: 0, close: 0 }; }
      g.paid += r.emi; g.interest += r.interest; g.principal += r.principal + r.extra; g.close = r.close;
      tot.paid += r.emi; tot.interest += r.interest; tot.principal += r.principal + r.extra;
      out.push([start ? L.monthOf(start, r.m) : "EMI " + r.m, r.open, r.emi, r.interest, r.principal, r.close]);
    });
    close();
    return { head: [start ? "Month" : "EMI", "Owed at start", "EMI paid", "Interest", "Principal", "Owed at end"], rows: out,
      foot: ["Total", "", tot.paid, tot.interest, tot.principal, ""] };
  };
  V.schedCsv = function (rows, start) {
    var head = ["EMI number"].concat(start ? ["Month"] : [], ["Owed at start", "EMI", "Interest", "Principal", "Owed at end"]);
    return [head].concat(rows.map(function (x) {
      return [x.m].concat(start ? [L.monthOf(start, x.m)] : [], [V.c2(x.open), V.c2(x.emi), V.c2(x.interest), V.c2(x.principal), V.c2(x.close)]);
    }));
  };

  // Stacked bars, one a year: principal (dark) under interest (accent). groups from L.years().
  V.splitChart = function (groups) {
    if (!groups.length) return "";
    var W = 520, H = 230, pl = 56, pr = 8, pt = 12, pb = 28, iw = W - pl - pr, ih = H - pt - pb;
    var max = Math.max.apply(null, groups.map(function (g) { return g.principal + g.interest; })) || 1;
    var raw = max / 4, mag = Math.pow(10, Math.floor(Math.log10(raw))), step = mag;
    [1, 2, 2.5, 5, 10].some(function (f) { step = f * mag; return step >= raw; });
    var top = Math.ceil(max / step) * step;
    var Y = function (y) { return pt + ih - (y / top) * ih; };
    var bw = Math.min(46, (iw / groups.length) * 0.66);
    var s = '<svg class="vb-svg" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Principal and interest paid in each year of the loan">';
    for (var v = 0; v <= top + step / 2; v += step) {
      s += '<line class="g" x1="' + pl + '" x2="' + (W - pr) + '" y1="' + Y(v).toFixed(1) + '" y2="' + Y(v).toFixed(1) + '"></line>' +
        '<text class="t" x="' + (pl - 6) + '" y="' + (Y(v) + 4).toFixed(1) + '" text-anchor="end">' + (v === 0 ? "0" : T.lakh(v).replace("₹", "")) + "</text>";
    }
    groups.forEach(function (g, k) {
      var cx = pl + (iw / groups.length) * (k + 0.5), x = (cx - bw / 2).toFixed(1);
      var hp = (g.principal / top) * ih, hi = (g.interest / top) * ih;
      s += '<rect class="p" x="' + x + '" y="' + (pt + ih - hp).toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + hp.toFixed(1) + '"></rect>' +
        '<rect class="i" x="' + x + '" y="' + (pt + ih - hp - hi).toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + hi.toFixed(1) + '"></rect>' +
        '<text class="t" x="' + cx.toFixed(1) + '" y="' + (H - 9) + '" text-anchor="middle">' + (g.label.length > 7 ? "Y" + (k + 1) : g.label.replace(" ", " ")) + "</text>";
    });
    return '<div class="vb-ch"><div class="vb-lg"><span><i class="p"></i>Principal</span><span><i class="i"></i>Interest</span></div>' + s + "</svg></div>";
  };

  // "What if" buttons: [{f: field id, v: value to put there, label, sub}].
  V.chips = function (list, title) {
    return '<div class="vb-chips"><p class="vb-ct">' + (title || "What if") + '</p><div>' + list.map(function (c) {
      return '<button type="button" class="vb-chip" data-f="' + c.f + '" data-v="' + TB.esc(String(c.v)) + '">' + c.label + "<small>" + c.sub + "</small></button>";
    }).join("") + "</div></div>";
  };

  // Once per page: chip clicks fill the field and redraw; blank fields show the example for the chosen kind.
  V.wire = function (ctx, d, ids) {
    var tx = document.getElementById("tx");
    if (tx && !tx.getAttribute("data-vb")) {
      tx.setAttribute("data-vb", "1");
      tx.addEventListener("click", function (e) {
        var b = e.target.closest ? e.target.closest(".vb-chip") : null;
        if (!b) return;
        var el = document.getElementById(b.getAttribute("data-f"));
        if (!el) return;
        el.value = b.getAttribute("data-v");
        el.dispatchEvent(new Event("input", { bubbles: true }));
      });
    }
    Object.keys(ids || {}).forEach(function (id) {
      var el = document.getElementById(id);
      if (el && d) el.placeholder = String(ids[id](d));
    });
  };
})();

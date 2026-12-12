/* Chit fund sums shared by the two chit calculators: month-by-month cash flows and a robust IRR. */
(function () {
  var C = TB.chit = {};

  // Monthly rate r where the cash flows (cf[0] is month 1, evenly spaced) have zero value; null when there is none.
  C.irr = function (cf) {
    var pos = false, neg = false, i;
    for (i = 0; i < cf.length; i++) { if (cf[i] > 1e-9) pos = true; else if (cf[i] < -1e-9) neg = true; }
    if (!pos || !neg) return null;
    var f = function (r) {
      var s = 0, d = 1 + r, p = 1;
      for (var k = 0; k < cf.length; k++) { s += cf[k] * p; p /= d; }
      return s;
    };
    // look outwards from zero on a grid for the nearest sign change, then bisect inside it
    var best = null, step = 0.0025, a, b, fa, fb, k2, dir, lo, hi, flo, mid, fm, j, memo = [null, null];
    for (k2 = 0; k2 < 1400 && best === null; k2++) {
      for (dir = 0; dir < 2; dir++) {
        a = dir ? -k2 * step : k2 * step; b = dir ? -(k2 + 1) * step : (k2 + 1) * step;
        if (b <= -0.95) continue;
        // the far end of one step is the near end of the next, so it is worked out once
        fa = memo[dir] && memo[dir].x === a ? memo[dir].f : f(a); fb = f(b); memo[dir] = { x: b, f: fb };
        if (fa === 0) { best = a; break; }
        if (fa * fb < 0) {
          lo = Math.min(a, b); hi = Math.max(a, b); flo = f(lo);
          for (j = 0; j < 80; j++) { mid = (lo + hi) / 2; fm = f(mid); if (flo * fm <= 0) hi = mid; else { lo = mid; flo = fm; } }
          best = (lo + hi) / 2; break;
        }
      }
    }
    return best;
  };
  C.annual = function (rm) { return Math.pow(1 + rm, 12) - 1; };
  C.monthly = function (ra) { return Math.pow(1 + ra, 1 / 12) - 1; };

  // The percent list a person pasted: numbers split on commas, spaces, semicolons or new lines.
  C.parseList = function (text) {
    return String(text || "").split(/[\s,;]+/).map(function (x) { return parseFloat(x.replace(/%/g, "")); })
      .filter(function (x) { return isFinite(x); });
  };

  // Discount (percent of the chit value) for each of n months.
  C.discounts = function (pat, d1, dN, list, n) {
    var out = [], i, L;
    if (pat === "list") {
      L = C.parseList(list);
      if (!L.length) return null;
      for (i = 0; i < n; i++) out.push(L[Math.min(i, L.length - 1)]);
    } else if (pat === "fall") {
      for (i = 0; i < n; i++) out.push(n > 1 ? d1 + (dN - d1) * i / (n - 1) : d1);
    } else for (i = 0; i < n; i++) out.push(d1);
    return out;
  };

  // o: { V, n, c (fraction), disc [percent per month], mode "next"|"same", noDiv, take (1..n) }
  C.sim = function (o) {
    var V = o.V, n = o.n, S = V / n, c = o.c, rows = [], cf = [], t, e, div = [], g = [], eff = [];
    for (t = 0; t < n; t++) {
      e = Math.max(o.disc[t] / 100, c);
      eff.push(e);
      div.push((e - c) * V / n);
      g.push(o.noDiv && t + 1 >= o.take ? 0 : div[t]);
    }
    var paid = 0, before = 0, recv = 0, divTot = 0;
    for (t = 0; t < n; t++) {
      var used = o.mode === "same" ? g[t] : (t ? g[t - 1] : 0);
      var fin = o.mode === "next" && t === n - 1 ? g[t] : 0;
      var net = S - used;
      var got = t + 1 === o.take ? V * (1 - eff[t]) : 0;
      var flow = -net + fin + got;
      cf.push(flow);
      paid += net - fin; recv += got; divTot += g[t];
      if (t + 1 < o.take) before += net - fin;
      rows.push({ m: t + 1, disc: eff[t], div: g[t], inst: S, net: net - fin, got: got, flow: flow });
    }
    return { rows: rows, cf: cf, S: S, paid: paid, recv: recv, divTot: divTot, before: before, eff: eff };
  };

  // Value at the last month of a list of monthly cash flows, each carried forward at a monthly rate.
  C.fv = function (cf, rm) {
    var s = 0, n = cf.length;
    for (var i = 0; i < n; i++) s += cf[i] * Math.pow(1 + rm, n - 1 - i);
    return s;
  };
  C.rate = function (x) {
    if (x == null) return "can’t compute";
    if (Math.abs(x) > 10) return "over 1,000%";
    return TB.T.pct(x, 1);
  };
  C.srate = function (x) { return x == null ? "can’t compute" : (x < 0 ? "−" : "") + C.rate(Math.abs(x)); };
})();

/* Vehicle loan moves: helpers shared by the prepayment, balance transfer and offer comparison pages.
   EMI and amortisation come from loan-lib.js (TB.loan); this adds rates from cash flows and the vehicle-type notes. */
(function () {
  var V = (TB.vm = {});

  // Examples only, to show what to type. Not market quotes: rates and tenures vary by lender, borrower and vehicle.
  V.TYPES = {
    car: { name: "car", tenure: "3 to 7 years", ex: "5 years" },
    two: { name: "two-wheeler", tenure: "1 to 4 years", ex: "3 years" },
    comm: { name: "commercial vehicle", tenure: "2 to 7 years", ex: "4 years" },
    used: { name: "used vehicle", tenure: "1 to 5 years", ex: "3 years" }
  };
  V.typeNote = function (t) {
    var x = V.TYPES[t] || V.TYPES.car;
    return "Loans on a " + x.name + " often run " + x.tenure + " (an example, not a rule); the tenure and rate in your loan agreement are what count.";
  };

  // Net present value of flows (flows[0] is today, flows[k] is k months on) at a monthly rate r.
  V.npv = function (flows, r) {
    var s = 0, d = 1;
    for (var k = 0; k < flows.length; k++) { s += flows[k] / d; d *= 1 + r; }
    return s;
  };
  // The monthly rate that makes the flows add up to nothing (what you receive today against what you repay later).
  // Returns null if no rate between -50% and +100% a month does.
  V.irr = function (flows) {
    var lo = -0.5, hi = 1, flo = V.npv(flows, lo), fhi = V.npv(flows, hi);
    if (!(flo < 0) || !(fhi > 0)) return null;
    for (var k = 0; k < 200; k++) {
      var mid = (lo + hi) / 2, f = V.npv(flows, mid);
      if (f < 0) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  };
  V.yearly = function (r) { return Math.pow(1 + r, 12) - 1; };
  // What is still owed after k of n equal payments of e, at monthly rate r.
  V.owed = function (e, r, n, k) {
    var left = n - k;
    if (left <= 0) return 0;
    return r ? e * (1 - Math.pow(1 + r, -left)) / r : e * left;
  };
  V.pct = function (x) { return +(+x).toFixed(2) + "%"; };
})();

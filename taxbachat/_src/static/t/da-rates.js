/* DA for central government staff and DR for pensioners, % of basic pay or pension, by the month it counts from (tools/pay_commission.py).
   PIB releases read on 27 December 2026: PRID 2116182 (2% over 53% from 01.01.2025), 2173541 (3% over 55% from 01.07.2025),
   2253244 (2% over 58% from 01.01.2026), 2329485 (3% over 60% from 01.07.2026). Add a row for each new release. */
(function () {
  var RATES = [["2025-01", 55], ["2025-07", 58], ["2026-01", 60], ["2026-07", 63]], KNOWN_TO = "2026-12";
  // A month as a count, so months can be subtracted: "2026-07-15" -> 2026 × 12 + 6.
  var idx = function (iso) { var m = /^(\d{4})-(\d{2})/.exec(iso || ""); return m ? m[1] * 12 + (m[2] - 1) : null; };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  TB.DA = {
    idx: idx,
    words: function (i) { return MON[i % 12] + " " + Math.floor(i / 12); },
    taxYear: function (i) { return i % 12 >= 3 ? Math.floor(i / 12) : Math.floor(i / 12) - 1; }, // the April it starts in
    // The official rate for a month; `later` (the rate typed) after the last month these releases cover.
    at: function (i, later) {
      if (i > idx(KNOWN_TO)) return later;
      var r = RATES[0][1];
      RATES.forEach(function (x) { if (i >= idx(x[0])) r = x[1]; });
      return r;
    }
  };
})();

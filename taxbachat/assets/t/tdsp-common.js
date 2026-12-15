/* Shared by the two TDS-payer calculators: Form 141 due date (30 days from the end of the month of deduction) and CSV. */
(function () {
  var MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var P = (TB.tdsp = {});
  P.fmt = function (d) { return d.getUTCDate() + " " + MN[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  // y, m (0-11): the month the TDS is deducted -> 30 days after that month ends
  P.due = function (y, m) { return new Date(Date.UTC(y, m + 1, 0) + 30 * 86400000); };
  P.csv = function (r) {
    var T = TB.T;
    if (r && r.table) {
      var out = [r.table.head.map(function (h) { return T.strip(String(h)); })];
      r.table.rows.forEach(function (row) { out.push(row.map(function (c) { return typeof c === "number" ? c : T.strip(String(c == null ? "" : c)); })); });
      r.csv = out;
    }
    return r;
  };
})();

/* Tax time limits checker: is an intimation, scrutiny notice, reassessment notice or rectification within the time the
   Income-tax Act, 2025 allows? Section 270(4): no intimation after nine months from the end of the financial year in
   which the return is made. 270(9): no scrutiny notice under 270(8) after three months from the end of that year.
   282(1): no notice under section 280 after four years and three months from the end of the tax year, or six years and
   three months where the escaped income is fifty lakh rupees or more; 282(2): the same for the section 281 notice to
   show cause, four or six years; 282(3): neither within one year from the end of the tax year. 280(1)(c) as substituted
   by the Finance Act, 2026: the time a section 280 notice gives runs at least thirty days from the notice and at most
   to three months from the end of its month. 287(8): no rectification after four years from the end of the financial
   year in which the order or intimation was passed. The fifty-lakh line comes from the page data
   (tools/tax_time_limits.py). Tax years 2026-27 onward only. */
(function () {
  var T = TB.T, M = T.money, DAY = 864e5;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var pd = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t : null;
  };
  var words = function (t) { var d = new Date(t); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  var num = function (t) { return +new Date(t).toISOString().slice(0, 10).replace(/-/g, ""); };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  // The calendar year in which the financial year (1 April to 31 March) holding this date ends.
  var fyEnd = function (t) { var d = new Date(t); return d.getUTCMonth() >= 3 ? d.getUTCFullYear() + 1 : d.getUTCFullYear(); };
  var SUB = {
    intim: "Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.",
    scr: "Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.",
    rect: "Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed."
  };

  var cfg = {
    calc: function (v) {
      var D = T.data() || {}, big = D.big || 0;
      var nt = v.nt || "none";
      if (v.ty === "old") return { empty: true, emptySub: "This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant." };
      var Y = parseInt(v.ty, 10);
      if (!(Y >= 2026)) return { empty: true, emptySub: "Pick the tax year." };
      var fd = v.fd ? pd(v.fd) : null, nd = v.nd ? pd(v.nd) : null, od = v.od ? pd(v.od) : null;
      if ((v.fd && fd === null) || (v.nd && nd === null) || (v.od && od === null)) return { empty: true, emptySub: "Check the dates." };
      if (v.ei < 0) return { empty: true, emptySub: "Amounts can’t be below zero." };
      var tyEnd = Date.UTC(Y + 1, 2, 31);
      if (fd !== null && fd <= tyEnd) return { empty: true, emptySub: "Check the filing date: a return is filed after its tax year ends." };
      if (nt !== "none" && nd === null) return { empty: true, emptySub: "Enter the date on the notice or order." };
      if ((nt === "intim" || nt === "scr") && fd === null) return { empty: true, emptySub: "Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it." };
      if (nt === "rect" && od === null) return { empty: true, emptySub: "Enter the date of the order or intimation being corrected." };
      if (((nt === "intim" || nt === "scr") && nd < fd) || (nt === "rect" && nd < od))
        return { empty: true, emptySub: "Check the dates: a notice comes after the return, and a rectification after the order it corrects." };

      var ty = Y + "-" + String(Y + 1).slice(2);
      var L = {
        early: Date.UTC(Y + 2, 3, 1),
        scn: Date.UTC(Y + 5, 2, 31), scnBig: Date.UTC(Y + 7, 2, 31),
        reo: Date.UTC(Y + 5, 5, 30), reoBig: Date.UTC(Y + 7, 5, 30)
      };
      if (fd !== null) { var fy = fyEnd(fd); L.intim = Date.UTC(fy, 11, 31); L.scr = Date.UTC(fy, 5, 30); }
      var rbase = od !== null ? od : (nt === "intim" ? nd : null);
      if (rbase !== null) L.rect = Date.UTC(fyEnd(rbase) + 4, 2, 31);

      var rows = [], notes = [], state = -1, lim = null, verdict, sub;
      rows.push(["Tax year", ty]);
      if (nt !== "none") rows.push(["Date on the notice or order", words(nd)]);

      if (nt === "none") {
        verdict = "Time limits for tax year <em>" + ty + "</em>";
        sub = "The last date for each step, as the Income-tax Act, 2025 sets it.";
      } else if (nt === "intim" || nt === "scr" || nt === "rect") {
        lim = L[nt]; state = nd <= lim ? 1 : 0;
        sub = SUB[nt];
      } else {
        var n0 = nt === "scn" ? L.scn : L.reo, n1 = nt === "scn" ? L.scnBig : L.reoBig, given = v._given && v._given.ei;
        if (nd < L.early) { state = 3; lim = L.early; }
        else if (nd <= n0) { state = 1; lim = n0; }
        else if (nd > n1) { state = 0; lim = n1; }
        else if (!given) { state = 2; lim = n1; }
        else { state = v.ei >= big ? 1 : 0; lim = v.ei >= big ? n1 : n0; }
        sub = nt === "scn"
          ? "Section 282(2): four years from the end of the tax year, or six years where the escaped income is " + M(big) + " or more."
          : "Section 282(1): four years and three months from the end of the tax year, or six years and three months where the escaped income is " + M(big) + " or more.";
      }
      if (state === 1) verdict = "Within the time limit, which runs to <em>" + words(lim) + "</em>";
      else if (state === 0) verdict = "After the time limit, which ended on <em>" + words(lim) + "</em>";
      else if (state === 2) verdict = "In time only if the escaped income is <em>" + M(big) + "</em> or more";
      else if (state === 3) verdict = "Earlier than the Act allows: not before <em>" + words(lim) + "</em>";

      var gap = lim !== null && (state === 0 || state === 1) ? Math.round((lim - nd) / DAY) : null;
      if (gap !== null) rows.push(gap >= 0 ? ["Days to spare", days(gap)] : ["Days after the last date", days(-gap)]);
      if (nt === "reo") {
        rows.push(["Earliest due date the notice may set for your return (section 280(1)(c))", words(nd + 30 * DAY)]);
        var m = new Date(nd);
        rows.push(["Latest due date the notice may set for your return (section 280(1)(c))", words(Date.UTC(m.getUTCFullYear(), m.getUTCMonth() + 4, 0))]);
      }
      var need = "Needs the filing date";
      rows.push(["Intimation after processing, last date (section 270(4))", fd !== null ? words(L.intim) : need]);
      rows.push(["Scrutiny notice, last date (section 270(9))", fd !== null ? words(L.scr) : need]);
      rows.push(["Notice to show cause or for escaped income, not before (section 282(3))", words(L.early)]);
      rows.push(["Notice to show cause, last date (section 282(2)(a))", words(L.scn)]);
      rows.push(["Notice to show cause, large escaped income (section 282(2)(b))", words(L.scnBig)]);
      rows.push(["Notice for escaped income, last date (section 282(1)(a))", words(L.reo)]);
      rows.push(["Notice for escaped income, large escaped income (section 282(1)(b))", words(L.reoBig)]);
      if (L.rect !== undefined) rows.push(["Rectification, last date (section 287(8))", words(L.rect)]);

      if (fd === null) notes.push("Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.");
      notes.push("A large escaped income means " + M(big) + " or more (section 282(1)(b) and (2)(b)). For a notice under section 280 the officer must also hold books, documents or evidence that show it.");
      if (nt === "scn" || nt === "reo") notes.push("A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).");
      if (state === 0 || state === 3) notes.push("If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.");
      notes.push("Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.");

      return {
        verdict: verdict, sub: sub, rows: rows, notes: notes,
        n: { state: state, gap: gap === null ? 0 : gap, lim: lim === null ? 0 : num(lim), intim: L.intim ? num(L.intim) : 0,
             scr: L.scr ? num(L.scr) : 0, early: num(L.early), scn: num(L.scn), scnBig: num(L.scnBig), reo: num(L.reo),
             reoBig: num(L.reoBig), rect: L.rect ? num(L.rect) : 0 },
        csv: [["Item", "Value"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  };
  // round-81 reopening-show-cause-reply loads this file for the time limits: only start the tool on its own page.
  TB.calc["tax-time-limits-checker"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "tax-time-limits-checker") TB.tool(cfg);
})();

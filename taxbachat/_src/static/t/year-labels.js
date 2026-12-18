/* Which year is it? A date or a financial year turned into the financial year, the old assessment-year label and the
   Act that applies. Rule (Income Tax Department FAQ on the new Act, checked 2026-12-18): the Income-tax Act, 2025 uses
   the "tax year" and has no assessment year; the 1961 Act governs tax years beginning before 1 April 2026.
   Due dates come from the page's data (config.DEADLINES); the updated-return window from TB.ret.checker (ret-core.js). */
(function () {
  var R = TB.ret, esc = TB.esc;
  var two = function (y) { return String((y + 1) % 100).padStart(2, "0"); };
  var label = function (y) { return y + "-" + two(y); };

  // "YYYY-MM-DD" that is a real calendar date -> UTC ms, else null.
  var parseDate = function (s) {
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || "");
    if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t : null;
  };
  // "2021-22", "2021-2022", "FY 2021-22" -> 2021, else null.
  var parseFy = function (s) {
    var m = /^\s*(?:f\.?\s*y\.?\s*)?(\d{4})\s*[-–\/]\s*(\d{2}|\d{4})\s*$/i.exec(s || "");
    if (!m) return null;
    var y = +m[1], e = +m[2];
    return (m[2].length === 2 ? e === (y + 1) % 100 : e === y + 1) ? y : null;
  };

  var calc = function (v) {
    var d = TB.T.data() || {}, maxFy = d.maxFy || 2026, minFy = d.minFy || 2000, y, from;
    if ((v.by || "date") === "fy") {
      if (!String(v.fy || "").trim()) return { empty: true, emptySub: "Enter a financial year, like 2021-22." };
      y = parseFy(v.fy);
      if (y === null) return { empty: true, emptySub: "That isn’t a financial year. Type it like 2021-22: two years in a row.", n: { status: "bad" } };
      from = "Financial year " + label(y);
    } else {
      if (!v.when) return { empty: true, emptySub: "Enter the date the income was earned." };
      var t = parseDate(v.when);
      if (t === null) return { empty: true, emptySub: "That isn’t a real date. Pick it from the calendar.", n: { status: "bad" } };
      var dt = new Date(t);
      y = dt.getUTCMonth() >= 3 ? dt.getUTCFullYear() : dt.getUTCFullYear() - 1;
      from = "Earned on " + R.words(t);
    }
    var fy = label(y), r = { n: { fy: y, ay: 0, act: 0, status: "" } };
    if (y > maxFy) {
      r.n.status = "future";
      r.verdict = "Tax year " + fy + ": <em>not added yet</em>";
      r.sub = "This site covers income up to tax year " + label(maxFy) + " (to 31 March " + (maxFy + 1) + "). Rates and dates for " + fy + " will be added once they are announced.";
      r.rows = [["Date or year", esc(from)], ["Year", "Tax year " + fy], ["Law", "Income-tax Act, 2025"]];
      return r;
    }
    if (y < minFy) {
      r.n.status = "old";
      r.verdict = "Financial year " + fy + ": <em>older than this page covers</em>";
      r.sub = "This page goes back to " + label(minFy) + ". Under the 1961 Act the assessment year is the next year: " + label(y + 1) + ".";
      r.n.ay = y + 1; r.n.act = 1961;
      return r;
    }
    var now = R.today(), win, link;
    if (y >= 2026) {
      r.n.status = "new"; r.n.act = 2025;
      r.verdict = "Tax year <em>" + fy + "</em>, under the Income-tax Act, 2025";
      r.sub = "The 2025 Act has no assessment year: income earned from 1 April " + y + " to 31 March " + (y + 1) + " is tax year " + fy + ", and that is the label on its return.";
      r.rows = [["Date or year", esc(from)], ["Year", "Tax year " + fy + " (1 April " + y + " to 31 March " + (y + 1) + ")"], ["Assessment year", "None: the 2025 Act dropped the term"], ["Law", "Income-tax Act, 2025"]];
      win = "The return for " + fy + " is due by " + d.itr + " for most people.";
      link = "Work out the tax: the " + R.link("income-tax-calculator", "income tax calculator") + ", " + R.link("old-vs-new", "old or new regime") + " and the " + R.link("advance-tax-calculator", "advance tax calculator") + ".";
    } else {
      var ay = label(y + 1);
      r.n.status = "old"; r.n.ay = y + 1; r.n.act = 1961;
      r.verdict = "Financial year " + fy + ": <em>assessment year " + ay + "</em>, under the Income-tax Act, 1961";
      r.sub = "Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year. Returns and notices for it say AY " + ay + ", even when they are filed or sent after 1 April 2026.";
      r.rows = [["Date or year", esc(from)], ["Financial year (previous year)", fy + " (1 April " + y + " to 31 March " + (y + 1) + ")"], ["Assessment year", ay], ["Law", "Income-tax Act, 1961"]];
      if (y === 2025) {
        var B = R.pd(d.belated), RV = R.pd(d.revised);
        win = now <= B ? "A belated 2025-26 return is open until " + R.words(B) + "; a filed one can be revised until " + R.words(RV) + "."
          : now <= RV ? "The belated window closed on " + R.words(B) + "; a filed return can be revised until " + R.words(RV) + "."
            : "The belated and revised windows have closed; an updated return may still be open.";
        link = "See " + R.link("return-routes-2025-26", "your 2025-26 options today") + ".";
      } else if (y >= 2021) {
        var c = R.checker({ yr: fy, when: "", status: "filed", fix: "less", sit: "none", _given: {} }).n;
        win = c.updOpen ? "Belated and revised returns for " + fy + " have closed. An updated return (ITR-U) is open until " + R.words(c.updEnd) + ", at extra tax."
          : now > c.updEnd ? "The windows to file or change a " + fy + " return have closed: belated, revised and updated (ITR-U, which ran until " + R.words(c.updEnd) + ")." : "";
        link = "See the " + R.link("revised-return-checker", "revised return checker") + " and the " + R.link("updated-return-calculator", "updated return calculator") + ".";
      } else {
        win = "The windows to file or change a " + fy + " return have closed: belated, revised and updated return.";
        link = "For a notice about this year, see the " + R.link("notice-explainer", "notice explainer") + ".";
      }
      r.n.closed = /have closed/.test(win) ? 1 : 0;
    }
    r.hint = win;
    r.notes = [link, "Checked as on " + R.words(now) + ". Information, not advice."];
    r.share = (r.n.ay ? "Financial year " + fy + " is assessment year " + label(y + 1) + " (Income-tax Act, 1961)." : "Income from 1 April " + y + " is tax year " + fy + " (Income-tax Act, 2025, no assessment year).");
    return r;
  };
  TB.tool({ calc: calc });
})();

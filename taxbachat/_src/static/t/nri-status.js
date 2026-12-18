/* Residential status calculator: resident and ordinarily resident, RNOR, non-resident or deemed resident, test by test. */
(function () {
  var N = TB.nri, T = TB.T;
  var SLUG = "residential-status-calculator";

  function calc(v) {
    var days = N.whole(v.days), prev4 = N.whole(v.prev4), prev7 = N.whole(v.prev7), nr10 = N.num(v.nr10);
    if (v._given && !v._given.days && !days) return { empty: true, emptySub: "Enter the days you spend in India this tax year to start." };
    var dEl = typeof document !== "undefined" && document.getElementById("days");
    if (dEl && String(dEl.value || "").trim()) { var inf = {}; TB.tax.parse(dEl.value, { info: inf }); if (inf.bad) return { empty: true, emptySub: "Enter the days you spend in India as a number, such as 150." }; }
    if (days > 365) return { empty: true, emptySub: "A tax year has 365 days, so days in India can’t be more than 365." };
    if (prev4 > 1461) return { empty: true, emptySub: "Four tax years have at most 1,461 days. Check the days in the four years before." };
    if (prev7 > 2557) return { empty: true, emptySub: "Seven tax years have at most 2,557 days. Check the days in the seven years before." };
    if (prev7 < prev4) return { empty: true, emptySub: "Your seven-year total (" + prev7 + ") can’t be smaller than your four-year total (" + prev4 + "): the four years are part of the seven." };
    if (nr10 < 0 || nr10 > 10 || nr10 !== Math.floor(nr10)) return { empty: true, emptySub: "Years as a non-resident must be a whole number from 0 to 10." };
    var p = { kind: v.kind, sit: v.sit, days: days, prev4: prev4, prev7: prev7, nr10: nr10, inc: v.inc, taxElse: v.else === "yes" };
    var c = N.classify(p);
    var cit = c.kind === "citizen";
    var t182 = c.tests[0], alt = c.tests[1], dm = c.tests[2];

    var rows = [];
    rows.push(["Test 1: 182 days or more in this tax year", days + " days: " + (t182.ok ? "met" : "not met")]);
    if (alt.na) rows.push(["Test 2: shorter stay plus 365 days in the four years before", "Not available to you: only the 182-day test counts"]);
    else rows.push(["Test 2: " + alt.thr + " days or more this year and 365 or more in the four years before",
      days + " days, " + prev4 + " before: " + (alt.ok ? "met" : "not met")]);
    if (dm.tested) rows.push(["Test 3: deemed resident (citizen, Indian income over ₹15 lakh, taxed nowhere else)",
      !cit ? "Not for you: citizens only" : dm.ok ? "Met" : !dm.hi ? "Not met: Indian income is ₹15 lakh or less" : "Not met: you are liable to tax in another country"]);

    var verdict, sub, hint = "";
    var how = { d182: "you spent 182 days or more in India", d60: "you spent " + days + " days here after 365 days in the four years before",
      d120: "you spent " + days + " days here, at least 120, with Indian income over ₹15 lakh, after 365 days in the four years before",
      deemed: "you are a citizen with Indian income over ₹15 lakh and no other country taxes you" };
    if (c.status === "nr") {
      verdict = "You are a <em>non-resident</em> for tax year 2026-27";
      sub = "None of the tests that make you resident is met. India taxes only the income that arises or is received in India.";
    } else if (c.status === "rnor") {
      verdict = "You are <em>resident but not ordinarily resident</em> (RNOR) for tax year 2026-27";
      var r = [];
      if (c.why.indexOf("deemed") >= 0) r.push("deemed residents are always RNOR");
      if (c.why.indexOf("band") >= 0) r.push("a citizen or person of Indian origin with Indian income over ₹15 lakh who spends 120 to 181 days here is RNOR");
      if (c.why.indexOf("nine") >= 0) r.push("you were a non-resident in " + nr10 + " of the last 10 years, so you were resident in fewer than 2");
      if (c.why.indexOf("729") >= 0) r.push("you spent " + prev7 + " days here in the seven years before, which is under 730");
      sub = "You are resident because " + how[c.via] + ". You are RNOR because " + r.join(", and ") + ".";
    } else {
      verdict = "You are <em>resident and ordinarily resident</em> for tax year 2026-27";
      sub = "You are resident because " + how[c.via] + ", and you meet both tests for being ordinarily resident, so India taxes your income from everywhere.";
    }
    if (c.notes.length) hint = c.notes.join(" ");
    if (c.status === "nr" && !c.hi && c.kind !== "foreign" && c.sit === "visit" && days >= 120 && prev4 >= 365) hint = (hint ? hint + " " : "") + "If your Indian income (other than from foreign sources) goes above ₹15 lakh, " + days + " days would make you resident (as RNOR).";
    if (c.status === "nr" && c.kind === "citizen" && c.hi && v.else === "yes") hint = (hint ? hint + " " : "") + "You are not deemed resident only because another country taxes you. A country with no income tax would not count, and then you would be deemed resident.";

    var ror = c.ror;
    var work = [["Days this tax year (1 April 2026 to 31 March 2027)", "Your figure", days + " days"],
      ["Days in the four tax years before", "Your figure", prev4 + " days"]];
    work.push(["Test 1: 182 days", days + " ≥ 182?", t182.ok ? "Yes" : "No"]);
    if (!alt.na) work.push(["Test 2: " + alt.thr + " days and 365 before", days + " ≥ " + alt.thr + " and " + prev4 + " ≥ 365?", alt.ok ? "Yes" : "No"]);
    if (dm.tested) work.push(["Test 3: deemed resident", "Citizen, income over ₹15 lakh, taxed nowhere else", dm.ok ? "Yes" : "No"]);
    if (ror) {
      work.push(["Ordinarily resident, part 1", "Resident in at least 2 of the last 10 years: " + ror.resYears + " resident years", ror.a ? "Yes" : "No"]);
      work.push(["Ordinarily resident, part 2", "730 days or more in the last 7 years: " + prev7 + " days", ror.b ? "Yes" : "No"]);
    }
    work.push(["Result", "", N.STATUS[c.status]]);

    var taxed = N.taxedNow(c.status);
    var notes = ["Section 6 of the Income-tax Act, 2025 (the same section number as under the 1961 Act). Days in earlier years follow the 1961 Act, which has the same tests.",
      "Tax status is separate from FEMA status, which decides what your bank account is called and what you may remit."];
    var go = function (s, t) { return "<li><a href=\"../" + s + "/\">" + t + "</a></li>"; };
    var html = "<h3 class=\"nri-sub\">Next steps</h3><ul>" +
      go("returning-nri-planner", "Returning NRI planner: your status year by year after you move back") +
      go("nri-property-tds-calculator", "NRI property TDS calculator: the tax a buyer deducts when you sell") +
      go("lower-tds-when-an-nri-sells-property", "Lower TDS when an NRI sells property") +
      "<li><a href=\"https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/non-resident\" target=\"_blank\" rel=\"noopener\">Income Tax Department: non-resident help page</a></li></ul>";
    return {
      verdict: verdict, sub: sub, hint: hint, html: html,
      rows: rows,
      table: { head: ["Income", "Taxed in India?"], rows: taxed },
      work: work, notes: notes,
      n: { resident: c.resident ? 1 : 0, ror: c.status === "ror" ? 1 : 0, rnor: c.status === "rnor" ? 1 : 0, nr: c.status === "nr" ? 1 : 0,
        deemed: c.via === "deemed" ? 1 : 0, t182: t182.ok ? 1 : 0, alt: alt.ok ? 1 : 0 },
      share: "My residential status for 2026-27: " + N.STATUS[c.status] + ".",
      csv: [["Test", "Result"]].concat(rows).concat([["Status", N.STATUS[c.status]]])
    };
  }
  N.add(SLUG, { calc: calc });
})();

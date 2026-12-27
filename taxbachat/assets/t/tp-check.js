/* Do the transfer pricing rules apply (tools/tp_check.py). Income-tax Act, 2025: associated enterprise 162, international transaction 163,
   specified domestic transaction 164 (above ₹20 crore), records 171 with rule 84, report 172 with rule 85, group file rule 123, fee 428(d),
   penalties 442 and 457. Limits and dates come from the page data. */
(function () {
  var T = TB.T, M = T.money, SLUG = "transfer-pricing-applicability-checker";
  var CLAUSE = { p26: "162(1)(a)(ii)", s26: "162(1)(a)(iii)", fam: "162(1)(i)", firm: "162(1)(k)", board: "162(1)(d)", loan: "162(1)(b)", guar: "162(1)(c)", know: "162(1)(f)", raw: "162(1)(g)", sold: "162(1)(h)", deem: "163(2)" };
  var RECORDS = ["Ownership of your business, and a profile of the group", "What each business does, and the industry",
    "Each deal: nature, terms, price and value", "Who does the work, bears the risk and owns the assets", "Budgets and forecasts that bear on the deal",
    "Outside deals used for comparison, and how alike they are", "Methods considered, the one chosen, and why", "The working of the fair price, with any adjustments",
    "Assumptions and price talks that shaped the price", "Agreements, invoices and letters behind all this"];
  var LIGHT = ["Agreement or email that sets the price", "Every invoice and debit note", "Short note on how the price was set",
    "Any outside price or margin you compared it with", "Ledger of each related party for the year"];

  function calc(v) {
    var D = T.data(), g = v._given || {}, a = Math.round(v.amt || 0), rel = v.rel, pl = v.pl;
    var no = function (s) { return { empty: true, emptySub: s }; };
    var out = function (state, verdict, sub, o) {
      o = o || {};
      return { verdict: verdict, sub: sub, rows: o.rows || [], notes: o.notes || [], html: o.html || "",
        next: '<p><b>What to do</b></p><ul class="tp-l"><li>' + o.next.join("</li><li>") + "</li></ul>",
        n: { state: state, report: o.report ? 1 : 0, records: o.records ? 1 : 0, pen: o.pen || 0, file: o.file || "" }, text: T.strip(verdict) + ". " + sub, csv: o.csv };
    };
    if (!rel) return no("Choose how you are linked to the other business.");
    if (rel === "none") return out("no", "These rules do <em>not apply</em>", "They cover only businesses that are linked in one of the listed ways.",
      { next: ["Check again if ownership, loans or control change during the year.", "If a group company of the client settles your terms, choose that option instead."] });
    if (rel === "low") return out("check", "<em>Probably not covered</em>, but check every link", "Being related is not enough. One of the listed links must exist.",
      { notes: ["Holdings through other companies count. So do loans, guarantees, board seats and dependence on the other’s know-how.", "The law also covers indirect control, which no percentage settles. Ask a chartered accountant if one side runs the other."],
        next: ["Write down why no link applies, and keep it with the ownership chart.", "Price the deals as you would for a stranger."] });
    if (!pl) return no("Choose whether either of you is non-resident in India.");
    var dom = pl === "no", dk = v.dk;
    if (dom && rel === "deem") return out("no", "These rules do <em>not apply</em>", "The outside-client rule needs you, the group company or both to be non-resident.",
      { next: ["Check the residence of the group company that settled the terms."] });
    if (dom && !dk) return no("Choose why the price might matter for tax.");
    if (dom && dk === "none") return out("no", "<em>No report</em> is needed for these dealings", "Ordinary dealings between two residents are outside these rules.",
      { notes: ["Section 36 (old 40A(2)) can still disallow a payment to a related person if it is above a fair price. Keep proof of the market price."],
        next: ["Keep the agreement, invoices and a market quote for each large payment."] });
    if (!g.amt) return no("Enter the total value of related dealings in the year.");
    if (a < 0) return no("Enter a value of zero or more.");
    if (!a) return no("Enter a value above zero. With no dealings in the year, there is nothing to report.");
    if (dom && a <= D.dom) return out("no", "<em>No report</em> is needed at this value", "Dealings between residents are covered only above " + M(D.dom) + " in the year.",
      { rows: [["Your total", a], ["Room left", D.dom - a]],
        next: ["Recheck the total before the year ends: add every listed dealing, not only the largest.", "Keep price records anyway. The tax office can still test the profit behind a tax holiday."] });

    // Covered. Full records: always for a specified domestic transaction, above the rule 84(2) line for an international one.
    var ip = Math.max(0, Math.round(g.ip ? v.ip : v.kind === "ip" ? a : 0)), full = dom || a > D.recs, pen = Math.round(a * D.pen / 100);
    if (!dom && ip > a) return no("Enter a royalty and know-how amount no larger than the total.");
    var file = "";
    if (!dom) file = v.grp === "b" && (a > D.grp || ip > D.grpIp) ? "AB" : "A";
    var rows = [["Why you are covered", "Section " + (dom ? "164" : CLAUSE[rel])], ["Accountant’s report", "Form 48"], ["Report needed by", D.rep], ["Return due", D.ret],
      ["Full price records", full ? "Yes, keep to " + D.keep : "Not at this value"], ["Penalty if records or reporting fail", M(pen)]];
    var notes = ["The report is due one month before the return. Counted strictly from " + D.ret + ", that is " + D.rep + ". The portal may show the last day of October. Check it, and aim for the earlier date.",
      "The penalty is " + D.pen + "% of the value of the deal at fault, shown here on your whole total. Not producing records when asked can bring another " + D.pen + "%, and a late report has its own fee."];
    if (!full) notes.push("Your total is within " + M(D.recs) + ", so the full set of records is not prescribed. You must still be able to show, from what you have, that the price is fair.");
    if (file === "AB") notes.push("Your group is above ₹500 crore and your dealings are above the second limit, so the group file, Form 56, is needed in full by the return date. Those limits use the group’s accounting year.");
    else if (file) notes.push("Part of a group with businesses in different countries? Form 56 Part A is due by the return date even for a small member." + (v.grp ? "" : " If the group’s revenue is above ₹500 crore, more of the form may apply."));
    if (v.kind === "svc" && !dom) notes.push("Software, back-office and similar work may fit a safe harbour, a margin the tax office accepts. You would still need the report and records.");
    if (rel === "deem") notes.push("You are covered because the law treats a deal with an outsider as one with the group when the group settled its terms.");
    var list = full ? RECORDS : LIGHT;
    return out("yes", "Yes, you need an <em>accountant’s report</em>" + (full ? " and full price records" : ""),
      full ? "Your dealings are covered, and large enough for the full records." : "The report has no minimum value. The full records start above " + M(D.recs) + ".",
      { rows: rows, notes: notes, report: 1, records: full, pen: pen, file: file,
        html: "<h3>" + (full ? "Records to keep" : "Papers worth keeping") + '</h3><ol class="tp-l"><li>' + list.join("</li><li>") + "</li></ol>",
        next: ["Give your chartered accountant a list of every related party and deal, including unpaid ones.",
          "Have the records ready by " + D.rep + ". The tax office can ask for them with ten days’ notice, and may add up to thirty days if you apply.",
          "File the return after the report, by " + D.ret + "."],
        csv: [["No.", "Paper to keep"]].concat(list.map(function (p, i) { return [i + 1, p]; })) });
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function (r, v, ctx) {   // both resident: the domestic question; otherwise the kind of deal and the group
      var f = ctx && ctx.form || document.getElementById("tf"), dom = v.pl === "no";
      if (!f) return;
      f.querySelectorAll(".tp-d").forEach(function (e) { e.hidden = !dom; });
      f.querySelectorAll(".tp-i").forEach(function (e) { e.hidden = dom; });
    }
  });
})();

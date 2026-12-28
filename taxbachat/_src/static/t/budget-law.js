/* Budget news: proposed or law, from when, and does it touch the 2026-27 return (tools/budget_law.py quotes the Finance Act, 2026).
     news, speech or Bill = not law;  Act or Gazette rule = law, then the start date decides
     customs or excise duty in a Bill: force of law from the next day, for at most 75 days (Provisional Collection of Taxes Act, 2023)
   No rate and no 2027 proposal is held here. */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data(), SLUG = "budget-proposal-or-law", APR27 = "2027-04-01", APR26 = "2026-04-01";

  function calc(v) {
    var n = { state: "", ret: "", from: "", end: "" }, w = Q.words, today = Q.today();
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var doc = v.doc || "", tax = v.tax || "inc", st = v.st || "no", yr = v.yr || "ns", sd = st === "date" ? v.sd || "" : "", bd = v.bd || "";
    if (!doc) return no("Choose where the news comes from.");
    if (sd && !Q.valid(sd)) return no("Check the start date.");
    var law = doc === "act" || doc === "rule", duty = tax === "cus" && doc === "bill";
    if (duty && bd && !Q.valid(bd)) return no("Check the date the Bill was brought in.");
    if (duty && bd && Q.before(today, bd)) return no("Check the date of the Bill: it is after today.");
    var verdict, sub, rows = [], steps = [], notes = [], hint = "";
    var name = doc === "act" ? "Act" : "notice";

    if (!law) {
      n.state = doc === "news" ? "news" : "prop";
      verdict = doc === "news" ? "Treat it as <em>not law</em> until you see the Act" : "Only <em>proposed</em>. Not law yet";
      sub = doc === "news" ? "News often says “will” for things that are only proposed." : doc === "sp" ? "A speech tells you the plan. The Finance Bill has the exact words, and even that is not law."
        : "It becomes law only if Parliament passes it and the President signs it. It can change before that.";
      if (duty) {
        n.state = "duty";
        verdict = "It is a Bill, but a duty <em>may already apply</em>";
        sub = "Look for a declaration in the Bill. With it, a new or higher customs or excise duty applies from the day after the Bill came in.";
        if (bd) {
          n.from = Q.iso(Q.day(bd) + 1); n.end = Q.iso(Q.day(bd) + K.days);
          rows.push(["With the declaration, from", w(n.from)], ["Ends at the latest, unless the Act has taken over", w(n.end)]);
          if (Q.before(n.end, today)) {
            n.state = "dutyend";
            verdict = "The Bill’s <em>time is over</em>. Look for the Act";
            sub = "A declaration in a Bill lasts " + K.days + " days at most. By now the duty applies only if the Act was passed.";
          }
        } else notes.push("Add the date the Bill was brought in to see the dates.");
        steps.push("Find the page headed “Declaration” in the Bill. It names the clauses that apply at once.");
      }
      if (sd) rows.push(["Start date it proposes", w(sd)]);
      steps.push(doc === "news" ? "Find the change in the Finance Bill or the Finance Act. If you can’t find it, do not rely on it." : "After Parliament passes it, find the same change in the Finance Act. The number can be different.",
        tax === "cus" ? "Ask your customs broker or the customs office before you pay." : "Until then, file and pay under the law as it is today.");
    } else if (st === "ntf") {
      n.state = "wait";
      verdict = "Law, but <em>not started</em> until the Government gives a date";
      sub = "Look for a later notification in the Gazette that names the date.";
      steps.push("Search for a notification that names this section and its start date.", "No notification? Then the old rule still applies.");
    } else if (!sd) {
      n.state = "nodate";
      verdict = "It is law. Now <em>find the start date</em>";
      sub = doc === "act" ? "Look in section 1 of the Act, then in the section itself. A date in the section wins." : "Look for “come into force” near the top of the notice.";
      steps.push("Find the words “with effect from” or “shall come into force on”.", "Then pick “On a date” here and enter it.");
    } else if (Q.before(today, sd)) {
      n.state = "later";
      verdict = "It is law, but it starts on <em>" + w(sd) + "</em>";
      sub = "Until then the old rule applies.";
      steps.push("Follow the old rule until " + w(sd) + ".", "Check again near the date. A later Act can change it.");
    } else {
      n.state = "on";
      verdict = "It is <em>law</em>, and it has started";
      sub = "It started on " + w(sd) + ". Check which year or which payments it covers.";
      steps.push("Read who it covers and from which year.", "Keep the " + name + "’s number and date with your papers.");
    }
    if (law) rows.push(["Start date", sd ? w(sd) : st === "ntf" ? "To be notified" : "Not found yet"]);

    // Does it touch the return for tax year 2026-27, filed from April 2027?
    var ret = "";
    if (tax !== "inc") { n.ret = "na"; ret = "No. This is not income tax"; }
    else if (!law) {
      n.ret = "no"; ret = "No. It is only proposed";
      if (yr === "y26" || yr === "y25") notes.push("It names a year that began before the Budget. If it becomes law it could change a return for that year, so check again before you file.");
    } else if (yr === "y27") { n.ret = "no"; ret = "No. It is for income from 1 April 2027"; }
    else if (yr === "y25") { n.ret = "no"; ret = "No. It is for the year before, 2025-26"; }
    else if (yr === "y26") {
      n.ret = n.state === "on" ? "yes" : "check";
      ret = n.state === "on" ? "Yes, if it covers you. It names 2026-27" : "Maybe. It names 2026-27, but the start date is not here yet. Read the section or ask an adviser";
    } else if (sd && !Q.before(sd, APR27)) { n.ret = "unlikely"; ret = "Probably not. It starts after that year ends. Check if the section names a year"; }
    else if (sd && !Q.before(sd, APR26)) { n.ret = "check"; ret = "Maybe. It starts during that year. Check if the section names a year"; }
    else { n.ret = "check"; ret = "Not clear yet. Find the year named in the section"; }
    // The table holds the short answer; the reason goes in a note, because table values do not wrap on a phone.
    var cut = ret.indexOf(". ");
    rows.push(["Changes your return for April 2026 to March 2027?", cut < 0 ? ret : ret.slice(0, cut)]);
    if (cut > 0) notes.push("<b>Your 2026-27 return:</b> " + ret.slice(cut + 2) + ".");
    if (yr === "y25" && law) hint = "“Assessment year 2026-27” means income of 2025-26. It is easy to mix up with tax year 2026-27.";

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      next: '<p><b>What to do</b></p><ul class="bl-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

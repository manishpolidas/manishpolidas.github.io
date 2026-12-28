/* PM-Vidyalaxmi and CSIS (tools/pm_vidyalaxmi.py quotes the press notes). K = RULE.
     state: full (CSIS, income up to K.full), part (3%, income below K.inc), edge (exactly K.inc), loan (no interest help, loan still open), ask (list not known), no
     about = K.rate% x what has been paid out, equal parts at the start of each year, capped at K.cap, for the course and one more year */
(function () {
  var TB = window.TB, T = TB.T, M = T.money, K = T.data() || {}, SLUG = "pm-vidyalaxmi-checker";

  function help(loan, yrs) {
    var sum = 0, k;
    for (k = 1; k <= yrs + 1; k++) sum += Math.min(K.cap, loan * Math.min(k, yrs) / yrs);
    return Math.round(sum * K.rate / 100);
  }

  function calc(v) {
    var g = v._given || {}, n = { state: "", list: "", about: null, counts: null, guar: false };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var inst = v.inst || "pick", inc = v.faminc || 0, loan = v.ploan || 0, yrs = +(v.yrs || 4);
    if (["yes", "no", "ns", "abroad"].indexOf(inst) < 0) return no("Choose whether the college is on the list.");
    if (!g.faminc) return no("Enter the family income for a year. Enter 0 if there is none.");

    var merit = v.seat !== "quota", listed = merit && (inst === "yes" || inst === "ns");
    // CSIS asks for an approved, accredited college, not the PM-Vidyalaxmi list. The notes bar quota seats for PM-Vidyalaxmi; for CSIS they do not say.
    var csis = inst !== "abroad" && !!v.tech && inc <= K.full, three = listed && inc < K.inc, edge = listed && inc === K.inc, block = !!(v.aid || v.used);
    var state = inst === "abroad" ? "no" : !block && csis ? "full" : !block && three ? "part" : !block && edge ? "edge" : listed ? "loan" : "no";
    n.state = state; n.list = inst; n.guar = listed && !v.used && loan > 0 && loan <= K.guar;
    if (loan > 0) n.counts = Math.min(loan, K.cap);
    if (loan > 0 && (state === "part" || state === "edge")) n.about = help(loan, yrs);

    var ns = inst === "ns" && state !== "full", verdict, sub, rows = [], notes = [], next = [];
    var iff = ns ? "If the college is on the list: " : "";
    if (state === "full") {
      verdict = "You may get <em>all the interest paid</em> while you study";
      sub = "This is the CSIS scheme. It is for technical and professional courses at an approved, accredited college, with a family income up to " + M(K.full) + ". Ask the college if your course counts.";
    } else if (state === "part") {
      verdict = n.about ? iff + "you may get <em>about " + M(n.about) + "</em> of interest paid" : iff + "you may get <em>" + K.rate + "% of the interest rate paid</em>";
      sub = "This is PM-Vidyalaxmi. It covers " + K.rate + " points of the yearly rate during the course and one more year. Only " + K.slots + " students get it each year, so do not count on it.";
    } else if (state === "edge") {
      verdict = "You are <em>right on the income limit</em>. Ask first";
      sub = "The government’s note says “less than” " + M(K.inc) + " in one place and “up to” it in another. The bank or the portal can tell you.";
    } else if (state === "loan") {
      verdict = iff + "the <em>loan without security</em> is open to you, but not the interest help";
      sub = v.used ? "The interest help and the guarantee are given only once." : v.aid ? "You cannot have the interest help along with another government scholarship, fee refund or interest subsidy."
        : "The family income is above the " + M(K.inc) + " limit for the interest help.";
    } else {
      verdict = "PM-Vidyalaxmi <em>does not seem to fit</em>";
      sub = inst === "abroad" ? "Study abroad and foreign universities’ campuses are not covered." : !merit ? "Management and NRI quota seats are not covered." : "The college must be on the scheme’s list.";
    }
    if (/^you /.test(verdict)) verdict = "Y" + verdict.slice(1);
    else if (/^the /.test(verdict)) verdict = "T" + verdict.slice(1);

    rows.push(["Loan without security or guarantor", listed ? (ns ? "If the college is listed" : "Yes, you can ask") : "Not under this scheme"]);
    rows.push(["Interest help", state === "full" ? "All, under CSIS" : state === "part" ? K.rate + " points of the rate" : state === "edge" ? "Ask: on the limit" : "No"]);
    if (loan > 0 && (state === "full" || state === "part" || state === "edge")) {
      rows.push(["Part of the loan that counts", n.counts], ["For how long", (yrs + 1) + " years: the course and one more"]);
      if (n.about) rows.push(["Interest help in all, about", n.about]);
    }
    if (listed && loan > 0) rows.push(["Government guarantee to the bank", n.guar ? K.gpc + "%" : v.used ? "Used once already" : "Not above " + M(K.guar)]);

    if (state === "full" && listed) notes.push("You also fit PM-Vidyalaxmi’s income limit. You can get only one of the two interest schemes, and this one pays more.");
    if (state === "full" && !merit) notes.push("You have a management or NRI quota seat. The notes we read do not say if CSIS covers it. Ask the bank.");
    if (state === "part" && inc <= K.full && !v.tech) notes.push("Your family income is also within the CSIS limit. If the course is technical or professional, tick that box: all the interest may be paid.");
    if (state === "part") notes.push("When too many apply, students at government colleges on technical or professional courses come first.");
    if (loan > K.cap && (state === "full" || state === "part" || state === "edge")) notes.push("Interest help is worked out on " + M(K.cap) + " only. You pay all the interest on the rest.");
    if (n.about) notes.push("The amount is our estimate. The real figure depends on the days on which the bank pays out the loan.");
    if (state === "full" || state === "part") notes.push("You must stay in the course, and do well enough from the second year on, or the help stops.");
    if (!loan && state !== "no") notes.push("Enter the loan you need to see more.");
    notes.push("The bank and the scheme authority decide. This page only compares your answers with the published rules.");

    if (state === "no") {
      next.push("Ask the bank for its ordinary education loan, and if any other government help fits.");
      if (inst === "no" && !v.tech && inc <= K.full) next.push("Is the course technical or professional? Tick that box: another scheme, CSIS, may fit.");
      if (inst === "no") next.push("Ask the college to confirm. The list changes with the yearly rankings.");
    } else {
      if (inst !== "yes") next.push(state === "full" ? "Ask the college if the course is approved for CSIS." : "Ask the college if it is on the PM-Vidyalaxmi list this year. Do this before you pay a fee.");
      next.push("Apply on the portal as soon as you have the admission letter. Type pmvidyalaxmi.co.in yourself; do not use a link from a message.");
      if (state !== "loan") next.push("Once the loan is paid out, make the separate request for interest help on the portal.", "Ask which income certificate the portal takes, and get it early.");
      next.push("Ask the bank to write down its rate for this scheme and for its ordinary education loan, and compare.");
    }

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      next: '<p><b>What to do</b></p><ul class="pvl-l"><li>' + next.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

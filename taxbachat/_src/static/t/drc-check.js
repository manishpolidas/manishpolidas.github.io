/* Dispute Resolution Committee checker (tools/drc_check.py): section 379 of the Income-tax Act, 2025 (old 245MA) and rules 196
   to 199 of the Income-tax Rules, 2026. Limits and the fee come from the page data. The last date and fee of a first appeal are
   the appeal calculator's own (appeal-deadline.js). The one month to apply is from the e-filing portal's FAQ on the old form. */
(function () {
  var T = TB.T, M = T.money, SLUG = "dispute-resolution-committee-checker";
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var ok = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m || +m[1] < 1990 || +m[1] > 2200) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var words = function (s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); };
  // One month on: the same day of the next month, or its last day.
  function nextMonth(s) {
    var y = +s.slice(0, 4), m = +s.slice(5, 7) + 1;
    if (m > 12) { m = 1; y++; }
    return y + "-" + p2(m) + "-" + p2(Math.min(+s.slice(8), new Date(Date.UTC(y, m, 0)).getUTCDate()));
  }
  var num = function (s) { return +s.replace(/-/g, ""); };
  var iso = function (n) { n = String(n); return n.slice(0, 4) + "-" + n.slice(4, 6) + "-" + n.slice(6); };

  // Order type: [listed in rule 199(a)?, what the check says, the appeal calculator's order type ("" = no first appeal yet)]
  var KIND = {
    intim: [1, "An intimation on your return is listed, if you object to its adjustments", "intim"],
    asmt: [1, "An assessment or reassessment order is listed", "asmt"],
    draft: [1, "A draft order under section 275(1) is listed", ""],
    rect: [1, "A rectification order that raises the assessment or cuts a loss is listed", "rect"],
    tdsint: [1, "A TDS or TCS intimation is listed, if you object to its adjustments", "tds"],
    tds: [1, "An order under section 398 for TDS or TCS not deducted, collected or paid is listed", "tds"],
    drp: [0, "An order passed on directions of the Dispute Resolution Panel is left out of the list", ""],
    pen: [0, "A penalty order on its own is not in the list", "pen"],
    other: [0, "This order is not in the list", ""]
  };

  function calc(v) {
    var L = (T.data() || {}).lim || {};
    var kind = KIND[v.ot] ? v.ot : "intim", K = KIND[kind], isTds = kind === "tds" || kind === "tdsint";
    if (!v._given["var"]) return { empty: true, emptySub: "Enter the total of the changes made in the order." };
    if (v["var"] < 0) return { empty: true, emptySub: "Enter the changes as a plain total, without a minus sign." };
    var filed = v.filed !== "no";
    if (filed && !v._given.ri) return { empty: true, emptySub: "Enter the total income shown in your return." };
    var sd = ok(v.sd) ? v.sd : "", now = ok(v.when) ? v.when : TB.todayIST();
    if (sd && sd > now) return { empty: true, emptySub: "Enter a date received that is not after the check date." };

    var C = [], add = function (what, st, why) { C.push({ what: what, st: st, why: why }); };
    add("Type of order", K[0] ? "yes" : "no", K[1] + " (rule 199(a)).");
    add("Changes up to " + M(L.variation), v["var"] <= L.variation ? "yes" : "no",
      M(v["var"]) + (isTds ? ", counted on the amount on which tax was not deducted or collected." : " in all, adding every change in the order."));
    if (filed) add("Income in your return up to " + M(L.income), v.ri <= L.income ? "yes" : "no", M(v.ri) + " as you returned it, not as the officer worked it out.");
    else add("Return filed for that year", kind === "tds" ? "no" : "ask", kind === "tds" ? "For this order, rule 199(a)(v) needs a return to have been filed."
      : "The Act applies the income limit only “where the assessee has filed a return”, but the portal’s FAQ lists a filed return as a condition.");
    add("Not from a search, survey or foreign information", v.srch ? "no" : "yes", v.srch ? "The Act leaves out an order based on any of these." : "You ticked none of them.");
    add("No prosecution or conviction", v.pros ? "no" : "yes", v.pros ? "Rule 199(b) leaves out a person in this position." : "You did not tick this.");
    if (v.det) add("Other bars on the person", "ask", "Rule 199(b) has exceptions, for example for a detention order that was revoked. Take advice.");

    var ap = v.ap === "pend" || v.ap === "done" ? v.ap : "no", last = sd ? nextMonth(sd) : "", late = !!(sd && now > last);
    if (ap === "done") add("Appeal not yet decided", "no", "The portal describes this route as an alternative for cases pending or yet to be filed before the Commissioner (Appeals).");
    else if (ap === "pend") add("No appeal pending", "ask", "The portal’s one-month window is for a case where no appeal is filed yet; its window for older pending appeals ended on 30 September 2024. An accepted application also means withdrawing the appeal.");
    if (sd) add("Within one month of receiving the order", late ? "ask" : "yes", late ? "The month ended on " + words(last) + ". Whether a late application is taken is not something we could confirm."
      : "Apply by " + words(last) + ".");

    var bad = C.filter(function (c) { return c.st === "no"; }), ask = C.filter(function (c) { return c.st === "ask"; });
    var res = bad.length ? "no" : ask.length ? "ask" : "yes";

    // The first appeal, from the appeal calculator.
    var A = null;
    if (sd && K[2] && ap !== "done") {
      var r = TB.calc["appeal-deadline-and-fee-calculator"]({ fo: "cit", ot: K[2], sd: sd, when: now, ai: isTds ? 0 : v.ai, rf: "yes", tr: 0, tp: 0, _given: { ai: !isTds && v._given.ai } });
      if (!r.empty) A = { last: iso(r.n.last), left: r.n.daysLeft, fee: r.n.fee };
    }
    var verdict = res === "yes" ? "You <em>look eligible</em> for the Dispute Resolution Committee"
      : res === "ask" ? "You <em>may be eligible</em>: " + ask.length + (ask.length === 1 ? " point" : " points") + " to settle first"
      : "You <em>don’t look eligible</em> for the Dispute Resolution Committee";
    var sub = res === "no" ? bad.map(function (c) { return c.what; }).join("; ") + ": not met on what you entered."
      : (last && !late ? "Apply in Form 34BC / 119 by " + words(last) + ", with a fee of " + M(L.fee) + "." : "The application is Form 34BC / 119, with a fee of " + M(L.fee) + ".");
    var hint = "";
    if (A && A.left >= 0 && ap === "no") hint = "<b>Keep the appeal date in view: " + words(A.last) + ".</b> " + (res === "no" ? "An appeal is still open to you." : "If you apply and are turned down, you may need to appeal quickly.");
    else if (A && ap === "no") hint = "<b>The time to appeal ended on " + words(A.last) + ".</b> A late appeal needs sufficient cause.";
    if (kind === "draft") hint = "<b>A draft order has its own clock.</b> You accept it or file objections within 30 days of receiving it (section 275(2)).";

    var W = { yes: "Met", no: "Not met", ask: "Unclear" };
    var rows = [["Conditions met", C.length - bad.length - ask.length + " of " + C.length]];
    if (last) rows.push(["Apply to the Committee by", words(last)]);
    rows.push(["Committee fee", L.fee]);
    if (A) rows.push(["Appeal by", words(A.last)], ["Appeal fee", v._given.ai || isTds ? A.fee : "Add the income in the order"]);

    var td = function (a) { return "<tr>" + a.map(function (x) { return "<td>" + x + "</td>"; }).join("") + "</tr>"; };
    var cmp = [
      ["Form", "Form 34BC / 119", "Form 35 / 99"],
      ["Fee", M(L.fee), A && (v._given.ai || isTds) ? M(A.fee) : "Depends on total income"],
      ["Last date", last ? words(last) : "One month from receiving the order", A ? words(A.last) : K[2] ? "30 days, once you add the date" : "None yet on this order"],
      ["Who decides", "Three members: two retired tax officers and one serving Commissioner", "Commissioner (Appeals) or Joint Commissioner (Appeals)"],
      ["Penalty and prosecution", "Can cut or waive penalty and give immunity, on conditions", "Decides the appeal; no immunity from prosecution"],
      ["If you disagree with the result", "No appeal or revision against the order that follows, says the portal", "You can go to the Appellate Tribunal"]
    ];
    var html = "<h3>Committee or first appeal?</h3><div class=\"tscroll\"><table class=\"tt dc-t\"><thead><tr><th><span class=\"vh\">Point</span></th><th>Committee</th><th>First appeal</th></tr></thead><tbody>" + cmp.map(td).join("") + "</tbody></table></div>";

    var todo = [];
    if (res === "no") {
      if (kind === "draft") todo.push("Decide within 30 days of receiving the draft whether to accept it or object.");
      else if (ap === "no") todo.push("Compare the other routes: rectification, appeal and revision.");
      else todo.push("Carry on with the appeal, or ask a chartered accountant about the next stage.");
    } else {
      if (ask.length) todo.push("Settle the unclear points with a chartered accountant before you pay the fee.");
      todo.push("Gather the order or draft, any notice of demand, proof of tax paid on your return, and your evidence.");
      todo.push("Write your grounds: each change you dispute, and why.");
      if (v.paid === "no") todo.push("Pay the tax due on the income in your return. Without it the Committee can’t cut a penalty or give immunity.");
      todo.push("Look for Form 34BC (years up to 2025-26) or Form 119 (from tax year 2026-27) under e-File, Income Tax Forms on the e-filing portal.");
      if (ap === "pend") todo.push("Don’t withdraw the appeal until the Committee accepts your application.");
    }
    var notes = [];
    if (res !== "no") notes.push("Once the Committee accepts your application, the portal says you can’t go back to the Commissioner (Appeals). If it rejects the application, you can appeal, and the time it took to decide on admission is left out.");
    if (kind === "draft") notes.push("Whether an application to the Committee stops the 30 days on a draft order is not something we could confirm.");
    if (v.paid === "no") notes.push("Rule 198(1) asks for the tax on your returned income to be paid in full before any penalty is cut or immunity given.");
    if (sd && sd < "2026-04-01") notes.push("You received this order before 1 April 2026. The month to apply has most likely ended.");
    notes.push("The one-month limit comes from the portal’s FAQ on the earlier Form 34BC. Check the date on the portal before you rely on it.");
    notes.push("Which form: an order about 2025-26 or an earlier year stays with the 1961 Act’s procedure (section 536(2)(c)), so section 245MA and Form 34BC. Form 119 is for tax year 2026-27 onward. If the portal shows only one of them, follow the portal.");

    return {
      verdict: verdict, sub: sub, hint: hint, rows: rows, html: html, notes: notes,
      table: { cls: "dc-t", head: ["Condition", "Result", "Why"], rows: C.map(function (c) { return { cls: c.st === "no" ? "hi" : "", cells: [c.what, W[c.st], c.why] }; }) },
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      n: { ok: res === "yes" ? 1 : 0, res: res, bad: bad.length, ask: ask.length, last: last ? num(last) : 0, appeal: A ? num(A.last) : 0, fee: A && (v._given.ai || isTds) ? A.fee : 0 },
      text: T.strip(verdict) + ". " + sub,
      csv: [["Condition", "Result", "Why"]].concat(C.map(function (c) { return [c.what, W[c.st], c.why]; }))
    };
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

/* Notice served date and reply clock (tools/notice_clock.py). Section 501 of the Income-tax Act, 2025 names the ways to serve a notice
   but no day, so the date is a working one: electronic = the day it was sent or appeared; post = delivery; by hand or fixed = that day.
   The period leaves out its first day. The safe date counts the same period from the earliest date known. */
(function () {
  var T = TB.T, Q = TB.eq, SLUG = "notice-served-date-and-reply-clock";
  var WD = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var wd = function (s) { return WD[(Q.day(s) + 4) % 7]; };          // 1 January 1970 was a Thursday
  var full = function (s) { return Q.words(s) + " (" + wd(s) + ")"; };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var ELEC = { portal: 1, email: 1, app: 1 };

  function calc(v) {
    var none = { svc: "", last: "", safe: "", left: 0, doubt: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var bad = ["nd", "sd", "rd", "ld"].some(function (k) { return v[k] && !Q.valid(v[k]); });
    if (bad) return no("Check the dates.");
    var mode = v.mode || "portal", el = !!ELEC[mode], pk = v.pk || "days", nd = v.nd || "", sd = v.sd || "", rd = v.rd || "";
    if (!sd && !rd) return no("Enter the date the notice was sent or reached you.");
    if (sd && rd && Q.before(rd, sd)) return no("Check the dates: it can’t reach you before it was sent.");
    if (nd && rd && Q.before(rd, nd)) return no("Check the dates: it can’t reach you before the date printed on it.");

    var svc, why, doubt = 0, notes = [];
    if (el) {
      svc = sd || rd;
      why = sd ? "the day it was sent or appeared" : "the day you opened it";
      if (!sd) { doubt = 1; notes.push("You gave only the day you opened it. An electronic notice likely counts from the day it was sent, so find that date on the portal or e-mail."); }
      if (v.adr === "no" && sd && rd && sd !== rd) {
        svc = rd; why = "the day you first saw it, as it went to an address that is not yours"; doubt = 1;
      }
    } else if (mode === "post") {
      svc = rd || sd; why = rd ? "the day it was delivered" : "the day it was posted, as you gave no delivery date";
      if (!rd) { doubt = 1; notes.push("With no delivery date, this counts from posting, which is the cautious way. Look up the delivery date on the tracking page."); }
    } else { svc = rd || sd; why = mode === "hand" ? "the day you got it" : "the day it was fixed or found"; }
    if (mode === "fixed") { doubt = 1; notes.push("Fixing a notice to a door has its own conditions. Ask a chartered accountant whether they were met."); }
    if (v.adr === "no") { doubt = 1; notes.push("You say it went to a wrong or old address. The tax office may still say the address was on its records. Raise the point in writing in your first reply, and reply by the safer date."); }
    if (v.adr === "ns") { doubt = 1; notes.push("Compare the address or e-mail on the notice with your portal profile, PAN record and last return."); }
    if (nd && sd && Q.before(sd, nd)) notes.push("It was sent before the date printed on it. Keep proof of both dates.");

    var per = v.per || 0, last = "", safe = "", base = svc, first = [nd, sd, svc].filter(Boolean).sort()[0], how = "";
    if (pk === "days" || pk === "months") {
      if (!per) return no("Enter how many " + pk + " the notice gives.");
      if (per < 0 || per !== Math.floor(per) || per > (pk === "days" ? 730 : 24)) return no("Check the number of " + pk + " the notice gives.");
      if (v.frm === "nd") {
        if (!nd) return no("Enter the date printed on the notice: its period runs from there.");
        base = nd;
      }
      var add = function (s) { return pk === "days" ? Q.iso(Q.day(s) + per) : Q.addMonths(s, per); };
      last = add(base); safe = add(first);
      how = (pk === "days" ? days(per) : per + (per === 1 ? " month" : " months")) + " after " + Q.words(base);
    } else if (pk === "date") {
      if (!v.ld) return no("Enter the fixed date in the notice.");
      last = safe = v.ld; how = "The date in the notice";
      if (nd && Q.before(last, nd)) return no("Check the dates: the reply date is before the date of the notice.");
    }

    var today = Q.today(), left = last ? Q.day(last) - Q.day(today) : 0, rows = [["Likely served on", full(svc)]], ev = [], verdict, sub;
    var early = !!last && Q.before(safe, last), sLeft = last ? Q.day(safe) - Q.day(today) : 0;
    if (!last) {
      verdict = "Likely served on <em>" + Q.words(svc) + "</em>";
      sub = "This uses " + why + ". The notice gives no time to reply, so reply soon and ask the officer for the date.";
    } else {
      verdict = left < 0 ? "The reply date was <em>" + Q.words(last) + "</em>" : "Reply by <em>" + Q.words(last) + "</em>";
      sub = "Likely served on " + Q.words(svc) + ": " + why + ".";
      rows.push(["Last date to reply", full(last)], ["How it is counted", how]);
      if (early) rows.push(["Safer date to aim for", full(safe)]);
      rows.push(left < 0 ? ["Days past the last date", days(-left)] : ["Days left", left === 0 ? "Today is the last day" : days(left)]);
      if (pk === "date" && Q.before(last, svc)) notes.push("The date in the notice had already passed when it reached you. Say so, and ask for a new date.");
      else if (left < 0) notes.push("The date has passed. Reply anyway, explain the delay and ask for it to be accepted. If an order has come, look at an appeal instead.");
      if (/^S/.test(wd(last))) notes.push("The last date falls on a " + wd(last) + ". Reply before it. Do not count on an extra day.");
      var evt = function (iso, name, line) { if (!Q.before(iso, today)) ev.push({ iso: iso, slug: SLUG, name: name, line: line }); };
      if (early) evt(safe, "Safer date to reply to the tax notice", "Counted from the earliest date on the notice.");
      evt(last, "Reply to the tax notice", "Check the date against the notice itself.");
    }
    if (last && pk !== "date") notes.push("If the notice prints a fixed date as well, go by that date.");

    var html = ev.map(function (e) {
      return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="notice-reply-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
    }).join(" ");
    var steps = ["Save the notice, the e-mail or envelope, and a screenshot showing the date.", "Reply on the portal and keep the receipt it gives you."];
    if (last && left >= 0) steps.push("Need longer? Ask before " + Q.words(sLeft >= 0 ? safe : last) + ".");
    if (doubt) steps.push("Unsure about the service date? Use the safer date, and put any objection in writing.");
    return {
      verdict: verdict, sub: sub, rows: rows,
      hint: early && left >= 0 ? (sLeft >= 0 ? "To be safe, reply by " + Q.words(safe) + ". That counts from the earliest date you gave, in case the officer does too."
        : "Reply now. Counted from the earliest date you gave, the time ended on " + Q.words(safe) + ".") : "",
      html: html ? "<p>" + html + "</p>" : "", notes: notes,
      next: '<p><b>What to do</b></p><ul class="nc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: { svc: svc, last: last, safe: safe, left: left, doubt: doubt, events: ev.length },
      text: T.strip(verdict) + ". Likely served on " + Q.words(svc) + ".",
      csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

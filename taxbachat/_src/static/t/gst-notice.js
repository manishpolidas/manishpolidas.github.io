/* GST notice explainer (tools/gst_notice.py holds the notices and the law read).
     legal last day = got + days | got + working days (Sundays skipped) | got + months;  shown = the earlier of that and the date in the notice
     DRC-01: pay without penalty by issue + 60 days (2024-25 on) or 30 days (before)
   No GSTIN, name or notice text is asked for. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || { n: [] }, SLUG = "gst-notice-explainer";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  function plus(s, n) { return Q.iso(Q.day(s) + n); }
  function work(s, n) { var d = Q.day(s); while (n > 0) { d++; if (new Date(d * 864e5).getUTCDay() !== 0) n--; } return Q.iso(d); }
  function ul(a) { return '<ul class="gn-l"><li>' + a.join("</li><li>") + "</li></ul>"; }

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "" } }; };
    var x = D.n.filter(function (k) { return k.id === v.n; })[0], today = Q.today(), got = v.got || "", by = v.by || "", iss = x && x.pay ? v.iss || "" : "";
    if (!x) return no("Choose the notice you got.");
    if ([got, by, iss].some(function (s) { return s && !Q.valid(s); })) return no("Enter the dates again: one of them does not exist.");
    if ((got && Q.before(today, got)) || (iss && Q.before(today, iss))) return no("Enter dates of the notice that are not in the future.");
    if (got && by && Q.before(by, got)) return no("Enter a last date on or after the day you got the notice.");
    if (got && iss && Q.before(got, iss)) return no("Enter an issue date on or before the day you got the notice.");

    var law = !got ? "" : x.wdays ? work(got, x.wdays) : x.months ? Q.addMonths(got, x.months) : x.days ? plus(got, x.days) : "";
    var span = x.wdays ? x.wdays + " working days" : x.months ? x.months + " months" : x.days ? (x.upto ? "up to " : "") + days(x.days) : "";
    var last = x.appeal && law ? law : law && by ? (Q.before(by, law) ? by : law) : law || by, left = last ? Q.day(last) - Q.day(today) : null;
    var rows = [["Form", x.form], ["What it is", x.name]], notes = [], ev = [], urgent = "", n = { state: "", law: law, last: last, left: left, pay: "", extra: "" };
    if (span) rows.push(["Time the law gives", span + " from the day you got it"]);
    if (law) rows.push(["Last day by that count", Q.words(law)]);
    if (by) rows.push([x.appeal ? "Pay by, as the order says" : "Date in the notice", Q.words(by)]);
    rows.push(["How to answer", x.reply]);
    if (x.pay && iss) {
      n.pay = plus(iss, D.pay[v.fy === "old" ? "old" : "new"]);
      rows.push(["Pay tax and interest with no penalty by", Q.words(n.pay) + (Q.before(n.pay, today) ? " (passed)" : "")]);
      notes.push("Paying without a penalty is for cases with no claim of fraud, and only if you agree with the tax. It does not cover tax you declared or collected and then left unpaid for over 30 days.");
    } else if (x.pay) notes.push("Add the issue date to see how long you can pay without a penalty.");
    if (x.more && law) { n.extra = plus(law, x.more); rows.push(["With an extra late fee, up to", Q.words(n.extra)]); }
    if (x.appeal) {
      if (law) { n.extra = Q.addMonths(law, D.late); rows.push(["Late appeal, only for a good reason", "Up to " + Q.words(n.extra)]); }
      notes.push("Payment is also due within three months of the order, or sooner if the order says so. An appeal, with the 10% paid, holds back recovery of the rest.");
    }
    if (x.appeal && by) notes.push("If you neither pay nor appeal by the date in the order, recovery can start, even though the time to appeal is longer.");
    else if (law && by && law !== by) notes.push("The two dates differ. This page uses the earlier one, to be safe.");
    if (!span && !by) notes.push("The law we read sets no number of days for this one. Look for the reply date in the notice and enter it.");
    if (x.wdays) notes.push("Working days here leave out Sundays only. Offices may also close on Saturdays and holidays, which could give you a little longer. Do not rely on it.");
    notes.push("Forms and steps can change. If the notice says something else, follow the notice.");

    var verdict, sub = x.means, pro = x.ca ? "Get a GST professional to look at this before you reply." : "You can often answer this yourself. If the amount is large or a point is unclear, get a professional.";
    var act = x.appeal ? "Appeal or pay by" : x.id === "19" ? "Apply by" : x.id === "3a" || x.id === "13" ? "File the return by" : "Reply by";
    if (!last) { n.state = "nodate"; verdict = "<em>" + x.name + "</em>"; if (span) sub += " Enter the day you got it to see your last day."; }
    else if (left < 0) {
      n.state = "over"; verdict = "The last day has <em>passed</em>: " + Q.words(last);
      sub += " It went by " + days(-left) + " ago."; urgent = "Act today. " + (x.appeal || x.id === "19" ? "Call a professional now: a late application needs a good reason." : "Reply now even though it is late, and call a professional. The officer may not accept it, and may already have decided.");
    } else {
      n.state = left <= 3 ? "soon" : "open"; verdict = act + " <em>" + Q.words(last) + "</em>"; sub += left ? " You have " + days(left) + " left." : " That is today.";
      ev.push({ iso: last, slug: SLUG, name: x.form + ": last day to act", line: "Do it a few days early. Follow the date in the notice if it is sooner." });
    }
    var S = (urgent ? [urgent] : []).concat(x.do, [pro]);
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, hint: "<b>If you do nothing or reply late:</b> " + x.risk,
      html: "<h3>Keep these ready</h3>" + ul(x.get) + ev.map(function (e) {
        return '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="gst-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button></p>";
      }).join(""),
      next: "<p><b>What to do</b></p>" + ul(S), csv: [["Item", "Value"]].concat(rows), n: n
    };
  }
  TB.tool({ calc: calc, render: function (r, v) {
    var e = document.getElementById("gn-pay"), x = D.n.filter(function (k) { return k.id === v.n; })[0];
    if (e) e.hidden = !(x && x.pay);
  } });
})();

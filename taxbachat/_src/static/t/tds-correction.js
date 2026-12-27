/* Last dates for a mistake in a filed TDS or TCS statement (tools/tds_correction.py). Income-tax Act, 2025: correction 397(3)(f), processing
   399(2), default order 398(5). A tax year is named by its first year: year y ends on 31 March of y + 1. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, SLUG = "tds-statement-correction-window", DAY = 864e5, NEW = 2026;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function iso(t) { return new Date(t).toISOString().slice(0, 10); }
  function pd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]);
    return iso(t) === m[0] ? t : null;
  }
  function words(t) { var d = new Date(t); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); }
  function yearOf(t) { var d = new Date(t); return d.getUTCMonth() >= 3 ? d.getUTCFullYear() : d.getUTCFullYear() - 1; }
  function end(y, plus) { return Date.UTC(y + 1 + plus, 2, 31); }
  function num(t) { return +iso(t).replace(/-/g, ""); }
  var FIX = {
    pan: ["Get the right PAN from the person in writing, and check the name on it.", "Check the rate too. Without a PAN that works, a higher rate may have applied."],
    amt: ["Match the amount and tax with your books and the challan.", "If you deducted too little, pay the shortfall and interest before you file the correction."],
    chn: ["Match the bank code, date, serial number and amount with the challan.", "Check that the challan has enough unused balance for the statement."],
    sec: ["Check the right section, and the rate for it.", "If the right rate is higher, pay the shortfall and interest before you file the correction."],
    row: ["List the people left out or added, with PAN, amount, date and tax.", "Check that the challan covers everyone you add."]
  };

  function calc(v) {
    var fd = pd(v.fd), now = pd(v._today || TB.todayIST()), y = +v.ty || NEW, q = +v.qt || 1, f141 = v.sk === "f141";
    if (fd === null) return { empty: true, emptySub: "Enter the date you filed the statement." };
    if (f141 !== q > 4) return { empty: true, emptySub: f141 ? "Pick a Form 141 month, April to February or March." : "Pick the quarter of the statement." };
    // The earliest day it could be filed: Form 141 any time from April (or March); a quarterly statement after its quarter.
    var from = f141 ? Date.UTC(q === 6 ? y + 1 : y, q === 6 ? 2 : 3, 1) : Date.UTC(y, 3 + 3 * q, 1);
    if (fd > now) return { empty: true, emptySub: "Enter a filing date that is not after today." };
    if (fd < from) return { empty: true, emptySub: "Pick the tax year and period again: this one had not " + (f141 ? "started" : "ended") + " by the filing date." };
    var cd = pd(v.cd), dueY = q === 4 || q === 6 ? y + 1 : y, last = end(dueY, 2), pre = y < NEW, notes = [];
    if (cd !== null && cd < fd) return { empty: true, emptySub: "Enter a correction date on or after the date you first filed." };

    var left = Math.round((last - now) / DAY), open = left >= 0, done = cd !== null && cd <= now, inTime = cd === null || cd <= last;
    var proc = end(yearOf(fd), 1), procC = cd !== null && inTime ? end(yearOf(cd), 1) : 0;
    var def = pre ? 0 : Math.max(end(y, 6), procC ? end(yearOf(cd), 2) : 0);
    var o = { n: { last: num(last), left: left, open: open ? 1 : 0, proc: num(proc), procC: procC ? num(procC) : 0, def: def ? num(def) : 0 } };

    if (done && inTime) { o.verdict = "Corrected in time: the last date is <em>" + words(last) + "</em>"; o.sub = "The correction can be processed until " + words(procC) + "."; }
    else if (!open) { o.verdict = "The last date to correct it was <em>" + words(last) + "</em>"; o.sub = "The Act has no late route for a correction statement."; }
    else if (!inTime) { o.verdict = "Correct it by <em>" + words(last) + "</em>"; o.sub = "The date you plan, " + words(cd) + ", is too late."; }
    else { o.verdict = "Correct it by <em>" + words(last) + "</em>"; o.sub = left ? "You have " + left + (left === 1 ? " day" : " days") + " left. Sooner is better, so that the other person’s tax credit is right." : "That is today."; }

    var past = function (t) { return words(t) + (t < now ? " (passed)" : ""); };
    o.rows = [["Last date to correct the statement", past(last)], ["Last date for the result of the first filing", past(proc)]];
    if (procC) o.rows.push(["Last date for the result of the correction", past(procC)]);
    o.rows.push(["Last date to treat you as in default", def ? past(def) : "Under the 1961 Act, not worked out"]);

    var ev = [];
    if (open && !done) ev.push({ t: last, name: "Correct the TDS or TCS statement", line: "Last date for a correction statement. File well before it." });
    [proc, procC].forEach(function (t, i) {
      if (t && t >= now && (i === 0 || t !== proc)) ev.push({ t: t, name: "Processing result of the TDS or TCS " + (i ? "correction" : "statement"), line: "The department’s last date to send it. Check the TDS portal." });
    });
    if (ev.length) {
      o.html = "<p><b>Add to your calendar</b></p><p>" + ev.map(function (e) {
        var x = { iso: iso(e.t), slug: SLUG, name: e.name, line: e.line };
        return '<button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(x)) + '" data-file="tds-correction-' + x.iso + '.ics">' + words(e.t) + "</button>";
      }).join(" ") + "</p>";
    }
    var D = T.data() || {};
    notes.push("Incorrect information in a statement can bring a penalty of " + M(D.penMin) + " to " + M(D.penMax) + ", unless you prove a reasonable cause.");
    if (pre) notes.push("This is a year under the 1961 Act. The processing date assumes that Act’s limit is also one year, so check it.");
    if (pre && v.sk === "tcs") notes.push("The 2025 Act’s two years do not name old TCS statements. Check the date on the TDS portal.");
    if (f141) notes.push("Form 141 may have its own correction steps, and the other person may have to approve. Check the TDS portal.");
    o.notes = notes;

    var todo;
    if (done && inTime) todo = ["Check on the TDS portal that the correction was accepted.", "Ask the other person to check that their tax credit is right.", "Download a fresh certificate and give it to them."];
    else if (!open) todo = ["Check the TDS portal for any demand on this statement.", "Tell the other person, so that they can protect their tax credit.", "Ask a chartered accountant what can still be done."];
    else todo = (FIX[v.er] || FIX.pan).concat(["File the correction on the TDS portal, and keep the receipt.", "After it is processed, give the other person a fresh certificate."]);
    o.next = "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>";
    o.csv = [["Item", "Date"]].concat(o.rows);
    o.text = T.strip(o.verdict) + ". " + o.sub;
    return o;
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

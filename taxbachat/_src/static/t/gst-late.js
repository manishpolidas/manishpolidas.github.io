/* GST late fee and interest for one return (tools/gst_late.py quotes the law). Amounts in D are the CGST half; SGST is equal.
     fee      = min(days x (nil ? dayNil : day), cap) x 2
     interest = cash tax (less money already in the ledger on the due date) x rate x days / 365, GSTR-3B only */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, M = T.money, SLUG = "gst-late-fee-interest-calculator";
  var NAME = { "3b": "GSTR-3B", "1": "GSTR-1", "4": "GSTR-4" };
  var dd = function (n) { return n.toLocaleString("en-IN") + (n === 1 ? " day" : " days"); };
  function stop(s) { return { empty: true, emptySub: s }; }

  function calc(v) {
    var ret = NAME[v.ret] ? v.ret : "3b", nil = v.nil === "yes", due = v.due || "", filed = v.filed || "", band = D.caps[v.band] ? v.band : "s";
    if (!due) return stop("Enter the due date of the late return.");
    if (!Q.valid(due) || (filed && !Q.valid(filed))) return stop("Enter the dates again: one of them does not exist.");
    if (Q.before(due, ret === "4" ? D.start4 : D.start)) return stop(ret === "4" ?
      "Enter a due date from 1 April 2022. Older GSTR-4 returns had different fees." : "Enter a due date from 1 July 2021. Older returns had different fees and waivers.");
    var tax = Math.max(0, +v.tax || 0), led = Math.max(0, +v.led || 0), itc = v.proc ? Math.max(0, +v.itc || 0) : 0;
    if (ret === "3b" && nil && (tax || itc)) return stop("Choose “No” for a nil return, or clear the tax. A nil GSTR-3B has no tax due.");
    if (ret !== "3b") tax = led = itc = 0;
    if (led > tax) return stop("Enter ledger money up to the cash tax you paid, " + M(tax) + ".");

    var end = filed || Q.today(), late = Q.day(end) - Q.day(due), base = v.proc ? tax + itc : tax - led;
    var per = nil ? D.dayNil : D.day, cap = nil ? D.capNil : ret === "4" ? D.cap4 : D.caps[band], full = Math.ceil(cap / per);
    var fee = function (n) { return v.waived ? 0 : 2 * Math.min(n * per, cap); };
    var intr = function (n) { return Math.round(base * D.rate / 100 * n / D.year); };
    if (late <= 0) return {
      verdict: filed ? "Filed <em>on time</em>. No late fee" : "<em>Not late yet</em>",
      sub: filed ? "It was due on " + Q.words(due) + "." : "It is due on " + Q.words(due) + ". File and pay by then and there is no late fee or interest.",
      rows: [["Return", NAME[ret]], ["Due date", Q.words(due)]], n: { days: 0, fee: 0, interest: 0, total: 0, maybe: 0 }
    };

    var f = fee(late), i = intr(late), hit = late >= full, notes = [];
    var maybe = ret === "3b" && band !== "b" && !v.waived && !Q.before(due, D.waiver) && due.slice(0, 7) === end.slice(0, 7);
    if (maybe) notes.push("The GST Council has recommended no late fee for a return like this, filed in the same month it was due. If a notification has brought that in, the fee is nil. Check the GST portal.");
    if (led && !v.proc) notes.push(M(led) + " was already in your cash ledger, so it is left out of the interest. That follows a GST Council recommendation of June 2024. We have not read the final rule.");
    if (v.proc) notes.push("Interest is on the cash and the credit part, because a case had already started." + (led ? " Ledger money is not left out here." : ""));
    if (ret === "3b" && !nil && !base) notes.push("No cash tax to charge interest on, so only the fee is shown.");

    var rows = [["Return", NAME[ret] + (nil ? ", nil" : "")], ["Late by", dd(late)], ["Late fee", v.waived ? "Waived" : f]];
    if (!v.waived) rows.push(["Half to CGST, half to SGST", M(f / 2) + " each"], ["Fee limit", M(2 * cap) + (hit ? ", reached" : ", reached after " + dd(full))]);
    if (ret === "3b") rows.push(["Interest at " + D.rate + "%", i]);
    rows.push(["Total", f + i]);

    var table = null;
    if (!filed) table = {
      head: ["If you file on", "Late by", "Late fee", "Interest", "Total"],
      rows: [0, 7, 30, 90].map(function (x) { var n = late + x; return [x ? Q.words(Q.iso(Q.day(end) + x)) : "Today", dd(n), fee(n), intr(n), fee(n) + intr(n)]; })
    };
    var work = [];
    if (!v.waived) work.push(["Late fee", dd(late) + " × " + M(2 * per) + (hit ? ", held at the limit" : ""), f]);
    if (base) work.push(["Interest", M(base) + " × " + D.rate + "% × " + late + " ÷ " + D.year, i]);
    return {
      verdict: f + i ? "<em>" + M(f + i) + "</em> for being " + dd(late) + " late" : "Nothing to pay <em>for the delay</em>",
      sub: (v.waived ? "The late fee is waived" : M(f) + " late fee") + (ret === "3b" && !nil ? (v.waived ? ", and " : " and ") + M(i) + " interest" : "") + "." +
        (base ? " This is on top of the tax itself." : "") + (filed ? "" : " Counted up to today."),
      rows: rows, table: table, work: work, notes: notes,
      n: { days: late, fee: f, interest: i, total: f + i, maybe: maybe ? 1 : 0, full: full },
      share: NAME[ret] + " filed " + dd(late) + " late: " + M(f + i) + " in late fee and interest."
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

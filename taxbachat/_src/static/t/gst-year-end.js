/* Hook of gst-year-end-checklist (tools/gst_year_end.py): which year-end GST steps apply and their dates.
   Limits and day counts are page data (RULE in the module, with the rule each comes from). */
(function () {
  var T = TB.T;
  (TB.path = TB.path || {})["gst-year-end-checklist"] = function (v, U, D) {
    var R = D.rule, turn = Math.max(0, v.turn || 0), cr = Math.max(0, v.bcr || 0);
    if (!turn) return { empty: true, emptySub: "Enter your sales for this financial year." };
    if (v.bdate && !U.ok(v.bdate)) return { empty: true, emptySub: "Check the date on the unpaid bill." };
    if (v.bdate && v.bdate > v.start) return { empty: true, emptySub: "Check the unpaid bill: its date is after the day you plan from." };
    var y = U.taxYear(v.start), n = y + 1, ye = n + "-03-31", ny = n + "-04-01";
    var comp = v.scheme === "comp", reg = !comp, fits = turn <= R.comp;
    var opt = reg && !!v.want && fits, out = comp && !fits, lut = reg && !!v.exp;
    var bill = reg && !!v.bdate, last = bill ? U.add(v.bdate, R.payDays) : "", late = bill && last < v.start;
    var todo = [];
    if (out) todo.push("leave the composition scheme");
    if (late) todo.push("give back the credit on the unpaid bill");
    else if (bill && last <= ye) todo.push("pay the old supplier bill");
    if (opt) todo.push("opt for composition");
    if (lut) todo.push("file a new LUT");
    var k = todo.length, s = k > 1 ? todo.slice(0, -1).join(", ") + " and " + todo[k - 1] : todo[0] || "";
    var hints = [];
    if (reg && v.want && !fits) hints.push("<b>Too high for composition.</b> The most it allows in any state is " + T.lakh(R.comp) + " of sales in the year before.");
    if (v.exp && (opt || comp)) hints.push("<b>Exports and composition may not mix.</b> The scheme does not allow sales to other states, and exports are likely to be treated the same way. Ask a CA first.");
    return {
      vals: { reg: reg, opt: opt, out: out, stay: comp && fits, lut: lut, bill: bill, billIso: last, month: v.scheme === "quarterly" && turn > R.quarterly,
        freq: reg && !opt && turn <= R.quarterly, crW: cr ? T.money(cr) + " of credit" : "the credit on the unpaid part", kind: comp ? "comp" : v.scheme === "quarterly" ? "qrmp" : "reg",
        yeIso: ye, nyIso: ny, nyW: U.words(ny), febW: U.words(n + "-02-01"), aprIso: n + "-04-30", itcIso: U.add(ny, 59), novIso: n + "-11-30",
        fy: U.tyWords(y), eg: U.tyWords(n).slice(2) + "/001" },
      verdict: k ? "<em>" + k + (k > 1 ? " things" : " thing") + "</em> to do by " + U.words(ye) : "<em>Nothing extra to file</em> by " + U.words(ye),
      sub: k ? s.charAt(0).toUpperCase() + s.slice(1) + ". The full list is below." : "Keep filing your usual returns, and start new bill numbers on " + U.words(ny) + ".",
      rows: [["Your sales in " + U.tyWords(y), turn], bill ? ["Last day to pay the old bill", U.words(last)] : null, bill && cr ? ["Credit at risk", cr] : null],
      hint: hints.join(" "),
      n: { todo: k, last: last, ye: ye }
    };
  };
})();

/* LTA block tracker (tools/lta_block.py). Rule 278(2) of the Income-tax Rules, 2026: two journeys in a block of four
   calendar years from 2022 (so 2026 to 2029). Rule 278(3) and (4): where the concession was not availed of in a block
   (read here as fewer than two journeys exempt), the first journey in the first calendar year of the next block (2026)
   is exempt and does not count toward that block's two. New regime: no LTA exemption (Act s. 202(2)(a)(i)).
   TB.ltaBlock.compute(v, today) is pure: today is "YYYY-MM-DD", so tests can fix it. */
(function () {
  var T = TB.T, D = T.data(), L = D.lim, B = D.block, N = L.blockLen;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var words = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var daysTo = function (a, b) { return Math.round((Date.parse(b + "T00:00:00Z") - Date.parse(a + "T00:00:00Z")) / 864e5); };
  var jn = function (n) { return n + (n === 1 ? " journey" : " journeys"); };
  var num = function (x) { var n = parseInt(x, 10); return isFinite(n) && n > 0 ? n : 0; };
  var span = B + " to " + (B + N - 1);

  function compute(v, today) {
    if (v.regime !== "old" && v.regime !== "new") return { empty: true, emptySub: "Choose your regime to start." };
    var ys = [], total = 0;
    for (var i = 0; i < N; i++) { var c = num(v["y" + (B + i)]); ys.push(c); total += c; }
    var prev = num(v.prev == null || v.prev === "" ? 2 : v.prev);
    var carryOk = prev < L.journeys, carryUsed = carryOk && ys[0] > 0;
    var counted = total - (carryUsed ? 1 : 0);
    var left = Math.max(0, L.journeys - counted), over = Math.max(0, counted - L.journeys);
    var cd = daysTo(today, D.carryEnd);
    var carry = !carryOk ? "none" : carryUsed ? "used" : cd >= 0 ? "open" : "lapsed";
    // Each journey in order: the carry-over first (rule 278(3)), then the block's two, then any not exempt.
    var rows = [], seen = 0;
    for (var j = 0; j < N; j++) {
      var y = B + j, parts = [];
      for (var k = 0; k < ys[j]; k++) {
        if (j === 0 && k === 0 && carryUsed) parts.push("carried over from " + (B - N) + " to " + (B - 1));
        else { seen++; parts.push(seen <= L.journeys ? "journey " + seen + " of " + L.journeys : "over the limit, not exempt"); }
      }
      rows.push([y, ys[j], parts.length ? parts.join("; ") : "none"]);
    }
    var yearNow = +today.slice(0, 4), blockOver = daysTo(today, D.blockEnd) < 0;
    return { regime: v.regime, prev: prev, ys: ys, total: total, counted: counted, left: left, over: over,
      carry: carry, carryDays: cd, rows: rows, yearNow: yearNow, blockOver: blockOver };
  }

  function view(r) {
    var end = words(D.blockEnd), cEnd = words(D.carryEnd), notes = [], hint = "", verdict, sub;
    var leftTxt = r.left ? "<em>" + jn(r.left) + "</em> left" : "<em>No journeys</em> left";
    if (r.regime === "new") {
      verdict = "New regime: <em>LTA is taxed</em>, whatever the count";
      sub = "Section 202(2)(a)(i) of the Act leaves LTA out of the new regime. In the old regime you would have " +
        (r.left ? jn(r.left) : "no journeys") + " left in " + span + ".";
    } else {
      verdict = leftTxt + " in the " + span + " block";
      sub = r.blockOver ? "The block ended on " + end + "." :
        r.left ? "Journeys taken up to " + end + " count in this block." :
        "A further journey up to " + end + " is not exempt; the next block starts on 1 January " + (B + N) + ".";
      if (r.over) sub += " " + jn(r.over) + " over the limit " + (r.over === 1 ? "is" : "are") + " not exempt.";
    }
    var co = "Carry-over from " + (B - N) + " to " + (B - 1), coVal;
    var old = r.regime === "old";
    if (r.carry === "none") coVal = "None";
    else if (r.carry === "used") coVal = "Used in " + B;
    else if (r.carry === "open") {
      coVal = "Open until " + cEnd;
      if (old) hint = "You got fewer than two LTA journeys exempt in " + (B - N) + " to " + (B - 1) + ", so the first journey you take in " + B +
        " can be exempt on top of the two (rule 278(3) and (4)). It must be taken in " + B + ", which ends on " + cEnd +
        (r.carryDays === 0 ? ", today." : r.carryDays === 1 ? ", tomorrow." : ", in " + r.carryDays + " days.") +
        " A journey in " + (B + 1) + " or later is not the carry-over. Check with your employer how it applies the rule.";
    } else {
      coVal = "Lapsed";
      if (old) hint = "The carry-over from " + (B - N) + " to " + (B - 1) + " could be used only on a journey taken in " + B +
        ", which ended on " + cEnd + ". If you did travel in " + B + ", set the " + B + " count above.";
    }
    var rows = [["Journeys exempt in a block", jn(L.journeys)],
      ["Block", span],
      ["Journeys entered", jn(r.total)],
      ["Counting toward the two", jn(Math.min(r.counted, L.journeys))],
      ["Left", jn(r.left)],
      [co, coVal]];
    if (r.over) rows.push(["Over the limit, not exempt", jn(r.over)]);
    if (r.regime === "new") rows.push(["New regime", "LTA taxed"]);
    if (r.carry === "none") notes.push("No carry-over: you got two journeys exempt in " + (B - N) + " to " + (B - 1) + ".");
    if (r.carry === "used") notes.push("Your first " + B + " journey is the one carried over from " + (B - N) + " to " + (B - 1) + ": it does not count toward the two (rule 278(4)).");
    notes.push("The block runs from 1 January " + B + " to " + end + ".");
    notes.push("Rule 278(2) counts journeys by the calendar year you travel (January to December), not the tax year.",
      "The carry-over reads rule 278(3) as one journey when fewer than two were exempt in the last block; check it with your employer.",
      "If you use no journey in " + span + ", one journey in " + (B + N) + " can carry over in the same way.");
    var table = { head: ["Year", "Journeys", "How each counts"], rows: r.rows.map(function (x) { return [String(x[0]), String(x[1]), x[2]]; }) };
    return {
      verdict: verdict, sub: sub, rows: rows, table: table, hint: hint, notes: notes,
      n: { left: r.left, counted: r.counted, over: r.over, total: r.total,
        carry: { none: 0, open: 1, used: 2, lapsed: 3 }[r.carry], carryDays: r.carryDays, newRegime: r.regime === "new" ? 1 : 0 },
      csv: [["Item", "Value"]].concat(rows).concat([["Year", "Journeys", "How each counts"]]).concat(table.rows),
      share: T.strip(verdict) + "."
    };
  }

  TB.ltaBlock = { compute: compute, view: view };
  TB.tool({
    calc: function (v) {
      var r = compute(v, TB.todayIST());
      return r.empty ? r : view(r);
    }
  });
})();

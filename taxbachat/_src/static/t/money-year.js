/* Tax year of this money (tools/money_year.py quotes the sections).
     salary, pension, bonus = the earlier of due and paid (s 15(1)(a), (b));  arrears, old rent, interest on compensation = paid (s 15(1)(c), 23(1), 278(1))
     rent = the month it is for (s 21(1));  dividend = declared, or made available (s 7(2));  sale = the transfer (s 67(1))
     interest, fees = paid, or earned, by the visitor's own method (s 276(1)); interest earned across 31 March is split by days
   Years from 2026-27 are under the 2025 Act, earlier ones under the 1961 Act. No tax is worked out here. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, SLUG = "tax-year-of-this-money";
  // head, label of the "due" date (null: not asked), its hint, the words for it in the answer
  var K = {
    sal: ["Salary", "Date it was due", "From your job terms, often the last day of the month. Leave blank if you don’t know", "it was due"],
    bonus: ["Salary", "Date it was due", "The pay date in your bonus letter. Leave blank if none was fixed", "it was due"],
    arr: ["Salary", null, "", ""],
    rent: ["House property", "Any day in the month the rent is for", "", "the rent is for that month"],
    oldrent: ["House property", null, "", ""],
    int: ["Other sources", "Last day the interest is for", "", "it was earned by then"],
    fee: ["Business or profession", "Date you earned it", "Usually the day the work was done or billed", "you earned it"],
    div: ["Other sources", "Date the company declared it", "Usually the yearly meeting of shareholders", "the company declared it"],
    intdiv: ["Other sources", "Date it was made available to you", "Usually the payment date the company announced", "the company made it available"],
    sale: ["Capital gains", "Date of the sale or handover", "For a house, the earlier of the sale and giving possession", "the sale took place"],
    cmp: ["Other sources", null, "", ""]
  };
  function fy(s) { var p = s.split("-"); return +p[1] >= 4 ? +p[0] : +p[0] - 1; }
  function lab(y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); }
  function link(s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; }
  function asks(v) {
    var k = v.kind || "sal", b = k === "int" || k === "fee", acc = b && v.basis === "acc";
    return { basis: b, done: k === "arr" || k === "oldrent", from: k === "int" && acc, due: !!K[k][1] && (!b || acc), paid: true };
  }

  function calc(v) {
    var n = { fy: 0, act: 0, state: "", split: "" }, k = v.kind || "sal", R = K[k], a = asks(v), rows = [], notes = [], html = "";
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var due = a.due ? v.due || "" : "", paid = v.paid || "", from = a.from ? v.from || "" : "", amt = Math.max(0, v.amt || 0);
    var all = [due, paid, from].filter(Boolean);
    if (!all.length) return no(a.due ? "Enter the dates to see the tax year." : "Enter the date the money came.");
    if (all.some(function (d) { return !Q.valid(d); })) return no("Enter the dates again: one of them does not exist.");
    if (all.some(function (d) { return fy(d) < 2000 || fy(d) > 2039; })) return no("Enter dates from 1 April 2000 on, with the full year.");
    if (from && due && Q.before(due, from)) return no("Enter a last day that is on or after the first day.");
    if (!due && a.due && k !== "sal" && k !== "bonus") return no("Enter this date: " + R[1].charAt(0).toLowerCase() + R[1].slice(1) + ".");
    if (!a.due && !paid) return no("Enter the date the money came.");

    var use, why, sal = k === "sal" || k === "bonus";
    if (sal) {
      use = !due ? paid : !paid || !Q.before(paid, due) ? due : paid;
      if (!due) { why = "you were paid on " + Q.words(paid); n.state = "nodue"; notes.push("You gave no due date. If the pay was due in an earlier tax year, it belongs to that year instead."); }
      else if (use === due) { why = "it was due on " + Q.words(due) + (paid && paid !== due ? ", before it was paid" : ""); n.state = "due"; }
      else { why = "you were paid on " + Q.words(paid) + ", before it was due"; n.state = "early"; if (fy(paid) !== fy(due)) notes.push("Once pay is taxed in the year it came early, it is not taxed again when it falls due."); }
      if (!paid) notes.push("Salary that is due is taxed even if it has not been paid yet.");
    } else if (a.due) { use = due; why = R[3] + (k === "rent" ? " (" + Q.words(due) + ")" : k === "int" ? " (" + Q.words(due) + ")" : " on " + Q.words(due)); n.state = "due"; }
    else { use = paid; why = "you got it on " + Q.words(paid); n.state = "paid"; }

    var y = fy(use), Y = lab(y), old = y < 2026;
    n.fy = y; n.act = old ? 1961 : 2025;
    if (due && k !== "int") rows.push([K[k][1], Q.words(due)]);
    if (k === "int" && due) rows.push(["Interest is for", (from ? Q.words(from) + " to " : "up to ") + Q.words(due)]);
    if (paid) rows.push(["Money came", Q.words(paid)]);
    if (amt) rows.push(["Amount", T.money(amt)]);

    if (a.done && v.done === "yes") {
      n.state = "done"; n.fy = 0; n.act = 0;
      return { verdict: "Already taxed: <em>do not count it again</em>", sub: k === "arr" ? "Arrears are taxed in the year they are paid only if they were not taxed in an earlier year." : "This rule is for rent you never counted. Rent you already paid tax on, as due, is not taxed twice.",
        rows: rows, notes: ["Keep the older return that shows it."], n: n, csv: [["Item", "Value"]].concat(rows), next: '<p><b>What to do</b></p><ul class="my-l"><li>Check the older return: the amount should be in it.</li></ul>' };
    }

    rows.push(["Tax year", Y + " (1 April " + y + " to 31 March " + (y + 1) + ")"], ["Law", "Income-tax Act, " + n.act],
      ["Return to put it in", old ? "Financial year " + Y + ", assessment year " + lab(y + 1) : "Tax year " + Y], ["Place in the return", R[0]]);

    var y0 = from ? fy(from) : y;
    if (y0 < y) {
      // Interest earned over more than one tax year: each year takes its own days.
      var tot = Q.day(due) - Q.day(from) + 1, i, out = [], left = amt;
      if (y - y0 > 15) return no("Enter a shorter period: up to 15 years.");
      for (i = y0; i <= y; i++) {
        var s = Math.max(Q.day(from), Q.day(i + "-04-01")), e = Math.min(Q.day(due), Q.day((i + 1) + "-03-31")), d = e - s + 1, part = i === y ? left : Math.round(amt * d / tot);
        left -= part;
        out.push([lab(i), d + (d === 1 ? " day" : " days"), amt ? T.money(part) : Math.round(d / tot * 100) + "%", i < 2026 ? "1961 Act" : "2025 Act"]);
        n.split += (n.split ? "," : "") + i + ":" + d + (amt ? ":" + part : "");
      }
      n.state = "split";
      rows = rows.filter(function (r) { return !/^(Tax year|Law|Return to)/.test(r[0]); });
      html = '<h3>Each year’s share</h3><table class="tt my-t"><thead><tr><th>Year</th><th>Days</th><th>Share</th><th>Law</th></tr></thead><tbody>' +
        out.map(function (r) { return "<tr><td>" + r.join("</td><td>") + "</td></tr>"; }).join("") + "</tbody></table>";
      notes.push("Shares are by number of days. If your bank’s certificate gives each year’s interest, use its figures.");
    }

    if (n.state !== "split" && old && paid && fy(paid) >= 2026) notes.push("The money came after the 2025 Act began on 1 April 2026. But it belongs to " + Y + ", so the 1961 Act still governs it.");
    if (n.state !== "split" && !old && due && paid && (fy(paid) < 2026 || fy(due) < 2026)) notes.push("One of your dates is before 1 April 2026. The income still belongs to " + Y + ", so the 2025 Act governs it.");
    if (old || n.state === "split" && y0 < 2026) notes.push("For years up to 2025-26 this page uses the 2025 Act’s timing rules. We could not open the older Act’s text to compare.");
    if (y > 2026) notes.push("Tax rates for " + Y + " may not be on this site yet.");
    if (k === "rent" && paid && fy(paid) < y) notes.push("This rent came in advance. The Act has no separate line for that. Counting it for the year the rent is for is the usual reading, not the Act’s own words.");
    if (k === "rent") notes.push("Rent you truly cannot recover can be left out, if the rules on unpaid rent are met.");
    if (k === "oldrent") notes.push("Old rent is taxed after a flat 30% cut. This is only for rent you did not count before.");
    if (a.basis) notes.push("Count this kind of income the same way every year. " + (a.due ? "If you count it when paid, the year is the one the money came in." : "If you count it as it is earned, the year can be different."));
    if (k === "int" && !a.due) notes.push("The bank may have reported it, and cut TDS, in an earlier year.");
    if (k === "sale") notes.push("Land taken by the government, insurance money and deals with a builder follow other dates. See below.");

    var cross = paid && fy(paid) !== y || n.state === "split", st = [];
    if (n.state === "split") st.push("Put each year’s share in that year’s return.");
    else st.push("Put it in the return for " + (old ? "financial year " + Y : "tax year " + Y) + ", under “" + R[0] + "”.");
    if (cross && k !== "sale") st.push("Was TDS cut? It may show in another year. " + link("tds-credit-year-mismatch-helper", "See which year takes the credit") + ".");
    if (cross && sal) st.push("Compare with your Form 16 or Form 130. If the employer put this pay in another year, ask payroll why.");
    if (k === "arr") st.push(link("salary-arrears-relief-calculator", "See if relief cuts the tax on arrears") + ".");
    if (k === "oldrent") st.push(link("rent-arrears-calculator", "Work out the tax on old rent") + ".");
    if (k === "sale") st.push(link("property-capital-gains-calculator", "Property gain") + " or " + link("share-capital-gains-calculator", "share gain") + ": work out the tax.");
    if (y === 2025 || y0 === 2025 && n.state === "split") st.push("Already filed for 2025-26 without it? " + link("revised-return-checker", "Check if you can still fix the return") + ".");
    st.push("Keep the paper that shows the date: payslip, rent agreement, bank entry or deed.");

    var verdict = n.state === "split" ? "It is <em>shared between " + lab(y0) + " and " + Y + "</em>" : "It belongs to <em>" + Y + "</em>";
    var sub = n.state === "split" ? "You count interest as it is earned, so each year takes its own days." : "Because " + why + ".";
    return { verdict: verdict, sub: sub, rows: rows, notes: notes, html: html, n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows, out || []),
      next: '<p><b>What to do</b></p><ul class="my-l"><li>' + st.join("</li><li>") + "</li></ul>" };
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc, render: function (r, v) {
    var a = asks(v), R = K[v.kind || "sal"], e = document.querySelector('#my-due label');
    ["basis", "done", "from", "due"].forEach(function (x) { var b = document.getElementById("my-" + x); if (b) b.hidden = !a[x]; });
    if (e && R[1]) {
      e.textContent = R[1];
      if (R[2]) { var s = document.createElement("small"); s.textContent = R[2]; e.appendChild(s); }
    }
  } });
})();

/* Defective return checker. Rule 166(1) of the Income-tax Rules, 2026 lists four conditions that make a return
   defective under section 263(7) of the Income-tax Act, 2025: (a) a part that applies left blank, (b) the audit report
   (section 63) not filed before the return, (c) an updated return (263(6)) without the section 267 tax payment details,
   (d) MAT or AMT credit brought forward not matching the latest return as allowed. Section 263(7)(a): fifteen days from
   the date of the defect notice, more on application; (b) not fixed in time: invalid, as if not filed; (c) fixed late but
   before the assessment: may be condoned. Days are counted from the day after the notice date (tools/defective_return.py). */
(function () {
  var DAY = 864e5, DAYS = 15;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var pd = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t : null;
  };
  var words = function (t) { var d = new Date(t); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  var iso = function (t) { return new Date(t).toISOString().slice(0, 10); };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };

  var COND = {
    a: { label: "Parts left blank (rule 166(1)(a))", head: "Parts of the return left blank",
      fix: "Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.",
      check: "Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in." },
    b: { label: "Audit report after the return (rule 166(1)(b))", head: "Audit report not filed before the return",
      fix: "Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report." },
    c: { label: "Updated return without tax paid details (rule 166(1)(c))", head: "Tax paid details missing in the updated return",
      fix: "Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1))." },
    d: { label: "MAT or AMT credit not matching (rule 166(1)(d))", head: "MAT or AMT credit does not match",
      fix: "Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.",
      check: "Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it." }
  };

  TB.tool({
    calc: function (v) {
      var upd = v.rt === "upd", audit = v.au === "yes", mat = v.mc === "yes";
      var nd = v.nd ? pd(v.nd) : null, now = v.when ? pd(v.when) : Date.parse(TB.todayIST() + "T00:00:00Z");
      if ((v.nd && nd === null) || now === null) return { empty: true, emptySub: "Check the dates." };

      var st = {
        a: v.bl === "yes" ? "y" : v.bl === "ns" ? "u" : "n",
        b: !audit ? "x" : v.ar === "no" ? "y" : "n",
        c: !upd ? "x" : v.tp === "no" ? "y" : "n",
        d: !mat ? "x" : v.mm === "no" ? "y" : v.mm === "ns" ? "u" : "n"
      };
      var WORD = { y: "Applies", n: "Does not apply", u: "Not sure", x: "Not relevant" };
      var hit = [], unsure = [], rows = [], html = "", notes = [];
      ["a", "b", "c", "d"].forEach(function (k) {
        rows.push([COND[k].label, WORD[st[k]]]);
        if (st[k] === "y") hit.push(k);
        if (st[k] === "u") unsure.push(k);
      });
      hit.concat(unsure).forEach(function (k) {
        html += "<div class=\"dr-c\"><h3>" + COND[k].head + "</h3><p>" + (st[k] === "y" ? COND[k].fix : COND[k].check) + "</p></div>";
      });

      var last = nd === null ? null : nd + DAYS * DAY, gap = last === null ? 0 : Math.round((last - now) / DAY);
      if (nd !== null) {
        rows.push(["Date of the defect notice", words(nd)]);
        rows.push(["Last date to fix (15 days, section 263(7)(a))", words(last)]);
        rows.push(gap >= 0 ? ["Days left", days(gap)] : ["Days late", days(-gap)]);
      }
      if (hit.length) rows.push(["If not fixed in time", "Invalid return"]);

      var verdict, sub;
      if (hit.length) {
        verdict = hit.length === 1 ? "Your return looks <em>defective</em>" : "Your return looks <em>defective</em> on " + hit.length + " counts";
        if (nd === null) sub = "Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).";
        else if (gap >= 0) sub = "Fix it by " + words(last) + ": answer the notice on the e-filing portal with a corrected return.";
        else sub = "The fifteen days ended on " + words(last) + ". Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid (section 263(7)(c)).";
      } else if (unsure.length) {
        verdict = "Check the parts you are <em>not sure</em> of";
        sub = "Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.";
      } else {
        verdict = "None of the four conditions <em>applies</em>";
        sub = "If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.";
      }

      if (hit.length) {
        notes.push("If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).");
        notes.push("Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).");
      }
      if (nd !== null) notes.push("The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.");
      // round-83: section 536(2)(c)
      notes.push("<span" + (/^(en|hi)/i.test(document.documentElement.lang || "en") ? "" : " lang=\"en-IN\"") + "><b>Is the return for 2025-26 or an earlier year?</b> Then the notice is under section 139(9) of the 1961 Act (section 536(2)(c) of the 2025 Act), not rule 166. That Act has its own list of defects, which this page has not checked: fix the defect your notice names. The portal gives 15 days there too.</span>");
      notes.push("The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.");

      var ck = "<h3>How to answer the notice</h3><ol class=\"dr-ck\">"
        + "<li>On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.</li>"
        + "<li>Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.</li>"
        + "<li>Keep the Transaction ID, and e-verify the corrected return.</li>"
        + "</ol>";

      return {
        verdict: verdict, sub: sub, rows: rows, html: html + ck, notes: notes,
        n: { conds: hit.length, unsure: unsure.length, a: st.a === "y" ? 1 : 0, b: st.b === "y" ? 1 : 0, c: st.c === "y" ? 1 : 0,
             d: st.d === "y" ? 1 : 0, daysLeft: nd === null ? 0 : gap, last: last === null ? 0 : +iso(last).replace(/-/g, "") },
        csv: [["Item", "Value"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();

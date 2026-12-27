/* Compliance penalty finder: the fee or penalty for a missed filing, and its cap. Income-tax Act, 2025, as the Finance
   Act, 2026 changed it: 427(1) and (3), 428(a) to (d), 430 (rule 158(10)), 441, 448, 450, 451, 453, 454, 461,
   465(1)(d), 439. The amounts come from the page data (tools/compliance_penalty.py). Where another calculator works out
   the full sum (late return, TDS statement, under-reporting penalty), the result links to it instead. */
(function () {
  var T = TB.T, M = T.money;
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var go = function (slug, label) {
    return '<p class="nx"><b>Work out the full sum:</b> <a href="' + TB.base + slug + '/">' + label + "</a></p>";
  };
  // what was missed: section, 1961 Act section, fee or penalty, the calculator that works it out
  var I = {
    itr: { sec: "428(a)", old: "234F", fee: 1, to: ["late-filing-fee-calculator", "Late filing fee and interest calculator"] },
    rev: { sec: "428(b)", old: "", fee: 1, to: ["revised-return-checker", "Revised return checker"] },
    tds: { sec: "427(1)", old: "234E", fee: 1, to: ["tds-late-interest-fee-calculator", "TDS late interest and fee calculator"] },
    tdsnd: { sec: "448", old: "271C", fee: 0, to: ["tds-late-interest-fee-calculator", "TDS late interest and fee calculator"] },
    audit: { sec: "428(c)", old: "271B", fee: 1, to: ["tax-audit-checker", "Tax audit checker"] },
    tp: { sec: "428(d)", old: "271BA", fee: 1 },
    sft: { sec: "427(3)", old: "271FA", fee: 1 },
    sftn: { sec: "454", old: "271FA", fee: 0 },
    aadhaar: { sec: "430", old: "234H", fee: 1 },
    books: { sec: "441", old: "271A", fee: 0, to: ["books-of-account-checker", "Books of account checker"] },
    notice: { sec: "465(1)(d)", old: "272A(1)(d)", fee: 0 },
    cash: { sec: "450, 451, 453", old: "271D, 271DA, 271E", fee: 0, to: ["cash-rules-checker", "Cash rules checker"] },
    under: { sec: "439", old: "270A", fee: 0, to: ["penalty-and-waiver-calculator", "Penalty and waiver calculator"] }
  };

  TB.tool({
    calc: function (v) {
      var A = (T.data() || {}).amt || {}, w = v.w, it = I[w];
      if (!it) return { empty: true, emptySub: "Pick what you missed." };
      if (v.days < 0 || v.amt < 0) return { empty: true, emptySub: "Days and amounts can’t be below zero." };
      var given = v._given || {}, d = Math.ceil(v.days || 0), amt = v.amt || 0;
      var rule = "", cap = "", fig = null, linkOnly = false, notes = [], hint = "", sub;
      var needDays = function () { return given.days ? null : { empty: true, emptySub: "Enter the number of days late." }; };
      var band = function (B) {
        if (d >= 28 && d <= 31) hint = "Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.";
        return d <= 0 ? 0 : d <= A.month ? B[0] : B[1];
      };

      if (w === "itr") {
        rule = M(A.ret[0]) + " if total income is up to " + M(A.retInc) + ", else " + M(A.ret[1]);
        cap = "Fixed amount"; linkOnly = true;
        notes.push("No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).");
      } else if (w === "rev") {
        if (!given.amt) return { empty: true, emptySub: "Enter your total income for the year." };
        rule = M(A.ret[0]) + " if total income is up to " + M(A.retInc) + ", else " + M(A.ret[1]);
        cap = "Fixed amount"; fig = amt > A.retInc ? A.ret[1] : A.ret[0];
        notes.push("Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.");
      } else if (w === "tds") {
        rule = M(A.day) + " a day while the statement is late";
        cap = "The TDS or TCS in the statement"; linkOnly = true;
        notes.push("Filed more than a month late, or not at all, a penalty of " + M(A.late461[0]) + " to " + M(A.late461[1]) + " can also apply (section 461).");
      } else if (w === "tdsnd") {
        if (!given.amt) return { empty: true, emptySub: "Enter the tax not deducted or not paid." };
        rule = "Equal to the tax not deducted or not paid"; cap = "The tax not deducted or not paid"; fig = amt;
        notes.push("Interest also runs on TDS not deducted or paid late (section 398(3)).");
      } else if (w === "audit" || w === "tp") {
        var x = needDays(); if (x) return x;
        var B = w === "audit" ? A.audit : A.tp;
        rule = M(B[0]) + " up to one month late, " + M(B[1]) + " after that";
        cap = M(B[1]); fig = band(B);
        notes.push("The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.");
      } else if (w === "sft") {
        var y = needDays(); if (y) return y;
        rule = M(A.day) + " a day while the statement is late";
        cap = M(A.sftCap); fig = Math.min(A.sftCap, A.day * Math.max(0, d));
        notes.push("If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.");
      } else if (w === "sftn") {
        var z = needDays(); if (z) return z;
        rule = M(A.noticeDay) + " a day after the time in the notice";
        cap = M(A.noticeCap); fig = Math.min(A.noticeCap, A.noticeDay * Math.max(0, d));
      } else if (w === "aadhaar") {
        rule = "A fixed " + M(A.aadhaar); cap = "Fixed amount"; fig = A.aadhaar;
        notes.push("Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).");
      } else if (w === "books") {
        rule = "A fixed " + M(A.books); cap = "Fixed amount"; fig = A.books;
      } else if (w === "notice") {
        rule = M(A.notice) + " for each default"; cap = "Fixed amount for each default"; fig = A.notice;
        notes.push("Answer the notice even if you are late, and keep proof of your reply.");
      } else if (w === "cash") {
        if (!given.amt) return { empty: true, emptySub: "Enter the cash amount." };
        rule = "Equal to the amount taken, received or repaid in cash"; cap = "The amount in cash"; fig = amt;
        notes.push("Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.");
      } else {
        rule = "50% of the tax on the under-reported income, 200% if it was misreported";
        cap = "Set by the tax on the under-reported income"; linkOnly = true;
        notes.push("A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).");
      }

      // round-83: section 536(2)(d), years beginning before 1 April 2026 stay under the 1961 Act's penalties
      if (w === "audit") notes.unshift("<span lang=\"en-IN\"><b>Audit for 2025-26 or an earlier year?</b> This fee is not for you. The 1961 Act’s penalty (section 271B) still applies (section 536(2)(d)): 0.5% of turnover, at most ₹1,50,000.</span>");
      else if (/^(tp|sft|sftn|tdsnd|books|notice|cash)$/.test(w)) notes.unshift("<span lang=\"en-IN\"><b>For 2025-26 or an earlier year,</b> the 1961 Act’s penalty applies instead (section 536(2)(d)): section " + it.old + ". Its amount can differ, and this page has not checked it.</span>");

      var label = it.fee ? "Fee" : "Penalty that can be imposed";
      if (linkOnly) sub = "The calculator linked below works out the full sum, with interest where it applies.";
      else if (it.fee) sub = "A fee is due by law once you are late, and is paid before you file.";
      else sub = "A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).";
      if (w === "under") sub = "A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.";

      var rows = [["Section (Income-tax Act, 2025)", it.sec]];
      if (it.old) rows.push(["Old section (1961 Act)", it.old]);
      rows.push(["Fee or penalty", it.fee ? "Fee" : "Penalty"]);
      rows.push(["Rule", rule]);
      rows.push(["Most it can be", cap]);
      if (given.days && /^(audit|tp|sft|sftn)$/.test(w)) rows.push(["Days late", days(Math.max(0, d))]);
      if (given.amt && /^(rev|tdsnd|cash)$/.test(w)) rows.push([w === "rev" ? "Total income" : "Amount", amt]);
      if (fig !== null) rows.push([label, fig]);

      var r = {
        verdict: linkOnly ? "Worked out on another calculator" : label + ": <em>" + M(fig) + "</em>",
        sub: sub, rows: rows, notes: notes,
        n: { amount: fig === null ? -1 : fig, fee: it.fee, link: linkOnly ? 1 : 0, days: Math.max(0, d) },
        csv: [["Item", "Value"]].concat(rows.map(function (x) { return [x[0], typeof x[1] === "number" ? x[1] : String(x[1])]; }))
      };
      if (hint) r.hint = hint;
      if (it.to) r.next = go(it.to[0], it.to[1]);
      return r;
    }
  });
})();

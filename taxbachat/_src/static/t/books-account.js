/* Books of account checker: does section 62 of the Income-tax Act, 2025 (the old 44AA) ask you to keep books in
   2026-27, which ones rule 46 of the Income-tax Rules, 2026 lists, and for how long (rule 46(9)).
   The limits come from the page's data (tools/books_account.py), read from the Act's text:
     62(1)(a), (4)  a specified profession keeps books always;
     62(2)(a)       anyone else: income over ₹1,20,000 or turnover over ₹10 lakh in any of the three years before;
     62(2)(d)       ₹2,50,000 and ₹25 lakh for an individual or HUF;
     62(2)(b)       set up this year: what is likely this year;
     62(2)(c)       claims less than the presumptive profit (section 58(2)).
   Rule 46(2)-(4): the listed books for some professions once gross receipts pass ₹1,50,000 in any of those years.
   Levels: 2 books needed, 1 read both ways (on the presumptive scheme, or a profession the Act may not list), 0 not. */
(function () {
  var T = TB.T, B = TB.biz, D = T.data() || {};
  var LIM = D.lim || {}, SMALL = D.small || 0, TILL = D.keepTill || "", YRS = D.keepYears || 0;
  var KINDS = ["biz", "prof", "spec", "med", "itcs", "film"];
  var NAMES = { biz: "a business", prof: "a profession not on the section 62(4) list", spec: "a profession on the section 62(4) list",
    med: "the medical profession, which is on the section 62(4) list", itcs: "a profession on the section 62(4) list",
    film: "a profession rule 46(2) lists but section 62(4) doesn’t name" };
  var Y = ["2025-26", "2024-25", "2023-24"];

  TB.tool({
    render: function (r, v, ctx) { B.show(ctx.form, KINDS.indexOf(v.kind) >= 0 ? v.kind : "biz"); },
    calc: function (v) {
      var K = KINDS.indexOf(v.kind) >= 0 ? v.kind : "biz";
      var who = v.who === "oth" ? "oth" : "ind", lim = LIM[who] || [0, 0], iLim = lim[0], tLim = lim[1];
      var isNew = !!v.newb;
      var pres = (K === "biz" || K === "spec" || K === "med" || K === "itcs") ? (v.pres === "at" || v.pres === "less" ? v.pres : "no") : "no";
      var listed = K === "spec" || K === "med" || K === "itcs";        // section 62(4)
      var r46 = K === "spec" || K === "med" || K === "film";           // rule 46(2)

      // The years the test looks at: the three before 2026-27, or this year if the work started in it.
      var yrs = isNew ? [{ y: "2026-27 (expected)", inc: Math.max(0, v.inc0 || 0), turn: Math.max(0, v.turn0 || 0) }] :
        [1, 2, 3].map(function (i) { return { y: Y[i - 1], inc: Math.max(0, v["inc" + i] || 0), turn: Math.max(0, v["turn" + i] || 0) }; });
      var any = yrs.some(function (x) { return x.inc || x.turn; });
      if (!any && !listed && pres !== "less") return { empty: true, emptySub: isNew ?
        "Enter the income and turnover you expect for 2026-27." : "Enter your income and turnover or gross receipts for 2025-26, 2024-25 and 2023-24." };

      var hitI = yrs.filter(function (x) { return x.inc > iLim; }), hitT = yrs.filter(function (x) { return x.turn > tLim; });
      var over = hitI.length || hitT.length ? 1 : 0;                     // section 62(2)(a) or (b)
      var bigR = yrs.some(function (x) { return x.turn > SMALL; }) ? 1 : 0; // rule 46(3)
      var lower = pres === "less";

      var level, reason;
      var first = hitI.length ? "income of " + T.money(hitI[0].inc) + " in " + hitI[0].y + " is over " + T.money(iLim) :
        hitT.length ? "turnover or gross receipts of " + T.lakh(hitT[0].turn) + " in " + hitT[0].y + " are over " + T.lakh(tLim) : "";
      var limTxt = T.money(iLim) + " of income or " + T.lakh(tLim) + " of turnover" + (who === "ind" ? " (the figures for an individual or HUF, section 62(2)(d))" : " (section 62(2)(a))");
      if (listed) {
        level = pres === "at" ? 1 : 2;
        reason = "You carry on " + NAMES[K] + ", and section 62(1)(a) asks every such person to keep books, whatever they earn.";
      } else if (lower) {
        level = 2;
        reason = "You declare less than the presumptive profit, so section 62(2)(c) asks for books whatever your turnover.";
      } else if (over) {
        level = pres === "at" ? 1 : 2;
        reason = "Your " + first + ", above the limit of " + limTxt + ".";
      } else if (K === "film" && bigR) {
        level = 2;
        reason = "Rule 46(2) lists your work, and your gross receipts were over " + T.money(SMALL) + " in at least one year.";
      } else {
        level = 0;
        reason = "Your income and turnover stayed within " + limTxt + (isNew ? " for this year." : " in each of the three years.");
      }
      if (lower && listed) reason += " Declaring less than the presumptive profit also needs books under section 62(2)(c).";
      if (pres === "at" && level === 1) reason += " You are on the presumptive scheme, which the Act doesn’t clearly excuse from section 62.";

      var verdict = level === 2 ? "<em>Yes</em>, keep books of account" : level === 1 ? "<em>Probably yes</em>: keep at least basic records" : "<em>No</em> books of account needed";

      // Which books.
      var list = r46 && bigR ? 1 : 0;
      var what, whatLong;
      if (!level) { what = "None required"; whatLong = "Keep bills and bank statements to back up your return."; }
      else if (list) { what = "Rule 46(4) list"; whatLong = "Keep the books rule 46(4) lists" + (K === "med" ? ", plus a daily case register in Form 25 and a drugs inventory (rule 46(6))." : "."); }
      else if (r46) { what = "Any that show your income"; whatLong = "Keep books that let your income be worked out; rule 46(4)’s list starts once receipts pass " + T.money(SMALL) + " in a year (rule 46(3))."; }
      else { what = "Any that show your income"; whatLong = "Keep books that let your income be worked out (rule 46(1)); the Rules list none for " + (K === "itcs" ? "this work" : K === "prof" ? "your work" : "a business") + ", so a cash book, bank records, a ledger and your bills are the usual set."; }

      var rows = [["Books of account", level === 2 ? "Needed" : level ? "Probably needed" : "Not needed"], ["Which books", what],
        level ? ["Keep 2026-27’s until", TILL] : null,
        level ? ["Penalty if you don’t", "₹25,000"] : null];

      var hints = [];
      if (pres === "at" && level === 1) hints.push("<b>Presumptive scheme.</b> Your profit is deemed under section 58, which sets aside sections 26 to 54 but not section 62. Many on the scheme keep only basic records (bank statements, bills, and the cash, stock and debtor figures the return asks for); keeping full books is the safer reading. Ask a CA if unsure.");
      if (K === "film") hints.push("<b>Film artists and authorised representatives.</b> Rule 46(2) lists you, but section 62(4) names you only if the Board notifies it; we haven’t found such a notification under the 2025 Act.");
      if (K === "itcs") hints.push("<b>Information technology.</b> Section 62(4) doesn’t define it; many read it to cover software and IT consulting.");
      if (list) hints.push("<b>Rule 46(4)’s list:</b> a cash book; a journal if you use the mercantile system; a ledger; copies of bills you issue for ₹250 or more; original bills for spending of ₹250 or more; signed vouchers for smaller spending the cash book doesn’t detail.");

      var notes = [whatLong];
      if (level) notes.push("That is " + YRS + " tax years from the end of 2026-27 (rule 46(9)). Not keeping the books, or not keeping them that long, can cost ₹25,000 (section 441).");
      if (level) notes.push("Electronic books must stay reachable in India, backed up daily on servers in India (rule 46(8)). Keep them longer if a year is reopened (rule 46(10)).");
      if (!level && !isNew) notes.push("Check again each year: one year over the limit brings books for the next three.");
      if (lower || (over && K === "biz")) notes.push("See also whether you need a tax audit (section 63).");

      var table = { head: ["Year", "Income", "Turnover", "Over?"],
        rows: yrs.map(function (x) {
          return [x.y, x.inc, x.turn, x.inc > iLim || x.turn > tLim ? "Yes" : "No"];
        }), foot: ["Limit", T.money(iLim), T.lakh(tLim), ""] };

      var work = [["Who you are", who === "ind" ? "Individual or HUF: section 62(2)(d)" : "Firm, LLP, company or other: section 62(2)(a)", ""],
        ["Your work", NAMES[K] + (listed ? ": books always (section 62(1)(a))" : ""), ""],
        ["Income limit", "Over this in any year brings books", iLim], ["Turnover limit", "Over this in any year brings books", tLim],
        ["Years over a limit", (hitI.length || hitT.length) ? yrs.filter(function (x) { return x.inc > iLim || x.turn > tLim; }).map(function (x) { return x.y; }).join(", ") : "None", ""]];
      if (pres !== "no") work.push(["Presumptive scheme", lower ? "Declaring less: books under section 62(2)(c)" : "Declaring at least its profit", ""]);
      if (r46) work.push(["Rule 46(4) list", bigR ? "Receipts over " + T.money(SMALL) + " in a year: applies" : "Receipts within " + T.money(SMALL) + ": doesn’t apply (rule 46(3))", SMALL]);
      work.push(["Result", T.strip(verdict), ""]);

      return {
        verdict: verdict,
        sub: reason,
        rows: rows,
        table: table,
        hint: hints.join(" "),
        notes: notes,
        work: work,
        n: { level: level, over: over, list: list, lower: lower ? 1 : 0, listed: listed ? 1 : 0, ilim: iLim, tlim: tLim, keep: YRS },
        share: (level === 2 ? "I need to keep books of account for 2026-27." : level === 1 ? "I should probably keep books of account for 2026-27." : "I don’t need books of account for 2026-27.") + " " + T.strip(reason),
        csv: [table.head].concat(table.rows)
      };
    }
  });
})();

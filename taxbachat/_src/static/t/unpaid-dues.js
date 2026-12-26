/* Unpaid dues deduction checker: section 37 of the Income-tax Act, 2025 (old 43B) and section 29(1)(e) (old
   36(1)(va)) as substituted by the Finance Act, 2026. For each cost: deductible in 2026-27 (paid in the year, or by
   the return's due date under 37(3)), moved to the year paid, waiting (unpaid, its date still ahead), or lost (an
   employees' PF or ESI share credited after the return's due date). Micro and small supplier bills (37(2)(g)) get no
   grace past 31 March; interest turned into a loan (37(4)) is not paid. Due dates and the year come from
   tools/unpaid_dues.py through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), TY = D.types;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];
  function day(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "").trim());
    if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t / 864e5 : null;
  }
  function words(n) { var d = new Date(n * 864e5); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); }
  function yearOf(n) { var d = new Date(n * 864e5); return d.getUTCMonth() >= 3 ? d.getUTCFullYear() : d.getUTCFullYear() - 1; }
  function ty(y) { return y + "-" + String(y + 1).slice(2); }
  var Y0 = day(D.year.from), Y1 = day(D.year.to);

  // Tax on `net` more rupees of income at the business's rate (negative: tax saved).
  function taxOn(v, net) {
    if (v.ent === "rate") {
      var r = Math.max(0, Math.min(100, +v.rate || 0)) / 100;
      return r ? { tax: Math.round(net * r), how: "At the " + T.pct(r, 2) + " you entered" } : { tax: null, how: "Enter your tax rate to see the tax effect." };
    }
    if (!(v._given && v._given.inc)) return { tax: null, how: "Enter your taxable income to see the tax effect at your slab rates." };
    var inc = Math.max(0, +v.inc || 0), rg = v.regime === "old" ? "old" : "new";
    var a = TB.tax.compute({ regime: rg, other: inc, std: 0 }), b = TB.tax.compute({ regime: rg, other: Math.max(0, inc + net), std: 0 });
    return { tax: b.total - a.total, how: "Tax on " + T.money(Math.max(0, inc + net)) + " less tax on " + T.money(inc) + ", " + rg + " regime" };
  }

  TB.tool({
    render: function (r, v, ctx) {
      if (!ctx.form) return;
      var kind = v.ent === "rate" ? "rate" : "ind";
      ctx.form.querySelectorAll(".ud-k").forEach(function (el) { el.hidden = el.getAttribute("data-k") !== kind; });
    },
    calc: function (v) {
      var items = T.list(v, "dues").filter(function (x) { return (+x.amt || 0) > 0 || x.paid || x.inc; });
      if (!items.length) return { empty: true, emptySub: "Add a cost: what it is, the amount and the date paid." };
      var dueKey = D.due[v.due] ? v.due : "aug", DUE = day(D.due[dueKey]);
      var today = day(TB.todayIST ? TB.todayIST() : null);
      var rows = [], work = [], pay = [], probs = [];
      var ok = 0, grace = 0, moved = 0, lost = 0, wait = 0, prior = 0, later = 0, n = 0;

      items.forEach(function (x, k) {
        var typ = TY[x.typ] ? x.typ : "tax", t = TY[typ], amt = Math.max(0, Math.round(+x.amt || 0));
        var label = "Item " + (k + 1) + ": " + t.name;
        if (!amt) { probs.push("Enter the amount of item " + (k + 1) + "."); return; }
        var I = x.inc ? day(x.inc) : Y1, P = x.paid ? day(x.paid) : null;
        if (I == null || (x.paid && P == null)) { probs.push("Check the dates of item " + (k + 1) + "."); return; }
        if (P != null && P < I && typ !== "eshare") { probs.push("Item " + (k + 1) + " was paid before it was incurred: it counts in its own year as an ordinary expense."); }
        var st, col, cls = "";
        n++;
        if (I > Y1) { st = "A cost of " + ty(yearOf(I)) + ": not for 2026-27"; col = "Not this year"; later += amt; }
        else if (I < Y0) {
          // A cost of an earlier year: section 37(1) allows it in the year paid unless already allowed then (37(5)).
          if (typ === "eshare") { st = "An employees’ share of " + ty(yearOf(I)) + ": the 1961 Act’s rule (the fund’s due date) applies to that year, not this page"; col = "Not this year"; later += amt; }
          else if (P != null && P >= Y0 && P <= Y1) {
            st = "From " + ty(yearOf(I)) + ", paid on " + words(P) + ": counts in 2026-27 unless it was already deducted for " + ty(yearOf(I)) + " (section 37(5))" + (typ === "msme" ? "; the MSME payment tracker checks whether it was overdue then" : "");
            col = "Counts now, if not claimed before"; prior += amt; cls = "";
          } else if (P == null) { st = "From " + ty(yearOf(I)) + ", unpaid: pay by 31 March 2027 to count it in 2026-27"; col = "If paid by 31 March 2027"; later += amt; if (today == null || today <= Y1) pay.push({ by: Y1, amt: amt, what: label, why: "A cost of an earlier year counts in the year it is paid, unless it was already deducted then." }); }
          else { st = "From " + ty(yearOf(I)) + ", paid on " + words(P) + ": counts in " + ty(yearOf(P)) + ", not 2026-27"; col = "Not this year"; later += amt; }
        }
        else if (typ === "eshare") {
          if (P != null && P <= DUE) { st = "Credited on " + words(P) + ", by the return’s due date: deductible (section 29(1)(e))"; col = "Deductible"; ok += amt; if (P > Y1) grace += amt; }
          else if (P != null) { st = "Credited on " + words(P) + ", after the return’s due date of " + words(DUE) + ": not deductible in any year, as we read section 29(1)(e) with 37(6)"; col = "Lost"; lost += amt; cls = "hi"; }
          else if (today != null && today > DUE) { st = "Not credited by the return’s due date of " + words(DUE) + ": not deductible in any year"; col = "Lost"; lost += amt; cls = "hi"; }
          else {
            st = "Not yet credited: credit it to the employees’ fund accounts by " + words(DUE) + " to keep the deduction"; col = "If credited by " + words(DUE); wait += amt; cls = "hi";
            pay.push({ by: DUE, amt: amt, what: label, why: "Credited after the return’s due date, it is not deductible in any year. The PF or ESI law has its own earlier monthly due date and charges for delay." });
          }
        }
        else if (typ === "msme") {
          var M = x.msd ? day(x.msd) : null;
          if (P != null && P <= Y1) { st = "Paid on " + words(P) + ", by 31 March 2027: deductible"; col = "Deductible"; ok += amt; }
          else if (M == null) { probs.push("Enter the last day to pay under the MSMED Act for item " + (k + 1) + ", or use the MSME payment tracker."); n--; return; }
          else if (M >= Y1) { st = "Not overdue on 31 March 2027 (last day " + words(M) + "): deductible this year, as the MSME payment tracker reads the rule"; col = "Deductible"; ok += amt; }
          else if (P != null) { st = "Overdue on 31 March 2027 and paid on " + words(P) + ": counts in " + ty(yearOf(P)) + " (section 37(2)(g)); the return’s due date gives no grace"; col = "Moves to " + ty(yearOf(P)); moved += amt; cls = "hi"; }
          else if (today == null || today <= Y1) {
            st = "Overdue since " + words(M) + ": pay by 31 March 2027 to keep it in 2026-27"; col = "If paid by 31 March 2027"; wait += amt; cls = "hi";
            pay.push({ by: Y1, amt: amt, what: label, why: "Overdue under the MSMED Act; interest runs. Paid after 31 March 2027, it counts only in the year paid." });
          }
          else { st = "Overdue and unpaid on 31 March 2027: counts in the year you pay (section 37(2)(g))"; col = "Year you pay"; moved += amt; cls = "hi"; }
        }
        else {
          var conv = typ === "intconv", sec = "section " + t.sec;
          if (P != null && P <= Y1) { st = "Paid on " + words(P) + ", in the year: deductible"; col = "Deductible"; ok += amt; }
          else if (P != null && P <= DUE) { st = "Paid on " + words(P) + ", after 31 March but by the return’s due date of " + words(DUE) + ": deductible in 2026-27 (section 37(3))"; col = "Deductible"; ok += amt; grace += amt; }
          else if (P != null) { st = "Paid on " + words(P) + ", after the return’s due date of " + words(DUE) + ": counts in " + ty(yearOf(P)) + " (" + sec + ")"; col = "Moves to " + ty(yearOf(P)); moved += amt; cls = "hi"; }
          else if (today != null && today > DUE) { st = (conv ? "Turned into a loan, so not paid (section 37(4)), and " : "Unpaid and ") + "past the return’s due date of " + words(DUE) + ": counts in the year you pay"; col = "Year you pay"; moved += amt; cls = "hi"; }
          else {
            st = (conv ? "Turned into a loan or debenture, which is not payment (section 37(4)). " : "Unpaid. ") + "Pay by " + words(DUE) + " to keep it in 2026-27; later, it counts in the year you pay"; col = "If paid by " + words(DUE); wait += amt; cls = "hi";
            pay.push({ by: DUE, amt: amt, what: label, why: conv ? "Interest turned into a new loan isn’t paid. Paying the interest itself by the return’s due date keeps the deduction (section 37(3))." : "Paid after the return’s due date, it moves to the year you pay (section 37(3))." });
          }
        }
        rows.push({ cls: cls, cells: [t.name, amt, P != null ? words(P) : "Unpaid", col] });
        work.push([label + ", " + T.money(amt), st, ""]);
      });

      if (!rows.length) return { empty: true, emptySub: probs[0] || "Add a cost: what it is, the amount and the date paid." };

      var off = moved + lost + wait, net = off - prior, ex = taxOn(v, moved + lost - prior), exAll = taxOn(v, net);
      var verdict;
      if (!off) verdict = "<em>" + T.money(ok + prior) + "</em> counts for 2026-27: nothing is lost";
      else if (wait && !moved && !lost) verdict = "Pay <em>" + T.money(wait) + "</em> in time to keep it in 2026-27";
      else verdict = "<em>" + T.money(moved + lost) + "</em> doesn’t count for 2026-27";
      var sub = [];
      if (grace) sub.push(T.money(grace) + " was paid after 31 March but by the return’s due date, so it still counts.");
      if (moved) sub.push(T.money(moved) + " moves to the year it is paid.");
      if (lost) sub.push(T.money(lost) + " of employees’ PF or ESI share is lost for good.");
      if (wait) sub.push(T.money(wait) + " still unpaid counts for 2026-27 only if paid in time" + (pay.length ? ": the first date is " + words(pay.reduce(function (a, b) { return b.by < a ? b.by : a; }, pay[0].by)) : "") + ".");
      if (ex.tax != null && (moved + lost - prior)) sub.push((moved + lost - prior > 0 ? "That adds " + T.money(ex.tax) + " to your tax" : "Your tax falls by " + T.money(-ex.tax)) + " for 2026-27.");

      pay.sort(function (a, b) { return a.by - b.by || b.amt - a.amt; });
      var html = pay.length ? "<h3>Pay these next</h3><ol class=\"ud-pay\">" + pay.map(function (p) {
        return "<li><b>" + T.money(p.amt) + " by " + words(p.by) + "</b> " + TB.esc(p.what) + "<span>" + p.why + "</span></li>";
      }).join("") + "</ol>" : "";

      work.push(["Doesn’t count for 2026-27", "Paid after the due date, or lost", moved + lost]);
      if (prior) work.push(["Less earlier years’ costs paid this year", "Section 37(1), unless already deducted", -prior]);
      work.push(["Change to 2026-27 income", "", moved + lost - prior]);
      work.push(["Tax effect", ex.how, ex.tax == null ? "" : ex.tax]);
      if (wait) work.push(["Tax effect if the unpaid items are not paid in time", exAll.how, exAll.tax == null ? "" : exAll.tax]);

      var notes = ["Section 37 of the Income-tax Act, 2025 (old 43B); employees’ contributions: section 29(1)(e) as substituted by the Finance Act, 2026. The due date is the return’s due date, not the day you file: a late return gives no more time."];
      if (probs.length) notes.push(probs.join(" "));
      notes.push(ex.tax == null ? ex.how : "Tax effect: " + ex.how.charAt(0).toLowerCase() + ex.how.slice(1) + ".");

      return {
        verdict: verdict, sub: sub.join(" "),
        rows: [
          ["Counts for 2026-27", ok],
          grace ? ["Of which paid after 31 March, by the due date", grace] : null,
          prior ? ["Earlier years’ costs paid this year: counts now, if not claimed before", prior] : null,
          wait ? ["Counts for 2026-27 only if paid in time", wait] : null,
          moved ? ["Moves to the year paid", moved] : null,
          lost ? ["Lost: employees’ share credited late", lost] : null,
          later ? ["Not a 2026-27 item", later] : null,
          ["Your return’s due date", words(DUE)],
          ["Tax effect for 2026-27", ex.tax == null ? "Add your income or rate" : ex.tax]
        ].filter(Boolean),
        table: { head: ["Item", "Amount", "Paid", "2026-27"], rows: rows },
        html: html, work: work, notes: notes,
        n: { ok: ok, grace: grace, prior: prior, wait: wait, moved: moved, lost: lost, later: later, items: n,
             net: moved + lost - prior, tax: ex.tax == null ? -1 : ex.tax, taxAll: exAll.tax == null ? -1 : exAll.tax,
             next: pay.length ? pay[0].by : 0, due: DUE },
        share: off ? T.money(moved + lost) + " of my unpaid business costs doesn’t count for 2026-27" + (wait ? ", and " + T.money(wait) + " needs paying in time." : ".") : "My unpaid business costs all count for 2026-27.",
        csv: [["Item", "Amount", "Paid", "2026-27"]].concat(rows.map(function (r) { return r.cells.map(function (c) { return typeof c === "number" ? c : T.strip(String(c)); }); }))
      };
    }
  });
})();

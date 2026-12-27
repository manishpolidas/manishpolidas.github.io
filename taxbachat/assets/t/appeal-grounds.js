/* First appeal organiser (tools/appeal_grounds.py): one numbered ground for each disputed change, a statement of facts, an index of papers and
   the tax at stake. Tax: TB.tax.compute on the income in the order, less the same with the disputed slab-rate amounts taken out. Appeal date
   and fee: appeal-deadline.js. The notes are plain text in the user's own words, never set out as an official form; they go into the page as
   the text box's value, never as page code. */
(function () {
  var T = TB.T, M = T.money, Q = TB.eq, SLUG = "appeal-grounds-organiser", BLANK = "____________________", MAX = 1e12, ROWS = 40;
  var HEAD = { sal: "Salary", hp: "House property or rent", biz: "Business or profession", cg: "Sale of shares, funds or property", int: "Interest, dividends or other income",
    ded: "Deduction or exemption refused", cash: "Cash deposit or credit", exp: "Expense disallowed", oth: "Other change" };
  var WHY = { fact: "The officer has the facts wrong.", pap: "I gave a paper on this point and the order does not deal with it.", law: "The rule the officer used does not apply to my facts.",
    twice: "The same income has been counted twice.", calc: "The amount has been worked out wrongly.", own: "" };
  var ORDER = { asmt: "an assessment order", best: "an assessment made without my reply (best judgment)", re: "a reassessment order", intim: "an intimation that changed my return" };
  var isoN = function (n) { n = String(n); return n.slice(0, 4) + "-" + n.slice(4, 6) + "-" + n.slice(6); };
  var one = function (s) { return String(s || "").replace(/\s+/g, " ").trim(); };

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { grounds: 0 } }; }, G = v._given || {};
    if (!v.ty) return no("Choose the tax year of the order.");
    if (["od", "sd"].some(function (k) { return v[k] && !Q.valid(v[k]); })) return no("Check the dates.");
    if (v.od && v.sd && Q.before(v.sd, v.od)) return no("Check the dates: the order can’t reach you before it was made.");
    if (!(v.ass > 0)) return no("Enter the total income in the order.");
    var adds = [], i;
    for (i = 0; i < ROWS; i++) {
      var am = v["am_" + i];
      if (!am) continue;
      if (am < 0 || v["dq_" + i] < 0) return no("Enter amounts without a minus sign.");
      var dq = G["dq_" + i] ? v["dq_" + i] : am;
      if (dq > am) return no("Enter a disputed part that is not more than the amount added (" + M(am) + ").");
      adds.push({ i: i, head: HEAD[v["hd_" + i]] || HEAD.sal, am: am, dq: dq, rs: WHY[v["rs_" + i]] == null ? "fact" : v["rs_" + i], sp: !!v["sp_" + i], nw: !!v["nw_" + i],
        wy: one(v["wy_" + i]), pp: String(v["pp_" + i] || "").split(";").map(one).filter(Boolean) });
    }
    if (!adds.length) return no("Enter the amount of at least one change in the order.");
    var filed = !!G.ret, ret = filed ? v.ret || 0 : 0, sum = function (f) { return adds.reduce(function (a, x) { return a + f(x); }, 0); };
    if (v.ass > MAX || ret > MAX || ret < 0 || sum(function (x) { return x.am; }) > MAX) return no("Check the amounts. One of them is too large or below zero.");
    var added = sum(function (x) { return x.am; }), disp = sum(function (x) { return x.dq; });
    if (added > v.ass) return no("Check the amounts: the changes add up to more than the total income in the order.");
    var spAll = sum(function (x) { return x.sp ? x.am : 0; }), spDisp = sum(function (x) { return x.sp ? x.dq : 0; }), slab = disp - spDisp;
    var dis = adds.filter(function (x) { return x.dq > 0; }), diff = filed ? v.ass - ret - added : 0;

    // Tax at stake, by the shared engine: everything not marked special is taken at slab rates.
    var est = TB.tax.YEARS.indexOf(v.ty) >= 0, tax = 0, t1 = 0, t0 = 0;
    if (est) {
      var tx = function (inc) { return TB.tax.compute({ regime: v.regime === "old" ? "old" : "new", year: v.ty, age: v.age || 0, other: inc }).total; };
      t1 = tx(v.ass - spAll); t0 = tx(v.ass - spAll - slab); tax = Math.max(0, t1 - t0);
    }

    // Appeal date and fee.
    var A = null, now = TB.todayIST();
    if (v.sd) {
      var r = TB.calc["appeal-deadline-and-fee-calculator"]({ fo: "cit", ot: v.ot === "intim" ? "intim" : "asmt", sd: v.sd, when: now, ai: v.ass, rf: "yes", tr: 0, tp: 0, _given: { ai: true } });
      if (!r.empty) A = { last: isoN(r.n.last), left: r.n.daysLeft, fee: r.n.fee };
    }

    // Papers: E1, E2, ... in one list for the grounds and the index.
    var ex = [], put = function (what, use) { ex.push(["E" + (ex.length + 1), what, use]); return "E" + ex.length; };
    put("Order appealed against", "All grounds");
    if (v.ot !== "intim") put("Notice of demand", "All grounds");
    if (filed) { put("Return, acknowledgement and tax computation", "All grounds"); put("Proof that the tax on the return is paid", "Needed for the appeal"); }
    if (v.ot !== "intim") put("Notices received and replies sent", "All grounds");
    var isOld = v.ty === "before" || +v.ty.slice(0, 4) < 2026;
    var grounds = dis.map(function (x, k) {
      var nos = (x.pp.length ? x.pp : [BLANK]).map(function (p) { return put(p + (x.nw ? " (new, or includes a new paper)" : ""), "Ground " + (k + 1)); });
      return { no: k + 1, x: x, nos: nos };
    });
    var OTHER = [], NG = grounds.length;
    if (v.g_hear) OTHER.push(["A fair chance to explain", "I did not get enough opportunity before the order was made. What happened, with dates: " + BLANK]);
    if (v.g_time) OTHER.push(["Time limit", "By my reading, the notice or order was out of time. The dates are: " + BLANK]);
    if (v.g_tds) OTHER.push(["Credit for tax paid", "TDS or tax of ₹" + BLANK + " was not counted. I ask for the credit."]);
    if (v.g_int) OTHER.push(["Interest", "I ask that interest be worked out again after the grounds above are decided."]);
    if (!NG && !OTHER.length) return no("Enter a disputed amount above 0 for at least one change, or tick another point to raise.");

    var day = function (s) { return s ? Q.words(s) : BLANK; }, L = [];
    L.push("MY NOTES FOR A FIRST APPEAL (my own words, not an official form)", "", "PART 1. FACTS IN ORDER",
      "1. This is about tax year " + (v.ty === "before" ? BLANK : v.ty) + ".",
      filed ? "2. I filed my return on " + BLANK + " with total income of " + M(ret) + "." : "2. I did not file a return for the year, because " + BLANK + ".",
      "3. I got these notices and replied on these dates: " + BLANK + ".",
      "4. On " + day(v.od) + " the officer made " + (ORDER[v.ot] || ORDER.asmt) + ". It reached me on " + day(v.sd) + ".",
      "5. The order puts my total income at " + M(v.ass) + ". The changes are:");
    adds.forEach(function (x) { L.push("   - " + x.head + ": " + M(x.am) + (x.dq === 0 ? " (I accept this)" : x.dq < x.am ? " (I dispute " + M(x.dq) + ")" : " (I dispute all of it)")); });
    L.push("6. What really happened: " + BLANK, "", "PART 2. MY GROUNDS");
    grounds.forEach(function (g) {
      var x = g.x;
      L.push(g.no + ". " + x.head + ", " + M(x.dq), "   " + [WHY[x.rs], x.wy || BLANK].filter(Boolean).join(" "), "   I ask that " + M(x.dq) + " be taken out of my income.", "   Papers: " + g.nos.join(", "));
      if (x.nw) L.push("   The officer has not seen all of these. My separate request explains why.");
    });
    OTHER.forEach(function (o, k) { L.push((NG + k + 1) + ". " + o[0], "   " + o[1]); });
    L.push("", "PART 3. INDEX OF PAPERS");
    ex.forEach(function (e) { L.push(e[0] + ". " + e[1] + " - " + e[2]); });
    L.push("", "Name: " + BLANK, "Date: " + BLANK);
    var draft = L.join("\n"), total = NG + OTHER.length;

    var notes = [], rows = [["Amount you dispute", disp]];
    if (est) rows.push(["Tax at stake (estimate)", tax]);
    if (spDisp) rows.push(["Disputed, but not in the tax estimate", spDisp]);
    if (A) rows.push(["Last date to appeal", Q.words(A.last)], A.left >= 0 ? ["Days left", String(A.left)] : ["Days late", String(-A.left)], ["Appeal fee", A.fee]);
    rows.push(["Papers in your index", String(ex.length)]);
    if (Math.abs(diff) >= 10) notes.push("The changes you entered add up to " + M(added) + ", but the order is " + M(Math.abs(v.ass - ret)) + (v.ass >= ret ? " above" : " below") + " your return. Check whether a change is missing.");
    if (!est) notes.push("This page has no tax rates for that year, so the tax at stake is not worked out. Use the demand in the order as a guide.");
    else notes.push("The estimate treats all other income as taxed at slab rates. Interest and penalty are left out.");
    if (spDisp) notes.push("Tax on " + M(spDisp) + " at special rates is left out, and can be high on unexplained money.");
    if (A && A.left < 0) notes.push("The usual last date has passed. A late appeal needs a good reason for the delay, so add one.");
    if (dis.some(function (x) { return x.nw; })) notes.push("A paper the officer never saw is not taken automatically. You must ask, and show one of four permitted reasons.");
    if (isOld) notes.push("For 2025-26 and earlier years the appeal follows the 1961 Act’s procedure. We assume the same time limit and fee, and have not re-read that Act.");
    if (!filed) notes.push("If you filed no return, an amount equal to your advance tax for the year usually has to be paid before the appeal, unless you are excused.");
    notes.push("The appeal officer can also raise your income, after giving you a chance to object. Weigh this before you appeal.");

    return {
      verdict: est && slab ? "Tax at stake: about <em>" + M(tax) + "</em>" : "You dispute <em>" + M(disp) + "</em>",
      sub: total + (total === 1 ? " ground" : " grounds") + " on " + M(disp) + " of disputed income." + (A && A.left >= 0 ? " Appeal by " + Q.words(A.last) + "." : ""),
      rows: rows,
      table: { cls: "ap-t", head: ["Ground", "What it is about", "Disputed", "Papers"],
        rows: grounds.map(function (g) { return { cells: [String(g.no), g.x.head, M(g.x.dq), g.nos.join(", ")] }; })
          .concat(OTHER.map(function (o, k) { return { cells: [String(NG + k + 1), o[0], "", ""] }; })) },
      html: "<h3>Your notes, to edit</h3><p>Plain notes in your own name, not an official form. Fill the blanks and check every fact.</p>"
        + '<textarea id="ag-msg" class="ap-m" aria-label="Your appeal notes" spellcheck="false"></textarea><p>Edits here are not saved, and are lost if you change an answer above.</p>',
      work: est && slab ? [["Tax on the income in the order", M(v.ass - spAll) + " at slab rates", t1], ["Less tax without the disputed amounts", M(v.ass - spAll - slab) + " at slab rates", -t0], ["Tax at stake", "", tax]] : null,
      notes: notes, letter: draft,
      next: "<p><b>What to do</b></p><ul><li>" + ["Fill the blanks and number your papers to match the index.", filed ? "Pay any tax still due on your own return, and keep the challan." : "Work out the advance tax you owed for the year.",
        "Have a chartered accountant read the grounds, then appeal on the portal in time."].join("</li><li>") + "</li></ul>",
      n: { grounds: total, disp: disp, tax: Math.round(tax), special: spDisp, papers: ex.length, last: A ? A.last : "", fee: A ? A.fee : 0, diff: diff },
      text: total + " grounds on " + M(disp) + " of disputed income." + (est && slab ? " Tax at stake: about " + M(tax) + "." : ""),
      csv: [["Paper", "What it is", "For"]].concat(ex)
    };
  }
  TB.calc[SLUG] = calc;
  function save() {
    var t = document.getElementById("ag-msg"), a = document.createElement("a"), url;
    if (!t) return;
    url = URL.createObjectURL(new Blob(["\uFEFF" + t.value.replace(/\r?\n/g, "\r\n")], { type: "text/plain" }));
    a.href = url; a.download = "my-appeal-notes.txt"; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }
  var box = null, on = false;
  TB.tool({
    calc: calc,
    render: function (r) { var e = document.getElementById("ag-msg"); on = !!(r && r.letter); if (e) e.value = on ? r.letter : ""; if (box) box.hidden = !on; },
    // Outside the result HTML, so a repaint when a field loses focus can't replace a button mid-click.
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.hidden = !on;
      box.innerHTML = '<button type="button" class="btn ghost small" data-copy-from="ag-msg">Copy the notes</button> <button type="button" class="btn ghost small" id="ag-dl">Download as text</button>';
      box.querySelector("#ag-dl").addEventListener("click", save);
      slot.parentNode.insertBefore(box, slot.nextSibling);
    }
  });
})();

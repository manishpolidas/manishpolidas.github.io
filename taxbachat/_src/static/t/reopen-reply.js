/* Show-cause before a year is reopened (tools/reopen_reply.py): section 281 of the Income-tax Act, 2025. The time limits (section 282) come
   from tax-time-limits.js. The draft is a plain letter in the user's own name, built from fixed sentences, amounts and dates only, with
   blanks to fill in; it is never set out as an official form. Tax years before 2026-27 stay under the 1961 Act: no limit is worked out. */
(function () {
  var T = TB.T, M = T.money, Q = TB.eq, SLUG = "reopening-show-cause-reply", BLANK = "____________________", SHORT = 7;
  var W = { ok: "Looks fine", raise: "Raise it", ask: "Ask or check" };
  var draft = "", box = null;
  var iso = function (n) { n = String(n); return n.slice(0, 4) + "-" + n.slice(4, 6) + "-" + n.slice(6); };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var ANS = {
    a_ret: ["Already in my return", "This amount is in my return for the year, under " + BLANK + ", in the sum of ₹" + BLANK + ".", "The return, with the entry marked"],
    a_not: ["Not mine, or counted twice", "This entry does not belong to me / is the same amount reported twice (keep one), because " + BLANK + ".", "Statement from the bank, broker or payer who reported it"],
    a_ex: ["Not income", "This amount is not taxable income. It is " + BLANK + ".", "Loan agreement, gift deed, or statements of both accounts"],
    a_cost: ["Only the profit is income", "The figure is the full amount received. After the cost of ₹" + BLANK + ", the income is ₹" + BLANK + ".", "Proof of the cost: bills, contract notes or the purchase deed"],
    a_miss: ["The part left out", "I accept that ₹" + BLANK + " was left out, because " + BLANK + ".", "Working of the amount left out, and proof of tax paid on it"]
  };

  function calc(v) {
    var G = v._given || {}, none = { state: "", lim: 0, raise: 0, ask: 0, left: 0, rest: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    if (!v.ty) return no("Choose the tax year in the notice.");
    if (["nd", "sv", "rb"].some(function (k) { return v[k] && !Q.valid(v[k]); })) return no("Check the dates.");
    var old = v.ty === "old", nd = v.nd || "", sv = v.sv || "", rb = v.rb || "", today = Q.today();
    if (nd && sv && Q.before(sv, nd)) return no("Check the dates: the notice reached you before the date on it.");
    if (rb && (nd || sv) && Q.before(rb, sv || nd)) return no("Check the dates: the reply date is before the notice reached you.");
    if (v.ei < 0 || v.ex < 0) return no("Enter amounts without a minus sign.");
    var ei = G.ei ? v.ei : 0, ex = G.ex ? v.ex : 0;
    if (G.ei && ex > ei) return no("Enter an explained amount that is not more than the income in the notice (" + M(ei) + ").");
    var rest = ei - ex, big = (T.data() || {}).big;

    var secN = old ? "148A of the Income-tax Act, 1961" : "281 of the Income-tax Act, 2025";
    var C = [], notes = [], add = function (what, st, why, say) { C.push({ what: what, st: st, why: why, say: say || "" }); };
    var E = null, state = "need", verdict, sub, lim = 0, lifted = v.basis === "order";
    if (!old && nd) {
      E = TB.calc["tax-time-limits-checker"]({ ty: v.ty, nt: "scn", nd: nd, ei: ei, _given: { ei: !!G.ei } });
      if (E.empty) return no(E.emptySub);
      state = ["late", "in", "cond", "early"][E.n.state]; lim = E.n.lim;
    }
    if (old) {
      state = "old";
      verdict = "This notice falls under the <em>1961 Act</em>";
      sub = "Its time limits differ and are not worked out here. The other checks still help.";
      add("Time limit", "ask", "Ask a chartered accountant for the last date that applies to this year.");
    } else if (state === "need") {
      verdict = "Add the <em>date on the notice</em>";
      sub = "It is needed to check the time limit.";
      add("Time limit", "ask", "Not checked without the date on the notice.");
    } else {
      var L = Q.words(iso(lim));
      if (state === "in") {
        verdict = "The show-cause <em>came in time</em>";
        sub = "The last date for it was " + L + ".";
        var longer = lim === E.n.scnBig;
        if (longer && rest < big && ex > 0) add("Time limit", "raise", "It is in time only because the amount is " + M(big) + " or more. After your explanation, " + M(rest) + " is left.",
          "The notice came more than four years after the end of the tax year. With the amounts explained below, the income in question is below " + M(big) + ". Please consider whether the longer time limit applies.");
        else add("Time limit", "ok", "The last date was " + L + ".");
      } else if (state === "late" || state === "early") {
        verdict = state === "late" ? "The show-cause <em>looks late</em>" : "The show-cause <em>looks too early</em>";
        sub = state === "late" ? "By this reading, the last date for it was " + L + "." : "By this reading, it could not come before " + L + ".";
        if (state === "late" && lifted) add("Time limit", "ask", "It is past the usual last date, but a case that follows an order can come later (section 283). Ask which order, and see a copy.");
        else add("Time limit", "raise", sub, "By my reading of section 282, a notice to show cause for this tax year could not be issued " + (state === "late" ? "after " : "before ") + L
          + ". This one is dated " + Q.words(nd) + ". I object to it on this ground. My answers below are given without giving up this objection.");
      } else {
        verdict = "In time <em>only if</em> " + M(big) + " or more is in question";
        sub = "The notice gives no amount. Ask for it.";
        add("Time limit", "raise", "It came after four years, so it needs escaped income of " + M(big) + " or more.",
          "The notice came more than four years after the end of the tax year and gives no amount. Please tell me the amount in question, so that the time limit can be checked.");
      }
    }

    if (v.info === "no" || v.info === "part") add("Information attached", "raise", "The notice must come with the information the officer relies on.",
      (v.info === "no" ? "The information behind the notice was not attached." : "Only part of the information behind the notice was attached.") + " Please send me the full information, and allow me time to answer it.");
    else add("Information attached", "ok", "It should come with the notice, and did.");

    if (v.who === "nfac") add("Who issued it", "raise", "For this step the Assessing Officer is one outside the faceless centre and its units, says the Finance Act, 2026.",
      "The notice appears to come from the faceless centre or an assessment unit. Please confirm the name and office of the Assessing Officer who issued it, and the power used.");
    else if (v.who === "ao") add("Who issued it", "ok", "It comes from an Assessing Officer. Confirm it is genuine on the portal.");
    else add("Who issued it", "ask", "Look for the officer’s name and office at the end of the notice.");

    if (v.basis === "ns" || !v.basis || v.basis === "other") add("Kind of information", "raise", "Only some kinds of information can support reopening. The notice should show which one it is.",
      "The notice does not make clear what kind of information it rests on. Please tell me its source, and the clause it falls under.");
    else if (v.basis === "order" || v.basis === "scheme") add("Kind of information", "ask", "It is a listed kind. For this kind the officer may skip the show-cause, so use this chance to reply.");
    else add("Kind of information", "ok", "It is one of the listed kinds.");

    if (G.ei) add("Amount", "ok", M(ei) + " is stated.");
    else add("Amount", "ask", "No figure entered. Look for it in the notice or its annexure.");

    var from = sv || nd, span = rb && from ? Q.day(rb) - Q.day(from) : -1, left = rb ? Q.day(rb) - Q.day(today) : 0;
    var more = "I need more time to collect papers. Please allow me until " + BLANK + ".";
    if (!rb) add("Time to reply", "ask", "No reply date entered. The notice should give one.");
    else if (span >= 0 && span < SHORT) add("Time to reply", "raise", "You were given " + days(span) + ". The Act " + (old ? "that applies may set" : "sets no") + (old ? " a minimum: check it." : " minimum, but you can ask for more."), more);
    else add("Time to reply", "ok", "The reply is due on " + Q.words(rb) + ".");

    var rows = [["Notice under", "Section " + secN]];
    if (lim) rows.push([state === "early" ? "Could not come before" : "Last date for the show-cause", Q.words(iso(lim))]);
    if (E && !lifted && state !== "early") rows.push(["Last date for the reopening notice", Q.words(iso(G.ei && ei >= big ? E.n.reoBig : E.n.reo)) + (G.ei ? "" : " (later for " + M(big) + " or more)")]);
    if (rb) rows.push(["Your reply is due", Q.words(rb)], left < 0 ? ["Days past the reply date", String(-left)] : ["Days left to reply", left ? String(left) : "Today is the last day"]);
    if (G.ei) rows.push(["Income in the notice", ei], ["You can explain", ex], ["Left to explain", rest]);
    if (rb && left < 0) notes.push("The reply date has passed. Reply now, explain the delay and ask for it to be accepted.");

    var keys = Object.keys(ANS).filter(function (k) { return v[k]; });
    if (!keys.length) notes.push("Tick what explains the amount to add your answers to the draft.");
    if (v.a_miss) {
      notes.push("You ticked that some income was left out. See a chartered accountant before you send anything that says so.");
      if (E) notes.push("Up to " + Q.words(iso(E.n.scn)) + ", this notice alone does not stop an updated return. After that it does, unless the officer finds the case not fit to reopen. Other bars in section 263(6) may still apply.");
    }
    if (C.some(function (c) { return c.st === "raise"; })) notes.push("A point to raise is not a win by itself. Answer on the facts as well, with papers.");

    var raise = C.filter(function (c) { return c.st === "raise"; }), asks = C.filter(function (c) { return c.st === "ask"; });
    var D = ["MY DRAFT REPLY (my own letter, not an official form)", "", "To: the officer named in the notice", "From: " + BLANK, "PAN: " + BLANK, "",
      "My reply to notice number " + BLANK + (nd ? " dated " + Q.words(nd) : "") + ", to show cause under section " + secN,
      "Tax year: " + (old ? BLANK : v.ty + "-" + String(+v.ty + 1).slice(2)) + (sv ? ". It reached me on " + Q.words(sv) + "." : ""), "",
      "In short", "I ask you not to reopen this year, for the reasons below."];
    if (G.ei) D.push("The notice speaks of " + M(ei) + "." + (ex ? " I explain " + M(ex) + " of it here." : ""));
    var said = raise.filter(function (c) { return c.say; });
    if (said.length) { D.push("", "About the notice"); said.forEach(function (c, i) { D.push((i + 1) + ". " + c.say); }); }
    D.push("", "My answers on the facts");
    (keys.length ? keys.map(function (k) { return ANS[k]; }) : [[BLANK, BLANK, BLANK]]).forEach(function (a, i) {
      D.push((i + 1) + ". " + a[0], "   " + a[1], "   Paper: " + a[2]);
    });
    D.push("", "What I ask for", "Please consider this reply and the papers, and decide that this is not a fit case to reopen.",
      "If you do not agree, please deal with each point in your order and send me a copy.", "", "Papers with this letter", "1. Copy of the notice", "2. Return and computation for the year");
    keys.forEach(function (k, i) { D.push((i + 3) + ". " + ANS[k][2]); });
    D.push("", "Name: " + BLANK, "Date: " + BLANK);
    draft = D.join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, sheet: draft,
      table: { head: ["Check", "Result", "Why"], rows: C.map(function (c) { return { cls: c.st === "raise" ? "hi" : "", cells: [c.what, W[c.st], c.why] }; }) },
      html: "<h3>A draft to edit</h3><p>A plain letter in your own name. Fill the blanks, delete what is not true and check every fact.</p><div class=\"rs-s\">" + TB.esc(draft) + "</div>",
      next: "<p><b>What to do</b></p><ul class=\"rs-l\"><li>" + ["Open the notice on the portal, under e-Proceedings, and save its annexures.", "Match the figure with your return, AIS and Form 26AS.",
        "Finish the draft and show it to a chartered accountant.", "Reply on the portal before the date and save the receipt."].join("</li><li>") + "</li></ul>",
      n: { state: state, lim: lim, raise: raise.length, ask: asks.length, left: left, rest: rest },
      text: T.strip(verdict) + ". " + sub + " Points to raise: " + raise.length + ".",
      csv: [["Check", "Result", "Why"]].concat(C.map(function (c) { return [c.what, W[c.st], c.why]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function (r) { draft = r && !r.empty ? r.sheet || "" : ""; if (box) box.hidden = !draft; },
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.id = "rs-copy"; b.textContent = "Copy the draft";
      b.addEventListener("click", function () { TB.copyText(draft, b); });
      box.appendChild(b); slot.parentNode.insertBefore(box, slot.nextSibling);
    }
  });
})();

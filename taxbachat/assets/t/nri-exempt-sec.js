/* NRI exempt securities checker (tools/nri_exempt_sec.py): Income-tax Act, 2025, section 70(1)(p) to (s) and section 72(7).
   n.st: 1 exempt, 0 not exempt by these clauses, 2 depends on an answer the visitor is not sure of, 3 redeemed rupee bond (72(7)). */
(function () {
  var T = TB.T, M = T.money, SLUG = "nri-exempt-securities-checker";
  var NAME = { fcb: "Foreign-currency bond", gdr: "Global Depository Receipt", rbo: "Rupee bond issued abroad", rbi: "Rupee bond issued in India",
    gs: "Government security", der: "Derivative", oth: "Another security" };
  var WHERE = { ifsc: "On an IFSC exchange", out: "Outside India", ind: "In India", red: "Redeemed by the issuer" };
  var pos = function (x) { return Math.max(0, +x || 0); };

  function calc(v) {
    var w = v.xs_what, h = v.xs_how, none = { st: -1, gain: 0, fx: 0 };
    if (!NAME[w] && !WHERE[h]) return { empty: true, emptySub: "Choose what you sold and where it was sold.", n: none };
    if (!NAME[w]) return { empty: true, emptySub: "Choose what you sold.", n: none };
    if (!WHERE[h]) return { empty: true, emptySub: "Choose where it was sold.", n: none };
    var nr = v.xs_who !== "no", rb = w === "rbo" || w === "rbi", tests = [], cl = "", notes = [], todo = [], hint = "";
    var add = function (label, a, why) { tests.push({ l: label, a: a === "yes" || a === true ? 1 : a === "ns" ? 2 : 0, why: why }); };

    add("You are a non-resident", nr, "you were a resident of India for the year");
    if (h === "ifsc") {
      cl = "(r)";
      add("Sold on an IFSC exchange", true);
      if (w === "oth") add("A security on the notified list", "ns", "");
      else add("A security the clause lists", w !== "gs", "a government security is not named in the IFSC clause, unless the government has notified it");
      if (w === "gs") tests[tests.length - 1].a = 2;
      add("Price paid in foreign currency", v.xs_cur || "yes", "the price was not paid in foreign currency");
    } else if (h === "out") {
      cl = { fcb: "(p)", gdr: "(p)", rbo: "(q)", gs: "(s)" }[w] || "";
      add("Sold outside India", true);
      add("A security the offshore clauses list", !!cl, w === "rbi" ? "the offshore clause covers only rupee bonds issued outside India" : "the offshore clauses do not name this kind of security");
      add("Buyer is a non-resident", v.xs_buy || "yes", "the buyer was not a non-resident");
      if (w === "gs") add("Through a settlement intermediary", v.xs_via || "yes", "it did not go through a settlement intermediary");
    } else {
      add("Sold outside India or on an IFSC exchange", false, h === "ind" ? "it was sold in India, away from an IFSC exchange" : "a redemption by the issuer is not one of the listed sales");
    }
    var fail = tests.filter(function (t) { return t.a === 0; }), ask = tests.filter(function (t) { return t.a === 2; });
    var st = fail.length ? 0 : ask.length ? 2 : 1;
    if (h === "red" && rb && nr) st = 3;

    var cost = pos(v.xs_cost), got = pos(v.xs_got), both = cost > 0 && got > 0, gain = both ? Math.round(got - cost) : 0;
    var r1 = pos(v.xs_r1), r2 = pos(v.xs_r2), fx = st === 3 && cost && r1 && r2 && r2 < r1 ? Math.round(cost * (1 - r2 / r1)) : 0;
    var gl = gain < 0 ? "Loss" : "Gain", verdict, sub, sec = "section 70(1)" + cl;

    if (st === 1) {
      verdict = "This sale is <em>exempt</em> from Indian capital gains tax";
      sub = "It meets every test in " + sec + " of the Income-tax Act, 2025.";
      todo.push("Keep the trade confirmation showing the " + (h === "ifsc" ? "exchange and the currency paid." : "place of the sale and who bought it."), "Keep proof that you were a non-resident for the year.");
      if (gain < 0) notes.push("The sale made a loss. A sale outside capital gains is likely to leave the loss out too, so don’t count on setting it off.");
    } else if (st === 2) {
      verdict = "It <em>depends</em> on " + (ask.length === 1 ? "one thing" : ask.length + " things") + " to confirm";
      sub = "The sale is exempt under " + sec + " only if each point marked “Confirm” below is met.";
      ask.forEach(function (t) {
        todo.push(/listed|notified|clause lists/.test(t.l) ? "Look for a government notification that names this security for IFSC sales, or ask your broker for it." : "Confirm with your broker or bank: " + t.l.charAt(0).toLowerCase() + t.l.slice(1) + ".");
      });
    } else if (st === 3) {
      verdict = fx ? "<em>" + M(fx) + "</em> of currency gain is ignored" : "A gain from a <em>stronger rupee is ignored</em>";
      sub = "Section 72(7) leaves it out when a non-resident’s rupee bond is redeemed. " + (both ? (gain > 0 ? "The rupee gain of " + M(gain) + " still counts." : "There is no gain in rupees.") : "Any gain in rupees still counts.");
      if (r1 && r2 && r2 >= r1) notes.push("The rupee did not rise between your two rates, so there is no such currency gain to ignore.");
      if (fx) notes.push("The Act gives no formula. This is what you paid × (1 − rate at redemption ÷ rate when bought): the extra your rupees are worth in your own currency, turned back into rupees.");
      todo.push("Keep the bank’s exchange rates for the day you bought and the day it was redeemed.");
      if (!both || gain > 0) todo.push("Report the rupee gain, unless a treaty takes it out of Indian tax.");
    } else {
      verdict = "This sale is <em>not exempt</em> under these clauses";
      sub = "The reason: " + fail.map(function (t) { return t.why; }).join("; ") + ".";
      if (!nr) todo.push("Work out the gain under the rules for residents.");
      else todo.push("Work out the gain, then check whether it arises in India and whether a tax treaty covers it.");
      if (h === "out" && w === "rbi") notes.push("The same bond sold on an IFSC exchange for foreign currency would be covered by section 70(1)(r).");
      if (nr && h === "ind" && (w === "fcb" || rb)) notes.push("A gain on an unlisted bond is treated as short-term however long you held it (section 76).");
    }
    if (h === "ifsc" && w === "oth" && st) hint = "<b>Check the notified list.</b> The Act lets the government add securities for IFSC sales. This page has not checked which are on the list today.";
    if (nr && (w === "fcb" || w === "gdr") && st && st !== 3) notes.push("This assumes the security is one section 209(1) covers. Your offer document or broker should say so.");
    if (w === "rbo" && h === "red" && !nr) notes.push("The rule that ignores a gain from a stronger rupee is also only for non-residents.");
    notes.push("Interest on the security is taxed, or exempt, under other rules.");

    var word = ["Not met", "Met", "Confirm"];
    var rows = [["Security", NAME[w]], ["Where", WHERE[h]], ["Rule", st === 3 ? "Section 72(7)" : st ? "Section 70(1)" + cl : "None of the four"]];
    if (both) rows.push([st === 1 ? gl + " left out of tax" : st === 3 ? gl + " in rupees" : st === 2 ? gl + " that depends on it" : gl + " not exempt here", Math.abs(gain)]);
    if (fx) rows.push(["Currency gain ignored", fx]);
    var work = [];
    if (both) work.push(["What you got", "After the costs of selling", got], ["What you paid", "With the costs of buying", cost], [gl + " in rupees", "The difference", Math.abs(gain)]);
    if (fx) work.push(["Currency gain ignored", M(cost) + " × (1 − " + r2 + " ÷ " + r1 + ")", fx]);
    var tr = st === 3 ? [["You are a non-resident", "Met"], ["Rupee bond of an Indian company", "Met"], ["Redeemed, not sold", "Met"]] : tests.map(function (t) { return { cls: t.a === 1 ? "" : "hi", cells: [t.l, word[t.a]] }; });
    return {
      verdict: verdict, sub: sub, hint: hint, rows: rows, table: { head: ["Test", "Your answer"], rows: tr }, work: work, notes: notes,
      next: '<p><b>What to do</b></p><ul class="xs-l"><li>' + todo.join("</li><li>") + "</li></ul>",
      n: { st: st, gain: gain, fx: fx, fail: st === 3 ? 0 : fail.length, ask: st === 3 ? 0 : ask.length },
      text: T.strip(verdict) + ". " + sub
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

/* TDS credit in another name helper (tools/tds_other_name.py): TDS cut on your PAN, income taxed in someone else's
   hands. Rule 203(2) to (5) of the Income-tax Rules, 2026: a declaration to the deductor moves the credit; it gives
   the other person's name, address and PAN, the payment and the reason. The TDS is split in the same share as the
   income. Labels come from the page data. No network calls; inputs are not saved (data-nosave); typed text is escaped. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc, SLUG = "tds-credit-in-other-name-helper";
  var R = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
  var WHY = {
    joint: "the deposit is held jointly and part of the money was contributed by them, so that part of the income is assessable in their hands",
    club: "the money was given to me by them and the income from it is included in their total income under the clubbing provisions of the Income-tax Act, 2025",
    huf: "the deposit belongs to them and was opened in my individual PAN by mistake or for convenience; the income is theirs",
    trust: "I hold this investment as trustee or nominee for them; the income belongs to and is assessable in their hands",
    heir: "the interest relates to the period up to the death of the deposit holder and is assessable in the hands of the deceased (through the legal representative)"
  };

  function calc(v) {
    var sit = WHY[v.sit] ? v.sit : "joint";
    var tds = +v.tds > 0 ? +v.tds : 0, inc = +v.inc > 0 ? +v.inc : 0;
    if (!tds) return { empty: true, emptySub: "Enter the TDS cut on your PAN." };
    if (inc && tds > inc) return { empty: true, emptySub: "Enter an income at least as large as the TDS cut from it." };
    var g = v._given, given = g ? !!g.pct : (v.pct !== "" && v.pct != null && !isNaN(+v.pct));
    if (!given && sit === "heir") return { empty: true, emptySub: "Enter the share of the interest that is for the period up to the date of death." };
    var pct = given ? Math.max(0, Math.min(100, +v.pct)) : (sit === "joint" ? 50 : 100);
    if (!pct) return { empty: true, emptySub: "Enter a share above 0%. At 0% the TDS stays with you and nothing needs moving." };
    var oT = Math.round(tds * pct / 100), yT = tds - oT, oI = Math.round(inc * pct / 100), yI = inc - oI;
    var full = pct >= 100;
    var n = { pct: pct, otherTds: oT, yourTds: yT, otherInc: oI, yourInc: yI, filed: v.filed || "no" };

    var nm = function (k, d) { var s = String(v[k] || "").trim(); return s || d; };
    var me = nm("you", "[your name]"), oname = nm("oname", "[their name]"), dn = nm("dname", "Sir / Madam");
    var payLine = (nm("ref", "") ? "Account / reference: " + nm("ref", "") + "\n" : "") +
      (inc ? "Income paid or credited: " + R(inc) + (full ? "" : ", of which " + R(oI) + " (" + pct + "%)") + " is assessable in their hands\n" : "") +
      "TDS on it: " + R(tds) + (full ? ", all of it" : ", of which " + R(oT)) + " to be credited to them\n";
    var L = "To " + dn + ",\n\nSubject: Declaration under rule 203(2) of the Income-tax Rules, 2026: TDS credit to another person\n\n" +
      "I, " + me + " (PAN " + nm("ypan", "[your PAN]") + "), declare that " + (full ? "the whole" : pct + "%") +
      " of the income below, on which you deducted tax at source in my name, is assessable in the hands of:\n\n" +
      "Name: " + oname + "\nPAN: " + nm("opan", "[their PAN]") + "\nAddress: " + nm("oaddr", "[their address]") + "\n\n" +
      "Details of the payment or credit:\n" + payLine + "\nReason: " + WHY[sit] + ".\n\n" +
      "Please report " + (full ? "this deduction" : "that part of the deduction") + " in their name in your TDS statement, as rule 203(2)(a) provides, and issue the TDS certificate in their name (rule 203(4))." +
      (v.filed === "yes" ? " As your statement for the quarter is already filed, please file a correction statement." : "") +
      "\n\nI confirm the details above are correct.\n\n" + me + "\nDate:";

    var rows = [["Income taxed in your hands", R(yI)], ["Income taxed in their hands", R(oI)],
      ["TDS credit for you", R(yT)], ["TDS credit for them", R(oT)]];
    if (!inc) rows = rows.slice(2);

    var steps = [];
    steps.push("Send the declaration below to " + (nm("dname", "") ? esc(nm("dname", "")) : "the deductor") + ", with a copy of " + (sit === "huf" ? "the HUF’s" : "their") + " PAN card. Keep a copy and their acknowledgement.");
    if (v.filed === "yes") steps.push("The statement for that quarter is already filed, so the TDS is on your PAN in Form 26AS. The deductor has to file a correction statement to move it; whether it will is up to it.");
    else if (v.filed === "ns") steps.push("Check Form 26AS: if the TDS already shows on your PAN, the deductor has to file a correction statement to move it.");
    else steps.push("Send it before the deductor files its TDS statement for the quarter, so it reports the TDS in their name from the start.");
    steps.push("Check " + (sit === "heir" ? "the deceased person’s" : "their") + " Form 26AS after the next quarter’s statements: the moved TDS should show on " + (sit === "heir" ? "that" : "their") + " PAN.");
    steps.push(full ? "In your return, leave this income and TDS out." : "In your return, show " + (inc ? R(yI) + " of the income and " : "") + R(yT) + " of the TDS.");
    steps.push((sit === "heir" ? "In the deceased person’s final return (filed by the legal heir), show " : "In their return, show ") + (inc ? R(oI) + " of the income and claim " : "claim ") + R(oT) + " of TDS, for the tax year the income is taxed in (rule 203(5)).");

    var ul = function (a) { return '<ul class="ton-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
    var notes = ["The TDS is split in the same share as the income, " + pct + "% to them. The rule lets the whole or a part of the income be declared; the split is this page’s reading."];
    if (sit === "club") notes.push("Clubbed income is still shown in their return even if the TDS is not moved; moving the TDS just puts the credit with the income.");
    if (sit === "heir") notes.push("Interest after the date of death is the heir’s or the estate’s income, not the deceased’s. Ask the bank whether it accepts a declaration for the deceased’s PAN.");
    if (sit === "joint" && !given) notes.push("Joint FD: 50% assumed. Enter the share of the money the other holder actually put in.");

    return {
      n: n,
      verdict: "<em>" + R(oT) + "</em> of the TDS should be credited to them",
      sub: full ? "All of it follows the income, once you give the deductor a declaration." : R(yT) + " stays with you; " + pct + "% moves with their share of the income.",
      rows: rows,
      html: "<p><b>What to do</b></p>" + ul(steps) +
        "<p><b>Declaration for the deductor</b> (rule 203(3): name, address and PAN of the other person, the payment and the reason)</p>" +
        '<textarea id="ton-d" class="ton-m" readonly>' + esc(L) + "</textarea>" +
        '<p class="ton-k"><button type="button" class="btn ghost small" data-copy-from="ton-d">Copy</button></p>',
      notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p><ul>' + [["whose-income-is-it-clubbing-checker", "Check whose income it is"],
        ["missing-tds-chaser", "TDS not showing after the deductor’s change? Chase it"],
        [sit === "heir" ? "tax-after-a-death" : "tds-reconciliation", sit === "heir" ? "The deceased person’s final return" : "Match all your TDS with Form 26AS"]]
        .map(function (x) { return '<li><a href="../' + x[0] + '/">' + x[1] + "</a></li>"; }).join("") + "</ul></div>",
      share: R(oT) + " of TDS to be credited to the other person",
      text: "TDS credit split: " + R(yT) + " for you, " + R(oT) + " for them (" + pct + "%)."
    };
  }
  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();

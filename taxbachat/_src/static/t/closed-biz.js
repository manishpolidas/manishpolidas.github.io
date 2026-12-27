/* Closed business receipts tax calculator (tools/closed_business.py). Income-tax Act, 2025: section 320(4) and (5)
   (Gazette page 351, old 176(3A) and (4)): a sum received after a business or profession is discontinued is income of
   the recipient in the year of receipt, if it would have been income had it come in before. Section 38 (pages 64 to
   65, old 41): a waived liability or a refund of an expense that was deducted, and a bad debt recovered beyond the part
   not allowed, are business profits even after closure; 38(3) sets the closing year's unabsorbed loss off against
   them. Extra tax in both regimes through TB.tax.compute, for 2025-26 and 2026-27. */
(function () {
  var T = TB.T, SLUG = "closed-business-receipts-tax-calculator";
  var M = function (n) { return T.money(Math.round(n)); };
  var pos = function (x) { return Math.max(0, +x || 0); };
  var ok = function (s) { return /^\d{4}-\d{2}-\d{2}$/.test(s || ""); };
  var fy = function (iso) { var y = +iso.slice(0, 4), m = +iso.slice(5, 7); return m >= 4 ? y : y - 1; };
  var yn = function (y) { return y + "-" + String(y + 1).slice(2); };
  var TAXED = { 2025: 1, 2026: 1 };

  function calc(v) {
    var need = [];
    if (!ok(v.cdate)) need.push("the date it closed");
    if (!ok(v.rdate)) need.push("the date the money came in");
    if (!(+v.amt > 0)) need.push("the amount received");
    if (need.length) return { empty: true, emptySub: "Enter " + need.join(", ") + "." };
    if (v.rdate <= v.cdate) return { empty: true, emptySub: "Enter a date after the closure. A sum received before it is ordinary income of the business for that year." };
    var what = v.what || "fees", amt = +v.amt, prof = v.kind === "prof", heir = v.recv === "heir";
    var y = fy(v.rdate), year = yn(y), sec = "", head = "", taxable = 0, gross = 0, cost = 0, setoff = 0, why = "";
    var notes = [];
    if (what === "fees") {
      sec = prof ? "Section 320(5)" : "Section 320(4)";
      gross = amt; cost = Math.min(pos(v.costs), amt); taxable = amt - cost;
      head = "Recipient’s income";
      notes.push("The Act calls it the recipient’s income without naming a head; business or profession is the usual place to show it.");
      why = "It would have been income had it come in before the closure, so it is taxed in " + year + ", the year it came in" + (heir ? ", in your hands as the heir" : "") + ".";
      if (cost) notes.push("Costs of collecting (" + M(cost) + ") are taken off. Section 320 does not spell this out; keep the bills.");
    } else if (what === "taxed") {
      sec = prof ? "Section 320(5)" : "Section 320(4)"; head = "Not income";
      why = "You showed it as income when you billed it, so receiving it now adds nothing: section 320 taxes only a sum that would have been income had it come in before the closure.";
      notes.push("Check your earlier return: if the bill was not shown as income then, choose the first option instead.");
    } else if (what === "baddebt") {
      var debt = pos(v.debt), allowed = pos(v.allowed);
      if (!debt) return { empty: true, emptySub: "Enter the full bad debt and the part you deducted as bad." };
      if (allowed > debt) return { empty: true, emptySub: "Enter a deducted amount no larger than the debt." };
      sec = "Section 38(1)(d)"; head = "Business or profession";
      gross = Math.max(0, amt - (debt - allowed));
      why = allowed ? "The recovery of " + M(amt) + " is more than the part never deducted (" + M(debt - allowed) + ") by " + M(gross) + "; that much is taxed in " + year + "." : "You never deducted any of it as bad, so the recovery is not taxed back.";
      if (gross > allowed) notes.push("The recovery is more than the whole debt. The Act taxes the excess as worked out here; check the extra part, which may be interest, separately.");
    } else if (what === "liab" || what === "refund") {
      sec = "Section 38(1)(a)"; head = "Business or profession";
      if (v.wasded === "no") { gross = 0; why = "It was never deducted, so section 38(2)(a) does not apply and there is nothing to tax back."; }
      else { gross = amt; why = (what === "liab" ? "A liability you deducted is waived" : "You got money back for an expense you deducted") + ": taxed in " + year + " even though the business has closed."; }
    } else {
      sec = "None"; head = "Not income";
      why = "Capital you put in, a loan repaid to you or a deposit you never deducted is not income under sections 38 or 320.";
      notes.push("Selling a business asset after closing is different: it can bring a capital gain or a section 38 sum. This page does not work it out.");
    }
    if (/^Section 38/.test(sec) && gross > 0) {
      setoff = Math.min(pos(v.lossc), gross);
      if (setoff) notes.push("The closing year’s loss of " + M(pos(v.lossc)) + " is set off first (section 38(3)): " + M(setoff) + " used.");
    } else if (pos(v.lossc) && what === "fees") notes.push("Section 38(3) does not set the closing year’s loss off against section 320 receipts. Whether a brought-forward business loss can be used is for your return; see the loss register.");
    if (/^Section 38/.test(sec)) taxable = gross - setoff;
    taxable = Math.max(0, Math.round(taxable));

    var n = { taxable: taxable, year: year, sec: sec, setoff: setoff, cost: cost, nw: -1, od: -1 };
    var taxLine = "";
    if (taxable && TAXED[y]) {
      var base = { year: year, age: v.age, resident: v.res !== "nr", salary: pos(v.salary), other: pos(v.other), dedOld: pos(v.ded) };
      var ex = function (rg) {
        var a = {}, b = {}, k;
        for (k in base) { a[k] = base[k]; b[k] = base[k]; }
        a.regime = b.regime = rg; b.other = base.other + taxable;
        return TB.tax.compute(b).total - TB.tax.compute(a).total;
      };
      n.nw = ex("new"); n.od = ex("old");
      taxLine = "Extra tax: " + M(n.nw) + " in the new regime, " + M(n.od) + " in the old.";
    } else if (taxable) {
      taxLine = "Tax for " + year + " is not worked out here: this page uses the rates for 2025-26 and 2026-27 only.";
      notes.unshift(taxLine);
    }

    var rows = [["Rule", sec], ["Head", head], ["Tax year", year], ["Taxable amount", M(taxable)]];
    if (n.nw > -1) rows.push(["Extra tax, new regime", M(n.nw)], ["Extra tax, old regime", M(n.od)]);
    var work = [["Received", "", amt]];
    if (what === "baddebt") work.push(["Less part of the debt never deducted", "", -(pos(v.debt) - pos(v.allowed))]);
    if (cost) work.push(["Less costs of collecting", "", -cost]);
    if (setoff) work.push(["Less closing year’s loss (section 38(3))", "", -setoff]);
    if (!gross && what !== "fees") work.push(["Not taxed back", "", -amt]);
    work.push(["Taxable", "", taxable]);

    var nx = [["loss-carry-forward-register", "Track business losses carried forward"]];
    if (heir) nx.push(["tax-after-a-death", "The deceased person’s final return"]);
    if (taxable) nx.push(["advance-tax-calculator", "Advance tax on the extra income"]);
    return {
      verdict: taxable ? "Taxable: <em>" + M(taxable) + "</em> in " + year : "<em>Not taxed</em> as income",
      sub: why + (taxLine && n.nw > -1 ? " " + taxLine : ""),
      rows: rows, notes: notes, work: work, n: n,
      next: '<div class="nx"><p><b>Next steps</b></p><ul>' + nx.map(function (x) { return '<li><a href="../' + x[0] + '/">' + x[1] + "</a></li>"; }).join("") + "</ul></div>",
      text: "Received after closure: " + M(amt) + "; taxable " + M(taxable) + " in " + year + " (" + sec + ")" + (n.nw > -1 ? "; extra tax new " + M(n.nw) + ", old " + M(n.od) : "") + ".",
      csv: [["Item", "Value"], ["Received", amt], ["Rule", sec], ["Taxable", taxable], ["Tax year", year], ["Extra tax new", n.nw > -1 ? n.nw : ""], ["Extra tax old", n.od > -1 ? n.od : ""]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

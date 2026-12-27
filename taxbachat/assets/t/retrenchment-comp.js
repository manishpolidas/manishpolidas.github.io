/* Retrenchment compensation calculator (tools/separation_comp.py has the quotes). Income-tax Act, 2025: section
   19(1) Table Sl. No. 10 (page 43): minimum of the compensation received, the section 25F(b) amount and the notified
   amount, which "not being less than" the floor below; Sl. No. 11: all of it under an approved scheme; 19(2)(c)
   (page 45): closure, and a transfer that breaks service, worsens terms or frees the new employer, count as
   retrenchment; 18(1)(a) (page 40): the rest is profits in lieu of salary; 202(2)(a) (page 227): kept in the new
   regime. Rule 73(1) Table Sl. No. 4: section 157 relief needs three years' continuous service and three years of the
   term left. Tax through TB.tax.compute in both regimes. */
(function () {
  var T = TB.T, M = T.money, SLUG = "retrenchment-compensation-calculator";
  var FLOOR = 50000; // section 19(1) Table Sl. No. 10, column C (c)
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  function taxes(v, add) {
    var o = { year: TB.year(), age: v.age || 0, salary: (v.sal || 0) + Math.max(0, add), other: v.oth || 0, dedOld: v.ded || 0, dedNew: 0 };
    return { nw: TB.tax.compute(Object.assign({}, o, { regime: "new" })).total, old: TB.tax.compute(Object.assign({}, o, { regime: "old" })).total };
  }
  // Section 25F(b): fifteen days' average pay for every completed year of continuous service or any part over six months.
  function years(y) { var w = Math.floor(y); return w + (y - w > 0.5 ? 1 : 0); }

  function calc(v) {
    var amt = v.amt > 0 ? v.amt : 0;
    if (!amt) return { empty: true, emptySub: "Enter the retrenchment compensation you received.", n: { exempt: 0, taxable: 0 } };
    var why = v.why || "retr", sch = !!v.sch, no = [];
    if (!v.wk) no.push(["Not a workman", "Section 19(2)(d): \"workman\" has the meaning in the Industrial Disputes Act, 1947. Compensation " +
      "to others is profits in lieu of salary (section 18(1)(a)), fully taxed."]);
    if (why === "xfer" && !v.xc) no.push(["Transfer that keeps your service", "Section 19(2)(c)(ii): on a transfer, compensation counts as " +
      "retrenchment only if service was interrupted, the terms got worse, or the new employer is not liable to treat service as continuous."]);

    var yc = years(v.yrs || 0), f25 = v.f25 > 0 ? v.f25 : 0, f25how = "As you entered it";
    if (!f25 && !sch) {
      if (!(v.pay > 0) || !(yc > 0)) return { empty: true, emptySub: "Enter the section 25F(b) amount, or your average monthly pay and years of service.", n: { exempt: 0, taxable: 0 } };
      f25 = Math.round(v.pay / 2 * yc); f25how = "Half of " + M(v.pay) + " × " + yc + " years counted";
    }
    if (!(v.lim > 0) && !sch) return { empty: true, emptySub: "Enter the limit notified by the Central Government.", n: { exempt: 0, taxable: 0 } };
    var lim = Math.max(v.lim || 0, FLOOR);

    var exempt = no.length ? 0 : sch ? amt : Math.min(amt, f25, lim), taxable = amt - exempt;
    var low = no.length ? "" : sch ? "an approved scheme" : exempt === amt ? "what you received" : exempt === f25 ? "the section 25F(b) amount" : "the notified limit";
    var base = taxes(v, 0), withT = taxes(v, taxable), full = taxes(v, amt);
    var r73 = (v.yrs || 0) >= 3 && (v.unex || 0) >= 3;
    var n = { exempt: exempt, taxable: taxable, ok: no.length ? 0 : 1, f25: sch ? 0 : f25, lim: sch ? 0 : lim, yc: yc, r73: r73 ? 1 : 0,
      taxNew: withT.nw - base.nw, taxOld: withT.old - base.old, saveNew: full.nw - withT.nw, saveOld: full.old - withT.old,
      totNew: withT.nw, totOld: withT.old };

    function list(xs) { return "<ul class=\"sepc-r\">" + xs.map(function (x) { return "<li><b>" + x[0] + "</b>: " + x[1] + "</li>"; }).join("") + "</ul>"; }
    var html = no.length ? "<p><b>Why it is not exempt</b></p>" + list(no) : "";
    if (why === "close" && !no.length) html += "<p>Compensation paid when the undertaking closes down counts as paid at retrenchment (section 19(2)(c)(i)).</p>";
    if (taxable) html += "<p>" + (r73 ? "With at least three years of continuous service and three years of the term left, rule 73 Table Sl. No. 4 " +
      "can give relief under section 157 on the taxable " + M(taxable) + "." : "Relief under section 157 (rule 73 Table Sl. No. 4) needs at least three " +
      "years of continuous service and at least three years of the term left; on your figures it does not apply.") + "</p>";

    var work = [["Compensation received", "", amt]];
    if (sch) work.push(["Approved scheme", "Section 19(1) Table Sl. No. 11: all of it", amt]);
    else work.push(["Section 25F(b) amount", f25how, f25], ["Notified limit", (v.lim || 0) < FLOOR ? "Raised to the floor in the Act" : "As you entered it", lim]);
    work.push(["Exempt", no.length ? "Not retrenchment compensation" : "The least: " + low, exempt], ["Taxable", "Profits in lieu of salary, added to your salary", taxable],
      ["Tax on it, new regime", "Your tax with it less without it", n.taxNew], ["Tax on it, old regime", "Your tax with it less without it", n.taxOld]);

    var nx = [];
    if (taxable && r73) nx.push(["retirement-lumpsum-relief-calculator", "Work out the section 157 relief on the taxable part"]);
    nx.push(["vrs-exemption-calculator", "Took voluntary retirement instead? VRS exemption"],
      ["full-and-final-settlement-calculator", "Gratuity, leave and the rest of your settlement"]);
    return {
      verdict: no.length ? "Not exempt: <em>" + M(amt) + "</em> taxable" : "Exempt <em>" + M(exempt) + "</em>, taxable " + M(taxable),
      sub: "Tax on the taxable part: " + M(n.taxNew) + " in the new regime, " + M(n.taxOld) + " in the old." +
        (exempt ? " The exemption saves " + M(n.saveNew) + " (new) or " + M(n.saveOld) + " (old)." : ""),
      html: html,
      rows: [["Compensation", amt], ["Exempt", exempt], ["Taxable", taxable], ["Tax on it, new regime", n.taxNew], ["Tax on it, old regime", n.taxOld],
        ["Your total tax, new regime", n.totNew], ["Your total tax, old regime", n.totOld]],
      work: work,
      notes: ["The exempt part applies in both regimes (section 202(2)(a) does not remove it).",
        "The notified limit is the figure you typed: check the current notification. Section 25F(b) is worked as half a month's pay a year; your employer's figure wins.",
        "Notice pay, leave encashment and gratuity are not part of retrenchment compensation."],
      hint: "Information, not advice. Section 19(1) Table Sl. No. 10 and 11 of the Income-tax Act, 2025. Nothing you enter leaves this browser.",
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: n,
      text: "Retrenchment compensation " + M(amt) + ": exempt " + M(exempt) + ", taxable " + M(taxable) + "; tax on it new " + M(n.taxNew) + ", old " + M(n.taxOld) + ".",
      csv: [["Item", "Amount"], ["Compensation", amt], ["Exempt", exempt], ["Taxable", taxable], ["Tax on it new", n.taxNew], ["Tax on it old", n.taxOld]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

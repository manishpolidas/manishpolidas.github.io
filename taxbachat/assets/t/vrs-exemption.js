/* VRS exemption calculator (tools/separation_comp.py has the quotes). Income-tax Act, 2025: section 19(1) Table Sl.
   No. 12 (page 43): minimum of the compensation received and the fixed cap below; 19(2)(e) (page 45): scheme
   guidelines, once only, none after section 157 relief; 19(2)(h) (page 46): the employers; 157(2) (page 187): no relief
   once the deduction is claimed; 202(2)(a) (page 227): kept in the new regime. Rules, 2026, rule 20: ten years of
   service or age forty (not for a public sector company's separation scheme); amount not above "either A or B",
   A = 3 x N x S, B = M x S. Tax through TB.tax.compute in both regimes. */
(function () {
  var T = TB.T, M = T.money, SLUG = "vrs-exemption-calculator";
  var CAP = 500000; // section 19(1) Table Sl. No. 12, column C (b)
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var OK_EMP = { co: 1, psu: 1, auth: 1, local: 1, coop: 1, univ: 1, govt: 1, inst: 1 };

  function taxes(v, add) {
    var o = { year: TB.year(), age: v.age || 0, salary: (v.sal || 0) + Math.max(0, add), other: v.oth || 0, dedOld: v.ded || 0, dedNew: 0 };
    return { nw: TB.tax.compute(Object.assign({}, o, { regime: "new" })).total, old: TB.tax.compute(Object.assign({}, o, { regime: "old" })).total };
  }

  function calc(v) {
    var amt = v.amt > 0 ? v.amt : 0;
    if (!amt) return { empty: true, emptySub: "Enter the compensation you received under the scheme.", n: { exempt: 0, taxable: 0 } };
    var g = v._given || {}, emp = v.emp || "co", yrs = v.yrs || 0, rage = v.rage || 0, S = v.pay || 0, mleft = v.mleft || 0;
    var no = [], warn = [];
    if (!OK_EMP[emp]) no.push(["Employer not covered", "Section 19(2)(h) lists companies, public sector companies, authorities, local " +
      "authorities, co-operative societies, Universities, IITs, the Central and State Governments and notified institutions."]);
    if (!v.cond) no.push(["Scheme not as rule 20 requires", "Rule 20(2) of the Income-tax Rules, 2026: open to all staff except directors, " +
      "a cut in overall strength, the vacancy not filled, no re-employment in the same group."]);
    if (emp !== "psu" && g.yrs && g.rage && yrs < 10 && rage < 40) no.push(["Under ten years of service and under forty",
      "Rule 20(2)(i): the scheme applies to an employee with ten years of service or forty years of age (not needed for a public " +
      "sector company's voluntary separation scheme, rule 20(3))."]);
    if (v.prior) no.push(["Claimed before", "Section 19(2)(e)(ii): once the deduction is allowed for any tax year, it is not allowed for another."]);
    if (v.rel) no.push(["Section 157 relief allowed on it", "Section 19(2)(e)(iii): an amount on which section 157 relief was allowed is " +
      "not allowed as this deduction."]);
    if (emp === "govt") warn.push("Section 19(2)(h)(viii) names the Central and State Governments; rule 20(1) does not list them. Check with your office.");

    var A = 0, B = 0, abNote = "";
    if (S > 0 && yrs > 0) {
      A = 3 * Math.floor(yrs) * S; B = mleft > 0 ? mleft * S : 0;
      var hi = Math.max(A, B), lo = B > 0 ? Math.min(A, B) : A;
      if (amt > hi) no.push(["More than rule 20(2)(vi) allows", "The payment " + M(amt) + " is above both A (" + M(A) + ") and B (" + M(B) + ")."]);
      else if (amt > lo) abNote = "The payment is above " + (A < B ? "A" : "B") + " but not above " + (A < B ? "B" : "A") +
        ". Rule 20(2)(vi) says \"either A or B\" without saying which; check with your employer that the scheme meets it.";
    } else abNote = "Enter your years of service and monthly salary to check rule 20(2)(vi).";
    if (abNote) warn.push(abNote);

    var exempt = no.length ? 0 : Math.min(amt, CAP), taxable = amt - exempt;
    var base = taxes(v, 0), withT = taxes(v, taxable), full = taxes(v, amt);
    var n = { exempt: exempt, taxable: taxable, ok: no.length ? 0 : 1, A: A, B: B,
      taxNew: withT.nw - base.nw, taxOld: withT.old - base.old, saveNew: full.nw - withT.nw, saveOld: full.old - withT.old,
      totNew: withT.nw, totOld: withT.old };

    function list(xs) { return "<ul class=\"sepc-r\">" + xs.map(function (x) { return "<li><b>" + x[0] + "</b>: " + x[1] + "</li>"; }).join("") + "</ul>"; }
    var html = no.length ? "<p><b>Why it is not exempt</b></p>" + list(no) : "";
    html += "<p>" + (no.length ? "All of it is taxed as salary." : "Claiming the exemption rules out relief under section 157 (old 89) on this " +
      "payment for this and every other year (section 157(2)), and it can be claimed only once.") + "</p>";

    var work = [["Compensation received", "Under the scheme", amt],
      ["Fixed limit", "Section 19(1) Table Sl. No. 12", CAP],
      ["Exempt", no.length ? "Conditions not met" : "The lower of the two", exempt],
      ["Taxable", "Added to your salary", taxable]];
    if (A) work.push(["Rule 20(2)(vi) A", "3 × " + Math.floor(yrs) + " years × " + M(S), A]);
    if (B) work.push(["Rule 20(2)(vi) B", mleft + " months × " + M(S), B]);
    work.push(["Tax on it, new regime", "Your tax with it less without it", n.taxNew], ["Tax on it, old regime", "Your tax with it less without it", n.taxOld]);

    var nx = [];
    if (no.length || taxable) nx.push(["retirement-lumpsum-relief-calculator", "Relief under section 157 on the taxable part (only without the exemption)"]);
    nx.push(["retrenchment-compensation-calculator", "Laid off instead? Retrenchment compensation"],
      ["full-and-final-settlement-calculator", "Gratuity, leave and the rest of your settlement"]);
    return {
      verdict: no.length ? "Not exempt: <em>" + M(amt) + "</em> taxable" : "Exempt <em>" + M(exempt) + "</em>, taxable " + M(taxable),
      sub: "Tax on the taxable part: " + M(n.taxNew) + " in the new regime, " + M(n.taxOld) + " in the old." +
        (exempt ? " The exemption saves " + M(n.saveNew) + " (new) or " + M(n.saveOld) + " (old)." : ""),
      html: html,
      rows: [["Compensation", amt], ["Exempt", exempt], ["Taxable", taxable], ["Tax on it, new regime", n.taxNew], ["Tax on it, old regime", n.taxOld],
        ["Your total tax, new regime", n.totNew], ["Your total tax, old regime", n.totOld]],
      work: work,
      notes: warn.concat(["The exempt part applies in both regimes (section 202(2)(a) does not remove it).",
        "Gratuity, leave encashment and pension commuted at the same time have their own exemptions and are not included here."]),
      hint: "Information, not advice. Section 19(1) Table Sl. No. 12 of the Income-tax Act, 2025 and rule 20 of the Income-tax Rules, 2026. Nothing you enter leaves this browser.",
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: n,
      text: "VRS compensation " + M(amt) + ": exempt " + M(exempt) + ", taxable " + M(taxable) + "; tax on it new " + M(n.taxNew) + ", old " + M(n.taxOld) + ".",
      csv: [["Item", "Amount"], ["Compensation", amt], ["Exempt", exempt], ["Taxable", taxable], ["Tax on it new", n.taxNew], ["Tax on it old", n.taxOld]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

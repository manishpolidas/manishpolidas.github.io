/* First-time TDS deductor setup (tools/first_deductor.py). TAN: Income-tax Act, 2025, section 397(1), with the Finance Act, 2026
   exceptions from 1 October 2026. Payer tests: sections 393 and 402(11), (37). Dates: rules 215, 216, 218 and 219. Limits come from the
   page data; whether a salary bears tax comes from TB.tax.compute. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, D = T.data() || {}, CAP = 1e12;
  var pos = function (x) { return x > 0 ? Math.round(x) : 0; };
  var stop = function (s) { return { empty: true, emptySub: s }; };
  var num = function (iso) { return +iso.replace(/-/g, ""); };
  var plus = function (iso, n) { return new Date(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10) + n)).toISOString().slice(0, 10); };
  var monthEnd = function (iso) { return new Date(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7), 0)).toISOString().slice(0, 10); };
  var NAME = { salary: "Salary", prof: "Professional or technical fees", contr: "Contractor", comm: "Commission or brokerage", rent: "Rent", int: "Interest",
    partner: "Payment to a partner", prop: "Property from a resident", nriprop: "Property from a non-resident", nr: "Payment to a non-resident", vda: "Virtual asset" };

  // Due, form and account for one payment. big: the business rows of section 393(1) reach this payer.
  function test(k, a, one, iso, own, big, ind, resident) {
    var over = function (lim) { return a > lim ? "Above the limit of " + M(lim) + " a year" : ""; };
    var under = function (lim) { return "Not above the limit of " + M(lim) + " a year"; };
    var large = function () { // 393(1) Sl. No. 6(ii)
      return a > D.large ? { due: true, pan: true, why: "An individual paying one person more than " + M(D.large) } : { due: false, why: "Not above " + M(D.large) + " to one person, the limit for you" };
    };
    if (k === "salary") {
      var tax = TB.tax.compute({ regime: "new", year: D.fy + "-" + String(D.fy + 1).slice(2), age: 40, resident: true, salary: a }).total;
      return tax > 0 ? { due: true, form: "138", why: "The year’s tax on this pay is about " + M(tax) } : { due: false, why: "No tax on this pay in the new regime, so nothing to deduct" };
    }
    if (k === "nr") return { due: true, form: "144", why: "No lower limit. Only if the sum is taxable in India" };
    if (k === "nriprop") return { due: true, pan: ind && resident && num(iso) >= D.nriTan, form: "144", why: "No lower limit for a non-resident seller" };
    if (k === "prop") return a >= D.prop ? { due: true, pan: true, why: M(D.prop) + " or more" } : { due: false, why: "Below " + M(D.prop) };
    if (k === "vda") {
      var lim = ind && !big ? D.vdaS : D.vda;
      return a > lim ? { due: true, pan: ind && !big, form: "141", why: over(lim) } : { due: false, why: under(lim) };
    }
    if (k === "partner") return a > D.partner ? { due: true, form: "140", why: over(D.partner) } : { due: false, why: under(D.partner) };
    if (k === "rent") {
      var m = one || Math.round(a / 12);
      if (m <= D.rentm) return { due: false, why: "Not above " + M(D.rentm) + " a month" };
      return big ? { due: true, form: "140", why: "Above " + M(D.rentm) + " a month" } : { due: true, pan: true, why: "Above " + M(D.rentm) + " a month, deducted once in the last month" };
    }
    if (k === "int") return !big ? { due: false, why: "The interest rule does not reach you this year" } : a > D.int ? { due: true, form: "140", why: over(D.int) } : { due: false, why: under(D.int) };
    if (!big || (own && k !== "comm")) return large();
    if (k === "contr") return a > D.contr ? { due: true, form: "140", why: over(D.contr) } : one > D.one ? { due: true, form: "140", why: "One bill is above " + M(D.one) } : { due: false, why: "Within " + M(D.one) + " a bill and " + M(D.contr) + " a year" };
    return a > D[k] ? { due: true, form: "140", why: over(D[k]) } : { due: false, why: under(D[k]) };
  }

  function dates(r, iso) {
    var end = monthEnd(iso), y = +iso.slice(0, 4), m = +iso.slice(5, 7), q;
    r.dep = r.f141 ? plus(end, 30) : m === 3 ? y + "-04-30" : plus(end, 7);
    q = m === 3 || m < 3 ? y + "-05-31" : m < 7 ? y + "-07-31" : m < 10 ? y + "-10-31" : (y + 1) + "-01-31";
    r.st = r.f141 ? r.dep : q;
    r.cert = r.form === "138" ? (D.fy + 1) + "-06-15" : plus(r.st, 15);
    r.cf = r.form === "138" ? "130" : r.f141 ? "132" : "131";
  }

  P.add("first-time-tds-deductor-setup", {
    calc: function (v) {
      var ind = v.who !== "ent", to = pos(v.to), resident = v.res !== "no", bad = "", list = [];
      var big = !ind || (v.act === "biz" && to > D.biz) || (v.act === "pro" && to > D.pro);
      T.list(v, "p").forEach(function (r, i) {
        var a = pos(r.pa), one = pos(r.po), iso = r.pd, k = NAME[r.pk] ? r.pk : "prof", n = "payment " + (i + 1);
        if (!a && !one) return;
        if (!a) bad = bad || "Enter the year’s total for " + n + ".";
        else if (a > CAP || one > CAP) bad = bad || "Enter smaller amounts. One of these is too large to work with.";
        else if ((k === "contr" || k === "rent") && one > a) bad = bad || "Enter a yearly total for " + n + " that is at least the single bill or monthly rent.";
        else if (!P.valid(iso)) bad = bad || "Choose the date you first deduct for " + n + ".";
        else if (P.fy(iso) !== D.fy) bad = bad || "Choose a date in tax year " + P.yearName(D.fy) + " for " + n + ".";
        else if (k === "partner" && ind) bad = bad || "Choose “A company, firm, LLP, trust or society” if a firm is paying its partner.";
        else {
          var x = test(k, a, k === "contr" || k === "rent" ? one : 0, iso, r.pp === "yes" && ind, big, ind, resident);
          x.k = k; x.iso = iso; x.one = one; x.own = r.pp === "yes" && ind; x.a = a;
          if (x.pan) x.form = "141";
          x.f141 = x.form === "141";
          if (x.due) dates(x, iso);
          list.push(x);
        }
      });
      if (bad) return stop(bad);
      if (!list.length) return stop("Enter a payment you are about to make, with its amount and date.");
      if (ind && v.act !== "none" && v.act && !to) return stop("Enter last year’s sales or receipts. Choose “No business or profession, or it is new” if there were none.");

      var due = list.filter(function (x) { return x.due; }), tan = due.filter(function (x) { return !x.pan; }), pan = due.filter(function (x) { return x.pan; });
      var has = v.tan === "yes", notes = [], hint = [], todo = [], first = "", last = "";
      tan.forEach(function (x) { if (!first || x.iso < first) first = x.iso; });
      if (first) last = plus(monthEnd(first), 30);
      var verdict = tan.length ? (has ? "<em>Use your TAN</em> for this TDS" : "Yes, <em>you need a TAN</em>") : due.length ? "<em>No TAN needed</em>: your PAN is enough" : "<em>No TDS to deduct</em> on what you listed";
      var sub = tan.length ? "It covers " + tan.length + " of the " + list.length + " payment" + (list.length > 1 ? "s" : "") + " listed." + (pan.length ? " The other TDS goes through Form 141 with your PAN." : "") + (has ? "" : " Apply in Form 135 before " + P.day(first) + ", when you first deduct.")
        : due.length ? "Pay and report the TDS together in Form 141, within 30 days from the end of the month." : "So no TAN is needed for these. Check again if the amounts grow.";
      if (tan.length && !has) hint.push("<b>Already deducted without a TAN?</b> Apply by " + P.day(last) + ", which is 30 days from the end of that month.");
      if (tan.length) {
        if (!has) todo.push("Apply for a TAN in Form 135, then register it on the e-filing portal.");
        todo.push("Quote the TAN on every challan, statement and certificate.");
      }
      if (due.length) todo.push("Collect each payee’s PAN before you pay. Without it the rate is usually higher.");
      if (pan.length) todo.push("For the PAN payments, fill in Form 141 on the e-filing portal. Use a separate one for each deal and check the payee’s PAN.");
      if (due.length) todo.push("Put the deposit dates below in your calendar. Late payment brings interest.");
      else todo.push("Keep a running total for each person, so you notice when a limit is crossed.");

      var has1 = function (f) { return list.some(f); };
      if (ind) notes.push(big ? "Last year’s " + (v.act === "pro" ? "receipts were above " + M(D.pro) : "sales were above " + M(D.biz)) + ", so the business TDS rules apply to you this year." : "Last year’s sales or receipts were not above the line, so only the rules for individuals, salary and non-residents reach you.");
      else notes.push("A company, firm, LLP, trust or society follows the business TDS rules from its first year, whatever its turnover.");
      if (has1(function (x) { return x.k === "salary"; })) notes.push("Salary is tested in the new regime with this pay alone. Other income or the old regime can change it, so ask the employee for a declaration.");
      if (has1(function (x) { return x.k === "rent" && !x.one; })) notes.push("No monthly rent was entered, so a twelfth of the yearly total is tested.");
      if (has1(function (x) { return x.k === "contr" && !x.one && !x.due && big && !x.own; })) notes.push("A single contractor bill above " + M(D.one) + " also brings TDS. Add the largest bill to test it.");
      if (has1(function (x) { return x.k === "nr"; })) notes.push("For a non-resident, the rate and whether the sum is taxable here depend on the payment and any tax treaty. The bank may also ask for Form 145. Ask a chartered accountant before the first payment.");
      if (has1(function (x) { return x.k === "nriprop" && x.pan; })) notes.push("The PAN route for a non-resident’s property began on 1 October 2026, for resident individuals and HUFs only.");
      if (has1(function (x) { return x.k === "nriprop" && !x.pan && ind && resident; })) notes.push("You deduct on the non-resident’s property before 1 October 2026, when the PAN route began, so a TAN is needed.");
      if (has1(function (x) { return x.k === "vda" && x.due && !x.pan; })) notes.push("The rules name Form 141 for virtual assets without separating businesses, though a business still needs a TAN. Check the portal’s current form. An exchange often deducts for you.");
      if (has1(function (x) { return x.own && big && x.due && x.pan; })) notes.push("A large personal payment by someone with a large business is treated here as an individual’s payment. The Act’s wording is not fully clear on this, so check before you pay.");
      if (due.length) notes.push("Dates are as in the rules first notified in March 2026. If a date is a holiday or the rules have changed, check the portal.");

      var head = ["Payment", "TDS?", "Account", "Deposit by", "Statement", "Certificate"];
      var trows = list.map(function (x) {
        var nm = NAME[x.k] + ", " + M(x.a);
        return { cells: x.due ? [nm, "Yes. " + x.why, x.pan ? "PAN" : "TAN", P.day(x.dep), "Form " + x.form + " by " + P.day(x.st), "Form " + x.cf + " by " + P.day(x.cert)] : [nm, "No. " + x.why, "None", "None", "None", "None"] };
      });
      var rows = [["Payments listed", String(list.length)], ["TDS applies to", String(due.length)], ["Through a TAN", String(tan.length)], ["Through your PAN", String(pan.length)]];
      if (tan.length && !has) rows.push(["First deduction that needs the TAN", P.day(first)]);
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: trows }, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { due: due.length, tan: tan.length, pan: pan.length, big: big ? 1 : 0, last: last ? num(last) : 0, dep: due.length ? num(due[0].dep) : 0, st: due.length ? num(due[0].st) : 0, cert: due.length ? num(due[0].cert) : 0, form: due.length ? +due[0].form : 0 },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: [["Item", "Value"]].concat(rows, [head], trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();

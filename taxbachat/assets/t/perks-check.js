/* Employer perks tax checker: gifts, employer loans, meals, children's education and hostel allowances and phone bills
   against the limits on this site, the taxable perk and the extra tax through TB.tax. */
(function () {
  var T = TB.T, M = T.money, R = Math.round;
  var GIFT = 15000, LOAN = 200000, MEAL = 200, EDU = 3000, HOST = 9000, KIDS = 2;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  // round-96 F31: perks with a page of their own (o_*, the taxable value typed in) and a laptop or phone lent for use.
  // English on every language version. Nothing typed or ticked: the result is what it always was.
  var EN = function (s) { return '<span lang="en-IN">' + s + "</span>"; };
  var OTHER = [["car", "Company car"], ["house", "House or flat"], ["buy", "Bought or borrowed company goods"], ["bills", "Home help, club or card"],
    ["trip", "Holiday or tour"], ["school", "Free school"], ["med", "Medical bill"], ["ride", "Free travel"]];

  // Show the boxes of a tapped perk only. A box that already holds a figure (a link, a saved visit) ticks its own perk.
  var stash = {};
  var each = function (fn) { [].forEach.call(document.querySelectorAll("#tf .pk-g"), function (g) { fn(g, document.getElementById("pk_" + g.getAttribute("data-pk"))); }); };
  var boxes = function (g) { return [].slice.call(g.querySelectorAll("input[id],select[id]")); };
  var filled = function (el) { return el.type === "checkbox" ? el.checked : el.tagName !== "SELECT" && !/^[\s0,.₹]*$/.test(el.value); };
  function show() {
    each(function (g, c) {
      if (!c.checked && boxes(g).some(filled)) c.checked = true;
      g.hidden = !c.checked;
    });
  }
  // Untapping a perk takes its figures out of the total; tapping it again brings them back.
  each(function (g, c) {
    c.addEventListener("input", function () {
      if (c.checked) boxes(g).forEach(function (el) {
        var x = stash[el.id]; if (x === undefined) return;
        if (el.type === "checkbox") el.checked = x; else el.value = x;
      });
      else boxes(g).forEach(function (el) {
        if (el.type === "checkbox") { stash[el.id] = el.checked; el.checked = false; }
        else if (el.tagName !== "SELECT") { stash[el.id] = el.value; el.value = ""; }
      });
    });
  });

  TB.tool({
    render: show,
    reset: function () { stash = {}; },
    calc: function (v) {
      var old = v.regime === "old";
      var gifts = Math.max(0, v.gifts || 0), cash = Math.max(0, v.cash || 0);
      var meals = Math.max(0, v.meals || 0), mealv = Math.max(0, v.mealv || 0);
      var edu = Math.max(0, v.edu || 0), kids = Math.max(0, Math.floor(v.kids || 0));
      var host = Math.max(0, v.host || 0), hkids = Math.max(0, Math.floor(v.hkids || 0));
      var phone = Math.max(0, v.phone || 0), bench = v.bench || 0;
      var others = OTHER.map(function (o) { return [o[1], Math.max(0, v["o_" + o[0]] || 0)]; }).filter(function (o) { return o[1]; });
      var loans = T.list(v, "ln").map(function (r) {
        return { dis: r.pu === "d", bal: Math.max(0, r.bal || 0), rt: r.rt || 0, mo: r.mo > 0 ? Math.min(12, r.mo) : 12 };
      }).filter(function (r) { return r.bal > 0; });
      var mealTotal = R(meals * 12 * mealv);
      var ordBal = 0, disBal = 0;
      loans.forEach(function (l) { if (l.dis) disBal += l.bal; else ordBal += l.bal; });
      if (!gifts && !cash && !ordBal && !disBal && !mealTotal && !edu && !host && !phone && !others.length && !v.lap)
        return { empty: true, emptySub: "Enter the perks you receive to see what is taxable.", n: { total: 0, extra: 0 } };

      var rows = [], work = [], notes = [], hedge = [];

      // Gifts: under 15,000 tax-free; at 15,000 or more the whole amount is taxed (the entry's wording). Cash always taxed.
      var gT = gifts >= GIFT ? gifts : 0;
      rows.push(["Gifts, vouchers and tokens", "Under " + M(GIFT) + " in the year", M(gifts), M(gifts - gT), gT,
        gifts === 0 ? "None entered" : gT ? "At " + M(GIFT) + " or more the whole amount is taxed" : "Under the limit, so tax-free"]);
      if (cash || gifts === 0) rows.push(["Cash gifts", "None: always taxed", M(cash), M(0), cash, cash ? "Cash is taxed as salary, whatever the size" : "None entered"]);

      // Loans: not a perk at ₹2 lakh or less in total; listed diseases exempt at any size.
      var loanT = 0, loanHedge = false, loanNeedsBench = false;
      if (ordBal > LOAN) {
        loanHedge = true;
        if (!bench) loanNeedsBench = true;
        else loans.forEach(function (l) {
          if (!l.dis) loanT += R(l.bal * Math.max(0, bench - l.rt) / 100 * l.mo / 12);
        });
      }
      if (ordBal || disBal) {
        var why = ordBal <= LOAN ? "Ordinary loans total " + M(ordBal) + ", " + M(LOAN) + " or less: no perk"
          : loanNeedsBench ? "Over " + M(LOAN) + ". Enter the benchmark rate to value it"
          : "Over " + M(LOAN) + ": the interest saved against " + bench + "% is taxed (estimate)";
        if (disBal) why += "; disease loans of " + M(disBal) + " are exempt";
        rows.push(["Loans from your employer", M(LOAN) + " in total; listed diseases any size", M(ordBal + disBal), M(ordBal + disBal - (loanT ? ordBal : 0)), loanT, why]);
      }
      if (loanHedge) hedge.push("loan value");

      // Meals: tax-free up to ₹200 a meal. The entry says anything above is taxed as salary; shown as the excess.
      var perFree = Math.min(mealv, MEAL), mFree = R(meals * 12 * perFree), mT = mealTotal - mFree;
      var mealHedge = mealv > MEAL && meals > 0;
      if (mealTotal) {
        rows.push(["Meals and food-only vouchers", M(MEAL) + " a meal", M(mealTotal), M(mFree), mT,
          mT ? "Above " + M(MEAL) + " a meal: shown as the excess, ask payroll if they tax it in full" : "At or under " + M(MEAL) + " a meal: tax-free"]);
      }
      if (mealHedge) hedge.push("meal excess");

      // Education and hostel allowances: old regime only, up to two children.
      var eCap = EDU * 12 * Math.min(kids, KIDS), eFree = old ? Math.min(edu, eCap) : 0, eT = edu - eFree;
      if (edu) rows.push(["Children's education allowance", old ? M(EDU) + " a month for up to two children: " + M(eCap) + " a year" : "Old regime only", M(edu), M(eFree), eT,
        !old ? "New regime: the whole allowance is taxable" : kids > KIDS ? "Only two children count" : eT ? "Above the limit" : "Within the limit"]);
      var hCap = HOST * 12 * Math.min(hkids, KIDS), hFree = old ? Math.min(host, hCap) : 0, hT = host - hFree;
      if (host) rows.push(["Hostel allowance", old ? M(HOST) + " a month for up to two children: " + M(hCap) + " a year" : "Old regime only", M(host), M(hFree), hT,
        !old ? "New regime: the whole allowance is taxable" : hkids > KIDS ? "Only two children count" : hT ? "Above the limit" : "Within the limit"]);

      // Phone: against bills for official use is not a perk; a flat allowance is salary.
      var pT = v.nobill ? phone : 0;
      if (phone) rows.push(["Phone bills", "Repaid against bills for official use", M(phone), M(phone - pT), pT,
        pT ? "A flat allowance without bills is taxed" : "Repaid against the bills: not a perk. Ask payroll about an internet bill"]);

      if (v.lap) rows.push([EN("Company laptop or phone to use"), EN("No taxable value"), "", "", 0, EN("Rule 15 leaves out the use of a laptop, computer, tablet or mobile phone the company owns")]);
      var oT = 0;
      others.forEach(function (o) { oT += o[1]; rows.push([EN(o[0]), EN("Has its own calculator"), M(o[1]), M(0), o[1], EN("The taxable value you typed")]); });

      var total = gT + cash + loanT + mT + eT + hT + pT + oT;

      var rg = old ? "old" : "new", extra = 0, t0 = null, t1 = null, byRate = false;
      if (v.salary > 0) {
        var o = { regime: rg, year: TB.year() };
        t0 = TB.tax.compute(Object.assign({ salary: v.salary }, o)).total;
        t1 = TB.tax.compute(Object.assign({ salary: v.salary + total }, o)).total;
        extra = Math.max(0, t1 - t0);
      } else if (v.mrate > 0) { extra = R(total * v.mrate / 100); byRate = true; }

      if (loanNeedsBench) notes.push("Your ordinary loans are over " + M(LOAN) + ", so a perk is likely. Enter the benchmark rate (SBI's rate for the same kind of loan on 1 April) to see its value.");
      if (loanHedge) notes.push("The loan perk here is the balance × (benchmark − rate you pay) × months ÷ 12. Payroll may value it month by month: check with your payroll team.");
      if (mealHedge) notes.push("A meal above " + M(MEAL) + ": the rules say the part above is taxed as salary. Check with your payroll team whether they tax the excess or the whole meal.");
      if (gifts >= GIFT) notes.push("Gifts of " + M(GIFT) + " or more in the year: the whole amount is taxed. Check with your payroll team how they count them.");
      if (!v.salary && !v.mrate && total) notes.push("Enter your salary, or your tax rate, to see the extra tax.");
      notes.push("Information, not advice. Your employer's payroll decides how each perk is valued and reported. See the " + a("salary-structure-optimiser", "salary structure optimiser") +
        ", " + a("payslip-checker", "payslip checker") + " and " + a("company-car-perquisite-calculator", "company car perquisite calculator") + ".");

      var verdict = total ? "Taxable perks: <em>" + M(total) + "</em>" : "No taxable perk: <em>" + M(0) + "</em>";
      var sub = total ? (extra ? "That adds about " + M(extra) + " of tax a year." : "Add your salary or tax rate to see the tax it costs.") : "Everything you entered is within the limits.";

      var work2 = [["Gifts and vouchers", gifts >= GIFT ? "At or over " + M(GIFT) + ": all taxed" : "Under " + M(GIFT) + ": tax-free", gT],
        ["Cash gifts", "Always taxed", cash], ["Employer loans", ordBal > LOAN ? "Interest saved over the benchmark" : "At or under " + M(LOAN) + ", or a listed disease: no perk", loanT],
        ["Meals", "Above " + M(MEAL) + " a meal", mT], ["Education allowance", old ? "Over the limit for two children" : "New regime: all taxable", eT],
        ["Hostel allowance", old ? "Over the limit for two children" : "New regime: all taxable", hT], ["Phone bills", "Flat allowance without bills", pT]].concat(others.map(function (o) { return [EN(o[0]), EN("The taxable value you typed"), o[1]]; }), [
        ["Total taxable perks", "", total]]);
      if (t0 !== null) work2.push(["Your tax without the perks", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with them", "", t1]);
      work2.push(["Extra tax", byRate ? "Total × your rate" : "The difference", extra]);

      return {
        verdict: verdict, sub: sub,
        table: { head: ["Item", "Limit", "Yours", "Tax-free", "Taxable perk", "Why"],
          rows: rows.map(function (r) { return { cls: r[4] > 0 ? "hi" : "", cells: [r[0], r[1], r[2], r[3], r[4], r[5]] }; }),
          foot: ["Total", "", "", "", total, ""] },
        rows: [["Total taxable perks", total], ["Extra tax", extra]],
        work: work2.filter(function (w) { return w[2] || w[0] === "Total taxable perks" || w[0] === "Extra tax"; }),
        notes: notes,
        hint: "Information, not advice. Check each figure with your payroll team.",
        n: { total: total, extra: extra, gifts: gT, cash: cash, loan: loanT, loanHedge: loanHedge, loanNeedsBench: loanNeedsBench, meals: mT, mealHedge: mealHedge,
          edu: eT, eduFree: eFree, hostel: hT, hostelFree: hFree, phone: pT, others: oT, loanBal: ordBal, hedge: hedge.length > 0, taxWith: t1 || 0, taxWithout: t0 || 0 },
        share: total ? "My employer perks add " + M(total) + " to my taxable income." : "My employer perks are within the tax-free limits.",
        text: "Taxable perks " + M(total) + "; extra tax " + M(extra) + ".",
        csv: [["Item", "Limit", "Yours", "Tax-free", "Taxable perk"]].concat(rows.map(function (r) { return [T.strip(r[0]), T.strip(r[1]), T.strip(r[2]), T.strip(r[3]), r[4]]; }),
          [["Total", "", "", "", total], ["Extra tax", "", "", "", extra]])
      };
    }
  });
})();

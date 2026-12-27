/* Household budget planner: money in, needs, wants and saving for a month; what is left or short; each group's share
   of income against the visitor's own split; and a check on fixed costs against a mark the visitor sets.
   Every field is marked data-noshare (tools/household_budget.py), so nothing typed goes into a link. The figures are
   kept by tools.js in this browser only (tb-t-household-budget-planner); the Clear button on the page removes them. */
(function () {
  var TB = window.TB, T = TB.T, SLUG = "household-budget-planner";
  var money = T.money;

  // [id, name, fixed: hard to change this month]
  var NEEDS = [["b_rent", "Rent or home loan EMI", 1], ["b_emi", "Other EMIs", 1], ["b_fees", "School and tuition fees", 1],
    ["b_ins", "Insurance", 1], ["b_year", "Once-a-year bills, a month’s share", 1], ["b_food", "Food and groceries"],
    ["b_util", "Electricity, water, gas, phone"], ["b_trav", "Travel and fuel"], ["b_med", "Medicines and doctor"],
    ["b_fam", "Money sent to family"], ["b_need", "Other needs"]];
  var WANTS = [["b_eat", "Eating out and ordering in"], ["b_shop", "Shopping"], ["b_fun", "Outings, films and subscriptions"],
    ["b_want", "Other wants"]];
  var SAVE = [["b_sip", "SIP, RD, PPF and other saving"], ["b_ef", "Emergency money"]];

  function calc(v) {
    var g = v._given || {};
    function amt(k) { return Math.max(0, +v[k] || 0); }
    function lines(list) {
      return list.map(function (x) { return { name: x[1], a: x[0] === "b_year" ? amt(x[0]) / 12 : amt(x[0]), fixed: !!x[2] }; })
        .filter(function (x) { return x.a > 0; });
    }
    function sum(a) { return a.reduce(function (s, x) { return s + x.a; }, 0); }
    var inc = amt("b_inc") + amt("b_inc2") + amt("b_inc3");
    var N = lines(NEEDS), W = lines(WANTS), S = lines(SAVE);
    var needs = sum(N), wants = sum(W), saved = sum(S), spend = needs + wants;
    if (!inc && !g.b_inc && !g.b_inc2 && !g.b_inc3) return { empty: true, emptySub: "Enter the money that comes home in a month. No income right now? Enter 0." };
    if (!spend && !saved) return { empty: true, emptySub: "Enter what you spend in a month, starting with rent and food. A rough guess is fine." };

    var left = Math.round(inc - spend - saved), room = inc - spend, fixed = sum(N.filter(function (x) { return x.fixed; }));
    function share(x) { return inc > 0 ? Math.round(x / inc * 1000) / 10 : null; }
    function pc(x) { return x + "%"; }

    var verdict, sub, hints = [], notes = [];
    var top = W.slice().sort(function (a, b) { return b.a - a.a; }).slice(0, 2);
    var ideas = top.length ? "If you want somewhere to start, your largest wants are " + top.map(function (x) { return x.name.toLowerCase() + " (" + money(x.a) + ")"; }).join(" and ") + ". A small change in one line is enough to begin with."
      : "None of this is a want, so cutting back may not be the answer. Check for income you left out, or ask your lender whether an EMI can be lowered.";
    if (!inc) {
      verdict = "Your home needs <em>" + money(spend) + "</em> to run for a month";
      sub = "There is no income in this plan yet, so this is what savings or help would have to cover" + (saved ? ", before the " + money(saved) + " you would like to save" : "") + ".";
    } else if (left > 0) {
      verdict = "You have <em>" + money(left) + "</em> left over each month";
      sub = "That is after " + money(needs) + " of needs, " + money(wants) + " of wants and " + money(saved) + " of saving, from " + money(inc) + " coming in.";
      hints.push("<b>Give the leftover a job.</b> Some people move it to a separate account on payday, so it is still there at the end of the month. Left where it is, it counts as saving in the table only if you don’t spend it.");
    } else if (left === 0) {
      verdict = "Your budget balances: <em>every rupee has a place</em>";
      sub = money(inc) + " comes in, and the same amount goes to needs, wants and saving.";
    } else if (room >= 0) {
      verdict = "Your spending fits, but your saving plan is <em>" + money(-left) + "</em> a month too big";
      sub = "After needs and wants there is room to save " + money(room) + ". You have planned " + money(saved) + ".";
      hints.push((Math.round(room) ? "<b>You can start smaller.</b> Saving " + money(room) + " a month and raising it later works too. "
        : "<b>Needs and wants use all of it this month.</b> Saving can wait until there is some room. ") + (top.length ? ideas : ""));
    } else {
      verdict = "You are short by <em>" + money(-left) + "</em> each month";
      sub = "Needs and wants come to " + money(spend) + (saved ? ", saving to " + money(saved) : "") + ", and " + money(inc) + " comes in.";
      hints.push("<b>Now you know the size of the gap.</b> " + ideas);
    }

    // Fixed costs against the visitor's own mark.
    var mark = +v.b_mark > 0 ? +v.b_mark : 0, warn = !!(inc && mark && fixed / inc * 100 > mark + 1e-9);
    if (warn) hints.push("<b>Fixed costs are " + pc(share(fixed)) + " of your income, above your mark of " + pc(mark) + ".</b> Rent, EMIs, fees and insurance are hard to change quickly, so a surprise bill has less room. It may be worth a look before taking on a new EMI, or when the rent or a loan comes up for renewal.");

    // The visitor's own split. Saving counts what is really left after spending: planned saving plus the leftover.
    var pn = +v.b_pn || 0, pw = +v.b_pw || 0, ps = +v.b_ps || 0, tot = Math.round((pn + pw + ps) * 100) / 100;
    var plan = inc > 0 && Math.abs(tot - 100) < 0.01, real = Math.max(0, room);
    if (inc > 0 && !plan && tot > 0) hints.push("<b>Your three plan shares add up to " + pc(tot) + ".</b> Change them to make 100% and the table will compare them with what you do now.");
    function gap(now, p, saving) {
      var d = Math.round(now - inc * p / 100);
      return !d ? "On plan" : money(Math.abs(d)) + (saving ? (d > 0 ? " more" : " less") : (d > 0 ? " over" : " under"));
    }
    function row(name, now, p, saving) {
      var r = [name, money(now) + " (" + pc(share(now)) + ")"];
      if (plan) r.push(money(inc * p / 100) + " (" + pc(p) + ")", gap(now, p, saving));
      return r;
    }
    var table = inc > 0 ? {
      head: plan ? ["Group", "Now", "Your plan", "Difference"] : ["Group", "Now"],
      rows: [row("Needs", needs, pn), row("Wants", wants, pw), row("Saving, with what is left", real, ps, true)]
    } : null;

    // The biggest lines, then the month's plan with a blank column to fill in by hand.
    var big = N.concat(W).sort(function (a, b) { return b.a - a.a; }).slice(0, 5);
    var html = big.length ? "<h3>Where most of it goes</h3>" + T.bars(big.map(function (x) { return [x.name, x.a, x.a / big[0].a, "acc"]; })) : "";
    var sheet = [];
    [["Needs", N], ["Wants", W], ["Saving", S]].forEach(function (b) {
      if (b[1].length) sheet.push({ cls: "hi", cells: [b[0], sum(b[1]), ""] });
      b[1].forEach(function (x) { sheet.push([x.name, x.a, ""]); });
    });
    html += "<h3>Your plan for the month</h3><p class=\"small\">Print this and fill in the last column as you go.</p>" + T.table({ head: ["Item", "Plan", "Spent"], rows: sheet, cls: "hb-t" });

    if (amt("b_year")) notes.push("Once-a-year bills of " + money(amt("b_year")) + " are spread over 12 months.");
    notes.push("Fixed costs are rent or home loan EMI, other EMIs, fees, insurance and once-a-year bills.");
    if (plan) notes.push("The " + pn + "/" + pw + "/" + ps + " split and the " + (mark ? pc(mark) + " mark" : "mark") + " are yours to change. No split is right for every home.");

    var work = [["Money in", "Take-home pay and other income", inc], ["Needs", "Needs, with once-a-year bills ÷ 12", needs], ["Wants", "", wants],
      ["Saving planned", "", saved], [left < 0 ? "Short by" : "Left over", "Money in − needs − wants − saving", Math.abs(left)]];
    if (inc) work.push(["Fixed costs as a share", money(fixed) + " ÷ " + money(inc), pc(share(fixed))]);
    var csv = [["Item", "Plan a month", "Spent"], ["Money in", Math.round(inc), ""]];
    [["Needs", N], ["Wants", W], ["Saving", S]].forEach(function (b) { b[1].forEach(function (x) { csv.push([b[0] + ": " + x.name, Math.round(x.a), ""]); }); });
    csv.push([left < 0 ? "Short by" : "Left over", Math.abs(left), ""]);

    return {
      verdict: verdict, sub: sub,
      rows: [["Money in", inc], ["Needs", needs], ["Wants", wants], ["Saving planned", saved], [left < 0 ? "Short by" : "Left over", Math.abs(left)],
        ["Fixed costs", money(fixed) + (inc ? " (" + pc(share(fixed)) + " of income)" : "")]],
      table: table, html: html, hint: hints.map(function (h) { return "<p>" + h + "</p>"; }).join(""), work: work, notes: notes, csv: csv,
      share: "I made a monthly household budget. It works in your browser and nothing is uploaded.",   // never the figures
      n: { inc: Math.round(inc), needs: Math.round(needs), wants: Math.round(wants), saved: Math.round(saved), left: left, room: Math.round(room),
        fixed: Math.round(fixed), pNeed: share(needs), pWant: share(wants), pSave: share(real), pFixed: share(fixed), warn: warn, plan: plan }
    };
  }

  // The Clear button does what "Start again" does (empties the form and removes the saved copy) and says so.
  function init() {
    var b = document.getElementById("hb-clear"), msg = document.getElementById("hb-msg"), reset = document.getElementById("treset");
    if (!b || !reset) return;
    b.addEventListener("click", function (e) {
      e.preventDefault();
      reset.click();
      var gone = false, scen = false;
      try { gone = localStorage.getItem("tb-t-" + SLUG) == null; } catch (x) { gone = true; }
      try { var sc = JSON.parse(localStorage.getItem("tb-scenarios") || "null") || []; scen = (Array.isArray(sc) ? sc : sc.list || []).some(function (s) { return s && s.slug === SLUG; }); } catch (x) {}
      msg.textContent = (gone ? "Cleared. Your budget is no longer saved in this browser." : "The form is empty, but this browser did not let us remove the saved copy.") +
        (scen ? " Budgets you saved by name as scenarios are still on the My TaxBachat page, where you can delete them." : "");
    });
    b.form.addEventListener("input", function () { msg.textContent = ""; });
  }

  TB.tool({ calc: calc, init: init });
})();

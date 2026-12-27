/* Hook of new-baby-path (tools/new_baby_path.py): the baby's age, and what to save a month for the goal typed in. The saving is
   worked out by the education cost planner itself (t/plx-edu.js, with that page's own default growth and return). */
(function () {
  var M = TB.T.money;
  (TB.path = TB.path || {})["new-baby-path"] = function (v, U, D, today) {
    var d = U.num(v.born) - U.num(today), born = d <= 0;
    if (d > 300) return { empty: true, emptySub: "Check the date: it is more than ten months away." };
    if (today >= U.addMonths(v.born, 36)) return { empty: true, emptySub: "Check the date: this list is for a baby under three." };
    var age = born ? +today.slice(0, 4) - +v.born.slice(0, 4) - (today.slice(5) < v.born.slice(5) ? 1 : 0) : 0;
    var cost = Math.max(0, v.goal || 0), inc = Math.max(0, v.inc || 0), kind = v.kind === "school" ? "school" : "ug", g = null;
    if (cost) g = TB.calc["education-cost-planner"]({ age: age, course: kind, cost: cost, save: 0, _given: { age: true, cost: true } }).n;
    var m = g ? g.monthly : 0;
    var o = {
      vals: { here: born, age: String(age), course: kind, cost: cost, leaveIso: born ? U.add(v.born, 7) : U.add(v.born, -30) },
      n: { age: age, monthly: m, future: g ? g.future : 0, share: m && inc ? Math.round(m / inc * 1000) / 10 : null }
    };
    if (!g) { o.sub = "Add what school or college would cost today to see how much to put aside each month."; return o; }
    o.verdict = "Put aside about <em>" + M(m) + "</em> a month for " + (kind === "school" ? "school" : "college");
    o.sub = "Starting now, that should pay for " + (kind === "school" ? "school from age 5" : "a degree from age 18") + ". If it is too much today, start with less and raise it each year.";
    o.rows = [["Cost at today’s prices", cost], ["Likely cost by then", g.future], ["To put aside each month", m], inc ? ["As a share of your take-home pay", Math.round(m / inc * 1000) / 10 + "%"] : null];
    o.hint = inc && m > inc ? "<b>This is more than your take-home pay.</b> Try a smaller goal, or plan for part of it and use an education loan for the rest." : "";
    o.notes = ["This assumes fees rise 8% a year and your savings grow 8% a year, before tax. Both are guesses, not promises. Change them on the education cost planner."];
    return o;
  };
})();

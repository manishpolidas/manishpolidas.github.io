/* Unspent NGO income planner (tools/ngo_unspent.py). Income-tax Act, 2025, sections 336, 337, 341(5) to (7) and 342; rules 184 to 186. The 85%, the
   30% on specified income, the five years and the return due dates come from the page data. No other tax is worked out. */
(function () {
  var T = TB.T, M = T.money, SLUG = "accumulate-unspent-ngo-income", D = T.data() || {};
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function words(s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); }
  function good(s) { var t = Date.parse(s + "T00:00:00Z"); return /^\d{4}-\d{2}-\d{2}$/.test(s || "") && !isNaN(t) && new Date(t).toISOString().slice(0, 10) === s; }
  function yr(y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); }
  function pos(x) { x = +x; return x > 0 && isFinite(x) ? Math.round(x) : 0; }
  function end(y) { return (y + 1) + "-03-31"; }   // last day of tax year y
  function tax(x) { return Math.round(x * D.rate / 100); }

  // Money set apart in an earlier year: what is left, and what happens to it.
  function earlier(v, today) {
    var amt = pos(v.old); if (!amt) return null;
    var left = Math.max(0, amt - pos(v.osp)), by = good(v.oend) ? v.oend : "", over = !!by && by < today, say, t = tax(left);
    if (!left) return { rest: 0, tax: 0, over: false, say: "All of it is spent. Keep the bills and the form." };
    if (over) { say = "The period ended on " + words(by) + ". What was unspent then is taxed in the last year of the period."; }
    else if (v.chg === "give") { say = "Do not do this. Money set apart that goes to another registered charity is taxed at " + D.rate + "%."; }
    else if (v.chg === "new") { say = "File Form 110 and wait for the officer’s order in Form 111 before you spend. Spending it on a new purpose without leave is taxed at " + D.rate + "%."; }
    else if (v.chg === "shut") { say = "On closing down, the officer may allow the money to go to another registered charity in that year. Apply first."; }
    else { say = by ? "Spend it by " + words(by) + "." : "Add the last day of the period to see your date."; }
    return { rest: left, tax: t, over: over, by: by, say: say };
  }

  function calc(v) {
    var reg = pos(v.reg), today = good(v._today) ? v._today : TB.todayIST(), E = earlier(v, today);
    if (!reg && !E) return { empty: true, emptySub: "Enter your income for the year." };
    var y = parseInt(String(v.ty || "").slice(0, 4), 10); if (!(y >= 2026)) y = 2026;
    var need = Math.round(reg * D.pct / 100), app = pos(v.app), gap = Math.max(0, need - app), how = v.how === "f108" || v.how === "f109" ? v.how : "mix";
    var ry = Math.max(y, parseInt(String(v.ry || "").slice(0, 4), 10) || y + 1), yrs = Math.min(D.max, Math.max(1, parseInt(v.yrs, 10) || D.max));
    var unr = Math.min(pos(v.unr), gap), nxt = Math.min(pos(v.nxt), gap - unr), rest = gap - unr - nxt;
    var a = how === "f109" ? 0 : unr, b = how === "f109" ? 0 : how === "f108" ? gap - unr : nxt, c = gap - a - b;   // 108 not received, 108 next year, 109
    var risk = how === "f108" ? rest : 0;
    var due = (y + 1) + "-" + (D.due[v.ret] || D.due.aud), fd = good(v.fd) ? v.fd : "", late = gap > 0 && fd ? fd > due : false;
    var safe = end(y + yrs - 1), last = end(y + yrs);
    var o = { n: { need: need, gap: gap, f108: a + b, notReceived: a, nextYear: b, f109: c, risk: risk, late: late ? 1 : 0, taxMissed: tax(gap),
      oldLeft: E ? E.rest : 0, oldTax: E ? E.tax : 0 }, notes: [], hint: "", rows: [] }, ev = [];
    var put = function (iso, what, amt) { ev.push({ iso: iso, what: what, amt: amt }); };

    if (!reg) {
      o.verdict = E.rest ? (E.over ? "<em>" + M(E.rest) + "</em> was not spent in time" : "<em>" + M(E.rest) + "</em> set apart is still to be spent") : "<em>Nothing left</em> to spend";
      o.sub = E.say;
    } else if (!gap) {
      o.verdict = "<em>No form needed</em>: you spent 85% or more";
      o.sub = "You had to spend " + M(need) + " and spent " + M(app) + ". What is left can be kept without a form.";
    } else if (late) {
      o.verdict = "<em>Too late</em>: " + M(gap) + " may be taxed as this year’s income";
      o.sub = "The forms were due by " + words(due) + ". The law gives no extra time. Ask a chartered accountant about a request to accept them late.";
    } else {
      o.verdict = a + b && c ? "Put <em>" + M(a + b) + "</em> in Form 108 and <em>" + M(c) + "</em> in Form 109" : "Put <em>" + M(gap) + "</em> in Form " + (c ? "109" : "108");
      o.sub = "You are " + M(gap) + " short of 85%. File by " + words(due) + ", with your return.";
    }
    if (reg) o.rows.push(["85% of your income", M(need)], ["Spent", M(app)], ["Gap to cover", M(gap)]);
    if (gap && !late) o.rows.push(["In Form 108", M(a + b)], ["In Form 109", M(c)]);
    if (gap) o.rows.push(["Tax if you file but do not spend it in time (" + D.rate + "%)", M(tax(gap))]);
    if (reg && E) o.rows.push(["Set apart earlier, still unspent", M(E.rest)]);
    if (E && E.rest) o.rows.push(["Tax on the earlier money if the rule is broken (" + D.rate + "%)", M(E.tax)]);

    if (gap && !late) {
      if (v.ret !== "biz" && v.ret !== "oth") { var am = +due.slice(5, 7) - 1; put(due.slice(0, 4) + "-" + ("0" + am).slice(-2) + (am === 9 ? "-30" : "-31"), "Audit report (Form 112)", null); }
      if (a + b) put(due, "File Form 108", a + b);
      if (c) put(due, "File Form 109", c);
      if (b) put(end(y + 1), "Spend the money treated as spent", b);
      if (a) put(end(ry + 1), "Spend the income that comes in later", a);
      if (c) put(safe, "Spend the money set apart: safe date", c);
    }
    if (E && E.rest && E.by && !E.over) put(E.by, "Spend the money set apart earlier", E.rest);
    ev.sort(function (p, q) { return p.iso < q.iso ? -1 : p.iso > q.iso ? 1 : 0; });
    if (ev.length) {
      o.table = { head: ["By", "What to do", "Amount"], rows: ev.map(function (e) { return { cls: e.iso < today ? "mu" : "", cells: [words(e.iso) + (e.iso < today ? " (passed)" : ""), e.what, e.amt == null ? "–" : M(e.amt)] }; }) };
      var ahead = ev.filter(function (e) { return e.iso >= today; });
      if (ahead.length) o.html = "<h3>Add to your calendar</h3><p>" + ahead.map(function (e) {
        var k = { iso: e.iso, slug: SLUG, name: e.what, line: "From your unspent income plan. Check the amount on your own records." };
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(k)) + '" data-file="ngo-' + e.iso + '.ics">' + e.what + ", " + words(e.iso) + "</button>";
      }).join(" ") + "</p>";
      o.csv = [["By", "What to do", "Amount"]].concat(ev.map(function (e) { return [e.iso, e.what, e.amt == null ? "" : e.amt]; }));
    }
    if (risk && !late) o.hint = "<b>" + M(risk) + " may not be spent in time.</b> You expect to spend less next year than you put in Form 108. The part left over is taxed at " + D.rate + "%, or " + M(tax(risk)) + ". Form 109 gives more time.";
    if (reg && E) o.notes.push("<b>Money set apart earlier:</b> " + E.say);
    if (gap && !late) {
      if (c) o.notes.push("Form 109: write the purpose and a period of " + yrs + (yrs === 1 ? " year" : " years") + ". The Act does not say if tax year " + yr(y) + " is counted. If it is not, you have until " + words(last) + ". We use the earlier date.");
      if (c && yrs === 1) o.notes.push("With a one-year period the safe date falls before you even file. State a longer period if you can.");
      if (c) o.notes.push("Keep the money set apart in the investments the Act permits (section 350).");
      if (a) o.notes.push("Income not received: spend it in the year you receive it or the next one. If it comes in a different year, the date moves.");
      if (pos(v.unr) + pos(v.nxt) > gap) o.notes.push("You can spend more later than the gap. Only the gap of " + M(gap) + " needs a form.");
    }
    if (gap) o.notes.push("If no form is filed on time, the gap is taxed as this year’s income at your own rate, not at " + D.rate + "%. Any surcharge and cess are not counted here.");
    if (E) o.notes.push("Money set apart before 1 April 2026 under the old Act (Form 10): we have not confirmed how its period and purpose carry over.");

    var todo = [];
    if (gap && !late) {
      if (c) todo.push("Pass a resolution that names the purpose and the period, then file Form 109.");
      if (a + b) todo.push("File Form 108 with the reason for the gap.");
      todo.push("File the return on time too.", "Track this money apart from next year’s own 85%.");
    } else if (late) todo.push("Take your accounts and the reason for the delay to a chartered accountant now.");
    else if (reg) todo.push("Keep the bills and receipts that prove the spending.");
    if (E && E.rest && !E.over && v.chg === "new") todo.push("File Form 110 for the change of purpose, well before the period ends.");
    if (E && E.rest && !E.over && v.chg === "shut") todo.push("Apply to the Assessing Officer before you pay the money to another charity.");
    if (E && E.over) todo.push("Show the unspent earlier money in the return for the last year of its period.");
    o.next = todo.length ? "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>" : "";
    o.text = T.strip(o.verdict) + ". " + o.sub;
    return o;
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

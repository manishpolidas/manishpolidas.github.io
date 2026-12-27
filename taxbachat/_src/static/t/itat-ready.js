/* Tribunal appeal readiness (tools/itat_ready.py): section 362 of the Income-tax Act, 2025. The two-month date and the fee come from
   appeal-deadline.js. Here: which orders can go to the Tribunal (362(1)), cross-objections within thirty days of notice of the other side's
   appeal, free of fee (362(4), (7)), and the deposit for a stay (363(6)). Stay figures come from the page data. */
(function () {
  var T = TB.T, M = T.money, Q = TB.eq, SLUG = "tribunal-appeal-readiness", XDAYS = 30;
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var num = function (s) { return +s.replace(/-/g, ""); };
  var iso = function (n) { n = String(n); return n.slice(0, 4) + "-" + n.slice(4, 6) + "-" + n.slice(6); };

  function calc(v) {
    var G = v._given || {}, S = (T.data() || {}).stay, dep = v.side === "dep", old = v.ty !== "new", ot = dep ? "cita" : v.ot || "cita";
    var none = { can: "", last: 0, left: 0, fee: 0, total: 0, xlast: 0, xleft: 0, deposit: 0, todo: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    if (["od", "xd", "when"].some(function (k) { return v[k] && !Q.valid(v[k]); })) return no("Check the dates.");
    if (dep && !v.xd) return no("Enter the date you got notice of the department’s appeal.");
    if (!dep && !v.od) return no("Enter the date the order reached you.");
    if (dep && v.od && Q.before(v.xd, v.od)) return no("Check the dates: the department’s appeal comes after the order.");
    if (v.dem < 0) return no("Enter the demand without a minus sign.");
    var now = v.when || Q.today();
    if (Q.before(now, dep ? v.xd : v.od)) return no("Enter a check date on or after the day the paper reached you.");

    var can = ot === "ao" ? "no" : ot === "ns" ? "ask" : "yes";
    var A = null, needInc = v.rel !== "no" && !G.inc, X = "", xleft = 0, notes = [], rows = [];
    if (v.od && can !== "no") {
      // A loss counts as income of ₹1,00,000 or less for the fee.
      var r = TB.calc["appeal-deadline-and-fee-calculator"]({ fo: "itat", sd: v.od, when: now, ai: Math.max(0, v.inc || 0), tr: 0, tp: 0, _given: { ai: v.rel !== "no" && !!G.inc } });
      if (r.empty) return no(r.emptySub);
      A = { last: iso(r.n.last), left: r.n.daysLeft, fee: needInc ? 0 : r.n.fee };
    }
    if (dep) { X = Q.iso(Q.day(v.xd) + XDAYS); xleft = Q.day(X) - Q.day(now); }

    var verdict, sub, late = false;
    if (dep) {
      late = xleft < 0;
      verdict = late ? "Cross-objections were due by <em>" + Q.words(X) + "</em>" : "File cross-objections by <em>" + Q.words(X) + "</em>";
      sub = late ? "You can still file, and ask the Tribunal to excuse the delay for sufficient cause." : "There is no fee, and it does not matter that you did not appeal yourself.";
    } else if (can === "no") {
      verdict = "This order <em>can’t go straight</em> to the Tribunal";
      sub = "File a first appeal with the Commissioner (Appeals), usually within 30 days.";
    } else {
      late = A.left < 0;
      verdict = late ? "The appeal was due by <em>" + Q.words(A.last) + "</em>" : can === "ask" ? "If it can be appealed, the last date is <em>" + Q.words(A.last) + "</em>" : "Appeal to the Tribunal by <em>" + Q.words(A.last) + "</em>";
      sub = can === "ask" ? "Check first that your order is one the Tribunal can hear." : late ? "You can still file, and ask the Tribunal to excuse the delay for sufficient cause." : "This order can go to the Tribunal.";
    }

    var stay = v.stay === "yes" && can !== "no" && !dep, fee = !dep && A && !needInc ? A.fee : 0, total = fee + (stay && !needInc ? S.fee : 0), deposit = stay && G.dem ? Math.ceil(v.dem * S.part) : 0;
    if (dep) {
      rows.push(["Form", old ? "Form 36A (1961 Act)" : "Form 116"], ["Last date for cross-objections", Q.words(X)], xleft < 0 ? ["Days late", days(-xleft)] : ["Days left", days(xleft)], ["Fee", "Nil"]);
      if (A) rows.push(["Last date for your own appeal", Q.words(A.last) + (A.left < 0 ? " (passed)" : "")]);
      if (A && A.left >= 0) notes.push("Your own appeal is still in time too. Ask a chartered accountant which one suits you: cross-objections carry no fee, an appeal does.");
      if (v.stay === "yes") notes.push("The Act ties a hold on the demand to an appeal you file yourself (section 363(6)). Ask a chartered accountant what is open to you here.");
    } else if (can !== "no") {
      rows.push(["Form", old ? "Form 36 (1961 Act)" : "Form 115"], ["Last date", Q.words(A.last)], A.left < 0 ? ["Days late", days(-A.left)] : ["Days left", days(A.left)]);
      rows.push(["Appeal fee", needInc ? "Add the total income" : fee]);
      if (stay) {
        rows.push(["Fee to ask for a hold on the demand", S.fee]);
        if (!needInc) rows.push(["Fees in all", total]);
        rows.push(["Deposit or security for the hold, at least", G.dem ? deposit : "Add the demand"]);
        notes.push("A hold lasts up to " + S.days + " days, and " + S.max + " days in all if extended. The Tribunal decides whether to give it.");
      }
    } else rows.push(["Go to", "Commissioner (Appeals)"], ["Form", old ? "Form 35 (1961 Act)" : "Form 99"]);
    if (!dep && ot === "pen") notes.push("The list covers penalties a Commissioner or higher officer imposes under sections 439 and 465. Check the section on your order.");
    if (old) notes.push("Years up to 2025-26 stay under the 1961 Act. As we understand it, the dates and fees are the same, but we have not re-read that Act. Confirm before you file.");
    if (can !== "no") notes.push("If the last day is a Sunday or a holiday, file before it.");

    var L = [];
    if (can !== "no") {
      L.push(["The order, with proof of the date it reached you", v.k_ord]);
      L.push([ot === "cita" ? "The assessment order and your first appeal papers" : "The papers and replies behind the order", v.k_first]);
      L.push([dep ? "Your objections, one for each point you lost" : "Your grounds, one for each point", v.k_grd]);
      if (dep) L.push(["The notice and grounds of the department’s appeal", true]);
      else L.push(["Fee paid and challan saved", v.k_fee]);
      L.push(["The right person to sign, usually you or the person who signs your return", v.k_sign]);
      if (late) L.push(["A request to excuse the delay, with proof of the reason", false]);
      if (stay) L.push(["The request to hold the demand, with the notice of demand and proof of payments", false]);
    }
    var todo = L.filter(function (x) { return !x[1]; }).length;
    var steps = can === "no" ? ["Work out the date and fee for a first appeal.", "Keep the order and the notice of demand."]
      : ["Finish the items marked To do.", "Check copies and online filing on the Tribunal’s website.", "File before the last date and keep the receipt."];
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      table: L.length ? { head: ["Keep ready", "Status"], rows: L.map(function (x) { return { cells: [x[0], x[1] ? "Ready" : "To do"] }; }) } : null,
      next: "<p><b>What to do</b></p><ul class=\"it-l\"><li>" + steps.join("</li><li>") + "</li></ul>",
      n: { can: can, last: A ? num(A.last) : 0, left: A ? A.left : 0, fee: fee, total: total, xlast: X ? num(X) : 0, xleft: xleft, deposit: deposit, todo: todo },
      text: T.strip(verdict) + ". " + sub,
      csv: [["Item", "Value"]].concat(rows, L.map(function (x) { return [x[0], x[1] ? "Ready" : "To do"]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

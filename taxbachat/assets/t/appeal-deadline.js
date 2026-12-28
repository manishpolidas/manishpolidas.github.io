/* Appeal deadline and fee calculator. First appeal (Commissioner (Appeals) or Joint Commissioner (Appeals)): thirty days
   from service of the notice of demand or of the order (Income-tax Act, 2025, section 358(3)), the days of a rejected
   section 440 waiver application left out (358(4)), fee from 358(2), tax on the returned income paid first (358(6)),
   Form 35 / 99 (rule 167). Appellate Tribunal: two months from the end of the month the order was received (362(3)), fee
   from 362(6), Form 36 / 115 (rule 193). Rectification (287(8)): four years from the end of the financial year of the order.
   Fee slabs come from the page data (tools/appeal_deadline.py). Days are counted from the day after service. */
(function () {
  var T = TB.T, M = T.money, DAY = 864e5, DAYS = 30;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var pd = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t : null;
  };
  var words = function (t) { var d = new Date(t); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  var iso = function (t) { return new Date(t).toISOString().slice(0, 10); };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };

  function fee(F, f, inc, given) {
    if (!given) return { fee: F.other, how: "Appeal not about total income" };
    for (var i = 0; i < F.slabs.length; i++)
      if (inc <= F.slabs[i][0]) return { fee: F.slabs[i][1], how: "Total income up to " + M(F.slabs[i][0]) };
    if (f === "itat") {
      var x = Math.min(F.cap, Math.ceil(inc * F.pct));
      return { fee: x, how: x === F.cap ? "1% of the total income, capped at " + M(F.cap) : "1% of the total income, rounded up to the rupee" };
    }
    return { fee: F.top, how: "Total income over " + M(F.slabs[F.slabs.length - 1][0]) };
  }

  var cfg = {
    calc: function (v) {
      var D = (T.data() || {}).fees || {};
      var fo = v.fo === "itat" ? "itat" : "cit", ot = v.ot || "asmt", cit = fo === "cit";
      if (!v.sd) return { empty: true, emptySub: "Enter the date you received the order." };
      var sd = pd(v.sd), now = v.when ? pd(v.when) : Date.parse(TB.todayIST() + "T00:00:00Z");
      var wa = v.wa ? pd(v.wa) : null, wr = v.wr ? pd(v.wr) : null;
      if (sd === null || now === null || (v.wa && wa === null) || (v.wr && wr === null)) return { empty: true, emptySub: "Check the dates." };
      if (wr !== null && wa === null) return { empty: true, emptySub: "Enter the date you applied for the waiver as well." };
      if ((wa !== null && wa < sd) || (wr !== null && wr < wa)) return { empty: true, emptySub: "Check the dates: the waiver application comes after the order, and the rejection after the application." };
      if (v.ai < 0 || v.tr < 0 || v.tp < 0) return { empty: true, emptySub: "Amounts can’t be below zero." };

      var waiverCase = cit && (ot === "asmt" || ot === "pen"), notes = [], rows = [], work = [];
      var last, paused = false, left = 0, excl = 0;
      if (cit) {
        var base = sd + DAYS * DAY;
        last = base;
        if (waiverCase && wa !== null) {
          var used = Math.max(0, Math.round((wa - sd) / DAY) - 1);
          if (used >= DAYS) notes.push("Your waiver application was made after the thirty days had ended, so it leaves no time out.");
          else if (wr === null) { paused = true; left = DAYS - used; }
          else { last = wr + (DAYS - used) * DAY; excl = Math.round((last - base) / DAY); }
        } else if (wa !== null) notes.push("A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.");
      } else {
        var d = new Date(sd);
        last = Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 3, 0);
      }
      var gap = Math.round((last - now) / DAY);
      var form = cit ? "Form 35 / 99" : "Form 36 / 115", forum = cit ? "Commissioner (Appeals)" : "Appellate Tribunal";
      var F = fee(D[fo], fo, v.ai, v._given && v._given.ai);

      var verdict, sub;
      if (paused) {
        verdict = "Time paused while your waiver application is pending";
        sub = "If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).";
      } else if (gap >= 0) {
        verdict = "Last date to appeal: <em>" + words(last) + "</em>";
        sub = cit ? "File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal." : "File Form 36 / 115 with the Appellate Tribunal.";
      } else {
        verdict = "The time to appeal ended on <em>" + words(last) + "</em>";
        sub = cit ? "You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5))."
          : "You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).";
      }

      rows.push(["Appeal to", forum]);
      rows.push(["Form", form]);
      rows.push(["Time limit", cit ? "30 days, section 358(3)" : "Two months, section 362(3)"]);
      if (paused) rows.push(["Days left once the rejection reaches you", days(left)]);
      else {
        rows.push(["Last date", words(last)]);
        rows.push(gap >= 0 ? ["Days left", days(gap)] : ["Days late", days(-gap)]);
      }
      if (excl) rows.push(["Waiver application days left out (section 358(4))", days(excl)]);
      if (waiverCase) rows.push(["Last date to apply for a waiver (section 440(2))", words(Date.UTC(new Date(sd).getUTCFullYear(), new Date(sd).getUTCMonth() + 2, 0))]);
      rows.push(["Appeal fee", F.fee]);
      var pay = 0;
      if (cit) {
        if (v.rf === "no") rows.push(["Pay before filing (section 358(6))", "Advance tax due"]);
        else { pay = Math.max(0, v.tr - v.tp); rows.push(["Pay before filing (section 358(6))", pay]); }
      }
      var sy = new Date(sd), fy = sy.getUTCMonth() >= 3 ? sy.getUTCFullYear() + 1 : sy.getUTCFullYear();
      var rect = Date.UTC(fy + 4, 2, 31);
      rows.push(["Rectification open until (section 287(8))", words(rect)]);

      work.push(["Appeal fee", F.how, F.fee]);
      if (cit && v.rf !== "no") {
        work.push(["Tax due on the income in your return", "As you entered", v.tr]);
        work.push(["Less tax already paid", "TDS, TCS, advance and self-assessment tax", -v.tp]);
        work.push(["Pay before filing", "Not less than zero", pay]);
      }

      if (cit && v.rf === "no") notes.push("You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).");
      if (!cit) notes.push("A stay of demand asked of the Tribunal costs ₹500 more (section 362(8)). Section 358(6) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal.");
      notes.push("Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.");
      var other = !/^(en|hi)/i.test(document.documentElement.lang || "en");   // not translated yet: marked as English
      notes.push((other ? "<span lang=\"en-IN\">" : "") + (cit ? "Which form: Form 35 for years up to 2025-26, Form 99 from tax year 2026-27." : "Which form: Form 36 for years up to 2025-26, Form 115 from tax year 2026-27.") + " Appeals for the earlier years follow the 1961 Act (section 536(2)(c)), whose time limits and fees we understand to be the same." + (other ? "</span>" : ""));
      notes.push("The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.");

      var ck = "<h3>Before you file</h3><ol class=\"ad-ck\">"
        + "<li>Keep the order, the notice of demand and the date each reached you.</li>"
        + (cit ? "<li>Pay the tax on your own return first, and keep the challan.</li>" : "<li>Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.</li>")
        + "<li>Write the grounds of appeal: each point you disagree with, one per line.</li>"
        + "<li>Pay the fee of " + M(F.fee) + " and file " + form + (cit ? " on the e-filing portal." : " with the Tribunal.") + "</li>"
        + "</ol>";

      return {
        verdict: verdict, sub: sub, rows: rows, html: ck, work: work, notes: notes,
        n: { daysLeft: paused ? left : gap, fee: F.fee, pay: pay, excluded: excl, paused: paused ? 1 : 0,
             last: paused ? 0 : +iso(last).replace(/-/g, ""), rect: +iso(rect).replace(/-/g, "") },
        csv: [["Item", "Value"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  };
  // round-80 dispute-resolution-committee-checker and pay-demand-or-stay-planner load this file for the appeal date and fee:
  // only start the tool on its own page.
  TB.calc["appeal-deadline-and-fee-calculator"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "appeal-deadline-and-fee-calculator") TB.tool(cfg);
})();

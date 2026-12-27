/* PF pension (EPS) calculator (tools/pf_benefits.py). Service in months, each part valued at the pay limit of its time
   (6,500 / 15,000 / after 17 September 2026 both 15,000 and 25,000), ÷ 70. The early cut is the visitor's figure; the two
   bonus years are only an extra line in the working. Under 10 years: a rough lump sum scaled from PIB's one example. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {};
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var span = function (m) {
    var y = Math.floor(m / 12), r = m % 12;
    return [y ? y + (y === 1 ? " year" : " years") : "", r ? r + (r === 1 ? " month" : " months") : ""].filter(Boolean).join(" ") || "0 months";
  };
  var range = function (a, b) { return a === b ? M(a) : M(a) + " to " + M(b); };

  TB.tool({
    calc: function (v) {
      var E = function (s) { return { empty: true, emptySub: s }; };
      if (!(n0(v.yrs) + n0(v.mos))) return E("Enter your years in the pension scheme.");
      if (v.yrs > 45) return E("Enter your years of service, up to 45.");
      if (v.mos > 11) return E("Enter extra months from 0 to 11. Twelve months is one more year.");
      if (!n0(v.wage)) return E("Enter your average basic pay and DA for a month.");
      var gross = Math.round(n0(v.yrs) * 12 + n0(v.mos)), m = gross - Math.round(n0(v.brk));
      if (m <= 0) return E("Enter fewer months of breaks: they are more than your service.");
      var o = Math.round(n0(v.old) * 12), l = Math.round(n0(v.late) * 12), mid = m - o - l;
      if (mid < 0) return E("Enter fewer years before 2014 or after September 2026: together they are more than your service.");
      var start = v._given.start ? v.start : D.age;
      if (start < D.early || start > D.last || start % 1) return E("Enter a whole start age from " + D.early + " to " + D.last + ".");
      var cut = v._given.cut ? v.cut : D.cut;
      if (cut < 0 || cut > 10) return E("Enter a cut from 0% to 10% for each early year.");

      var w = n0(v.wage);
      // Monthly pension at 58 before the minimum, with the years after 17 September 2026 valued at `lim`; add = extra years.
      var at58 = function (lim, add) {
        return (o * Math.min(w, D.old) + (mid + 12 * (add || 0)) * Math.min(w, D.mid) + l * Math.min(w, lim)) / 12 / 70;
      };
      var at = function (base, age) {
        var x = age < D.age ? base * (1 - cut / 100 * (D.age - age)) : base * (1 + D.up / 100 * (age - D.age));
        return Math.round(age >= D.age ? Math.max(D.minp, x) : x);
      };
      var lo58 = at58(D.mid), hi58 = at58(D.ceil), two = l > 0 && w > D.mid;
      var work = [["Service that counts", span(gross) + (m < gross ? " less " + span(gross - m) + " of breaks" : ""), span(m)]];
      var capped = w > D.mid, notes = [], hint = [];

      if (m < D.years * 12) {
        var lump = Math.round(m * Math.min(w, D.mid) * (D.lump / D.lump_w / D.lump_m) / 1000) * 1000, more = D.years * 12 - m;
        var proj = Math.max(D.minp, Math.round(Math.min(w, D.mid) * D.years / 70));
        work.push(["Needed for a monthly pension", "", D.years + " years"],
          ["Rough lump sum", "Scaled from the government’s example of " + M(D.lump) + " for 2 years 5 months at " + M(D.lump_w), lump]);
        if (more <= 6) hint.push("You are close to ten years. Ask EPFO if part of a year is rounded up before you take the money out.");
        hint.push("Working " + span(more) + " more in a PF job would give you a pension for life instead, about " + M(proj) + " a month from " + D.age + ".");
        return {
          verdict: "No monthly pension yet: a lump sum of roughly <em>" + M(lump) + "</em>",
          sub: "You have " + span(m) + " of service. A monthly pension needs at least " + D.years + " years.",
          rows: [["Your service", span(m)], ["Still needed for a pension", span(more)], ["Rough lump sum if you take it now", lump]],
          hint: hint.join(" "), work: work,
          notes: ["<b>The lump sum is only a rough guide.</b> We could not open the official table, so we scaled one government example. EPFO’s figure will differ."],
          next: "Changing jobs? Move your PF and your pension service to the new job so the years add up.",
          share: "I need " + span(more) + " more in PF jobs to get a monthly PF pension.",
          n: { m: m, elig: 0, lump: lump, more: more, lo: 0, hi: 0 }
        };
      }

      var lo = at(lo58, start), hi = at(hi58, start), f58 = at(lo58, D.age);
      if (o) work.push(["Years before September 2014", span(o) + " at " + M(Math.min(w, D.old)) + " ÷ 70", Math.round(o / 12 * Math.min(w, D.old) / 70)]);
      if (mid) work.push([o || l ? "Years from September 2014 to 16 September 2026" : "Your pension at " + D.age, span(mid) + " at " + M(Math.min(w, D.mid)) + " ÷ 70", Math.round(mid / 12 * Math.min(w, D.mid) / 70)]);
      if (l) work.push(["Years from 17 September 2026", span(l) + " at " + range(Math.min(w, D.mid), Math.min(w, D.ceil)) + " ÷ 70", range(Math.round(l / 12 * Math.min(w, D.mid) / 70), Math.round(l / 12 * Math.min(w, D.ceil) / 70))]);
      if (Math.round(lo58) < D.minp && start >= D.age) work.push(["Raised to the least pension", "The formula gives " + M(Math.round(lo58)), D.minp]);
      if (start < D.age) work.push(["Starting " + (D.age - start) + " year" + (D.age - start > 1 ? "s" : "") + " early", cut + "% less for each year (not confirmed)", "−" + Math.round(cut * (D.age - start) * 100) / 100 + "%"]);
      if (start > D.age) work.push(["Starting " + (start - D.age) + " year" + (start - D.age > 1 ? "s" : "") + " late", D.up + "% more for each year", "+" + D.up * (start - D.age) + "%"]);
      work.push(["Pension from " + start + ", a month", "", range(lo, hi)]);
      var bon = 0;
      if (m >= D.bonus_after * 12 && start >= D.age) {
        bon = at(at58(D.mid, D.bonus), start);
        work.push(["If " + D.bonus + " bonus years are added", "Often said to apply at " + D.bonus_after + " years; we could not confirm it", bon]);
      }

      var rows = [["Pension a month from " + start, range(lo, hi)], ["In a year", range(lo * 12, hi * 12)], ["Service counted", span(m)]];
      var be = 0;
      if (start < D.age) {
        rows.push(["Pension a month if you wait until " + D.age, range(f58, at(hi58, D.age))], ["You lose each month, for life", f58 - lo]);
        if (f58 > lo && lo > 0) { be = Math.round(D.age + lo * (D.age - start) / (f58 - lo)); hint.push("Starting early gives you " + (D.age - start) + " extra year" + (D.age - start > 1 ? "s" : "") + " of a smaller pension. Waiting pays more in total if you live past about " + be + "."); }
      }
      if (two) hint.push("The two figures are for a pay limit of " + M(D.mid) + " and of " + M(D.ceil) + " for your years after 17 September 2026. We could not confirm which one applies.");
      else if (capped) hint.push("Your pay is above the limit, so the pension is worked out on " + M(D.mid) + " and not on " + M(w) + "." + (l ? "" : " Will you work after 17 September 2026? Add those years."));
      if (start < D.age) notes.push("The " + cut + "% cut for each early year is not confirmed for the 2026 scheme. Ask EPFO before you choose.");
      if (lo < D.minp) notes.push("This is under " + M(D.minp) + " a month. We don’t know if the least pension covers someone who starts early.");
      notes.push("The formula is the one published for the 1995 scheme. We could not check it against the text of the 2026 scheme.");

      var tab = [];
      for (var g = D.early; g <= D.last; g++) tab.push([String(g), at(lo58, g)].concat(two ? [at(hi58, g)] : []));
      return {
        verdict: "About <em>" + range(lo, hi) + "</em> a month from age " + start,
        sub: "Based on " + span(m) + " of service. " + (start < D.age ? "It would be " + range(f58, at(hi58, D.age)) + " if you wait until " + D.age + "." : "It is paid every month for life."),
        rows: rows, hint: hint.join(" "), work: work, notes: notes,
        table: { head: ["Start at age", two ? "At the ₹15,000 limit" : "Pension a month"].concat(two ? ["At the ₹25,000 limit"] : []), rows: tab },
        next: "Ask EPFO for your service record first, and check that each old job’s PF was moved to your present account.",
        share: "My PF pension from " + start + ": about " + range(lo, hi) + " a month.",
        csv: [["Start at age", "Pension a month"].concat(two ? ["At the higher pay limit"] : [])].concat(tab),
        n: { m: m, elig: 1, lo: lo, hi: hi, f58: f58, bon: bon, be: be }
      };
    }
  });
})();

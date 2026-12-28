/* The labour codes' 50% wage rule on one pay break-up (tools/labour_code_pay.py quotes section 2(88)).
   total = fixed CTC + employer PF if it is outside the CTC - gratuity if it is inside. wages = the larger of basic and half of the total.
   PF and gratuity depend on the wages, and the total on them, so the sum is repeated until it settles. TB.pay.run works out each year. */
(function () {
  var TB = window.TB, T = TB.T, P = TB.pay, M = TB.gstb.m2, SLUG = "labour-code-salary-impact";
  var R = Math.round, mo = function (x) { return R(x / 12); };

  function calc(v) {
    var stop = function (s) { return { empty: true, emptySub: s }; };
    var N = function (k) { return Math.max(0, +v[k] || 0); };
    var ctc = N("ctc"), basic = N("basic"), other = N("other"), none = v.pf === "none", cap = v.pf === "cap", pfIn = v.pfIn !== false && !none, gratIn = v.gratIn !== false;
    if (!ctc || !basic) return stop(ctc ? "Enter your basic pay for a year." : "Enter your fixed CTC and basic pay for a year.");
    if (basic >= ctc) return stop("Enter basic pay that is less than the CTC. Use yearly figures for both.");

    var erPf = function (w) { return none ? 0 : R((cap ? Math.min(w, P.CEIL * 12) : w) * P.PF); };
    var total = function (w) { return ctc + (pfIn ? 0 : erPf(w)) - (gratIn ? R(w * P.GRAT) : 0); };
    var year = function (w) {
      return P.run({ ctc: ctc, basic: w, hraPct: 0, hraGiven: true, pfCapped: cap || none, pfIn: pfIn, gratIn: gratIn, eePf: none ? false : true, ptOver: N("ptx"), ptGiven: true });
    };
    var now = year(basic);
    if (now.err) return stop("Enter a lower basic pay. It does not fit in this CTC after PF and gratuity.");
    if (other && basic + other > now.gross + 1) return stop("Enter a lower special allowance. With basic pay it can’t be more than " + M(now.gross) + " here.");

    var i, w = basic, tot0 = total(basic), short_ = basic * 2 < tot0 - 1;
    if (short_) for (i = 0; i < 60; i++) w = R(Math.max(basic, total(w) / 2));
    var aft = short_ ? year(w) : now, share = basic / tot0 * 100;
    var pay = function (y) { return R(y.rg.new.monthly); };
    var th0 = pay(now), th1 = pay(aft), drop = th0 - th1, ee = aft.eePf - now.eePf, er = none ? 0 : aft.erPf - now.erPf, gr = aft.grat - now.grat;

    // The stricter reading: a special allowance counts as wages in full. Wages can't be more than the pay left after PF and gratuity.
    var w2 = 0, y2 = null;
    if (basic + other > w) {
      w2 = basic + other;
      for (i = 0; i < 60; i++) w2 = Math.min(basic + other, total(w2) - erPf(w2) - 1);
      w2 = Math.floor(w2);
      if (w2 > w) y2 = year(w2);
      if (y2 && y2.err) y2 = null;
    }

    var pc = function (x) { return (Math.floor(x * 10 + 1e-9) / 10) + "%"; };
    var verdict, sub;
    if (!short_) {
      verdict = "Your basic pay <em>passes the 50% test</em>";
      sub = "It is " + pc(share) + " of your total pay. The 50% rule adds nothing to your PF or gratuity.";
    } else if (drop > 0) {
      verdict = "Your take-home may <em>fall by about " + M(drop) + " a month</em>";
      sub = "Your basic is " + pc(share) + " of your total pay, less than half. The money goes to your " + (ee || er ? "PF and gratuity." : "gratuity.");
    } else {
      verdict = "Below half, but your take-home <em>stays about the same</em>";
      sub = "Your basic is " + pc(share) + " of your total pay. " + (gr > 0 ? "Your gratuity goes up." : "");
    }

    var line = function (name, a, b) { return [name, M(mo(a)), M(mo(b))]; };
    var tab = [line("Wages for PF and gratuity", basic, w)];
    if (!none) tab.push(line("PF from you", now.eePf, aft.eePf), line("PF from your employer", now.erPf, aft.erPf));
    tab.push(line("Gratuity set aside", now.grat, aft.grat), line("Income tax", now.rg.new.taxFixed, aft.rg.new.taxFixed), ["Take-home", M(th0), M(th1)]);

    var rows = [["Basic pay as a share of total pay", pc(share)]];
    if (short_) rows.push(["Basic pay short of half", M(mo(w - basic)) + " a month"]);
    rows.push(["Take-home now", M(th0) + " a month"]);
    if (short_) rows.push(["Take-home under the 50% rule", M(th1) + " a month"]);
    if (short_ && !none) rows.push(["Extra into your PF, both shares", M(R((ee + er) / 12)) + " a month"]);
    if (short_) rows.push(["Extra gratuity for each year of work", M(gr)]);
    if (y2) rows.push(["If your special allowance counts as wages too", M(pay(y2)) + " a month in hand"]);

    var notes = [];
    if (cap && short_ && !ee) notes.push("Your PF is already at the ceiling of " + M(P.CEIL) + " a month, so it does not go up.");
    if (cap && ee) notes.push("PF goes up only to the ceiling of " + M(P.CEIL) + " a month.");
    if (!pfIn && !none && short_) notes.push("The employer’s PF is on top of your CTC, so its rise is not cut from your pay.");
    if (y2) notes.push("The law does not name “special allowance” in the list of items left out. Ask HR how it counts yours.");
    if (none) notes.push("No PF is cut here. Ask HR if you should be a member, now that the ceiling is " + M(P.CEIL) + " a month.");
    if (short_) notes.push("Your employer may have changed the PF sum already. Compare your latest payslip with one from before 21 November 2025.");

    var L = ["Subject: My pay under the labour codes", "", "Dear [name],", "", "My fixed CTC is " + M(ctc) + " a year and my basic pay is " + M(basic) + ". Please tell me:", "",
      "1. What amount do you count as my monthly wages for PF and for gratuity?", "2. Do you add back allowances above 50% of my pay?" + (other ? " Is my special allowance counted as wages?" : ""),
      "3. Will my pay break-up or PF change? From which month?", "4. If the employer’s PF or gratuity goes up, will my CTC go up, or will my take-home fall?"];
    if (!none) L.push("5. Can I choose between PF on full wages and PF on the ceiling?");
    L.push("", "Thank you,", "[Your name]");
    var letter = L.join("\n");

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      work: [["Total pay under the rule", (pfIn || none ? "Fixed CTC" : "Fixed CTC and the employer’s PF") + (gratIn ? " less gratuity" : ""), M(total(w))], ["Half of it", "", M(R(total(w) / 2))], ["Your basic pay", "", M(basic)],
        ["Wages under the rule", "The larger of the two", M(w)]],
      html: "<p><b>One month, now and after</b></p>" + T.table({ head: ["A month", "Now", "Under the 50% rule"], rows: tab }) +
        '<p><b>Questions for HR</b></p><textarea id="lcp-letter" class="lcp-m" readonly aria-label="Message you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="lcp-letter">Copy the message</button></p>',
      next: '<p><b>What to do</b></p><ul class="lcp-l"><li>' + ["Find the PF line on your payslip. Divide it by 12%: that is the wage your employer uses.", "Send HR the questions above.",
        short_ ? "Plan your monthly budget on the lower figure until HR replies." : "Check again when your pay break-up changes."].join("</li><li>") + "</li></ul>",
      csv: [["A month", "Now", "Under the 50% rule"]].concat(tab), text: T.strip(verdict) + ". " + sub,
      n: { short: short_ ? w - basic : 0, wages: w, share: share, now: th0, after: th1, drop: drop, pfUp: ee + er, gratUp: gr, wages2: y2 ? w2 : 0, after2: y2 ? pay(y2) : 0, letter: letter }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

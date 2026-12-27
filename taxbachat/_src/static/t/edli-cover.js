/* PF death insurance (EDLI) calculator (tools/pf_benefits.py). The main answer is the range government releases confirm for the
   date of death; the estimate inside it (35 × wages + half the average balance) is labelled as not confirmed. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {};
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var range = function (a, b) { return a === b ? M(a) : M(a) + " to " + M(b); };

  TB.tool({
    calc: function (v) {
      var when = v.when || "now", wage = n0(v.wage), bal = n0(v.bal), pf = n0(v.pf), job = v.job || "in", full = v.svc !== "no";
      if (!(wage + bal + pf)) return { empty: true, emptySub: "Add the member’s basic pay or PF balance." };
      if (job === "gap" && !v._given.stop) return { empty: true, emptySub: "Enter how many months had passed since the last PF payment." };
      var recent = when === "now" || when === "mid", stop = n0(v.stop);
      var min = 0, max = 0, lo = 0, hi = 0, est = 0, why = "", hint = [], notes = [], work = [];

      var out = job === "left" || (job === "gap" && stop > 6);
      if (job === "left") why = "This insurance is for a member who dies while in service. After leaving the job it normally does not pay.";
      else if (job === "gap" && stop > 6) why = "PF had stopped more than six months before. On the rule we read, the insurance covers up to six months after the last payment.";
      else if (when === "old") why = "We could not confirm the limits for a death before 15 February 2020.";
      else if (full) {
        min = D.floor; max = when === "y20" ? D.top_old : D.top;
        if (wage && when !== "y20") {
          var b = Math.min(D.bal_max, bal * D.half), top = when === "now" ? D.ceil : D.mid;
          var fit = function (x) { return Math.round(Math.min(max, Math.max(min, x))); };
          var a1 = D.times * Math.min(wage, D.mid), a2 = D.times * Math.min(wage, top);
          lo = fit(a1 + b); hi = fit(a2 + b); est = 1;
          work = [[D.times + " × average basic pay", D.times + " × " + range(Math.min(wage, D.mid), Math.min(wage, top)), range(a1, a2)],
            ["Half of the average PF balance", "Up to " + M(D.bal_max), Math.round(b)],
            ["Added up", "", range(Math.round(a1 + b), Math.round(a2 + b))],
            ["Kept inside the limits", M(min) + " to " + M(max), range(lo, hi)]];
        }
      } else if (recent) min = D.short;
      else why = "With less than 12 months of service at that time, we could not confirm a lowest amount.";

      if (job === "gap" && !why) hint.push("PF had stopped, so check two things: the death was within six months of the last payment, and the name was still on the employer’s rolls." + (recent ? "" : " This rule was agreed only on 28 February 2025, so an earlier death may be refused."));
      if (!full && min) hint.push("Did the member have another PF job just before this one? A gap of up to two months can still count as 12 months of service, and then at least " + M(D.floor) + " may be due.");
      if (est && lo !== hi) hint.push("The two estimates use a pay limit of " + M(D.mid) + " and of " + M(D.ceil) + ". We could not confirm which one the insurance uses after 17 September 2026.");
      if (why) hint.push("Make the claim anyway if you are unsure. EPFO decides. If it says no, ask for the reason in writing.");

      var ins = why ? "Ask EPFO" : full ? range(min, max) : M(min) + " or more";
      var rows = [["Insurance (EDLI)", ins]];
      if (est) rows.push(["Our estimate inside that (not confirmed)", range(lo, hi)]);
      if (pf) rows.push(["PF balance, plus interest", pf]);
      rows.push(["Monthly family pension", "Claim separately"]);
      if (pf && min) rows.push(["Insurance and PF together, at least", min + pf]);

      notes.push("EPFO decides the amount. The limits come from government releases" + (when === "now" || when === "mid" ? "; the lower one was published for the scheme that was replaced in 2026" : "") + ".");
      if (est) notes.push("The estimate uses the working most people quote. We could not confirm it for the 2026 scheme.");
      if (!full && min) notes.push("The " + M(min) + " was agreed by EPFO’s board on 28 February 2025. We could not confirm the day it began.");

      return {
        verdict: why ? "The insurance <em>" + (out ? "may not be payable" : "amount is not clear") + "</em>: ask EPFO"
          : full ? "The insurance is between <em>" + M(min) + "</em> and <em>" + M(max) + "</em>" : "The insurance is at least <em>" + M(min) + "</em>",
        sub: (why || (est ? "On the usual working it comes to about " + range(lo, hi) + ", but we could not confirm that working." : full ? (wage ? "We have no working for that period, so ask EPFO for the exact amount." : "Add the average basic pay for an estimate inside this range.") : "It can be more if the average PF balance was higher.")) + (why && pf ? " The PF balance is still due." : ""),
        rows: rows, hint: hint.join(" "), work: work.length ? work : null, notes: notes,
        table: { head: ["What to claim", "What it is", "Who can usually claim"], rows: [
          ["Insurance (EDLI)", "One lump sum", "The nominee, or the family"],
          ["PF balance", "All of it, with interest", "The nominee, or the family"],
          ["Family pension (EPS)", "Paid every month", "Widow or widower, and up to two children until 25"]] },
        next: "Collect the death certificate, the PF number, and Aadhaar and bank details of each person claiming. Then ask the employer’s HR team for EPFO’s death claim form.",
        share: "Families of PF members can claim life insurance through the PF account. I checked the amount on TaxBachat.",
        n: { min: min, max: max, lo: lo, hi: hi, est: est }
      };
    },
    render: function (r, v, ctx) { TB.biz.show(ctx.form, v.job === "gap" ? "gap" : ""); }
  });
})();

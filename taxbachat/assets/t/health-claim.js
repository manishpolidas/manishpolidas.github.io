/* Why did health insurance pay less than the bill (tools/health_claim.py). Arithmetic on the visitor's own bill and policy terms.
   Order used: items not covered → room rent above the limit → the same share off linked charges → limit for this treatment →
   deductible → co-pay → cover left. Policies differ on the last three, so the lowest result of the other orders is shown too.
   round-109 H35: with the bill in all (hc_bill) and the payment (hc_got), the parts of the bill are optional: what they do not cover
   counts with the medicines, and a blank sum insured is no limit. The sums are the same claim(). Without hc_bill nothing changes. */
(function () {
  var T = TB.T, M = T.money;
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var ask = function (s) { return { empty: true, emptySub: s }; };
  var pc = function (x) { return Math.round(x * 100) / 100 + "%"; };
  var days = function (d) { return (Math.round(d * 100) / 100) + (d === 1 ? " day" : " days"); };

  // One claim: b = the bill, p = the policy terms. Returns the payout and each cut; the cuts add up to bill − payout.
  function claim(b, p) {
    var roomBill = b.room * b.days, icuBill = b.icu * b.icuDays;
    var bill = roomBill + icuBill + b.linked + b.meds + b.non;
    var share = p.lim != null && b.room > p.lim ? p.lim / b.room : 1;
    var roomCut = roomBill * (1 - share) + (p.icuLim != null ? Math.max(0, b.icu - p.icuLim) * b.icuDays : 0);
    var prop = p.cut === "none" ? 0 : (b.linked + (p.cut === "all" ? b.meds : 0)) * (1 - share);
    var ok = bill - b.non - roomCut - prop;
    var subCut = p.sub != null ? Math.max(0, ok - p.sub) : 0;
    ok -= subCut;
    var ded = Math.min(ok, p.ded), a = ok - ded, co = a * p.co, a2 = a - co, over = Math.max(0, a2 - p.left);
    // The other orders in use: co-pay before the deductible, and the cover limit before the co-pay.
    var low = Math.min(a2 - over, Math.min(p.left, Math.max(0, ok * (1 - p.co) - ded)), Math.min(a, p.left) * (1 - p.co),
      Math.max(0, Math.min(ok, p.left) - ded) * (1 - p.co), Math.max(0, Math.min(ok, p.left) * (1 - p.co) - ded));
    return { bill: bill, roomBill: roomBill, share: share, non: b.non, roomCut: roomCut, prop: prop, subCut: subCut, ok: ok, ded: ded, co: co, over: over, pay: a2 - over, low: low };
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      var has = function (k) { return g[k] != null ? !!g[k] : v[k] != null && v[k] !== ""; };
      var b = { room: n0(v.hc_room), days: n0(v.hc_days), icu: n0(v.hc_icu), icuDays: n0(v.hc_icudays), linked: n0(v.hc_linked), meds: n0(v.hc_meds), non: n0(v.hc_non) };
      var all = n0(v.hc_bill), quick = all > 0 && has("hc_got"), need = [];
      // In quick mode a half-filled reason must not hide the gap itself: say what is missing instead.
      var miss = function (s) { need.push(s); return null; };
      if (all) {
        var parts = b.room * b.days + b.icu * b.icuDays + b.linked + b.meds + b.non;
        if (parts > all + 0.5) return ask("The parts you entered come to " + M(parts) + ", more than the bill of " + M(all) + ". Check the amounts.");
        if (quick && n0(v.hc_got) > all) return ask("The payment is more than the bill. Check the two amounts.");
        b.meds += Math.max(0, all - parts);
      }
      if (!(b.room || b.icu || b.linked || b.meds || b.non)) return ask("Enter the amounts from the hospital bill.");
      if (quick && b.room && !b.days) miss("the days of room rent");
      else if (b.room && !b.days) return ask("Enter how many days you were charged room rent.");
      if (quick && b.icu && !b.icuDays) miss("the days in the ICU");
      else if (b.icu && !b.icuDays) return ask("Enter how many days you were charged for the ICU.");
      if (b.days > 366 || b.icuDays > 366) return ask("Enter 366 days or fewer.");
      var si = n0(v.hc_si), used = n0(v.hc_used), co = n0(v.hc_co);
      if (!si && all && !quick) return ask("Enter what the insurer paid. Before a stay, open “Sum insured, or a limit for the treatment” and enter your cover instead.");
      if (!si && !quick) return ask("Enter the sum insured on your policy.");
      if (!si && used) miss("the sum insured, to count the cover already used");
      if (co > 100) return ask("Enter a co-pay of 100% or less.");
      var kind = v.hc_kind || "none", lim = null;
      if (quick && kind !== "none" && !(n0(v.hc_lim) && b.room && (kind === "rs" || si))) {
        miss(!n0(v.hc_lim) ? "the room rent limit" : !b.room ? "the room rent for a day" : "the sum insured, to work out the % limit");
      } else if (quick && kind === "none" && n0(v.hc_lim)) miss("the kind of room rent limit");
      else if (kind !== "none") {
        if (!n0(v.hc_lim)) return ask(kind === "pct" ? "Enter the room rent limit as a percentage of the sum insured, such as 1." : "Enter the room rent limit for a day.");
        if (kind === "pct" && n0(v.hc_lim) > 100) return ask("Enter a room rent limit of 100% of the sum insured or less. For an amount in rupees, choose “An amount a day”.");
        lim = kind === "pct" ? si * n0(v.hc_lim) / 100 : n0(v.hc_lim);
      }
      var p = { lim: lim, icuLim: n0(v.hc_iculim) || null, cut: v.hc_cut || "linked", sub: n0(v.hc_sub) || null, ded: n0(v.hc_ded), co: co / 100, left: si ? Math.max(0, si - used) : Infinity };
      var r = claim(b, p), out = r.bill - r.pay;

      var cuts = [
        ["Items the policy does not pay for", r.non, "As you entered"],
        ["Room or ICU rent above the limit", r.roomCut, "The part of each day’s rent over your policy’s limit"],
        ["Other charges cut in the same share", r.prop, "Your limit covers " + pc(r.share * 100) + " of your room rent, so " + pc(100 - r.share * 100) + " comes off these too"],
        ["Over the limit for this treatment", r.subCut, p.sub ? "The policy pays up to " + M(p.sub) : ""],
        ["Deductible", r.ded, "You bear this part first"],
        ["Co-pay", r.co, pc(co) + " of what is left is yours"],
        ["Over the cover you have left", r.over, M(si) + " cover" + (used ? ", less " + M(used) + " used" : "")]
      ].filter(function (c) { return c[1] > 0.5; });
      var top = cuts.slice().sort(function (x, y) { return y[1] - x[1]; })[0];

      var hint = [];
      if (quick && r.share < 1 && p.cut !== "none" && !b.linked) miss("the doctor, surgery, theatre and nursing charges, which the policy may also cut");
      if (need.length) hint.push("<b>Still to add:</b> " + need.join("; ") + ".");
      if (r.pay - r.low > 0.5) hint.push("<b>It could be as low as " + M(r.low) + ".</b> Policies take the deductible, the co-pay and the cover limit in different orders. We used the order that pays you most. Your policy’s wording decides.");
      if (r.share < 1) {
        var q = claim({ room: lim, days: b.days, icu: b.icu, icuDays: b.icuDays, linked: b.linked, meds: b.meds, non: b.non }, p);
        var save = out - (q.bill - q.pay);
        if (save > 0.5) hint.push("<b>What the room choice cost.</b> In a room at " + M(lim) + " a day, with every other charge the same, you would have paid about " + M(save) + " less.");
        if (p.cut !== "none") hint.push("<b>Check the policy for a “proportionate” clause.</b> If it has none, ask the insurer why the other charges were cut. That part is " + M(r.prop) + " here.");
      }
      var got = has("hc_got") ? n0(v.hc_got) : null, gap = got == null ? null : r.pay - got;
      var shut = quick ? all - got : 0;   // what was not paid
      if (quick && !cuts.length) {
        if (shut > 0.5) hint.push(got ? "<b>Find the reason.</b> The insurer’s letter should list each cut. Open the matching reason above and enter the figure it gives." :
          "<b>Nothing was paid.</b> If the claim was refused, this page cannot check why. Ask for the reason and the policy clause in writing.");
      } else if (gap != null) {
        if (gap > 0.5 && got >= r.low - 0.5) hint.push("<b>The insurer paid " + M(gap) + " less than our main figure,</b> but it fits another order of the cuts. Ask which order the policy uses.");
        else if (gap > 0.5) hint.push("<b>The insurer paid " + M(gap) + " less than these terms suggest.</b> Ask for each cut in writing, with the policy clause it rests on.");
        else if (gap < -0.5) hint.push("<b>The insurer paid " + M(-gap) + " more than these terms suggest.</b> One of the terms you entered may be stricter than your policy.");
        else hint.push("<b>The insurer paid what these terms suggest.</b>");
      }

      var notes = ["This is an estimate from the terms you typed. It does not decide whether the claim is covered at all: waiting periods and exclusions are not checked."];
      if (all && all - parts > 0.5 && p.cut === "all" && r.share < 1) notes.push("The rest of the bill, " + M(all - parts) + ", is counted with medicines and tests, so it is cut in the same share.");
      if (kind === "none" && !quick) notes.push("You said the policy has no room rent limit, so nothing is cut for the room.");
      if (b.icu && p.icuLim && b.icu > p.icuLim) notes.push("Only the ICU rent itself is cut for the ICU limit. Some policies cut other charges too.");
      if (p.left === 0) notes.push("The cover for this policy year is used up on your figures.");

      var rows = [["Hospital bill", r.bill], ["Insurance may pay", r.pay], ["You pay", out]];
      if (got != null) rows.push(["The insurer paid", got]);
      var left = Math.max(0, shut - out), fits = gap > 0.5 && got >= r.low - 0.5;
      if (quick) rows = [["Hospital bill", r.bill], ["The insurer paid", got], ["Not paid", shut]].concat(cuts.length ? [["Explained by the terms you entered", out], fits ? null : ["Not explained yet", left]].filter(Boolean) : []);
      return {
        verdict: quick ? (shut > 0.5 ? "The insurer left <em>" + M(shut) + "</em> of the " + M(all) + " bill to you" : "The insurer paid the whole bill") : "Insurance may pay about <em>" + M(r.pay) + "</em> of the " + M(r.bill) + " bill",
        sub: quick ? (shut <= 0.5 ? "Nothing was cut." : !cuts.length ? "Nothing you have entered explains it yet." : (cuts.length > 1 ? "The biggest reason" : "The reason") + " you entered: " + top[0].charAt(0).toLowerCase() + top[0].slice(1) + ", " + M(top[1]) + ". " +
          (fits ? "The rest fits a different order of the same cuts." : left > 0.5 ? M(left) + " is still not explained." : gap < -0.5 ? "These terms would have cut more than the insurer did." : "These terms explain the whole gap.")) : out < 0.5 ? "On these terms, nothing is left for you to pay." : "You pay about " + M(out) + ". " + (cuts.length > 1 ? "The biggest reason" : "The reason") + ": " + top[0].charAt(0).toLowerCase() + top[0].slice(1) + ", " + M(top[1]) + ".",
        rows: rows,
        table: cuts.length ? { head: ["Why you pay", "Amount"], rows: cuts.map(function (c) { return { cls: c === top && cuts.length > 1 ? "hi" : "", cells: [c[0], M(c[1])] }; }) } : null,
        hint: hint.map(function (x) { return "<p>" + x + "</p>"; }).join(""),
        work: [["Hospital bill", all ? "As you entered" : "Room " + M(b.room) + " × " + days(b.days) + (b.icu ? ", ICU " + M(b.icu) + " × " + days(b.icuDays) : "") + ", and the other charges", r.bill]]
          .concat(cuts.map(function (c) { return ["Less: " + c[0].charAt(0).toLowerCase() + c[0].slice(1), c[2], c[1]]; }))
          .concat([[quick ? "These terms would pay" : "Insurance may pay", "What is left", r.pay]]),
        notes: notes,
        csv: [["Item", "Amount"], ["Hospital bill", Math.round(r.bill)]].concat(cuts.map(function (c) { return [c[0], -Math.round(c[1])]; })).concat([["Insurance may pay", Math.round(r.pay)], ["You pay", Math.round(out)]]),
        n: { bill: r.bill, pay: r.pay, out: out, low: r.low, room: r.roomCut, prop: r.prop, sub: r.subCut, ded: r.ded, co: r.co, over: r.over, gap: gap, shut: shut, left: left, save: save || 0 }
      };
    }
  });
})();

/* Company loss and shareholding checker. Income-tax Act, 2025 (Gazette text), section 119:
   (1) on a change in constitution of a firm, the firm can't carry forward and set off "so much of the loss proportionate
   to the share of a retired or deceased partner as exceeds his share of profits, if any, in the firm in respect of the
   tax year"; (2) a successor (not by inheritance) can't use the predecessor's loss; (3)(a) a closely held company with a
   change in shareholding during the tax year sets off an earlier year's loss only if on the last day of the tax year
   shares "carrying not less than 51% of the voting power" are beneficially held by the people who held 51% on the last
   day of the loss year; (3)(b) an eligible start-up (section 140) keeps a loss if every voting shareholder of the loss
   year still holds those shares and the loss arose within ten years beginning with the year of incorporation;
   (4) cases the test does not apply to (death, gift to a relative, IBC resolution plan and others).
   The thresholds come from the page data (tools/company_loss_shareholding.py). Pure core: TB.companyLoss(input). */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {};
  var MIN = +D.contMin, SUY = +D.suYears;
  var fy = function (y) { return y + "-" + ("0" + ((y + 1) % 100)).slice(-2); };
  var pc = function (x) { return (Math.round(x * 100) / 100) + "%"; };
  var pos = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var INFO = "Information, not advice. The answer rests on your answers about the shareholders and the losses.";
  var EXC = {
    death: ["the death of a shareholder", "section 119(4)(a)"],
    gift: ["a gift of shares to a relative of the shareholder", "section 119(4)(a)"],
    ibc: ["a resolution plan under the Insolvency and Bankruptcy Code", "section 119(4)(c), if the Principal Commissioner or Commissioner was given a reasonable opportunity of being heard"],
    other4: ["one of the other cases listed in section 119(4)", "section 119(4)(b), (d), (e) or (f): check that every condition of that clause is met; for strategic disinvestment, section 119(5) brings the test back in a later year if the holding company’s 51% is not kept"]
  };

  function rowsOf(v) {
    return T.list(v, "lc").map(function (r) {
      return { y: parseInt(r.yr, 10), amt: pos(r.amt), keep: r.keep, kg: v._given && v._given["keep_" + r._i], all: r.all !== "no" };
    }).filter(function (r) { return r.amt > 0 && isFinite(r.y); });
  }

  // inp: {cy, chg, why, inc (start year or NaN), rows: [{y, amt, keep, all}]}
  function company(inp) {
    var out = [], kept = 0, lost = 0, later = 0;
    inp.rows.forEach(function (r) {
      var o = { yr: fy(r.y), amt: r.amt, keep: pos(r.keep), a: false, b: false, status: "", why: "" };
      if (r.y >= inp.cy) { o.status = "later"; o.why = "Not an earlier year: only losses of years before " + fy(inp.cy) + " are tested."; later += r.amt; out.push(o); return; }
      o.a = o.keep >= MIN;
      var su = isFinite(inp.inc), inWin = su && r.y >= inp.inc && r.y <= inp.inc + SUY - 1;
      o.b = su && inWin && r.all;
      if (o.a) { o.status = "kept"; o.why = "51% test met: " + pc(o.keep) + " of the votes are still with that year’s shareholders."; }
      else if (o.b) { o.status = "kept"; o.why = "51% test failed (" + pc(o.keep) + "), but kept under the start-up rule: every voting shareholder of " + o.yr + " still holds those shares, and the loss is within the first " + SUY + " years."; }
      else {
        o.status = "lost";
        o.why = "51% test failed: only " + pc(o.keep) + " of the votes are still with that year’s shareholders." +
          (!su ? "" : !inWin ? " The start-up rule doesn’t help: the loss is outside the " + SUY + " years beginning with " + fy(inp.inc) + "." : " The start-up rule doesn’t help: a shareholder of " + o.yr + " no longer holds all the same shares.");
      }
      if (o.status === "kept") kept += r.amt; else lost += r.amt;
      out.push(o);
    });
    return { rows: out, kept: kept, lost: lost, later: later };
  }
  TB.companyLoss = company;

  function table(rows) {
    var ST = { kept: "Kept", lost: "<b>Lost</b>", later: "Not tested" };
    return { head: ["Loss year", "Loss", "Votes still with that year’s holders", "Result"], rows: rows.map(function (o) { return [o.yr, o.amt, o.status === "later" ? "" : pc(o.keep), ST[o.status] + "<br><small>" + o.why + "</small>"]; }) };
  }

  TB.tool({
    calc: function (v) {
      var ent = v.ent || "pvt", cy = parseInt(v.cy, 10) || 2026;
      var next = "<p class=\"nx\"><b>Next:</b> " + a("loss-carry-forward-register", "track the losses you keep") + " · " + a("startup-tax-holiday-planner", "startup tax holiday") + "</p>";

      if (ent === "succ") {
        return {
          verdict: "<em>The old losses stay with the old owner</em>",
          sub: "Section 119(2): where a business is taken over by another person, otherwise than by inheritance, only the person who made the loss can carry it forward and set it off. The new owner can’t use it.",
          n: { kept: 0, lost: 0, rule: 2 },
          work: [["Who made the loss", "The earlier owner", ""], ["Taken over by inheritance?", "If yes, the heir can carry it forward", ""]],
          notes: ["Amalgamations, demergers and conversions of a company, firm or proprietorship have their own rules (sections 116 onward of the Act), not covered here.", INFO],
          next: next, text: "Business taken over: the old losses stay with the person who made them (section 119(2))."
        };
      }

      if (ent === "firm") {
        if (!v._given || !v._given.fbf) return { empty: true, emptySub: "Enter the firm’s loss carried forward from earlier years." };
        if (!v._given.psh) return { empty: true, emptySub: "Enter the retired or deceased partner’s share of that loss, as a %." };
        var loss = pos(v.fbf), sh = pos(v.psh), prof = pos(v.pprof);
        var share = Math.round(loss * sh / 100), flost = Math.max(0, share - prof), fkept = loss - flost;
        var fwork = [["Loss carried forward", "", loss], ["His share of it", pc(sh), share], ["His share of this year’s profit", "", prof], ["Lost", "His share of the loss less his share of profit, not below zero", flost], ["Kept by the firm", "", fkept]];
        return {
          verdict: flost > 0 ? "<em>" + M(flost) + "</em> of the firm’s loss is lost" : "<em>Nothing is lost</em>: the firm keeps all " + M(loss),
          sub: "Section 119(1): on a change in constitution, the firm can’t carry forward the part of the loss in proportion to a retired or deceased partner’s share (" + M(share) + ")" + (prof > 0 ? ", to the extent it is more than his share of profits for the tax year (" + M(prof) + ")" : "") + ".",
          n: { kept: fkept, lost: flost, share: share, rule: 1 },
          rows: [["Loss carried forward", loss], ["Lost", flost], ["Kept", fkept]],
          work: fwork,
          notes: ["If his share of the loss was different in different loss years, work out each year separately and add them up.", "Only a partner who retires or dies costs the firm a loss; a partner joining does not. An LLP is a firm (section 2(45)).", INFO],
          next: next,
          share: "Partner left our firm: " + M(flost) + " of the loss is lost, " + M(fkept) + " kept (section 119(1)).",
          text: "Firm loss lost " + M(flost) + ", kept " + M(fkept) + "."
        };
      }

      var rows = rowsOf(v);
      if (!rows.length) return { empty: true, emptySub: "Add each loss year with the loss still carried forward." };
      var total = rows.reduce(function (s, r) { return s + r.amt; }, 0);
      var notes = ["The time limit for each loss (eight tax years for most) is separate: see the " + a("loss-carry-forward-register", "loss register") + ".", "Unabsorbed depreciation was held by courts under the old section 79 not to be a “loss” for this test; the 2025 Act does not say. Enter only losses here."];

      if (ent === "pub") {
        return {
          verdict: "<em>All " + M(total) + "</em> is kept: the shareholding test doesn’t apply",
          sub: "Section 119(3) applies only to a company in which the public are not substantially interested (section 2(29)). A listed or other widely held company keeps its losses whatever happens to its shares.",
          n: { kept: total, lost: 0, rule: 0 }, rows: [["Losses kept", total]],
          notes: notes.concat([INFO]), next: next, text: "Widely held company: losses kept (" + M(total) + ")."
        };
      }
      if (v.chg === "no") {
        return {
          verdict: "<em>Not tested this year</em>: no change in shareholding",
          sub: "Section 119(3) applies in a tax year in which the company’s shareholding changes. With no change in " + fy(cy) + ", the shareholding test does not stop the set-off this year.",
          n: { kept: total, lost: 0, rule: 0 }, rows: [["Losses not tested", total]],
          notes: ["If the shareholding changed in an earlier year and the test failed then, whether that loss can be used in a later year with no change is not settled here: ask a chartered accountant."].concat(notes, [INFO]),
          next: next, text: "No change in shareholding this year: losses not tested."
        };
      }
      if (EXC[v.why]) {
        var e = EXC[v.why];
        return {
          verdict: "<em>All " + M(total) + "</em> is kept: the change is outside the test",
          sub: "The shareholding changed because of " + e[0] + ". Section 119(3) does not apply to such a change (" + e[1] + ").",
          n: { kept: total, lost: 0, rule: 4 }, rows: [["Losses kept", total]],
          notes: ["If other shares were also sold or issued in the same year, the exception may not cover the whole change: section 119(4)(a) does not say how to split it. Pick “A sale” to see the test."].concat(notes, [INFO]),
          next: next, text: "Change outside section 119(3): losses kept."
        };
      }
      var miss = rows.filter(function (r) { return !r.kg && r.y < cy; });
      if (miss.length) return { empty: true, emptySub: "Enter the voting power now held by the shareholders of " + fy(miss[0].y) + ", as a %." };
      var inc = parseInt(v.inc, 10);
      var R = company({ cy: cy, chg: v.chg, why: v.why, inc: inc, rows: rows });
      var work = R.rows.map(function (o) { return [o.yr, o.status === "later" ? "Not tested" : (o.a ? "51% test met" : o.b ? "Start-up rule met" : "Both tests failed"), o.amt]; });
      work.push(["Kept", "", R.kept], ["Lost", "", R.lost]);
      if (isFinite(inc)) notes.unshift("Start-up rule applied because you picked an incorporation year. Check that the company is an eligible start-up under section 140(16)(b) on the " + a("startup-tax-holiday-planner", "startup tax holiday planner") + ". The Act joins the 51% test and the start-up rule with “and”; this page treats either as enough, as under the old section 79.");
      notes.unshift("The 51% test is read here as: the people who were shareholders on the last day of the loss year, together, hold at least " + MIN + "% of the votes on the last day of " + fy(cy) + ". If some of them bought more shares after the loss year, courts have read the test strictly: check.");
      var verdict = R.lost <= 0 ? "<em>All " + M(R.kept) + "</em> of the old losses is kept" :
        R.kept <= 0 ? "<em>All " + M(R.lost) + "</em> of the old losses is lost" :
        "<em>" + M(R.lost) + "</em> lost, " + M(R.kept) + " kept";
      return {
        verdict: verdict,
        sub: "Section 119(3): with a change in shareholding in " + fy(cy) + ", each earlier year’s loss is kept only if that year’s shareholders still hold at least " + MIN + "% of the votes" + (isFinite(inc) ? ", or, for an eligible start-up, every one of them still holds the same shares and the loss is within its first " + SUY + " years" : "") + ".",
        n: { kept: R.kept, lost: R.lost, later: R.later, rule: 3 },
        rows: [["Losses tested", total - R.later], ["Kept", R.kept], ["Lost", R.lost]],
        table: table(R.rows),
        work: work,
        notes: notes.concat([INFO]),
        next: next,
        csv: [["Loss year", "Loss", "Votes still with that year's holders %", "Result"]].concat(R.rows.map(function (o) { return [o.yr, o.amt, o.keep, o.status]; })),
        share: "Shares changed hands in our company: " + M(R.lost) + " of old losses lost, " + M(R.kept) + " kept (section 119(3)).",
        text: "Old losses lost " + M(R.lost) + ", kept " + M(R.kept) + "."
      };
    }
  });
})();

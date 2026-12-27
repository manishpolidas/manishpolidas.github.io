/* NPS partial withdrawal tax checker (tools/nps_partial.py). Income-tax Act, 2025, Schedule III Sl. No. 4: a partial
   withdrawal by an employee, or by the parent or guardian from a minor's account, on PFRDA's terms, is left out of
   income up to 25% of the contributions "made by him". Headline: one 25% limit across all withdrawals, each earlier
   one using up what was left at its date. Tax: TB.tax.total. */
(function () {
  var T = TB.T, M = T.money, SLUG = "nps-partial-withdrawal-tax-checker";
  var PART = 0.25;   // Schedule III Sl. No. 4, column D(b)
  var pos = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<li><a href=\"../" + s + "/\">" + t + "</a></li>"; };
  var WHO = { emp: "Own account, employee", self: "Own account, not an employee", minor: "A minor's account, parent or guardian" };
  var KID = { edu: 1, ill: 1, dis: 1 };   // PFRDA's NPS Vatsalya reasons, as on nps-vatsalya-calculator

  function calc(v) {
    var who = WHO[v.who] ? v.who : "emp", why = v.why || "ill", own = pos(v.own), wd = pos(v.wd);
    var none = { exempt: 0, taxable: 0, tax: 0, left: 0, used: 0 };
    if (!own) return { empty: true, emptySub: "Enter your own contributions so far: the tax-free limit is a share of them.", n: none };
    var terms = v.old3 !== "no" && why !== "none" && !(who === "minor" && !KID[why]), can = terms && who !== "self";
    var limit = Math.round(own * PART), used = 0, sum = 0, yearTax = 0, work = [], notes = [], odd = false, guess = false, cnt = 0;

    work.push(["Whose account", WHO[who], ""]);
    T.list(v, "prev").forEach(function (r) {
      var w = pos(r.pw), c = pos(r.pc);
      if (!w) return;
      cnt++;
      if (!c) { guess = true; c = own; }
      if (c > own) odd = true;
      var e = Math.min(w, Math.max(0, Math.round(c * PART) - used));
      used += e; sum += w;
      var now = r.py === "now", t = now ? w - (who === "self" ? 0 : e) : 0;
      yearTax += t;
      work.push(["Earlier withdrawal " + cnt, M(w) + " when contributions were " + M(c) + ": tax-free part" + (now ? ", this tax year" : ""), e]);
    });
    var left = Math.max(0, limit - used), would = Math.min(wd, left), exempt = can ? would : 0, cur = wd - exempt, taxable = cur + yearTax;
    var apart = Math.min(wd, limit), after = Math.max(0, left - would), need = Math.max(0, Math.ceil((used + wd) / PART) - own);
    var yr = TB.year(), rg = v.rg === "old" ? "old" : "new", age = pos(v.age) || 30, ti = pos(v.ti);
    var tax = taxable ? TB.tax.total(ti + taxable, rg, age, yr) - TB.tax.total(ti, rg, age, yr) : 0;

    work.push(["Limit today", "25% of your own contributions " + M(own), limit]);
    if (cnt) work.push(["Used by earlier withdrawals", "", used]);
    work.push(["Limit left before this withdrawal", "", left]);
    if (wd) work.push(["This withdrawal", "", wd], ["Tax-free", can ? "Schedule III, Sl. No. 4" : "The conditions are not met on these answers", exempt], ["Outside the exemption", "", cur]);
    if (yearTax) work.push(["Earlier this tax year, outside the exemption", "", yearTax]);
    if (taxable) work.push(["Extra tax this year", (rg === "new" ? "New" : "Old") + " regime, on " + M(ti) + " + " + M(taxable) + ", with surcharge and cess", tax]);

    if (who === "self") notes.push("The exemption names “any employee” and the parent or guardian of a minor. It does not name a self-employed subscriber, so this page counts the whole withdrawal as outside it. If it were applied to you, " + M(would) + " of this withdrawal would be tax-free. Section 124(6), which taxes NPS money, speaks of closing or opting out, not a partial withdrawal, so the point is open: ask a chartered accountant before you file.");
    if (v.old3 === "no") notes.push("PFRDA normally asks for three years in NPS first. The exemption needs a withdrawal on PFRDA's terms, so none of this one is counted as tax-free.");
    if (why === "none") notes.push("The exemption needs a reason PFRDA allows, so none of this withdrawal is counted as tax-free.");
    else if (who === "minor" && !KID[why]) notes.push("For a minor's account PFRDA lists the child's education, a specified illness and disability only, so none of this withdrawal is counted as tax-free.");
    if (can && wd && need) notes.push("For all of it to be tax-free, your own contributions would have to be " + M(need) + " higher before you withdraw.");
    if (can && cnt && wd && apart > exempt) notes.push("The Act does not say whether the 25% is one limit for all withdrawals or is tested for each. Tested on its own, " + M(apart) + " of this one would be tax-free. This page uses one limit.");
    if (can && cur) notes.push("PFRDA's own cap is also 25% of your contributions, so a payment above it is unusual: check the figures with your NPS statement.");
    if (guess) notes.push("Where contributions at an earlier date are blank, today's figure is used for that withdrawal.");
    if (odd) notes.push("Contributions at an earlier date are higher than today's; check the figures.");
    if (who === "minor" && cnt >= 2) notes.push("PFRDA allows at most two partial withdrawals from a minor's account before 18. Check the count.");
    notes.push("Leave out your employer's contributions and all growth: the 25% is on what you put in.");

    var nx = [];
    if (taxable) nx.push(a("advance-tax-calculator", "Extra tax to pay? Your advance tax dates"));
    if (who === "minor") nx.push(a("nps-vatsalya-calculator", "What the child's account can still grow to"));
    nx.push(a("pension-scheme-exit-tax-checker", "Closing NPS instead? The rule at exit"));
    var free = "Up to <em>" + M(can ? left : 0) + "</em> can come out tax-free";
    return {
      verdict: who === "self" && (wd || !yearTax) ? (wd ? "Not certain: up to <em>" + M(taxable) + "</em> may be taxed" : "Not certain: the exemption names <em>employees</em>")
        : !wd ? (can ? free : "On these answers <em>nothing</em> is tax-free") : taxable ? "Outside the exemption: <em>" + M(taxable) + "</em>" : "All <em>" + M(exempt) + "</em> is tax-free",
      sub: wd ? M(exempt) + " of this withdrawal is tax-free" + (taxable ? "; up to about " + M(tax) + " extra tax for " + yr + "." : ".") + (can ? " Limit left after it: " + M(after) + "." : "")
        : "Your 25% limit is " + M(limit) + (cnt ? ", with " + M(used) + " already used" : "") + ". Type a withdrawal to test it.",
      rows: [["Tax-free", exempt], ["Outside the exemption", taxable], ["Extra tax", tax], ["Limit left after this", can ? after : 0]],
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.join("") + "</ul></div>",
      n: { exempt: exempt, taxable: taxable, tax: tax, left: left, used: used, after: after, need: need, apart: apart, would: would, limit: limit },
      text: "NPS partial withdrawal, " + yr + ": tax-free " + M(exempt) + ", outside the exemption " + M(taxable) + ", extra tax " + M(tax) + ".",
      csv: [["Item", "Amount"], ["Own contributions", own], ["25% limit", limit], ["Earlier withdrawals", sum], ["Limit used earlier", used], ["This withdrawal", wd], ["Tax-free", exempt], ["Outside the exemption", taxable], ["Extra tax", tax]]
    };
  }
  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();

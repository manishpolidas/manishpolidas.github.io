/* Life premium 80C cap checker: Schedule XV, paragraphs 1(a) and 2, and section 123 of the Income-tax Act, 2025 (old 80C),
   policy by policy: whose life, the 20%, 10% or 15% cap on the premium by issue date and health, then the shared limit
   (TB.tax.L.c80). Tax saved from TB.care.save. Page: tools/life_premium_cap.py. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L, R = Math.round, SLUG = "life-premium-80c-cap-checker";
  var amt = function (x) { return Math.max(0, R(TB.tax.parse(x, {}) || 0)); };
  var WHO = { me: "you", sp: "your spouse", ch: "your child", par: "your parent", oth: "someone else" };
  var OK = { me: 1, sp: 1, ch: 1 };

  // Percentage of the sum assured that counts, and why (paragraph 2(1)(a) to (c)). d is YYYY-MM-DD.
  function cap(d, health) {
    var special = health === "dis" || health === "ill";
    if (d <= "2012-03-31") return { p: 20, why: "Issued on or before 31 March 2012" };
    if (special && d >= "2013-04-01") return { p: 15, why: "Issued on or after 1 April 2013, " + (health === "dis" ? "person with a disability" : "person with a listed illness") };
    return { p: 10, why: special ? "Issued before 1 April 2013, so the 15% cap does not apply" : "Issued on or after 1 April 2012" };
  }

  function calc(v) {
    var list = T.list(v, "pol").map(function (r) {
      return { who: WHO[r.who] ? r.who : "me", d: /^\d{4}-\d\d-\d\d$/.test(r.date || "") ? r.date : "", sum: amt(r.sum), prem: amt(r.prem), h: r.health || "no" };
    }).filter(function (p) { return p.sum || p.prem || p.d; });
    var full = list.filter(function (p) { return p.prem && (!OK[p.who] || (p.d && p.sum)); });
    if (!full.length) return { empty: true, emptySub: "Enter each policy’s issue date, sum assured and the premium you pay this year.", n: { ok: 0, ded: 0, saved: 0 } };

    var paid = 0, ok = 0, over = 0, wrong = 0, miss = 0, special = false, rows = [], work = [], fix = [], n = {};
    list.forEach(function (p, i) {
      var name = "Policy " + (i + 1) + " (" + WHO[p.who] + ")", got = 0, why, c = null;
      if (full.indexOf(p) < 0) { miss++; rows.push([name, p.prem, "", "", "", "Not counted yet: enter the " + (!p.prem ? "premium" : !p.d ? "issue date" : "sum assured")]); n["a" + (i + 1)] = 0; return; }
      paid += p.prem;
      if (!OK[p.who]) { wrong += p.prem; why = "Only a policy on your own life, your spouse’s or your child’s counts"; }
      else {
        c = cap(p.d, p.h); var lim = p.sum * c.p / 100;
        got = Math.min(p.prem, R(lim)); why = c.why; over += p.prem - got;
        if (c.p === 15 || p.h !== "no") special = true;
        work.push([name + ": cap", c.p + "% of " + M(p.sum), R(lim)], [name + ": counts", "Lower of the premium and the cap", got]);
        if (p.prem > got) fix.push(name + ": this premium counts in full only with a sum assured of at least " + M(Math.ceil(p.prem * 100 / c.p)) + ".");
        n["p" + (i + 1)] = c.p;
      }
      ok += got; n["a" + (i + 1)] = got;
      rows.push([name, p.prem, c ? c.p + "%" : "None", got, p.prem - got, why]);
    });

    var other = amt(v.other), room = Math.max(0, L.c80 - other), ded = Math.min(ok, room), full80 = ok - ded;
    work.push(["Premiums that pass the cap", "", ok], ["Room in the shared limit", M(L.c80) + " less " + M(Math.min(other, L.c80)) + " already used", room], ["Deductible premium", "Lower of the two", ded]);
    var inc = amt(v.inc), tax = inc ? TB.care.save(inc, Math.min(ded, inc), +v.age || 0) : null;
    if (tax) work.push(["Tax without it", "Old regime on " + M(inc), tax.before], ["Tax with it", "", tax.after], ["Tax saved", "", tax.saved]);

    var hints = [], notes = [];
    if (miss) hints.push("<b>Some policies are incomplete.</b> They are left out until you fill the issue date, sum assured and premium.");
    if (over) hints.push("<b>" + M(over) + " is over the cap.</b> That part gets no deduction in any year. A premium this high can also make the maturity payout taxable: check it with the <a href=\"../life-insurance-maturity-tax-calculator/\">life insurance payout checker</a>.");
    if (full80) hints.push("<b>" + M(full80) + " finds no room.</b> It passes the cap, but the " + M(L.c80) + " limit shared with your other 80C items is full.");
    if (special) notes.push("The 15% cap is for a person with a disability or severe disability as in section 154, or an illness listed in the rules under section 128. Keep the medical certificate. The Act does not say what happens if the disability or illness began after the policy was issued, so ask your insurer or a tax adviser in that case.");
    if (wrong) notes.push("Your parents, brothers, sisters and in-laws are not on the list for life insurance, even if they depend on you.");
    notes.push("Use the lowest sum assured at any time in the policy. Leave out bonuses and any premiums the insurer promises to return.",
      "Old regime only. Information, not advice: your policy papers decide what stands if the return is checked.");

    n.ok = ok; n.ded = ded; n.over = over; n.wrong = wrong; n.noroom = full80; n.saved = tax ? tax.saved : 0;
    var next = fix.concat(["Keep the policy schedule and this year’s premium receipts.",
      "Before you stop a policy, check its age: ending it in the first two years can bring old deductions back as income.",
      "Compare the two regimes before you count on this deduction."]);
    return {
      n: n,
      verdict: "Deductible premium: <em>" + M(ded) + "</em>",
      sub: "Of " + M(paid) + " paid, " + M(ok) + " passes the sum assured cap. " + (tax ? "The deduction saves about " + M(tax.saved) + " in the old regime." : "Enter your income to see the tax it saves in the old regime."),
      rows: [["Premium paid", paid], ["Over the cap", over], wrong ? ["On a life that does not count", wrong] : null, full80 ? ["No room in the shared limit", full80] : null, ["Deductible premium", ded], tax ? ["Tax saved", tax.saved] : null].filter(Boolean),
      hint: hints.join("<br>"),
      table: { head: ["Policy", "Premium", "Cap", "Counts", "Does not count", "Why"], rows: rows.map(function (r) { return { cls: r[4] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Total", paid, "", ok, paid - ok, ""] },
      work: work, notes: notes,
      next: '<p><b>Next steps</b></p><ul class="lp-l"><li>' + next.join("</li><li>") + "</li></ul>",
      share: "Life insurance premium check (section 123, old 80C): " + T.strip(M(ded)) + " deductible of " + T.strip(M(paid)) + " paid.",
      csv: [["Policy", "Premium", "Cap", "Counts", "Does not count", "Why"]].concat(rows)
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();

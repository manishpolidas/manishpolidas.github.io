/* AOP / BOI member tax: Income-tax Act, 2025, sections 309 to 311 and 190. Rate: the maximum marginal rate when the
   members' shares are not known (311(1)) or any member's own income, without the share, is above the amount not
   taxed for that member (311(3)(a)); else the slab rates (no rebate, an individual's only). Shares (309(2)): payments
   to members off the total income, the balance split in the shares, each member's payment added back; less the
   member's interest on money borrowed to invest (309(4)). Taxed again (310): nil-tax AOP, the share is taxed as the
   member's income; AOP at the maximum marginal rate, the share is left out; otherwise it is counted, with the
   section 190 relief at the average rate. Rates: TB.tax.slabsFor, TB.tax.AOP, TB.tax.L.cess; members: TB.tax.total. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var pctv = function (x) { var n = parseFloat(String(x == null ? "" : x).replace(/[%,\s]/g, "")); return n > 0 ? Math.min(100, n) : 0; };
  var ul = function (a) { return '<ul class="ab-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
  var AGE = { "new": 30, old: 30, old60: 60, old80: 80 };

  function slabs(rg, age) { return TB.tax.slabsFor(rg, age || 30, true, TB.year()).map(function (b) { return [b.to, b.rate]; }); }
  function slabTax(x, s) {
    var t = 0, prev = 0;
    s.forEach(function (b) { if (x > prev) t += (Math.min(x, b[0]) - prev) * b[1]; prev = b[0]; });
    return t;
  }
  // base(x) plus surcharge by the highest line passed (capped), with marginal relief at each line, then cess.
  function withSur(x, base, sur, cap) {
    if (!(x > 0)) return 0;
    var at = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = Math.min(l[1], cap); }); return s; };
    var tot = base(x) * (1 + at(x));
    sur.forEach(function (l) { if (x > l[0]) tot = Math.min(tot, base(l[0]) * (1 + at(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }
  function memberTax(kd, x) { return TB.tax.total(x, kd === "new" ? "new" : "old", AGE[kd], TB.year()); }

  function calc(v) {
    var A = TB.tax.AOP, ti = amt(v.ti), rg = v.rg === "old" ? "old" : "new", known = v.sh !== "unk", cos = !!v.cos;
    var mem = T.list(v, "m").map(function (r, i) {
      return { nm: String(r.nm || "").trim() || "Member " + (i + 1), pct: pctv(r.pct), pay: amt(r.pay),
        kd: AGE[r.kd] ? r.kd : (r.kd === "ent" ? "ent" : "new"), oth: amt(r.oth), bint: amt(r.bint) };
    }).filter(function (m) { return m.pct || m.pay || m.oth; });
    if (!ti) return { empty: true, emptySub: "Enter the total income of the AOP or BOI to see its tax and each member's share.", n: { tax: 0, mmr: 0 } };

    var S = slabs(rg), top = S[S.length - 1][1], sur = cos ? A.coSur : A.sur, cap = rg === "new" ? A.cap202 : 1;
    var work = [], notes = [], over = [];
    mem.forEach(function (m) {
      var free = m.kd === "ent" ? 0 : slabs(m.kd === "new" ? "new" : "old", AGE[m.kd])[0][0];
      if (m.oth > free) over.push(m.nm + " (" + M(m.oth) + " against " + M(free) + " not taxed)");
    });
    var mmr = !known || over.length > 0;
    var why = !known ? "The members' shares are not fixed or not known (section 311(1))."
      : over.length ? "A member's own income is above the amount not taxed for them: " + over.join("; ") + " (section 311(3)(a))."
      : "The shares are known and no member's own income is above the amount not taxed for them, so slab rates apply.";
    var tax = mmr ? withSur(ti, function (x) { return x * top; }, sur, cap) : withSur(ti, function (x) { return slabTax(x, S); }, sur, cap);
    work.push(["AOP's total income", "", ti],
      [mmr ? "Tax at the maximum marginal rate" : "Tax at slab rates", (mmr ? Math.round(top * 100) + "% of all of it" : (rg === "new" ? "New" : "Old") + " regime slabs, no rebate") + ", with surcharge and cess", tax]);

    // Shares (section 309(2)) and what happens to them (section 310).
    var rows = [], csv = [["Member", "Share %", "Share of income", "In the member's return", "Member's extra tax"]], n = { tax: tax, mmr: mmr ? 1 : 0, share: [], extra: [] };
    var sumPct = mem.reduce(function (s, m) { return s + m.pct; }, 0), payT = mem.reduce(function (s, m) { return s + m.pay; }, 0);
    var bal = ti - payT, canSplit = known && sumPct > 0;
    if (canSplit) work.push(["Less paid to members", "Interest, salary, bonus, commission", -payT], ["Balance split in the shares", "", bal]);
    mem.forEach(function (m) {
      var sh = canSplit ? Math.round(bal * m.pct / 100) + m.pay : null, net = sh == null ? null : sh - m.bint, how, extra = null;
      if (sh == null) how = mmr ? "Left out: the AOP paid the maximum marginal rate" : "Not worked out";
      else if (!tax) how = "Taxed as your income (section 310(2))";
      else if (mmr) how = "Left out of your total income (section 310(3)(a))";
      else how = "Counted for the rate, no tax on it (section 310(3)(b), section 190)";
      if (net != null && m.kd !== "ent") {
        var t0 = memberTax(m.kd, m.oth);
        if (!tax && net > 0) extra = memberTax(m.kd, m.oth + net) - t0;
        else if (tax && !mmr && net > 0) { var t1 = memberTax(m.kd, m.oth + net); extra = Math.max(0, Math.round(t1 - t1 * net / (m.oth + net)) - t0); }
        else extra = 0;
      }
      if (net != null) work.push([m.nm + ": share", Math.round(m.pct * 100) / 100 + "% of " + M(bal) + (m.pay ? " + " + M(m.pay) + " paid to them" : "") + (m.bint ? " − " + M(m.bint) + " interest on borrowed capital" : ""), net]);
      n.share.push(net == null ? 0 : net); n.extra.push(extra == null ? 0 : extra);
      rows.push({ cls: extra > 0 ? "hi" : "", cells: [m.nm, m.pct ? Math.round(m.pct * 100) / 100 + "%" : "—", net == null ? "—" : net, how, extra == null ? "—" : extra] });
      csv.push([m.nm, m.pct, net == null ? "" : net, how, extra == null ? "" : extra]);
      if (net != null && net < 0) notes.push(m.nm + "'s share is a loss: it is split across the heads of income as the AOP's was (section 309(3)); ask your adviser how it can be set off.");
    });

    notes.unshift(why);
    if (known && sumPct > 0 && Math.abs(sumPct - 100) > 0.01) notes.push("The shares add up to " + Math.round(sumPct * 100) / 100 + "%, not 100%; the split above follows them as entered.");
    if (!known) notes.push("With shares not fixed, no member's share is worked out; the AOP pays the maximum marginal rate and the shares stay out of the members' total income.");
    if (mem.some(function (m) { return m.kd === "ent"; })) notes.push("A company, firm or other entity member's own tax is not worked out here. If its rate is above the maximum marginal rate, the AOP pays that rate on its part (section 311(2), (3)(b)).");
    if (cos) notes.push("Every member a company: the surcharge stops at the lower cap for such an AOP.");
    notes.push("The maximum marginal rate is taken as the top slab rate with the surcharge for the AOP's own income level (section 2(70)); check with your adviser.");
    notes.push("Information, not advice. Not the Income Tax Department.");

    var steps = ["Keep the agreement that fixes each member's share: without it the AOP pays the maximum marginal rate.",
      "The AOP files its own return; each member shows the share in their return as exempt or included, as above."];
    if (over.length) steps.push("Compare the tax with a firm or company structure: see the structure comparison.");

    return {
      n: n,
      verdict: "The AOP's tax: <em>" + M(tax) + "</em>",
      sub: mmr ? "At the maximum marginal rate. " + (over.length ? "A member's own income is above the amount not taxed." : "The members' shares are not known.") : "At slab rates: the members' shares are known and no member's own income is above the amount not taxed.",
      table: canSplit ? { head: ["Member", "Share", "Share of income", "In the member's return", "Member's extra tax"], rows: rows } : null,
      rows: [["Rate", mmr ? "Maximum marginal rate" : "Slab rates"], ["AOP's tax", tax]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "AOP tax: " + T.strip(M(tax)) + (mmr ? " at the maximum marginal rate." : " at slab rates."),
      csv: csv
    };
  }

  TB.calc["aop-boi-member-tax-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "aop-boi-member-tax-calculator") TB.tool({ calc: calc });
})();

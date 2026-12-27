/* Before you buy a life insurance policy (tools/policy_before_buy.py): would the maturity money be tax-free? Income-tax Act,
   2025, Schedule II, Sl. No. 2, row 5 (policies issued from 1 April 2023): the yearly premium against the sum assured, then
   the total yearly premium on all such policies. A payout on death is outside both tests. Tax from TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money, SLUG = "policy-exemption-before-you-buy";
  var LIMIT = { trad: 500000, ulip: 250000 }, FROM = { trad: "2023-04-01", ulip: "2021-02-01" };
  var KIND = { trad: "traditional policies", ulip: "ULIPs" }, SINCE = { trad: "1 April 2023", ulip: "1 February 2021" };
  var pos = function (x) { return Math.max(0, +x || 0); };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  // The share of the sum assured a premium may reach, by issue date (rows 1 to 5 of the table); 0 when no test applies.
  function share(d, special) {
    return d && d < "2003-04-01" ? 0 : d && d < "2012-04-01" ? 20 : special && (!d || d >= "2013-04-01") ? 15 : 10;
  }

  function calc(v) {
    var kind = v.kind === "ulip" ? "ulip" : "trad", prem = Math.round(pos(v.prem)), sum = Math.round(pos(v.sum)), ifsc = !!v.ifsc;
    var none = { free: -1, minsum: 0, maxprem: 0 };
    if (!prem) return { empty: true, emptySub: "Enter the yearly premium quoted for the new policy.", n: none };
    var p = v.health === "yes" ? 15 : 10, lim = LIMIT[kind], used = 0, odd = 0, held = [], tot = { trad: 0, ulip: 0 }, rows = [], notes = [], fix = [];

    T.list(v, "ex").forEach(function (r) {
      var q = amt(r.exp), d = /^\d{4}-\d\d-\d\d$/.test(r.exd || "") ? r.exd : "", k = r.exk === "ulip" ? "ulip" : "trad";
      if (!q) return;
      var h = { k: k, q: q, s: amt(r.exs), p: share(d, r.exh === "yes"), in: !d || d >= FROM[k], no: r._i };
      held.push(h);
      if (h.in) tot[k] += q;
      if (k !== kind) { odd++; return; }
      if (!h.in) return;
      if (!d) notes.push("A policy you hold has no issue date, so it is counted. If it was issued before " + SINCE[k] + ", it does not count.");
      used += q;
    });
    var room = ifsc ? Infinity : Math.max(0, lim - used), minsum = Math.ceil(prem * 100 / p), cap = Math.floor(sum * p / 100);
    var ok1 = sum ? prem * 100 <= sum * p : null, ok2 = prem <= room, total = used + prem;
    var maxprem = sum ? Math.min(cap, room) : ifsc ? 0 : room, free = ok1 === null ? (ok2 ? -1 : 0) : ok1 && ok2 ? 1 : 0;

    var bad = 0, n = {};
    var need = function (q, s, pc) { return pc ? (s ? T.pct(q / s) + " of cover, limit " + pc + "%" : "No sum assured entered") : "No test for its date"; };
    rows.push({ cls: free === 1 ? "" : "hi", cells: ["The new policy", prem, need(prem, sum, p), ifsc ? "No limit" : M(total) + " of " + M(lim),
      free === 1 ? "Tax-free" : free ? "Needs cover of " + M(minsum) : "Taxable"] });
    held.forEach(function (h, i) {
      var t0 = tot[h.k], t1 = t0 + (h.k === kind && !ifsc ? prem : 0), L = LIMIT[h.k], fail = h.p && h.s && h.q * 100 > h.s * h.p;
      var res = fail ? "Taxable" : h.in && t0 > L ? "Over the limit already: may be taxable" : h.in && t1 > L ? "Tax-free now, at risk if you buy" : h.p && !h.s ? "Enter its sum assured" : "Tax-free";
      if (fail) bad++;
      n["h" + (i + 1)] = fail ? 0 : h.in && t1 > L ? 2 : h.p && !h.s ? -1 : 1;
      rows.push({ cls: res === "Tax-free" ? "" : "hi", cells: ["Policy " + (i + 1) + " you hold (" + (h.k === "ulip" ? "ULIP" : "traditional") + ")", h.q, need(h.q, h.s, h.p),
        h.in ? M(t1) + " of " + M(L) : "Not counted: older", res] });
    });
    rows.forEach(function (r) { r.cells.splice(1, 0, r.cells.pop()); }); // the answer second, in view on a phone
    if (bad) notes.push("A policy you hold that fails the cover test is still counted in the total here. The Act’s table does not say to leave it out.");

    var verdict, sub, hint = [];
    if (free === 1) {
      verdict = "As quoted, the maturity money looks <em>tax-free</em>";
      sub = "The premium is within " + p + "% of the sum assured" + (ifsc ? "." : ", and your total of " + M(total) + " a year is within " + M(lim) + ".");
    } else if (free === -1) {
      verdict = "It needs cover of at least <em>" + M(minsum) + "</em> to be tax-free";
      sub = "The premium must stay within " + p + "% of the sum assured. Ask for the sum assured on the quote and enter it.";
    } else {
      verdict = "As quoted, the maturity money would be <em>taxable</em>";
      sub = [ok1 === false ? "The premium is more than " + p + "% of the sum assured." : "", !ok2 ? "Your total of " + M(total) + " a year is over the " + M(lim) + " limit for " + KIND[kind] + "." : ""].filter(Boolean).join(" ");
    }
    if (ok1 === false) fix.push("Ask for cover of at least " + M(minsum) + " for this premium" + (cap ? ", or bring the premium down to " + M(cap) + " a year" : "") + ".");
    if (!ok2) fix.push(room ? "Keep this premium to " + M(room) + " a year, the room left under the limit." : "No room is left under the limit, so another policy of this kind would not be tax-free on maturity.");
    if (!ok2) fix.push("Splitting it into smaller policies does not help. The limit is on the total.");
    if (!ok2 && used && used <= lim) hint.push("<b>It could affect policies you already hold.</b> They total " + M(used) + " a year, within the limit. With this one the total is " + M(total) + ", and the Act’s table does not say which policy then loses the exemption.");
    if (free === 1 && !ifsc && room - prem > 0) hint.push("<b>Room left:</b> " + M(room - prem) + " a year for more " + KIND[kind] + " later.");
    if (free !== 0) fix.push("Check the premium for every year of the policy, not only the first. The highest one is tested.");
    fix.push("Get the sum assured, the premium and the policy type in the written benefit illustration before you pay.",
      "Compare the return after tax with other choices, and the cover with a plain term plan.");

    // Optional: the tax if this policy is the one taxed.
    var mat = pos(v.mat), yrs = pos(v.yrs), work = [["Smallest sum assured for this premium", M(prem) + " ÷ " + p + "%", minsum]], gain = 0, extra = 0, est = mat > 0 && yrs > 0;
    if (sum) work.push(["Largest premium for this sum assured", p + "% of " + M(sum), cap]);
    if (!ifsc) work.push(["Yearly premium on policies you hold", "Same kind, issued from " + SINCE[kind], used], ["Room under the limit", M(lim) + " less that", room]);
    if (est) {
      var paid = prem * yrs, cl = kind === "trad" ? Math.min(paid, pos(v.claimed)) : 0;
      gain = Math.max(0, Math.round(mat - (paid - cl)));
      work.push(["Premiums over the term", M(prem) + " × " + yrs, paid]);
      if (cl) work.push(["Premiums you claim as a deduction", "These cannot be taken off the payout again", -cl]);
      work.push(["Taxable part if not tax-free", "Maturity amount less the premiums that count", gain]);
      if (kind === "trad") {
        var o = { regime: v.reg === "old" ? "old" : "new", year: TB.year(), age: +v.age || 40, other: pos(v.inc) }, before = TB.tax.compute(o).total;
        o.other += gain;
        extra = Math.max(0, TB.tax.compute(o).total - before);
        work.push(["Tax on it at today’s rates", "On top of income of " + M(pos(v.inc)), extra]);
        notes.push("The tax estimate uses today’s rates and your income today. The rates in the year it matures may differ.");
      } else notes.push("A ULIP that fails is taxed as capital gains (section 67(5)). The rate depends on the fund and how long you hold it, so only the gain is shown.");
    }
    if (kind === "ulip") notes.push("ULIPs from 1 February 2021 to 31 March 2023 sit in one row of the Act’s table and later ones in the next. This page adds them together, the careful reading.");
    if (odd) notes.push("Policies of the other kind are not added in: traditional policies and ULIPs have separate limits.");
    if (ifsc) notes.push("The total premium limit is lifted only for a policy issued by an International Financial Services Centre Insurance Office on or after 1 April 2025. Ask the insurer to confirm that in writing.");
    if (p === 15) notes.push("The 15% limit is for cover on the life of a person with a disability (section 154) or an illness listed in the rules. Keep the certificate.");
    notes.push("A payout on death is tax-free whichever test fails. This is only about maturity money.");
    notes.push("Whether the yearly premium itself gets a deduction is a separate question: see the " + a("life-premium-80c-cap-checker", "premium deduction checker") + ".");

    return {
      verdict: verdict, sub: sub, hint: hint.join("<br>"),
      rows: [["Smallest sum assured for this premium", minsum], sum || !ifsc ? ["Largest yearly premium that stays tax-free", maxprem] : null,
        ifsc ? null : ["Room left before this policy", room], est ? ["Taxable part, if not tax-free", gain] : null, est && kind === "trad" ? ["Tax on it, if not tax-free", extra] : null].filter(Boolean),
      table: { head: ["Policy", "Maturity money", "Yearly premium", "Premium against cover", "Total for its kind"], rows: rows },
      work: work, notes: notes,
      next: '<p><b>Before you sign</b></p><ul class="pb-l"><li>' + fix.join("</li><li>") + "</li></ul>",
      n: Object.assign(n, { free: free, minsum: minsum, maxprem: maxprem, room: ifsc ? -1 : room, used: used, total: total, gain: gain, extra: extra }),
      text: T.strip(verdict) + ". Smallest sum assured " + M(minsum) + ".",
      csv: [["Policy", "Maturity money", "Yearly premium", "Premium against cover", "Total for its kind"]].concat(rows.map(function (r) { return r.cells; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

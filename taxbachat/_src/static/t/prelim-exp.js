/* Preliminary expenses write-off: section 44 of the Income-tax Act, 2025 (old 35D), a fifth a year for five tax years
   within 5% of the project cost or, for an Indian company, of the capital employed; section 52(1) Table Sl. Nos. 1 and
   2 (old 35DD, 35DDA), five equal instalments for amalgamation or demerger costs and voluntary retirement payments.
   The figures of the law come from tools/prelim_expenses.py through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), R = D.rule, NOW = R.now, N = R.share;
  function ty(y) { return y + "-" + String(y + 1).slice(2); }
  function yr(s) { var y = parseInt(s, 10); return D.years.indexOf(y) >= 0 ? y : NOW; }
  function amt(x) { return Math.max(0, Math.round(+x || 0)); }
  // Five equal instalments, rounded to the rupee; the last year takes the odd rupees so they add up.
  function sched(total, y0) {
    var a = Math.round(total / N), o = {};
    for (var i = 0; i < N; i++) o[y0 + i] = i < N - 1 ? a : total - a * (N - 1);
    return o;
  }

  TB.tool({
    render: function (r, v, ctx) {
      if (!ctx.form) return;
      var e = v.ent || "co";
      ctx.form.querySelectorAll(".pe-k").forEach(function (el) { el.hidden = el.getAttribute("data-k") !== e; });
    },
    calc: function (v) {
      var g = v._given || {}, ent = { co: 1, coop: 1, oth: 1, nr: 1 }[v.ent] ? v.ent : "co", co = ent === "co";
      var rep = amt(v.rep), legal = amt(v.legal), moa = co ? amt(v.moa) : 0, issue = co ? amt(v.issue) : 0;
      var items = rep + legal + moa + issue, vrs = amt(v.vrs), amal = co ? amt(v.amal) : 0;
      if (!items && !vrs && !amal) return { empty: true, emptySub: "Enter the costs, and the project cost for the 5% cap." };
      var proj = amt(v.proj), cape = co && g.capemp ? amt(v.capemp) : 0;
      if (items && !g.proj && !cape) return { empty: true, emptySub: "Enter the cost of the project: the 5% cap is worked out on it." };

      var y44 = yr(v.y44), yv = yr(v.yvrs), ya = yr(v.yamal), ext = v.case === "ext";
      var cP = Math.round(proj * R.cap / 100), cC = Math.round(cape * R.cap / 100), useC = cC > cP, cap = Math.max(cP, cC);
      var why = "", ok = true;
      if (ent === "nr") { ok = false; why = "Section 44 is only for an Indian company or a person other than a company who is resident in India: a non-resident or a foreign company gets no deduction for these costs."; }
      else if (ent === "oth" && !v.aud) { ok = false; why = "Without the accounts for the year(s) of spending audited before the tax audit date, and the report in Form No. 6, a person other than a company or co-operative society gets no deduction (section 44(6))."; }
      var a44 = ok ? Math.min(items, cap) : 0, over = ok ? items - a44 : 0;

      var s44 = a44 ? sched(a44, y44) : {}, sv = vrs ? sched(vrs, yv) : {}, sa = amal ? sched(amal, ya) : {};
      var ys = [];
      [[a44, y44], [vrs, yv], [amal, ya]].forEach(function (p) { if (p[0]) for (var i = 0; i < N; i++) if (ys.indexOf(p[1] + i) < 0) ys.push(p[1] + i); });
      ys.sort(function (a, b) { return a - b; });
      var rows = [], csv = [["Tax year", "Section 44", "Voluntary retirement", "Amalgamation or demerger", "Total"]];
      ys.forEach(function (y) {
        var a = s44[y] || 0, b = sv[y] || 0, c = sa[y] || 0;
        var lab = ty(y) + (y < NOW ? " (1961 Act)" : y === NOW ? " (this year)" : "");
        rows.push({ cls: y === NOW ? "hi" : "", cells: [lab, a, b, c, a + b + c] });
        csv.push([ty(y), a, b, c, a + b + c]);
      });
      var n44 = s44[NOW] || 0, nv = sv[NOW] || 0, na = sa[NOW] || 0, now = n44 + nv + na, total = a44 + vrs + amal;
      var rate = g.rate ? Math.max(0, Math.min(100, +v.rate || 0)) : null, tax = rate == null ? null : Math.round(now * rate / 100);
      var left = 0; ys.forEach(function (y) { if (y > NOW) left += (s44[y] || 0) + (sv[y] || 0) + (sa[y] || 0); });

      var verdict = now ? "<em>" + T.money(now) + "</em> deductible in 2026-27"
        : total ? "<em>" + T.money(total) + "</em> written off over five years" : "No deduction under section 44";
      var sub = [];
      if (a44) sub.push(T.money(a44) + " of set-up costs at " + T.money(Math.round(a44 / N)) + " a year from " + ty(y44) + " to " + ty(y44 + N - 1) + ".");
      if (over) sub.push(T.money(over) + " is above the " + R.cap + "% cap and not deductible under section 44.");
      if (!ok && items) sub.push(why);
      if (total && !now) sub.push("None of it falls in 2026-27.");
      if (left) sub.push(T.money(left) + " is left for the years after 2026-27.");
      if (tax != null && now) sub.push("At " + T.pct(rate / 100, 2) + ", the 2026-27 deduction saves about " + T.money(tax) + " of tax.");

      var base = useC ? "capital employed" : "cost of the project";
      var work = [];
      if (items) {
        work.push(["Section 44 costs", "Reports and surveys " + T.money(rep) + ", legal " + T.money(legal) + (co ? ", Articles and registration " + T.money(moa) + ", issue costs " + T.money(issue) : ""), items]);
        work.push(["5% cap", R.cap + "% of the " + base + " (" + T.money(useC ? cape : proj) + ")" + (co && cape ? "; the company’s option, the higher of " + T.money(cP) + " and " + T.money(cC) : ""), cap]);
        work.push(["Written off under section 44", ok ? "The lower of the two" : "Not allowed", a44]);
        if (a44) work.push(["Each year", "One fifth, from " + ty(y44) + (ext ? ", the year the extension was completed or the new unit started" : ", the year the business started"), Math.round(a44 / N)]);
      }
      if (vrs) work.push(["Voluntary retirement payments", "Five equal instalments from " + ty(yv) + ", the year paid (section 52(1) Table, Sl. No. 2)", Math.round(vrs / N)]);
      if (amal) work.push(["Amalgamation or demerger costs", "Five equal instalments from " + ty(ya) + " (section 52(1) Table, Sl. No. 1)", Math.round(amal / N)]);
      work.push(["Deduction for 2026-27", "", now]);
      if (tax != null) work.push(["Tax saved in 2026-27", "At the " + T.pct(rate / 100, 2) + " you entered", tax]);

      var notes = ["Section 44 (old 35D) and section 52(1) Table, Sl. Nos. 1 and 2 (old 35DD and 35DDA) of the Income-tax Act, 2025: allowed in both regimes, as we read section 202(2)(a). A cost claimed here can’t be claimed again under another section (sections 44(9), 52(4)(b))."];
      if (rep && ok) notes.push("File the statement of the reports, surveys and engineering costs in Form No. 5 one month before your return’s due date, for each tax year (section 44(3), rule 27).");
      if (ent === "oth" && ok && items) notes.push("Your accounts must be audited before the tax audit date, with the report in Form No. 6 for the first year of the claim (section 44(6), rule 28).");
      if (ys.length && ys[0] < NOW) notes.push("Years before 2026-27 fell under the 1961 Act. How the 2025 Act carries the years left over is not checked here: confirm with a chartered accountant.");
      if (!ok && items) notes.push(why);
      if (!co && (amt(v.amal) || amt(v.moa) || amt(v.issue))) notes.push("Company formation, issue and merger costs count only for an Indian company: left out.");

      return {
        verdict: verdict, sub: sub.join(" "),
        rows: [
          items ? ["Set-up or expansion costs (section 44)", items] : null,
          items ? ["5% cap, on the " + base, cap] : null,
          items ? ["Written off under section 44", a44] : null,
          over ? ["Above the cap: not deductible", over] : null,
          vrs ? ["Voluntary retirement payments (section 52)", vrs] : null,
          amal ? ["Amalgamation or demerger costs (section 52)", amal] : null,
          ["Total written off over the years", total],
          ["Deduction for 2026-27", now],
          left ? ["Left for later years", left] : null,
          tax != null ? ["Tax saved in 2026-27", tax] : null
        ].filter(Boolean),
        table: rows.length ? { head: ["Tax year", "Section 44", "Voluntary retirement", "Amalgamation or demerger", "Total"], rows: rows } : null,
        work: work, notes: notes,
        n: { items: items, cap: cap, a44: a44, over: over, vrs: vrs, amal: amal, total: total, now: now, n44: n44, nv: nv, na: na,
             left: left, tax: tax == null ? -1 : tax, ok: ok ? 1 : 0, useCap: useC ? 1 : 0, first: ys.length ? ys[0] : 0, last: ys.length ? ys[ys.length - 1] : 0 },
        share: now ? "My preliminary expenses write-off for 2026-27: " + T.money(now) + "." : "My preliminary expenses write-off: " + T.money(total) + " over five years.",
        csv: csv
      };
    }
  });
})();

/* School fees 80C checker: Schedule XV, paragraph 1(q), and section 123 of the Income-tax Act, 2025 (old 80C). Tuition
   only, any two children of each parent, what each parent paid, then the shared limit (TB.tax.L.c80) for each.
   With both incomes it also tries every pair of children for each parent and every split, in steps of ₹5,000, and keeps
   the one that saves the household most (as static/t/couple-split.js does for other items). Tax from TB.care.save.
   Page: tools/school_fees_80c.py. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L, R = Math.round, SLUG = "school-fees-80c-checker", STEP = 5000;
  var amt = function (x) { return Math.max(0, R(TB.tax.parse(x, {}) || 0)); };
  var BAD = { abroad: "School or college outside India", part: "Not full-time education", coach: "Coaching or private tuition, not a school or college" };
  var sum = function (xs) { return xs.reduce(function (a, b) { return a + b; }, 0); };

  // Every choice of at most two children (indexes into fees).
  function pairs(k) {
    var out = [[]];
    for (var i = 0; i < k; i++) { out.push([i]); for (var j = i + 1; j < k; j++) out.push([i, j]); }
    return out;
  }
  // The two children with the most tuition paid by this parent.
  function topTwo(xs) {
    return xs.map(function (x, i) { return [x, i]; }).filter(function (x) { return x[0] > 0; })
      .sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; }).slice(0, 2).map(function (x) { return x[1]; });
  }

  function calc(v) {
    var kids = T.list(v, "kid").map(function (r) {
      return { ta: amt(r.ta), tb: amt(r.tb), dev: amt(r.dev), oth: amt(r.oth), bad: BAD[r.kind] || "" };
    }).filter(function (k) { return k.ta + k.tb + k.dev + k.oth > 0; });
    if (!kids.length) return { empty: true, emptySub: "Enter the fees each parent pays for each child this year.", n: { a: 0, b: 0, saved: 0 } };

    var P = ["a", "b"].map(function (k) {
      var inc = amt(v[k + "_inc"]), old = v[k + "_reg"] !== "new", used = amt(v[k + "_oth"]), memo = {};
      return { name: k === "a" ? "First parent" : "Second parent", inc: inc, old: old, used: used, room: old ? Math.max(0, L.c80 - used) : 0, age: +v[k + "_age"] || 0,
        fees: kids.map(function (c) { return c.bad ? 0 : k === "a" ? c.ta : c.tb; }),
        save: function (d) { d = Math.min(d, inc); if (!inc || !old || d <= 0) return 0; return d in memo ? memo[d] : (memo[d] = TB.care.save(inc, d, this.age).saved); } };
    });
    var A = P[0], B = P[1], work = [], n = {};
    P.forEach(function (p) {
      p.pick = topTwo(p.fees); p.ok = sum(p.pick.map(function (i) { return p.fees[i]; }));
      p.ded = Math.min(p.ok, p.room); p.saved = p.save(p.ded); p.paid = sum(p.fees);
      if (!p.paid) return;
      work.push([p.name + ": tuition paid", "Schools and colleges that count", p.paid], [p.name + ": two children", "The two with the most tuition paid by this parent", p.ok],
        [p.name + ": room", p.old ? M(L.c80) + " less " + M(Math.min(p.used, L.c80)) + " already used" : "None in the new regime", p.room], [p.name + ": eligible", "Lower of the two", p.ded]);
      if (p.inc) work.push([p.name + ": tax saved", p.old ? "Old regime on " + M(p.inc) : "New regime", p.saved]);
    });

    var dev = 0, oth = 0, bad = 0, rows = kids.map(function (c, i) {
      var t = c.ta + c.tb, why = [], ga = A.pick.indexOf(i) >= 0 ? A.fees[i] : 0, gb = B.pick.indexOf(i) >= 0 ? B.fees[i] : 0;
      dev += c.dev; oth += c.oth;
      if (c.bad) { bad += t; why.push(c.bad); }
      else {
        if (A.fees[i] > ga) why.push("Third child for the first parent");
        if (B.fees[i] > gb) why.push("Third child for the second parent");
        if (!t) why.push("No tuition entered");
      }
      if (c.dev) why.push("development fee or donation left out");
      if (c.oth) why.push("other charges left out");
      n["a" + (i + 1)] = ga; n["b" + (i + 1)] = gb;
      var w = why.join("; ") || "Tuition, full time, in India";
      return ["Child " + (i + 1), t + c.dev + c.oth, ga, gb, t + c.dev + c.oth - ga - gb, w.charAt(0).toUpperCase() + w.slice(1)];
    });

    // Best split of the same tuition between the two parents.
    var fees = kids.map(function (c, i) { return A.fees[i] + B.fees[i]; }), now = A.saved + B.saved, best = null, both = A.inc && B.inc && sum(fees) > 0;
    if (both) {
      var ps = pairs(kids.length), seen = {};
      ps.forEach(function (sa) { ps.forEach(function (sb) {
        var ca = sum(sa.map(function (i) { return fees[i]; })), cb = sum(sb.map(function (i) { return fees[i]; }));
        var u = ca + sum(sb.filter(function (i) { return sa.indexOf(i) < 0; }).map(function (i) { return fees[i]; }));
        var key = ca + "|" + cb + "|" + u;
        if (seen[key]) return;
        seen[key] = 1;
        var ma = Math.min(ca, A.room), mb = Math.min(cb, B.room), xs = [ma, Math.min(ma, Math.max(0, u - mb))];
        for (var x = 0; x < ma; x += STEP) xs.push(x);
        xs.forEach(function (xa) {
          var xb = Math.min(mb, u - xa), s = A.save(xa) + B.save(xb), d = Math.abs(xa - A.ded) + Math.abs(xb - B.ded);
          if (!best || s > best.s + 0.5 || (Math.abs(s - best.s) <= 0.5 && d < best.d)) best = { s: s, d: d, a: xa, b: xb, sa: sa, sb: sb };
        });
      }); });
    }
    var more = best ? Math.max(0, R(best.s - now)) : 0, html = "";
    if (more > 0) {
      // Each parent takes the children only they claim first, then the shared ones.
      var give = kids.map(function () { return [0, 0]; }), left = fees.slice();
      [[best.sa, best.sb, best.a, 0], [best.sb, best.sa, best.b, 1]].forEach(function (g) {
        var need = g[2], put = function (i) { var t = Math.min(need, left[i]); give[i][g[3]] += t; left[i] -= t; need -= t; };
        g[0].filter(function (i) { return g[1].indexOf(i) < 0; }).forEach(put); g.need = need;
        g.put = function () { need = g.need; g[0].filter(function (i) { return g[1].indexOf(i) >= 0; }).forEach(put); };
        best.later = (best.later || []).concat(g.put);
      });
      best.later.forEach(function (f) { f(); });
      var brow = [];
      give.forEach(function (g, i) { if (fees[i]) brow.push(["Child " + (i + 1), g[0], g[1], left[i]]); });
      html = "<h3>The split that saves most</h3>" + T.table({ head: ["Child", "First parent claims", "Second parent claims", "Either pays, no deduction"], rows: brow,
        foot: ["Total", best.a, best.b, sum(left)] });
      work.push(["Best split: tax saved", "Pairs of children and steps of " + M(STEP), R(best.s)]);
    }

    var hints = [], notes = [], third = P.some(function (p) { return p.paid > p.ok; }), total = A.ded + B.ded;
    if (more > 0) hints.push("<b>" + M(more) + " more could be saved.</b> The table “The split that saves most” shows who should pay which tuition. Each parent can claim only what they really pay, so this works for fees you have not paid yet, not for past receipts.");
    P.forEach(function (p) {
      if (p.paid && !p.old) hints.push("<b>" + p.name + " is in the new regime.</b> The tuition they pay earns no deduction.");
      else if (p.ok > p.ded) hints.push("<b>" + p.name + "’s limit is full.</b> " + M(p.ok - p.ded) + " of tuition finds no room in the shared " + M(L.c80) + ".");
    });
    if (third) notes.push("Each parent can count any two children, so parents with three or four children can each claim for a different two.");
    if (oth) notes.push("Transport, hostel, meals, books and similar charges are kept out. The Act names only tuition fees and does not mention exam, library or laboratory fees, so treat those as not covered unless your adviser agrees.");
    notes.push("The Act does not define full-time education or name nursery and play schools. If your child is in one, keep the school’s fee receipt and check before you claim.",
      "Old regime only. Information, not advice: your receipts decide what stands if the return is checked.");

    var tax = A.inc || B.inc;
    n.a = A.ded; n.b = B.ded; n.total = total; n.dev = dev; n.oth = oth; n.bad = bad; n.sa = A.saved; n.sb = B.saved; n.saved = now; n.more = more; n.ba = best ? best.a : 0; n.bb = best ? best.b : 0;
    return {
      n: n,
      verdict: "Tuition you can claim: <em>" + M(total) + "</em>",
      sub: "First parent " + M(A.ded) + ", second parent " + M(B.ded) + ". " + (tax ? "It saves about " + M(now) + " in tax." : "Enter each parent’s income to see the tax it saves and the best split."),
      cmp: [{ label: A.name, value: A.ded }, { label: B.name, value: B.ded }],
      rows: [["Tuition that counts, first parent", A.ded], ["Tuition that counts, second parent", B.ded], dev ? ["Development fees and donations left out", dev] : null, oth ? ["Other charges left out", oth] : null,
        bad ? ["Tuition at a place that does not count", bad] : null, tax ? ["Tax saved", now] : null].filter(Boolean),
      hint: hints.join("<br>"),
      table: { head: ["Child", "Fees paid", "First parent", "Second parent", "Left out", "Why"], rows: rows.map(function (r) { return { cls: r[4] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Before each parent’s limit", sum(rows.map(function (r) { return r[1]; })), A.ok, B.ok, sum(rows.map(function (r) { return r[4]; })), ""] },
      html: html, work: work, notes: notes,
      next: '<p><b>Next steps</b></p><ul class="sf-l"><li>' + ["Ask the school for a receipt that shows tuition on its own line.", "Pay from the account of the parent who will claim, and keep the record.",
        "Pay by 31 March for the fees to count in this tax year.", "Compare the two regimes for each parent before you count on this."].join("</li><li>") + "</li></ul>",
      share: "School fees check (section 123, old 80C): " + T.strip(M(total)) + " of tuition can be claimed between two parents.",
      csv: [["Child", "Fees paid", "First parent", "Second parent", "Left out", "Why"]].concat(rows)
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();

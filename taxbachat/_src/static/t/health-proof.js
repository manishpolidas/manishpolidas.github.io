/* Health deduction proof checker: section 126 of the Income-tax Act, 2025 (old 80D), payment by payment. Payment mode
   (126(9)), whose health it is (126(2), (10)(b)), the check-up limit (126(3)), bills of a senior with no health
   insurance (126(7)) and a lump-sum premium split over the relevant tax years (126(8)(b), (10)(a), (c)). Limits come
   from TB.tax.L; the tax saved from TB.care.save, as on the 80D calculator. Page: tools/health_proof.py. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L, R = Math.round, SLUG = "health-deduction-proof-checker";
  var amt = function (x) { return Math.max(0, R(TB.tax.parse(x, {}) || 0)); };
  var KIND = { prem: "Health insurance premium", cghs: "CGHS or notified scheme", med: "Medical bills", chk: "Preventive check-up" };
  var WHO = { me: "you", sp: "spouse", ch: "dependent child", fam: "you, spouse and children", fa: "father", mo: "mother", par: "both parents",
    ch2: "child who is not dependent", oth: "someone else" };
  var SELF = { me: 1, sp: 1, ch: 1, fam: 1 }, PAR = { fa: 1, mo: 1, par: 1 };
  var grp = function (w) { return SELF[w] ? "s" : PAR[w] ? "p" : ""; };
  // One policy can cover a whole group: does a premium for a cover person b?
  var covers = function (a, b) { return a === b || (grp(a) && grp(a) === grp(b) && (a === "fam" || a === "par" || b === "fam" || b === "par")); };
  var yearOf = function (k) { var y = +String(TB.year()).slice(0, 4) + k; return y + "-" + String(y + 1).slice(2); };

  // The section 126 limits on a list of payments that pass the tests. Each has g ("s" or "p"), kind, use, senior.
  // Premiums first, then medical bills, then check-ups, so the shared check-up limit is spent only where there is room.
  function limits(ps) {
    var pool = L.checkup, out = { s: 0, p: 0 };
    ["s", "p"].forEach(function (g) {
      var mine = ps.filter(function (p) { return p.g === g; });
      var senior = mine.some(function (p) { return p.kind === "prem" && p.senior; });
      var limA = senior ? L.d80Senior : L.d80, a = 0, m = 0;
      var give = function (kind, room, after) {
        mine.forEach(function (p) {
          if (kind.indexOf(p.kind) < 0) return;
          p.got = Math.max(0, Math.min(p.use, room())); after(p.got);
        });
      };
      give(["prem", "cghs"], function () { return limA - a; }, function (x) { a += x; });
      give(["med"], function () { return L.d80Senior - a - m; }, function (x) { m += x; });
      give(["chk"], function () { return Math.min(pool, limA - a, L.d80Senior - a - m); }, function (x) { a += x; pool -= x; });
      out[g] = a + m; out[g + "Lim"] = m ? L.d80Senior : limA;
    });
    out.total = out.s + out.p;
    return out;
  }

  // Test each payment. cashOk = true asks "what if nothing had been paid in cash?".
  function test(list, cashOk) {
    return list.map(function (p) {
      var q = { p: p, g: grp(p.who), kind: p.kind, use: 0, got: 0, senior: p.age >= 60, why: "", later: 0, n: 1 };
      if (!q.g) q.why = p.who === "ch2" ? "Only dependent children count (section 126(10)(b))" : "Only you, your spouse, dependent children and your own parents count";
      else if (p.kind === "cghs" && q.g === "p") q.why = "The scheme contribution counts only for you and your family (section 126(2)(a))";
      else if (p.cash && p.kind !== "chk" && !cashOk) q.why = "Paid in cash: only a preventive check-up can be (section 126(9))";
      else if (p.kind === "med" && !p.age) q.why = "Enter the person's age: bills count for a senior citizen";
      else if (p.kind === "med" && !q.senior) q.why = "Under 60: medical bills count only for a senior citizen";
      else if (p.kind === "med" && (p.ins || list.some(function (o) { return o.kind === "prem" && covers(o.who, p.who); })))
        q.why = "A health insurance premium was paid for this person, so bills do not count (section 126(7))";
      else {
        if (p.kind === "prem" && p.yrs > 1) q.n = p.yrs + (p.start === "apr" ? 0 : 1);
        q.use = R(p.amt / q.n); q.later = p.amt - q.use;
      }
      return q;
    });
  }

  function calc(v) {
    var list = T.list(v, "pay").map(function (r) {
      return { kind: KIND[r.kind] ? r.kind : "prem", who: WHO[r.who] ? r.who : "me", cash: r.mode === "cash", amt: amt(r.amt),
        age: +r.age || (r.who === "me" ? +v.age || 0 : 0), yrs: Math.max(1, Math.min(5, +r.yrs || 1)), start: r.start, ins: !!r.ins };
    }).filter(function (p) { return p.amt > 0; });
    if (!list.length) return { empty: true, emptySub: "Enter each premium, medical bill or check-up you have paid or plan to pay.", n: { total: 0, lost: 0, saved: 0 } };

    var qs = test(list), lim = limits(qs), D = R(lim.total);
    var qc = test(list, true), couldBe = R(limits(qc).total), cashGain = Math.max(0, couldBe - D);
    var paid = 0, later = 0, rows = [], work = [], notes = [], n = {}, proof = [];
    var split = false, guess = false, capped = 0;

    qs.forEach(function (q, i) {
      var p = q.p, got = R(q.got), lt = R(q.later), lost = p.amt - got - lt, why = q.why;
      paid += p.amt; later += lt;
      if (!why) {
        why = q.n > 1 ? "One part in " + q.n + " each tax year (section 126(8)(b))" : p.kind === "chk" ? "Any payment mode, cash included" : p.kind === "med" ? "Senior with no health insurance, not cash" : "Not paid in cash";
        if (R(q.use) > got) { capped += R(q.use) - got; why += ". " + M(R(q.use) - got) + (p.kind === "chk" ? " is over the check-up or group limit" : " is over the group's limit"); }
        if (q.n > 1) { split = true; if (!p.start) guess = true; }
      }
      rows.push([KIND[p.kind] + " (" + WHO[p.who] + ")", p.amt, got, lt, lost, why]);
      n["a" + (i + 1)] = got;
      if (q.n > 1) work.push(["Payment " + (i + 1) + ": this year's part", M(p.amt) + " ÷ " + q.n + " tax years", R(q.use)]);
    });
    var lostAll = paid - D - later;

    [["s", "you, your spouse and children"], ["p", "your parents"]].forEach(function (g) {
      if (!qs.some(function (q) { return q.g === g[0]; })) return;
      work.push(["Limit for " + g[1], lim[g[0] + "Lim"] > L.d80 ? "The senior citizen limit" : "No senior citizen's premium or bills counted", lim[g[0] + "Lim"]]);
      work.push(["Allowed for " + g[1], "Payments that pass, up to the limit", R(lim[g[0]])]);
    });
    work.push(["Allowed this year", "", D]);

    // Later years: only the later parts of this year's lump-sum premiums, before anything paid then.
    var yrs = [[yearOf(0), D, "All the payments above"]], maxN = Math.max.apply(null, qs.map(function (q) { return q.use ? q.n : 1; })), laterOk = 0;
    for (var k = 1; k < maxN; k++) {
      var part = qs.filter(function (q) { return q.use && q.n > k; }).map(function (q) { return { g: q.g, kind: "prem", use: q.use, senior: q.p.age ? q.p.age + k >= 60 : false }; });
      var a = R(limits(part).total); laterOk += a;
      yrs.push([yearOf(k), a, "Part of the premium paid this year, before what you pay then"]);
      n["y" + k] = a;
    }

    var inc = amt(v.inc), tax = inc ? TB.care.save(inc, Math.min(D, inc), +v.age || 0) : null;
    if (tax) work.push(["Tax without it", "Old regime on " + M(inc), tax.before], ["Tax with it", "", tax.after], ["Tax saved", "", tax.saved]);

    var has = function (f) { return qs.some(function (q) { return f(q.p, q); }); };
    if (has(function (p) { return p.kind === "prem"; })) proof.push("Premiums: the policy schedule naming who is insured, the premium receipt or certificate, and the bank, card or UPI record.");
    if (split) proof.push("A premium for several years: the receipt showing the cover's start and end dates. Keep it until the last year you claim.");
    if (has(function (p) { return p.kind === "cghs"; })) proof.push("Scheme contribution: the payslip or receipt showing the amount taken.");
    if (has(function (p) { return p.kind === "med"; })) proof.push("Medical bills: each bill in the patient's name, the payment record, and proof of age.");
    if (has(function (p) { return p.kind === "chk"; })) proof.push("Check-up: the lab or hospital bill that says it is a preventive check-up. A cash receipt will do.");

    if (split) notes.push("The Act spreads a lump-sum premium over every tax year in which the cover is in force, starting with the year you pay. A three-year policy that starts after 1 April runs into a fourth tax year, so it is split in four. If your insurer's certificate splits it differently, ask them why before you claim.");
    if (guess) notes.push("You did not say when the longer cover starts, so it is taken as after 1 April.");
    if (has(function (p) { return p.kind === "prem" && !p.age && grp(p.who); })) notes.push("A premium has no age against it, so that person is taken as under 60. Enter the age of the oldest person covered.");
    if (has(function (p) { return p.kind === "cghs" && p.age >= 60; })) notes.push("Section 126(8)(a) raises the limit for a senior citizen's health insurance and does not name scheme contributions, so they are kept to the lower limit here. Check with a tax adviser if you are a senior paying only CGHS.");
    if (has(function (p, q) { return p.kind === "med" && q.use; })) notes.push("Medical bills count only if nobody paid for any health policy for that person this year. Enter only what you paid yourself, after any refund.");
    if (has(function (p) { return p.age >= 60; })) notes.push("A senior citizen here is someone 60 or older at any time in the tax year and resident in India.");
    notes.push("Old regime only. Information, not advice: your papers decide what stands if the return is checked.");

    var hint = "";
    if (cashGain > 0) hint = "<b>Cash costs you here.</b> If the cash payments were made by card, UPI, bank transfer or cheque, " + M(cashGain) + " more would count this year. If you have not paid yet, change the mode.";
    else if (capped > 0) hint = "<b>Over the limit.</b> " + M(capped) + " passes the tests but is above the section 126 limits this year.";

    n.total = D; n.self = R(lim.s); n.par = R(lim.p); n.later = later; n.lost = lostAll; n.cashGain = cashGain; n.saved = tax ? tax.saved : 0;
    var html = (yrs.length > 1 ? "<h3>Allowed in each tax year</h3>" + T.table({ head: ["Tax year", "Allowed", "From"], rows: yrs }) : "") +
      "<h3>Proof to keep</h3>" + (proof.length ? '<ul class="hd-l">' + proof.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" : "");
    return {
      n: n,
      verdict: D ? "Allowed this year: <em>" + M(D) + "</em>" : "Nothing counts this year: <em>" + M(0) + "</em>",
      sub: "Of " + M(paid) + " paid" + (later ? ", " + M(later) + " belongs to later years" : "") + (lostAll > 0 ? " and " + M(lostAll) + " is not allowed" : "") + ". " +
        (tax ? "It saves about " + M(tax.saved) + " in the old regime." : "Enter your income to see the tax it saves in the old regime."),
      cmp: [{ label: "You and family", value: R(lim.s) }, { label: "Your parents", value: R(lim.p) }],
      hint: hint,
      table: { head: ["Payment", "Paid", "Allowed", "Later years", "Not allowed", "Why"],
        rows: rows.map(function (r) { return { cls: r[4] > 0 ? "hi" : "", cells: r }; }), foot: ["Total", paid, D, later, lostAll, ""] },
      html: html, work: work, notes: notes,
      next: '<p><b>Next steps</b></p><ul class="hd-l"><li>' + ["Pay what is left by card, UPI, bank transfer or cheque, not cash.", "Keep the proof listed above with your tax papers.",
        "Compare the two regimes before you count on this deduction."].join("</li><li>") + "</li></ul>",
      share: "Health deduction check (section 126, old 80D): " + T.strip(M(D)) + " allowed this year of " + T.strip(M(paid)) + " paid.",
      csv: [["Payment", "Paid", "Allowed this year", "Later years", "Not allowed", "Why"]].concat(rows)
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();

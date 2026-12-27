/* Life insurance cover calculator: the term cover you need, two ways (replace the income your family lives on until you
   would retire; or add up their needs: living costs, loans and goals), less the cover and savings you already have.
   An optional box tests whether one policy's payout is tax-free: the premium-to-sum-assured test, and the yearly
   premium caps for policies issued from 1 February 2021 (ULIPs) and 1 April 2023 (other policies). */
(function () {
  var TB = window.TB, T = TB.T, G = TB.goal;
  var money = T.money, big = G.big;

  // The premium-to-sum-assured limit, by when the policy was issued.
  var ERA = {
    old: { text: "before 1 April 2003", pct: null },
    e1: { text: "from 1 April 2003 to 31 March 2012", pct: 0.2 },
    e2a: { text: "from 1 April 2012 to 31 March 2013", pct: 0.1, noSpecial: true },
    e2: { text: "from 1 April 2013 to 31 January 2021", pct: 0.1 },
    e3: { text: "from 1 February 2021 to 31 March 2023", pct: 0.1 },
    e4: { text: "on or after 1 April 2023", pct: 0.1 }
  };

  // Is the maturity money from one policy tax-free? Death benefit always is.
  function payout(v) {
    var prem = G.amt(v, "prem"), sa = G.amt(v, "sa");
    if (!prem && !sa) return null;
    var ulip = v.pol === "ulip", era = ERA[v.era] ? v.era : "e2", dis = !!v.dis;
    var tot = G.amt(v, "totprem") || prem;
    var res = { ok: true, why: [], limit: 0, pct: 0, cap: 0 };
    if (!prem || !sa) return { incomplete: true };
    var pct = ERA[era].pct;
    if (pct == null) {
      res.why.push("Policies issued before 1 April 2003 have no premium-to-sum-assured test, so this part passes.");
    } else {
      // A person with a disability or specified illness gets 15% on policies issued from 1 April 2013 (Schedule II, Sl. No. 2,
      // rows 3 to 5); policies from 1 April 2003 to 31 March 2013 have no such rule (until 23 Dec 2026 the 2012-13 ones got it here).
      if (dis && era !== "e1" && !ERA[era].noSpecial) pct = 0.15;
      res.pct = pct; res.limit = sa * pct;
      var ok = prem <= res.limit + 1e-6;
      res.testOk = ok;
      res.why.push(ok ? "Premium " + money(prem) + " is within " + Math.round(pct * 100) + "% of the sum assured (" + money(res.limit) + ")." :
        "Premium " + money(prem) + " is above " + Math.round(pct * 100) + "% of the sum assured (" + money(res.limit) + ").");
      if (!ok) res.ok = false;
    }
    var capOn = (ulip && (era === "e3" || era === "e4")) || (!ulip && era === "e4");
    if (capOn) {
      res.cap = ulip ? 250000 : 500000;
      var ok2 = tot <= res.cap + 1e-6;
      res.capOk = ok2;
      res.why.push(ok2 ? "Yearly premiums of " + money(tot) + " are within the " + (ulip ? "₹2.5 lakh limit for ULIPs" : "₹5 lakh limit for policies issued from 1 April 2023") + "." :
        "Yearly premiums of " + money(tot) + " are above the " + (ulip ? "₹2.5 lakh limit for ULIPs" : "₹5 lakh limit for policies issued from 1 April 2023") + ", so the policies above the line lose the exemption; your insurer can tell you which of yours that is.");
      if (!ok2) res.ok = false;
    }
    return res;
  }

  function payHtml(pay, v) {
    if (!pay) return "";
    if (pay.incomplete) return '<div class="goal-tax"><h3>Is this policy’s payout tax-free?</h3><p>Enter its yearly premium and sum assured to run the test.</p></div>';
    return '<div class="goal-tax"><h3>Is this policy’s payout tax-free?</h3><p><b class="' + (pay.ok ? "ok" : "bad") + '">' +
      (pay.ok ? "The maturity money looks tax-free." : "The maturity money may be taxable.") + "</b> The death benefit is tax-free either way.</p><ul class=\"bullets\">" +
      pay.why.map(function (w) { return "<li>" + w + "</li>"; }).join("") + "</ul>" +
      (pay.ok ? "" : "<p>" + (v.pol === "ulip" ? "A ULIP that fails the test is taxed as a capital gain when you redeem it, as an equity fund if it holds mainly shares: 12.5% on long-term gains above ₹1.25 lakh and 20% on short-term ones." :
        "Any other policy that fails the test has its gain, the maturity money less the premiums you paid, added to your income and taxed at your slab rate; the insurer deducts 2% TDS on it.") + "</p>") + "</div>";
  }

  // The policies you hold now against a term plan quote (round 88): cover, premium, and premium for each ₹1 lakh of cover.
  // null when none of these fields is filled, so the rest of the page is unchanged.
  function policies(v) {
    var P = { list: [], cover: 0, prem: 0, notes: [], quote: 0 };
    [1, 2].forEach(function (k) {
      var c = G.amt(v, "p" + k + "c"), p = G.amt(v, "p" + k + "p");
      if (!c && !p) return;
      if (!c) { P.notes.push("Add the life cover of policy " + k + ": it is left out until you do."); return; }
      if (!p) P.notes.push("Add the yearly premium of policy " + k + " to see its cost for each ₹1 lakh of cover.");
      P.list.push({ k: k, c: c, p: p, per: p / c * 1e5 });
      P.cover += c; P.prem += p;
    });
    var qc = G.amt(v, "tqc"), qp = G.amt(v, "tqp");
    if (qc && qp) P.quote = qp / qc * 1e5;
    else if (qc || qp) P.notes.push("Enter both the cover and the premium of the term plan quote to compare it.");
    return P.list.length || P.quote || P.notes.length ? P : null;
  }
  // Result rows for them. gap is the cover still needed, or null when it is not worked out.
  function polRows(P, gap) {
    var rows = [];
    if (P.list.length) rows.push(["Life cover from your current policies", P.cover]);
    if (P.prem) rows.push(["Yearly premium on them", P.prem]);
    P.list.forEach(function (x) { if (x.p) rows.push(["Policy " + x.k + ": yearly premium per ₹1 lakh of cover", x.per]); });
    if (P.quote) {
      rows.push(["Term plan quote: yearly premium per ₹1 lakh of cover", P.quote]);
      if (P.cover) rows.push(["The same cover as your policies, at the term quote", P.cover / 1e5 * P.quote]);
      if (gap) rows.push(["Yearly cost of the cover you still need, at the term quote", gap / 1e5 * P.quote]);
    }
    return rows;
  }
  function polHint(P) {
    var h = [];
    if (P.list.length) h.push("<b>The two prices do not buy the same thing.</b> An endowment or money-back premium also pays for savings that come back at maturity. A term plan pays only on death. Do not stop a policy on this figure alone: " +
      '<a href="../insurance-surrender-or-continue-calculator/">compare stopping with keeping it</a>, and have any new cover in place first.');
    if (P.quote) h.push("The term price is your quote scaled up or down. The real price for a different amount can differ, so ask for a quote for the exact cover.");
    return h.concat(P.notes).join("<br>");
  }
  function polN(P) {
    return { polCover: P.cover, polPrem: P.prem, per1: P.list[0] ? P.list[0].per : 0, per2: P.list[1] ? P.list[1].per : 0, perTerm: P.quote,
      sameCost: P.quote * P.cover / 1e5 };
  }
  function add(n, more) { Object.keys(more).forEach(function (k) { n[k] = more[k]; }); return n; }

  function calc(v) {
    var age = G.amt(v, "age"), inc = G.amt(v, "inc"), sp = G.amt(v, "spend");
    var pay = payout(v), pol = policies(v);
    if (!age || !inc) {
      if (pay && !pay.incomplete) {
        var only = { verdict: pay.ok ? "This policy’s maturity money looks <em>tax-free</em>" : "This policy’s maturity money may be <em>taxable</em>",
          sub: "Enter your age and income above to also work out the cover you need.", html: payHtml(pay, v),
          n: { payOk: pay.ok ? 1 : 0, payLimit: Math.round(pay.limit || 0), payCap: pay.cap || 0 } };
        if (pol) { only.rows = polRows(pol, null); only.hint = polHint(pol); add(only.n, polN(pol)); }
        return only;
      }
      if (pol && pol.cover) {
        return { verdict: "Your current policies give <em>" + big(pol.cover) + "</em> of life cover",
          sub: "Enter your age and income above to see how far that is from what your family would need.",
          rows: polRows(pol, null), hint: polHint(pol), n: polN(pol) };
      }
      if (!age && !inc && !sp) return { empty: true, emptySub: "Enter your age, your income and what your household spends each month." };
      if (!age) return { empty: true, emptySub: "Enter your age." };
      return { empty: true, emptySub: "Enter your income for a year, after tax, such as ₹12,00,000." };
    }
    var retire = G.pick(v, "retire", 60);
    if (age > 100) return { empty: true, emptySub: "Check the age: it should be in years, such as 35." };
    if (retire <= age) return { empty: true, emptySub: "The age you would retire should be after your age today." };
    var i = G.pct(v, "infl", 0.06), r = G.pct(v, "ret", 0.07);
    var rep = G.pct(v, "rep", 0.7), share = G.pct(v, "share", 0.8);
    var N = retire - age, sup = Math.round(G.pick(v, "sup", 20)), gy = G.pick(v, "gy", 10);
    // The policies listed below may already be inside "existing life cover": the larger figure counts, never both.
    var typed = G.amt(v, "cover"), held = pol ? Math.max(typed, pol.cover) : typed, have = held + G.amt(v, "sav");
    var loans = G.amt(v, "loans"), goal = G.amt(v, "goal");

    var fa = G.payFactor(r, i, N), needA = inc * rep * fa;
    var fb = G.payFactor(r, i, sup), living = sp * 12 * share * fb;
    var gf = Math.pow((1 + i) / (1 + r), gy), goalPV = goal * gf;
    var needB = living + loans + goalPV;
    var gapA = Math.max(0, needA - have), gapB = Math.max(0, needB - have);
    var top = Math.max(gapA, gapB), cover = G.up5(top);
    var rule10 = inc * 10, rule15 = inc * 15;

    var verdict, sub;
    if (cover > 0) {
      verdict = "You need about <em>" + big(cover) + "</em> of term cover";
      sub = "Replacing your income says " + big(gapA) + " and adding up your family’s needs says " + big(gapB) + "; we take the higher, rounded up to the next ₹5 lakh" +
        (have ? ", after counting the " + big(have) + " of cover and savings you already have" : "") + ".";
    } else {
      verdict = "You have <em>enough</em> cover on these numbers";
      sub = "Your cover and savings of " + big(have) + " are at least what your family would need (" + big(Math.max(needA, needB)) + ").";
    }
    var work = [
      ["Years of income to replace", retire + " − " + age, N + " years"],
      ["Income your family would need each year", money(inc) + " × " + Math.round(rep * 100) + "%", inc * rep],
      ["Method 1, income replacement", "That amount, rising " + G.p(i) + " a year for " + N + " years, while the money earns " + G.p(r) + ": × " + fa.toFixed(2), needA],
      ["Living costs", money(sp) + " a month × 12 × " + Math.round(share * 100) + "%, for " + sup + " years: × " + fb.toFixed(2), living]];
    if (loans) work.push(["Loans to clear", "Home, car and personal loans outstanding", loans]);
    if (goal) work.push(["Goals, in today’s money", money(goal) + " × ((1 + " + G.p(i) + ") ÷ (1 + " + G.p(r) + "))^" + gy, goalPV]);
    work.push(["Method 2, family’s needs", "Living costs + loans + goals", needB]);
    if (have) work.push(["Cover and savings you already have", "Existing cover " + money(held) + " + savings " + money(G.amt(v, "sav")), have]);
    work.push(["Cover still needed", "The higher of the two methods, less what you have: " + money(top) + ", rounded up to the next ₹5 lakh", cover]);

    var html = payHtml(pay, v);
    var hint = "<b>Term cover comes first.</b> A term plan pays only if you die in the term, so it gives the most cover for the premium. In the old regime the premium counts for 80C (now 123) within the ₹1.5 lakh limit, if it is within 10% of the sum assured; a payout on death is tax-free in both regimes.";
    var notes = [
      "The two methods are estimates, with inflation and returns that you can change; they are not a promise or a recommendation. A rule of thumb many advisers use is 10 to 15 times yearly income, which here is " + big(rule10) + " to " + big(rule15) + ".",
      "Cover from an employer’s group policy usually ends when you leave the job, so count only what you will keep.",
      "Leave loan EMIs out of the monthly spending you enter: the loans are counted on their own, so clearing them is part of the cover."
    ];
    var out = {
      verdict: verdict, sub: sub,
      cmp: [{ label: "Income replacement", value: big(needA) }, { label: "Family’s needs", value: big(needB) },
        { label: "You have", value: big(have), win: cover === 0 }],
      rows: [["Cover to look for", cover], ["As a multiple of yearly income", (Math.round(cover / inc * 10) / 10) + " times"], ["Still needed, income replacement", gapA], ["Still needed, family’s needs", gapB]],
      html: html, hint: hint, work: work, notes: notes,
      n: { needA: Math.round(needA), needB: Math.round(needB), living: Math.round(living), goalPV: Math.round(goalPV),
        gapA: Math.round(gapA), gapB: Math.round(gapB), cover: Math.round(cover), have: Math.round(have),
        factorA: Math.round(fa * 10000) / 10000, factorB: Math.round(fb * 10000) / 10000,
        rule10: Math.round(rule10), rule15: Math.round(rule15),
        payOk: pay && !pay.incomplete ? (pay.ok ? 1 : 0) : -1, payLimit: pay && pay.limit ? Math.round(pay.limit) : 0 },
      share: "My family would need about " + big(cover) + " of term cover on these numbers.",
      csv: [["Step", "How", "Amount"]].concat(work.map(function (w) { return [T.strip(w[0]), T.strip(w[1]), typeof w[2] === "number" ? Math.round(w[2]) : w[2]]; }))
    };
    if (pol) {
      if (typed && pol.cover) pol.notes.push(pol.cover > typed ? "Your policies add up to more than the existing life cover you typed, so " + money(pol.cover) + " is counted. If you typed other cover there, add these policies to it." :
        "These policies are taken as part of the " + money(typed) + " of existing life cover you typed, so they are not counted twice.");
      out.rows = out.rows.concat(polRows(pol, cover));
      out.hint = polHint(pol) + "<br>" + hint;
      add(out.n, polN(pol)); out.n.gapCost = pol.quote * cover / 1e5;
    }
    return out;
  }

  G.reg("life-insurance-cover-calculator", calc, {});
})();

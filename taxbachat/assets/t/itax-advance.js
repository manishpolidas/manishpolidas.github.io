/* Advance tax calculator for tax year 2026-27: what's due by 15 June, 15 September, 15 December and 15 March, the
   shortfall at each date and the interest under 234C (now 425) it costs, with the next date picked out and the
   dates as a calendar file. The year's tax is typed in, or worked out by TB.tax from income. */
(function () {
  var T = TB.T, X = TB.itax, money = T.money, YEAR = "2026-27";

  function show(v) {
    var inc = v.how === "inc", a = document.getElementById("itax-tq"), b = document.getElementById("itax-iq");
    if (a) a.hidden = inc;
    if (b) b.hidden = !inc;
    aim(v.aim);
  }

  // ---- BEGIN round-100 G9. The first question (aim) only picks which boxes show: <div data-aim="pay|gain">. A block with a
  // box that already holds something (a link, a saved visit) always shows, and so does the one being typed in. In English only:
  // on a page in another language the question is hidden and every box shows, as before.
  var EN = !TB.lang || TB.lang === "en", lastAim = "pay";
  function holds(el) {
    if (el.classList.contains("seg")) { var d = el.querySelector("[data-default]") || el.querySelector("button"); return d.getAttribute("aria-pressed") !== "true"; }
    if (el.type === "checkbox") return el.checked !== el.defaultChecked;
    if (el.tagName === "SELECT") { var o = el.querySelector("option[selected]") || el.options[0]; return !!o && el.value !== o.value; }
    return el.value !== el.defaultValue;
  }
  function aim(a) {
    a = a || "pay";
    var form = document.getElementById("tf"), q = form && form.querySelector("[data-aim-q]");
    if (!q) return;
    q.hidden = !EN;
    form.querySelectorAll("[data-aim]").forEach(function (d) {
      var want = d.getAttribute("data-aim").split("|").indexOf(a) >= 0, f = d.querySelector("details");
      d.hidden = EN && !want && !d.contains(document.activeElement) && ![].some.call(d.querySelectorAll("input,select,.seg[data-seg]"), holds);
      if (EN && want && f && a !== lastAim) f.open = true;
    });
    lastAim = a;
  }

  // "What waiting costs": up to 15 March, once that is the next date and tax is left. The interest for the whole year if the
  // rest is paid by 15 March, by 31 March, or only with the return: TB.itax's 234C and 234B (now 425 and 424) on the same
  // figures as the headline. From 16 March paintNow() below says what to pay instead. Shown on the English page only.
  function waitCost(o) {
    var paid = o.paid.slice(), c = function (p) { return X.i234c({ year: YEAR, due: o.net, paid: p, single: o.single }).total; };
    paid[3] = (paid[3] || 0) + o.rest;
    var none = c(o.paid), b = X.i234b({ year: YEAR, assessed: o.net, adv: o.have, end: o.due }).total;
    return { rest: o.rest, by: o.pl.all[3].iso, last: o.pl.last, due: o.due, onTime: Math.round(c(paid)), march: Math.round(none), wait: Math.round(none + b) };
  }
  function paintWait(W) {
    var box = document.getElementById("itax-wait"), sub = document.getElementById("tsub");
    if (!box) {
      if (!W || !EN || !sub) return;
      box = el("div", null, "lgout"); box.id = "itax-wait"; box.lang = "en-IN"; box.setAttribute("data-en-only", "");
      sub.parentNode.insertBefore(box, sub.nextSibling);
    }
    box.textContent = "";
    box.hidden = !W;
    if (!W) return;
    var p = el("p"), dl = el("dl");
    p.appendChild(el("b", "What waiting costs")); box.appendChild(p);
    box.appendChild(el("p", "Interest for the whole year, if you pay the " + money(W.rest) + ":"));
    [["By " + X.words(W.by), W.onTime], ["From 16 March to " + X.words(W.last), W.march], ["Only when you file, on " + X.words(W.due), W.wait]].forEach(function (r) {
      dl.appendChild(el("dt", r[0])); dl.appendChild(el("dd", r[1] ? money(r[1]) : "No interest"));
    });
    box.appendChild(dl);
    box.appendChild(el("p", (W.onTime ? "The first figure is for dates already missed. " : "") + "Interest is paid before you file your return. It is not part of the " + money(W.rest) + ".", "small"));
  }
  // ---- END round-100 G9

  // The engine's input from the "from my income" fields (shared by the year's tax and the late-gain panel).
  function engArgs(v, g) {
    return { regime: v.regime === "old" ? "old" : "new", year: YEAR, age: Math.round(g("age")), resident: v.res !== "nr", salary: g("salary"),
      other: g("biz") + g("other"), div: g("div"), stcg111a: g("stcg111a"), ltcg112a: g("ltcg112a"), ltcg112: g("ltcg112"),
      ltcg112idx: g("ltcg112idx"), vda: g("vda"), ded: g("ded") };
  }

  // ---- round 63: a gain, dividend or winnings late in the year (the lg_* fields). Section 425(4) of the Income-tax
  // Act, 2025 (Gazette p. 448): no interest for deferring advance tax on a shortfall from capital gains, winnings
  // (2(49)(n)), dividends or new business income if its tax is paid "in any of the remaining instalments of advance
  // tax, if any, or by the 31st day of March of the tax year". The interest is TB.itax.i234c with its `later` input,
  // as the interest calculator (itax-234.js, g2 to g5) works it out: here for this part on its own.
  var KINDS = { eq_st: "stcg111a", eq_lt: "ltcg112a", lt: "ltcg112", win: "lottery", st: "other", div: "div" };
  function lateGain(v, g, inc, today, res, age, business) {
    var amt = g("lg_amt");
    if (!amt) return null;
    var pl = X.plan(YEAR, false), d = X.ok(v.lg_date) ? v.lg_date : today;
    if (d < pl.start || d > pl.last) return { err: "Enter a date in tax year " + YEAR + ": " + X.words(pl.start) + " to " + X.words(pl.last) + "." };
    var w = 0;
    while (w < 4 && d > pl.all[w].iso) w++;
    var kind = KINDS[v.lg_kind] ? v.lg_kind : "eq_st", key = KINDS[kind], slab = key === "other" || key === "div", tax, how;
    if (inc) {
      var a = engArgs(v, g), b = engArgs(v, g);
      b[key] = (b[key] || 0) + amt;
      tax = TB.tax.compute(b).total - TB.tax.compute(a).total;
      how = "Your tax for the year with it, less without it, in the " + a.regime + " regime, with any surcharge and cess";
    } else {
      var rate = slab ? Math.max(0, Math.min(100, +v.lg_rate || 0)) / 100 : TB.tax.SPECIAL.filter(function (s) { return s.key === key; })[0].rate;
      tax = amt * rate * (1 + TB.tax.L.cess);
      how = T.pct(rate) + (slab ? ", your top slab rate," : "") + " plus " + T.pct(TB.tax.L.cess) + " cess, before any surcharge" +
        (key === "ltcg112a" ? ", with none of the " + T.lakh(TB.tax.L.ltcgExempt) + " tax-free limit left" : "");
    }
    tax = Math.max(0, Math.round(tax));
    var tds = Math.min(g("lg_tds"), tax), extra = tax - tds, by = w < 4 ? pl.all[w].iso : pl.last;
    // This part on its own: paid by the next date, the instalments before it came leave it out; not paid by 31 March,
    // 425(4) doesn't apply and every instalment counts it.
    var paid = [0, 0, 0, 0, 0], later = [0, 0, 0, 0, 0];
    paid[w] = extra; later[w] = extra;
    var ok = X.i234c({ year: YEAR, due: extra, paid: paid, later: later }).total, skip = X.i234c({ year: YEAR, due: extra, paid: [0, 0, 0, 0, 0] }).total;
    return { kind: kind, amt: amt, date: d, w: w, tax: tax, tds: tds, extra: extra, by: by, last: pl.last, intOk: ok, intSkip: skip, how: how,
      passed: today > by, over: today > pl.last, noAdv: X.noAdvance(res, age, business) };
  }
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function paintLate(L) {
    var box = document.getElementById("lgout");
    if (!box) return;
    box.textContent = "";
    box.hidden = !L;
    if (!L) return;
    if (L.err) { box.appendChild(el("p", L.err)); return; }
    var head = L.noAdv ? "No advance tax on it for you" : L.over ? "Pay " + money(L.extra) + " now, as self-assessment tax" :
      L.extra ? "Pay " + money(L.extra) + " more by " + X.words(L.passed ? L.last : L.by) : "Nothing more to pay on it";
    var p = el("p"); p.appendChild(el("b", head)); box.appendChild(p);
    var sub = L.noAdv ? "Residents aged 60 or more with no business income don’t pay advance tax. Pay the tax on it as self-assessment tax before you file." :
      L.over ? "31 March " + L.last.slice(0, 4) + " has passed, so section 425(4) no longer helps. Interest for deferring advance tax on this part comes to about " + money(L.intSkip) + ", plus 1% a month from 1 April under section 424 if your advance tax was under 90%." :
      L.w === 0 ? "It came by 15 June, so it is part of every instalment from the first: the rule for later gains doesn’t come into it." :
      L.passed ? X.words(L.by) + " has passed, but tax paid in full by " + X.words(L.last) + " still meets section 425(4)(b), so no interest for deferring advance tax is charged on it." :
      L.w === 4 ? "It came after the last instalment, so pay its tax by " + X.words(L.last) + ". Then no interest for deferring advance tax is charged on it." :
      "Paid in the next instalment, " + X.words(L.by) + ", no interest for deferring advance tax (section 425, old 234C) is charged on it for the dates before it came. The Act also accepts it paid in full by " + X.words(L.last) + ".";
    box.appendChild(el("p", sub));
    var dl = el("dl");
    [["Tax on it", money(L.tax)], ["Less TDS on it", L.tds ? "−" + money(L.tds) : money(0)], ["Advance tax to pay on it", money(L.extra)],
      L.noAdv || L.over || !L.extra ? null : ["Pay by", X.words(L.passed ? L.last : L.by)],
      L.noAdv || L.over || !L.extra || L.w === 0 ? null : ["Interest on it, paid by then", money(L.intOk)],
      L.noAdv || L.over || !L.extra || L.w === 0 ? null : ["Interest on it if not paid by " + X.words(L.last), "About " + money(L.intSkip)]
    ].filter(Boolean).forEach(function (r) { dl.appendChild(el("dt", r[0])); dl.appendChild(el("dd", r[1])); });
    box.appendChild(dl);
    box.appendChild(el("p", "Tax on it: " + L.how + ". The interest is for this part alone, at 1% a month as the interest calculator works it; " +
      "the table above still spreads all the tax you entered over every date.", "small"));
  }
  // ---- end round 63

  // ---- BEGIN round-94 F25: "I missed 15 March, what do I pay now". Only after 15 March with tax left: the tax and the
  // interest in one amount, for paying by the end of this month, the end of the next, or the due date of the return.
  // All interest is TB.itax (234C, 234B, 234A; now 425, 424, 423). Section 266(1) and (3), Gazette p. 297: tax "together
  // with interest and fee" is paid before the return, and a short payment goes to the fee, then interest, then tax.
  // English on every language version (lang="en-IN"). The headline and every figure above stay as they were.
  function monthEnd(iso) { return new Date(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7), 0)).toISOString().slice(0, 10); }
  function payNow(o) {
    var pl = o.pl, lastReturn = pl.last.slice(0, 4) + "-12-31", days = [];
    if (o.today > lastReturn) return null;
    var first = monthEnd(o.today);
    [first, monthEnd(X.next(first)), o.due].forEach(function (d) {
      if (d >= first && d <= lastReturn && days.indexOf(d) < 0) days.push(d);
    });
    var rows = days.sort().map(function (d) {
      var inYear = d <= pl.last;
      var b = X.i234b({ year: YEAR, assessed: o.net, adv: o.have + (inYear ? o.owe : 0), sat: inYear ? 0 : o.owe, satDate: inYear ? "" : d, end: d }).total;
      var a = X.i234a({ tax: o.owe, due: o.due, filed: d }).total, i = Math.round(o.c + b + a);
      return { iso: d, b: b, a: a, interest: i, all: o.owe + i };
    });
    return { owe: o.owe, inYear: o.today <= pl.last, c: o.c, rows: rows, lateReturn: o.today > o.due };
  }
  function paintNow(P) {
    var box = document.getElementById("itax-now"), sub = document.getElementById("tsub");
    if (!box) {
      if (!P || !sub) return;
      box = el("div", null, "lgout"); box.id = "itax-now"; box.lang = "en-IN";
      sub.parentNode.insertBefore(box, sub.nextSibling);
    }
    box.textContent = "";
    box.hidden = !P;
    if (!P) return;
    var f = P.rows[0], p = el("p");
    p.appendChild(el("b", P.inYear ? "Missed 15 March? Pay the tax by " + X.words(f.iso) : "With interest: " + money(f.all) + " if you pay by " + X.words(f.iso)));
    box.appendChild(p);
    box.appendChild(el("p", P.inYear ?
      "Pay " + money(P.owe) + " of tax now" + (f.interest ? ". The " + money(f.interest) + " of interest for the missed dates is already fixed: pay it before you file your return." : ". No interest has built up.") :
      money(P.owe) + " of tax and " + money(f.interest) + " of interest. Pay both before you file: if you pay less, the money counts towards any fee and the interest first, and some tax stays unpaid."));
    var dl = el("dl");
    P.rows.forEach(function (r) {
      dl.appendChild(el("dt", "Tax and interest, all paid by " + X.words(r.iso)));
      dl.appendChild(el("dd", money(r.all) + (r.interest ? " (interest " + money(r.interest) + ")" : "")));
    });
    box.appendChild(dl);
    if (!P.rows.some(function (r) { return r.b; })) box.appendChild(el("p", "You have paid at least 90%, so waiting past 31 March adds no monthly interest for short advance tax.", "small"));
    if (P.lateReturn || P.rows.some(function (r) { return r.a; })) {
      var q = el("p", "After the due date of your return this includes 1% a month for filing late, taking it that you file the day you pay. A late fee is extra: ", "small"), a = el("a", "late filing fee calculator");
      a.href = TB.base + "late-filing-fee-calculator/";
      q.appendChild(a); q.appendChild(document.createTextNode("."));
      box.appendChild(q);
    }
  }
  // ---- END round-94 F25

  TB.tool({
    init: function (ctx) {
      show(T.read(ctx.form));
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-itax-ics]");
        if (b && ctx.last && ctx.last.ics && ctx.last.ics.length) TB.ics(ctx.last.ics, "advance-tax-" + YEAR + ".ics");
      });
    },
    render: function (r, v) { show(v); paintLate(r.late); paintNow(r.empty ? null : r.payNow); paintWait(r.empty ? null : r.wait); },
    calc: function (v) {
      var g = function (k) { return Math.max(0, +v[k] || 0); };
      var inc = v.how === "inc", age = Math.round(g("age")), res = v.res !== "nr", tax, eng = null;
      var lg = lateGain(v, g, inc, X.ok(v.asof) ? v.asof : X.today(), res, age, v.bt === "yes" || v.bt === "pres" || (inc && g("biz") > 0));
      var main = calc0();
      if (lg) {
        main.late = lg;
        if (!lg.err) { main.n = main.n || {}; main.n.lgTax = lg.tax; main.n.lgExtra = lg.extra; main.n.lgIntOk = lg.intOk; main.n.lgIntSkip = lg.intSkip; }
      }
      return main;
      function calc0() {
      if (inc) {
        eng = TB.tax.compute(engArgs(v, g));
        tax = eng.total;
        if (!eng.ti) return { empty: true, emptySub: "Enter your income for the year, or switch to typing in your tax." };
      } else {
        tax = g("tax");
        if (!tax) return { empty: true, emptySub: "Enter your tax for the year, or switch to working it out from your income." };
      }
      var tds = g("tds"), net = Math.max(0, tax - tds), paid = [g("p1"), g("p2"), g("p3"), g("p4"), g("p5")], have = X.sum(paid);
      // Round 89: one total ("paid") stands in while the dated boxes are blank. With no dates it counts as paid on time.
      var lump = !have && g("paid") > 0;
      if (lump) { have = g("paid"); paid = [have, 0, 0, 0, 0]; }
      var business = v.bt === "yes" || v.bt === "pres" || (inc && g("biz") > 0), single = v.bt === "pres";
      var today = X.ok(v.asof) ? v.asof : X.today(), pl = X.plan(YEAR, single);
      var head = [["Your tax for the year", inc ? "Worked out from your income in the " + (v.regime === "old" ? "old" : "new") + " regime" : "As you entered it", tax],
        ["Less TDS and TCS for the year", "", -tds], ["Advance tax for the year", "Tax less TDS and TCS", net]];
      var base = { n: { net: net, payNext: 0, fixed: 0, paid: have, skip: 0, due: 0 } };

      if (net < 10000) return Object.assign(base, {
        verdict: "No advance tax <em>needed</em>",
        sub: net ? "Your tax after TDS and TCS is " + money(net) + ", under ₹10,000. Pay it as self-assessment tax before you file." :
          "Your TDS and TCS cover your tax for the year.",
        work: head.concat([["Under ₹10,000?", "Advance tax is due only when the year’s tax after TDS and TCS is ₹10,000 or more", "Yes"]]),
        hint: tds > tax ? "<b>A refund is likely.</b> Your TDS and TCS are " + money(tds - tax) + " more than your tax: claim it back in your return." : ""
      });
      if (X.noAdvance(res, age, business)) return Object.assign(base, {
        verdict: "No advance tax <em>for you</em>",
        sub: "Residents aged 60 or more with no business or professional income don’t pay advance tax. Pay the " + money(net) +
          (TB.daysLeft && TB.daysLeft("2027-07-31") < 0 ? " as self-assessment tax before you file. The due date, 31 July 2027, has passed: interest for a late return (234A, now 423) applies to tax left unpaid after it." :
          " as self-assessment tax before you file, by 31 July 2027, and no interest runs."),
        work: head.concat([["Resident, 60 or older, no business income?", "Then advance tax doesn’t apply, and nor does interest for missing it", "Yes"]]),
        hint: "<b>File on time.</b> Interest for a late return (234A, now 423) still applies to tax left unpaid after the due date.",
        n: { net: net, payNext: 0, fixed: 0, paid: have, skip: 0, due: net - have }
      });

      // The instalments, what each needs, what was paid by then, and 234C interest on any shortfall.
      var c = X.i234c({ year: YEAR, due: net, paid: paid, single: single }), next = null, fixed = 0, rows = [], work = head.slice(), ics = [];
      c.rows.forEach(function (x) {
        var past = x.iso < today, isNext = !past && !next;
        if (isNext) next = x;
        if (past) fixed += x.interest;
        var need = Math.round(x.need), toPay = Math.max(0, need - x.paid);
        rows.push({ cls: isNext ? "hi" : past ? "mu" : "", cells: [X.words(x.iso) + " (" + T.pct(x.pct) + ")", need, x.paid,
          past ? (x.short ? "Short " + money(Math.round(x.short)) : x.paid < Math.round(x.need) ? "Short " + money(Math.round(x.need) - x.paid) + ", no interest" : "Paid") : toPay ? toPay : "Paid", past ? x.interest : x.interest ? "If missed: " + money(x.interest) : 0] });
        work.push([X.words(x.iso) + ": " + T.pct(x.pct) + " of it", "Due by then " + money(need) + ", paid by then " + money(x.paid) +
          (x.free ? ": at least " + T.pct(x.tol) + ", so no interest" : x.short ? ", short by " + money(Math.round(x.short)) : ""), need]);
        if (x.interest) work.push(["Interest under 234C (now 425)" + (past ? "" : ", if not paid"), money(x.amt) + " rounded down to ₹100 × 1% × " + x.months + (x.months > 1 ? " months" : " month"), x.interest]);
        if (!past && toPay) ics.push({ iso: x.iso, slug: "advance-tax-calculator", name: "Advance tax " + money(toPay) + " (" + T.pct(x.pct) + " of the year’s)",
          line: "Pay " + money(toPay) + " of advance tax for tax year " + YEAR + " through e-Pay Tax, so " + money(need) + " in all is paid by " + X.words(x.iso) + "." });
      });

      // Paying nothing more: interest on every short instalment and, from 1 April, 234B to a return filed on 31 July.
      var b = X.i234b({ year: YEAR, assessed: net, adv: have, end: business ? pl.dueBiz : pl.due }), skip = c.total + b.total;
      var verdict, sub, hint = "", left = net - have;
      if (next) {
        var payNext = Math.max(0, Math.round(next.need) - next.paid), after = c.rows.filter(function (x) { return x.iso > next.iso; })[0];
        verdict = payNext ? "Pay <em>" + money(payNext) + "</em> by " + X.words(next.iso) : "Nothing to pay <em>by " + X.words(next.iso) + "</em>";
        sub = payNext ? "That brings what you’ve paid to " + T.pct(next.pct) + " of the " + money(net) + " of advance tax due for " + YEAR + "." :
          left > 0 ? "You’ve already paid " + T.pct(next.pct) + " of the " + money(net) + " due for " + YEAR + "." + (after ? " Next: " + money(Math.max(0, Math.round(after.need) - after.paid)) + " more by " + X.words(after.iso) + "." : "") :
            "Your advance tax for " + YEAR + " is fully paid.";
        base.n.payNext = payNext;
      } else if (today <= pl.last) {
        verdict = left > 0 ? "Pay <em>" + money(left) + "</em> by 31 March 2027" : "Your advance tax is <em>fully paid</em>";
        sub = left > 0 ? "The last instalment was due on 15 March, but tax paid by 31 March still counts as advance tax, which keeps interest under 234B away." : "";
        base.n.payNext = Math.max(0, left);
      } else {
        verdict = left > 0 ? "Pay <em>" + money(left) + "</em> now, as self-assessment tax" : "Your advance tax was <em>fully paid</em>";
        sub = left > 0 ? "The tax year is over. Interest of 1% a month runs from 1 April 2027 until you pay." : "";
        base.n.payNext = Math.max(0, left);
      }
      if (fixed) hint = "<b>Interest already due: " + money(fixed) + ".</b> You were short at " + c.rows.filter(function (x) { return x.iso < today && x.interest; })
        .map(function (x) { return X.words(x.iso); }).join(", ").replace(/, ([^,]*)$/, " and $1") + ". That interest under 234C is fixed now and is paid with your tax when you file; paying on time from here keeps it from growing.";
      else if (skip > 0 && left > 0) hint = "<b>Skipping costs.</b> If you pay nothing more this year, interest would come to about " + money(skip) +
        (TB.daysLeft && TB.daysLeft(business ? "2027-08-31" : "2027-07-31") < 0 ? " by the due date, " + (business ? "31 August" : "31 July") + " 2027, and interest of 1% a month runs until you pay." :
        " by the time you file on " + (business ? "31 August" : "31 July") + " 2027.");
      if (fixed && skip > fixed && left > 0) hint += " Paying nothing more would take it to about " + money(skip) + ".";

      var notes = [
        "Pay through e-Pay Tax on the <a href=\"https://www.incometax.gov.in/\" rel=\"noopener\">e-filing portal</a>, choosing advance tax for tax year " + YEAR + ".",
        "A capital gain, dividend or lottery win later in the year? Pay its tax in the next instalment: no interest is charged for the earlier dates.",
        "If what you pay by 31 March is under 90% of the advance tax due, interest under 234B (now 424) runs at 1% a month from 1 April until you pay."
      ];
      notes.push("This calculator plans advance tax for " + YEAR + ", whichever tax year is chosen at the top of the page, because the due dates belong to that year.");
      // Short at a date that has passed: the interest calculator, with these figures filled in through its link.
      var shortAt = c.rows.filter(function (x) { return x.iso < today && x.paid < Math.round(x.need); }), link = "";
      if (shortAt.length) {
        var q = ["year=" + YEAR, "tax=" + Math.round(tax)];
        if (tds) q.push("tds=" + Math.round(tds));
        paid.forEach(function (x, i) { if (x) q.push("p" + (i + 1) + "=" + Math.round(x)); });
        if (age) q.push("age=" + age);
        if (!res) q.push("res=nr");
        if (single || business) q.push("bt=" + (single ? "pres" : "yes"));
        link = TB.base + "interest-234-calculator/?" + q.join("&");
        notes.unshift("You paid less than was due by " + shortAt.map(function (x) { return X.words(x.iso); }).join(", ").replace(/, ([^,]*)$/, " and $1") +
          ". <a href=\"" + link + "\">Work out the interest in detail</a> on the interest calculator, with your figures filled in.");
      }
      if (lump && today > pl.all[0].iso && !single) notes.unshift('<span lang="en-IN">You gave one total with no dates, so it is counted as paid on time. ' +
        "If some of it was paid after a due date, the interest is higher: open the second “Advance tax you’ve paid” section and put each payment by its date.</span>");
      if (single) notes.unshift("With presumptive income under 44AD or 44ADA (now section 58), all of the year’s advance tax is due in one go by 15 March.");
      if (eng && eng.lines) work = eng.lines.map(function (l) { return [l[0], "", l[1]]; }).concat(work.slice(1));
      // The last step is the headline figure: what to pay next, or what is left.
      if (next) work.push(["Pay by " + X.words(next.iso), "Due by then " + money(Math.round(next.need)) + ", paid by then " + money(next.paid), base.n.payNext]);
      else work.push(["Left to pay", "Advance tax for the year " + money(net) + ", paid so far " + money(have), Math.max(0, left)]);
      base.n.fixed = fixed;
      base.n.skip = skip;
      base.n.due = left;
      if (ics.length) base.n.events = ics.length;
      // round-94 F25
      var pn = !next && left > 0 ? payNow({ net: net, have: have, owe: left, c: c.total, today: today, pl: pl, due: business ? pl.dueBiz : pl.due }) : null;
      if (pn) { base.n.nowAll = pn.rows[0].all; base.n.nowInterest = pn.rows[0].interest; pn.rows.forEach(function (x, i) { base.n["now" + (i + 1)] = x.all; }); }
      // round-100 G9: the last date is next and tax is left
      if (next && next.k === 3 && left > 0) base.wait = waitCost({ pl: pl, net: net, paid: paid, have: have, rest: left, single: single, due: business ? pl.dueBiz : pl.due });
      // Round 89: the payment steps with the answer, in English on every language version.
      var steps = "";
      if (base.n.payNext) {
        var self = today > pl.last;
        steps = '<div lang="en-IN"><h3>How to pay ' + money(base.n.payNext) + '</h3><ol class="itax-pay"><li>Open e-Pay Tax on the income tax e-filing portal.</li><li>Choose challan ITNS 280N, tax year ' + YEAR +
          " and minor head " + (self ? "300, self-assessment tax" : "100, advance tax") + "." +
          (self && pn && pn.rows[0].interest ? " Add the interest, " + money(pn.rows[0].interest) + ": " + money(pn.rows[0].all) + " in all." : "") + "</li><li>Pay, then keep the challan: you enter it in your return.</li></ol></div>";
      }
      return Object.assign(base, {
        next: steps, payNow: pn, verdict: verdict, sub: sub, hint: hint, notes: notes, work: work, i234url: link,
        table: { head: ["Due date", "Due by then", "Paid by then", "Still to pay", "Interest, 234C"], rows: rows },
        rows: [["Advance tax for the year", net], ["Paid so far", have], left > 0 ? ["Left to pay", left] : null, fixed ? ["Interest already due", fixed] : null],
        html: ics.length ? '<p class="itax-cal"><button class="btn ghost" type="button" data-itax-ics>Add the due dates to my calendar</button>' +
          '<small>A calendar file with each date and amount, with reminders a week and a day before. It’s made in this browser.</small></p>' : "",
        ics: ics,
        share: T.strip(verdict) + ": my advance tax for " + YEAR + ".",
        csv: [["Due date", "Due by then", "Paid by then", "Still to pay", "Interest, 234C"]].concat(rows.map(function (x) { return x.cells; }))
      });
      }
    }
  });
})();

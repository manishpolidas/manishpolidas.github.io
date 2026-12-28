/* Home loan certificate: the lender's totals split by borrower, for the employer and for the return (tools/loan_certificate.py quotes the law).
     share of interest = interest x share;  part of earlier interest = total x share / 5, in the year the home was ready and the next four
     home lived in: old regime, both together up to L.home24b (L.home24bLow for repairs or late completion); new regime, nothing.  let out: all, both regimes
     principal: old regime, buying or building, home ready: what is left of L.c80 after other savings
   The employer column uses the first certificate; the return column uses the final one when it is given. No tax is worked out here. */
(function () {
  var TB = window.TB, T = TB.T, M = T.money, R = Math.round, L = TB.tax.L, SLUG = "home-loan-certificate-reader";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var stop = function (s) { return { empty: true, emptySub: s }; };

  function calc(v) {
    var g = v._given || {}, haveF = !!(g.fin || g.fpr || pos(v.fin) || pos(v.fpr));
    var a = { i: pos(v.pin), p: pos(v.ppr) }, haveA = !!(a.i || a.p), pre = pos(v.lcb);
    if (!haveA && !haveF && !pre) return stop("Enter the interest and principal from the certificate.");
    var f = haveF ? { i: g.fin || pos(v.fin) ? pos(v.fin) : a.i, p: g.fpr || pos(v.fpr) ? pos(v.fpr) : a.p } : a;
    if (!haveA) a = f;
    var all = T.list(v, "lcp"), n = Math.max(1, all.length), given = all.some(function (b) { return pos(b.bsh) > 0; });
    if (given && all.some(function (b) { return !pos(b.bsh); })) return stop("Enter a share for every borrower, or leave them all blank for equal shares.");
    var tot = given ? all.reduce(function (s, b) { return s + pos(b.bsh); }, 0) : 100;
    if (tot > 100.05) return stop("The shares add up to " + R(tot * 100) / 100 + "%. Check them: they can’t be more than 100%.");

    var let_ = v.lcu === "let", fix = v.lcf === "fix", ready = v.lcr !== "no", step = ready ? +v.lcr || 0 : 0;
    var cap = fix || v.lcl ? L.home24bLow : L.home24b;
    var claim = function (c, w, b) {
      var own = b.bow !== "no", old = b.brg !== "new", o = { i: 0, e: 0, p: 0 };
      if (!own || !ready) return o;
      var i = c.i * w, e = step ? pre * w / 5 : 0;
      if (let_) { o.i = R(i); o.e = R(e); }
      else if (old) { o.i = R(Math.min(i, cap)); o.e = R(Math.min(e, cap - Math.min(i, cap))); }
      if (old && !fix) o.p = R(Math.min(c.p * w, Math.max(0, L.c80 - pos(b.bcc))));
      return o;
    };
    var per = all.map(function (b, k) {
      var w = given ? pos(b.bsh) / 100 : 1 / n;
      return { k: k + 1, b: b, w: w, own: b.bow !== "no", old: b.brg !== "new", si: R(f.i * w), sp: R(f.p * w), se: R(step ? pre * w / 5 : 0), emp: claim(a, w, b), ret: claim(f, w, b) };
    });

    var me = per[0], mi = me.emp.i + me.emp.e, ri = me.ret.i + me.ret.e, out = {}, verdict, sub, hint = [], notes = [];
    if (!ready) {
      verdict = "Nothing to claim yet: the home is <em>not ready</em>";
      sub = "Keep every certificate. One fifth of the interest from before comes off each year for five years, starting with the year you get the home.";
    } else if (!me.own) {
      verdict = "You have <em>nothing to claim</em>: you are not an owner";
      sub = "Interest comes off income from a home you own. A borrower who is not an owner has no such income.";
    } else if (!mi && !me.emp.p && !ri && !me.ret.p) {
      verdict = "You have <em>nothing to claim</em> this year";
      sub = me.old ? "Check the figures and the limits below." : "In the new regime a home you live in gives no deduction. Principal gives none either.";
    } else {
      verdict = "Give your employer: <em>" + M(mi) + "</em> interest" + (me.old && !fix ? " and <em>" + M(me.emp.p) + "</em> principal" : "");
      sub = "In your return: " + M(ri) + " interest" + (me.old && !fix ? " and " + M(me.ret.p) + " principal" : "") + ". " +
        (haveF && haveA ? "The return uses the final certificate." : "Check it against the final certificate, which comes after 31 March.");
    }

    var table = { head: ["", "Share", "Employer", "Return"], rows: [] };
    var none = function (x) { return x || "Nothing"; };
    per.forEach(function (p) {
      var who = per.length > 1 ? (p.k === 1 ? "You: " : "Borrower " + p.k + ": ") : "";
      var add = function (t, s, e, r) { table.rows.push({ cells: [who + t, s, none(e), none(r)] }); };
      add("interest this year", p.si, p.emp.i, p.ret.i);
      if (step && pre) add("earlier interest, part " + step + " of 5", p.se, p.emp.e, p.ret.e);
      add("principal", p.sp, p.emp.p, p.ret.p);
      out["b" + p.k + "i"] = p.emp.i; out["b" + p.k + "e"] = p.emp.e; out["b" + p.k + "p"] = p.emp.p;
      out["b" + p.k + "ri"] = p.ret.i; out["b" + p.k + "re"] = p.ret.e; out["b" + p.k + "rp"] = p.ret.p;
    });

    if (ready && !let_ && per.some(function (p) { return p.own && p.old && p.si + p.se > cap; }))
      hint.push("<b>Some interest is above the limit.</b> For a home you live in, each owner can claim up to " + M(cap) + " a year in the old regime, earlier interest included. The rest is not carried to next year.");
    if (ready && !fix && per.some(function (p) { return p.own && p.old && p.sp > p.ret.p; }))
      hint.push("<b>Some principal does not fit.</b> It shares the " + M(L.c80) + " limit with your other savings.");
    if (haveA && haveF) {
      var di = ri - mi, dp = me.ret.p - me.emp.p;
      hint.push(di || dp ? "<b>The final certificate changes your claim.</b> " + [di ? "Interest is " + M(Math.abs(di)) + (di < 0 ? " less" : " more") : "", dp ? "principal is " + M(Math.abs(dp)) + (dp < 0 ? " less" : " more") : ""].filter(Boolean).join(", ").replace(/^p/, "P") +
        " in the return than you gave the employer." : "The two certificates give you the same claim.");
    }
    if (let_ && ready) hint.push("<b>The home is let out.</b> The interest comes off the rent, so you also need the rent and property tax. If that leaves a loss, tell your employer on Form No. 122." +
      (per.some(function (p) { return !p.old; }) ? " In the new regime a house loss can’t reduce salary income." : " In the old regime up to " + M(L.hpLoss) + " of the loss can reduce other income this year."));
    if (per.some(function (p) { return !p.own; }) && ready && me.own) hint.push("A borrower who is not an owner has nothing to claim here.");
    if (!ready && pre) notes.push("Your earlier interest so far: " + M(pre) + " for the whole loan. Interest up to 31 March before the year you get the home goes into the five parts.");
    if (ready && pre && !step) notes.push("The earlier interest is not counted: its five years are over, or the home was ready from the start.");
    if (tot < 99.95) notes.push("The shares add up to " + R(tot * 100) / 100 + "%. The rest of the loan is not shown.");
    if (fix) notes.push("A repair loan gives no deduction for principal.");
    if (step && pre && !let_ && per.some(function (p) { return p.own && !p.old; })) notes.push("New regime: the Act names this year’s interest as not allowed for a home you live in. It does not name the earlier interest. This page counts none, the careful reading.");
    if (ready && !let_ && per.some(function (p) { return p.own && p.old; })) notes.push("Two homes you live in share one limit of " + M(L.home24b) + " for each owner.");
    out.share = R(me.w * 10000) / 100; out.people = per.length;

    var plain = function (c) { return typeof c === "number" ? c : T.strip(String(c)); };
    return {
      verdict: verdict, sub: sub, table: table, hint: hint.join("<br>"), notes: notes, n: out,
      next: ready ? '<p><b>What to do</b></p><ul class="lc-l"><li>Now: give your share to your own employer on Form No. 124, or on its own screen. Add the lender’s name, address and PAN, and the certificate.</li>' +
        "<li>After 31 March: get the final certificate and compare it with these figures.</li><li>When you file: put the interest in the house property part and the principal in the section 123 (old 80C) part. The names of the boxes can change.</li>" +
        "<li>Keep the certificate, the sale deed and proof of who paid each EMI.</li></ul>" : "",
      text: T.strip(verdict) + ". " + sub,
      csv: [["Item"].concat(table.head.slice(1))].concat(table.rows.map(function (r) { return r.cells.map(plain); }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

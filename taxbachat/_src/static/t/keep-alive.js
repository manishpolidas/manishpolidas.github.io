/* PPF and Sukanya Samriddhi keep-alive checker. Rules (tools/keep_alive.py, from the 2019 scheme texts):
   PPF: at least the minimum each tax year; a discontinued account is revived before maturity with the minimum for each
   year missed plus a ₹50 fee (once or per year is not clear, so no PPF total is shown: data.ppf.feeSure is false).
   Sukanya: at least the minimum each tax year for 15 years from opening; within those 15 years a default is regularised
   with the minimum plus a ₹50 penalty for each year missed. After 15 years it can't be.
   TB.keepAlive.compute(v, today) is pure: today is "YYYY-MM-DD", so tests can fix it. */
(function () {
  var T = TB.T, D = T.data(), P = D.ppf, S = D.ssy, money = T.money;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var words = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var whole = function (x) { return typeof x === "number" && isFinite(x) && x >= 0 && Math.floor(x) === x; };
  var yrs = function (n) { return n + (n === 1 ? " year" : " years"); };
  // The 31 March that ends the tax year containing today.
  var mar31 = function (today) { var y = +today.slice(0, 4), m = +today.slice(5, 7); return (m >= 4 ? y + 1 : y) + "-03-31"; };
  var daysTo = function (a, b) { return Math.round((Date.parse(b + "T00:00:00Z") - Date.parse(a + "T00:00:00Z")) / 864e5); };

  function compute(v, today) {
    if (!v.ppf && !v.ssy) return { empty: true, emptySub: "Choose PPF or Sukanya Samriddhi to start." };
    var end = mar31(today), ey = +end.slice(0, 4), ty = (ey - 1) + "-" + String(ey).slice(2), r = { end: end, ty: ty, left: daysTo(today, end) };
    // round-94 F35: paid so far this tax year. Blank: nothing changes. due is what is left of this year's minimum.
    var g = v._given || {}, due = function (min, id) { return g[id] ? Math.max(0, min - (v[id] || 0)) : min; };
    if (v.ppf) {
      var n = v.ppf_miss || 0;
      if (!whole(n) || n > P.most) return { empty: true, bad: "ppf", emptySub: "PPF: enter the tax years missed as a whole number from 0 to " + P.most + "." };
      r.ppf = { n: n, min: P.min, paid: g.ppf_paid ? v.ppf_paid || 0 : null, due: due(P.min, "ppf_paid"), arrears: n * P.min, fee: n ? P.fee : 0, revive: n ? (P.feeSure ? n * P.min + P.fee : null) : 0 };
    }
    if (v.ssy) {
      var m = v.ssy_miss || 0, age = v.ssy_yrs || 0, given = v._given && v._given.ssy_yrs;
      if (!whole(m) || m > S.payYears) return { empty: true, bad: "ssy", emptySub: "Sukanya: enter the tax years missed as a whole number from 0 to " + S.payYears + "." };
      if (!whole(age) || age > 21) return { empty: true, bad: "ssy", emptySub: "Sukanya: enter the full years since the account was opened, from 0 to 21." };
      if (m > 0 && !given) return { empty: true, bad: "ssy", emptySub: "Sukanya: enter the full years since the account was opened. A missed year can be put right only within " + S.payYears + " years of opening." };
      if (m > age) return { empty: true, bad: "ssy", emptySub: "Sukanya: the years missed can’t be more than the full years since the account was opened." };
      var open = age < S.payYears;
      r.ssy = { n: m, open: open, ok: open || m === 0, min: open ? S.min : 0,
        arrears: open ? m * S.min : 0, penalty: open ? m * S.penalty : 0, revive: open ? m * (S.min + S.penalty) : (m ? null : 0) };
      r.ssy.paid = open && g.ssy_paid ? v.ssy_paid || 0 : null;
      r.ssy.due = open ? due(S.min, "ssy_paid") : 0;
      r.ssy.total = open ? r.ssy.revive + r.ssy.due : 0;
    }
    return r;
  }

  function view(r) {
    var by = words(r.end), rows = [], work = [], notes = [], parts = [], ics = [], hint = "";
    var pp = r.ppf, ss = r.ssy, eng = false, en = function (s) { return '<span lang="en-IN">' + s + "</span>"; };
    if (pp) {
      rows.push(["PPF: minimum for " + r.ty, pp.min]);
      if (pp.paid != null) rows.push([en("PPF: paid in so far"), pp.paid], [en("PPF: still due"), pp.due]);
      if (pp.n) {
        rows.push(["PPF: missed deposits, " + pp.n + " × " + money(P.min), pp.arrears]);
        rows.push(["PPF: revival fee", money(P.fee) + (P.feeSure ? "" : ", once or for each year missed: check with your post office or bank")]);
        rows.push(["PPF: total to revive", pp.revive == null ? "Ask your post office or bank" : pp.revive]);
        work.push(["PPF missed deposits", pp.n + " × " + money(P.min), pp.arrears]);
        if (!P.feeSure) hint = "PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”. "
          + "It doesn’t say plainly whether the " + money(P.fee) + " is once or for each year, so no PPF total is shown here. Check with your post office or bank, and revive it before the account matures.";
        if (!pp.due) { eng = true; parts.push("PPF: <em>" + money(pp.arrears) + "</em> of missed deposits and the fee to revive it"); }
        else parts.push("PPF: <em>" + money(pp.due) + "</em> for this year, plus " + money(pp.arrears) + " of missed deposits and the fee to revive it");
      } else if (!pp.due) { eng = true; parts.push("PPF: <em>nothing more to pay</em>"); }
      else parts.push("PPF: at least <em>" + money(pp.due) + "</em>");
      if (pp.due) ics.push("at least " + money(pp.due) + " into PPF");
      else if (pp.n) ics.push(money(pp.arrears) + " of missed deposits and the revival fee into PPF");
    }
    if (ss) {
      if (ss.open) {
        rows.push(["Sukanya: minimum for " + r.ty, ss.min]);
        if (ss.paid != null) rows.push([en("Sukanya: paid in so far"), ss.paid], [en("Sukanya: still due"), ss.due]);
        if (ss.n) {
          rows.push(["Sukanya: missed deposits, " + ss.n + " × " + money(S.min), ss.arrears]);
          rows.push(["Sukanya: penalty, " + ss.n + " × " + money(S.penalty), ss.penalty]);
          rows.push(["Sukanya: to regularise", ss.revive]);
          rows.push(["Sukanya: total by " + by, ss.total]);
          work.push(["Sukanya missed deposits", ss.n + " × " + money(S.min), ss.arrears],
            ["Sukanya penalty", ss.n + " × " + money(S.penalty), ss.penalty],
            ["To regularise", "Missed deposits + penalty", ss.revive],
            ["Total by " + by, "To regularise + " + money(ss.due) + " for " + r.ty, ss.total]);
          parts.push("Sukanya: <em>" + money(ss.total) + "</em>, which regularises " + yrs(ss.n) + " missed");
          ics.push(money(ss.total) + " into Sukanya Samriddhi (" + money(ss.due) + " for this year and " + money(ss.revive) + " to regularise)");
        } else if (!ss.due) { eng = true; parts.push("Sukanya: <em>nothing more to pay</em>"); }
        else {
          parts.push("Sukanya: at least <em>" + money(ss.due) + "</em>");
          ics.push("at least " + money(ss.due) + " into Sukanya Samriddhi");
        }
        notes.push("Sukanya deposits are taken for " + S.payYears + " years from opening; a missed year can be regularised only within those " + S.payYears + " years.");
      } else {
        rows.push(["Sukanya: deposits", "None: deposits stop " + S.payYears + " years after opening"]);
        if (ss.n) {
          rows.push(["Sukanya: missed years", "Can’t be regularised now"]);
          parts.push("Sukanya: the " + yrs(ss.n) + " missed <em>can’t be regularised</em>");
          notes.push("A Sukanya account in default that isn’t regularised within " + S.payYears + " years of opening can’t be regularised later. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed.");
        } else parts.push("Sukanya: <em>nothing due</em>, deposits have ended");
      }
    }
    var nothing = (!pp || !pp.n) && (!ss || !ss.n);
    var verdict = "By " + by + ": " + parts.join("; "), done = [pp, ss].every(function (x) { return !x || (x.paid != null && !x.due && !x.n); });
    if (done) verdict = "<em>Nothing more to pay</em> by " + by;
    if (eng || done) verdict = en(verdict);
    var sub = (nothing ? "Nothing to revive. " : "") + (r.left === 0 ? "That is today." : r.left === 1 ? "That is tomorrow." : "That is " + r.left + " days away.")
      + " Pay a few days early: a deposit made after 31 March counts for the next tax year.";
    if (done) sub = en("This year’s minimum is in, and no missed years to put right. After 31 March a new tax year starts, with its own minimum.");
    notes.push("Each tax year’s total, the deposits for missed years included, stays within " + money(P.max) + " for each scheme.",
      "Your post office or bank works out the exact sum when you apply; ask them before you pay.");
    var ev = ics.length ? { iso: r.end, slug: "ppf-ssy-keep-alive-checker", name: "PPF and Sukanya minimum deposits for " + r.ty,
      line: "Put " + ics.join(" and ") + " before 31 March, so the account doesn’t lapse." } : null;
    var html = ev ? '<p class="ka-ics"><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(ev)) +
      '" data-file="ppf-sukanya-31-march.ics">Add a 31 March reminder to my calendar</button></p>' : "";
    return {
      verdict: verdict, sub: sub, rows: rows, work: work.length ? work : null, hint: hint, html: html, notes: notes,
      n: {
        days: r.left, ppf_due: pp ? pp.due : 0, ssy_due: ss ? ss.due : 0,
        ppf_min: pp ? pp.min : 0, ppf_arrears: pp ? pp.arrears : 0, ppf_fee: pp ? pp.fee : 0, ppf_revive: pp ? pp.revive : 0,
        ssy_min: ss ? ss.min : 0, ssy_arrears: ss ? ss.arrears : 0, ssy_penalty: ss ? ss.penalty : 0,
        ssy_revive: ss ? ss.revive : 0, ssy_total: ss ? ss.total : 0, ssy_ok: ss ? (ss.ok ? 1 : 0) : 1
      },
      ics: ev ? [ev] : [],
      csv: [["Item", "Amount"]].concat(rows.map(function (x) { return [T.strip(x[0]), typeof x[1] === "number" ? money(x[1]) : x[1]]; })),
      share: T.strip(verdict) + "."
    };
  }

  TB.keepAlive = { compute: compute, view: view, mar31: mar31 };
  TB.tool({
    // round-94 F35: ask about an account only once it is ticked.
    render: function (r, v) {
      ["ppf", "ssy"].forEach(function (k) { var e = document.getElementById(k + "more"); if (e) e.hidden = !v[k]; });
    },
    calc: function (v) {
      var r = compute(v, TB.todayIST());
      return r.empty ? r : view(r);
    }
  });
})();

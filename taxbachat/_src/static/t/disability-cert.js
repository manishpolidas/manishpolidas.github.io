/* Disability certificate tracker: the tax years a certificate covers (Income-tax Rules, 2026, rule 61(3); sections
   127(7) and 154(2)(b) of the Income-tax Act, 2025), when a new one is needed and which form (rule 61(2)).
   TB.discert.compute is pure: dates are "YYYY-MM-DD" and today is passed in. Figures from tools/disability_cert.py. */
(function () {
  var T = TB.T, M = T.money, R = T.data().rule, esc = TB.esc, NEW_ACT = 2026;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m || +m[1] < 1950 || +m[1] > 2150) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var words = function (s) { var m = s.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var start = function (s) { return +s.slice(5, 7) >= 4 ? +s.slice(0, 4) : +s.slice(0, 4) - 1; };   // tax year's first calendar year
  var ty = function (y) { return y + "-" + ("0" + (y + 1) % 100).slice(-2); };
  var ul = function (a) { return '<ul class="dc-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  // first/last: tax years covered (last null if permanent); newBy: last day a new certificate leaves no further gap.
  function compute(o, today) {
    var perm = o.kind === "perm", cur = start(today), first = start(o.issue), last = perm ? null : start(o.expiry);
    var state = perm ? "perm" : last < cur ? "lapsed" : last === cur ? "last" : "ok";
    var need = perm ? null : Math.max(last + 1, cur), gap = [], y;
    if (state === "lapsed") for (y = last + 1; y < cur; y++) gap.push(ty(y));
    return { state: state, cur: cur, first: first, last: last, years: perm ? null : last - first + 1,
      need: need, newBy: perm ? null : (need + 1) + "-03-31", gap: gap,
      expired: !perm && o.expiry < today };
  }

  function calc(v) {
    var pct = +v.pct || 0, perm = v.kind === "perm", today = TB.todayIST(), self = v.who !== "dep";
    var bad = !valid(v.issue) ? "Enter the date the certificate was issued."
      : v.issue > today ? "Enter an issue date that is not in the future."
        : !perm && !valid(v.expiry) ? "Enter the date it is valid until, or choose Permanent."
          : !perm && v.expiry < v.issue ? "Choose an end date that is after the issue date."
            : !pct || pct > 100 ? "Enter the disability percentage, from 1 to 100." : "";
    if (bad) return { empty: true, emptySub: bad };

    var r = compute({ kind: v.kind, issue: v.issue, expiry: v.expiry }, today), nt = v.type === "ntrust";
    var low = pct < R.minPct, cap = low ? 0 : pct >= R.sevPct ? R.severe : R.base;
    var sec = self ? "section 154, old 80U" : "section 127, old 80DD", form = nt ? "Form No. 30" : "The notified disability certificate form";
    var amount = low ? "None under " + R.minPct + "%" : (self ? "" : "Up to ") + T.strip(M(cap));
    var notes = [], steps = [], rows = [], ev = [], y, verdict, sub;

    if (low) {
      verdict = "Under " + R.minPct + "%: <em>no deduction</em>";
      sub = "The certificate must show " + R.minPct + "% or more.";
      if (nt) notes.push("The " + R.minPct + "% test comes from the general disability law. For autism, cerebral palsy or multiple disability the text may be read differently: ask a chartered accountant.");
    } else if (perm) {
      verdict = "Permanent: <em>no last year</em>";
      sub = "It covers " + ty(r.first) + ", the year it was issued, and each tax year after that.";
    } else if (r.state === "lapsed") {
      verdict = "Your certificate stopped covering you after <em>" + ty(r.last) + "</em>";
      sub = "To claim for " + ty(r.cur) + ", get a new certificate issued by " + words(r.newBy) + ".";
    } else {
      verdict = "Last tax year covered: <em>" + ty(r.last) + "</em>";
      sub = r.expired ? "It expired on " + words(v.expiry) + " but still covers the whole of " + ty(r.last) + ". For " + ty(r.need) + " you need a new one."
        : "It is valid until " + words(v.expiry) + " and covers the whole of that tax year. For " + ty(r.need) + " you need a new one.";
    }

    if (!low) {
      var to = perm ? Math.max(r.cur, r.first) + 1 : Math.max(r.need, r.last), from = Math.max(r.first, to - 11);
      for (y = from; y <= to; y++) {
        var ok = perm || y <= r.last;
        rows.push({ cls: y === r.cur ? "hi" : "", cells: [ty(y) + (y === r.cur ? " (now)" : ""), ok ? "Yes" : "No", ok ? amount
          : y < r.cur ? "Not covered, unless you held another certificate" : "Needs a new certificate issued by 31 March " + (y + 1)] });
      }
      if (from > r.first) notes.push("The table shows the latest " + rows.length + " years. The first year covered is " + ty(r.first) + ".");
      if (r.first < NEW_ACT) notes.push("Tax years before " + ty(NEW_ACT) + " come under the 1961 Act (80U or 80DD, now sections 154 and 127) and its own rules. They are shown by the same count, so check them before you rely on them.");
      if (!perm) {
        if (v.expiry >= today) ev.push({ iso: v.expiry, slug: "disability-certificate-tracker", name: "Disability certificate renewal", line: "The certificate is valid until today. It covers tax year " + ty(r.last) + "." });
        if (r.newBy >= today) ev.push({ iso: r.newBy, slug: "disability-certificate-tracker", name: "New disability certificate for " + ty(r.need), line: "A certificate issued after today does not cover tax year " + ty(r.need) + "." });
        if (r.gap.length) notes.push("Years with no cover: " + r.gap.join(", ") + ". A new certificate counts from the year it is issued, so it doesn't reach back to them.");
        steps.push(r.expired ? "Ask the medical authority for a reassessment now." : "Ask for the reassessment two or three months before " + words(v.expiry) + ".");
        steps.push("Have the new certificate issued by " + words(r.newBy) + ", the last day that covers " + ty(r.need) + ".");
      }
      steps.push(nt ? "Get Form No. 30 signed by a neurologist, or a Civil Surgeon or Chief Medical Officer of a government hospital."
        : "Keep the disability certificate in the notified form from the medical authority.");
      steps.push("File a copy with the return for each year you claim.");
      notes.push((self ? "The deduction is a fixed sum" : "The Act says “up to” this amount for a dependant, so keep the bills") + ". Old regime only, and only for a resident in India.");
      if (!self) notes.push("You can't claim for a dependant who claims the deduction for themselves.");
      if (!nt) notes.push("Rule 61 names the certificate forms of 2001 and 2002. If yours is under the 2016 disability law or is a UDID card, ask what to attach.");
    }

    var html = ev.length ? '<p class="dc-i">' + ev.map(function (e, i) {
      return '<button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(e)) + '" data-file="disability-certificate-' + (i + 1) + '.ics">Add ' + words(e.iso) + " to my calendar</button>";
    }).join("") + "</p>" : "";
    return {
      verdict: verdict, sub: sub,
      rows: low ? [["Deduction", amount]] : [["First tax year covered", ty(r.first)], ["Last tax year covered", perm ? "No end date" : ty(r.last)],
        perm ? null : ["Certificate valid until", words(v.expiry)], perm ? null : ["New certificate needed by", words(r.newBy)],
        ["Form with your return", form], ["Deduction each year (" + sec + ")", amount]],
      table: low ? null : { head: ["Tax year", "Covered", "Deduction"], rows: rows },
      html: html, notes: notes, ics: ev,
      next: steps.length ? '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>" : "",
      n: { state: low ? "low" : r.state, first: ty(r.first), last: perm ? "" : ty(r.last), years: r.years || 0, newBy: r.newBy || "", gap: r.gap.length, cap: cap, events: low ? 0 : ev.length },
      share: T.strip(verdict) + ".",
      csv: [["Tax year", "Covered", "Deduction"]].concat(rows.map(function (x) { return x.cells; }))
    };
  }

  TB.discert = { compute: compute };
  TB.tool({ calc: calc });
})();

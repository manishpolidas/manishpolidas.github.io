/* PF withdrawal check: how much of a PF balance can come out for a reason, and how much stays.
   The shares, months and counts are the page's data (tools/pf_withdraw.py RULE), read from the press releases cited there.
   Two versions are worked out side by side: the 25% / 12-month rule PIB described on 31 October 2026, and the 10% / 2-month
   rule the EPF board approved on 19 November 2026, whose notification we could not confirm. The first is the headline. */
(function () {
  var T = TB.T, money = T.money;
  function mo(n) { return n + (n === 1 ? " month" : " months"); }
  function steps(a) { return "<ul class=\"bullets\">" + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; }
  function stop(s) { return { empty: true, emptySub: s }; }

  TB.tool({
    calc: function (v) {
      var R = T.data() || {}, g = v._given || {}, why = v.pf_why || "ill";
      var ee = Math.max(0, v.pf_ee || 0), er = Math.max(0, v.pf_er || 0), bal = ee + er, need = Math.max(0, v.pf_need || 0);
      var svc = Math.floor(Math.max(0, v.pf_svc || 0)), idle = Math.floor(Math.max(0, v.pf_idle || 0)), used = Math.floor(Math.max(0, v.pf_used || 0));
      if (!bal) return stop("Enter your own and your employer’s PF balance from your passbook.");
      if (!g.pf_svc) return stop("Enter how many months you have been a PF member.");
      if (why === "job" && !g.pf_idle) return stop("Enter how many months you have been without a job. Enter 0 if you left this month.");
      var limit = why === "edu" ? R.edu : why === "wed" ? R.wed : 0, full = ["ret", "dis", "cut", "abr"].indexOf(why) >= 0;

      // One rule: keep = share that stays, wait = months without a job before everything can come out.
      function run(keep, wait) {
        if (full) return { out: bal, why: "full" };
        if (why === "job" && idle >= wait) return { out: bal, why: "wait" };
        if (why === "job" && svc < R.service) return { out: null, why: "ask" };
        if (svc < R.service) return { out: 0, why: "service" };
        if (limit && used >= limit) return { out: 0, why: "count" };
        return { out: Math.floor(bal * (100 - keep) / 100 + 1e-6), why: "part" };
      }
      var a = run(R.keep, R.wait), b = run(R.keepNew, R.waitNew);
      var stay = a.out == null ? null : bal - a.out, more = R.service - svc;

      var verdict, sub, hints = [], next = [];
      if (a.why === "full") {
        verdict = "You can ask for the whole <em>" + money(bal) + "</em>";
        sub = "PIB lists this reason among those where the full balance can come out, with nothing kept back.";
      } else if (a.why === "wait") {
        verdict = "You can ask for the whole <em>" + money(bal) + "</em>";
        sub = "You have been without a job for " + mo(idle) + ". After " + mo(R.wait) + " the part kept back can come out too.";
      } else if (a.why === "ask") {
        verdict = "Not clear yet: <em>ask EPFO</em> before you count on it";
        sub = "You have under " + mo(R.service) + " of membership and lost your job. The official notes we read do not say which rule wins. After " + mo(R.wait) + " without a job, the full balance can come out.";
      } else if (a.why === "service") {
        verdict = "Nothing yet: you need <em>" + mo(more) + "</em> more";
        sub = "Every part withdrawal needs " + mo(R.service) + " of PF membership. You have " + mo(svc) + ".";
      } else if (a.why === "count") {
        verdict = "No more withdrawals for this reason: <em>" + used + " of " + limit + "</em> used";
        sub = "The limit is " + limit + " for " + (why === "edu" ? "education" : "marriage") + ". Another reason that fits you may still be open.";
      } else {
        verdict = "You can ask for up to <em>" + money(a.out) + "</em> now";
        sub = money(stay) + " (" + R.keep + "%) stays in your PF and goes on earning interest.";
        if (why === "job") hints.push("<b>The rest:</b> " + money(stay) + " can come out after " + mo(R.wait) + " without a job. That is " + mo(R.wait - idle) + " from now.");
      }
      if (need && a.out != null) hints.push(need <= a.out ? "<b>You need " + money(need) + ".</b> It fits within the limit. Taking only that leaves " + money(bal - need) + " in your PF."
        : "<b>You need " + money(need) + ".</b> That is " + money(need - a.out) + " more than you can take now.");
      var differ = a.out !== b.out;
      if (differ) hints.push("<b>A bigger amount may be on its way.</b> On 19 November 2026 the EPF board approved keeping back " + R.keepNew + "% and a wait of " + mo(R.waitNew) +
        ". That would let you ask for " + money(b.out) + ". We could not confirm it is in force, so ask EPFO before you count on it.");
      if (limit && a.why === "part") hints.push("<b>Count:</b> this would be number " + (used + 1) + " of " + limit + " for this reason.");

      function show(x) { return x.out == null ? "Ask EPFO" : money(x.out); }
      function left(x) { return x.out == null ? "Ask EPFO" : money(bal - x.out); }
      var table = { head: ["Rule", "You can ask for", "Stays in PF"], rows: [
        { cls: "hi", cells: ["Keep " + R.keep + "%, full after " + mo(R.wait) + " without a job", show(a), left(a)] },
        { cells: ["Keep " + R.keepNew + "%, full after " + mo(R.waitNew) + " (approved, not confirmed in force)", show(b), left(b)] }] };

      var work = [["Your balance", "Your share " + money(ee) + " + employer’s share " + money(er), bal]];
      if (a.why === "part") work.push(["Kept back", money(bal) + " × " + R.keep + "%", stay], ["You can ask for", "Balance less the part kept back", a.out]);
      else if (a.out != null) work.push(["You can ask for", a.out ? "The full balance" : "Nothing under this rule today", a.out]);
      next.push("Open your PF passbook and check both balances. Leave out the pension (EPS) part.");
      next.push("Check that your UAN is active and your Aadhaar, PAN and bank account are up to date with EPFO.");
      if (a.out) next.push("See if tax or TDS applies, above all if you have under five years of service.");
      next.push("Make the claim on EPFO’s own member site or app. The amount EPFO shows you there is the one that counts.");

      return {
        verdict: verdict, sub: sub, table: table, work: work, next: steps(next),
        rows: [["Balance", bal], ["You can ask for now", a.out == null ? "Ask EPFO" : a.out], ["Stays in PF", stay == null ? "Ask EPFO" : stay]],
        hint: hints.map(function (x) { return "<p>" + x + "</p>"; }).join(""),
        notes: ["We take " + R.keep + "% of the whole balance, interest included. One official note says “25% of the contributions”, so EPFO’s figure may differ a little, above all if you have withdrawn before.",
          "If your employer runs its own PF trust, ask the trust: its steps may differ."],
        n: { bal: bal, now: a.out, stay: stay, alt: b.out, state: a.why, altState: b.why },
        text: "PF withdrawal check: " + (a.out == null ? "ask EPFO." : "up to " + money(a.out) + " of " + money(bal) + " now."),
        csv: [["Rule", "You can ask for", "Stays in PF"], ["Keep " + R.keep + "%", a.out == null ? "Ask EPFO" : a.out, stay == null ? "Ask EPFO" : stay],
          ["Keep " + R.keepNew + "% (not confirmed in force)", b.out == null ? "Ask EPFO" : b.out, b.out == null ? "Ask EPFO" : bal - b.out]]
      };
    }
  });
})();

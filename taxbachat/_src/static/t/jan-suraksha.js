/* PMJJBY (life) and PMSBY (accident): cover at an age, a claim, two premiums, stopping (sources: tools/jan_suraksha.py).
     PMJJBY: join 18 to 50, cover to 55; nothing certain in the first 30 days from joining (first clear day = joining day + 30)
     PMSBY:  18 to 70; accident only: 2 lakh, or 1 lakh for one eye, hand or foot
   The cover year runs from 1 June to 31 May. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, SLUG = "pmjjby-pmsby-cover-checker";
  var link = function (slug, s) { return '<a href="' + TB.base + slug + '/">' + s + "</a>"; };
  var ul = function (a) { return '<ul class="js-l"><li>' + a.join("</li><li>") + "</li></ul>"; };
  var yearEnd = function (iso) { return (+iso.slice(0, 4) + (+iso.slice(5, 7) >= 6 ? 1 : 0)) + "-05-31"; };
  var joinCost = function (m) { var k = m >= 6 && m <= 8 ? 0 : m >= 9 && m <= 11 ? 1 : m === 12 || m <= 2 ? 2 : 3; return D.jjby[k][0]; };
  var LIFE = "PMJJBY (life)", ACC = "PMSBY (accident)";

  function calc(v) {
    var n = { state: "", j: "", s: "", pay: 0, any: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), need = v.need || "see", has = v.has || "both", a = Math.floor(v.yrs || 0), given = !!(v._given ? v._given.yrs : v.yrs);
    var hj = has === "both" || has === "j", hs = has === "both" || has === "s", dup = !!v.dup, what = v.what || "nat";
    var end = yearEnd(today), rows = [], notes = [], hint = "";
    var letter = function (L) {
      n.draft = L.join("\n");
      return "<h3>A letter to the bank</h3><p>Your own words: change them, fill the blanks, keep only what is true.</p>" +
        '<textarea id="js-draft" class="js-m" readonly aria-label="A letter to the bank">' + TB.esc(n.draft) + '</textarea>' +
        '<p><button type="button" class="btn ghost small" data-copy-from="js-draft">Copy the letter</button></p>';
    };
    var out = function (state, verdict, sub, html, steps) {
      n.state = state;
      return { verdict: verdict, sub: sub, rows: rows, notes: notes, hint: hint, html: html || "", next: "<p><b>What to do</b></p>" + ul(steps), n: n,
        text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows.map(function (r) { return [T.strip(r[0]), T.strip(String(r[1]))]; })) };
    };
    var names = hj && hs ? "PMJJBY and PMSBY" : hj ? "PMJJBY" : "PMSBY";
    var plan = hj && hs ? "both plans" : hj ? "PMJJBY" : "PMSBY";
    if (dup) notes.push("Two accounts do not mean two covers. You may join each plan through one account only, and the PMSBY note keeps the benefit at " + T.money(D.big) + ". Keep one, and ask the other bank to stop and to return the extra premium.");

    if (need === "stop") {
      if (has === "no" || has === "ns") {
        return out("find", "First <em>find the debit</em>", "Look in your passbook for " + T.money(D.full) + " or " + T.money(D.sby) + ", mostly around the end of May or early June.", "", [
          "Ask the bank if you are in PMJJBY or PMSBY.", link("bank-debit-decoder", "Another amount? See what it was") + "."]);
      }
      rows.push(["Next premium", "For the year from 1 June " + end.slice(0, 4)], ["Saved by stopping", T.money((hj ? D.full : 0) + (hs ? D.sby : 0)) + " a year"],
        ["Cover given up", (hj ? T.money(D.big) + " for death from any cause" : "") + (hj && hs ? ", and " : "") + (hs ? "up to " + T.money(D.big) + " for an accident" : "")]);
      return out("stop", "Write to your bank before <em>" + Q.words(end) + "</em>", "The debit repeats every year on the one yes you gave. The bank may have its own form, and an earlier last day.",
        letter(["To: The Branch Manager, [bank and branch]", "Date: [date]", "", "Subject: Stop the yearly premium for " + names, "",
          "Please stop the yearly auto-debit for " + plan + " from my account, starting with the year from 1 June " + end.slice(0, 4) + "."].concat(
          dup ? ["The same premium was also taken from another account of mine. Please return the extra one, or tell me why not."] : [],
          ["", "Please tell me in writing:", "- that the debit is stopped;", "- the last day of the cover I have already paid for.", "", "I have not written my full account number here.", "", "[Your name]"])), [
          "Send it by the bank’s app or email, or hand it in and get a stamped copy.", "Check your account in late May and early June.",
          "Think first: " + T.money(D.big) + " of cover for " + T.money(hj ? D.full : D.sby) + " a year is hard to buy elsewhere, and joining again has an age limit."]);
    }

    if (!given) return no("Enter the age of the person covered.");
    if (a > 120) return no("Enter an age of up to 120.");
    var ref = today;
    if (need === "claim") {
      if (!v.wd) return no("Enter the date it happened.");
      if (!Q.valid(v.wd)) return no("Enter the date again: it does not exist.");
      if (Q.before(today, v.wd)) return no("Enter a date that is not in the future.");
      ref = v.wd;
    }
    if (v.jd && !Q.valid(v.jd)) return no("Enter the joining date again: it does not exist.");
    if (v.jd && Q.before(ref, v.jd)) return no(need === "claim" ? "Enter a joining date on or before the day it happened." : "Enter a joining date that is not in the future.");

    // Where each plan stands on that day
    var clear = v.jd ? Q.iso(Q.day(v.jd) + D.lien) : "", wait = !!clear && Q.before(ref, clear);
    n.j = !hj ? "none" : a < D.jJoin[0] ? "young" : a > D.jEnd ? "over" : wait ? "wait" : "on";
    n.s = !hs ? "none" : a < D.sJoin[0] ? "young" : a > D.sJoin[1] ? "over" : "on";
    n.clear = clear;
    if (n.j === "over" || n.s === "over") hint = "The premium was taken, but the " + (n.j === "over" ? "PMJJBY cover ends at " + D.jEnd : "") + (n.j === "over" && n.s === "over" ? " and the " : "") +
      (n.s === "over" ? "PMSBY cover ends at " + D.sJoin[1] : "") + ". Ask the bank in writing if there is any cover, and to return the premium if there is none.";
    if (n.j === "young" || n.s === "young") hint = "Both plans start at 18. Ask the bank why the premium was taken.";
    if (hj && a > D.jJoin[1] && a <= D.jEnd) notes.push("PMJJBY goes on up to " + D.jEnd + " only for people who joined before " + D.jJoin[1] + ". If the cover started later than that, or has stopped, ask the bank.");
    if (hj && a === D.jEnd) notes.push("At " + D.jEnd + " the PMJJBY cover is about to end, or has ended. Ask the bank for the last day.");
    if (hs && (a === D.sJoin[1] || a === D.sJoin[1] - 1)) notes.push("PMSBY ends at " + D.sJoin[1] + ", counted by the nearest birthday. That can be some months before the birthday itself. Ask the bank for the last day.");

    if (need === "claim") {
      var acc = what !== "nat", dis = what === "d1" || what === "d2", ev = { nat: "a death", acc: "a death in an accident", d2: "a serious injury in an accident", d1: "an injury in an accident" }[what];
      if (dis && hj) rows.push([LIFE, "Pays on death only"]);
      else if (hj) rows.push([LIFE, n.j === "on" ? T.money(D.big) : n.j === "wait" ? (acc ? "Ask: within " + D.lien + " days of joining" : "Unlikely: within " + D.lien + " days of joining") : "Unlikely at this age"]);
      if (hs) rows.push([ACC, !acc ? "Pays for accidents only" : n.s === "on" ? T.money(what === "d1" ? D.small : D.big) : "Unlikely at this age"]);
      n.pay = (!dis && n.j === "on" ? D.big : 0) + (acc && n.s === "on" ? (what === "d1" ? D.small : D.big) : 0);
      rows.push(["Cover year", "1 June " + (+yearEnd(ref).slice(0, 4) - 1) + " to " + Q.words(yearEnd(ref))]);
      if (n.j === "wait" && what === "acc") notes.push("The press note names a waiting period of " + D.lien + " days from joining. It does not say if an accident in those days is treated differently. Claim anyway, and ask for the rule in writing.");
      var steps = ["Go to the bank or post office that took the premium. Ask which insurer holds the cover, and for the claim form.",
        dis ? "Keep the hospital papers, the disability certificate and any police report." : "Keep the death certificate, the passbook showing the debit, and the nominee’s ID and bank details" + (acc ? ", with the police and hospital papers." : "."),
        "Go soon. We could not read the time limit for a claim. Get a receipt with the date.", "Never pay a fee or share an OTP to get the money."];
      if (!dis) steps.push(link("death-in-family-path", "The whole list after a death, in order") + ".");
      if (has === "no" || has === "ns") {
        return out("find", "Look for a debit of <em>" + T.money(D.full) + " or " + T.money(D.sby) + "</em> first", "Check every account the person had. Without a premium for that year there is likely no cover.", "",
          ["Look in the passbooks from late May to the day it happened. A person who joined late paid less: " + D.jjby.slice(1).map(function (r) { return T.money(r[0]); }).join(", ") + ".", "Ask each bank and post office to check for PMJJBY and PMSBY."].concat(steps.slice(3)));
      }
      var L = ["To: The Branch Manager, [bank and branch]", "Date: [date]", "", "Subject: Claim under " + names, "", (dis ? "I have an account" : "[Name of the person who died], my [relation], had an account") + " at your branch. The premium for " + plan + " was taken from it on [date].",
        "On " + Q.words(v.wd) + " there was " + ev + ". [Say in one or two lines what happened.]", "", "Please:", "- give me the claim form and the list of papers;", "- tell me the name of the insurer and who the nominee is;", "- send the claim to the insurer, and give me a receipt with today’s date.", "",
        "If you think no cover applies, please give me the reason in writing.", "", "[Your name]"];
      if (n.pay) return out("claim", "You can ask for <em>" + T.money(n.pay) + "</em>", (n.pay > D.big ? T.money(D.big) + " under each plan. " : "") + "The insurer checks the papers and decides.", letter(L), steps);
      if (n.j === "wait" && what === "acc") return out("ask", "<em>Not clear</em>: ask the insurer", "The accident was within " + D.lien + " days of joining PMJJBY. Put in the claim and let the insurer decide.", letter(L), steps);
      return out("nopay", "This is <em>not likely to be covered</em>", !dis && n.j === "wait" ? "The death was within " + D.lien + " days of joining PMJJBY." : dis && !hs ? "PMJJBY pays on death only." : !acc && !hj ? "PMSBY pays for accidents only." : "The age is outside the plan.",
        letter(L), ["If the facts are different, or you are not sure of the cause, still ask the bank for the answer in writing."].concat(steps.slice(0, 1), steps.slice(3)));
    }

    // What am I covered for?
    var S = { on: "Covered", over: "Unlikely at this age", young: "Starts at 18", wait: "From " + Q.words(clear), none: "Not taken" };
    n.any = n.j === "on" ? D.big : 0; n.pay = n.any + (n.s === "on" ? D.big : 0);
    rows.push([LIFE, S[n.j]], [ACC, S[n.s]], ["Death in an accident", T.money(n.pay)], ["Death from any other cause", T.money(n.any)]);
    if (n.s === "on") rows.push(["Accident: one eye, hand or foot lost", T.money(D.small)]);
    var mo = +today.slice(5, 7), canJ = !hj && a >= D.jJoin[0] && a <= D.jJoin[1], canS = !hs && a >= D.sJoin[0] && a <= D.sJoin[1];
    n.join = canJ ? joinCost(mo) : 0;
    if (canJ) rows.push(["To join PMJJBY this month", T.money(n.join)]);
    if (canS) rows.push(["To join PMSBY", T.money(D.sby)]);
    if (canJ) notes.push("If you join PMJJBY now, a waiting period of " + D.lien + " days applies. The premium for the next full year is " + T.money(D.full) + ".");
    if (canJ && a === D.jJoin[1]) notes.push("At " + D.jJoin[1] + " you may still join, but the note continues the cover after that only for people who joined before " + D.jJoin[1] + ". Ask the bank first.");
    var st = [];
    if (n.pay) st.push("Tell your family: the plan, the bank and where the passbook is. Many claims are never made because no one knew.", "Ask the bank who your nominee is.",
      "Leave the premium in this account by the last week of May. Cover can end if the balance is short.");
    if (has === "ns") st.push("Look in your passbook for " + T.money(D.full) + " or " + T.money(D.sby) + ", mostly around the end of May or early June, or ask the bank.");
    if (canJ || canS) st.push("To join, ask your bank or post office. Join each plan through one account only.");
    if (n.j === "over" || n.s === "over") st.push("Ask the bank to stop the debit for the plan that has ended.");
    if (!st.length) st.push("Ask your bank what other cover you can take at this age.");
    if (n.j === "wait") return out("wait", "PMJJBY counts fully from about <em>" + Q.words(clear) + "</em>", "A waiting period of " + D.lien + " days runs from the day you joined." + (n.s === "on" ? " Your accident cover of " + T.money(D.big) + " is separate." : ""), "", st);
    if (n.pay) return out("on", "Your family could get <em>" + (n.any === n.pay ? T.money(n.pay) : n.any ? T.money(n.any) + " to " + T.money(n.pay) : T.money(n.pay) + " after an accident") + "</em>",
      n.any === n.pay ? "For death from any cause, up to " + Q.words(end) + "." : n.any ? T.money(n.pay) + " if death is by accident, " + T.money(n.any) + " for any other cause, up to " + Q.words(end) + "." : "Only for death by accident, up to " + Q.words(end) + ". Illness is not covered.", "", st);
    if (has === "ns") return out("find", "Look for <em>" + T.money(D.full) + " or " + T.money(D.sby) + "</em> in your passbook", "If the bank took it for this year, you likely have cover.", "", st);
    return out("off", "You have <em>no cover</em> from these plans", hint ? "At this age the plans on this page do not seem to apply." : canJ || canS ? "No premium was taken for this year. You can still join." : "No premium was taken, and the age to join has passed or not come yet.", "", st);
  }
  TB.calc[SLUG] = calc;
  function show(id, on) { var e = document.getElementById(id); if (e) e.hidden = !on; }
  TB.tool({ calc: calc, render: function (r, v) { show("js-claim", v.need === "claim"); show("js-age", v.need !== "stop"); } });
})();

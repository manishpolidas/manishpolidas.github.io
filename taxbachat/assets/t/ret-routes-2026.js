/* 2026-27 return routes (round 64): which of the original, belated, revised and updated return is open on a date for
   tax year 2026-27, the first year under the Income-tax Act, 2025. Dates: TB.ret.dates (ret-core.js); due date
   section 263(1), belated 263(4) (nine months from the end of the tax year), revised 263(5) as substituted by the
   Finance Act, 2026 (twelve months), updated 263(6) (48 months from the end of the next financial year, bands of
   R.TIERS, section 267(5)). Fees, section 428(a) and (b): the amounts of R.late (₹1,000 up to ₹5 lakh of total
   income, ₹5,000 above). Interest on unpaid tax, section 423: R.interest423. The fee wording comes from the page's
   data (data/basics.py through tools/return_routes_2026.py). */
(function () {
  var R = TB.ret, T = TB.T, money = T.money, DAY = 864e5;
  // ---- round-94 F16: a year up to 2025-26. Those returns stay under the 1961 Act (section 536(2)(c) of the 2025 Act,
  // Gazette p. 491): late 139(4), revised 139(5), updated 139(8A). Dates as the 2025-26 routes page and the revised return
  // checker: 2025-26 late to 31 December 2026, revised to 31 March 2027 (Finance Act, 2026, sections 5 and 16); before
  // 2025-26 both ended together; updated returns to 48 months after the next financial year. English on every page.
  var en = function (s) { return '<span lang="en-IN">' + s + "</span>"; };
  function older(v, d) {
    var yr = v.yr, y0 = +yr.slice(0, 4), Y = y0 + 1, now = R.pd(v.when) || R.today(), filed = v.filed === "yes", fix = v.fix === "yes";
    var name = yr === "2020-21" ? "2020-21 or earlier" : yr, D = R.dates("2025-26", v.kind === "biz" || v.kind === "aud" ? v.kind : "sal");
    var B = Date.UTC(Y, 11, 31), RV = y0 === 2025 ? D.revised : B, tier = 0, key, r = {}, last = 0;
    var U = [1, 2, 3, 4].map(function (k) { return Date.UTC(Y + 1 + k, 2, 31); });
    U.forEach(function (e, i) { if (!tier && now <= e) tier = i + 1; });
    var left = function (to) { var n = Math.round((to - now) / DAY); return n > 1 ? n + " days left" : n === 1 ? "1 day left" : "today is the last day"; };
    var link = R.link, step = "<b>Next step:</b> ";
    if (!filed && y0 === 2025 && now <= D.due) {
      key = "original"; last = D.due;
      r.verdict = "File your " + name + " return by <em>" + R.words(last) + "</em>";
      r.sub = step + link("which-itr-form", "find your return form") + ". There is no late fee up to that day.";
    } else if (!filed && now <= B && y0 === 2025) {
      key = "belated"; last = B;
      r.verdict = "File a late return by <em>" + R.words(last) + "</em>: " + left(last);
      r.sub = step + link("late-filing-fee-calculator", "work out the late fee and interest") + ", pay, then file. The fee is " + d.fee + ".";
      r.hint = "Miss it and you can only add tax with an updated return, at extra cost. A refund may then need special permission.";
    } else if (filed && !fix) {
      key = "none";
      r.verdict = "<em>Nothing to file</em>: your return stands";
      r.sub = "Found a mistake? Change your answer above to see the last date.";
    } else if (filed && now <= RV && y0 === 2025) {
      key = "revise"; last = RV;
      r.verdict = "File a revised return by <em>" + R.words(last) + "</em>: " + left(last);
      r.sub = step + link("revised-return-checker", "check what a revised return can fix") + ". " +
        (now <= B ? "It is free up to " + R.words(B) + ". After that the fee is " + d.feeB + "." : "The fee is now " + d.feeB + ".");
      r.hint = "The new return replaces the old one. It can raise or lower your tax.";
    } else if (now <= B) {
      key = filed ? "revise" : "belated"; last = B;
      r.verdict = "File a " + (filed ? "revised" : "late") + " return by <em>" + R.words(last) + "</em>: " + left(last);
      r.sub = step + link("revised-return-checker", "check your " + name + " dates") + ".";
    } else if (tier) {
      key = filed ? "update" : "closed"; last = U[3];
      r.verdict = "File an updated return by <em>" + R.words(last) + "</em>";
      r.sub = step + link("updated-return-calculator", "work out what it costs") + ". Up to " + R.words(U[tier - 1]) + " you pay " + Math.round(R.TIERS[tier - 1] * 100) +
        "% extra on the tax and interest." + (tier < 4 ? " Later costs more." : "");
      r.hint = "<b>It can only add tax.</b> It can’t raise a refund or lower your tax. For that, " + link("itr-filing-guide/#after-condonation", "ask for permission to file late") + ".";
    } else {
      key = "gone";
      r.verdict = "The last date has passed: <em>" + R.words(U[3]) + "</em>";
      r.sub = step + "ask a chartered accountant. For a refund or a loss, " + link("itr-filing-guide/#after-condonation", "see if you can still ask for permission") + ".";
    }
    var sec = { original: "139(1) (now 263(1))", belated: "139(4) (now 263(4))", revise: "139(5) (now 263(5))", update: "139(8A) (now 263(6))", closed: "139(8A) (now 263(6))" }[key];
    var rows = [["Year", name + (yr === "2020-21" ? "" : " (AY " + Y + "-" + String(Y + 1).slice(2) + ")")], ["Checked on", R.words(now)]];
    if (sec) rows.push(["Law for this year", "1961 Act, section " + sec]);
    r.rows = rows.map(function (x) { return [en(x[0]), en(x[1])]; });
    ["verdict", "sub", "hint"].forEach(function (k) { if (r[k]) r[k] = en(r[k]); });
    r.notes = [en("E-verify within 30 days, or the return counts as not filed. Got a notice for this year? Answer it first: " + link("notice-explainer", "see what it means") + ". Information, not advice.")];
    r.n = { route: key, last: last ? R.iso(last) : "", pct: key === "update" || key === "closed" ? Math.round(R.TIERS[tier - 1] * 100) : 0 };
    r.share = "My " + name + " return: " + T.strip(r.verdict);
    return r;
  }
  function show(v) {
    document.querySelectorAll(".rr-if").forEach(function (el) { var m = el.getAttribute("data-if").split("="); el.hidden = String(v[m[0]] || "") !== m[1]; });
    // The heading and the "Filed your ... return?" question name the year picked.
    var to = v.yr === "2020-21" ? "2020-21 or earlier" : v.yr || "2026-27", seg = document.querySelector('[data-seg="filed"]');
    [document.querySelector("#tf legend"), seg && seg.parentNode.querySelector("label")].forEach(function (el) {
      if (!el) return;
      if (el._y == null) el._y = el.textContent;
      var t = el._y.replace("2026-27", to);
      if (el.textContent !== t) { el.textContent = t; if (seg && el.tagName === "LABEL") seg.setAttribute("aria-label", t); }
    });
  }
  // ---- end round-94 F16
  var calc = function (v) {
    if (/^20\d\d-\d\d$/.test(v.yr || "") && v.yr !== "2026-27") return older(v, T.data() || {});   // round-94 F16
    var d = T.data() || {}, kind = v.kind === "biz" || v.kind === "aud" ? v.kind : "sal";
    var D = R.dates("2026-27", kind), now = R.pd(v.when) || R.today();
    var opens = Date.UTC(2027, 3, 1), U = [1, 2, 3, 4].map(function (k) { return Date.UTC(2028 + k, 2, 31); });
    var dueW = R.words(D.due), bW = R.words(D.belated), rW = R.words(D.revised), nW = R.words(D.nine), uW = R.words(U[3]);
    var early = now < opens, filed = v.filed === "yes" && !early, fix = v.fix === "yes";
    var hasInc = !!(v._given && v._given.inc), feeAmt = hasInc ? (v.inc > 5e5 ? 5000 : 1000) : -1;
    var feeA = hasInc ? money(feeAmt) : d.fee, feeB = hasInc ? money(feeAmt) : d.feeB;
    var left = function (to) { var n = Math.round((to - now) / DAY); return n > 1 ? n + " days left" : n === 1 ? "1 day left" : "today is the last day"; };
    var tier = 0;
    U.forEach(function (e, i) { if (!tier && now <= e) tier = i + 1; });
    var upd = "An updated return (section 263(6)) for 2026-27 is open until " + uW + ". It must add tax: it can’t lower your tax or raise a refund, and there is one per year. Filed by " + R.words(U[Math.max(tier, 1) - 1]) + ", it costs additional tax of " + Math.round(R.TIERS[Math.max(tier, 1) - 1] * 100) + "% of the tax and interest (section 267(5)). See the " + R.link("updated-return-calculator", "updated return calculator") + ".";
    var cond = "Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved. See " + R.link("itr-filing-guide/#after-condonation", "filing after condonation") + " in the return filing guide.";
    var r = {}, key, iA = null, iL = null;
    var unpaid = v.unpaid > 0 ? v.unpaid : 0;
    if (!filed && now > D.due && unpaid) {
      iA = R.interest423(D.due, Math.min(now, D.belated), unpaid, 0, null);
      iL = R.interest423(D.due, D.belated, unpaid, 0, null);
    }
    if (early) {
      key = "early";
      r.verdict = "Tax year 2026-27 ends on " + R.words(opens - DAY) + ": <em>your return is due by " + dueW + "</em>";
      r.sub = "A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms. File by " + dueW + " and there is no late fee and no interest for filing late.";
      r.hint = "Miss it and a belated return is open until " + bW + ", with a late fee of " + feeA + " (section 428(a)), plus 1% a month on unpaid tax (section 423).";
    } else if (!filed) {
      if (now <= D.due) {
        key = "original";
        r.verdict = "Your return is due by " + dueW + ": <em>" + left(D.due) + "</em>";
        r.sub = "File by " + dueW + " and there is no late fee and no interest for filing late.";
        r.hint = "Miss it and a belated return is open until " + bW + ", with a late fee of " + feeA + " (section 428(a)), plus 1% a month on unpaid tax (section 423).";
      } else if (now <= D.belated) {
        key = "belated";
        r.verdict = "A belated return is open until " + bW + ": <em>" + left(D.belated) + "</em>";
        r.sub = "The due date was " + dueW + ". A return filed now carries a late fee of " + feeA + " (section 428(a)), plus interest of 1% a month or part of a month on the tax unpaid at the due date (section 423). See the " + R.link("late-filing-fee-calculator", "late filing fee calculator") + ".";
        r.hint = iA ? "Interest on " + money(unpaid) + " unpaid: " + money(iA.interest) + " for " + iA.months + " month" + (iA.months > 1 ? "s" : "") + " to " + R.words(now) + ", and " + money(iL.interest) + " if you file on " + bW + "."
          : "Enter the tax unpaid at the due date to see the interest.";
      } else if (tier) {
        key = "closed";
        r.verdict = "The belated window closed on " + bW + ": <em>updated return or condonation</em>";
        r.sub = upd;
        r.hint = cond;
      } else key = "gone";
    } else if (fix) {
      if (now <= D.revised) {
        key = "revise";
        r.verdict = "Revise your return: <em>open until " + rW + "</em>";
        r.sub = now <= D.nine ? "No fee if you revise by " + nW + ", nine months from the end of the tax year. After that, the fee is " + feeB + " (section 428(b))."
          : "Revised after " + nW + ", nine months from the end of the tax year, it carries a fee of " + feeB + " (section 428(b)).";
        r.hint = "A revised return replaces the one you filed: income, deductions, TDS credits or details. See the " + R.link("revised-return-checker", "revised return checker") + ".";
      } else if (tier) {
        key = "update";
        r.verdict = "Revision closed on " + rW + ": <em>updated return</em>";
        r.sub = upd;
        r.hint = "An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.";
      } else key = "gone";
    } else {
      key = "none";
      r.verdict = "Nothing to file: <em>your return stands</em>";
      r.sub = now <= D.revised ? "If you find a mistake, a revised return is open until " + rW + ". See the " + R.link("revised-return-checker", "revised return checker") + "."
        : tier ? "Revision closed on " + rW + ". If you find income you left out, an updated return is open until " + uW + "."
        : "Every window for 2026-27 has closed.";
    }
    if (key === "gone") {
      r.verdict = "Every window for 2026-27 has closed: <em>speak to a chartered accountant</em>";
      r.sub = "The updated return window ran until " + uW + ". After that, the department can still reassess.";
    }
    var st = function (open, when) { return open ? "Open until " + when : "Closed since " + when; };
    var feeTxt = hasInc ? money(feeAmt) + " fee" : "Fee by income";
    r.table = { head: ["Route", "On this date", "Cost"], rows: [
      { cls: key === "original" || key === "early" ? "hi" : "", cells: ["Original return", st(now <= D.due, dueW), "No fee"] },
      { cls: key === "belated" ? "hi" : "", cells: ["Belated return (not filed)", st(now <= D.belated, bW), feeTxt + ", plus interest"] },
      { cls: key === "revise" ? "hi" : "", cells: ["Revised return (filed)", st(now <= D.revised, rW), now <= D.nine ? "No fee to " + nW : feeTxt] },
      { cls: key === "closed" || key === "update" ? "hi" : "", cells: ["Updated return", now > D.belated ? st(tier > 0, uW) + (filed && now <= D.revised ? " (after a filed return, possibly only from the day after " + rW + ": check the portal)" : "") : "From the day after " + bW,
        tier && now > D.belated ? Math.round(R.TIERS[tier - 1] * 100) + "% more tax" : Math.round(R.TIERS[0] * 100) + "% to " + Math.round(R.TIERS[3] * 100) + "% more tax"] }] };
    r.notes = ["Checked as on " + R.words(now) + ". E-verify any return within 30 days, or it counts as not filed. Information, not advice: for a year under assessment, ask a chartered accountant."];
    r.n = { route: key, daysLeft: key === "belated" ? Math.round((D.belated - now) / DAY) : key === "original" ? Math.round((D.due - now) / DAY) : -1,
      due: R.iso(D.due), fee: key === "belated" || (key === "revise" && now > D.nine) ? feeAmt : 0, interest: iA ? iA.interest : 0, months: iA ? iA.months : 0,
      interestLast: iL ? iL.interest : 0, pct: tier && (key === "closed" || key === "update") ? Math.round(R.TIERS[tier - 1] * 100) : 0 };
    r.share = "My 2026-27 return routes: " + T.strip(r.verdict);
    return r;
  };
  TB.tool({ calc: calc, render: function (r, v) { show(v); } });
})();

/* Trust registration deadline checker: the section 332(3) Table of the Income-tax Act, 2025 (cases 1 to 7): window
   to apply, form, time for the order, validity, and what follows a late application (332(4) to (6)). Case labels come
   from tools/trust_registration.py through TB.T.data(). No network calls; nothing saved. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var ISO = /^\d{4}-\d{2}-\d{2}$/, TY = /^\d{4}-\d{2}$/;
  function words(iso) {
    var p = iso.split("-"), M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    return +p[2] + " " + M[+p[1] - 1] + " " + p[0];
  }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function lastDay(y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); } // m is 1-12
  function plusMonths(iso, k) { // same date k months on, held to the month's last day
    var p = iso.split("-"), y = +p[0], m = +p[1] + k, d = +p[2];
    y += Math.floor((m - 1) / 12); m = (m - 1) % 12 + 1;
    return y + "-" + pad(m) + "-" + pad(Math.min(d, lastDay(y, m)));
  }
  function plusDays(iso, k) { var p = iso.split("-"); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2] + k)).toISOString().slice(0, 10); }
  function endOfMonthAfter(iso, k) { var p = iso.split("-"), y = +p[0], m = +p[1] + k; y += Math.floor((m - 1) / 12); m = (m - 1) % 12 + 1; return y + "-" + pad(m) + "-" + pad(lastDay(y, m)); }
  function tyOf(iso) { var y = +iso.slice(0, 4), m = +iso.slice(5, 7); return m >= 4 ? y : y - 1; }
  function tyName(y) { return y + "-" + pad((y + 1) % 100); }

  function calc(v) {
    var cs = String(v.cs || "");
    if (!D.cases[cs]) return { empty: true, emptySub: "Choose your case and the year or date it needs." };
    var c = +cs, today = TB.todayIST(), from = null, to = null, deadline = "", late = false;
    var ad = ISO.test(v.ad || "") ? v.ad : "";
    var n = { cs: c };
    if (c === 1 || c === 2 || c === 6) {
      if (!TY.test(v.ty || "")) return { empty: true, emptySub: "Choose the tax year registration is sought from." };
      var sy = +v.ty.slice(0, 4);
      from = sy + "-04-01"; deadline = (sy + 1) + "-03-31";
      if (!ad) ad = today < from ? from : today > deadline ? deadline : today;
      late = tyOf(ad) !== sy;
    } else if (c === 4 || c === 5) {
      if (!TY.test(v.ly || "")) return { empty: true, emptySub: "Choose the last tax year of the current registration." };
      var ly = +v.ly.slice(0, 4);
      deadline = ly + "-09-30"; n.expiry = (ly + 1) + "-03-31";
      if (!ad) ad = deadline;
      late = ad > deadline;
    } else {
      if (!ISO.test(v.ev || "")) return { empty: true, emptySub: "Enter the date " + (c === 3 ? "activities started." : "the objects were changed.") };
      from = v.ev; deadline = c === 3 ? plusMonths(v.ev, 6) : plusDays(v.ev, 30);
      if (!ad) ad = deadline;
      late = ad > deadline;
    }
    var ay = tyOf(ad);
    var yrs = c === 1 ? 3 : (c >= 3 && (v.small === "1" || v.small === true) ? 10 : 5);
    var y0 = (c === 4 || c === 5) ? ay + 1 : ay;
    // Case 1: one month from the end of the month of application; others: six months from the end of its quarter.
    var am = +ad.slice(5, 7);
    var order = c === 1 ? endOfMonthAfter(ad, 1) : endOfMonthAfter(ad, Math.ceil(am / 3) * 3 - am + 6);
    n.deadline = deadline; n.applied = ad; n.late = late; n.years = yrs; n.from = tyName(y0); n.to = tyName(y0 + yrs - 1); n.order = order;
    n.form = c === 1 ? "104" : "105";

    var accreted = late && (c === 3 || c === 4 || c === 5 || c === 7);
    var o = { n: n };
    if (late && (c === 1 || c === 2 || c === 6)) {
      o.verdict = "Registration would count from <em>" + tyName(ay) + "</em>";
      o.sub = "An application on " + words(ad) + " is in tax year " + tyName(ay) + ", not " + v.ty + ". Apply by " + words(deadline) + " for " + v.ty + ".";
    } else if (late) {
      o.verdict = "<em>Late</em>: the last date was " + words(deadline);
      o.sub = "Ask for the delay to be condoned for reasonable cause (section 332(4)). If it is not condoned, tax on accreted income under section 352 follows (332(6)).";
    } else {
      o.verdict = "Apply by <em>" + words(deadline) + "</em>";
      o.sub = (from && c !== 3 && c !== 7 ? "Window: " + words(from) + " to " + words(deadline) + ". " : "") + (c === 4 || c === 5 ? "Registration ends " + words(n.expiry) + "; this is at least six months before. " : "") + "Form No. " + n.form + ".";
    }
    o.rows = [["Case", String(c)], ["Last date to apply", words(deadline)], ["Applying on", words(ad) + (late ? " (late)" : "")],
      ["Form", "Form No. " + n.form], [c === 1 ? "Provisional registration by" : "Order due by", words(order)],
      ["Valid for", yrs + " tax years"], ["From", n.from], ["To", n.to]];
    var notes = ["Case " + c + ": " + esc(D.cases[cs]) + ". Form No. " + n.form + " goes to " + (c === 1 ? "the Commissioner of Income Tax (CPC)" : "the Principal Commissioner or Commissioner who has jurisdiction") + " (rule 181(1))."];
    if (accreted) notes.push("Not condoned, a late application makes the organisation liable to tax on accreted income at the maximum marginal rate (sections 332(6) and 352(1)). This page does not work it out.");
    if (c === 4 || c === 5) notes.push("“Expiry” is taken as 31 March of the last tax year on your order. If your order gives another date, count six months back from it.");
    if (c === 3) notes.push("Six months is counted to the same date six months on. Apply earlier if you can.");
    if (c >= 2) notes.push("If the application is rejected" + (c === 2 || c === 6 ? "" : " (which also cancels the registration)") + " for missing documents, not being heard, or a deed clause since fixed, you may re-apply once within a month from the end of the month of the order (rule 181(12)).");
    o.html = '<ul class="trg-l">' + notes.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
    if (deadline >= today && !late) {
      var ev = { iso: plusDays(deadline, -14), slug: "trust-registration-deadline-checker", name: "apply for trust registration (Form No. " + n.form + ") by " + words(deadline), line: "Section 332(3) of the Income-tax Act, 2025, case " + c + "." };
      if (ev.iso < today) ev.iso = today;
      o.html += '<p><button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(ev)) + '" data-file="trust-registration.ics">Add a reminder for ' + words(ev.iso) + "</button></p>";
    }
    o.next = '<div class="nx"><p><b>Next steps</b></p><ul class="trg-l"><li>File Form No. ' + n.form + " on the e-filing portal (type incometax.gov.in), signed or verified by the person who verifies the return (rule 181(3)).</li>" +
      "<li>Keep the trust deed or memorandum, registration certificates and activity reports ready; the Commissioner can ask for them (section 332(7)).</li>" +
      "<li>Diary the end of the new registration (" + n.to + ") to renew on time.</li></ul></div>";
    o.share = "Trust registration: apply by " + words(deadline);
    return o;
  }
  TB.calc["trust-registration-deadline-checker"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "trust-registration-deadline-checker") TB.tool({ calc: calc });
})();

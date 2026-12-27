/* Wrong tax payment fixer: a challan paid under the wrong year, minor head, major head or PAN, or paid twice. Says what
   the e-filing portal's Challan Correction lets the taxpayer fix (year, major head, minor head; once per challan;
   unconsumed challans from AY 2020-21 with minor heads 100, 300, 400), what needs the Jurisdictional Assessing Officer,
   and the fallback (claim in the return; refund, sections 431 and 433). No correction window is typed: the page says
   to check the current one. See tools/wrong_tax_payment.py for what was read. Inputs are not saved (data-nosave);
   typed text is escaped. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var ul = function (a) { return '<ul class="wp-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
  var MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var nice = function (iso) { var p = iso.split("-"); return +p[2] + " " + MN[+p[1] - 1] + " " + p[0]; };
  var days = function (a, b) { return Math.round((Date.UTC(+b.slice(0, 4), +b.slice(5, 7) - 1, +b.slice(8, 10)) - Date.UTC(+a.slice(0, 4), +a.slice(5, 7) - 1, +a.slice(8, 10))) / 864e5); };
  var clean = function (s, n) { return String(s == null ? "" : s).replace(/[^\w\- ]/g, "").trim().slice(0, n); };

  function calc(v) {
    var dt = /^\d{4}-\d{2}-\d{2}$/.test(String(v.dt || "")) ? v.dt : "";
    if (!dt) return { empty: true, emptySub: "Enter the date paid, then pick what the challan shows and what you meant." };
    var today = v._today || TB.todayIST();
    if (dt > today) return { verdict: "Check the date paid", sub: "The date paid is after today." };
    var py = v.p_yr || D.ty, my = v.m_yr || D.ty, ph = v.p_mh || "300", mh = v.m_mh || "300";
    var yr = py !== my, head = ph !== mh, maj = on(v.maj), pan = on(v.pan), twice = on(v.twice);
    var used = on(v.used), cons = on(v.cons), ago = days(dt, today);
    var fixable = [];                     // what the portal's form covers
    if (yr) fixable.push("the year");
    if (maj) fixable.push("the tax type (major head)");
    if (head) fixable.push("the type of payment (minor head)");
    var n = { yr: yr, head: head, maj: maj, pan: pan, twice: twice, days: ago };
    if (!fixable.length && !pan && !twice)
      return { n: n, verdict: "Nothing to correct on these answers", sub: "The year and type you meant match the challan. Tick what is wrong, or claim the challan in your return as it is." };

    // Can the taxpayer use the portal's Challan Correction?
    var why = [];
    if (used) why.push("one correction has already been made on this challan, and the portal allows one");
    if (cons) why.push("it is already claimed in a filed return, and the portal takes only unconsumed challans");
    if (py === "old") why.push("the portal takes challans from assessment year 2020-21 onward; check that yours is one");
    if (["100", "300", "400"].indexOf(ph) < 0) why.push("the portal takes challans with minor head 100, 300 or 400 only");
    var portal = fixable.length && !why.length;
    n.portal = !!portal;

    var steps = [], acts = [], who;
    if (fixable.length) {
      if (portal) {
        who = "You, on the e-filing portal";
        acts.push("Correct " + fixable.join(", ") + " yourself with Challan Correction on the e-filing portal: one request covers all of them, and you get one. Paid " + nice(dt) + ", " + ago + " day" + (ago === 1 ? "" : "s") + " ago: check the current correction window in the portal’s Challan Correction FAQs, as it differs for the year and for the heads.");
        steps.push("Log in to the e-filing portal (type incometax.gov.in) and open the e-Pay Tax area to find Challan Correction; the menu names may differ.");
        steps.push("Check every field before you submit: there is no second request on the portal.");
        steps.push("If the window has passed, write to your Jurisdictional Assessing Officer with the note below.");
      } else {
        who = "Your Jurisdictional Assessing Officer";
        acts.push("The portal’s Challan Correction is likely closed to you: " + why.join("; ") + ". Ask your Jurisdictional Assessing Officer to correct " + fixable.join(", ") + ", with the note below.");
        steps.push("Find your Assessing Officer’s details on the e-filing portal, under your profile (jurisdiction); the menu names may differ.");
        steps.push("Send the note below with a copy of the challan receipt, and keep the acknowledgement.");
      }
    }
    if (pan) {
      who = who ? who + "; for the PAN, your Assessing Officer" : "Your Jurisdictional Assessing Officer";
      acts.push("A wrong PAN is not in the portal’s list of what you can correct (year, major head, minor head). It usually needs your Assessing Officer; for a payment made at a bank counter, ask the bank first whether it can help. Until it moves, the credit shows under the other PAN: do not claim it in your return before it shows in your own Form 26AS.");
      steps.push("If the PAN belongs to a family member, ask them not to claim the payment in their return.");
    }
    if (twice) {
      who = who || "Nobody: claim it in your return";
      acts.push("Paid twice: nothing to correct. Claim both challans in your return; tax paid above what you owe for the year is refunded (section 431), claimed by filing the return (section 433). If you also owe another tax, the portal correction can move one challan to that year or head instead, within its window.");
      steps.push("List both challans (BSR code, date, serial number, amount) in your return’s taxes-paid schedule.");
    }
    steps.push("Keep the challan receipt and any correction acknowledgement with your return papers.");

    var fb = [];
    if (fixable.length && !portal) {
      fb.push("If the correction is refused, claim the challan in the return of the year it shows. Tax paid above what you owe for that year comes back as a refund (section 431), and the year you meant may still need paying: ask before you pay again.");
      if (head && !yr) fb.push("A wrong type of payment within the right year still counts as tax paid for that year; it may matter for interest on advance tax.");
    } else if (fixable.length) {
      fb.push("If the window has passed, ask your Assessing Officer, or claim the challan in the return of the year it shows (see below).");
    }
    if (pan) fb.push("If the PAN cannot be corrected, the other PAN holder may have to claim it; ask your Assessing Officer before anyone files.");

    // Request note (to adapt). Typed fields are cleaned and escaped.
    var amt = v._given && v._given.amt ? T.money(v.amt) : "[amount]";
    var bsr = clean(v.bsr, 12) || "[BSR code]", csn = clean(v.csn, 12) || "[challan serial number]";
    var wrong = [], right = [];
    if (yr) { wrong.push("year " + (D.years[py] || py)); right.push("year " + (D.years[my] || my)); }
    if (maj) { wrong.push("tax type (major head) [as on the challan]"); right.push("tax type (major head) [the right one]"); }
    if (head) { wrong.push("minor head " + (D.heads[ph] || ph)); right.push("minor head " + (D.heads[mh] || mh)); }
    if (pan) { wrong.push("PAN [PAN on the challan]"); right.push("PAN [your PAN]"); }
    var note = "To: The Jurisdictional Assessing Officer\nSubject: Correction of a tax challan\n\n" +
      "I paid tax of " + amt + " by challan: BSR code " + bsr + ", date of deposit " + nice(dt) + ", challan serial number " + csn + ".\n";
    if (wrong.length) note += "The challan shows " + wrong.join(", ") + ". It should be " + right.join(", ") + ".\n";
    if (twice) note += "This payment duplicates another challan: [BSR code, date and serial number of the other]. I will claim both in my return.\n";
    note += (used ? "A correction has already been made once on the e-filing portal. " : "") + (cons ? "The challan was claimed in my return for [year]. " : "") +
      "Please correct the challan as above. A copy of the challan receipt is attached.\n\n[Your name]\nPAN: [your PAN]\n[Date]";

    var o = { n: n };
    o.verdict = portal ? "You can likely correct it yourself on the portal" : fixable.length || pan ? "Ask your <em>Assessing Officer</em>" : "Paid twice: <em>claim both in your return</em>";
    o.sub = portal ? "Once per challan, within the correction window: check the current window before you start." : pan && !fixable.length ? "A PAN is not on the portal’s correction list." : twice && !fixable.length ? "The extra tax comes back as a refund after your return is processed." : "The portal’s own correction is likely not open for this challan.";
    o.rows = [["Paid on", nice(dt) + " (" + ago + " day" + (ago === 1 ? "" : "s") + " ago)"], ["Who can correct it", esc(who)]];
    if (fixable.length) o.rows.push(["To correct", esc(fixable.join(", "))]);
    o.html = "<p><b>What can be done</b></p>" + ul(acts) + (fb.length ? "<p><b>If it cannot be corrected</b></p>" + ul(fb) : "") +
      "<p><b>Request note to adapt</b> (fill the brackets)</p><textarea id=\"wp-nt\" class=\"wp-m\" readonly>" + esc(note) + "</textarea>" +
      '<p class="wp-k"><button type="button" class="btn ghost small" data-copy-from="wp-nt">Copy</button></p>';
    o.next = '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>";
    o.notes = ["From the e-filing portal’s Challan Correction FAQs as read on 27 December 2026; the portal may change. No time limit is typed here: check the current correction window.",
      "Information, not advice. Only the portal and your Assessing Officer can say what will be accepted."];
    o.share = portal ? "Wrong challan: I can likely correct it on the portal." : "Wrong challan: what to ask the Assessing Officer.";
    return o;
  }

  TB.calc["wrong-tax-payment-fixer"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "wrong-tax-payment-fixer") TB.tool({ calc: calc });
})();

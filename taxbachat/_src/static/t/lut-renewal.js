/* Does an exporter need a fresh LUT? (tools/lut_renewal.py quotes the rule and circulars.)
   A LUT covers one financial year, so the year of the next export bill is checked against the years already filed. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "gst-lut-renewal-checker";
  var fyOf = function (s) { var y = +s.slice(0, 4); return s.slice(5) >= "04-01" ? y : y - 1; };
  var lab = function (y) { return y + "-" + ("0" + (y + 1) % 100).slice(-2); };

  function calc(v) {
    var n = { state: "", year: 0, igst: 0, interest30: 0, payBy: "", events: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var nxt = v.nxt || "", inv = v.inv || "", cov = v.cov || "cy", Y = K.y, today = Q.today(), val = v.val || 0, rate = v.rate || 0;
    if (!nxt) return no("Enter the date of your next export bill.");
    if (!Q.valid(nxt) || (inv && !Q.valid(inv))) return no("Enter the date again: it does not exist.");
    if (rate > 100) return no("Enter an IGST rate up to 100%.");
    var f = fyOf(nxt), rows = [], notes = [], steps = [], ev = [], verdict, sub;
    if (f < Y || f > Y + 1) return no("Enter a bill date from 1 Apr " + Y + " to 31 Mar " + (Y + 2) + ".");
    var has = cov === "both" || (cov === "cy" && f === Y) || (cov === "ny" && f === Y + 1), late = Q.before(nxt, today);
    n.year = f;

    if (v.reg === "no") {
      n.state = "noreg";
      verdict = "You <em>do not need a LUT</em> now";
      sub = "A LUT is only for people registered for GST. First check whether you must register.";
      steps.push("Check whether your sales mean you must register.", "If you register, file a LUT before your first export bill after that.");
    } else if (v.pros) {
      n.state = "bond";
      verdict = "You may need <em>a bond</em>, not a LUT";
      sub = "People prosecuted for evading more than ₹2.5 crore cannot use a LUT.";
      steps.push("Ask your GST officer about a bond and the bank guarantee, or pay IGST and claim the refund.");
    } else if (has) {
      n.state = "ok";
      verdict = "You are <em>covered</em> for " + lab(f);
      sub = "Your LUT for " + lab(f) + " covers a bill dated " + Q.words(nxt) + ".";
      if (f === Y && cov === "cy") {
        n.state = "okrenew";
        sub += " You need a new one before your first export bill from 1 Apr " + (Y + 1) + ".";
        rows.push(["Next LUT to file", lab(Y + 1)]);
      }
      steps.push("Keep the LUT and its ARN. Mark the bill as sent under a LUT without paying IGST.");
    } else {
      n.state = late ? "late" : "need";
      verdict = late ? "File the LUT for " + lab(f) + " <em>now</em>" : "Yes, file a <em>new LUT</em> for " + lab(f);
      sub = late ? "Your bill of " + Q.words(nxt) + " went out without a LUT for that year. The officer may still accept a late one."
        : "File it before your bill of " + Q.words(nxt) + ". " + (cov === "none" ? "You have none for that year." : "The one you have is for another year.");
      rows.push(["LUT needed for", lab(f)], ["File it", late ? "As soon as you can" : "Before " + Q.words(nxt)]);
      if (late) {
        steps.push("File Form GST RFD-11 for " + lab(f) + " today, and keep the ARN.", "Write to your GST officer. List the bills already sent, attach proof of export or payment, and ask to accept the LUT for them.",
          "Don’t send more export bills without IGST until you have the ARN.");
        notes.push("Accepting a late LUT is the officer’s choice. It rests on a CBIC circular of 2019 (125/44/2019-GST).");
        if (f < fyOf(today)) notes.push("That year has ended. We could not confirm that the portal still takes a form for it. If not, write to the officer.");
      } else {
        steps.push("Sign in to the GST portal and file Form GST RFD-11 for " + lab(f) + ".", "Save the ARN. The LUT counts as accepted once you have it.",
          "Not filed in time? Pay IGST on the bill and claim the refund, or wait to bill.");
      }
      if (val > 0) {
        n.igst = Math.round(val * rate / 100);
        n.interest30 = Math.round(val * rate / 100 * K.interest / 100 * 30 / 365);
        rows.push(["Tax you may have to pay first", T.money(n.igst)], ["Interest for each 30 days it is paid late", T.money(n.interest30)]);
        notes.push("You can usually claim the tax back as a refund. The interest does not come back.");
      }
    }
    if (v.reg !== "no" && !v.pros && cov === "cy" && !late) {
      var end = (Y + 1) + "-03-31";
      if (!Q.before(end, today)) ev.push({ iso: end, slug: SLUG, name: "File the GST LUT for " + lab(Y + 1), line: "Form GST RFD-11 on the GST portal, before the first export bill of the new year." });
    }

    if (inv && v.reg !== "no") {
      var g = v.kind === "g";
      n.payBy = Q.iso(Q.day(Q.addMonths(inv, g ? K.goodsM : K.servM)) + K.grace);
      var gone = Q.before(n.payBy, today);
      rows.push([g ? "Goods not shipped: pay IGST by" : "Not paid: pay IGST by", Q.words(n.payBy) + (g ? "" : ", or later")]);
      notes.push(g ? "Three months from the bill of " + Q.words(inv) + ", then 15 days. The officer can allow more time. If the goods did leave India, only late, ask for more time: the tax should not be asked for first."
        : "One year from the bill of " + Q.words(inv) + ", then 15 days. If foreign exchange law gives you longer to bring the money in, that longer time counts. Ask your bank.");
      if (gone) notes.push("That day has passed. " + (g ? "Ask the officer" : "Ask your bank first, then the officer") + " whether you have more time. If not, pay the tax with interest.");
      else ev.push({ iso: n.payBy, slug: SLUG, name: "Export bill of " + Q.words(inv) + ": last day before IGST is due", line: g ? "If the goods have not left India, pay the IGST or ask for more time." : "If the client has not paid, pay the IGST or confirm you have more time." });
    }
    n.events = ev.length;
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: ev.map(function (e) {
        return '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="gst-lut-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button></p>";
      }).join(""),
      next: '<p><b>What to do</b></p><ul class="lr-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

/* GST on a flat (tools/flat_gst.py quotes the rate table and the notification). K = its RULE.
     none  = every payment after the completion certificate (or first occupation), or a finished flat from an owner
     rate  = K.low if price + extras <= K.cap AND carpet area is within the city's limit, else K.std, on the whole price
     old   = a project from before K.start that kept the old rates: K.oldLow or K.oldStd, which one is not decided here */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, G = TB.gstb, SLUG = "flat-gst-checker";

  // true, false, or null when it can't be told. gross in rupees, sqm = 0 when not given
  function small(gross, sqm, city) {
    if (gross > K.cap) return false;
    if (!sqm) return null;
    if (sqm <= K.metro + 1e-9) return true;
    if (sqm > K.other + 1e-9) return false;
    return city === "metro" ? false : city === "un" ? null : true;
  }

  function calc(v) {
    var n = { state: "", rate: null, gst: null, lo: null, hi: null, gross: 0, sqm: null, small: null, over: 0, inst: null, draft: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; }, m = G.m2, r2 = G.r2, w = Q.words;
    var price = v.price || 0, extra = v.extra || 0, cc = v.cc || "", pay = v.pay || "", ask = v.ask || 0, inst = v.inst || 0;
    if (!(price > 0)) return no("Enter the price of the flat.");
    if (cc && (!Q.valid(cc) || Q.before(cc, "1950-01-01"))) return no("Check the completion certificate date.");
    if (pay && (!Q.valid(pay) || Q.before(pay, "1950-01-01"))) return no("Check the date of your first payment.");
    var gross = r2(price + extra), sqm = v.area ? v.area * (v.unit === "m" ? 1 : K.sqft) : 0, sm = small(gross, sqm, v.city || "other");
    if (inst > gross) return no("Check the payment you are making now: it is more than the whole price.");
    var own = v.who === "own", state = own ? (cc ? "resale" : "booking") : cc && (!pay || Q.before(cc, pay)) ? "ready" : cc && pay === cc ? "same" : v.start === "old" ? "old" : "due";
    var nil = state === "resale" || state === "ready", rates = nil ? [0, 0] : state === "booking" ? null : v.start === "old" ? [K.oldLow, K.oldStd] : sm === null ? [K.low, K.std] : sm ? [K.low, K.low] : [K.std, K.std];
    var tax = function (x, r) { return r2(x * r / 100); }, one = rates && rates[0] === rates[1], lo = rates ? tax(gross, rates[0]) : null, hi = rates ? tax(gross, rates[1]) : null;
    var over = hi !== null && ask ? Math.max(0, r2(ask - hi)) : 0; if (over <= K.tol) over = 0;
    n = { state: state, rate: one ? rates[0] : null, gst: one ? lo : null, lo: lo, hi: hi, gross: gross, sqm: sqm ? r2(sqm) : null, small: sm, over: over, inst: inst && one ? tax(inst, rates[0]) : null, draft: "" };

    var cap = T.money(K.cap), verdict, sub, notes = [], steps = [], span = rates && !one ? m(lo) + " or " + m(hi) : "";
    if (state === "ready") {
      verdict = "<em>No GST</em> on this flat";
      sub = pay ? "Your first payment comes after the flat was complete." : "This holds only if you pay nothing, not even booking money, on or before " + w(cc) + ".";
      steps.push("Get a copy of the completion certificate and check its date.");
      if (!pay) steps.push("Do not pay any booking money before that date.");
    } else if (state === "resale") {
      verdict = "<em>No GST</em> on a finished flat from its owner";
      sub = "The sale of a finished building is outside GST. You still pay stamp duty.";
      steps.push("Check that the seller really owns it and is not the builder’s own company.");
    } else if (state === "booking") {
      verdict = "<em>Ask first:</em> this looks like a booking being passed on";
      sub = "The flat is not ready, so the builder’s later bills usually still have GST. We can’t say what applies to the money you pay the owner.";
      steps.push("If the flat is in fact finished, enter the completion date above.");
      steps.push("If not, ask the builder which GST is still to be paid, and speak to a GST professional.");
    } else if (one) {
      verdict = "GST should be <em>" + m(lo) + "</em>, which is " + rates[0] + "%";
      sub = "On " + m(gross) + ", so you pay " + m(r2(gross + lo)) + " in all before stamp duty.";
    } else {
      verdict = "GST could be <em>" + span + "</em>";
      sub = state === "old" ? "The old rates work out to " + K.oldLow + "% for some low-cost homes and " + K.oldStd + "% for others. Ask the builder which one, and why."
        : !sqm ? "It depends on the carpet area. Enter it above to see which." : "The lower amount applies only outside the limits of the big city. Ask the builder which side the project is on.";
    }
    if (state === "same") notes.push("Your first payment and the certificate have the same date. The law needs every payment to come after the certificate. Ask the builder to show which came first. If all of it came after, there is no GST.");
    if (state === "due" || state === "same") {
      if (sm === true) notes.push("It gets the " + K.low + "% rate because it costs " + cap + " or less and is " + n.sqm + " square metres.");
      else if (sm === false) notes.push(gross > K.cap ? "The total is more than " + cap + ", so the " + K.low + "% rate does not apply." : "At " + n.sqm + " square metres it is over the size limit for the " + K.low + "% rate here.");
      if (gross > K.cap && price <= K.cap) notes.push("The extra charges take it over " + cap + ". Ask if stamp duty or maintenance is mixed into them, because those two are not counted.");
      if (cc && pay && Q.before(pay, cc)) notes.push("You paid before the flat was complete, so GST can apply to the whole price, even to what you pay later.");
      if (v.start === "un") notes.push("If the project began before " + K.start + ", the builder may have kept the old rates of " + K.oldLow + "% or " + K.oldStd + "%. Ask.");
      if (extra) notes.push("We used the same rate for the other charges. A builder may bill some of them apart at another rate. Ask for the rule.");
    }
    if (over) notes.push(nil ? "The builder is asking for " + m(ask) + ", but no GST should be due on what you entered." : "The builder is asking for " + m(ask) + ". That is " + m(over) + " more than " + (one ? "this rate gives." : "even the higher rate gives."));
    else if (ask && rates && ask < lo - K.tol) notes.push("The builder is asking for " + m(ask) + ", less than this. Ask if more will be billed later.");
    if (rates && !nil) {
      steps.push("Ask for a bill with the GST number, rate and GST for every payment.");
      if (over) steps.unshift("Send the message below before you pay the GST.");
      steps.push("Pay GST with each instalment, not all at the start, unless your agreement says so.");
    } else if (over) steps.unshift("Send the message below before you pay any GST.");

    var rows = [["Flat and other charges", m(gross)]];
    if (sqm) rows.push(["Carpet area", n.sqm + " sq m (" + Math.round(sqm / K.sqft) + " sq ft)"]);
    if (rates) rows.push(["GST rate", nil ? "None" : one ? rates[0] + "%" : rates[0] + "% or " + rates[1] + "%"], ["GST", nil ? "None" : one ? m(lo) : span]);
    if (one && !nil) rows.push(["Total with GST", m(r2(gross + lo))]);
    if (inst && rates && !nil) rows.push(["GST on this payment of " + m(inst), one ? m(n.inst) : m(tax(inst, rates[0])) + " or " + m(tax(inst, rates[1]))]);
    if (ask) rows.push(["GST the builder is asking for", m(ask)]);
    if (over) rows.push(["Asked for too much", m(over)]);

    var d = ["To: [name of the builder]", "Flat: [flat number and project]", "", "Subject: GST on my flat", "",
      "The price with your other charges is " + m(gross) + " before GST" + (ask ? ", and you have asked for GST of " + m(ask) + "." : ".")];
    if (state === "ready") d.push("I understand the flat was or will be complete on " + w(cc) + " and that all payments come after that. In that case I understand no GST is due.");
    if (over && !nil && one) d.push("By my working the GST at " + rates[0] + "% should be " + m(lo) + ".");
    d.push("", "Please tell me in writing:");
    if (state !== "resale") {
      d.push("- the GST rate you use, and the entry in the GST rate notification it comes from;");
      d.push("- the date of the completion certificate, with a copy, or the date you expect it;");
      if (!nil) d.push("- the carpet area in the agreement, and if you treat this as an affordable flat (up to " + cap + " and within the size limit);", "- if the project began before " + K.start + " and if you chose the old GST rates;");
      if (extra) d.push("- the GST rate on parking and each other charge, shown line by line;");
      d.push("- your GST number.");
      d.push("", "[Your name]");
      n.draft = d.join("\n");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: n.draft ? '<h3>Questions for the builder</h3><p>Fill the blanks and keep only what is true.</p><textarea id="fg-draft" class="fg-m" readonly aria-label="A message to the builder">' + TB.esc(n.draft) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="fg-draft">Copy</button></p>' : "",
      next: '<p><b>What to do</b></p><ul class="fg-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

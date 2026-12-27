/* Restaurant bill check (tools/restaurant_bill.py quotes the rate table and the service charge guidelines).
     GST due = (food - discount) x rate; rate: low outside hotels, high in a hotel whose dearest room was above K.room, either if not known
     no GST at all from an unregistered place or a composition dealer; service charge due only if the visitor agreed, and no GST on it */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "restaurant-bill-gst-checker";
  function r2(x) { return Math.round((x + 1e-7) * 100) / 100; }
  function m(x) { x = r2(x); return x % 1 ? "₹" + x.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : T.money(x); }

  function calc(v) {
    var n = { state: "", due: null, dueHigh: null, over: null, right: null, back: null, svc: null, other: null, draft: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var food = v.food || 0, disc = v.disc || 0, svc = v.svc || 0, gst = v.gst || 0, liq = v.liq || 0, asked = v.asked || 0;
    if (!(food > 0)) return no("Enter the food total from your bill.");
    if (disc > food) return no("Check the discount: it is more than the food total.");
    var hotel = v.place === "hotel", room = hotel ? v.room || 0 : 0, agreed = v.agree === "yes", bar = v.reg === "none" || v.reg === "comp";
    var base = food - disc, lo = r2(base * K.low / 100), hi = r2(base * K.high / 100);
    var near = function (a, b) { return Math.abs(a - b) <= K.tol + 0.005; };
    // the rates this place may use: a hotel can be on either one if it chose the higher rate or the room price is not known
    var top = hotel && room > K.room, open = hotel && !top && !bar, may = bar ? [0] : top ? [K.high] : open ? [K.low, K.high] : [K.low];
    var at = function (x, p) { return r2(x * p / 100); }, state = "", taxed = false, rate = may[0];
    may.forEach(function (p) { if (!state && near(gst, at(base, p))) { state = "ok"; rate = p; } });
    if (svc && !bar) may.forEach(function (p) { if (!state && near(gst, at(base + svc, p))) { state = "high"; rate = p; taxed = true; } });
    if (!state) {
      if (!gst) state = "blank";
      else if (bar) state = "bar";
      else if (gst < at(base, may[0])) state = "low";
      else { state = "high"; if (gst > at(base, may[may.length - 1])) rate = may[may.length - 1]; }
    }
    var due = at(base, rate), maybe = open && rate === K.high;
    var over = Math.max(0, r2(gst - due)); if (over <= K.tol) over = 0;
    var tax = state === "low" ? gst : over || state === "blank" ? due : gst;
    var keep = agreed ? svc : 0, right = r2(base + tax + liq + keep), sum = r2(base + svc + gst + liq), other = asked ? r2(asked - sum) : null;
    if (other !== null && Math.abs(other) <= K.tol) other = 0;
    var back = r2(over + (svc - keep));
    n = { state: state, maybe: maybe, rate: rate, taxed: taxed, due: due, dueHigh: open ? hi : null, over: over, right: right, back: back, svc: svc - keep, other: other, draft: "" };

    var verdict, sub, notes = [], steps = [];
    if (back) {
      verdict = "The right total is <em>" + m(right) + "</em>";
      sub = "You can ask for " + m(back) + " off" + (over && svc - keep ? ": the service charge, and " + m(over) + " of extra GST." : over ? ": the GST is too high." : ". The service charge is your choice.");
    } else if (state === "blank") {
      verdict = "The right total is <em>" + m(right) + "</em>";
      sub = "That is with " + rate + "% GST of " + m(due) + ". You did not type any GST from the bill.";
    } else if (maybe) {
      verdict = "Your bill <em>may be right</em>: " + m(right);
      sub = K.high + "% GST is allowed only in some hotels. Ask which rate this one is under.";
    } else {
      verdict = "Your bill <em>looks right</em>: " + m(right);
      sub = bar ? "No GST was added, and none should be." : state === "low" ? "The GST is less than we would expect, so there is nothing to ask back." : "The GST fits the " + rate + "% rate.";
    }
    var rows = [["Food" + (disc ? " after discount" : ""), m(base)], ["GST it should have", bar ? "₹0" : m(due) + " (" + rate + "%)"], ["GST on your bill", m(gst)]];
    if (over) rows.push(["Extra GST", m(over)]);
    if (svc) rows.push(["Service charge" + (agreed ? " you agreed to" : ", your choice"), m(svc)]);
    if (liq) rows.push(["Alcohol, as typed", m(liq)]);
    rows.push(["Right total", m(right)]);
    if (asked) rows.push(["You were asked to pay", m(asked)]);

    if (state === "blank" && back) notes.push("You did not type any GST, so we added " + rate + "%, which is " + m(due) + ".");
    if (taxed) notes.push("The GST on your bill was worked out on the service charge too. The guidelines say GST must not be charged on it.");
    if (maybe) notes.push("This hotel charged " + K.high + "%. That is allowed if any room was charged above " + T.money(K.room) + " a day in the last financial year, or if the hotel formally chose " + K.high + "%. Ask which one applies. If neither does, the GST should be " + m(lo) + ".");
    else if (open) notes.push("A hotel can also be on the " + K.high + "% rate, if it chose it or had a room above " + T.money(K.room) + " a day last financial year. Then the GST would be " + m(hi) + ".");
    if (top) notes.push("We used " + K.high + "% because the room price you typed is above " + T.money(K.room) + ". The rule looks at what the hotel charged in the last financial year.");
    if (state === "high" && !hotel && near(gst, hi)) notes.push("This place charged " + K.high + "%. A restaurant that is not in a hotel cannot choose that rate.");
    if (state === "bar") notes.push(v.reg === "comp" ? "A composition dealer pays GST from its own pocket. It cannot add GST to your bill." : "Only a business registered for GST can collect it. Look again for a 15-character GSTIN on the bill before you complain.");
    if (state === "low") notes.push("The rate on this bill is lower than the usual one. Some items may be taxed in another way. You do not have to add anything.");
    if (agreed && svc) notes.push("You agreed to the service charge, so it is in the total. You could have said no.");
    if (other) notes.push(other > 0 ? "The total you were asked to pay has " + m(other) + " more than the lines you typed. Ask what it is for. A service charge under another name is not allowed either." : "The total you were asked to pay is " + m(-other) + " less than the lines you typed. Check for a discount or a line typed twice.");

    if (back) {
      if (svc - keep) steps.push("Ask the manager to take off the service charge. Paying it is your choice.");
      if (over) steps.push("Ask for the GST to be corrected and for a new bill.");
      steps.push("Keep a photo of the bill and proof of payment.");
      steps.push("If they refuse, call the National Consumer Helpline on " + K.help + ".");
    } else steps.push(maybe ? "Ask the hotel why it is on the " + K.high + "% rate." : "Keep the bill if you need it for an office claim.");

    var html = "";
    if (back) {
      var d = ["To: The Manager, [name of restaurant]", "Bill number: [number]   Date: [date]", "", "Please correct my bill:"], k = 1;
      if (svc - keep) d.push(k++ + ". A service charge of " + m(svc) + " was added. I did not agree to it. The Central Consumer Protection Authority’s guidelines of 4 July 2022 say it must not be added on its own and is the customer’s choice. Please remove or refund it.");
      if (over) d.push(k++ + ". GST of " + m(gst) + " was charged. " + (bar ? (v.reg === "comp" ? "The bill says you are a composition dealer, who cannot collect GST from a customer." : "I could not find a GST number on the bill. Only a registered business can collect GST.") + " Please refund " + m(over) + "." :
        "On food of " + m(base) + " it should be " + m(due) + " at " + rate + "%" + (taxed ? ", as GST is not to be charged on the service charge" : "") + ". Please refund " + m(over) + ", or tell me in writing why it is more."));
      d.push("", "Total to be refunded: " + m(back) + ".", "Please reply by [date]. If this is not settled, I will complain to the National Consumer Helpline (" + K.help + ").", "", "[Your name]", "[Phone number]");
      n.draft = d.join("\n");
      html = '<h3>A message you can send</h3><p>Fill the blanks and keep only what is true. You can use the same facts for the helpline.</p><textarea id="rb-draft" class="rb-m" readonly aria-label="A message to the restaurant">' +
        TB.esc(n.draft) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="rb-draft">Copy</button></p>';
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, html: html,
      next: '<p><b>What to do</b></p><ul class="rb-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

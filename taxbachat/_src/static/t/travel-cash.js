/* Travel cash (tools/travel_cash.py quotes the RBI and customs text; figures are its RULE, sent as page data).
     rupees   = up to inr a person; for Nepal and Bhutan only notes above ₹100 count
     arriving = declare if foreign notes > form_notes, or notes + travellers' cheques > form_all
     leaving  = notes bought for this trip up to the dealer's limit for the country, plus up to keep from an earlier trip
     sell     = what is above keep, by the return date + 180 days (people living in India) */
(function () {
  var T = TB.T, Q = TB.eq, R = T.data() || {}, SLUG = "travel-cash-limit-checker";
  var u = function (x) { return "US$" + Math.round(x).toLocaleString("en-US"); };

  function calc(v) {
    var a = function (k) { return Math.max(0, +v[k] || 0); };
    var no = function (s) { return { empty: true, emptySub: s, n: { rupOver: 0, fxOver: 0, form: 0, sell: 0, last: "" } }; };
    var inn = v.dir === "in", place = v.place || "oth", per = v.per || "res", res = per === "res", np = place === "np", w = Q.words;
    var inr = a("inr"), small = a("small"), fx = a("fx"), kept = inn ? 0 : a("kept"), tc = inn ? a("tc") : 0, ret = inn && res ? v.ret || "" : "";
    if (!inr && !fx && !tc) return no("Enter the rupees or the foreign notes you will carry.");
    if (small > inr) return no("Enter the rupees again: the small notes come to more than all the rupees.");
    if (kept > fx) return no("Enter the foreign notes again: the part kept from an earlier trip is more than all of them.");
    if (ret && !Q.valid(ret)) return no("Check the date you returned to India.");

    // Rupees
    var none = per === "pk" || (per === "vis" && place === "pb"), count = np && !none ? inr - small : inr, lim = none ? 0 : R.inr, rupOver = Math.max(0, count - lim);
    var rows = [], notes = [], why = [], todo = [];
    if (inr) {
      rows.push([np && !none ? "Rupee notes above ₹" + R.big : "Indian rupees you carry", T.money(count)]);
      rows.push(["The rupee limit", none ? "None we could confirm for you" : T.money(lim)]);
      if (rupOver && !none) rows.push(["Rupees over the limit", T.money(rupOver)]);
    }
    if (np && !none && small) notes.push("The rule gives no figure for notes of ₹" + R.big + " or less to or from Nepal and Bhutan. Tell the officer if you carry a lot of them.");
    if (none && inr) why.push(per === "pk" ? "The rupee allowance leaves out visitors who are citizens of Pakistan or Bangladesh." : "The RBI’s directions leave out visitors travelling to or from Pakistan or Bangladesh.");
    else if (rupOver) why.push("Your rupees are " + T.money(rupOver) + " over the limit.");

    // Foreign money
    var fxLim = -1, fxOver = 0, form = false, sell = 0, last = "", buy = fx - kept, ev = [];
    if (inn) {
      form = fx > R.form_notes || fx + tc > R.form_all;
      if (fx || tc) rows.push(["Foreign money you bring", u(fx + tc)], ["Currency Declaration Form", form ? "Needed" : "Not needed"]);
      if (form) why.push(fx > R.form_notes ? "Your foreign notes are above " + u(R.form_notes) + "." : "Your foreign money is above " + u(R.form_all) + " in all.");
      if (res) {
        sell = Math.max(0, fx + tc - R.keep);
        if (fx || tc) rows.push(["You may keep", u(Math.min(fx + tc, R.keep))]);
        if (sell) {
          rows.push(["Sell to a bank or money changer", u(sell)]);
          last = ret ? Q.iso(Q.day(ret) + R.days) : "";
          rows.push(["Sell it by", last ? w(last) : R.days + " days after you return"]);
          if (last && Q.before(last, Q.today())) notes.push("The " + R.days + " days are over. Sell the money now: the RBI tells dealers not to refuse you only because the time has passed.");
          else if (last) ev.push({ iso: last, slug: SLUG, name: "Last day to sell leftover foreign money", line: "Sell it to a bank or money changer. Keep the receipt." });
        }
        if (np) notes.push("Money of Nepal or Bhutan is outside the sell-back rule. Leave it out of the foreign notes.");
      } else if (form) notes.push("Keep the stamped form. You need it to take unspent foreign money out of India again.");
    } else if (fx) {
      rows.push(["Foreign notes you carry", u(fx)]);
      if (res) {
        fxLim = np ? 0 : place === "iq" ? R.sell_iq : place === "cis" || place === "haj" ? R.lrs : R.sell;
        var o1 = Math.max(0, buy - fxLim), o2 = Math.max(0, kept - R.keep);
        fxOver = o1 + o2;
        rows.push(["Notes a dealer can sell you for this trip", np ? "None" : "Up to " + u(fxLim)]);
        if (kept) rows.push(["Notes you may have kept from before", "Up to " + u(R.keep)]);
        if (o1) why.push(np ? "Dealers cannot sell foreign money for a trip to Nepal or Bhutan. (Their own money is allowed.)" : "The notes bought for this trip are " + u(o1) + " over the limit.");
        if (o2) why.push("The notes kept from an earlier trip are " + u(o2) + " above what you may keep.");
        if (fxLim === R.lrs) notes.push(place === "haj" ? "For Haj or Umrah the Haj Committee may set a lower cash limit. Ask your bank." : "The limit shown is your limit for the whole year, and covers all money you send or take abroad.");
        notes.push("Take only foreign money you bought from a bank or licensed money changer, or lawfully kept from an earlier trip. Carry the receipt.");
      } else {
        notes.push("You may take out up to the foreign money you brought in. If you brought above " + u(R.form_notes) + " in notes or " + u(R.form_all) + " in all, carry the form you filled on arrival.");
      }
    }

    var over = rupOver > 0 || fxOver > 0, stop = over || form, verdict, sub;
    if (inn) {
      verdict = stop ? "Go to the <em>red channel</em> and declare it" : "<em>Within the limits</em>: no currency form needed";
      sub = stop ? why.join(" ") + (rupOver ? " Extra rupees are not allowed without the RBI’s permission. Tell the officer before you are asked." : " You may bring it in, but you must declare it.")
        : "That is on the figures you typed. If you are not sure, use the red channel and ask.";
      todo = stop ? ["At the airport, walk to the red channel, not the green one.", rupOver ? "Say “yes” to the question on Indian currency, and tell the officer the full amount." : "Say “yes” to the foreign currency questions on the customs form.", form ? "Fill the Currency Declaration Form and keep the stamped copy." : "Keep any paper the officer gives you."]
        : ["Count the money again before you land.", "Not sure of the amount? Use the red channel."];
    } else {
      verdict = over ? "Over a limit: <em>do not carry it as it is</em>" : "<em>Within the limits</em> to carry";
      sub = over ? why.join(" ") : "That is on the figures you typed. If you are not sure, ask the customs officer before security.";
      todo = over ? ["Leave the extra in your bank before you travel.", "Need more abroad? Ask your bank for a forex card.", "Already at the airport? Tell the customs officer the full amount before security."]
        : ["Carry the money changer’s receipt.", "Not sure? Tell the customs officer before security.", "Check the other country’s own cash limit."];
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: ev.length ? "<p>" + ev.map(function (e) { return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="sell-foreign-money-' + e.iso + '.ics">Add ' + w(e.iso) + " to my calendar</button>"; }).join(" ") + "</p>" : "",
      next: '<div class="nx"><p><b>What to do</b></p><ul>' + todo.map(function (s) { return "<li>" + s + "</li>"; }).join("") +
        '<li><a href="../' + (inn ? "gold-from-abroad-duty-checker/\">Bringing gold or jewellery? Check it" : "lrs-tcs-tracker/\">Money taken or sent abroad this year, and the TCS on it") + "</a></li></ul></div>",
      n: { rupOver: rupOver, fxOver: fxOver, form: form ? 1 : 0, sell: sell, last: last },
      text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

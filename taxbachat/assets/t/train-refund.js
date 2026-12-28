/* Train ticket refund (sources: tools/train_refund.py). K = RULE: flat charge by class, h [72, 24, 8], p [25, 50], clerk 60, wl 30 minutes.
     confirmed: per passenger max(flat, share of fare), never more than the fare;  RAC, waiting list, part confirmed: clerk per passenger up to 30 minutes before
     late over 3 hours or train cancelled: nothing kept. Times are clock times in India, in half hours. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "train-ticket-refund-calculator";
  var H = K.h, NAME = { b72: H[0] + " hours or more before", b24: H[1] + " to " + H[0] + " hours before", b8: H[2] + " to " + H[1] + " hours before", b0: "Less than " + H[2] + " hours before", gone: "After it left" };

  // Hours, on one line: day number x 24 + clock hours, in Indian time.
  function nowHours() { var d = new Date(Date.now() + 330 * 6e4); return d.getTime() / 36e5; }
  function when(h) {
    var d = Math.floor(h / 24), m = Math.round((h - d * 24) * 60), hr = Math.floor(m / 60), mi = m % 60;
    return Q.words(Q.iso(d)) + ", " + (hr % 12 || 12) + ":" + (mi < 10 ? "0" : "") + mi + (hr < 12 ? " am" : " pm");
  }
  var bandOf = function (left) { return left < 0 ? "gone" : left >= H[0] ? "b72" : left >= H[1] ? "b24" : left >= H[2] ? "b8" : "b0"; };

  function kept(band, each, flat) {                     // confirmed ticket, one passenger
    var c = band === "b72" ? flat : band === "b24" ? Math.max(flat, each * K.p[0] / 100) : band === "b8" ? Math.max(flat, each * K.p[1] / 100) : each;
    return Math.min(c, each);
  }

  function calc(v) {
    var n = { state: "", band: "", keep: 0, back: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var fare = v.fare || 0, pax = v.pax || 1, st = v.st || "conf", why = v.why || "me", flat = K.flat[v.cls] || K.flat.a3, e = v.tk !== "c", dep = v.dep || "", tm = v.tm == null || v.tm === "" ? "x" : v.tm;
    if (!fare) return no("Enter the total fare on the ticket.");
    if (pax !== Math.floor(pax) || pax > 6) return no("Enter a whole number of passengers, from 1 to 6.");
    if (dep && !Q.valid(dep)) return no("Enter the train’s date again: it does not exist.");
    var timed = dep && tm !== "x", at = timed ? Q.day(dep) * 24 + tm / 2 : 0, left = timed ? at - nowHours() : null;
    var band = v.band && v.band !== "pick" ? v.band : timed ? bandOf(left) : "";
    var each = fare / pax, rows = [], notes = [], steps = [], html = "", conf = st === "conf", tat = !!v.tat && conf;
    if (why === "me" && !band) return no(dep ? "Choose the time the train leaves, or when you will cancel." : "Choose when you will cancel.");
    n.band = band;

    var done = function (state, keep, verdict, sub) {
      n.state = state; n.keep = Math.round(keep); n.back = Math.round(fare - keep);
      rows = [["Fare", T.money(fare)], ["Railway keeps", T.money(n.keep)], ["You get back", T.money(n.back)]].concat(rows);
      steps.push("The money goes back to the way you paid. Ignore any caller who offers to “release” it.");
      return { verdict: verdict, sub: sub, rows: rows, notes: notes, html: html, next: '<p><b>What to do</b></p><ul class="tr-l"><li>' + steps.join("</li><li>") + "</li></ul>", n: n,
        text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows) };
    };
    var big = function (keep) { return "You get back about <em>" + T.money(Math.round(fare - keep)) + "</em>"; };

    if (why === "off") {
      steps.push(e ? "Do nothing: the full fare of an e-ticket comes back by itself." : "Take the ticket to a railway counter within " + K.counter + " days, not counting the day it was to leave.",
        "No money after about a week? Ask the place you booked from.");
      return done("off", 0, big(0), "The railway cancelled the train, so it keeps nothing.");
    }
    if (why === "late") {
      if (v.band === "gone") {                          // the clock alone cannot say this: a late train leaves after its due time
        notes.push("This rule needs the ticket to be cancelled before the train actually leaves. A late train may still be at the station.");
        steps.push("If it has not really left, cancel now.", "If it has, write to the zonal railway’s refund office with the reason. It is not a right.");
        return done("latemiss", fare, "Likely <em>no refund</em>: it has left", "For a train more than " + K.late + " hours late, you must cancel before it actually leaves.");
      }
      steps.push("Check that the delay at your station is more than " + K.late + " hours. Take a screenshot.",
        e ? "Cancel online before the train actually leaves. If the site asks for a TDR, pick the late train reason." : "Give the ticket at the counter before the train actually leaves.");
      return done("late", 0, big(0), "The full fare, if you cancel before the train actually leaves and do not travel.");
    }

    if (!conf) {
      var who = { rac: "an RAC ticket", wl: "a waiting list ticket", mix: "a part-confirmed ticket" }[st], shut = band === "gone" || (timed && left < K.wl / 60 && !(v.band && v.band !== "pick"));
      if (timed) rows.push(["Cancel by", when(at - K.wl / 60)]);
      if (shut && st === "wl" && e) {
        steps.push("Check your ticket’s status. If everyone was still waiting after the chart, it was cancelled by itself.");
        return done("auto", Math.min(K.clerk, each) * pax, big(Math.min(K.clerk, each) * pax), "An e-ticket with everyone still waiting after the chart is refunded by itself, less " + T.money(K.clerk) + " each.");
      }
      if (shut) {
        steps.push("Special reason? Write to the zonal railway’s refund office. It is not a right.");
        return done("shut", fare, "Likely <em>no refund</em>: too late", "You had to cancel at least " + K.wl + " minutes before the train was due to leave.");
      }
      if (band === "b0") notes.push("The last time is " + K.wl + " minutes before the train is due to leave.");
      if (st === "mix") { notes.push("This needs the whole ticket to be cancelled. If only some of you cancel, the confirmed ones pay the confirmed charge."); }
      if (v.tat) notes.push("A Tatkal ticket on the waiting list follows the same rule.");
      steps.push("Cancel " + (e ? "online" : "at a counter") + " at least " + K.wl + " minutes before it is due to leave.");
      if (st === "wl" && e) steps.push("Or wait: if everyone is still waiting after the chart, it is cancelled by itself.");
      return done("clerk", Math.min(K.clerk, each) * pax, big(Math.min(K.clerk, each) * pax), "For " + who + " the charge is " + T.money(K.clerk) + " for each passenger.");
    }

    if (tat) {
      notes.push("This is from a 2013 note. Later notes we read do not repeat or change it. If the site shows a refund, go by that.");
      steps.push("If the railway cancels the train, or it is more than " + K.late + " hours late, change the first answer above.");
      return done("tatkal", fare, "A confirmed Tatkal ticket gets <em>no refund</em>", "Cancelling it yourself does not bring the fare back.");
    }
    var keep = kept(band, each, flat) * pax;
    if (each <= flat && band === "b72") notes.push("The flat charge is as much as the fare or more, so nothing is left.");
    // All four choices, and the last times when the train's date and time are known.
    var L = [["b72", H[0]], ["b24", H[1]], ["b8", H[2]], ["b0", 0]];
    html = "<h3>If you cancel at another time</h3>" + '<div class="tscroll"><table class="tt tr-t"><thead><tr><th>You cancel</th><th>You get</th>' + (timed ? "<th>Last time</th>" : "") + "</tr></thead><tbody>" +
      L.map(function (x) {
        return "<tr><td>" + NAME[x[0]] + (x[0] === band ? " <b>(your choice)</b>" : "") + "</td><td>" + T.money(Math.round(fare - kept(x[0], each, flat) * pax)) + "</td>" + (timed ? "<td>" + (x[1] ? when(at - x[1]) : "None") + "</td>" : "") + "</tr>";
      }).join("") + "</tbody></table></div>";
    rows.push(["You cancel", NAME[band]]);
    if (timed && v.band && v.band !== "pick" && bandOf(left) !== band) notes.push("By the date and time you gave, it is now: " + NAME[bandOf(left)].toLowerCase() + ". Check your choice.");
    n.now = timed ? bandOf(left) : "";
    if (band === "b0" || band === "gone") {
      steps.push("Is the train more than " + K.late + " hours late, or cancelled by the railway? Then you get the full fare. Change the first answer above.", "Special reason? Write to the zonal railway’s refund office with proof. It is not a right.");
      return done("none", fare, "<em>No refund</em> at this stage", "A confirmed ticket had to be cancelled at least " + H[2] + " hours before the train leaves.");
    }
    notes.push("GST may be added to the charge in AC classes. We could not confirm it, so it is not counted. New trains such as Vande Bharat Sleeper may have their own rules.");
    var i = band === "b72" ? 0 : band === "b24" ? 1 : 2;
    steps.push("Cancel before the " + H[i] + " hour mark" + (timed ? ", " + when(at - H[i]) : "") + ". After that you get less" + (i === 2 ? ": nothing" : "") + ".",
      e ? "Cancel where you booked. The refund follows by itself." : "Take the ticket to a railway counter. Check its working hours first.");
    var pct = i ? K.p[i - 1] : 0, isFlat = !i || each * pct / 100 <= flat;
    return done(isFlat ? "flat" : "share", keep, big(keep), isFlat ? "The charge is the flat " + T.money(flat) + " for each passenger." : "The charge is " + pct + "% of the fare.");
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

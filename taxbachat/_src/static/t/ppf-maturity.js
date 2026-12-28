/* PPF at 15 years (tools/ppf_maturity.py quotes the 2019 scheme).
     matures = 31 March ending the year of opening + 15 years, + 5 for each block already taken
     last day for the form to go on depositing = one year after that */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, K = T.data() || {}, SLUG = "ppf-maturity-choices";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var mar = function (y) { return y + "-03-31"; };

  function calc(v) {
    var n = { state: "", mat: "", last: "", cap: null, end: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), od = v.od || "", ext = v.ext || "no", dep = ext === "dep", b = dep ? +(v.blk || 1) : 0;
    if (!od) return no("Enter the date you opened the PPF account.");
    if (!Q.valid(od)) return no("Enter the date again: it does not exist.");
    if (Q.before(today, od)) return no("Enter an opening date that is not in the future.");
    if (Q.before(od, "1968-04-01")) return no("Enter the opening date again: PPF did not exist that early.");
    var y = +od.slice(0, 4), first = (+od.slice(5, 7) >= 4 ? y + 1 : y) + K.years, m0 = mar(first);
    if (ext !== "no" && !Q.before(m0, today)) return no("Choose “Nothing, or it has not completed 15 years”: these 15 years end on " + Q.words(m0) + ".");
    if (b > 1 && !Q.before(mar(first + K.block * (b - 1)), today)) return no("Choose fewer times: that many blocks of 5 years have not started yet.");

    var end = first + K.block * b, mat = mar(end), last = mar(end + 1), from = end + "-04-01", rows = [["Opened on", Q.words(od)], ["15 years end on", Q.words(m0)]], notes = [], hint = "", ev = [], verdict, sub, next;
    n.mat = m0; n.end = mat; n.last = last;
    if (b) rows.push(["Your extra " + b * K.block + " years end on", Q.words(mat)]);
    var form = function () { return "Give Form 4, the form to go on depositing, by " + Q.words(last) + ". Do it early and keep a stamped copy."; };
    var leave = "Leave it without deposits: it earns interest" + (v.miss ? "." : ", and you can take money out once a year.");
    var remind = function () {
      ev.push({ iso: last, slug: SLUG, name: "PPF form to go on depositing", line: "Give Form 4 before this day if you want to go on depositing. After it you cannot." });
    };

    if (ext === "nod" && Q.before(last, today)) {
      n.state = "nodep";
      verdict = "It can stay, but <em>no more deposits</em>"; sub = "You left it without deposits for more than a year. It earns interest until you close it.";
      next = ["Do not put money in. It comes back without interest.", v.miss ? "Ask the branch before you count on taking part of it out." : "Take out any amount, once a year.", "Close it whenever you like with Form 3."];
    } else if (!Q.before(mat, today)) {
      n.state = b ? "block" : "growing";
      if (b) {
        verdict = "You are depositing until <em>" + Q.words(mat) + "</em>"; sub = "You can’t cancel this extension. You choose again when it ends.";
        next = ["Put in at least " + T.money(K.min) + " every year, April to March.", "Need money? You can take some out once a year.", "After " + Q.words(mat) + ", close it, leave it, or give the form again."];
        if (v.bal > 0) {
          n.cap = Math.floor(v.bal * K.cap / 100);
          rows.push(["Most you can take out in these 5 years", T.money(n.cap)]);
          notes.push("That is " + K.cap + "% of the balance the 5 years began with. Take off what you have already withdrawn in this block. Another limit can apply to each year’s withdrawal, so ask the branch.");
        }
      } else {
        verdict = "Your PPF matures on <em>" + Q.words(mat) + "</em>"; sub = "You can close it from " + Q.words(from) + ". Or go on: you have until " + Q.words(last) + " to choose to keep depositing.";
        next = ["Keep putting in at least " + T.money(K.min) + " a year until then.", "To take the money: give Form 3 from " + Q.words(from) + ".", "To go on depositing: " + form()];
        ev.push({ iso: mat, slug: SLUG, name: "15 years of your PPF", line: "From tomorrow you can close it, leave it, or give Form 4 to go on depositing." });
      }
      rows.push(["You can close it from", Q.words(from)], ["Last day for the form to go on depositing", Q.words(last)]);
      remind();
    } else if (!Q.before(last, today)) {
      var left = Q.day(last) - Q.day(today);
      n.state = "window"; n.left = left;
      verdict = "Choose by <em>" + Q.words(last) + "</em>";
      sub = (b ? "Your extra years ended on " : "Your PPF matured on ") + Q.words(mat) + ". " + (left ? days(left) + " are left" : "Today is the last day") + " if you want to go on depositing.";
      if (left === 1) sub = sub.replace("1 day are", "1 day is");
      hint = "Don’t deposit before you give the form. Without it, the money comes back without interest.";
      if (left <= 30) hint = "Go to your bank or post office now if you want to keep depositing. " + hint;
      rows.push(["You can close it", "Any time now"], ["Last day for the form to go on depositing", Q.words(last)]);
      remind();
      next = ["Take it all: give Form 3.", leave + " No deadline for this.", "Go on depositing for 5 more years, to " + Q.words(mar(end + K.block)) + ": " + form()];
      if (ext === "nod") notes.push("You left it without deposits less than a year ago, so you can still change to depositing.");
    } else {
      n.state = "over";
      verdict = "The time to go on depositing <em>ended on " + Q.words(last) + "</em>"; sub = "Your balance is safe and still earns interest. You can leave it, or close it any time.";
      hint = "Did you put money in after " + Q.words(mat) + " without giving the form? The scheme sends it back without interest. Ask the branch.";
      rows.push(["Last day for the form was", Q.words(last)]);
      next = [leave, "Or close it: give Form 3.", "Did you give the form in time? Change your answer above."];
    }
    if (v.miss) {
      if (n.state === "growing") notes.push("A year below " + T.money(K.min) + " stops the account until you revive it. Do that before " + Q.words(mat) + ": the scheme does not allow it later.");
      else notes.push("A year below " + T.money(K.min) + " stops the account. If it was not set right before it matured, it still earns interest, but part withdrawals are not allowed and you can’t open another PPF until you close it. We could not confirm if it can be extended, so ask the branch.");
      n.miss = 1;
    }
    if (Q.before(m0, "2019-12-12") && ext !== "no") notes.push("Your 15 years ended before the 2019 scheme began. The rules at that time were in the older scheme, which this page does not cover.");

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="ppf-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "",
      next: '<p><b>What you can do</b></p><ul class="pm-l"><li>' + next.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc, render: function (r, v) { var e = document.getElementById("pm-blk"); if (e) e.hidden = v.ext !== "dep"; } });
})();

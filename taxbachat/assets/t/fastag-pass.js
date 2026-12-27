/* FASTag annual pass against paying each time (tools/fastag_pass.py quotes the official notes).
     N = crossings a year on national roads, S = tolls a year there, a = S / N
     cost with k passes = k x price + tolls on the crossings the passes do not cover, max(0, N - k x 200) x a; the cheapest k is shown
     pays for itself at crossing number price / a, rounded up; never, if that is more than 200 */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "fastag-annual-pass-calculator", YEAR = { w: 52, m: 12, y: 1 };
  function cnt(x) { return (Math.round(x * 10) / 10).toLocaleString("en-IN"); }

  function calc(v) {
    var n = { cross: null, now: null, state: null, k: null, withPass: null, save: null, even: null, lasts: null };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    if (v.veh === "oth") {
      return { verdict: "The pass is <em>not for this vehicle</em>", sub: "It is only for cars, jeeps and vans that are not used commercially.", rows: [], n: n,
        next: '<p><b>What to do</b></p><ul class="fp-l"><li>Ask the toll plaza or call 1033 about other passes for your vehicle.</li></ul>', text: "The FASTag annual pass is not for this vehicle." };
    }
    var N = 0, S = 0, st = 0, bad = "", any = false, P = v.price > 0 ? v.price : K.price, L = K.cross;
    T.list(v, "tl").forEach(function (r) {
      var t = r.toll || 0, c = r.times || 0;
      if (!t && !c) return;
      if (!t) { bad = bad || "Enter the toll for toll " + r._i + "."; return; }
      if (!c) { bad = bad || "Enter how many times you cross toll " + r._i + "."; return; }
      any = true; c *= YEAR[r.per] || 12;
      if (r.road === "st") st += c * t; else { N += c; S += c * t; }
    });
    if (bad) return no(bad);
    if (!any) return no("Enter the toll and how many times you cross.");
    if (!N) {
      n.cross = 0; n.now = 0; n.state = st; n.k = 0;
      return { verdict: "The pass <em>will not help</em> you", sub: "It does not work on state or city roads, and those are the only tolls you typed.", rows: [["Tolls you pay in a year", T.money(st)]], n: n,
        next: '<p><b>What to do</b></p><ul class="fp-l"><li>Ask at that toll if it has a monthly or local pass.</li></ul>', text: "The FASTag annual pass does not cover these roads." };
    }
    var a = S / N, cost = function (k) { return k * P + Math.max(0, N - k * L) * a; }, k = 0, i, max = Math.ceil(N / L - 1e-9);
    for (i = 1; i <= max; i++) if (cost(i) < cost(k) - 0.5) k = i;
    var one = cost(1), even = Math.ceil(P / a - 1e-9), can = even <= L, best = cost(k), save = S - best;
    n = { cross: N, now: S, state: st, k: k, withPass: k ? best : one, save: k ? save : S - one, even: can ? even : null, lasts: N > L ? L / N * 12 : null };

    var verdict, sub, notes = [], steps = [];
    if (k) {
      verdict = (k > 1 ? k + " passes save" : "The pass saves") + " you about <em>" + T.money(save) + "</em> a year";
      sub = "Your National Highway tolls come to " + T.money(S) + " a year. With the pass you pay " + T.money(best) + ".";
    } else if (one - S < 0.5) {
      verdict = "The pass <em>costs about the same</em>";
      sub = "Your National Highway tolls come to " + T.money(S) + " a year, and the pass is " + T.money(P) + ".";
    } else {
      verdict = "<em>Pay each time.</em> The pass costs " + T.money(one - S) + " more";
      sub = "Your National Highway tolls come to only " + T.money(S) + " a year. The pass is " + T.money(P) + ".";
    }
    var rows = [["Crossings the pass can cover", cnt(N) + " a year"], ["Paying each time", T.money(S)], [k > 1 ? "With " + k + " passes" : "With the pass", T.money(k ? best : one)],
      ["Pays for itself after", can ? cnt(even) + (even === 1 ? " crossing" : " crossings") : "Never, at this toll"]];
    if (st) rows.push(["State and city tolls, paid either way", T.money(st)]);
    if (N > L) {
      notes.push("At this pace one pass runs out in about " + cnt(L / N * 12) + " months, because it covers " + L + " crossings.");
      if (k && k * L < N) notes.push("After that, paying each time is cheaper for you than one more pass.");
      if (k > 1 && k * L > N) notes.push("Your last pass will have crossings left at the end of the year. A pass is good for one year from its own start.");
    }
    if (!can) notes.push("Your toll is so low that even " + L + " crossings cost less than the pass.");
    else if (!k && N < even) notes.push("You would need " + cnt(even) + " crossings in the year. You have " + cnt(N) + ".");
    if (st) notes.push("Keep money in your FASTag for the state and city tolls.");
    if (P === K.price) notes.push("The price of " + T.money(P) + " is for 2026-27. It may change for passes bought after " + K.till + ".");
    if (k) steps.push("Check your last few FASTag statements to be sure of the count.", "Buy the pass only in the Rajmargyatra app or on the NHAI website. Do not pay through a link in a message.");
    else steps.push("Come back if you plan more trips, or if your toll goes up.");
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      next: '<p><b>What to do</b></p><ul class="fp-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

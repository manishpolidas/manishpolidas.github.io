/* Damaged notes: value and place under the RBI master direction and the Note Refund Rules (tools/torn_note.py quotes them).
   dirty / torn in two with nothing missing = soiled, full value. Part missing, many pieces, washed = the biggest single piece decides.
   Burnt or stuck notes go to an RBI Issue Office. A guide only: the officer who sees the note decides. */
(function () {
  var T = TB.T, K = T.data(), SLUG = "torn-note-exchange-checker";

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "", pay: null, place: "", how: "" } }; };
    var key = v.val || "500", dmg = v.dmg || "", old = key === "old";
    if (!dmg && !old) return no("Choose what is wrong with the note.");
    var cnt = v.cnt === undefined || v.cnt === null || v.cnt === "" || v.cnt === 0 ? 1 : v.cnt;
    if (cnt < 1 || cnt !== Math.floor(cnt)) return no("Check the number of notes.");
    var face = old ? 0 : parseInt(key, 10), total = face * cnt, small = face < 50, big = face === 2000, cm = K.cm[key], size = K.size[key];
    var rows = [], notes = [], steps = [], state, pay = null, place, how = "", sub, verdict, area = null, pct = v.pct || 0, pct2 = v.pct2 || 0;
    var measured = (v.len || 0) > 0 || (v.wid || 0) > 0, sized = dmg === "part" || dmg === "many" || dmg === "wash";

    if (old) { state = "dead"; place = "none"; }
    else if (dmg === "msg") { state = "none"; place = "none"; }
    else if (dmg === "burnt") { state = "rbi"; place = "rbi"; }
    else if (!sized) state = "full";
    else {
      if (measured) {
        if (!(v.len > 0 && v.wid > 0)) return no("Enter both the length and the height, or clear both.");
        if (v.len > size[0] + 0.2 || v.wid > size[1] + 0.2) return no("Check the measurements: a whole note of this kind is " + size[0] + " cm by " + size[1] + " cm.");
        area = Math.round(v.len * v.wid * 100) / 100;
      } else if (dmg === "wash" && !pct) pct = 100;
      if (!measured && !(pct > 0)) return no("Enter how much of the note is in your biggest piece.");
      if (!measured && pct > 100) return no("Check the %: a whole note is 100.");
      if (pct2 < 0 || pct2 > 100 || (dmg === "part" && pct2 && (measured ? Math.floor(area / (size[0] * size[1]) * 100) : pct) + pct2 > 100)) return no("Check the second piece: the two add up to more than one note.");
      if (dmg === "part" && !measured && pct2 > pct) return no("Check the pieces: the bigger one goes in the first box.");
      var full = measured ? area >= cm[0] : pct > (small ? K.smallFull : K.full);
      var half = !small && (measured ? area >= cm[1] : pct >= K.half);
      var pair = !small && dmg === "part" && half && pct2 >= K.half;
      state = full || pair ? "full" : half ? "half" : "none";
      rows.push(["Biggest piece", measured ? area + " sq cm" : pct + "% of the note"]);
      if (measured) rows.push(["Needed for full value", cm[0] + " sq cm"]);
      if (measured && !small) rows.push(["Needed for half value", cm[1] + " sq cm"]);
      if (pair && !full) notes.push("Two pieces of the same note, each " + K.half + "% or more, may get full value.");
      if (dmg === "many" && pct2) notes.push("The second piece is not counted. That rule is only for a note in exactly two pieces.");
      var near = small ? [K.smallFull] : [K.half, K.full];
      if (!measured && near.some(function (x) { return Math.abs(pct - x) <= 5; })) notes.push("This is close to the line. Measure the piece and use the boxes under “Measure it”.");
      if (dmg === "wash") notes.push("The print must still be readable, and the officer must be sure the note is real.");
    }
    if (state === "full") pay = total;
    else if (state === "half") pay = total / 2;
    else if (state === "none" || state === "dead") pay = 0;
    if (!place) place = big ? "rbi" : "bank";

    // How it is paid, for notes taken at a bank branch.
    var soiled = dmg === "dirty" || dmg === "two";
    if (place === "bank") how = cnt <= (soiled ? K.soiledPcs : K.tornPcs) && total <= K.dayValue ? "counter" : "receipt";

    if (state === "dead") { verdict = "These notes have <em>no value</em> now"; sub = "Old ₹500 and ₹1000 notes stopped being legal money after 8 November 2016. Banks do not change them."; }
    else if (state === "rbi") { verdict = "Take it to an <em>RBI Issue Office</em>"; sub = "Bank branches must not take notes that are burnt, crumbling or stuck together. RBI looks at them and decides the value."; }
    else if (dmg === "msg") { verdict = "It is likely to be <em>refused</em>"; sub = "RBI’s rules reject a note that carries a political or religious message."; }
    else if (state === "none") { verdict = "You are likely to get <em>nothing</em>"; sub = small ? "The biggest piece must be more than " + K.smallFull + "% of the note." : "The biggest piece must be at least " + K.half + "% of the note."; }
    else {
      verdict = "You may get <em>" + T.money(pay) + "</em>";
      sub = (state === "full" ? "Full value" : "Half value") + ", at " + (place === "rbi" ? "an RBI Issue Office." : "any bank branch. You do not need an account there" + (how === "counter" ? "." : ", but the money goes to a bank account."));
    }
    if (face) rows.unshift(["Value of the notes when whole", T.money(total)]);
    if (state === "full" || state === "half") rows.push(["You may get", T.money(pay) + (state === "half" ? " (half)" : " (full value)")]);
    if (place === "bank" && state !== "none") {
      rows.push(["Paid", how === "counter" ? (soiled ? "At the counter, free" : "Normally at the counter, free") : "To your bank account, against a receipt"]);
      if (how === "receipt") rows.push(["By when", soiled ? "Within " + K.soiledDays + " days. The bank may charge" : "The date on the receipt. Up to " + K.tornDays + " calendar days if sent to a bigger branch"]);
      if (how === "receipt") notes.push("Above " + (soiled ? K.soiledPcs : K.tornPcs) + " notes or " + T.money(K.dayValue) + " a day, the bank gives a receipt and pays later.");
    }
    if (dmg === "mark") notes.push("Notes with pen marks or stains are still legal money. You can also put them in your account. RBI’s page does not say which daily limit they fall under, so this uses the lower one.");
    if (big) notes.push("Bank branches stopped changing ₹2000 notes in October 2023. RBI’s page, dated 30 September 2023, says its Issue Offices take them until further advice, up to ₹20,000 at a time. Check with the office first.");
    if (total > K.careAbove) notes.push("Above " + T.money(K.careAbove) + " the bank takes extra care, so it may ask you questions.");

    if (state === "none" && dmg !== "msg") steps.push("You can still ask a bank branch to look. A refused note is kept, not given back.");
    if (place === "bank" && state !== "none") {
      if (dmg === "two") steps.push("Paste the two halves together neatly. Both must be from the same note.");
      if (dmg === "part" || dmg === "many") steps.push("Bring every piece you have. Do not trim or cut anything.");
      steps.push("Go to any bank branch on a working day and ask to change a damaged note.");
      if (how === "receipt") steps.push("Take your bank account details. Get a receipt with the payment date on it.");
      steps.push("Refused? Ask for the reason in writing, then complain to the bank.");
    }
    if (place === "rbi") {
      if (state === "rbi") steps.push("Do not pull stuck notes apart. Put them in a box so they do not crumble.");
      steps.push("Find your nearest RBI Issue Office in the list below, and call before you go.", state === "rbi" ? "Too far? Send them by insured post or registered parcel, with your bank account details for payment."
        : "Too far? The page says you can send them by India Post for credit to your account.");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      next: steps.length ? '<p><b>What to do</b></p><ul class="tn-l"><li>' + steps.join("</li><li>") + "</li></ul>" : "",
      n: { state: state, pay: pay, place: place, how: how, area: area },
      text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

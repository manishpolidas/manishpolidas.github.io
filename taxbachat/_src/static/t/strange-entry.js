/* Strange entry on my PAN: sorts an AIS entry the user does not recognise into duplicate, wrong year, joint holder,
   value mismatch or possible PAN misuse, with proof to gather, feedback wording and next steps. Labels come from
   tools/strange_entry.py through TB.T.data(). No network calls; inputs are not saved (data-nosave); typed text is
   escaped, and a PAN in a pasted line is masked. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var R = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
  var PAN = /\b[A-Z]{5}[0-9]{4}[A-Z]\b/g, TAN = /\b[A-Z]{4}[0-9]{5}[A-Z]\b/;
  var num = function (x) { var s = String(x == null ? "" : x).replace(/[₹,\s]/g, ""); return /^\d+(\.\d+)?$/.test(s) ? +s : 0; };

  // The largest amount-looking number in a pasted line (ignores dates, PANs and TANs).
  function readLine(s) {
    s = String(s || "").toUpperCase();
    var tan = (s.match(TAN) || [""])[0];
    var clean = s.replace(PAN, " ").replace(TAN, " ").replace(/\b\d{1,2}[-\/.]\d{1,2}[-\/.]\d{2,4}\b/g, " ").replace(/\b\d{4}-\d{2}(-\d{2})?\b/g, " ");
    var best = 0;
    (clean.match(/\d[\d,]*(\.\d+)?/g) || []).forEach(function (m) { var v = +m.replace(/,/g, ""); if (v > best) best = v; });
    return { amt: best, tan: tan, pan: (s.match(PAN) || []).length };
  }

  var calc = function (v) {
    var L = readLine(v.line), val = num(v.val) || L.amt;
    if (!val) return { empty: true, emptySub: "Enter the amount the AIS shows, or paste the AIS line." };
    var mine = num(v.realamt), kind = D.kind[v.kind] || "Entry", src = String(v.src || "").trim();
    var warn = ["w_more", "w_otp", "w_copy"].filter(function (k) { return v[k] === "1" || v[k] === true; }).length;
    var dup = v.dup === "1" || v.dup === true;
    var n = { val: val, warn: warn, tan: L.tan };

    // Most specific first.
    var c;
    if (dup) c = "dup";
    else if (v.rel === "no") c = "misuse";
    else if (v.yr === "other") c = "year";
    else if (v.joint === "second" || v.joint === "first") c = "joint";
    else if (mine && Math.round(mine) !== Math.round(val)) c = "value";
    else if (v.rel === "ns") c = warn ? "misuse" : "check";
    else c = "ok";
    n.cls = c;
    n.diff = mine ? Math.round(val - mine) : 0;

    var NAME = { dup: "a duplicate", year: "the wrong year", joint: "a joint holder’s entry", value: "a value mismatch",
      misuse: "possible misuse of your PAN", check: "not yet clear", ok: "yours, and right" };
    var who = src || "the reporter";
    var ref = kind + " of " + R(val) + " reported by " + who + (L.tan ? " (TAN " + L.tan + ")" : "");
    var ev = [], steps = [], fb;
    if (c === "dup") {
      ev = ["The AIS page showing both entries (download it as a PDF)", "Your statement showing the transaction once"];
      fb = "This " + ref + " is the same transaction as another entry already shown in my AIS (same reporter, amount and date). It is reported twice. Please count it once.";
      steps = ["Give feedback on the second entry only, and say it duplicates the first.", "Report the transaction once in your return."];
    } else if (c === "year") {
      ev = ["Statement or contract showing the real date (credit date, settlement date, deed date)"];
      fb = "This " + ref + " relates to a different tax year. The transaction took place on [date], as my [statement / contract] shows. It does not belong to this year.";
      steps = ["Give feedback with the real date.", "Make sure it is declared in the year it really belongs to.", "Ask the reporter to correct its statement if the date is theirs."];
    } else if (c === "joint") {
      ev = ["Account opening form or deed showing the joint holders and shares", "The other holder’s PAN (to tell the reporter, not the portal)"];
      fb = v.joint === "second"
        ? "This " + ref + " relates to a joint account / asset in which I am not the first holder. The income belongs to [first holder] [in full / to the extent of their share]. My share is [x]%."
        : "This " + ref + " relates to a joint account / asset. My share is [x]%; the rest belongs to [other holder(s)].";
      steps = ["Give feedback with your share, if any.", "Declare only the part that is yours, and keep the proof of shares.", "Tell the other holder, who should declare their part."];
    } else if (c === "value") {
      ev = ["Your statement or certificate showing the right amount (" + R(mine) + ")"];
      fb = "This " + ref + " shows the wrong amount. The correct amount for the year is " + R(mine) + ", as my [statement / certificate] from " + who + " shows.";
      steps = ["Give feedback with the right amount.", "Ask " + who + " to correct its statement if the gap is large.", "Declare the right amount in your return."];
    } else if (c === "misuse") {
      ev = ["Written reply from " + who + " on whose account or deal this is", "Your credit report", "A police or cybercrime complaint number, if you file one"];
      fb = "This " + ref + " does not relate to me. I have no account, holding or transaction with " + who + ". I have asked them to check whether my PAN was quoted by mistake or misused.";
      steps = ["Write to " + who + " and ask whose account it is and what KYC they hold. Most cases are a wrong PAN typed by the reporter.",
        "Give feedback that the entry is not yours.", "Check your credit report and the rest of the AIS for other strange entries.",
        "If the reporter confirms someone opened an account with your PAN, report it on the cybercrime portal or to the police."];
    } else if (c === "check") {
      ev = ["Your bank, demat and card statements for the year"];
      fb = "[Write once you know: this entry is mine / not mine / for another year / a duplicate.]";
      steps = ["Search your statements for " + who + " and the amount.", "Ask family members who may have used your PAN for an account (a minor’s account, a joint holding).", "Then come back and answer “Do you deal with this reporter at all?”."];
    } else {
      ev = ["Your statement for the entry"];
      fb = "The entry is correct.";
      steps = ["Nothing to dispute. Declare it in your return; the portal also has an “Information is correct” feedback option."];
    }

    var ul = function (a) { return '<ul class="se-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
    // round-110: who must correct it, and a note to them (the feedback alone does not change the reporter's own filing)
    var tds = v.kind === "tds" || !!L.tan, fix = c === "ok" || c === "check" ? "" : (src || "The reporter") + (tds ? " (its TDS or TCS return)" : " (its statement to the tax department)");
    n.fix = fix ? (tds ? "tds" : "sft") : "";
    var WHY = { dup: "It appears twice. It happened once.", year: "It is shown in the wrong year. The real date is [date].", joint: "The account or asset is held jointly. My share is [x]%.",
      value: mine ? "The amount is wrong. The right amount is " + R(mine) + "." : "", misuse: "I have no account or dealing with you. Please check whose it is, and whether my PAN was entered by mistake." };
    var ask = fix ? ["Subject: Please correct an entry reported against my PAN", "", "My Annual Information Statement for [year] shows: " + kind + " of " + R(val) + ", reported by you.", WHY[c], "", "Please:",
      "- check your records and tell me in writing what you find;", "- correct " + (tds ? "your TDS or TCS return" : "the statement you filed") + " if it is wrong, and tell me the date you did it.", "",
      "Attached: [my proof]. I have given feedback on the tax portal on [date].", "", "[Your name, and the last four characters of your PAN]"].join("\n") : "";
    var o = { n: n };
    o.verdict = "Most likely: <em>" + NAME[c] + "</em>";
    o.sub = c === "misuse" && warn ? "You ticked " + warn + " warning sign" + (warn > 1 ? "s" : "") + ": act on it soon." : "Gather the proof, then give feedback in the AIS.";
    o.rows = [["Entry", esc(kind)], ["Amount in AIS", R(val)]];
    if (mine) o.rows.push(["What you really had", R(mine)], ["Difference", R(Math.abs(n.diff))]);
    if (fix) o.rows.push(["Who can correct it", esc(fix)]);
    if (L.tan) o.rows.push(["TAN in the pasted line", esc(L.tan)]);
    o.html = "<p><b>Proof to gather</b></p>" + ul(ev) +
      "<p><b>Feedback wording to adapt</b> (fill the brackets, keep it short)</p><textarea id=\"se-fb\" class=\"se-m\" readonly>" + esc(fb) + "</textarea>" +
      '<p class="se-k"><button type="button" class="btn ghost small" data-copy-from="se-fb">Copy</button></p>' +
      (ask ? "<p><b>A note to whoever reported it</b> (your own words: change what does not fit)</p><textarea id=\"se-ask\" class=\"se-m\" readonly aria-label=\"A note to whoever reported it\">" + esc(ask) + "</textarea>" +
        '<p class="se-k"><button type="button" class="btn ghost small" data-copy-from="se-ask">Copy</button></p>' : "");
    o.next = '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>";
    o.notes = ["On the portal pick the feedback option closest to “" + NAME[c] + "”; the portal’s names may differ."];
    if (fix) o.notes.push("Your feedback shows beside the entry. It does not change what the reporter filed, so write to them too. Look at the AIS again after a few weeks.");
    if (L.pan) o.notes.push("Your pasted line had a PAN in it. It was not shown or kept.");
    o.share = "AIS entry: most likely " + NAME[c];
    return o;
  };
  TB.calc["strange-entry-on-my-pan"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "strange-entry-on-my-pan") TB.tool({ calc: calc });
})();

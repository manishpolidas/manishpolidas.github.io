/* GST on society maintenance (tools/society_gst.py quotes Circular 109/28/2019-GST). K = its RULE; turnover limit = TB.gstb.regLimit.
     none if the charge per flat is up to K.flat, or the society's turnover is not above the limit; else K.rate on the WHOLE charge, flat by flat */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, G = TB.gstb, SLUG = "society-maintenance-gst-checker";

  function calc(v) {
    var n = { state: "", due: null, dueIf: null, extra: null, over: 0, back: 0, limit: 0, turn: null, est: false, draft: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; }, r2 = G.r2, m = G.m2;
    var c = v.charge || 0, f = v.flats || 1, gst = v.gst || 0, mon = v.months || 1;
    if (!(c > 0)) return no("Enter the monthly maintenance for one flat.");
    if (f < 1 || f % 1) return no("Enter the number of flats as a whole number, such as 1 or 2.");
    if (mon < 1 || mon % 1) return no("Enter the months as a whole number, such as 1 or 12.");
    if (v.all && v.all < f) return no("Check the total flats: you own more than that.");
    var L = G.regLimit("services", v.state), lim = L.limit, turn = v.turn || 0, est = false;
    if (!turn && v.all) { turn = r2(c * v.all * 12); est = true; }
    var whole = r2(r2(c * K.rate / 100) * f), extra = c > K.flat ? r2(r2((c - K.flat) * K.rate / 100) * f) : 0, big = turn > lim;
    var state = v.who === "firm" ? "firm" : c <= K.flat ? "free" : v.reg === "no" ? (big ? "mustreg" : turn ? "small" : "noreg")
      : !turn ? "ask" : big ? "due" : v.reg === "yes" ? "chose" : "small";
    var sure = state !== "firm" && state !== "ask" && state !== "chose", due = sure ? (state === "due" ? whole : 0) : null;
    var over = sure ? Math.max(0, r2(gst - due)) : 0; if (over <= K.tol) over = 0;
    var onExtra = state === "due" && gst > 0 && Math.abs(gst - extra) <= K.tol + 0.005, back = r2(over * mon), base = r2(c * f);
    n = { state: state, due: due, dueIf: c > K.flat && state !== "firm" ? whole : 0, extra: extra, over: over, back: back, limit: lim, turn: turn || null, est: est, onExtra: onExtra, draft: "" };

    var lk = T.lakh(lim), fl = T.money(K.flat), verdict, sub, notes = [], steps = [];
    if (state === "firm") {
      verdict = "The " + fl + " rule <em>does not cover this bill</em>";
      sub = "It is for a society billing its own members. A builder or company that is registered can charge GST. Ask for its GST number and rate.";
    } else if (state === "ask") {
      verdict = "GST is due <em>only if</em> the society earns more than " + lk + " a year";
      sub = "Then it is " + m(whole) + " a month. If it earns " + lk + " or less, there is none. Ask the committee, or add the total flats for a guess.";
    } else if (state === "chose") {
      verdict = "<em>Ask the society</em> why it charges GST";
      sub = "It earns " + lk + " or less a year, so the circular says no GST is needed. If it chose to register, it may have to charge " + m(whole) + ".";
    } else if (state === "due") {
      verdict = "GST is due: <em>" + m(whole) + "</em> a month";
      sub = K.rate + "% of the whole " + m(base) + ", as the tax department’s circular says." + (over ? " You were charged " + m(over) + " more." : "");
    } else {
      verdict = gst > K.tol ? "<em>No GST</em> should be on this bill" : "<em>No GST</em> is due";
      sub = state === "free" ? "Your charge is " + fl + " or less for each flat." : state === "small" ? "The society earns " + lk + " or less a year." :
        state === "mustreg" ? "The society is not registered, so it cannot add GST. But it earns more than " + lk + " and should register." : "A society that is not registered cannot add GST.";
    }

    var rows = [["Maintenance" + (f > 1 ? " for " + f + " flats" : ""), m(base)]];
    if (due !== null) rows.push(["GST that should be on the bill", m(due)], ["Right total a month", m(r2(base + due))]);
    else if (n.dueIf) rows.push(["GST if it is due", m(whole)]);
    if (gst) rows.push(["GST on your bill", m(gst)]);
    if (over) rows.push(["Charged too much a month", m(over)]);
    if (over && mon > 1) rows.push(["For " + mon + " months", m(back)]);
    if (turn && state !== "free" && state !== "firm") rows.push([est ? "Society’s yearly collection, a guess" : "Society’s yearly collection", T.money(turn)], ["Turnover limit", T.money(lim)]);

    if (f > 1 && state !== "firm") notes.push("Each flat is checked on its own: " + m(c) + " a flat, not " + m(base) + " in all.");
    if (est && state !== "free" && state !== "firm") notes.push("We guessed the yearly collection as " + m(c) + " × " + v.all + " flats × 12. The society may have other income, or charge other flats a different amount. Ask for the real figure.");
    if (state === "due" || state === "ask" || state === "chose") notes.push("If GST were only on the part above " + fl + ", it would be " + m(extra) + " a month. Some people read the rule that way and it has been disputed. The circular says the whole amount.");
    if (onExtra) notes.push("Your society seems to charge GST only on the part above " + fl + ". The circular asks for " + m(whole) + ", so the society could be asked for the rest later. Ask what advice it took.");
    else if (state === "due" && gst && gst < whole - K.tol) notes.push("Your bill has less GST than the circular’s way gives. There is nothing for you to ask back.");
    if (state === "due" && v.reg !== "yes") notes.push("Look for a GST number on the bill. A society that is not registered cannot add GST, even when it should have registered.");
    if (state === "mustreg") notes.push("Once it registers, GST on your bill would be " + m(whole) + " a month.");
    if (L.grp === "ne4" && state !== "free" && state !== "firm") notes.push("The circular speaks of ₹20 lakh. The law’s limit for services in your state is " + lk + ", so we used that. Check it with the state GST office.");

    if (over) steps.push("Send the note to the committee and ask for a corrected bill.");
    if (state === "ask" || state === "chose") steps.push("Ask the committee for last year’s and this year’s turnover, and the GST number.");
    if (state === "firm") steps.push("Ask for a tax invoice with the GST number, rate and working.");
    if (state === "due" && !over) steps.push("Ask if the society claims credit for the GST it pays on repairs and equipment. That can lower your charge.");
    if (state === "mustreg") steps.push("Tell the committee it should speak to a GST professional soon.");
    if (!steps.length) steps.push("Check again if the monthly charge goes above " + fl + ".");

    var html = "";
    if (over || !sure || onExtra || state === "mustreg") {
      var d = ["To: The Secretary, [name of society]", "Flat: [flat number]", "", "Subject: GST on monthly maintenance", "",
        "My maintenance is " + m(c) + " a month" + (f > 1 ? " for each of my " + f + " flats" : "") + (gst ? ". GST of " + m(gst) + " a month was added." : ".")];
      if (state === "firm") d.push("Please send me your GST number, the rate you use and how the GST was worked out.");
      else {
        if (over) d.push((state === "free" ? "This is not more than " + fl + " a month for each flat. The tax department’s Circular 109/28/2019-GST says there is no GST in that case, and that each flat is checked separately."
          : state === "small" ? "I understand the society’s turnover is not more than " + lk + " a year. Circular 109/28/2019-GST says GST is not needed in that case, even when the charge is above " + fl + "."
          : state === "due" ? "At " + K.rate + "% the GST on this charge should be " + m(whole) + " a month."
          : "I understand the society is not registered for GST. Only a registered body can collect it."),
          "Please correct the bill and return or adjust " + m(back) + (mon > 1 ? " for " + mon + " months." : "."));
        if (state === "mustreg") d.push("I understand the society’s turnover is above " + lk + " a year. Please check with a GST professional if it must register.");
        if (onExtra) d.push("This looks like " + K.rate + "% of only the part above " + fl + ". Circular 109/28/2019-GST says the whole amount is taxed. Please tell members what advice the society has taken, and if more may be asked later.");
        d.push("Please also share the society’s turnover for last year and this year, its GST number if it has one, and how GST is worked out for each flat.");
      }
      d.push("", "Please reply by [date].", "", "[Your name]");
      n.draft = d.join("\n");
      html = '<h3>A note to the ' + (state === "firm" ? "company" : "committee") + '</h3><p>Fill the blanks and keep only what is true.</p><textarea id="sg-draft" class="sg-m" readonly aria-label="A note you can send">' +
        TB.esc(state === "firm" ? (n.draft = n.draft.replace("The Secretary, [name of society]", "[name of company]")) : n.draft) + '</textarea><p><button type="button" class="btn ghost small" data-copy-from="sg-draft">Copy</button></p>';
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, html: html,
      next: '<p><b>What to do</b></p><ul class="sg-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

/* Refund adjusted against an old demand (tools/refund_setoff.py): section 438 of the Income-tax Act, 2025 (old 245),
   as amended by the Finance Act, 2026. The set-off is the amount given, else the smaller of refund and demand; what is
   left of each follows. The route, the evidence and the reply draft depend on what the person knows of the demand.
   The reply period is only the days written in the intimation: the Act gives none. No figure is typed here. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, SLUG = "refund-adjusted-against-demand";
  var MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function iso(s) { return /^\d{4}-\d{2}-\d{2}$/.test(String(s || "")) ? s : ""; }
  function words(d) { var p = d.split("-"); return +p[2] + " " + MN[+p[1] - 1] + " " + p[0]; }
  function plus(d, n) { var t = new Date(Date.parse(d + "T00:00:00Z") + n * 864e5); return t.toISOString().slice(0, 10); }
  function ul(a) { return "<ul class=\"rs-l\">" + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; }

  var ROUTE = {
    "right": ["Agree: the set-off settles the old demand", "The demand is right, so agreeing lets the refund pay it."],
    paid: ["Disagree: the demand was already paid", "Disagree in full (or in part, if you paid part), with the challan details."],
    appeal: ["Disagree in part: the demand is in appeal", "Say the appeal is pending and ask that the disputed amount not be set off. Whether it waits is the officer’s discretion."],
    wrong: ["Disagree, and ask to rectify the old demand", "Disagree with the reason, and fix the old year by a rectification request under section 154 of the 1961 Act (section 287 for tax year 2026-27 onward)."],
    unknown: ["Find out what the demand is before you reply", "Open the demand on the e-filing portal and read the order or intimation behind it. Then agree or disagree."]
  };
  var PROOF = {
    "right": ["The intimation proposing the set-off", "The order or intimation that raised the old demand"],
    paid: ["The challan for the payment: BSR code, date, challan serial number and amount", "Form 26AS or AIS showing the payment against the right year",
      "Any earlier order that reduced or cleared the demand"],
    appeal: ["The appeal’s filing acknowledgement and its date", "The order appealed against", "Any stay or instalment order, if you have one",
      "Proof of any part already paid"],
    wrong: ["The return and intimation of the old year", "Form 26AS or AIS for that year, showing the TDS or tax paid that was missed",
      "Challans for self-assessment or advance tax of that year", "A rectification request acknowledgement, if filed"],
    unknown: ["The intimation proposing the set-off, with the demand reference number", "Your returns and intimations for the year named",
      "Form 26AS or AIS for that year"]
  };

  function calc(v) {
    if (!v._given.refund || !v._given.demand)
      return { empty: true, emptySub: "Enter the refund and the old demand, then pick what you know about it." };
    var st = v.status;
    if (!ROUTE[st]) return { verdict: "Pick what you know about the old demand", sub: "Choose “I don’t know what it is” if you are not sure." };
    var refund = v.refund, demand = v.demand, done = v.stage === "done";
    var set = v._given.setoff ? v.setoff : Math.min(refund, demand);
    if (set > refund) return { verdict: "Check the amount set off", sub: "The amount set off can’t be more than the refund." };
    var left = refund - set, owe = Math.max(0, demand - set), back = (st === "paid" || st === "wrong") ? set : 0;
    var yr = String(v.demyear || "").trim(), drn = String(v.drn || "").trim();
    var today = v._today || TB.todayIST(), di = iso(v.intim), days = v._given.days ? v.days : 0;
    var due = di && days > 0 && days === Math.floor(days) ? plus(di, days) : "", dl = due ? Math.round((Date.parse(due) - Date.parse(today)) / 864e5) : null;

    var o = { n: { setoff: set, left: left, owe: owe, back: back, due: due, days: dl } };
    o.verdict = ROUTE[st][0];
    o.sub = ROUTE[st][1];
    o.rows = [["Refund due to you", refund], ["Old demand named", demand], ["Set off", set], ["Refund " + (done ? "paid to you" : "left to pay you"), left]];
    if (owe) o.rows.push(["Demand left after the set-off", owe]);
    if (back) o.rows.push(["Due back to you if the demand goes", back]);

    var h = "";
    if (due) h += "<p><b>Reply by " + esc(words(due)) + "</b> (" + (dl < 0 ? "passed " + (-dl) + " day" + (dl === -1 ? "" : "s") + " ago: reply now and ask that it be considered" : dl === 0 ? "today" : dl + " day" + (dl === 1 ? "" : "s") + " left") + "), from the " + days + " days in your intimation.</p>";
    else h += "<p><b>Reply period:</b> read it on the intimation; the Act gives no fixed number of days. If you don’t respond, the portal says the demand is confirmed and adjusted against your refund.</p>";
    if (done) h += "<p>The refund has already been cut. You can still respond to the outstanding demand; if the old demand is wrong and goes, the amount set off is due back to you.</p>";
    if (st === "right" && owe) h += "<p>The refund doesn’t cover all of it: " + M(owe) + " is still payable, and interest can run on it.</p>";
    if (v.rect && (st === "wrong" || st === "paid")) h += "<p>Your rectification request is filed: quote its acknowledgement number in the reply.</p>";
    h += "<p><b>Evidence to gather</b></p>" + ul(PROOF[st].map(esc));

    var yrw = yr ? "tax year " + yr : "the earlier year";
    var ask = {
      "right": "I agree with the demand. Please adjust it against my refund and pay me the balance, if any.",
      paid: "I disagree with the demand: it was already paid. The challan details are attached. Please update the demand and release the refund in full.",
      appeal: "I disagree with the set-off of the disputed amount: an appeal against the order raising this demand is pending (acknowledgement attached). I request that the disputed amount not be set off while the appeal is pending.",
      wrong: "I disagree with the demand: it arises from a mistake apparent from the record (for example TDS or tax paid not credited). I request rectification of the demand" + (v.rect ? ", for which a request is already filed (acknowledgement attached)," : "") + " and release of the refund in full.",
      unknown: "I have not been able to trace the order behind this demand. Please provide a copy of the order or intimation that raised it, and do not set off the refund until I can respond."
    }[st];
    var msg = "Subject: Response to the proposed adjustment of refund against outstanding demand" + (drn ? " (demand reference " + drn + ")" : "") + "\n\n" +
      "This is about the intimation" + (di ? " dated " + words(di) : "") + " proposing to set off my refund of " + M(refund) + " against a demand of " + M(demand) + " for " + yrw + ".\n\n" +
      ask + "\n\nDocuments attached:\n" + PROOF[st].map(function (x) { return "- " + x; }).join("\n") + "\n\nName:\nPAN:\nDate:";
    h += "<p><b>Reply draft</b> (edit it; on the portal, choose the matching option and paste the reason)</p><textarea id=\"rs-msg\" class=\"rs-m\" readonly>" + esc(msg) + "</textarea>" +
      "<p><button type=\"button\" class=\"btn ghost small\" data-copy-from=\"rs-msg\">Copy the reply</button></p>";
    o.html = h;

    var nx = ["On the e-filing portal: Pending Actions, then Response to Outstanding Demand. Agree, or disagree in full or in part with a reason."];
    if (st === "wrong" || st === "paid") nx.push("Fix the old year: a <a href=\"" + TB.base + "rectification-request/\">rectification request</a> under section 154 of the 1961 Act (section 287 for tax year 2026-27 onward).");
    if (st === "appeal") nx.push("Check the appeal’s dates and fee on the <a href=\"" + TB.base + "appeal-deadline-and-fee-calculator/\">appeal deadline calculator</a>.");
    if (owe && st !== "wrong" && st !== "paid") nx.push("Work out interest on what is left with the <a href=\"" + TB.base + "tax-demand-interest-calculator/\">demand interest calculator</a>.");
    nx.push("Check the year of the refund on the <a href=\"" + TB.base + "intimation-143-1-checker/\">intimation checker</a>.");
    o.next = "<div class=\"nx\"><p><b>Next steps</b></p>" + ul(nx) + "</div>";
    o.notes = ["Information, not advice. Section 438 of the Income-tax Act, 2025 (old 245), as amended by the Finance Act, 2026; the routes follow the e-filing portal’s outstanding demand guidance.",
      "The amount set off is what you entered, or the smaller of the refund and the demand."];
    o.share = "My refund was set off against an old demand: I checked my route and reply.";
    o.csv = [["Item", "Amount"]].concat(o.rows);
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

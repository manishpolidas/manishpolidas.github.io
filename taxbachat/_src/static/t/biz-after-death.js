/* A family business after a death (tools/business_after_death.py). Income-tax Act, 2025, section 302: the legal heir answers for the person's tax
   up to what the estate can meet (4), and personally only up to the value of assets parted with while tax is unpaid (5), (6). Section 312: an
   executor. Return and TDS dates come from the page data (tools/tax_calendar.py). Every sentence is fixed text; only amounts and dates vary. */
(function () {
  var T = TB.T, SLUG = "dead-proprietor-business-tax-duties";
  var M = function (n) { return T.money(Math.round(n)); };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var ok = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var fmt = function (s) { var p = s.split("-"); return +p[2] + " " + MON[+p[1] - 1] + " " + p[0]; };
  var yn = function (y) { return y + "-" + String(y + 1).slice(2); };
  var given = function (v, k) { return v[k] !== "" && v[k] != null && (!v._given || !!v._given[k]); };

  function by(D, y, aud) {
    var d = (D.dates || {})[y];
    if (!d) return y < 2025 ? "The usual dates have passed. Ask a chartered accountant what can still be filed" : "See the tax calendar for that year";
    var s = aud === "yes" ? fmt(d.a) : aud === "no" ? fmt(d.n) : fmt(d.n) + ", or " + fmt(d.a) + " if an audit is needed";
    return s + ". Late return: up to " + fmt(d.late);
  }

  function calc(v) {
    var D = T.data() || {}, none = { cap: -1, short: 0, own: 0, y: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    if (!v.dod) return no("Enter the date they passed away. The rest can wait.");
    if (!ok(v.dod)) return no("Check the date.");
    var est = Math.max(0, +v.est || 0), owe = Math.max(0, +v.owe || 0), sold = Math.max(0, +v.sold || 0), hasE = given(v, "est");
    if (hasE && sold > est) return no("Enter a value for everything they left that includes the " + M(sold) + " already sold, pledged or given away.");
    var y = +v.dod.slice(0, 4), m = +v.dod.slice(5, 7); if (m < 4) y--;
    var day = fmt(v.dod), aud = v.aud || "ns", bz = v.bz || "ns", prev = v.prev || "ns";
    var cap = hasE ? Math.min(owe, est) : owe, short = owe - cap, own = Math.min(owe, sold);

    var verdict = owe && hasE ? (short ? "At most <em>" + M(cap) + "</em> of the " + M(owe) + " owed can be asked for" : "The <em>" + M(owe) + "</em> owed can be paid from what they left")
      : owe ? "Up to <em>" + M(owe) + "</em>, and only as far as what they left can pay"
      : "The limit is <em>" + (hasE ? M(est) : "what they left") + "</em>";
    var sub = own ? "Tax is paid from what they left. But because " + M(sold) + " was parted with while tax was unpaid, up to " + M(own) + " could be asked of you personally." + (short ? " You are not asked to cover the rest." : "")
      : sold ? "Tax is paid from what they left. If any tax was unpaid when the " + M(sold) + " was parted with, you could be asked for it personally, up to that value."
      : "Tax they owed is paid from what they left, not from your own money." + (short ? " The other " + M(short) + " is more than the estate can meet, and the Act does not ask you to cover it." : "");

    var heir = "The legal heir, for them", rows = [];
    if (prev !== "yes") rows.push(["Their return for " + yn(y - 1) + (prev === "ns" ? ", if it was not filed" : ""), heir, by(D, y - 1, aud)]);
    rows.push(["Their final return, " + yn(y) + ": income from 1 April " + y + " to " + day, heir, by(D, y, aud)]);
    if (bz === "me") rows.push(["Business income after " + day, "You, in your own return", by(D, y, aud === "yes" ? "ns" : aud)]);
    else if (bz === "exe") rows.push(["Business income after " + day, "The executor, in the estate’s return", by(D, y, aud === "yes" ? "ns" : aud)]);
    else if (bz === "ns") rows.push(["Any business income after " + day, "Whoever carries it on, or the executor", "With their own return for the year"]);
    else rows.push(["Money that comes in after the business has stopped", "Whoever receives it", "With their own return for the year it comes in"]);
    if (v.tds !== "no") {
      var q = Math.floor(((m + 8) % 12) / 3);
      rows.push(["TDS statement for the quarter" + (v.tds === "yes" ? "" : ", if TDS was deducted"), "Whoever looks after the business",
        y === 2026 && D.tdsq ? fmt(D.tdsq[q]) : "See the tax calendar for that quarter"]);
    }

    var steps = ["Keep several copies of the death certificate, their PAN card and proof that you are the legal heir.",
      "Register as their legal heir on the e-filing portal, from your own account. You need this before you can file for them.",
      "Check the portal for open demands and notices, and note any reply dates.",
      "Close their books at " + day + ": stock, cash, dues to collect and bills to pay. " + (bz === "me" ? "Start fresh books in your own name from the next day." : "Keep later income separate.")];
    if (short) steps.push("What they left may not cover everything owed. Speak to a chartered accountant or lawyer before you pay anyone or share anything out.");
    else if (owe) steps.push("Set aside money for the " + M(owe) + " owed before anything is shared out.");
    else steps.push("Find out what tax is owed before anything is shared out.");
    if (bz === "me") steps.push("Plan advance tax on the business income that is now yours.");
    if (bz === "stop") steps.push("Ask a chartered accountant about telling the Assessing Officer. The Act gives fifteen days from the closure (section 320, old 176), but does not say how this works when a business stops because of a death.");
    steps.push("File their return, and keep a copy with the papers.");

    var notes = ["A return is needed when their income is above the basic exemption, or to carry a business loss forward. It is also how to claim a refund."];
    if (!hasE && owe) notes.push("Add a rough value for what they left to see whether it covers the tax.");
    if (y < 2026 || prev !== "yes") notes.push("Returns and cases for years up to 2025-26 follow the 1961 Act.");
    if (aud === "ns") notes.push("Two dates are shown because it is not known yet whether the accounts need an audit.");

    var L = function (s, t) { return '<li><a href="' + TB.base + s + '/">' + t + "</a></li>"; };
    return {
      verdict: verdict, sub: sub,
      table: { head: ["What", "Who", "By when"], rows: rows.map(function (r) { return { cells: r }; }) },
      html: '<h3>Your steps, one at a time</h3><ol class="bd-l"><li>' + steps.join("</li><li>") + "</li></ol>",
      notes: notes,
      next: '<p><b>When you are ready</b></p><ul class="bd-l">' + L("tax-after-a-death", "The final return, step by step")
        + (bz === "me" ? L("advance-tax-calculator", "Advance tax on your new income") : bz === "stop" ? L("closed-business-receipts-tax-calculator", "Money received after closing") : "")
        + L("notice-explainer", "What a tax notice means") + "</ul>",
      n: { cap: owe || hasE ? cap : -1, short: short, own: own, y: y, rows: rows.length },
      text: T.strip(verdict) + ". " + sub,
      csv: [["What", "Who", "By when"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

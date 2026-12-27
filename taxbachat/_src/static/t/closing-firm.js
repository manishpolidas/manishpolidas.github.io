/* Closing a firm or business: checklist (tools/closing_firm.py). Income-tax Act, 2025: section 320(3) notice within fifteen days; 322(1) liquidator
   within thirty days; 313 succession; 321, 323, 327 to 331 who stays liable. Return and TDS dates come from the page data (tools/tax_calendar.py).
   Every sentence is fixed text; only dates vary. */
(function () {
  var T = TB.T, SLUG = "closing-a-firm-tax-checklist", NOTICE = 15, LIQ = 30;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var ok = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var fmt = function (s) { var p = s.split("-"); return +p[2] + " " + MON[+p[1] - 1] + " " + p[0]; };
  var add = function (s, n) { var p = s.split("-"); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2] + n)).toISOString().slice(0, 10); };
  var yn = function (y) { return y + "-" + String(y + 1).slice(2); };
  var FITS = { prop: ["stop", "hand"], firm: ["stop", "diss", "hand", "part"], llp: ["stop", "diss", "wind", "hand", "part"], aop: ["stop", "diss", "hand"], co: ["stop", "wind", "hand"] };
  var NAME = { prop: "The owner", firm: "The firm", llp: "The partnership", aop: "The association", co: "The company" };
  var LIABLE = {
    prop: "You stay answerable for the tax of every year you ran it.",
    firm: "Every partner at the closing date is jointly and severally liable, so any one can be asked for the whole amount.",
    llp: "Every partner at the closing date is jointly and severally liable. In liquidation, there is a defence for a partner who was not at fault.",
    aop: "Every member at the closing date is jointly and severally liable, so any one can be asked for the whole amount.",
    co: "The company owes the tax. If it is a private company and the tax cannot be recovered, its directors of that year can be asked."
  };

  function by(D, y, aud) {
    var d = (D.dates || {})[y];
    if (!d) return y < 2025 ? "The usual dates have passed. Ask a chartered accountant" : "See the tax calendar for that year";
    return (aud === "yes" ? fmt(d.a) : aud === "no" ? fmt(d.n) : fmt(d.n) + ", or " + fmt(d.a) + " if an audit is needed") + ". Late return: up to " + fmt(d.late);
  }

  function calc(v) {
    var D = T.data() || {}, none = { notice: "", liq: "", y: 0, rows: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var ent = v.ent, why = v.why || "stop";
    if (!FITS[ent]) return no("Choose who ran the business.");
    if (FITS[ent].indexOf(why) < 0) return no("Choose what happened again: that option does not fit this kind of business.");
    if (!v.cdate) return no("Enter the date it happened.");
    if (!ok(v.cdate)) return no("Check the date it happened.");
    var coWind = ent === "co" && why === "wind";
    if (coWind && v.ldate && !ok(v.ldate)) return no("Check the date the liquidator was appointed.");
    var y = +v.cdate.slice(0, 4), m = +v.cdate.slice(5, 7); if (m < 4) y--;
    var day = fmt(v.cdate), closed = why === "stop" || why === "diss" || why === "wind", partners = ent === "firm" || ent === "llp";
    var aud = ent === "co" ? "yes" : v.aud || "ns";
    var notice = closed ? add(v.cdate, NOTICE) : "", liq = coWind && v.ldate ? add(v.ldate, LIQ) : "";
    var rows = [], steps = [], notes = [];

    if (closed) rows.push(["Tell the Assessing Officer the business has stopped", coWind ? "The company or its liquidator" : NAME[ent], fmt(notice)]);
    if (coWind) {
      rows.push(["Tell the Assessing Officer of the liquidator’s appointment", "The liquidator", liq ? fmt(liq) : "Within 30 days of the appointment"]);
      rows.push(["Officer says how much to set aside for tax", "The Assessing Officer", "Within three months of getting that notice"]);
    }
    if (v.tds !== "no") {
      var q = Math.floor(((m + 8) % 12) / 3);
      rows.push(["TDS statement for the quarter" + (v.tds === "yes" ? "" : ", if TDS was deducted"), NAME[ent], y === 2026 && D.tdsq ? fmt(D.tdsq[q]) : "See the tax calendar for that quarter"]);
    }
    rows.push([why === "hand" ? "Old owner’s return for " + yn(y) + ", with business income up to " + day : "Return for " + yn(y) + (closed ? ", with business income up to " + day : ""),
      why === "hand" ? "The old owner" : NAME[ent], by(D, y, aud)]);
    if (why === "hand") rows.push(["New owner’s return, with business income after " + day, "The new owner", "With their own return for the year"]);
    if (partners) rows.push(["Each partner’s own return for " + yn(y), "The partners", by(D, y, aud)]);

    if (closed) {
      steps.push("Send the closure notice by " + fmt(notice) + ", and keep proof.");
      if (coWind) steps.push("Do not part with company assets until the officer has named the amount and it is set aside. Tax, some secured creditors and approved winding-up costs are exceptions.");
      steps.push("Close the books at " + day + ": stock, assets, dues to collect and bills to pay.");
      if (ent !== "prop") steps.push("Settle or set aside the tax before money and assets are shared out.");
      if (partners && why === "diss") steps.push("Keep the partnership deed and the dissolution deed. Write down who will file, reply to notices and hold the books.");
      if (partners || ent === "aop") steps.push("Agree in writing how later tax bills will be shared. The department can still ask any one of you.");
      steps.push("Keep the portal login, email and mobile number working for later notices.");
      steps.push("Note any dues still to come in. They may be taxed in the year they are received.");
      notes.push("The officer may choose to tax the income up to " + day + " straight away, in the same year, and may give as little as seven days to file.");
    } else if (why === "hand") {
      steps.push("Fix the date of the change in a written agreement.", "Close the old owner’s books at " + day + ", and start the new owner’s from the next day.",
        "New owner: ask for proof that tax is paid for " + yn(y - 1) + " and " + yn(y) + ". If it cannot be recovered from the old owner, you can be asked for it.",
        "Use the new owner’s own PAN from the next day.");
      notes.push("As we read it, the fifteen-day closure notice is for a business that stops, not one that someone carries on. Confirm this if part of the business stopped.",
        "Any gain on the transfer is taxed too. This page does not work it out.");
    } else {
      steps.push("Sign the revised partnership deed, with each partner’s share.", "File a certified copy of the revised deed with the return for " + yn(y) + ".",
        "Partner leaving: get written terms on past tax. A partner during the year stays liable for that year’s tax, along with the firm.");
      notes.push("The firm is taxed as it stands when the assessment is made. It is not treated as closed while at least one old partner continues.",
        "The share of a past loss that belongs to a partner who has left generally cannot be carried forward by the firm.");
      notes.push("If the partnership ended because a partner died, choose “dissolved” if the business stopped, or “someone else took it over” if it runs on.");
    }
    if (v.op === "yes") steps.push("Reply to the open notice by its own date. The case goes on after the change.");
    else if (v.op !== "no") steps.push("Check the e-filing portal for open notices and demands.");
    if (coWind) notes.push("The Insolvency and Bankruptcy Code, 2016 comes first where it applies.");
    if (y < 2026) notes.push("This falls in a year up to 2025-26, so the 1961 Act and its procedure apply. The rules are similar, but confirm them for your year.");
    if (coWind && v.ldate && v.ldate < v.cdate) notes.push("The liquidator was appointed before the business stopped, so their notice may be due first.");

    var verdict = coWind && liq && liq < notice ? "First notice due by <em>" + fmt(liq) + "</em>"
      : closed ? "Tell the Assessing Officer by <em>" + fmt(notice) + "</em>"
      : why === "hand" ? "The tax splits at <em>" + day + "</em>" : "The business <em>carries on</em>: no closure notice";
    var sub = why === "hand" ? "The old owner is taxed on income up to that day, and the new owner after it."
      : why === "part" ? "Anyone who was a partner during " + yn(y) + " can be asked for the whole of that year’s tax."
      : coWind ? "The liquidator can be personally liable if a notice is missed or assets are parted with too early." : LIABLE[ent];
    var L = function (s, t) { return '<li><a href="' + TB.base + s + '/">' + t + "</a></li>"; };
    return {
      verdict: verdict, sub: sub,
      table: { head: ["What", "Who", "By when"], rows: rows.map(function (r) { return { cells: r }; }) },
      html: '<h3>Checklist</h3><ol class="cf-l"><li>' + steps.join("</li><li>") + "</li></ol>",
      notes: notes,
      next: '<p><b>Next steps</b></p><ul class="cf-l">' + (closed ? L("closed-business-receipts-tax-calculator", "Is money received after closing taxed?") : "")
        + (partners ? L("partner-exit-capital-gain-calculator", "Tax when a partner takes money or assets out") : "")
        + L("business-asset-sale-calculator", "Tax on selling business assets") + "</ul>",
      n: { notice: notice, liq: liq, y: y, rows: rows.length },
      text: T.strip(verdict) + ". " + sub,
      csv: [["What", "Who", "By when"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function () {   // offer only what can happen to the kind of business chosen
      var e = document.getElementById("ent"), s = document.getElementById("why"), f = e && FITS[e.value];
      if (s) Array.prototype.forEach.call(s.options, function (o) { o.hidden = o.disabled = !!f && f.indexOf(o.value) < 0 && !o.selected; });
    }
  });
})();

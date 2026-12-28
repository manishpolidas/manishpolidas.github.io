/* Missing TDS chaser: likely cause, three letters that step up, an evidence list and .ics follow-ups for TDS that was
   cut but is not in Form 26AS / AIS. Labels and certificate forms come from tools/missing_tds.py through TB.T.data().
   No network calls; inputs are not saved (data-nosave); typed names are escaped. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var R = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
  var QN = { q1: "April to June", q2: "July to September", q3: "October to December", q4: "January to March" };
  function addDays(iso, k) {
    var p = iso.split("-"), d = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2] + k));
    return d.toISOString().slice(0, 10);
  }
  function words(iso) {
    var p = iso.split("-"), M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    return +p[2] + " " + M[+p[1] - 1] + " " + p[0];
  }

  // ---- round 96: the first question. Every answer but "miss" is another page's job: say why, and link to it.
  var HELP = {
    year: ["The TDS is <em>in another year</em>", "The credit usually goes in the return of the year the income is taxed, which may not be the year it was cut.",
      "tds-credit-year-mismatch-helper", "See which year’s return takes it"],
    name: ["The credit belongs with <em>whoever owes tax on the income</em>", "You can tell the deductor in writing whose income it is, so the TDS is reported in that person’s name.",
      "tds-credit-in-other-name-helper", "Split the credit and write the declaration"],
    alien: ["It may <em>not be your entry</em>", "Someone may have quoted your PAN by mistake. Check what it is before you claim the TDS or ignore the income.",
      "strange-entry-on-my-pan", "Sort out the entry"],
    many: ["Match <em>everything first</em>", "Put your TDS certificates next to Form 26AS and the AIS. Then chase only what is really missing.",
      "tds-reconciliation", "Match all your TDS"]
  };
  var WRITE = { emp: "Your employer’s payroll or HR team", bank: "Your branch or the bank’s customer care", client: "The client’s accounts team",
    tenant: "Your tenant", buyer: "The buyer", other: "Whoever cut the TDS" };
  // ---- end round 96

  var cfg = {
    calc: function (v) {
      var amt = +v.amt > 0 ? +v.amt : 0, shown = +v.shown > 0 ? +v.shown : 0, H = HELP[v.sym];
      if (H) return { n: { cause: v.sym }, verdict: H[0], sub: H[1], share: H[0].replace(/<[^>]+>/g, "") + ".",
        next: '<p class="nx"><b>Next:</b> <a href="' + TB.base + H[2] + '/">' + H[3] + "</a></p>" };
      if (!amt) return { empty: true, emptySub: v.sym === "miss" ? "Enter the TDS they cut." : "Choose what you see in Form 26AS or the AIS." };
      var gap = Math.max(0, amt - shown), who = v.who || "other";
      var n = { gap: gap, cause: "" };
      if (!gap) {
        n.cause = "none";
        return { n: n, verdict: "Nothing missing", sub: "Form 26AS or the AIS shows at least the " + R(amt) + " they cut.",
          rows: [["TDS cut", R(amt)], ["Shown", R(shown)]] };
      }
      // Likely cause, most likely first.
      var causes = [];
      if (v.pan === "no") { n.cause = "pan"; causes.push("They did not have your correct PAN, so the TDS was reported under another PAN or none. Send them your PAN and ask them to correct the statement."); }
      if (v.age === "lt2") { n.cause = n.cause || "early"; causes.push("The quarter ended recently: their TDS statement for " + QN[v.q] + " may not be filed or processed yet. Check again in a few weeks before chasing hard."); }
      if (shown) { n.cause = n.cause || "part"; causes.push("Part of it shows (" + R(shown) + "): they may have reported a smaller amount, put part under another quarter or year, or paid only part."); }
      if (v.pan === "ns") causes.push("Check that they quoted your PAN correctly: it is the most common cause.");
      if (who === "tenant" || who === "buyer") causes.push("Individuals paying rent or buying property often pay the TDS but forget the challan-cum-statement, or quote the wrong PAN or year in it.");
      causes.push("They cut the tax but have not paid it to the government or not filed the statement. This is what the letters below chase.");
      n.cause = n.cause || "notpaid";

      var ev = [], have = 0;
      D.evid.forEach(function (e) { var on = v[e[0]] === "1" || v[e[0]] === true; if (on) have++; ev.push((on ? "Have: " : "Get: ") + e[1]); });
      n.evidence = have;
      var old = v.yr === "2025-26", certs = old ? D.certOld : D.cert, cert = certs[who] || certs.other;

      var dn = String(v.dname || "").trim() || "Sir / Madam", me = String(v.you || "").trim() || "[your name]";
      var tan = String(v.tan || "").trim();
      var ref = "TDS of " + R(amt) + " deducted from my " + ({ emp: "salary", bank: "interest", client: "fees", tenant: "rent", buyer: "sale price" }[who] || "payment") +
        " in " + QN[v.q] + " of tax year " + v.yr + (tan ? " (your TAN " + tan + ")" : "");
      var showLine = shown ? "Form 26AS and the AIS show only " + R(shown) + " of it." : "It does not appear in my Form 26AS or AIS.";
      var L1 = "Dear " + dn + ",\n\nSubject: " + ref + "\n\n" + showLine + " Could you please check that it has been paid to the government and included in your TDS statement for that quarter under my PAN, and send me " + cert + "?\n\nThank you,\n" + me;
      var L2 = "Dear " + dn + ",\n\nSubject: Reminder: " + ref + "\n\nI wrote on this earlier. " + showLine + " Until your statement is filed or corrected I cannot get credit for this tax in my return. I attach proof that the tax was deducted. Please file or correct the statement under my PAN and confirm the date.\n\nThank you,\n" + me;
      var L3 = "Dear " + dn + ",\n\nSubject: Final request: " + ref + "\n\nI have written twice without a fix. Tax deducted and paid to the government is tax paid on my behalf (" + (old ? "section 199 of the Income-tax Act, 1961), and section 205" : "section 390(5) of the Income-tax Act, 2025), and section 401") + " bars a demand on me for tax deducted from my income. If the statement is not filed or corrected within 15 days, I will raise the matter with the Income Tax Department through the e-filing portal, with my proof that you deducted the tax.\n\nRegards,\n" + me;

      var start = /^\d{4}-\d{2}-\d{2}$/.test(v.start || "") ? v.start : TB.todayIST();
      var d2 = addDays(start, 15), d3 = addDays(start, 30);
      n.d2 = d2; n.d3 = d3;
      var who2 = esc(String(v.dname || "").trim() || "the deductor");
      var ev2 = { iso: d2, slug: "missing-tds-chaser", name: "send TDS reminder (letter 2) to " + String(v.dname || "the deductor").trim(), line: "Check Form 26AS first; if the TDS still is not there, send letter 2." };
      var ev3 = { iso: d3, slug: "missing-tds-chaser", name: "send final TDS letter (letter 3) to " + String(v.dname || "the deductor").trim(), line: "Check Form 26AS first; if the TDS still is not there, send letter 3 and raise a grievance on the e-filing portal." };

      var o = { n: n };
      o.verdict = "<em>" + R(gap) + "</em> of TDS is missing";
      o.sub = "Most likely: " + { pan: "your PAN was missing or wrong", early: "their statement for the quarter is not filed yet", part: "part of it was reported or paid", notpaid: "it was not paid or not reported" }[n.cause] + ". Start with letter 1.";
      o.rows = [["TDS cut", R(amt)], ["Shown in Form 26AS / AIS", R(shown)], ["Missing", R(gap)], ["Certificate to ask for", cert],
        ["Letter 2 on", words(d2)], ["Letter 3 on", words(d3)]];
      // round 96: only when the first question was answered, so an older link shows the rows it always did
      if (v.sym === "miss") {
        o.rows.unshift(["Write to", WRITE[who] || WRITE.other]);
        if (D.due && v.yr === D.due[0] && TB.todayIST() <= D.due[1]) o.rows.splice(1, 0, ["Try to get it fixed before", D.due[2]]);
      }
      var ul = function (a) { return '<ul class="mt-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
      var box = function (id, title, txt) {
        return "<p><b>" + title + "</b></p><textarea id=\"" + id + "\" class=\"mt-m\" readonly>" + esc(txt) + "</textarea>" +
          '<p class="mt-k"><button type="button" class="btn ghost small" data-copy-from="' + id + '">Copy</button></p>';
      };
      var h = "<p><b>Likely causes</b>, most likely first</p>" + ul(causes) +
        "<p><b>Proof to keep</b> (" + have + " of " + D.evid.length + ")</p>" + ul(ev) +
        box("mt-l1", "Letter 1: a polite request (send now)", L1) +
        box("mt-l2", "Letter 2: a reminder with proof (" + words(d2) + ")", L2) +
        box("mt-l3", "Letter 3: a final request (" + words(d3) + ")", L3) +
        '<p><b>Reminders</b> for ' + who2 + ': <button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(ev2)) + '" data-file="tds-follow-up-1.ics">Add ' + words(d2) + '</button> ' +
        '<button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(ev3)) + '" data-file="tds-follow-up-2.ics">Add ' + words(d3) + "</button></p>" +
        "<p><b>If nothing changes</b>: raise a grievance on the e-filing portal with your proof, and keep claiming the TDS with that proof. Whether credit follows when the deductor never paid the tax is for the department.</p>";
      o.html = h;
      o.notes = ["Check Form 26AS again before each letter: a statement filed late can show up at any time."];
      if (v.sym === "miss" && D.due && v.yr === D.due[0] && TB.todayIST() <= D.due[1]) o.notes.push("Most returns for " + D.due[0] + " are due by " + D.due[2] + " (" + D.due[3] + " with business income and no audit). Write early, so the deductor can fix its statement before you file.");
      if (!have) o.notes.push("You ticked no proof. Get the certificate or at least a payslip, invoice or bank statement showing the cut before letter 2.");
      o.share = R(gap) + " of TDS missing from Form 26AS";
      return o;
    },
    render: function (r, v) {
      var q = document.getElementById("mt-q");
      if (q) q.hidden = !(v.sym === "miss" || !v.sym && (+v.amt > 0 || q.contains(document.activeElement)));
    }
  };
  TB.calc["missing-tds-chaser"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "missing-tds-chaser") TB.tool(cfg);
})();

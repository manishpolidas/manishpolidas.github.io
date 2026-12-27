/* Old paper shares and SEBI's special window (tools/paper_share_window.py quotes the circular).
   First reason that shuts the case out wins; then the dates: window, 70 days to process, one-year lock-in. */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data(), SLUG = "physical-share-transfer-window";
  var ul = function (a) { return '<ul class="pw-l"><li>' + a.join("</li><li>") + "</li></ul>"; };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { st: "", left: null, due: "", lock: "", papers: 0 } }; };
    var today = Q.today(), who = v.pw_who || "", dd = v.pw_dd || "", gd = v.pw_gd || "", rd = v.pw_rd || "";
    if ([dd, gd, rd].some(function (s) { return s && !Q.valid(s); })) return no("Check the dates.");
    if (!who) return no("Choose whose name is on the certificate.");
    var out = function (st, verdict, sub, steps) {
      return { verdict: verdict, sub: sub, next: "<p><b>What to do</b></p>" + ul(steps), n: { st: st, left: null, due: "", lock: "", papers: 0 }, text: T.strip(verdict) + ". " + sub };
    };
    if (v.pw_iepf) return out("iepf", "This window <em>does not take</em> these", "Shares already moved to the investor fund (IEPF) are left out. That fund has its own claim.",
      ["Ask the company’s registrar to confirm when the shares were moved.", "Ask it how to claim them back from the fund, and what papers it needs from you first."]);
    if (who === "own") return out("own", "You do <em>not need</em> this window", "The shares are already in your name, so there is nothing to transfer. You only need to turn the paper into electronic form.",
      ["Open a demat account if you have none.", "Ask the firm that runs it for its form to convert paper shares.", "Check that your name and address match the company’s records."]);
    if (who === "dead") return out("dead", "This needs a <em>different route</em>", "Shares in the name of someone who has died move to the family through a claim, not through this window.",
      ["Use the page on moving shares after a death, linked below.", "Did your relative only buy the shares, with the seller’s name still on them? Then choose “The person who sold them”, and tick that the buyer has died."]);
    if (v.pw_disp) return out("disp", "A <em>court or tribunal</em> has to settle this", "The window does not take cases where the buyer and seller disagree.",
      ["Try to settle it with the seller in writing.", "If you cannot, ask a lawyer which court or tribunal fits."]);
    if (v.pw_cert === "no") return out("cert", "These <em>cannot go in</em> without the original", "SEBI’s rule needs the original certificate, whenever the deed was signed.",
      ["Search again: old files, a bank locker, or the broker who sold them to you.", "Ask the company’s registrar if a duplicate is possible, and who has to ask for it."]);
    if (v.pw_deed === "no") return out("deed", "You need the <em>signed transfer deed</em>", "The rule asks for a deed signed before " + Q.words(K.deed) + ". A bill or bank entry alone is not on its list as a substitute.",
      ["Search with the certificate, or ask the broker who sold them to you.", "Ask the registrar in writing what it can do. The rule has a newspaper notice route for some missing papers, but does not clearly say that it covers the deed."]);
    if (!v.pw_cert) return no("Choose if you have the original certificate.");
    if (!v.pw_deed) return no("Choose if you have the signed transfer deed.");
    if (!dd) return no("Enter the date the deed was signed.");
    if (Q.before(today, dd)) return no("Check the date of the deed: it is still to come.");
    if (!Q.before(dd, K.deed)) return out("late-deed", "The deed was signed <em>too late</em>", "The window takes only deeds signed before " + Q.words(K.deed) + ". Yours is dated " + Q.words(dd) + ".",
      ["Check the date on the deed itself, not on the bill.", "Ask the seller to turn the shares into electronic form first, and then transfer them to you."]);
    if (gd && Q.before(gd, dd)) return no("Check the dates: the papers can’t go in before the deed was signed.");
    if (gd && Q.before(gd, K.open)) return no("Check the date you gave the papers: the window opened on " + Q.words(K.open) + ".");
    if (rd && (Q.before(rd, gd || K.open) || Q.before(today, rd))) return no("Check the date the transfer was registered.");

    var left = Q.day(K.close) - Q.day(today), rows = [["Deed signed on", Q.words(dd)]], notes = [], due = "", lock = "", ev = null;
    if (gd ? Q.before(K.close, gd) : left < 0) return out("shut", gd && left >= 0 ? "That date is <em>after the last day</em>" : "The window has <em>closed</em>",
      "Your papers fit, but the window’s last day " + (left < 0 ? "was " : "is ") + Q.words(K.close) + ".",
      [gd && left >= 0 ? "Try to give every paper by " + Q.words(K.close) + "." : "Check SEBI’s website for a newer circular. There may or may not be another window.", "Keep the certificate and the deed safe."]);

    var papers = ["The original certificate", "The transfer deed, signed before " + Q.words(K.deed), "Proof that you bought them, if you have any, such as a bill or bank entry",
      "Your KYC papers, on the registrar’s own forms (called ISR forms)", "A Client Master List: a page about your demat account, signed by the firm that runs it, not more than " + K.cml + " months old",
      "A signed promise to make good any loss (undertaking and indemnity), in SEBI’s wording, on stamp paper and notarised"];
    if (v.pw_nm) papers.push("A paper that explains the change of name: an official ID, or the gazette notice of the change");
    if (v.pw_bd) papers.push("The papers for a claim after a death, from the buyer’s legal heirs");
    rows.push(["Last day of the window", Q.words(K.close)]);
    if (!gd && !rd) {
      rows.push(["Days left", left ? days(left) : "Today is the last day"]);
      ev = { iso: K.close, slug: SLUG, name: "Last day of SEBI’s window for old paper shares", line: "Give every paper before this day, and ask for a dated receipt." };
    }
    if (gd && !rd) {
      due = Q.iso(Q.day(gd) + K.days);
      rows.push(["Every paper given on", Q.words(gd)], ["Registrar should finish by", Q.words(due)]);
      if (Q.before(due, today)) notes.push("The " + K.days + " days are over. Ask in writing for the reason, and whether any paper is missing.");
    }
    if (rd) { lock = Q.addMonths(rd, K.lockMonths); rows.push(["Transfer registered on", Q.words(rd)], ["Locked for one year, to about", Q.words(lock)]); }
    if (v.pw_prev === "rej") notes.push("Being sent back earlier does not shut you out. Fix what was wrong that time, and attach the old letter if you have it.");
    if (v.pw_miss) notes.push("The company puts a notice in one English and one regional newspaper, and on its website. It must then wait " + K.notice + " days for objections before it can transfer. It may charge you only a minimal fee for the notice.");
    if (v.pw_bd) notes.push("The buyer’s legal heirs can claim, with the papers for a claim after a death as well.");
    notes.push("If the seller’s signature does not match, or is missing, the registrar follows a set check. Ask what it needs.");
    if (!rd) notes.push("The rule does not say what happens if a paper is found missing after the last day. Send early.");
    notes.push("For one year from the day the transfer is registered, you cannot transfer or pledge the shares. If a fraud is found in that year, they stay locked until a court decides.");
    return {
      verdict: rd ? "Your transfer is done. The shares are <em>locked for a year</em>" : "Yes, these <em>can go in</em>",
      sub: rd ? "They should be in your demat account." : "The deed is old enough and you have the original certificate." + (gd ? "" : " Every paper should reach the registrar by " + Q.words(K.close) + "."),
      rows: rows, notes: notes,
      html: (rd ? "" : "<h3>Papers to send</h3>" + ul(papers))
        + (ev ? '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(ev)) + '" data-file="paper-shares-' + ev.iso + '.ics">Add ' + Q.words(ev.iso) + " to my calendar</button></p>" : ""),
      next: "<p><b>What to do</b></p>" + ul(rd ? ["Check your demat statement for the shares.", "Ask the firm that runs your demat account for the exact day the lock ends."]
        : ["Find the company’s registrar on the company’s website. An old company may have changed its name.", "Open a demat account now if you have none.", "Copy every paper, then send the originals in a way you can track. Ask for a dated receipt."]),
      n: { st: rd ? "done" : "yes", left: gd || rd ? null : left, due: due, lock: lock, papers: papers.length },
      text: (rd ? "Transfer registered. Locked for one year." : "Yes, these can go in.") + "\nPapers: " + papers.join("; ") + ".",
      csv: [["Item", "Value"]].concat(rows, papers.map(function (p) { return ["Paper", p]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

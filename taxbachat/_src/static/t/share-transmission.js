/* Moving shares and fund units to the family after a death (tools/share_transmission.py quotes the SEBI circular).
   Route: dispute, living joint holder, nominee, then value. A value exactly at a limit is inside it. 21 days leave out the day the papers were given. */
(function () {
  var T = TB.T, Q = TB.eq, K = T.data(), SLUG = "share-transmission-after-death";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var ul = function (a) { return '<ul class="st-l"><li>' + a.join("</li><li>") + "</li></ul>"; };
  var NOC = "One notarised affidavit and no-objection paper from all the legal heirs (Annexure 5)", BOND = "A notarised bond of indemnity: a promise to make good any loss (Annexure 4)";
  var CT = { suc: "A copy of the succession certificate, letter of administration or court decree", pro: "A copy of the probate of the will" };

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { route: "", form: null, papers: 0, due: "", late: null } }; };
    var kind = v.st_kind || "demat", how = v.st_how || "", demat = kind === "demat", mf = kind === "mf", gd = v.st_gd || "", sd = v.st_sd || "", today = Q.today();
    var val = v.st_val || 0, ct = v.st_ct || "no", will = v.st_will === "yes", rel = v.st_rel || "";
    if ([gd, sd].some(function (s) { return s && !Q.valid(s); })) return no("Check the dates.");
    if (!how) return no("Choose whose names are on it.");
    if (val < 0) return no("Check what it is worth.");
    if (sd && !gd) return no("Enter the date you gave every paper.");
    if (sd && Q.before(sd, gd)) return no("Check the dates: the shares can’t have come before you gave the papers.");
    if (gd && Q.before(today, gd) && sd) return no("Check the dates: they are still to come.");
    var office = demat ? "the firm that runs the demat account (a broker or bank)" : mf ? "the fund house or its registrar" : "the company’s registrar", thing = mf ? "units" : "shares";

    if (v.st_disp) return {
      verdict: "A <em>court</em> has to settle this first", sub: "SEBI’s simpler rules do not apply when someone disputes the claim, whatever the value.",
      next: "<p><b>What to do</b></p>" + ul(["See if the family can agree in writing. The usual routes may then open again.", "If not, ask a lawyer which court paper you need.", "Tell " + office + " in writing about the death."]),
      n: { route: "dispute", form: null, papers: 0, due: "", late: null }
    };

    var q = demat ? K.quickD : K.quickP, lim = demat ? K.simpleD : K.simpleP, close = rel && rel !== "oth";
    var route, verdict, sub, form = 3, papers, or = [], notNeed = "", notes = [], rows = [];
    var base = ["Your request form for transmission", mf ? "Your own KYC papers. For a claim into demat, a recent Client Master List" : "The latest Client Master List: a page about your own demat account, from the firm that runs it",
      "The death certificate: the original to show, a copy attested by a notary, gazetted officer or magistrate, or one with a QR code"];
    if (kind === "paper") base.push("The original share certificates");
    if (mf) base.push("A copy of the fund statement");

    if (how === "live") {
      route = "joint"; form = null; verdict = "It passes to the <em>living holder</em>";
      sub = "Only a copy of the death certificate should be asked for.";
      papers = ["A copy of the death certificate"];
      notNeed = "SEBI says the office shall not ask the living holder for KYC papers, a bond or an undertaking.";
      notes.push("A nominee’s turn comes only when all the holders have died.", "This changes whose name is on record. It does not settle who owns the " + thing + " in the end, if the family disagrees.");
      if (!demat) notes.push("If the company’s own rules (its articles) say something different, those are followed.");
    } else if (v.st_nom === "yes") {
      route = "nominee"; verdict = "The nominee needs <em>only a few papers</em>";
      sub = "A nominee is named, so the value does not matter.";
      papers = base;
      notNeed = "A nominee’s claim does not need a bond, a no-objection paper from the heirs or a court paper.";
      notes.push("A nominee receives the " + thing + " as a trustee for the legal heirs.");
      if (will) notes.push("A will does not change these papers, but it can decide who should get the " + thing + " in the end.");
    } else {
      if (!(val > 0)) return no("Enter what it is worth.");
      if (val <= q && !rel) return no("Choose how you are related to them.");
      if (val <= q && close) {
        route = "quick"; form = 2; verdict = "You can use the <em>quick route</em>";
        sub = "It is worth " + T.money(q) + " or less, and you are close family.";
        base[0] = "Your request form with its undertaking, on plain paper";
        papers = base.concat(["Proof of how you are related, such as a birth certificate"]);
        notNeed = "This route has no stamp paper, notarised bond or no-objection paper.";
        notes.push("In the form you list the legal heirs and state that there are no others. List everyone, and ask the office what it needs if an heir is not claiming.");
      } else if (val <= lim) {
        route = "simple"; verdict = "You should <em>not need a court paper</em>";
        sub = "It is within " + T.money(lim) + ", so the simpler route applies.";
        if (ct !== "no") {
          papers = base.concat([CT[ct]]);
          notNeed = "As you already have a court paper, the bond and the no-objection paper are not needed.";
        } else {
          papers = base.concat([BOND, NOC]);
          or = ["In place of the no-objection paper: a family settlement deed signed by all the heirs, and attested by a notary or gazetted officer or approved by a court"];
        }
        if (val <= q) notes.push("The quick route for small amounts is only for a wife or husband, child, parent or parent-in-law.");
      } else {
        route = "above"; verdict = "You need <em>one more proof</em> of who inherits";
        sub = "It is above " + T.money(lim) + ", the limit for the simpler route.";
        if (ct === "suc") { papers = base.concat([CT.suc]); notNeed = "With this court paper, the no-objection paper from the heirs is not needed."; }
        else if (ct === "pro") { papers = base.concat([CT.pro, "A copy of the will", BOND]); notNeed = "With probate, the no-objection paper from the heirs is not needed."; notes.push("The rule lists a will with a bond, and does not say if probate removes the bond in this group. Ask before you pay for stamp paper."); }
        else {
          papers = base.concat([NOC, will ? "A copy of the will, with a notarised bond of indemnity (Annexure 4)" : "A legal heirship certificate from a revenue officer (Tehsildar or higher), with a notarised bond of indemnity (Annexure 4)"]);
          or = ["In place of the last paper: " + (will ? "a legal heirship certificate with the bond, or " : "") + "a succession certificate, letter of administration or court decree"];
        }
        notes.push("For this size of claim, the office can ask for more papers. It must write down its reasons.");
        if (!demat && !mf) notes.push("A company may set a higher limit for the simpler route. Ask its registrar.");
      }
      if (route !== "quick" && ct === "no") notes.push("The stamp paper value depends on the state where you live.");
      notes.push(demat ? "The limit is for everything the person held in demat. Add it all up." : mf ? "The limit is for each fund house. Check each one on its own." : "The limit is for each company. Check each one on its own.");
    }
    if (form) {
      if (v.st_min) papers = papers.concat(["For a claimant under 18: birth certificate, school leaving certificate, passport or Aadhaar, attested by the guardian", "KYC papers of the guardian"]);
      if (v.st_abr) notes.push("For a death outside India, the certificate must be certified there: by a court or notary, an Indian embassy or consulate, an apostille, or certain bank branches. Add an English translation if it is in another language.");
      if (mf) notes.push("For units held on a statement, your signature must be attested by a notary or a magistrate.");
      if (kind === "paper") notes.push(v.st_lost ? "You need the original certificate, or a duplicate. Ask the registrar to handle the duplicate and the claim together. That needs extra papers, not listed here."
        : "The " + thing + " come to you in electronic form, not as new paper certificates.");
      rows.push(["Request form to ask for", "Annexure " + form]);
    }

    var due = "", late = null, ev = null;
    if (form && gd) {
      rows.push(["Every paper given on", Q.words(gd)]);
      if (Q.before(gd, K.start)) notes.push("These rules began on " + Q.words(K.start) + ". For a claim given before that, offices were asked to try to follow them, so no date is worked out here.");
      else {
        due = Q.iso(Q.day(gd) + K.days);
        rows.push(["Should be done by", Q.words(due)]);
        var end = sd || (Q.before(due, today) ? today : "");
        late = end ? Math.max(0, Q.day(end) - Q.day(due)) : 0;
        if (late) rows.push([sd ? "Late by" : "Late so far, up to today", days(late)]);
        else if (!sd) ev = { iso: due, slug: SLUG, name: "Shares should have come to the family", line: K.days + " days from the date every paper was given. If not, ask for the reason in writing." };
      }
      if (sd) rows.push(["Came to you on", Q.words(sd)]);
    } else if (form) rows.push(["Should be done within", days(K.days) + " of getting every paper"]);

    var steps = late && !sd ? ["Ask " + office + " for the reason for the delay, in writing. It has to give one.", "Not solved? You can complain on SCORES, SEBI’s complaint site."]
      : sd ? ["Check that every holding has come across.", "Note what they paid and when they bought. You will need it if you ever sell."]
      : gd ? ["Ask for a written note that the office has every paper. The " + K.days + " days start from there.", "Not done by the date? Ask for the reason in writing. After that you can complain on SCORES, SEBI’s complaint site."]
      : form ? ["Tell " + office + " about the death, and ask for its form and list of papers.", (mf ? "Ask if you need a demat account, or can hold the units on a statement." : "Open a demat account in your own name if you have none."),
        "Hand in the papers. Ask for a dated receipt, and a list of anything missing."]
      : ["Give a copy of the death certificate to " + office + ".", "Add a nominee again, once the record is changed."];
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      html: "<h3>Papers to give</h3><p>Give them to " + office + ".</p>" + ul(papers) + or.map(function (s) { return "<p>" + s + ".</p>"; }).join("") + (notNeed ? "<p>" + notNeed + "</p>" : "")
        + (ev ? '<p><button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(ev)) + '" data-file="share-claim-' + ev.iso + '.ics">Add ' + Q.words(ev.iso) + " to my calendar</button></p>" : ""),
      next: "<p><b>What to do</b></p>" + ul(steps),
      n: { route: route, form: form, papers: papers.length, due: due, late: late },
      text: T.strip(verdict) + ". " + sub + "\nPapers: " + papers.join("; ") + ".", csv: [["Item", "Value"]].concat(rows, papers.map(function (p) { return ["Paper", p]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

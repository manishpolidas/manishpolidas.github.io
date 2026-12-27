/* Who can attend a tax hearing for you (tools/tax_representative.py). Section 515 of the Income-tax Act, 2025: (2) no representative for an
   examination on oath, (3)(a) who may appear, (4) who is barred and for how long, (5) misconduct. Rules 251, 252 and 254 of 2026.
   The draft is a plain letter in the user's own name, never a copy of an official form; it reaches the page through TB.esc. */
(function () {
  var T = TB.T, Q = TB.eq, SLUG = "authorised-representative-chooser", FRAUD_YEARS = 10, BLANK = "____________________";
  // [what the letter calls them, clause of section 515(3)(a), papers to carry]
  var KIND = {
    rel: ["my relative", "(i)", ["Proof of how you are related, if asked"]],
    emp: ["a regular employee", "(i)", ["Proof of employment, such as an appointment letter or payslip"]],
    bank: ["an officer of a scheduled bank", "(ii)", ["Bank identity card", "Proof of the current account or regular dealings"]],
    law: ["a legal practitioner", "(iii)", ["Bar Council enrolment details", "The lawyer’s own form of authority, if they use one"]],
    ca: ["a chartered accountant in practice", "(iv)", ["Membership number and certificate of practice"]],
    canp: ["a chartered accountant", "", ["Proof of any other qualification on the list"]],
    exam: ["a person who has passed a recognised accountancy examination", "(v)", ["Certificate of passing the final exam"]],
    deg: ["a holder of a commerce or law degree", "(vi)", ["Degree certificate", "Tax practitioner registration certificate, if they have one"]],
    fdeg: ["a holder of a foreign commerce or law degree", "(vi)", ["Degree certificate", "Letter from the Association of Indian Universities that the degree is equal"]],
    ip: ["the insolvency professional or liquidator appointed", "(ix)", ["Appointment order of the Adjudicating Authority"]],
    prev: ["a representative who acted under the earlier Act", "(vii) or (viii)", ["Proof of their earlier standing as a representative"]],
    none: ["", "", []]
  };
  var FORUM = { ao: "the tax officer named in the notice", cita: "the Commissioner or Joint Commissioner (Appeals)", itat: "the Income-tax Appellate Tribunal" };
  var draft = "", box = null;

  function calc(v) {
    var none = { state: "", free: "", bars: 0, draft: false };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var k = v.kind, cap = v.cap || "self", forum = v.forum || "ao", hd = v.hd || "", fd = v.b_fraud ? v.fd || "" : "";
    if ((hd && !Q.valid(hd)) || (fd && !Q.valid(fd))) return no("Check the dates.");
    if (fd && Q.before(Q.today(), fd)) return no("Check the conviction date: it is in the future.");
    if (forum !== "court" && v.oath !== "yes" && !KIND[k]) return no("Choose the person you want to send.");

    var on = hd || Q.today(), notes = [], bars = [], doubts = [], free = "", state, verdict, sub, rows = [];
    if (v.b_gov) bars.push("dismissed or removed from Government service: barred for good");
    if (v.b_ins) bars.push("insolvent: barred while it lasts");
    if (v.b_fraud) {
      if (!fd) bars.push("convicted of fraud: barred for " + FRAUD_YEARS + " years from the conviction (add its date)");
      else {
        free = Q.addMonths(fd, FRAUD_YEARS * 12);
        if (Q.before(on, free)) bars.push("convicted of fraud: barred for " + FRAUD_YEARS + " years, until " + Q.words(free));
        else notes.push("The " + FRAUD_YEARS + "-year bar after the fraud conviction ended on " + Q.words(free) + ". If the conviction was in a tax case, tick that line too: it has its own bar.");
      }
    }
    if (v.b_disc) bars.push("barred for misconduct: they cannot appear while that order is in force");
    if (v.b_tax) doubts.push("A tax conviction or penalty can bar them for as long as the Commissioner’s order says. Ask to see any order. A few small penalties, such as one for not replying to a notice, do not count.");
    if (k === "canp") doubts.push("Without a certificate of practice, a chartered accountant is not an “accountant” under this law. A commerce degree, or being your relative or regular employee, may still qualify them.");
    if (k === "fdeg") doubts.push("A foreign degree counts only if the Association of Indian Universities treats it as equal to an Indian one.");
    if (k === "prev") doubts.push("Only some earlier representatives carry over. Ask which line of the old law they acted under, and for proof.");
    if (v.oath === "ns") doubts.push("Read the notice again. If it calls you to be examined on oath, you must go yourself.");
    var misfit = k === "ip" && cap !== "co" && cap !== "llp";

    if (forum === "court") {
      state = "court"; verdict = "A court has <em>its own rules</em>";
      sub = "Section 515 covers tax authorities and the Appellate Tribunal only. For a court, speak to a lawyer.";
    } else if (v.oath === "yes") {
      state = "self"; verdict = "You must <em>attend yourself</em>";
      sub = "No one can stand in for a person called to be examined on oath.";
      notes.push("You can ask the officer whether your lawyer or accountant may come with you. The section does not say.");
    } else if (k === "none" || misfit) {
      state = "no"; verdict = "This person <em>cannot appear</em> for you";
      sub = misfit ? "This line is only for a company or a limited liability partnership." : "They do not fit any line in the law’s list.";
    } else if (bars.length) {
      state = "barred"; verdict = "This person is <em>barred</em>";
      sub = "Reason: " + bars.join("; ") + ".";
    } else if (doubts.length) {
      state = "check"; verdict = "They may appear, <em>after a check</em>";
      sub = "Clear the points below before you sign anything.";
    } else {
      state = "yes"; verdict = "Yes, they <em>can appear</em> for you";
      sub = "You must authorise them in writing first.";
    }
    var ask = state === "yes" || state === "check";
    if (state !== "court" && state !== "self") {
      if (KIND[k][1] && !misfit) rows.push(["Line in the law", "Section 515(3)(a)" + KIND[k][1]]);
      rows.push(["Bars that apply", bars.length ? String(bars.length) : "None ticked"]);
      if (free) rows.push([Q.before(on, free) ? "Fraud bar ends" : "Fraud bar ended", Q.words(free)]);
      if (hd) rows.push(["Checked for the hearing on", Q.words(hd)]);
    }
    if (ask) {
      notes = doubts.concat(notes);
      if (k === "rel") notes.push("The law says “related … in any manner”. A close relative is the safest choice. For a distant one, carry proof.");
      if (k === "emp") notes.push("The words are “regularly employed”. A one-time helper or freelancer may not fit.");
      if (forum === "itat") notes.push("The Tribunal has rules of its own on how the authority is filed. This page has not read them. Check with its registry.");
      if (cap === "for") notes.push("You can authorise someone when you answer for the taxpayer in law, as a legal heir or guardian. Carry proof of that too.");
      else if (cap !== "self") notes.push("The letter should be signed by someone who can bind the taxpayer, usually the person who can sign its return.");
    }

    var papers = ask ? ["Signed authorisation letter", "Copy of the notice", "Photo identity of the person you send"].concat(KIND[k][2]) : [];
    draft = "";
    if (ask) {
      var tx = function (f) { return String(v[f] || "").trim() || BLANK; };
      var me = cap === "self", rel = k === "rel" && !me ? "a relative" : KIND[k][0], my = me ? "my" : "the taxpayer’s";
      draft = ["MY DRAFT AUTHORISATION (my own letter, not an official form)", "", "To: " + FORUM[forum], "Taxpayer: " + tx("nm"), "PAN: " + BLANK,
        "Notice or appeal number: " + tx("ref"), "Tax year: " + BLANK].concat(hd ? ["Hearing on: " + Q.words(hd)] : [], ["",
        (me ? "I, " + tx("nm") + "," : "I, " + BLANK + ", signing for the taxpayer as " + BLANK + " (my position),") + " authorise " + tx("rn") + ", " + rel
          + ", to appear on " + my + " behalf in this matter under section 515 of the Income-tax Act, 2025.", "",
        "They may (delete what you do not want)", "1. Attend hearings, in person or by video.", "2. File papers and give explanations on " + my + " behalf.", "3. Ask for more time.", "",
        "They may not, unless I agree in writing", "1. Accept any addition to income or any penalty.", "2. Withdraw an appeal or a claim.", "",
        "This authority is for this matter only. It ends on " + BLANK + ", or earlier if I withdraw it in writing.", "",
        "Signed: " + BLANK, "Name: " + (me ? tx("nm") : BLANK), "Place and date: " + BLANK, "",
        "Accepted by the person named above", "I accept this authority. To my knowledge, nothing in section 515 bars me from appearing.",
        "Signed: " + BLANK, "Name: " + tx("rn"), "Address and phone: " + BLANK]).join("\n");
    }
    var steps = ask ? ["Fill every blank in the draft, and both of you sign it.", "Add them under e-Proceedings on the portal, if the case is there.", "Give them the notice and your papers well before the date."]
      : state === "self" ? ["Note the date, time and place in the notice.", "If you cannot go, write before the date, give the reason and ask for another.", "Take the papers it names. Speak to a chartered accountant or lawyer first."]
      : state === "court" ? ["Speak to a lawyer who appears in that court.", "Give them the order and every date in it."]
      : ["Choose someone else: a relative, a regular employee, a lawyer or a chartered accountant in practice.", "If time is short, ask for another date before the hearing."];
    return {
      verdict: verdict, sub: sub, rows: rows,
      html: draft ? '<h3>Papers to carry</h3><ol class="ar-l"><li>' + papers.join("</li><li>") + '</li></ol><h3>A draft to edit</h3><p>A plain letter in your own name. Fill the blanks and check every line.</p><div class="ar-s">' + TB.esc(draft) + "</div>" : "",
      notes: notes, sheet: draft,
      next: '<p><b>What to do</b></p><ul class="ar-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: { state: state, free: free, bars: bars.length, draft: !!draft },
      text: T.strip(verdict) + ". " + sub,
      csv: papers.length ? [["No.", "Paper to carry"]].concat(papers.map(function (p, i) { return [i + 1, p]; })) : null
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function (r) { draft = r && !r.empty ? r.sheet || "" : ""; if (box) box.hidden = !draft; },
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.id = "ar-copy"; b.textContent = "Copy the draft";
      b.addEventListener("click", function () { TB.copyText(draft, b); });
      box.appendChild(b); slot.parentNode.insertBefore(box, slot.nextSibling);
    }
  });
})();

/* New evidence in a first appeal (tools/appeal_evidence.py). Rule 192(1)(a) to (d) of the Income-tax Rules, 2026 as first notified: each
   ground is marked fits, may (weaker reason, or no proof yet) or no. The outline is the person's own notes, never set out as an official
   form; it goes into the page as the text box's value, never as page code. */
(function () {
  var T = TB.T, Q = TB.eq, SLUG = "appeal-additional-evidence-checker", BLANK = "____________________";
  var CAUSE = {   // [strong?, the reason in the person's own words]
    ill: [1, "Illness, an accident or a death in my family stopped me."],
    third: [1, "The person or office that had to give me the paper gave it late."],
    late: [1, "The paper did not exist at that time."],
    notice: [1, "The notice did not reach me."],
    adv: [0, "My adviser did not send it, though I had given it on time (keep only if true)."],
    knew: [0, "I did not know that the paper mattered to this question."],
    other: [0, "My reason: " + BLANK],
    none: [-1, ""]
  };
  var NAME = { a: "(a) The officer refused it", b: "(b) Asked for, but you could not give it", c: "(c) Relevant, but you could not give it", d: "(d) You had no fair chance" };
  var SAY = { fits: "Seems to fit", may: "May fit", no: "Does not fit" };

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "" } }; };
    if (!v.ty) return no("Choose the tax year of the order.");
    if (["nd", "rd", "od"].some(function (k) { return v[k] && !Q.valid(v[k]); })) return no("Check the dates.");
    var nd = v.nd || "", rd = v.rd || "", od = v.od || "";
    if (nd && rd && Q.before(rd, nd)) return no("Check the dates: the reply date is before the notice reached you.");
    if (nd && od && Q.before(od, nd)) return no("Check the dates: the order is before the notice reached you.");
    var gv = v.gv || "no", asked = v.ask !== "no", rel = v.rel !== "no", old = v.ty === "old", pf = !!v.pf, short_ = v.ch === "no";
    if (gv === "no" && !v.cz && !short_) return no("Choose what stopped you from giving the paper.");
    var cz = CAUSE[v.cz] || null, S = {}, W = {};

    // Each ground on its own words.
    var mark = function (good) { return good && pf ? "fits" : "may"; };
    var noCause = !cz ? "Choose what stopped you" : "Forgetting or choosing not to is not being stopped by a good reason";
    var weak = "The reason is less certain. Explain it with care" + (pf ? "" : " and find proof");
    if (gv === "ref") { S.a = pf ? "fits" : "may"; W.a = pf ? "You offered it and it was refused" : "Find proof that you offered it, such as the portal receipt"; }
    else { S.a = "no"; W.a = "You did not offer it"; }
    ["b", "c"].forEach(function (g) {
      S[g] = "no";
      if (gv === "ref") W[g] = "You did offer it, so look at ground (a)";
      else if (g === "b" && !asked) W[g] = "The officer did not ask for it";
      else if (g === "c" && !rel) W[g] = "It must support a ground in your appeal";
      else if (!cz || cz[0] < 0) W[g] = noCause;
      else { S[g] = mark(cz[0] > 0); W[g] = cz[0] > 0 ? (pf ? "A reason outside your control, with proof" : "Find proof of the reason first") : weak; }
    });
    if (!short_) { S.d = "no"; W.d = "You say you had a fair chance"; }
    else if (!rel) { S.d = "no"; W.d = "It must support a ground in your appeal"; }
    else { S.d = mark(true); W.d = pf ? "Show the notices and the time you got" : "Collect the notices and any request for more time"; }

    var KEYS = ["a", "b", "c", "d"], rec = gv === "rec";
    var fit = rec ? [] : KEYS.filter(function (k) { return S[k] === "fits"; }), may = rec ? [] : KEYS.filter(function (k) { return S[k] === "may"; });
    var use = fit.concat(may), state = rec ? "rec" : fit.length ? "fits" : may.length ? "may" : "no", verdict, sub;
    var list = function (a) { return a.map(function (k) { return "(" + k + ")"; }).join(" and "); };
    if (rec) { verdict = "This is <em>not new evidence</em>"; sub = "The officer already has it. Refer to it in your appeal, with the date you gave it."; }
    else if (fit.length) { verdict = "Your facts <em>seem to fit</em> ground " + list(fit); sub = "You can ask for the paper to be taken. The officer hearing the appeal decides."; }
    else if (may.length) { verdict = "Your facts <em>may fit</em> ground " + list(may); sub = "Strengthen the reason and its proof before you ask."; }
    else { verdict = "On these answers, <em>no ground fits</em>"; sub = "A new paper is likely to be left out unless the appeal officer calls for it."; }

    var notes = [], rows = [["Grounds that seem to fit", String(fit.length)], ["Grounds that may fit", String(may.length)]];
    if (nd && rd) rows.push(["Days between the notice and the reply date", String(Q.day(rd) - Q.day(nd))]);
    if (old) notes.push("For 2025-26 and earlier years the appeal follows the 1961 Act’s procedure and its own evidence rule, the old rule 46A. We understand its four grounds are the same, but have not re-read it. The letters here are those of the 2026 rule.");
    if (!rec && !rel) notes.push("Link the paper to a ground first. If the point is missing from your appeal, you can ask for a new ground to be allowed.");
    if (use.length) notes.push("Being allowed to give a paper is not the same as winning the point. The Assessing Officer gets a chance to question it.");
    if (v.cz === "notice") notes.push("If the notice never reached you, check where it was sent and what the portal shows. Portal and e-mail notices can count even if you did not see them.");
    if (v.cz === "late") notes.push("A paper made after the order can look made up for the appeal. Show who made it, when, and from which older records.");

    var tx = function (k) { return String(v[k] || "").replace(/\s+/g, " ").trim() || BLANK; }, day = function (s) { return s ? Q.words(s) : BLANK; }, L = [];
    if (use.length) {
      L.push("MY NOTES FOR ASKING TO GIVE NEW EVIDENCE (my own words, not an official form)", "", "Appeal number: " + BLANK,
        "Tax year: " + BLANK, "Order dated: " + day(od), "", "1. The paper", tx("pap"), "", "2. What it proves", tx("shows"), "It supports ground number " + BLANK + " of my appeal.", "",
        "3. What happened before the Assessing Officer");
      if (gv === "ref") L.push("I offered this paper on " + BLANK + ". It was refused. The proof is attached.");
      else L.push(asked ? "The officer asked for it in a notice that reached me on " + day(nd) + ", with a reply date of " + day(rd) + "." : "The officer did not ask me for this paper.", "I did not give it then.");
      L.push("", "4. Why I ask for it to be taken now");
      use.forEach(function (k) {
        L.push("- " + { a: "The paper should have been accepted when I offered it, because " + BLANK + ".", b: "I was asked for it and could not give it. " + (cz ? cz[1] : ""),
          c: "It matters to my appeal and I could not give it earlier. " + (cz ? cz[1] : ""), d: "I did not get enough opportunity before the order was made. What happened: " + BLANK + "." }[k]);
      });
      L.push("Dates that show this: " + BLANK, "", "5. What I ask", "Please take this paper into account, record the reasons, and let the Assessing Officer respond to it.", "",
        "6. Papers I will attach", "- The new paper", "- " + (pf ? "Proof of my reason" : "Proof of my reason (still to find)"), "- The order and the officer’s notices", "", "Name: " + BLANK, "Date: " + BLANK);
    }
    var draft = L.join("\n"), html = draft ? "<h3>Your outline, to edit</h3><p>Plain notes in your own name, not an official form. Fill the blanks, check every fact and remove what is not true for you.</p>"
      + '<textarea id="ae-msg" class="ap-m" aria-label="Your outline" spellcheck="false"></textarea><p>'
      + "Edits here are not saved, and are lost if you change an answer above.</p>" : "";
    var todo = rec ? ["Find the portal receipt that shows when you gave it.", "Quote that date in your statement of facts."]
      : use.length ? ["Collect dated proof of the reason.", "Name the ground of appeal the paper supports.", "Give the request and the paper with your appeal, or as early as you can after it."]
        : ["Look again for papers the officer already had that prove the same point.", "Speak to a chartered accountant before you rely on the new paper."];
    return {
      verdict: verdict, sub: sub, rows: rec ? [] : rows,
      table: rec ? null : { cls: "ap-t", head: ["Ground", "Your facts", "Why"], rows: KEYS.map(function (k) { return { cls: S[k] === "fits" ? "hi" : S[k] === "no" ? "mu" : "", cells: [NAME[k], SAY[S[k]], W[k]] }; }) },
      html: html, notes: notes, letter: draft,
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      n: { state: state, fits: fit.join(""), may: may.join("") },
      text: T.strip(verdict) + ". " + sub,
      csv: [["Ground", "Your facts", "Why"]].concat(rec ? [] : KEYS.map(function (k) { return [NAME[k], SAY[S[k]], W[k]]; }))
    };
  }
  TB.calc[SLUG] = calc;
  var box = null, on = false;
  TB.tool({
    calc: calc,
    render: function (r) { var e = document.getElementById("ae-msg"); on = !!(r && r.letter); if (e) e.value = on ? r.letter : ""; if (box) box.hidden = !on; },
    // Outside the result HTML, so a repaint when a field loses focus can't replace the button mid-click.
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.hidden = !on;
      box.innerHTML = '<button type="button" class="btn ghost small" data-copy-from="ae-msg">Copy the outline</button>';
      slot.parentNode.insertBefore(box, slot.nextSibling);
    }
  });
})();

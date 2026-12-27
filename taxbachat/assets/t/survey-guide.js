/* Tax survey at a shop or office (tools/survey_guide.py). What sections 253 and 254 of the Income-tax Act, 2025 say by place, timing and
   action. It states the Act's rules and duties only. The record sheet is the user's own notes; typed text reaches the page through TB.esc. */
(function () {
  var T = TB.T, Q = TB.eq, SLUG = "survey-at-business-premises-guide", BLANK = "____________________";
  // [label, general survey, TDS check, collecting information, clause cited for each]; y = allowed, c = allowed with conditions, n = not allowed, o = not listed
  var ACT = {
    a_look: ["Look at books, documents or computers", ["y", "They may inspect books, documents and electronic records available there, and ask for help to do so.", "253(1)(i)"],
      ["y", "They may inspect books, documents and electronic records available there, to check TDS or TCS.", "253(4)(i)"],
      ["o", "This power is for asking for information. It does not mention inspecting books.", "254(1)"]],
    a_code: ["Ask for a password or access code", ["y", "The help they may ask for includes access codes, for records that may be needed.", "253(1)(i)"],
      ["y", "The help they may ask for includes access codes, for records that may be needed.", "253(4)(i)"], ["o", "This power does not mention access codes.", "254(1)"]],
    a_copy: ["Mark records or take copies", ["y", "They may put identification marks on what they inspect and take extracts or copies.", "253(5)(a)"],
      ["y", "They may put identification marks on what they inspect and take extracts or copies.", "253(5)(a), (6)"], ["o", "This power does not mention copies.", "254"]],
    a_keep: ["Keep books or a computer", ["c", "Only after recording reasons. Up to 15 days, leaving out holidays. Longer needs a senior officer’s prior approval.", "253(5)(c)"],
      ["n", "In a TDS or TCS check they may only mark, copy and record statements.", "253(6)"], ["n", "They may not remove books or documents.", "254(3)"]],
    a_stk: ["Check cash or stock and list it", ["y", "They may ask for the means to check it, and make an inventory.", "253(1)(ii), (5)(d)"],
      ["n", "In a TDS or TCS check they may only mark, copy and record statements.", "253(6)"], ["o", "This power does not mention checking stock.", "254(1)"]],
    a_take: ["Take away cash or stock", ["n", "The Act says that on no account may they remove any asset or stock.", "253(7)"],
      ["n", "The Act says that on no account may they remove any asset or stock.", "253(7)"], ["n", "They may not remove cash, stock or other valuables.", "254(3)"]],
    a_ask: ["Ask questions", ["y", "They may ask for information useful for, or relevant to, any proceeding under the Act.", "253(1)(iii)"],
      ["y", "They may ask for information about the TDS or TCS being checked.", "253(4)(ii)"], ["c", "They may ask for information the rules prescribe.", "254(1)"]],
    a_oath: ["Record a statement on oath", ["y", "They may record a statement that may be useful for, or relevant to, any proceeding.", "253(5)(b)"],
      ["y", "They may record a statement that may be useful for, or relevant to, any proceeding.", "253(5)(b), (6)"], ["o", "This power does not mention statements on oath.", "254"]]
  };
  var KEYS = Object.keys(ACT), COL = { gen: 1, tds: 2, info: 3 }, WORD = { y: "Allowed", c: "Allowed, with conditions", n: "Not allowed", o: "Not listed" };
  var INSP = { gen: { a_look: 1, a_code: 1, a_copy: 1 }, tds: { a_copy: 1 } };   // section 253(11)(A)(b)
  var WHY = { gen: "a survey", tds: "a TDS or TCS check", info: "a visit to collect information", event: "questions about an event", srch: "a search" };
  var PLACE = { biz: "Place of business, profession or charity", kept: "Another place, stated to hold business records, cash or stock", oth: "Another place, nothing stated about it" };
  var WHEN = { od: "Open for business, in daylight", on: "Open for business, after sunset or before sunrise", cd: "Closed for business, in daylight", cn: "Closed for business, after sunset or before sunrise" };

  function calc(v) {
    var no = function (s) { return { empty: true, emptySub: s, n: { state: "", asked: 0, bar: 0 } }; };
    if (!WHEN[v.wh]) return no("Choose when the officers came in.");
    if (v.dt && !Q.valid(v.dt)) return no("Check the date of the visit.");
    var why = WHY[v.why] ? v.why : "gen", pl = PLACE[v.pl] ? v.pl : "biz", open = v.wh.charAt(0) === "o", light = v.wh.charAt(1) === "d", insp = v.off === "insp";
    var state, verdict, sub, rule = "", notes = [], rows = [];

    if (why === "srch") {
      state = "search";
      verdict = "This looks like <em>a search, not a survey</em>";
      sub = "A search under section 247 has its own, wider powers, including seizure. The survey limits on this page do not apply to it.";
      notes.push("Cooperate, read the authorisation you are shown, and call a chartered accountant or lawyer straight away.");
    } else if (why === "event") {
      state = "event";
      verdict = "They may <em>ask about the spending</em>, after the event";
      sub = "For a function, ceremony or event, the Act lets them ask for information and record statements on oath.";
      notes.push("The statement may be used as evidence. If they also want to inspect records or stock, politely ask which power they are using.");
    } else {
      var byLight = why === "tds" || (why === "gen" && pl !== "biz"), badPl = why === "info" ? pl !== "biz" : pl === "oth";
      rule = byLight ? "Only after sunrise and before sunset" : "Only during the hours the place is open for business";
      state = badPl ? "place" : (byLight ? light : open) ? "fit" : "time";
      if (state === "fit") {
        verdict = "The place and time <em>fit what the Act says</em>";
        sub = "For " + WHY[why] + " here, officers may enter " + rule.charAt(0).toLowerCase() + rule.slice(1) + ".";
      } else if (state === "time") {
        verdict = "The time <em>does not match</em> what the Act says";
        sub = "For " + WHY[why] + " here, officers may enter " + rule.charAt(0).toLowerCase() + rule.slice(1) + ".";
      } else {
        verdict = "The place <em>may not be covered</em>";
        sub = why === "info" ? "This power covers places where a business or profession is carried on."
          : why === "tds" ? "Outside a business place, a TDS or TCS check covers an authorised place, or one where books, documents or computers are kept."
          : "A survey covers another place only if the person running the business states that its books, cash, stock or computers are kept there.";
      }
      if (state !== "fit") notes.push("Stay calm and do not block anyone. Politely point this out, note it on your record sheet, and call a professional. There may be facts this page does not know.");
      rows.push(["When they may enter", rule]);
      notes.push("The Act limits when officers may enter. These sections do not say when a visit must end.");
      if (insp) notes.push(why === "info" ? "For this power, an Inspector must be authorised by the Assessing Officer."
        : "The Act counts an Inspector as an authority for a survey only for inspecting records, marking and copying them, and event spending. Ask whether a senior officer is present.");
    }
    rows.unshift(["What they say it is", WHY[why].charAt(0).toUpperCase() + WHY[why].slice(1)], ["Place", PLACE[pl]], ["Time", WHEN[v.wh]]);

    var picked = KEYS.filter(function (k) { return v[k]; }), show = picked.length ? picked : KEYS, bar = 0, table = null, col = COL[why], cells = [];
    if (col) {
      cells = show.map(function (k) {
        var c = ACT[k][col], w = c[0], line = c[1], cite = c[2];
        if (insp && INSP[why] && !INSP[why][k] && w !== "n") { w = "o"; line = "Not listed for an Inspector acting alone. An officer may be able to."; cite = "253(11)"; }
        if (w === "n") bar++;
        return [ACT[k][0], "<b>" + WORD[w] + ".</b> " + line, "Section " + cite];
      });
      table = { head: ["What they ask", "What the Act says", "Where"], rows: cells };
      if (!picked.length) notes.push("Tick what they asked for to shorten the list.");
    }

    var tx = function (k) { return String(v[k] || "").trim() || BLANK; };
    var L = ["MY RECORD OF THE VISIT (my own notes, not an official form)", "", "Date: " + (v.dt ? Q.words(v.dt) : BLANK), "Time they came in: " + tx("ti"), "Time they left: " + BLANK,
      "Place: " + tx("ad"), "Was it open, and was it daylight: " + WHEN[v.wh], "", "Officers (name, post, office, ID seen): " + tx("on"), "Power or section they named: " + BLANK,
      "Approval or authorisation shown (number, date): " + BLANK, "People from my side who were present: " + BLANK, "Professional I called, and when: " + BLANK, "", "What they asked for"];
    (picked.length ? picked : [""]).forEach(function (k, i) { L.push((i + 1) + ". " + (k ? ACT[k][0] : BLANK), "   Time: " + BLANK, "   What was given or said: " + BLANK); });
    L.push("", "Records marked or copied: " + BLANK, "Records or computers kept (item, reason given, date): " + BLANK, "Cash and stock counted (list attached?): " + BLANK,
      "Statements recorded (who, start and end time): " + BLANK, "Points I raised: " + BLANK, "", "Written by: " + BLANK, "Signed and dated: " + BLANK);

    return {
      verdict: verdict, sub: sub, rows: rows, table: table,
      html: '<h3>Your duties</h3><ul class="sv-l"><li>' + ["Let the officers do what the Act allows, and give the help it asks for.", "Answer truthfully. If you do not know, say so and offer to check.",
        "Keep every record as it is, and show what is asked for."].join("</li><li>") + "</li></ul>"
        + '<h3>Your record sheet</h3><p>Print it, or copy it by hand, and fill it in as the visit goes on.</p><div class="sv-s">' + TB.esc(L.join("\n")) + "</div>",
      hint: "<b>Call your chartered accountant or lawyer now.</b> Cooperate while you wait.",
      notes: notes, sheet: L.join("\n"),
      next: '<p><b>What to do</b></p><ul class="sv-l"><li>' + ["Ask to see identity cards, and note the names and office.", "Politely ask which section they are using, and about the senior officer’s approval.",
        "Read any statement before you sign. Ask for a mistake to be corrected.", "Ask for a list of anything they keep, and a copy of what you sign.", "Go through your record sheet with your professional the same day."].join("</li><li>") + "</li></ul>",
      n: { state: state, asked: picked.length, bar: bar, first: cells.length ? T.strip(cells[0][1]) : "" },
      text: T.strip(verdict) + ". " + sub,
      csv: [["What they ask", "What the Act says", "Where"]].concat(cells.map(function (c) { return [c[0], T.strip(c[1]), c[2]]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

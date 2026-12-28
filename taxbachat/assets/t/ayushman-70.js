/* Ayushman card at 70 (tools/ayushman_70.py quotes the press notes). K = RULE.
     state: under (below K.age), top (family already in PM-JAY: extra cover), choose (another government scheme), both (ESI or private), yes (no cover) */
(function () {
  var TB = window.TB, T = TB.T, M = T.money, K = T.data() || {}, SLUG = "ayushman-70-checker";
  var NAME = { cghs: "CGHS", echs: "ECHS", capf: "Ayushman CAPF", oth: "their government scheme" };

  function calc(v) {
    var g = v._given || {}, n = { state: "", cover: null, wait: null, share: false }, age = v.sr_age, has = v.has || "none", C = M(K.cover);
    if (!g.sr_age) return { empty: true, emptySub: "Enter the person’s age.", n: n };
    if (!(age > 0) || age > 120 || age !== Math.floor(age)) return { empty: true, emptySub: "Enter the age in full years, such as 72.", n: n };

    var verdict, sub, rows = [], notes = [], next = [], old = NAME[has];
    n.state = age < K.age ? "under" : has === "pmjay" ? "top" : old ? "choose" : has === "esi" || has === "priv" ? "both" : "yes";
    if (n.state === "under") {
      n.wait = K.age - age;
      verdict = "Not yet: this card starts <em>at " + K.age + "</em>";
      sub = has === "pmjay" ? "But the family’s own Ayushman card covers members of any age, so check that their name is on it." : "They can apply when they turn " + K.age + ". Income will not matter then.";
      rows.push(["Age now", String(age)], ["Card starts at", String(K.age)]);
      next = [has === "pmjay" ? "Call 14555, or ask a hospital’s Ayushman desk, to check that they are on the family’s card." : "Call 14555 to ask if the family can get the ordinary Ayushman card, which has no age limit.",
        "Keep the health cover they have now going until then."];
    } else {
      n.cover = K.cover; n.share = !!v.two && n.state !== "top";
      if (n.state === "top") {
        verdict = "Yes: <em>an extra " + C + " a year</em>";
        sub = "This is on top of the family’s Ayushman cover. They need not share it with anyone under " + K.age + ".";
      } else if (n.state === "choose") {
        verdict = "Yes, but they must <em>choose one</em>";
        sub = "They can keep " + old + ", or take this card with up to " + C + " a year. They cannot have both.";
      } else if (n.state === "both") {
        verdict = "Yes, and they can <em>keep " + (has === "esi" ? "ESI" : "the private policy") + " too</em>";
        sub = "The card gives up to " + C + " a year for hospital stays.";
      } else {
        verdict = "Yes, they can get <em>up to " + C + " a year</em>";
        sub = "It is for hospital stays, at hospitals that are part of the scheme. Income does not matter.";
      }
      rows.push(["Hospital cover a year, up to", K.cover], ["Shared with", n.state === "top" ? (v.two ? "Ask: others " + K.age + " or older" : "No one") : v.two ? "Others in the family " + K.age + " or older" : "No one now"],
        ["Cover they have now", n.state === "yes" ? "None" : n.state === "choose" ? "Keep it, or take this" : "Can stay"]);
      if (n.share) notes.push("The " + C + " is for the family’s members aged " + K.age + " or older together, not for each.");
      if (n.state === "top" && v.two) notes.push("The notes we read do not say how two people aged " + K.age + " or older share the extra cover. Ask at 14555.");
      if (has === "oth") notes.push("The rule names CGHS, ECHS and Ayushman CAPF as examples. For another scheme, such as a state one, ask at 14555.");
      if (n.state === "choose") notes.push("This card is for hospital stays. Ask what happens to doctor visits and monthly medicines if they switch, and if they can switch back.");
      if (n.state === "both" && has === "priv") notes.push("Do not stop the private policy in a hurry. A new one can be hard to get at this age.");
      if (n.state === "choose") next.push("Ask the " + (has === "oth" ? "scheme’s" : old) + " office the questions on this page before you decide.");
      next.push("Go to a hospital that is part of the scheme and ask at the Ayushman desk. Or use the Ayushman App, or type beneficiary.nha.gov.in yourself.",
        "They will need their Aadhaar there for the ID check. Do not type it on any other site.", "Keep the card with the medical papers. Before a planned stay, check that the hospital takes it.");
    }
    notes.push("The scheme authority decides. This page only compares your answers with the published rules.");

    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      hint: "<b>Scam warning:</b> never tell a caller an OTP or bank details for this card. If someone asks for money, stop and call 14555 yourself. Lost money? Call 1930 at once.",
      next: '<p><b>What to do</b></p><ul class="ay7-l"><li>' + next.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

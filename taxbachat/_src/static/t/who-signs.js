/* Who can sign the return (tools/who_signs.py). The Table in section 265 of the Income-tax Act, 2025, with rule 168 of the 2026 Rules for
   "any other person" (company and limited liability partnership). Everything shown is fixed text: the form has no free typing. */
(function () {
  var T = TB.T, SLUG = "who-signs-the-return";
  var KEEP = "Return, computation and acknowledgement", ID = "PAN and identity of the person who signs";
  var POA = ["Power of attorney that names income tax returns", "Proof of why the person could not sign"];
  var IRP = ["Appointment order of the Adjudicating Authority"], REASON = "Note of why the usual person could not sign";
  // WHO[type][situation] = [who may sign, serial number in the Table, papers, notes, needs a check]
  var WHO = {
    ind: {
      ok: ["The person", "1(i)", [], []],
      abroad: ["The person, or a holder of their power of attorney", "1", POA, ["If you can log in and e-verify from abroad, sign it yourself. The power of attorney route is for when that is not possible."]],
      mind: ["The guardian, or another person competent to act", "1(ii)", ["Guardianship order or other proof of authority", "Medical certificate"], ["The law does not say how to prove who is competent. A guardian appointed by a court or authority is the clearest case."]],
      other: ["A holder of the person’s valid power of attorney", "1(iii)", POA, ["The person must be able to understand and grant the power. If they are mentally unable, use the guardian route."]],
      minor: ["The guardian", "", ["Birth certificate", "Proof of guardianship, if not a parent"], ["The table has no line for minors. The Act treats a guardian who receives a minor’s income as answerable for it (section 303, old 160), so the guardian signs in practice.", "A minor’s income is often added to a parent’s return instead. Check that first."], true],
      dead: ["The legal heir", "", ["Death certificate", "Proof of being the legal heir", "Approval of the legal heir request on the portal"], ["The table has no line for a person who has died. The Act treats the legal representative as the taxpayer (section 302, old 159). Register as legal heir on the portal first.", "A power of attorney given by the person generally ends at death. Do not use it."], true]
    },
    huf: {
      ok: ["The karta", "2(i)", [], []],
      abroad: ["Any other adult member of the family", "2(ii)", ["Travel or residence proof of the karta", "List of family members with their ages"], ["The karta can still sign if able to do it online from abroad."]],
      mind: ["Any other adult member of the family", "2(ii)", ["Medical certificate of the karta", "List of family members with their ages"], []],
      other: ["The karta", "2", [], ["The table lets another member sign only when the karta is out of India or mentally unable. It names no other reason and no power of attorney. Ask a chartered accountant."], true],
      dead: ["The new karta", "2(i)", ["Death certificate of the old karta", "Family note or deed naming the new karta"], ["The table does not deal with a karta’s death. Who becomes karta is a matter of family law. Update the family’s PAN record and portal account first."], true]
    },
    firm: {
      ok: ["The managing partner", "8(i)", ["Partnership deed"], []],
      other: ["Any partner who is not a minor", "8(ii)", ["Partnership deed", REASON], ["The reason must be one that could not be avoided."]],
      vacant: ["Any partner who is not a minor", "8(ii)", ["Partnership deed"], []]
    },
    llp: {
      ok: ["The designated partner", "9(i)", ["Limited liability partnership agreement"], []],
      other: ["Any partner", "9(ii)", ["Limited liability partnership agreement", REASON], ["The reason must be one that could not be avoided."]],
      vacant: ["Any partner", "9(ii)", ["Limited liability partnership agreement"], []],
      ibc: ["The insolvency professional or liquidator in charge", "9(ii)", IRP, ["Rule 168 names the person appointed by the Adjudicating Authority."]]
    },
    co: {
      ok: ["The managing director", "3(i)", ["Board record of the appointment"], []],
      other: ["Any director", "3(ii)", ["Board record of the director’s appointment", REASON], ["The reason must be one that could not be avoided."]],
      vacant: ["Any director", "3(ii)", ["Board record of the director’s appointment"], []],
      nr: ["A person holding the company’s valid power of attorney", "4", ["Power of attorney from the company", "Board resolution behind it"], ["If the power of attorney was signed abroad, ask a lawyer about attestation and stamping."]],
      wind: ["The liquidator or receiver", "5", ["Appointment order of the liquidator or receiver"], ["The table says liquidator. Section 322 (old 178) uses that word for a receiver of the company’s assets too."]],
      govt: ["The principal officer of the company", "6", ["Government order taking over the management"], []],
      ibc: ["The insolvency professional appointed", "7", IRP, ["This applies once the Adjudicating Authority admits the application. Until then, the managing director signs."]]
    },
    assoc: { ok: ["Any member, or the principal officer", "12", ["Rules or bye-laws", "Resolution naming who signs"], []] },
    trust: { ok: ["A trustee, or another person competent to act", "", ["Trust deed", "Resolution of the trustees naming who signs"], ["The table does not name trusts. A trust likely falls under “other association” or “any other person”. A managing trustee named in a resolution is the usual choice."], true] },
    party: { ok: ["The chief executive officer, whatever the title", "11", ["Party record of the appointment"], []] },
    local: { ok: ["The principal officer", "10", ["Order of appointment"], []] }
  };
  var NOT = {
    ind: "A relative, employee or tax preparer without a power of attorney.", huf: "A minor member, or an outsider with a power of attorney.",
    firm: "An employee, the firm’s accountant or a minor partner.", llp: "An employee or an outside accountant.", co: "A company secretary, finance head or auditor who is not a director.",
    assoc: "An outsider who is neither a member nor the principal officer.", trust: "A beneficiary or accountant with no authority from the trustees.",
    party: "Any other office bearer.", local: "Any other officer."
  };
  var NAME = { ind: "a person", huf: "a Hindu undivided family", firm: "a firm", llp: "a limited liability partnership", co: "a company", assoc: "an association", trust: "a trust", party: "a political party", local: "a local authority" };

  function calc(v) {
    var none = { state: "", sl: "", papers: 0 }, no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var map = WHO[v.tp], st = v.st || "ok";
    if (!map) return no("Choose whose return it is.");
    var w = map[st];
    if (!w) return no("Choose a situation that fits " + NAME[v.tp] + ".");
    var papers = [KEEP, ID].concat(w[2]), notes = w[3].slice(), special = v.tp === "co" && ["nr", "wind", "govt", "ibc"].indexOf(st) >= 0;
    var rows = [["Line in the table", w[1] ? "Section 265, serial " + w[1] : "Not named"]];
    if (v.tp === "co") rows.push(["How it is verified", "Under digital signature"]);
    var verdict = "<em>" + w[0] + "</em> " + (/^Any (member|partner|director|other)|^A |^The /.test(w[0]) ? "may sign" : "signs");
    var sub = w[4] ? "The law does not spell this case out. Confirm before you file." : "For the return of " + NAME[v.tp] + ".";
    return {
      verdict: verdict, sub: sub, rows: rows,
      html: "<h3>Who should not sign</h3><p>" + (special ? "Anyone else, including a director acting only as a director." : NOT[v.tp])
        + '</p><h3>Papers to keep</h3><ol class="ws-l"><li>' + papers.join("</li><li>") + "</li></ol>",
      notes: notes,
      next: '<p><b>What to do</b></p><ul class="ws-l"><li>' + [st === "ok" ? v.tp === "ind" ? "Check every figure before you verify." : "Check that the person signing still holds that position." : "Get the authority or proof in place before the return is filed.", "Make sure the signer’s own PAN and mobile number work on the portal.",
        "Keep the papers with the return. Upload them only if asked."].join("</li><li>") + "</li></ul>",
      n: { state: w[4] ? "check" : "ok", sl: w[1], papers: papers.length },
      text: T.strip(verdict) + ". " + sub,
      csv: [["No.", "Paper to keep"]].concat(papers.map(function (p, i) { return [i + 1, p]; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function () {   // offer only the situations that fit the type chosen
      var t = document.getElementById("tp"), s = document.getElementById("st"), map = t && WHO[t.value];
      if (s) Array.prototype.forEach.call(s.options, function (o) { o.hidden = o.disabled = !!map && !map[o.value] && !o.selected; });
    }
  });
})();

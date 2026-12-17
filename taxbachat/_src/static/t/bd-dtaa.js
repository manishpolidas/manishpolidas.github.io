/* DTAA benefit checker: India's domestic rate against the treaty rate, the saving, the papers, and the credit for residents. */
(function () {
  var T = TB.T;
  var pc = function (x) { return (Math.round(x * 100) / 100) + "%"; };
  var r0 = function (x) { return Math.round(x); };

  TB.tool({
    calc: function (v) {
      var d = T.data(), c = d.countries[v.ctry], ty = d.types[v.type];
      if (!c || !ty) return { empty: true, emptySub: "Choose a country and a kind of income." };
      if (!v.amt) return { empty: true, emptySub: "Enter the amount of income to see the saving." };
      var nr = v.st !== "res", amt = v.amt;
      var cell = ty.tr ? c.cells[ty.tr] : null;
      var dom = ty.dom;

      var papers = [
        "<b>Tax residency certificate</b> from the tax authority of " + (nr ? "the country you live in" : "the country you live in (India), if the other country asks for it") + ".",
        "<b>Form 41</b> (old Form 10F), filed on the e-filing portal under Rule 75 of the Income-tax Rules, 2026.",
        "<b>A no permanent establishment declaration</b>, which payers usually ask for. Ask the payer what it needs."
      ];
      var src = "Source: " + c.src + ".";

      // Salary, pension, capital gains: no rate from the table.
      if (!ty.tr) {
        var s = ty.name + " from " + (nr ? "India" : c.name);
        var body = ty.dnote + " This tool does not give a treaty rate for it: check the treaty’s article for this income" + (v.type === "cg" ? " (capital gains)" : v.type === "sal" ? " (dependent services)" : " (pensions)") + ".";
        return {
          verdict: "Check the <em>" + TB.esc(c.name) + "</em> treaty for this income",
          sub: body,
          hint: nr ? "A treaty can take this income out of India’s tax or limit it. Until you have read the article, plan for India’s rates." : "As a resident you pay India’s tax and claim credit for tax paid in " + TB.esc(c.name) + " (sections 159 and 160; Form 67, or Form 44 as reported from 2026-27, unconfirmed).",
          html: "<ul class=\"bd-need\">" + papers.map(function (p) { return "<li>" + p + "</li>"; }).join("") + "</ul>",
          work: [["Kind of income", s, ""], ["India’s rate", ty.dnote, ""], ["Treaty rate", "Not given here: check the treaty", ""]],
          n: { dom: dom === null ? -1 : dom, treaty: -1 },
          notes: [src]
        };
      }

      var tr = cell.r;                       // null: unconfirmed
      var low = tr === null ? dom : Math.min(dom, tr);
      var taxDom = r0(amt * dom / 100);
      var res = {};
      var pieces = [["India’s own rate", pc(dom)], ["Treaty rate", tr === null ? "check the treaty" : (cell.up ? "up to " : "") + pc(tr)]];
      if (cell.lo && tr !== null) pieces.push(["Lower treaty rate, if you qualify", pc(cell.lo)]);
      var verdict, sub, saving = 0, taxLow = taxDom;
      if (tr === null) {
        verdict = "India’s rate is <em>" + pc(dom) + "</em>; check the treaty for a lower rate";
        sub = "The " + c.name + " treaty may reduce it, but this tool could not confirm a single rate: " + (cell.why || "check the treaty") + ".";
      } else if (tr < dom) {
        taxLow = r0(amt * tr / 100); saving = taxDom - taxLow;
        verdict = "The treaty rate of <em>" + pc(tr) + "</em> beats India’s " + pc(dom) + (nr ? ": you save " + T.money(saving) : "");
        sub = (cell.up ? "The treaty says at most " + pc(tr) + ", and " + pc(cell.lo) + " for some kinds. " : "") + (cell.lo ? "Qualify for the lower case and it is " + pc(cell.lo) + ": " + cell.why + "." : "");
      } else {
        verdict = "India’s own rate of <em>" + pc(dom) + "</em> is no higher than the treaty’s " + pc(tr);
        sub = "A treaty never raises tax, so India’s rate applies" + (cell.lo && cell.lo < dom ? ". The lower treaty rate of " + pc(cell.lo) + " applies if " + cell.why + "." : ".");
      }

      var work = [["Income", ty.name, amt], ["Tax at India’s rate", pc(dom) + " of " + T.money(amt) + ", before surcharge and cess", taxDom]];
      if (tr !== null) work.push(["Tax at the treaty rate", (cell.up ? "up to " : "") + pc(tr) + " of " + T.money(amt), r0(amt * tr / 100)]);
      work.push(["The lower rate you can claim", cell.lo && cell.lo < Math.min(dom, tr === null ? 100 : tr) ? pc(cell.lo) + " if you qualify, " + pc(low) + " otherwise" : pc(low), r0(amt * low / 100)]);

      var out = {
        verdict: verdict, sub: sub,
        rows: pieces.concat([["Tax at India’s rate", taxDom], tr !== null ? ["Tax at the lower rate", r0(amt * low / 100)] : null, saving ? ["You save", saving] : null]),
        hint: "<b>India’s side:</b> " + TB.esc(ty.dnote) + (cell.why && tr !== null ? " <b>Treaty:</b> " + TB.esc(cell.why) + "." : ""),
        work: work,
        n: { dom: dom, treaty: tr === null ? -1 : tr, lower: tr === null ? dom : low, taxDom: taxDom, saving: saving },
        notes: [src, "Rates are before surcharge and cess. Payers often deduct at the treaty rate without them; confirm with the payer."]
      };
      if (nr) {
        out.html = "<h3>What you need to claim it</h3><ul class=\"bd-need\">" + papers.map(function (p) { return "<li>" + p + "</li>"; }).join("") + "</ul>";
      } else {
        var cap = tr === null ? null : Math.min(tr, 100);
        var html = "<h3>How the credit works</h3><ul class=\"bd-need\"><li>India taxes this income if you are resident and ordinarily resident. " + TB.esc(c.name) + " may tax it too, up to the treaty rate.</li>" +
          "<li>You get credit for the foreign tax, up to the Indian tax on the same income, by filing Form 67 (sections 159 and 160; Form 44 is reported to replace it from tax year 2026-27 (unconfirmed)). Use the <a href=\"/taxbachat/foreign-tax-credit-calculator/\">foreign tax credit calculator</a>.</li></ul>";
        out.html = html;
        // A resident is taxed under India's own law: the treaty only caps the foreign tax India will credit.
        out.verdict = cap === null ? "As a resident you pay India’s tax; check the <em>" + TB.esc(c.name) + "</em> treaty for the credit limit" :
          "As a resident, India taxes this income and credits foreign tax up to <em>" + pc(cap) + "</em>";
        out.sub = "The treaty doesn’t lower India’s rate for a resident. It limits how much tax " + TB.esc(c.name) + " may take, and you claim credit in India for that tax, up to the Indian tax on the same income.";
        out.rows = [["India’s own rate", pc(dom)], ["Treaty cap on foreign tax", cap === null ? "check the treaty" : (cell.up ? "up to " : "") + pc(cap)], ["Tax at India’s rate", taxDom]];
        out.n.saving = 0;
        if (v.wh && cap !== null) {
          var allowedForeign = r0(amt * cap / 100), usable = Math.min(v.wh, allowedForeign), excess = Math.max(0, v.wh - allowedForeign);
          var ind = v.irate ? r0(amt * v.irate / 100) : null;
          var credit = ind === null ? usable : Math.min(usable, ind);
          out.rows.push(["Foreign tax the treaty allows", allowedForeign], ["Withheld above the treaty rate", excess], ["Credit you can claim", credit]);
          work.push(["Foreign tax withheld", "", v.wh], ["Foreign tax the treaty allows", pc(cap) + " of " + T.money(amt), allowedForeign],
            ["Credit", ind === null ? "The lower of the two (enter your Indian rate to cap it)" : "The lower of the above and the Indian tax of " + T.money(ind), credit]);
          out.n.credit = credit; out.n.excess = excess;
          if (excess) out.hint += " <b>" + T.money(excess) + " of the tax withheld abroad is above the treaty rate.</b> Claim it back from " + TB.esc(c.name) + ", not India.";
        }
      }
      return out;
    }
  });
})();

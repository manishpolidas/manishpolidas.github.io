/* Damaged property insurance gain calculator. Income-tax Act, 2025 (Gazette text):
   section 67(2): if a person "receives during any tax year any money or other assets under an insurance from an insurer
   on account of damage to, or destruction of, any capital asset, as a result of circumstances mentioned in sub-section
   (3)", (a) the gain is chargeable under "Capital gains" and is income "of the tax year in which such money or other
   asset was received"; (b) for section 72, "the value of any money or the fair market value of other assets on the date
   of such receipt shall be deemed to be the full value of the consideration".
   section 67(3): "(a) flood, typhoon, hurricane, cyclone, earthquake or any other convulsion of nature; or (b) riot or
   civil disturbance; or (c) accidental fire or explosion; or (d) action by an enemy or action taken in combating an
   enemy (whether with or without a declaration of war)". 67(4): "insurer" as in section 2(9) of the Insurance Act, 1938.
   section 72(1): full value less the cost of acquisition and of any improvement. section 2(22): personal effects and
   stock in trade are not capital assets (cars, household goods, gadgets used at home are personal effects; jewellery and
   art never are). section 66(13)(a): for a depreciated asset, "moneys payable" include "any insurance, salvage or
   compensation moneys". section 2(101)(a): short-term if held "for not more than twenty-four months". section 197(1)
   and (3): long-term at the ltcg112 rate of TB.tax.SPECIAL; a resident's land or building acquired before 23 July 2024
   may use 20% with indexation if lower (ltcg112idx). section 90(9): held before 1 April 2001, the value on that date at
   the person's option.
   Not in the Act's words, hedged on the page: the holding period is counted to the day of the damage; for part damage
   the cost to set against the money is what the person enters; indexation is to the year the money is received, and
   improvements are not indexed. Needs cii.js and prop-lib.js. See tools/insurance_gain.py. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, D = T.data() || { items: [], causes: [] };
  var I = {}, C = {};
  D.items.forEach(function (x) { I[x.id] = x; });
  D.causes.forEach(function (x) { C[x.id] = x; });
  var Y2001 = "2001-04-01", CUT = "2024-07-23", FIRST = 2026, LT_MONTHS = 24;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var rate112 = (TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0] || {}).rate;
  var rateIdx = (TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112idx"; })[0] || {}).rate;
  var pct = function (r) { return (Math.round(r * 1000) / 10) + "%"; };

  function months(a0, b0) {
    var n = (+b0.slice(0, 4) - +a0.slice(0, 4)) * 12 + (+b0.slice(5, 7) - +a0.slice(5, 7));
    if (b0 < P.addMonths(a0, n)) n--;
    return Math.max(0, n);
  }
  function held(m) {
    var y = Math.floor(m / 12), r = m % 12;
    return (y ? y + (y === 1 ? " year" : " years") : "") + (y && r ? " " : "") + (r || !y ? r + (r === 1 ? " month" : " months") : "");
  }

  // Does section 67(2) apply? Returns { ok, kind, why, notes }.
  function check(v) {
    var it = I[v.item] || I.other, use = v.use || "personal", cause = C[v.cause] || C.fire;
    var r = { item: it, cause: cause, ok: true, kind: "cap", why: "", notes: [] };
    if (use === "stock") {
      r.ok = false; r.kind = "stock";
      r.why = "Stock in trade is not a capital asset (section 2(22)), so section 67(2) does not apply. An insurance claim on stock is a business receipt, taxed with your business profit.";
      return r;
    }
    if (use === "biz" && v.dep) {
      r.ok = false; r.kind = "dep";
      r.why = "You claimed depreciation on it, so it is in a block of assets. For a depreciated asset, “moneys payable” include “any insurance, salvage or compensation moneys” (section 66(13)(a)): the money reduces the block, and the block rules decide whether there is a gain.";
      return r;
    }
    if (it.cls === "pe" && use === "personal") {
      r.ok = false; r.kind = "pe";
      r.why = "Movable things held for personal use by you or a family member who depends on you are personal effects, and personal effects are not capital assets (section 2(22)). Section 67(2) applies only to a capital asset, so an insurance claim on " + (it.id === "car" ? "your own car" : "them") + " is not a capital gain, and a shortfall is not a capital loss.";
      return r;
    }
    if (!cause.listed) {
      r.ok = false; r.kind = "cause";
      r.why = cause.id === "theft" ? "Theft or burglary is not one of the causes in section 67(3), so section 67(2) does not apply to this claim."
        : cause.id === "accident" ? "A road accident or other collision is not one of the causes in section 67(3), which names only accidental fire or explosion among accidents, so section 67(2) does not apply."
        : "Section 67(2) covers only the causes in section 67(3): flood, typhoon, hurricane, cyclone, earthquake or other convulsion of nature; riot or civil disturbance; accidental fire or explosion; and enemy action. Yours is not one of them.";
      return r;
    }
    if (v.payer === "other") {
      r.ok = false; r.kind = "payer";
      r.why = "Section 67(2) covers money or assets received “under an insurance from an insurer” (an insurer under the Insurance Act, 1938: section 67(4)). Relief from the government, or compensation from the person who caused the damage, is not covered by it.";
      return r;
    }
    if (it.id === "house") {
      r.why = "A house or other building is a capital asset; it is not a personal effect, which covers only movable things.";
      r.notes.push("Fire, flood or an earthquake damages the building, not the land under it. Enter the cost of the building alone: the land is not part of the claim.");
    } else if (it.cls === "jw") {
      r.why = it.id === "art" ? "Paintings, drawings, sculptures and other works of art are never personal effects (section 2(22)), so they are capital assets even if they hang in your home."
        : "Jewellery is never a personal effect (section 2(22)), so it is a capital asset even if you wear it.";
    } else if (use === "biz") {
      r.why = "Something used in your business or profession is not held for personal use, so it is a capital asset (section 2(22)). You said you claimed no depreciation on it.";
    } else {
      r.why = "Something kept as an investment and not used is not a personal effect, so it is a capital asset (section 2(22)).";
      r.notes.push("Whether something was held for personal use is a question of fact. Keep anything that shows how it was used.");
    }
    r.why += " It was " + (v.extent === "part" ? "damaged" : "destroyed") + " by " + cause.short + ", a cause listed in section 67(3), and the money came from an insurer: section 67(2) applies.";
    return r;
  }

  TB.tool({
    calc: function (v) {
      var c = check(v);
      if (!c.ok) {
        var out = { n: { applies: 0, cap: c.kind === "pe" || c.kind === "stock" ? 0 : 1, tax: 0 }, notes: [] };
        if (c.kind === "pe") {
          out.verdict = "<em>Not a capital asset</em>: no capital gains tax on this claim";
          out.notes.push("The same rule decides a sale: see the " + a("personal-asset-sale-checker", "personal asset sale checker") + ". If precious stones were set in it, the stones are jewellery: enter them alone as jewellery.");
        } else if (c.kind === "stock") {
          out.verdict = "<em>Not a capital gain</em>: business income";
        } else if (c.kind === "dep") {
          out.verdict = "<em>A business asset</em>: the block-of-assets rules decide";
          out.next = "<p class=\"nx\"><b>Next:</b> use the " + a("business-asset-sale-calculator", "business asset sale calculator") + ", with the insurance money as the amount received.</p>";
        } else {
          out.verdict = "<em>Section 67(2) does not apply</em> to this claim";
          out.notes.push("Whether the loss of a capital asset in this way is taxed some other way is not settled by the text this page read. Ask a chartered accountant before you file.");
        }
        out.sub = c.why;
        out.work = [["Capital asset?", c.kind === "pe" ? "No: a personal effect" : c.kind === "stock" ? "No: stock in trade" : "Yes", ""],
          ["Does section 67(2) apply?", c.why, ""]];
        if (v.pay > 0) out.rows = [["Insurance money", v.pay], ["Capital gains tax under section 67(2)", 0]];
        out.hint = "Information, not advice. The answer rests on your answers about the item, the cause and who paid.";
        out.text = T.strip(out.verdict) + ". " + c.why;
        return out;
      }

      var need = [];
      if (!P.valid(v.bdate)) need.push(v.acq === "gift" ? "the date the previous owner got it" : "the date you bought it");
      if (!(v.cost > 0) && !(v.fmv01 > 0)) need.push(v.acq === "gift" ? "the previous owner’s cost" : "what it cost");
      if (!P.valid(v.ddate)) need.push("the date of the damage");
      if (!P.valid(v.rdate)) need.push("the date you received the money");
      if (!(v.pay > 0)) need.push("the insurance money");
      if (need.length) return { empty: true, emptySub: "Section 67(2) applies. " + c.why + " Enter " + need.join(", ") + " to see the gain and tax." };
      if (v.ddate < v.bdate) return { empty: true, emptySub: "The date of the damage is before the date it was bought. Check both dates." };
      if (v.rdate < v.ddate) return { empty: true, emptySub: "The money was received before the damage. Check both dates." };
      var rfy = P.fy(v.rdate), year = P.yearName(rfy);
      if (rfy < FIRST) return { empty: true, emptySub: "Taxed in tax year " + year + ", the year the money was received. That year is under the Income-tax Act, 1961 (section 45(1A), now 67(2)); this page works out the tax only for money received from 1 April 2026." };
      if (rfy > P.LATEST) return { empty: true, emptySub: "Taxed in tax year " + year + ", the year the money will be received (section 67(2)(a)). This page works out the tax only for money received up to 31 March " + (P.LATEST + 1) + "." };

      var paid = P.pos(v.cost), cost = paid, used01 = false, imp = P.pos(v.imp);
      if (v.bdate < Y2001 && v.fmv01 > cost) { cost = v.fmv01; used01 = true; }
      var full = v.pay, gain = full - cost - imp;
      var m = months(v.bdate, v.ddate), lt = P.longer(v.bdate, v.ddate, LT_MONTHS);
      var ltR = P.longer(v.bdate, v.rdate, LT_MONTHS);
      var holdTxt = "Held " + held(m) + " up to the damage" + (v.acq === "gift" ? ", counting the previous owner’s time" : "") + ": " + (lt ? "more than 24 months, so long-term" : "24 months or less, so short-term") + " (section 2(101)).";
      var notes = c.notes.slice(), res = v.res !== "nr";
      notes.unshift("Taxed in tax year " + year + ", the year the money was received, whatever year the damage happened (section 67(2)(a)).");
      if (lt !== ltR) notes.push("Counted to the day you received the money instead, it would be " + (ltR ? "long-term" : "short-term") + ". The Act does not say which day ends the holding period for section 67(2); this page uses the day of the damage. Ask a chartered accountant if it matters.");
      if (v.extent === "part") notes.push("Part damage: the Act does not say how much of the cost to set against the money. This page deducts the cost you entered; enter the cost of the damaged part if you can work it out, and ask a chartered accountant.");
      if (v.acq === "gift") notes.push("Gift, will or inheritance: the previous owner’s cost and holding period count as yours. The " + a("inherited-gifted-asset-cost-finder", "inherited or gifted asset cost finder") + " works them out.");
      if (v.bdate < Y2001 && !used01) notes.push("Owned before 1 April 2001? Its value on that date can replace the cost if higher (section 90(9)): enter it in the 2001 box.");

      var work = [["Does section 67(2) apply?", c.why, ""],
        ["Insurance money", "Money, plus the market value of anything given instead, on the day received (section 67(2)(b))", full],
        [used01 ? "Cost: the 1 April 2001 value" : "Cost", used01 ? "Higher than the cost of " + M(paid) : v.acq === "gift" ? "The previous owner’s cost" : "What you paid", -cost]];
      if (imp) work.push(["Improvements", "", -imp]);
      work.push([gain < 0 ? "Loss" : "Gain", holdTxt, gain]);
      var out = { n: { applies: 1, cap: 1, gain: Math.round(gain), cost: cost, lt: lt ? 1 : 0, months: m, fy: rfy, tax: 0, idx: 0 }, notes: notes };

      if (gain <= 0) {
        out.verdict = gain === 0 ? "Section 67(2) applies, but <em>no gain</em>: no tax" : "Section 67(2) applies: a <em>" + (lt ? "long-term" : "short-term") + " loss of " + M(-gain) + "</em>";
        out.sub = (gain < 0 ? "A " + (lt ? "long-term loss can be set off against long-term gains only" : "short-term loss can be set off against any capital gain") + ", and carried forward 8 years if your return is filed on time. " : "") + "It belongs to tax year " + year + ".";
        if (gain < 0) out.next = "<p class=\"nx\"><b>Next:</b> keep track of it in the " + a("loss-carry-forward-register", "loss carry-forward register") + ".</p>";
        out.work = work;
        out.rows = [["Insurance money", full], ["Cost and improvements", cost + imp], [gain < 0 ? "Loss" : "Gain", gain]];
        out.text = T.strip(out.verdict) + ".";
        return out;
      }

      var base = P.income(v, year), tax, useIdx = false;
      if (!lt) {
        tax = P.extra(base, { other: gain }).tax;
        work.push(["Tax at slab rates", "Tax on your income with the gain, less tax without it, with cess", tax]);
      } else {
        var eN = P.extra(base, { ltcg112: gain }), eI = null;
        var elig = it_building(c) && res && v.acq !== "gift" && v.bdate < CUT;
        if (elig) {
          var baseFy = used01 ? 2001 : Math.max(2001, P.fy(v.bdate)), ciiB = P.CII[baseFy], ciiS = P.CII[rfy];
          var idxCost = cost * ciiS / ciiB, gainIdx = full - idxCost - imp;
          eI = P.extra(base, { ltcg112idx: Math.max(0, gainIdx) });
          useIdx = eI.tax < eN.tax;
          out.n.taxFlat = eN.tax; out.n.taxIdx = eI.tax; out.n.gainIdx = Math.round(gainIdx); out.n.idxCost = Math.round(idxCost);
          work.push(["Index the cost", "Cost × " + ciiS + " ÷ " + ciiB + ": the index for " + year + " over " + (baseFy === 2001 ? "2001-02, the base year" : P.yearName(baseFy)), -Math.round(idxCost)]);
          work.push(["Gain with indexation", "Improvements not indexed here", Math.round(gainIdx)]);
          work.push(["Extra tax at " + pct(rate112) + " without indexation", "With cess", eN.tax]);
          work.push(["Extra tax at " + pct(rateIdx) + " with indexation", "With cess", eI.tax]);
          out.cmp = [
            { label: pct(rate112) + ", no indexation", value: M(eN.tax), win: !useIdx, rows: [["Gain", gain], ["Extra tax, with cess", eN.tax]] },
            { label: pct(rateIdx) + ", with indexation", value: M(eI.tax), win: useIdx, rows: [["Indexed cost", Math.round(idxCost)], ["Gain", Math.max(0, Math.round(gainIdx))], ["Extra tax, with cess", eI.tax]] }
          ];
          notes.push("A resident’s building acquired before 23 July 2024: the tax is the lower of " + pct(rate112) + " without indexation and " + pct(rateIdx) + " with indexation (section 197(3)). This page indexes to the year the money was received and does not index improvements: the " + a("property-capital-gains-calculator", "property capital gains calculator") + " indexes them year by year.");
        } else if (it_building(c) && res && v.acq === "gift" && v.bdate < CUT) {
          notes.push("For a building you got by gift or inheritance, the indexation choice depends on when you received it: compare with the " + a("property-capital-gains-calculator", "property capital gains calculator") + ".");
        }
        tax = useIdx ? eI.tax : eN.tax;
        out.n.idx = useIdx ? 1 : 0;
        work.push([useIdx ? "You pay the lower: " + pct(rateIdx) + " with indexation" : "Tax at " + pct(rate112), "Tax on your income with the gain, less tax without it, with cess", tax]);
      }
      out.n.tax = tax;
      out.verdict = "Taxed in " + year + ": <em>" + M(tax) + "</em> extra tax on a " + (lt ? "long-term" : "short-term") + " gain of " + M(gain);
      out.sub = c.why + " " + holdTxt + (lt ? (useIdx ? " The lower tax is at " + pct(rateIdx) + " with indexation." : " Taxed at " + pct(rate112) + " (section 197).") : " Taxed at your slab rates.");
      out.work = work;
      out.rows = [["Insurance money", full], ["Cost and improvements", cost + imp], [lt ? "Long-term gain" : "Short-term gain", gain], ["Extra tax, with cess", tax]];
      notes.push("The tax shown is the extra tax the gain adds to your other income in tax year " + year + ", with cess. Pay it as advance tax if it is due.");
      notes.push("Whether buying a new house or bonds with the money can save the tax on this gain is not worked out here.");
      out.next = "<p class=\"nx\"><b>Next:</b> " + a("advance-tax-calculator", "advance tax on the gain") + " · " + a("capital-gain-type-finder", "check the holding period") + "</p>";
      out.share = "Tax on an insurance claim for " + c.item.name.toLowerCase() + ": " + M(tax) + " in " + year + ".";
      out.text = T.strip(out.verdict) + ". " + holdTxt;
      return out;
    }
  });

  function it_building(c) { return c.item.id === "house"; }
})();

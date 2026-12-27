/* Property into an HUF (tools/huf_property_clubbing.py): Income-tax Act, 2025, section 99(3) (own property turned into family
   property: income is the individual's; after a partition the spouse's share too), 99(4) (on or before 31 December 1969) and
   315(8) (a partial partition after 31 December 1978 is ignored). Extra tax: TB.tax.compute with the income less without. */
(function () {
  var T = TB.T, P = TB.prop, CAP = 1e13;
  var M = function (n) { return n < 0 ? "−" + T.money(-n) : T.money(n); };

  P.add("property-into-huf-clubbing-checker", {
    calc: function (v) {
      var D = T.data(), no = function (s) { return { empty: true, emptySub: s }; };
      var inc = +v.inc || 0, st = P.pos(v.st), lt = P.pos(v.lt), lt2 = P.pos(v.lt2), own = P.pos(v.g_inc), val = P.pos(v.val), paid = P.pos(v.paid);
      var sp = P.pos(v.h_sp), me = P.pos(v.h_me), mn = P.pos(v.h_min), oth = P.pos(v.h_oth), reg = v.g_reg === "old" ? "old" : "new";
      if (Math.max(Math.abs(inc), st, lt, lt2, own, val, paid, sp, me, mn, oth) > CAP) return no("Enter smaller amounts. One of these is too large to work with.");
      var part = v.part === "total" || v.part === "partial" ? v.part : "none", notes = [], hint = [], todo = [];
      var cd = P.valid(v.cdate) ? v.cdate : "", pd = part !== "none" && P.valid(v.pdate) ? v.pdate : "";
      if (cd > D.end) return no("Choose a date on or before " + P.day(D.end) + " for when it went into the HUF.");
      if (pd > D.end) return no("Choose a partition date on or before " + P.day(D.end) + ".");
      if (cd && pd && pd < cd) return no("Choose a partition date after the property went in. Check both dates.");
      if (part === "none") {
        if (sp || me || mn || oth) notes.push("The shares after a partition are not counted, because you said the HUF has not been divided.");
        sp = me = mn = oth = 0;
      }
      if (!inc && !st && !lt && !lt2 && !sp && !me && !mn && !oth) return no(part === "none" ? "Enter what the property earned this year." : "Enter what the property earned this year, before or after the partition.");
      if (pd && pd <= D.start && (inc || st || lt || lt2) && part === "total") hint.push("<b>The HUF was divided before this tax year.</b> Income from this year belongs in the shares after the partition, not in the HUF’s part.");

      // Does section 99(3) apply at all?
      var full = val > 0 && paid >= val, old = cd && cd <= "1969-12-31", why, code;
      if (v.src === "huf") { code = "family"; why = "It was already the family’s property, so you did not convert it."; }
      else if (old) { code = "pre69"; why = "It went in on or before 31 December 1969 (section 99(4))."; }
      else if (full) { code = "paid"; why = "The HUF paid you at least what it was worth."; }
      else { code = "club"; why = "It was your own property and the HUF did not pay its full value (section 99(3))."; }
      var club = code === "club";
      if (club && paid) {
        if (!val) hint.push("<b>Enter what it was worth.</b> If the HUF paid the full value, the rule does not apply.");
        else notes.push("The HUF paid " + M(paid) + " of " + M(val) + ". Whether only part of the income should then be yours is not settled, so all of it is counted.");
      }

      var slab = 0, g = { st: 0, lt: 0, lt2: 0 }, hufs = 0, minor = 0, others = 0, unset = 0, t = [];
      var add = function (label, amt, who, reason) { if (amt) t.push([label, M(amt), who, reason]); };
      var W = club ? "You" : "The HUF", R = club ? "Section 99(3)(i)" : "The HUF’s own income";
      add("Rent, interest and dividends, held by the HUF", inc, W, R);
      add("Short-term gain on shares", st, W, R);
      add("Long-term gain on shares", lt, W, R);
      add("Long-term gain on other assets", lt2, W, R);
      if (club) { slab += inc; g = { st: st, lt: lt, lt2: lt2 }; } else hufs = inc + st + lt + lt2;

      var ignored = part === "partial" && !(pd && pd <= "1978-12-31");   // 315(8): the family is assessed as if undivided
      add("Your own share after the partition", me, ignored && !club ? "The HUF" : "You", ignored ? "Partial partition ignored" : "You own it");
      if (ignored && !club) hufs += me; else slab += me;
      add("Your spouse’s share", sp, club ? "You" : ignored ? "The HUF" : "Your spouse", club ? "Section 99(3)(ii)" : ignored ? "Partial partition ignored" : "The rule does not apply");
      if (club) slab += sp; else if (ignored) hufs += sp; else others += sp;
      if (ignored) {
        add("Shares of children and other members", mn + oth, club ? "You, not settled" : "The HUF", "Partial partition ignored");
        if (club) { slab += mn + oth; unset = mn + oth; } else hufs += mn + oth;
        if (unset) hint.push("<b>" + M(unset) + " of this is not settled.</b> Partial partitions after 1978 are ignored for the family’s tax, so the other members’ shares are counted as yours. Ask a chartered accountant.");
      } else {
        add("Shares of your minor children", mn, "The parent with the higher income", "Section 99(1)(c)");
        add("Shares of adult children and others", oth, "Each member", "Their own property now");
        minor = mn; others += oth;
        if (mn) notes.push("A minor child’s share normally goes to the parent with the higher income. If that is you, it adds to the tax shown here.");
      }

      var mine = slab + g.st + g.lt + g.lt2, loss = slab < 0, w0 = null, w1 = null, extra = 0;
      if (mine > 0 && !loss) {
        w0 = TB.tax.compute({ regime: reg, year: D.year, other: own });
        w1 = TB.tax.compute({ regime: reg, year: D.year, other: own + slab, stcg111a: g.st, ltcg112a: g.lt, ltcg112: g.lt2 });
        extra = Math.max(0, w1.total - w0.total);
      }
      var verdict, sub = why;
      if (loss) {
        verdict = "A loss of <em>" + M(-slab) + "</em> comes to you";
        sub += " Income includes a loss. How far you can use it depends on your other income, so no tax is shown.";
      } else if (mine > 0) verdict = "<em>" + M(mine) + "</em> is taxed as yours: <em>" + M(extra) + "</em> more tax";
      else verdict = club ? "None of this year’s income is <em>yours</em>" : "The income is <em>not yours</em> under this rule";

      var rows = [["Taxed as yours", mine]];
      if (hufs) rows.push(["Taxed on the HUF", hufs]);
      if (minor) rows.push(["Minor children’s shares", minor]);
      if (others) rows.push(["Taxed on other members", others]);
      if (w1) rows.push(["Your extra tax", extra]);
      if (club) rows.push(["Yours from", cd ? P.day(cd) : "The date it went in"]);
      var work = w1 ? [["Income counted as yours", why, mine], ["Your tax without it", "On " + M(own) + ", " + reg + " regime", w0.total],
        ["Your tax with it", "On " + M(own + mine), w1.total], ["Extra tax", "The difference", extra]] : [];
      if (g.lt2) notes.push("The gain on land, a house or gold is taxed without indexation here. A house or land bought before 23 July 2024 may have a choice: use the property calculator.");

      if (club) {
        todo.push("Show the income marked “You” in your own return and leave it out of the HUF’s.", "Keep the paper that shows when and how the property went into the HUF.");
        if (part === "none") todo.push("Track what the HUF buys if it sells this property. The same rule follows the money.");
      } else if (code === "paid") todo.push("Keep the valuation and the bank record of what the HUF paid. The sale to the HUF may be taxable for you.");
      else todo.push("Keep the papers that show " + (old ? "the date it went in." : "it was family property."));
      if (part === "total") todo.push("If the HUF files returns, claim the partition at its assessment. Until the Assessing Officer records it, the family is treated as undivided.");
      var head = ["Income", "Amount", "Taxed on", "Why"];
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: t }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { code: code, mine: mine, extra: extra, huf: hufs, minor: minor, others: others, unset: unset },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: [["Item", "Value"]].concat(rows, [head], t)
      };
    }
  });
})();

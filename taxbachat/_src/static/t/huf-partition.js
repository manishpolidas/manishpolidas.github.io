/* HUF partition checker. Income-tax Act, 2025 (Gazette text), section 315 (old 171): a family assessed as undivided
   stays an HUF until the Assessing Officer records a finding of partition (315(1) to (3)); "partition" needs a
   physical division of property that admits of one, or such division as it admits of; a division of income only, or
   a mere severance of status, is not one (315(10)(a)); a partial partition after 31 December 1978 is not inquired
   into and the family is assessed as if it had not happened (315(8)). Liability: income to the date of partition is
   the HUF's, members jointly and severally liable (315(4) to (7)); several liability by the portion of property
   allotted (315(9)). Distribution on partition is not a transfer (70(1)(a)) nor a taxable gift (92(3)(g)); the member's
   cost is the previous owner's plus improvements (73(1) Table item 1) and the holding period includes the previous
   owner's (2(101)(c)(B)(I)). The chain walk-back and the 1 April 2001 value are left to
   inherited-gifted-asset-cost-finder (linked with the asset's figures). See tools/huf_partition.py.
   n.rec: 0 not recognised or not a partition; 1 recognised (finding recorded); 2 can be recognised once a finding is
   recorded; 3 family never assessed as an HUF (section 315 not in its words). n.why: "income", "status", "partial",
   "old", "ok". */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, D = T.data() || { assets: [] };
  var A = {};
  D.assets.forEach(function (x) { A[x.id] = x; });
  var CUT = "1978-12-31", Y2001 = "2001-04-01", Y2018 = "2018-02-01";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var SRC = { buy: "bought or built by the HUF", anc: "inherited by the family", conv: "put in by a member (section 99(3))" };

  function nextDay(iso) {
    var t = new Date(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10) + 1));
    return t.toISOString().slice(0, 10);
  }
  function finder(as, x, pdate) {
    var q = { asset: as.id, route: "part", rdate: pdate };
    if (x.src === "buy") { q.h1 = "buy"; if (x.d) q.d1 = x.d; if (x.c) q.c1 = x.c; if (x.i) q.i1 = x.i; }
    else { q.h1 = "chain"; q.h2 = "buy"; if (x.d) q.d2 = x.d; if (x.c) q.c2 = x.c; if (x.i) q.i2 = x.i; }
    return "../inherited-gifted-asset-cost-finder/?" + Object.keys(q).map(function (k) { return k + "=" + encodeURIComponent(q[k]); }).join("&");
  }
  function docs(any99, anyLand, rec) {
    var d = ["The partition deed or memorandum, signed by all members, with the date and who got which asset" + (anyLand ? "; registered and stamped where state law needs it for land or a house" : "") + ".",
      "The HUF’s PAN, its returns and assessment orders" + (rec ? ", and the notice and finding under section 315" : "") + ".",
      "For each asset: the purchase deed, invoice or contract note of the last owner who bought it, and bills for improvements.",
      "The record that moved each asset into the member’s name: mutation of land records, society share certificate, transmission letter and demat statement.",
      "A valuation of what each member got at the partition: it also fixes each member’s share of the family’s unpaid tax (section 315(9))."];
    if (any99) d.push("For property a member put into the HUF: the declaration putting it into the common stock.");
    return d;
  }

  TB.tool({
    calc: function (v) {
      var kind = v.kind === "partial" ? "partial" : "total", how = { phys: 1, value: 1, income: 1, status: 1 }[v.how] ? v.how : "phys";
      var assessed = v.assessed !== "no", claim = { none: 1, pending: 1, found: 1 }[v.claim] ? v.claim : "none";
      if (!P.valid(v.pdate)) return { empty: true, emptySub: "Enter the date of the partition: it decides the tax year and whether a partial partition can count." };
      var pd = v.pdate, fy = P.fy(pd), yn = P.yearName(fy), dues = P.pos(v.dues);
      var rows = [], work = [], notes = [], sub = [], rec, why, verdict;

      // 1. Is it a partition at all (section 315(10)(a))?
      if (how === "income" || how === "status") {
        rec = 0; why = how;
        verdict = "<em>Not a partition</em> for income-tax";
        sub.push(how === "income"
          ? "Sharing out the income while the property stays joint is not a partition: “a physical division of the income without a physical division of the property producing the income shall not be deemed to be a partition” (section 315(10)(a)(i))."
          : "Declaring that the members are separate, without dividing the property, is not a partition: “a mere severance of status shall not be deemed to be a partition” (section 315(10)(a)(ii)).");
        sub.push("The family goes on being assessed as an HUF (section 315(1)), and the property and its income stay the HUF’s.");
        work.push(["What was done", how === "income" ? "Only the income is shared" : "Severance of status only", ""]);
        work.push(["Section 315(10)(a)", "Not a partition", ""]);
        rows = [["Partition recognised", "No"], ["Rule", how === "income" ? "Section 315(10)(a)(i)" : "Section 315(10)(a)(ii)"], ["Assessed as", "The HUF, as before"]];
        notes.push("To make it a partition, the property itself has to be divided: physically where it can be, or as far as it allows where it can’t (sale and sharing of the money, or one member taking it and paying the others).");
        if (kind === "partial" && pd > CUT) notes.push("Even with the property divided, a partial partition after 31 December 1978 is not recognised (section 315(8)).");
        return {
          verdict: verdict, sub: sub.join(" "), rows: rows, work: work, notes: notes,
          n: { rec: 0, why: why, part: kind === "partial" ? 1 : 0, gain: 0, assets: 0, fy: fy },
          next: "<p class=\"nx\"><b>Next:</b> the " + a("huf-tax-calculator", "HUF’s own tax") + " for " + yn + ".</p>",
          share: "HUF partition: not a partition for income-tax (section 315(10)(a))."
        };
      }

      // 2. Partial after 1978, or recognisable.
      if (kind === "partial" && pd > CUT) {
        rec = 0; why = "partial";
        verdict = "<em>Partial partition not recognised</em>: the HUF is assessed as before";
        sub.push("A partial partition after 31 December 1978 is not inquired into, any finding that it took place is null and void, and the family goes on being assessed as if it had not happened (section 315(8)(a) and (b)).");
        sub.push("The members and the family are jointly and severally liable for the family’s tax for any period, before or after it (section 315(8)(c)).");
        rows = [["Partition recognised", "No"], ["Rule", "Section 315(8)"], ["Assessed as", "The HUF, as if no partial partition"]];
        work.push(["Partial partition on " + P.day(pd), "After 31 December 1978: section 315(8)", ""]);
      } else if (kind === "partial") {
        rec = 2; why = "old";
        verdict = "<em>Partial partition before 1979</em>: a finding could be recorded";
        sub.push("Section 315(8) shuts out only partial partitions after 31 December 1978. An older one was open to the inquiry and finding in section 315(2) and (3); whether one was recorded then is a matter of the family’s old records.");
        rows = [["Partition recognised", claim === "found" ? "Yes, on the finding" : "Only if a finding was recorded"], ["Rule", "Section 315(2), (3) and (8)"]];
        work.push(["Partial partition on " + P.day(pd), "On or before 31 December 1978: section 315(8) does not apply", ""]);
        notes.push("A partition this old is not worked through here: check the family’s assessment records with a chartered accountant.");
      } else if (!assessed) {
        rec = 3; why = "ok";
        verdict = "<em>A total partition</em>, of a family never assessed as an HUF";
        sub.push("The property was divided, which is what section 315(10)(a) asks. But section 315 speaks of a family “hitherto assessed as undivided”: for a family that never filed as an HUF, the inquiry and finding are not in its words. Ask a chartered accountant how the partition is shown.");
        rows = [["Partition", "Total, property divided"], ["Section 315 finding", "Not in its words: family never assessed"]];
        work.push(["Family assessed as an HUF", "No", ""]);
      } else {
        why = "ok"; rec = claim === "found" ? 1 : 2;
        verdict = claim === "found" ? "<em>Total partition recognised</em> from " + P.day(pd)
          : "<em>Total partition</em>: recognised once the Assessing Officer records a finding";
        sub.push(claim === "found"
          ? "A finding of total partition has been recorded, so from " + P.day(pd) + " the family is no longer assessed as an HUF (section 315(1) and (3))."
          : "The property was divided as section 315(10)(a) asks. Until a finding is recorded the family is still deemed an HUF (section 315(1)). A member claims the partition when the HUF is assessed; the Assessing Officer gives notice to all members, inquires and records the finding and its date (section 315(2) and (3))" + (claim === "pending" ? ": that is where you are now." : "."));
        rows = [["Partition recognised", claim === "found" ? "Yes" : "After the finding"], ["Rule", "Section 315(1) to (3)"], ["Date of partition", P.day(pd)]];
        work.push(["What was done", how === "phys" ? "Physical division of the property" : "Division as far as the property allows", ""]);
        work.push(["Section 315(10)(a)", "A partition", ""]);
        work.push(["Finding", claim === "found" ? "Recorded" : claim === "pending" ? "Claimed; inquiry going on" : "Not yet claimed", ""]);
      }

      // 3. The assets: no gain on distribution; each member's cost and holding period.
      var list = T.list(v, "as"), out = [], vals = {}, costs = {}, totV = 0, any99 = 0, anyLand = 0, pre01 = 0, pre18 = 0, missing = 0, links = [];
      list.forEach(function (r) {
        var as = A[r.at] || A.land, m = /^[A-F]$/.test(r.am || "") ? r.am : "A", src = SRC[r.as] ? r.as : "buy";
        var d = P.valid(r.ad) ? r.ad : "", c = P.pos(r.ac), im = P.pos(r.ai), val = P.pos(r.av);
        if (!d && !c && !im && !val) return;
        var x = { as: as, m: m, src: src, d: d, c: c, i: im, val: val };
        out.push(x);
        totV += val; vals[m] = (vals[m] || 0) + val;
        if (src === "conv") any99 = 1;
        if (as.id === "land") anyLand = 1;
        if (!d || !c) missing++;
        if (d && d < Y2001) pre01 = 1;
        if (d && as.id === "list" && d < Y2018) pre18 = 1;
      });
      var table = null, n = { rec: rec, why: why, part: kind === "partial" ? 1 : 0, gain: 0, assets: out.length, fy: fy, total: 0, liab: 0 };
      if (out.length) {
        var head = ["Asset", "Member", "Cost carried over", "Holding from", P.valid(v.sdate) ? "On " + P.day(v.sdate) : "Long-term from"];
        var trs = [];
        out.forEach(function (x, k) {
          var cost = x.c + x.i, lt = x.as.lt, ltFrom = x.d ? nextDay(P.addMonths(x.d, lt)) : "";
          costs[x.m] = (costs[x.m] || 0) + cost;
          n["cost_" + (k + 1)] = cost;
          var last;
          if (!x.d) { last = "Enter the date"; n["lt_" + (k + 1)] = -1; }
          else if (P.valid(v.sdate)) { var L = P.longer(x.d, v.sdate, lt); last = L ? "Long-term" : "Short-term"; n["lt_" + (k + 1)] = L ? 1 : 0; }
          else { last = P.day(ltFrom); n["lt_" + (k + 1)] = -1; }
          trs.push([x.as.name + " (" + SRC[x.src] + ")", "Member " + x.m, x.c ? cost : "Enter the cost", x.d ? P.day(x.d) : "Enter the date", last]);
          if (x.src !== "buy" || (x.d && x.d < Y2001)) links.push("<a href=\"" + finder(x.as, x, pd) + "\">asset " + (k + 1) + " (" + x.as.name.toLowerCase() + ")</a>");
        });
        table = { head: head, rows: trs };
        Object.keys(costs).sort().forEach(function (m) { n["m" + m + "_cost"] = costs[m]; n.total += costs[m]; });
        work.push(["Gain to the HUF on sharing out the assets", "Not a transfer: section 70(1)(a)", 0]);
        work.push(["Income to the members on receiving them", "Not a gift taxed as income: section 92(3)(g)", 0]);
        notes.push("Each member’s cost is what the previous owner paid plus improvements by the previous owner or the member (section 73(1), Table item 1); the holding period includes the previous owner’s (section 2(101)(c)(B)(I)). For an asset the HUF bought, the previous owner is the HUF. Land, gold and unlisted shares are long-term after more than 24 months, listed shares and equity fund units after more than 12 (section 2(101)).");
        if (out.some(function (x) { return x.src !== "buy"; })) notes.push("For an asset the family inherited, or a member put into the HUF, the previous owner is the last one who bought it (section 73(2)(a)): the table uses the date and cost you entered for that owner. The " + a("inherited-gifted-asset-cost-finder", "inherited or gifted asset cost finder") + " walks the chain owner by owner.");
        if (pre01) notes.push("An asset the previous owner got before 1 April 2001 can use its fair market value on that date instead of the cost (section 90(9)(b)), and only improvements from that date count (section 90(1)(b)). The table shows the cost as entered.");
        if (links.length) notes.push("Open the cost finder with the figures filled in: " + links.join(", ") + ".");
        if (pre18) notes.push("Listed shares or equity fund units bought before 1 February 2018 can have their cost stepped up to the 31 January 2018 price (section 90(7)): see the " + a("share-capital-gains-calculator", "share capital gains calculator") + ".");
        if (missing) notes.push("Some assets have no date or cost yet: enter them to see the cost and holding period.");
        if (rec === 0) notes.push("Section 70(1)(a) names a “total or partial partition” without referring to section 315, so the sharing out is read as not a transfer. But with the partial partition not recognised, the income from this property may still be assessed in the HUF’s hands (section 315(8)(b)): the costs above are for a later sale by the member.");
      }
      if (any99) notes.push("Property a member put into the HUF: income from the part his spouse gets on the partition is still his (section 99(3)(ii)). See the " + a("whose-income-is-it-clubbing-checker", "clubbing checker") + ".");

      // 4. Liability for the family's tax.
      var liab = [];
      if (rec === 0) liab.push("Each member or group of members and the family are jointly and severally liable for any tax, penalty, interest, fine or other sum payable by the family, for any period before or after the partial partition (section 315(8)(c)).");
      else {
        liab.push("The HUF’s income from 1 April " + fy + " to " + P.day(pd) + " is assessed as if no partition had taken place, and each member or group of members is jointly and severally liable for the tax on it (section 315(4); 315(5) applies the same if the partition is found to be after the tax year). The HUF still files its return for " + yn + ".");
        liab.push("If the Assessing Officer finds after an assessment that the family had already partitioned, the tax is recovered from everyone who was a member before the partition, jointly and severally; penalty, interest and fines too (section 315(6) and (7)).");
        if (rec === 1 || rec === 2) liab.push("After a finding of total partition, notices about the HUF’s income go to its last karta, or, if he has died, to all adult members (section 503(1)).");
      }
      if (dues > 0) {
        n.liab = dues;
        if (totV > 0) {
          var sh = [];
          Object.keys(vals).sort().forEach(function (m) { var s = Math.round(dues * vals[m] / totV); n["m" + m + "_liab"] = s; sh.push("Member " + m + " " + M(s)); });
          liab.push("Each member’s several share of the " + M(dues) + " is worked out by the portion of the family property allotted to him (section 315(9)): " + sh.join(", ") + ". Jointly, though, any of them can be asked for all of it.");
          rows.push(["Family tax unpaid", dues]);
        } else liab.push("Enter each asset’s value at the partition to see how the " + M(dues) + " is shared under section 315(9). Jointly, any member can be asked for all of it.");
      }

      var html = "";
      if (table) html += "<h3>What each member carries</h3>" + T.table(table);
      html += "<h3>Who stays liable</h3><ul class=\"hpc-s\">" + liab.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
      html += "<h3>Papers to keep</h3><ul class=\"hpc-s\">" + docs(any99, anyLand, rec !== 0).map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
      if (out.length) rows.push(["Gain on sharing out the assets", "None: section 70(1)(a)"]);
      Object.keys(costs).sort().forEach(function (m) { rows.push(["Member " + m + ": cost carried over", costs[m]]); });

      return {
        verdict: verdict, sub: sub.join(" "), rows: rows, work: work, notes: notes, html: html, n: n,
        next: "<p class=\"nx\"><b>Next:</b> the " + a("huf-tax-calculator", "HUF’s tax") + " for " + yn + " up to the partition; for a member’s later sale, " +
          a("capital-gain-type-finder", "short-term or long-term") + " and the " + a("inherited-gifted-asset-cost-finder", "cost finder") + ".</p>",
        share: "HUF partition: " + T.strip(verdict) + "."
      };
    }
  });
})();

/* Corporate action cost calculator: the cost and holding date of each lot after a bonus issue, a rights issue or a
   demerger, under the Income-tax Act, 2025 (tools/corporate_action.py has the quotes and Gazette pages).
   Bonus: cost nil (section 90(6)(d)), held from the date of allotment (2(101)(c)(C)(IV)).
   Rights taken: cost = the amount paid (90(6)(c)), held from the date of allotment (2(101)(c)(C)(II)).
   Rights entitlement sold or given up: cost nil (90(6)(b)), held from the date of the offer (2(101)(c)(C)(III)).
   Demerger: new company's shares cost A x B / C (section 73(1), Table: Sl. No. 14), the original shares keep A less
   that (Sl. No. 15); both held from the original purchase date (2(101)(c)(B)(III)).
   Long-term: more than 12 months for shares listed in India, else more than 24 (2(101)(a), (b)), counted as on the
   gain type finder (gain-type.js): a sale on the anniversary is still short-term, long-term starts the day after.
   Fractions of a share are left out (companies usually pay cash for them). */
(function () {
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function ymd(s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ""); if (!m) return null; var a = [+m[1], +m[2], +m[3]], t = new Date(Date.UTC(a[0], a[1] - 1, a[2])); return t.getUTCMonth() === a[1] - 1 && t.getUTCDate() === a[2] ? a : null; }
  function day(s) { var a = ymd(s); return Date.UTC(a[0], a[1] - 1, a[2]) / 864e5; }
  function iso(d) { return new Date(d * 864e5).toISOString().slice(0, 10); }
  function addMonths(s, n) {
    var a = ymd(s), t = a[1] - 1 + n, y = a[0] + Math.floor(t / 12), m = ((t % 12) + 12) % 12;
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return iso(Date.UTC(y, m, Math.min(a[2], last)) / 864e5);
  }
  function words(s) { var a = ymd(s); return a ? a[2] + " " + MON[a[1] - 1] + " " + a[0] : ""; }
  function num8(s) { return +s.replace(/-/g, ""); }
  // The first day a lot bought on s is long-term: the day after n months on.
  function ltFrom(s, n) { return iso(day(addMonths(s, n)) + 1); }
  var money = function (n) { return TB.T.money(n); };
  function grp(n) { return TB.inr(n, true).slice(1); }
  // An amount with paise: ₹1,234.56.
  function paise(x) { var p = Math.round(x * 100), r = p % 100; return "₹" + grp(Math.floor(p / 100)) + "." + (r < 10 ? "0" : "") + r; }
  // A typed figure with up to 2 decimals and Indian grouping: 1,234.5.
  function fig(x) { var p = Math.round(x * 100), r = p % 100; return grp(Math.floor(p / 100)) + (r ? "." + (r < 10 ? "0" + r : String(r).replace(/0$/, "")) : ""); }

  function show(form, ca, sub) {
    if (!form) return;
    form.querySelectorAll(".ca-k").forEach(function (el) {
      var ks = " " + el.getAttribute("data-k") + " ";
      el.hidden = ks.indexOf(" " + ca + " ") < 0 && ks.indexOf(" " + ca + ":" + sub + " ") < 0;
    });
  }
  function actOf(v) { return ["bonus", "rights", "demerger"].indexOf(v.ca) >= 0 ? v.ca : "bonus"; }
  function subOf(v, ca) { return ca === "rights" ? (v.rt === "sold" ? "sold" : "took") : ca === "demerger" ? (v.dm === "pct" ? "pct" : "nbv") : ""; }

  TB.tool({
    calc: function (v) {
      var ca = actOf(v), sb = subOf(v, ca), months = v.lst === "no" ? 24 : 12;
      var qty = Math.floor(+v.qty || 0), cost = Math.round(+v.cost || 0), ra = Math.floor(+v.ra || 0), rb = Math.floor(+v.rb || 0);
      if ((v.bd && !ymd(v.bd)) || (v.ad && !ymd(v.ad))) return { empty: true, emptySub: "Check the dates." };
      if (qty <= 0 || !ymd(v.bd)) return { empty: true, emptySub: "Enter the number of shares you held and the date you bought them." };
      if (cost < 0) return { empty: true, emptySub: "Enter what you paid for the shares." };
      if (ra <= 0 || rb <= 0) return { empty: true, emptySub: "Enter the ratio: new shares for every so many shares held." };
      var newQ = Math.floor(qty * ra / rb), frac = (qty * ra) % rb !== 0;
      if (newQ <= 0) return { empty: true, emptySub: "At this ratio your shares get no new share. Check the ratio and the number of shares." };
      if (ca !== "demerger") {
        if (!ymd(v.ad)) return { empty: true, emptySub: sb === "sold" ? "Enter the date of the offer." : "Enter the date of allotment." };
        if (day(v.ad) < day(v.bd)) return { empty: true, emptySub: "The date of allotment is before the date you bought the shares. Check both dates.", error: 1, n: { error: 1 } };
      }
      var head = ["Lot", "Shares", "Cost", "Cost per share", "Held from", "Long-term if sold from"];
      var rows = [], work = [], notes = [], n = { months: months, newQ: newQ };
      var oldCost = cost, verdict, sub, lots = [];
      var newLine = ["New shares", grp(qty) + " × " + ra + " ÷ " + rb + (frac ? ", whole shares only" : ""), grp(newQ)];

      if (ca === "bonus") {
        lots.push(["Bonus shares", newQ, 0, v.ad, true]);
        work.push(newLine, ["Cost of the bonus shares", "Nil (section 90(6)(d))", 0]);
        verdict = "<em>" + grp(newQ) + "</em> bonus shares at <em>nil</em> cost";
        sub = "Your bonus shares are held from " + words(v.ad) + ", the date of allotment (section 2(101)). Your original shares keep their cost and date.";
      } else if (ca === "rights" && sb === "took") {
        var rp = +v.rp || 0;
        if (rp <= 0) return { empty: true, emptySub: "Enter the price you paid per rights share." };
        var rc = Math.round(newQ * rp);
        lots.push(["Rights shares", newQ, rc, v.ad, true]);
        work.push(newLine, ["Cost of the rights shares", grp(newQ) + " × " + paise(rp) + " (section 90(6)(c))", rc]);
        verdict = "<em>" + grp(newQ) + "</em> rights shares at a cost of <em>" + money(rc) + "</em>";
        sub = "Your rights shares are held from " + words(v.ad) + ", the date of allotment (section 2(101)). Your original shares keep their cost and date.";
        n.newCost = rc;
      } else if (ca === "rights") {
        lots.push(["Rights entitlement sold", newQ, 0, v.ad, false]);
        work.push(newLine, ["Cost of the rights entitlement", "Nil (section 90(6)(b))", 0]);
        verdict = "Rights entitlement sold: cost <em>nil</em>";
        sub = "The whole price you got for the right, less the costs of selling, is the gain. It is held from " + words(v.ad) + ", the date of the offer (section 2(101)).";
        notes.push("Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.");
      } else {
        var share, how;
        if (sb === "pct") {
          var pc = +v.pc || 0;
          if (pc <= 0 || pc > 100) return { empty: true, emptySub: "Enter the percentage the company gives, more than 0 and up to 100." };
          share = pc / 100; how = money(cost) + " × " + fig(pc) + "% (section 73, Table: Sl. No. 14)";
        } else {
          var nb = +v.nb || 0, nw = +v.nw || 0;
          if (nb <= 0 || nw <= 0) return { empty: true, emptySub: "Enter the net book value and the net worth the company published." };
          if (nb > nw) return { empty: true, emptySub: "The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.", error: 1, n: { error: 1 } };
          share = nb / nw; how = money(cost) + " × " + fig(nb) + " ÷ " + fig(nw) + " (section 73, Table: Sl. No. 14)";
        }
        var x = Math.round(cost * share);
        oldCost = cost - x;
        lots.push(["New company’s shares", newQ, x, v.bd, true]);
        work.push(newLine, ["New company’s share of the cost", how, x],
          ["Left with the original shares", money(cost) + " − " + money(x) + " (Sl. No. 15)", oldCost]);
        verdict = "<em>" + money(x) + "</em> of your cost moves to the new company’s shares";
        sub = "Both lots count as held from " + words(v.bd) + ", the date you bought the original shares (section 2(101)). Their costs add up to the " + money(cost) + " you paid.";
        notes.push("As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.");
        n.newCost = x;
      }
      lots.unshift([ca === "demerger" ? "Original shares, after the demerger" : "Original shares", qty, oldCost, v.bd, true]);
      n.oldCost = oldCost;
      var starts = [], lines = [TB.T.strip(verdict), sub];
      lots.forEach(function (l) {
        var lt = l[4] ? ltFrom(l[3], months) : "";
        starts.push(l[3]);
        rows.push([l[0], grp(l[1]), l[2] ? money(l[2]) : "Nil", l[2] ? paise(l[2] / l[1]) : "Nil", words(l[3]), lt ? words(lt) : "—"]);
        lines.push(l[0] + ": " + grp(l[1]) + " shares, cost " + (l[2] ? money(l[2]) : "Nil") + ", held from " + words(l[3]));
      });
      n.ltOld = num8(ltFrom(v.bd, months));
      if (lots[1][4]) n.ltNew = num8(ltFrom(lots[1][3], months));
      n.heldNew = num8(lots[1][3]);

      if (frac) notes.push("Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.");
      if (v.lst !== "no" && starts.some(function (s) { return day(s) < day("2018-02-01"); }))
        notes.push("Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.");
      if (day(v.bd) < day("2001-04-01"))
        notes.push("For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).");

      return {
        verdict: verdict, sub: sub,
        table: { head: head, rows: rows },
        work: work, notes: notes, n: n, text: lines.join("\n"),
        hint: "Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.",
        csv: [head].concat(rows)
      };
    },
    render: function (r, v, ctx) { var ca = actOf(v); show(ctx.form, ca, subOf(v, ca)); }
  });
})();

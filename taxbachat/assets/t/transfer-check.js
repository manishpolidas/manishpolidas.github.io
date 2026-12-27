/* Is this transfer taxable? (tools/transfer_check.py). Income-tax Act, 2025, section 70(1) (old 47): which moves are not a transfer, what
   each asks for, and the cost (section 73(1)) and holding period (section 2(101)(c), rule 6) carried over.
   n.st: 0 taxed now, 1 not a transfer, 2 depends on answers not given, 3 not settled by the text, 4 outside capital gains, 5 taxed later. */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money, SLUG = "is-this-transfer-taxable";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  // sec: where the Act says so. q: the conditions, in words. sh: only for shares, funds or bonds. per: earlier holding counts.
  var HALF = { q_all: "All assets and liabilities of the business move across", q_only: "The owners get nothing except shares or an LLP share",
    q_half: "The owners keep at least 50% for five years", q_same: "The owners’ shares stay in the same proportion",
    q_small: "Sales were within ₹60 lakh and assets within ₹5 crore in each of the three years before", q_prof: "Past profits are not paid to partners for three years" };
  var R = {
    gift: { sec: "70(1)(b)", name: "A gift" }, will: { sec: "70(1)(b)", name: "A transfer under a will" }, itrust: { sec: "70(1)(b)", name: "An irrevocable trust" },
    part: { sec: "70(1)(a)", name: "An HUF partition" },
    rtrust: { un: "Section 70(1)(b) names only an irrevocable trust. A trust you can revoke is not on the list, though income from the asset may stay yours." },
    "throw": { un: "Section 70(1) does not name putting your own property into the HUF’s common stock. A gift to the HUF is covered by section 70(1)(b); income from the property can still be taxed as yours (section 99)." },
    fsett: { un: "Section 70(1) does not name a family settlement. Courts have often held that a genuine settlement of existing claims is not a transfer, but it depends on the facts and the papers." },
    swap: { tax: "Exchange is a transfer under section 2(109)(a), even when no money changes hands." },
    cheap: { tax: "A sale is a transfer whoever the buyer is (section 2(109)(a)). A low price does not make it a gift." },
    relinq: { tax: "Giving up a right in an asset is a transfer under section 2(109)(a) and (b)." },
    firm: { tax: "Section 67(9) taxes it in the year of the transfer, on the value written in the firm’s books." },
    stock: { sec: "67(6)" },
    amalg: { sec: "70(1)(f)", name: "Shares for shares in a merger", sh: 1, q: { q_ind: "The merged company is an Indian company", q_sh: "You get only shares in it" } },
    demerg: { sec: "70(1)(k)", name: "Shares issued in a demerger", sh: 1, q: { q_dem: "It meets the tax meaning of a demerger (section 2(35))" } },
    mf: { sec: "70(1)(zj) and (zk)", name: "A fund house merger of schemes or plans", sh: 1, q: { q_mf: "Both schemes are equity-oriented, or both are not" } },
    bonds: { sec: "70(1)(z)", name: "Bonds or debentures converted into shares", sh: 1 },
    pref: { sec: "70(1)(zb)", name: "Preference shares converted into equity", sh: 1 },
    sgb: { sec: "70(1)(x)", name: "Redeeming a Sovereign Gold Bond", sh: 1, q: { q_iss: "An individual held it from the original issue until maturity" } },
    egr: { sec: "70(1)(y)", name: "Gold to an Electronic Gold Receipt, or back" },
    lend: { sec: "70(1)(zg)", name: "Lending securities", sh: 1, q: { q_lend: "The lending follows SEBI or RBI guidelines" } },
    revm: { sec: "70(1)(zh)", name: "A reverse mortgage", q: { q_revm: "The scheme is notified by the Central Government" } },
    art: { sec: "70(1)(zc)", name: "Art or manuscripts passed to a public collection", q: { q_art: "It goes to the Government, a university or a notified museum" } },
    prop: { sec: "70(1)(zf)", name: "A sole business turned into a company", q: pick("q_all q_only q_half") },
    firmco: { sec: "70(1)(zd)", name: "A firm turned into a company", q: pick("q_all q_only q_half q_same") },
    llp: { sec: "70(1)(ze)", name: "A company turned into an LLP", q: pick("q_all q_only q_half q_same q_small q_prof") },
    group: { sec: "70(1)(c) and (d)", name: "A move within a wholly owned group", q: { q_100: "The parent holds all the shares of the subsidiary", q_ico: "The company getting the asset is Indian" } }
  };
  function pick(s) { var o = {}; s.split(" ").forEach(function (k) { o[k] = HALF[k]; }); return o; }
  var OUT = {
    farm: "Farmland in a rural area is left out of the meaning of capital asset (section 2(22)), so capital gains tax does not arise. Check that the land meets the distance and population test.",
    own: "Things for personal use, other than jewellery, art and similar items, are left out of the meaning of capital asset (section 2(22)), so capital gains tax does not arise.",
    sit: "Stock of a business is not a capital asset (section 2(22)). Business income rules apply instead, and this page does not work those out."
  };

  function calc(v) {
    var k = R[v.tt] ? v.tt : "gift", r = R[k], as = v.asset || "land", pos = function (x) { return Math.max(0, +x || 0); };
    var given = v._given || {}, co = pos(v.co), im = pos(v.im), cost = co + im, got = pos(v.got), val = pos(v.val);
    var bd = Q.valid(v.bd) ? v.bd : "", td = Q.valid(v.td) ? v.td : "", notes = [], next = [], rows = [], work = [], st, verdict, sub, table = null;
    if (bd && td && Q.before(td, bd)) return { empty: true, emptySub: "Enter a transfer date that is after the date it was bought.", n: { st: -1 } };
    var n = { st: 0, cost: cost, gain: 0, price: 0, taxedGift: 0, newCost: 0, oldCost: 0, long: -1 };

    // Not a capital asset: section 67 has nothing to tax. (70(1)(c) and (d) leave stock-in-trade out as well.)
    if (OUT[as] && !r.sh && k !== "egr" && k !== "art" && !(k === "stock" && as === "sit")) {
      n.st = 4;
      if (k === "gift" && v.rcv === "non") notes.push("The person who gets a gift from someone who is not a relative may still have to pay tax on it. See the " + a("gift-tax-calculator", "gift tax calculator") + ".");
      return { verdict: "<em>No capital gains tax</em>: it is not a capital asset", sub: OUT[as], rows: [["Capital gain", "None"]], notes: notes, n: n,
        next: as === "own" ? '<p class="nx"><b>Next:</b> ' + a("personal-asset-sale-checker", "check which personal things are left out") + ".</p>" : "", text: "Not a capital asset, so no capital gains tax." };
    }

    // The conditions.
    var miss = [], bad = [], conds = [];
    if (/^(gift|will|itrust)$/.test(k)) {
      conds.push(["Given by a person or an HUF", v.by === "co" ? "No" : "Yes"]);
      if (v.by === "co") bad.push("the giver is a person or an HUF");
    }
    Object.keys(r.q || {}).forEach(function (q) {
      var x = v[q] === "yes" ? "Yes" : v[q] === "no" ? "No" : "Not answered";
      conds.push([r.q[q], x]);
      if (x === "No") bad.push(r.q[q].charAt(0).toLowerCase() + r.q[q].slice(1)); else if (x !== "Yes") miss.push(r.q[q]);
    });

    st = r.tax ? 0 : r.un ? 3 : k === "stock" ? 5 : bad.length ? 0 : miss.length ? 2 : 1;
    n.st = st;
    var months = k === "sgb" || as === "list" ? 12 : 24, isGift = /^(gift|will|itrust|part)$/.test(k);

    // The gain where it is taxed: price less cost. Land takes the stamp duty value when that is above 110% (section 78(1)).
    var price = k === "stock" ? val : got, sdv = false;
    if (as === "land" && !r.sh && /^(swap|cheap|relinq)$/.test(k) && val > got * 1.1) { price = val; sdv = true; }
    var known = given.co && (k === "stock" ? given.val : given.got || sdv);
    if (st === 0 || st === 5) {
      if (known) {
        n.price = price; n.gain = Math.round(price - cost);
        rows.push([k === "stock" ? "Value on the day it became stock" : sdv ? "Price that counts: the stamp duty value" : "Price that counts", price], ["Less cost and improvements", -cost], [n.gain < 0 ? "Loss" : "Gain", n.gain]);
        work.push(["Price that counts", sdv ? "Stamp duty value " + M(val) + " is more than 110% of the " + M(got) + " you get (section 78(1))" : k === "firm" ? "The value in the firm’s books (section 67(9)(b))" : k === "stock" ? "Fair market value on the day of the change (section 67(6)(b))" : "What you get for it", price],
          ["Cost and improvements", "", -cost], [n.gain < 0 ? "Loss" : "Gain", "", n.gain]);
      } else notes.push("Enter the cost and " + (k === "stock" ? "the value on the day" : "what you get for it") + " to see the gain.");
      if (bd && td && as !== "vda") {
        n.long = Q.isLong(bd, td, months) ? 1 : 0;
        rows.push(["Held for", Q.held(bd, td) + (n.long ? ": long-term" : ": short-term")]);
      }
    }

    if (st === 0) {
      verdict = known && n.gain > 0 ? "<em>Taxed</em>: a gain of " + M(n.gain) : known && n.gain < 0 ? "<em>It counts as a transfer</em>, with a loss of " + M(-n.gain) : known ? "<em>It counts as a transfer</em>, with no gain" : "<em>Taxed</em>: it counts as a transfer";
      sub = r.tax || (isGift ? "Section 70(1)(b) covers a gift, will or trust only when a person or an HUF gives the asset." : "It is outside section " + r.sec + ", because this is not met: " + bad.join("; ") + ".");
      if (k === "demerg") { verdict = "<em>The exemption does not apply</em>"; sub += " How the new shares are then taxed is not worked out here."; }
      if (isGift && !known) notes.push("If the price can’t be determined, section 80 uses the fair market value on that day.");
      if (as === "unl" && !r.sh) notes.push("Unlisted shares can’t be taken below their fair market value under the Rules (section 79). See the " + a("unlisted-share-fmv-calculator", "unlisted share fair value calculator") + ".");
      if (k === "swap") {
        notes.push("Your cost of the new asset is usually the value of what you gave for it. The Act has no line for swaps, so keep a valuation of both assets.");
        notes.push("The other person has transferred their asset too, and works out a gain of their own.");
      }
      if (/^(cheap|swap)$/.test(k)) notes.push("If one side gets much more value than it gives, that side may be taxed on the difference as income, unless you are relatives (section 92(2)(m) and (3)).");
      next.push(as === "land" ? a("property-capital-gains-calculator", "Work out the tax on the property") : as === "list" || as === "unl" || r.sh ? a("share-capital-gains-calculator", "Work out the tax on the shares") : as === "gold" ? a("gold-tax-calculator", "Work out the tax on the gold") : as === "vda" ? a("crypto-tax-calculator", "Work out the tax on crypto") : a("capital-gain-type-finder", "Find the calculator for this asset"));
      if (!isGift && n.gain > 0) next.push(a("capital-gain-advance-tax-catchup", "See when advance tax on the gain is due"));
    } else if (st === 5) {
      verdict = "<em>Taxed later</em>: in the year you sell the stock";
      sub = "Turning an investment into business stock is a transfer, but the gain up to that day is taxed when the stock is sold (section 67(6)). Profit after that day is business income.";
      next.push(a("stock-conversion-gain-calculator", "Split the capital gain and the business profit"));
    } else if (st === 3) {
      verdict = "<em>Not settled</em>: the Act does not name this move";
      sub = r.un;
      notes.push("Show the draft papers to a chartered accountant or lawyer before you sign.");
      if (k !== "fsett") notes.push("Section 73(1), Table item 1 still passes on the previous owner’s cost for this move, " + (given.co ? M(cost) + " here." : "plus improvements."));
    } else {
      verdict = st === 1 ? "<em>No capital gains tax now</em>" : "<em>No capital gains tax now, if the conditions are met</em>";
      sub = r.name + " is not regarded as a transfer (section " + r.sec + ")." + (miss.length ? " Answer the " + (miss.length === 1 ? "question" : miss.length + " questions") + " marked not answered to be sure." : "");
      // What is carried over.
      if (isGift || /^(prop|firmco|llp|group)$/.test(k)) {
        var gv = k === "gift" ? val : 0, taxed = k === "gift" && v.rcv === "non" && as !== "oth" && gv > TB.tax.L.giftFree;
        if (k === "gift" && v.rcv === "non" && as === "oth") notes.push("A gift of art or securities to someone who is not a relative can be taxed as their income. If it is, their cost is the value taxed.");
        if (taxed) {
          n.taxedGift = gv; n.newCost = gv;
          rows.push(["Income of the person who gets it", gv], ["Their cost when they sell", gv]);
          sub += " But the person who gets it is not a relative, so " + M(gv) + " may be taxed as their income (section 92(2)(m)).";
          work.push(["Cost of the new owner", "The value taxed as income (section 73(1), Table item 17)", gv]);
          notes.push("When a gift was taxed, the Act does not clearly say whether the earlier holding period counts. Count from the gift date to be careful.");
        } else {
          n.newCost = cost;
          if (given.co) rows.push(["Cost the new owner takes", cost]);
          rows.push(["Holding period counts from", bd ? Q.words(bd) : "The day the previous owner bought it"]);
          if (bd && td && as !== "vda") rows.push(["A sale is long-term from", Q.words(Q.longFrom(bd, months))]);
          work.push(["Cost the new owner takes", "The previous owner’s cost plus improvements (section 73(1), Table item 1)", cost]);
          if (k === "gift" && v.rcv === "non" && !given.val) notes.push("Enter the value of the asset: a gift to someone who is not a relative can be taxed as their income.");
        }
        if (k === "gift" && (v.rcv === "sp" || v.rcv === "min")) notes.push("Income from the asset, and usually the gain when it is sold, is added to your own income (section 99). See the " + a("whose-income-is-it-clubbing-checker", "clubbing checker") + ".");
        if (k === "itrust") notes.push("A trust set up only for your relatives is not taxed on receiving the asset (section 92(3)(h)). For other trusts, check section 92(2)(m).");
        if (k === "part") { notes.push("The members are not taxed on what they receive either (section 92(3)(g)). Whether the partition itself is recognised is a separate test."); next.push(a("huf-partition-checker", "Check that the partition is recognised")); }
        if (k === "prop" || k === "firmco") notes.push("The cost above is the company’s cost of the asset. The Table in section 73(1) does not name a cost for the shares the owners get.");
        if (k === "llp") notes.push("Each owner’s LLP share takes the cost of their old shares (section 73(1), Table item 5).");
        if (/^(prop|firmco|llp)$/.test(k)) notes.push("If a condition is broken later, the untaxed gain is taxed in that year (section 71(2) and (3)).");
        if (k === "group") notes.push("The gain comes back into tax if, within eight years, the asset becomes stock-in-trade or the parent stops holding all the shares (section 71(1)).");
        if (isGift) next.push(a("inherited-gifted-asset-cost-finder", "Trace the cost through earlier owners"));
        if (bd && bd < "2001-04-01" && !taxed) notes.push("It was bought before 1 April 2001, so the value on that date can be used instead of the cost (section 90(9)).");
      } else if (k === "demerg") {
        var dm = pos(v.dm);
        if (given.dm && dm > 0 && dm < 100 && given.co) {
          n.newCost = Math.round(cost * dm / 100); n.oldCost = cost - n.newCost;
          rows.push(["Cost of the new shares", n.newCost], ["Cost left on the old shares", n.oldCost]);
          work.push(["Cost of the new shares", M(cost) + " × " + dm + "% (section 73(1), Table item 14)", n.newCost], ["Cost left on the old shares", "Table item 15", n.oldCost]);
        } else notes.push("Enter your cost and the percentage the company published, between 0 and 100, to split the cost.");
        if (bd) rows.push(["Holding period counts from", Q.words(bd)]);
      } else if (/^(amalg|bonds|pref|mf|egr)$/.test(k)) {
        n.newCost = cost;
        if (given.co) rows.push(["Cost of what you get", cost]);
        rows.push(["Holding period counts from", bd ? Q.words(bd) : "The day you bought the old asset"]);
        work.push(["Cost of what you get", "Your cost of what you gave up (section 73(1), Table item " + ({ amalg: "2", bonds: "3", pref: "9", mf: "8 or 10", egr: "23 or 24" })[k] + ")", cost]);
        if (k === "bonds") notes.push("If only part was converted, enter the cost of that part. The earlier holding counts under rule 6 of the Income-tax Rules, 2026.");
        if (/^(bonds|pref|mf)$/.test(k) && got) notes.push("Money you get on top of the shares or units may be taxed. This page does not split it.");
      } else if (k === "sgb") {
        if (given.co && given.got) { n.free = Math.round(got - cost); rows.push(["Gain left out of tax", n.free]); }
        notes.push("Interest on the bond is still taxed each year.");
      } else notes.push(k === "art" ? "Keep the letter or receipt from the institution." : k === "lend" ? "The shares stay yours for cost and holding. Fees you earn are income." : "The house stays yours. A later sale to repay the loan is a transfer.");
    }
    if (as === "vda" && !r.sh) { notes.push("Crypto is taxed under its own rule (section 194). Section 70 switches off section 67 only, so whether it helps a crypto transfer is not settled here."); if (st === 1) { n.st = 3; verdict = "<em>Not settled for crypto</em>"; } }
    if (conds.length) table = { head: ["Condition", "Your answer"], rows: conds };
    if (as === "list" && bd && bd < Q.GF && !r.sh) notes.push("Shares bought before 1 February 2018 can use the 31 January 2018 price as their cost (section 90(7)).");
    next.push(n.st === 1 && isGift ? "Keep the deed or will with the first owner’s purchase papers: the new owner needs both to prove the cost." : "Keep the papers for the transfer with your purchase bills.");
    var text = T.strip(verdict) + ". " + T.strip(sub);
    return { verdict: verdict, sub: sub, rows: rows, table: table, work: work.length ? work : [["The rule", T.strip(sub), ""]], notes: notes, n: n, text: text,
      next: '<p><b>Next steps</b></p><ul class="tc-l"><li>' + next.join("</li><li>") + "</li></ul>",
      csv: [["Item", "Value"], ["Result", T.strip(verdict)]].concat(conds, rows.map(function (x) { return [x[0], x[1]]; })) };
  }
  TB.calc[SLUG] = calc;
  // Only the questions for the chosen move show. The asset question is not needed for the moves that name their own asset.
  TB.tool({ calc: calc, render: function (r, v, ctx) {
    if (!ctx || !ctx.form) return;
    var k = R[v.tt] ? v.tt : "gift", any = false;
    ctx.form.querySelectorAll(".tc-k").forEach(function (el) {
      el.hidden = (" " + el.getAttribute("data-k") + " ").indexOf(" " + k + " ") < 0;
      if (!el.hidden && el.querySelector("select")) any = true;
    });
    var q = ctx.form.querySelector("#by"), s = ctx.form.querySelector("#asset");
    if (q) q.closest("fieldset").hidden = !any;
    if (s) s.closest(".fld").hidden = !!R[k].sh || k === "egr" || k === "art";
  } });
})();

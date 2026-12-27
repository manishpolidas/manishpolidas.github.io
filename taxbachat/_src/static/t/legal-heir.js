/* Shares of class I heirs of a Hindu man who died without a will (tools/legal_heir_share.py quotes sections 8 to 10 of the
   Hindu Succession Act, 1956). One part each: the widow, the mother, each living son and daughter, and the family of each
   child who died before him. A dead son's part is split equally between his widow and living children, a dead daughter's
   between her living children. Every share is 1/den, so it stays exact. Anything else stops with a reason. */
(function () {
  var T = TB.T, M = T.money, SLUG = "legal-heir-share-calculator", MAX = 30;
  var a = function (s, t) { return '<a href="../' + s + '/">' + t + "</a>"; };
  var gcd = function (x, y) { return y ? gcd(y, x % y) : x; };
  var frac = function (n, d) { var g = gcd(n, d); return n === d ? "All" : n / g + "/" + d / g; };
  var join = function (l) { return l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " and " + l[l.length - 1]; };
  var whole = function (x) { return x >= 0 && x <= MAX && Math.floor(x) === x; };

  var STOP = {
    woman: ["a woman’s property follows a different order", "For a woman, the Act starts with her children and husband together. After that it can depend on whether the property came from her parents or her husband (section 15)."],
    law: ["another law applies", "This Act does not cover Muslims, Christians, Parsis or Jews. Their own succession laws decide the shares."],
    st: ["custom or another law may apply", "This Act does not cover members of a Scheduled Tribe unless the Central Government has said it does."],
    lawns: ["find out which law applies", "The shares depend on which succession law he came under. A lawyer can settle that quickly."],
    sma: ["the Indian Succession Act applies", "When a marriage under the Special Marriage Act is between two faiths, the Indian Succession Act, 1925 decides who inherits from the couple and from their children."],
    smans: ["check the marriage certificate first", "A marriage under the Special Marriage Act between two faiths brings in a different succession law. The certificate names the Act."],
    will: ["there is a will", "A will decides who gets what it covers. Only property left out of it goes by the rules on this page."],
    willns: ["search for a will first", "If a will turns up, these shares may not apply. Ask his bank, his lawyer and close family."],
    anc: ["ancestral or joint family property needs its own working", "His own part has to be found first, as if the family had divided the property just before he died. Sons and daughters may own parts from birth (section 6)."],
    ancns: ["check the property papers first", "This page works only for property that was fully his own. A lawyer can tell from the papers if any of it is ancestral."],
    ucc: ["the State’s own civil code may apply", "A State code can list different heirs and shares. We could not read Uttarakhand’s code on India Code, so we do not guess."],
    goa: ["local civil law may apply", "Goa has its own succession law, and Daman and Diu may follow older local law."],
    sik: ["Sikkim’s own law may apply", "Sikkim has its own Succession Act for people who hold a Sikkim Subject Certificate or a Certificate of Identification, and their descendants."],
    jk: ["this Act did not cover that State then", "The Act reached Jammu and Kashmir and Ladakh only from 31 October 2019. An earlier death comes under the law of that time."],
    old: ["the list of heirs was shorter then", "Parliament added some great-grandchildren to the first list from 9 September 2005. Ask a lawyer to work out an earlier death."],
    wives: ["more than one wife", "Widows share one part between them, but a second marriage may not be valid in law. A lawyer has to settle who counts as his widow."],
    remar: ["the son’s wife had remarried", "The old line about some remarried widows was removed in 2005, and we have not checked how courts read the law since. It changes everyone’s share in that family."],
    deep: ["a grandchild’s family may also inherit", "When a grandchild has also died and left a family, some of them are on the first list and some are not. A lawyer should work out that branch."],
    none: ["nobody on the first list is living", "The property goes to the second list, which starts with his father, then some great-grandchildren, brothers and sisters (section 8). This page does not work out those shares."]
  };

  function stop(k) {
    var s = STOP[k];
    return {
      verdict: "This page stops here: <em>" + s[0] + "</em>", sub: s[1],
      hint: "See a lawyer who handles family property. Take the death certificate, the family list and the property papers.",
      next: '<p><b>What you can still do here</b></p><ul class="lh-l"><li>' + [a("unclaimed-money-checklist", "Find old deposits, PF and shares"),
        a("tax-after-a-death", "Work out the last tax return")].join("</li><li>") + "</li></ul>",
      n: { status: "stop", why: k, parts: 0 }, text: "Not worked out: " + s[0] + ". " + s[1]
    };
  }

  function calc(v) {
    var none = function (s) { return { empty: true, emptySub: s, n: { status: "", why: "", parts: 0 } }; };
    if (v.who === "woman") return stop("woman");
    if (v.law === "oth") return stop("law");
    if (v.law === "st") return stop("st");
    if (v.law === "ns") return stop("lawns");
    if (v.sma === "yes") return stop("sma");
    if (v.sma === "ns") return stop("smans");
    if (v.wil === "yes") return stop("will");
    if (v.wil === "ns") return stop("willns");
    if (v.prop === "anc") return stop("anc");
    if (v.prop === "ns") return stop("ancns");
    if (v.plc && v.plc !== "none") return stop(v.plc);
    if (v.whn === "old") return stop("old");
    if (["who", "law", "sma", "wil", "prop", "plc", "whn"].some(function (k) { return !v[k]; })) return none("Choose an answer to each question in the first group.");
    if (v.wif === "2") return stop("wives");
    if (!v.wif) return none("Choose if his wife was living.");
    if (!v.mot) return none("Choose if his mother was living.");
    var s = v.son || 0, d = v.dau || 0;
    if (!whole(s) || !whole(d)) return none("Enter sons and daughters as whole numbers, up to " + MAX + ".");

    var kids = T.list(v, "kid").filter(function (r) { return r.bt; }), fam = [], skipped = 0, notes = [];
    for (var i = 0; i < kids.length; i++) {
      var r = kids[i], g = r.bk || 0, w = 0;
      if (r.bt === "son") {
        if (!r.bw) return none("Choose if the wife of the son who died was living.");
        if (r.bw === "re") return stop("remar");
        w = r.bw === "1" ? 1 : 0;
      }
      if (!whole(g)) return none("Enter grandchildren as whole numbers, up to " + MAX + ".");
      if (!r.bg) return none("Choose if any other child of the son or daughter who died had also died, leaving a family.");
      if (r.bg === "yes") return stop("deep");
      if (w + g) fam.push({ t: r.bt, w: w, g: g }); else skipped++;
    }
    var wife = v.wif === "1" ? 1 : 0, mum = v.mot === "1" ? 1 : 0, P = wife + mum + s + d + fam.length, amt = v.amt > 0 ? v.amt : 0;
    if (!P) return stop("none");

    var rows = [], csv = [["Heir", "Share each", "Percent each", "Amount each"]], sum = 0;
    var add = function (label, count, den) {
      var row = [label, frac(1, den), T.pct(1 / den, 2)];
      if (amt) row.push(M(amt / den));
      rows.push(row); csv.push([label, frac(1, den), T.pct(1 / den, 2), amt ? Math.round(amt / den) : ""]);
      sum += count / den;
    };
    var each = function (n, one) { return n === 1 ? one : one + " (" + n + ", each)"; };
    if (wife) add("Wife", 1, P);
    if (mum) add("Mother", 1, P);
    if (s) add(each(s, "Son"), s, P);
    if (d) add(each(d, "Daughter"), d, P);
    fam.forEach(function (f, j) {
      var k = f.w + f.g, of = (f.t === "son" ? "son" : "daughter") + " who died" + (fam.length > 1 ? ", family " + (j + 1) : "");
      if (f.w) add("Wife of the " + of, 1, P * k);
      if (f.g) add(each(f.g, "Child of the " + of), f.g, P * k);
    });

    var who = [];
    if (wife) who.push("his wife");
    if (mum) who.push("his mother");
    if (s + d) who.push(s + d === 1 ? "his " + (s ? "son" : "daughter") : "each of the " + (s + d) + " living children");
    if (fam.length) who.push(fam.length === 1 ? "the family of the child who died" : "each of the " + fam.length + " families of children who died");
    if (fam.length) notes.push("The family of a child who died shares one part. " + (fam.some(function (f) { return f.t === "dau"; }) ? "A dead daughter’s husband is not on the list." : "The son’s wife and each living child get equal pieces of it."));
    if (skipped) notes.push("A child who died before him and left no wife or child on this list does not add a part.");
    if (amt) notes.push("Amounts are rounded to the nearest rupee.");
    notes.push("His father, brothers and sisters get nothing under these rules, because someone on the first list is living.");
    notes.push("Was his wife, or a son’s wife, pregnant when he died? A baby later born alive counts as if already born (section 20).");
    var sub = P === 1 ? (fam.length ? "One family takes everything and shares it as shown below." : "Nobody else on the first list is living.")
      : "One part for " + join(who) + "." + (amt ? " One part is " + M(amt / P) + "." : "");
    return {
      verdict: P === 1 ? (fam.length ? "It all goes to <em>the family of the child who died</em>" : "It all goes to <em>" + who[0] + "</em>") : "Divide it into <em>" + P + " equal parts</em>",
      sub: sub,
      table: { cls: "lh-t", head: ["Who", "Share", "Percent"].concat(amt ? ["Amount"] : []), rows: rows },
      hint: "See a lawyer before anyone signs, sells or gives up a share.",
      notes: notes,
      n: { status: "ok", why: "", parts: P, part: amt / P, sum: Math.round(sum * 1e9) / 1e9, lines: rows.length,
        fam: fam.map(function (f) { return P * (f.w + f.g); }) },
      text: "Shares without a will: " + rows.map(function (r) { return r[0] + " " + r[1]; }).join("; ") + ". Information, not advice.",
      csv: csv
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

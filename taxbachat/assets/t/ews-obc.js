/* EWS and OBC creamy layer, central tests (tools/ews_obc.py quotes the official releases; limits come from its TEST).
   Each test gives ok, no or ask. Any "no" makes the result unlikely; otherwise any "ask" makes it unclear.
   OBC income: "other" income alone at the limit in all three years fails on any reading. All income together below the limit
   in any one year passes on any reading. In between it turns on whether salary and farm income count: they are left out when
   both parents' posts are Government ones (or no job), and it is "ask" for everyone else. */
(function () {
  var TB = window.TB, T = TB.T, D = T.data() || {}, M = T.money, SLUG = "ews-obc-creamy-layer-checker";
  var WORD = { ok: "Passes", no: "Does not pass", ask: "Ask" };
  var num = function (n) { return n.toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var pos = function (x) { return Math.max(0, +x || 0); };
  function stop(s) { return { empty: true, emptySub: s }; }
  function show(obc) {
    var a = document.getElementById("eo-ews"), b = document.getElementById("eo-obc");
    if (a && b) { a.hidden = obc; b.hidden = !obc; }
  }

  function ews(v, g) {
    var keys = ["esal", "efarm", "ebiz", "eoth"], inc = keys.reduce(function (s, k) { return s + pos(v[k]); }, 0), t = [];
    if (!keys.some(function (k) { return g[k]; })) return stop("Enter the family’s income for the year. Enter 0 if there was none.");
    var add = function (k, name, yours, limit, st, why) { t.push({ k: k, name: name, yours: yours, limit: limit, st: st, why: why }); };
    var cat = v.ecat || "no";
    add("cat", "Not covered by the SC, ST or OBC quota", cat === "yes" ? "Covered" : cat === "ns" ? "Not sure" : "Not covered", "Not covered", cat === "yes" ? "no" : cat === "ns" ? "ask" : "ok",
      cat === "yes" ? "EWS is for people not covered by the SC, ST or OBC quota." : "Find out if your caste is on the Central OBC list, or the SC or ST list.");
    add("inc", "Family income", M(inc), "Below " + M(D.ews), inc < D.ews ? "ok" : "no", "The family’s income is " + M(inc) + ". It must be below " + M(D.ews) + ".");
    [["acres", "Farm land", "acres", D.acres], ["flat", "Flats", "sq ft", D.flat], ["plin", "Plots in a notified town", "sq yards", D.plotIn], ["plout", "Plots elsewhere", "sq yards", D.plotOut]].forEach(function (a) {
      var x = pos(v[a[0]]);
      add(a[0], a[1], x ? num(x) + " " + a[2] : "None", "Below " + num(a[3]) + " " + a[2], x < a[3] ? "ok" : "no",
        a[1] + ": the family has " + num(x) + " " + a[2] + ". From " + num(a[3]) + " " + a[2] + " you are ruled out, whatever the income.");
    });
    var p = pos(v.plin), q = pos(v.plout);
    if (p && q && p < D.plotIn && q < D.plotOut && p + q >= D.plotIn) add("mix", "Plots of both kinds together", num(p + q) + " sq yards", "Not stated", "ask",
      "You have plots in a notified town and elsewhere. Property is added together, but the releases do not say which limit then applies.");
    return done("EWS", t, { income: inc });
  }

  var FAIL = {
    con: "holds a high constitutional office", ga: "is a Group A officer who joined directly", col: "is a Colonel or of equal or higher rank",
    bo: "is an officer in a public sector bank or insurer, treated as Group A"
  }, ASK = {
    gb: "is in Group B. We could not read the full conditions for Group B parents.",
    gp: "reached Group A by promotion. We could not read the conditions for promoted officers."
  }, GOV = { gc: 1, arm: 1, no: 1 };

  function obc(v, g) {
    var ks = ["os", "of", "oo"], had = [1, 2, 3].map(function (i) { return ks.some(function (k) { return g[k + i]; }); });
    if (!had[0]) return stop("Enter your parents’ income for the latest full year. Enter 0 if there was none.");
    var yrs = [1, 2, 3].map(function (i) {
      var j = had[i - 1] ? i : had[1] && i === 3 ? 2 : 1;
      return { sal: pos(v["os" + j]), farm: pos(v["of" + j]), oth: pos(v["oo" + j]) };
    });
    var t = [], add = function (k, name, yours, limit, st, why) { t.push({ k: k, name: name, yours: yours, limit: limit, st: st, why: why }); };
    var all = yrs.map(function (y) { return y.sal + y.farm + y.oth; }), oth = yrs.map(function (y) { return y.oth; });
    var low = Math.min.apply(null, all), lowO = Math.min.apply(null, oth), list = v.olist || "yes";
    add("list", "On the Central OBC list", list === "yes" ? "Yes" : list === "no" ? "No" : "Not sure", "Yes", list === "yes" ? "ok" : list === "no" ? "no" : "ask",
      list === "no" ? "The central OBC quota is only for castes on the Central list." : "Check the Central list for your caste and state. A state’s list can be different.");
    var posts = [["dad", "Father"], ["mum", "Mother"]].map(function (p) {
      var c = v[p[0]] || "no", st = "ok", why = "";
      if (FAIL[c]) { st = "no"; why = p[1] + " " + FAIL[c] + "."; }
      else if (ASK[c]) { st = "ask"; why = p[1] + " " + ASK[c]; }
      else if (c === "exe" && all[0] >= D.obc) { st = "no"; why = p[1] + " is a manager or executive in a public sector company. That post counts as creamy layer unless yearly income is below " + M(D.obc) + ". If the total is over only because of salary, ask how it is counted."; }
      add(p[0], p[1] + "’s post", st === "ok" ? "Not on the list" : st === "no" ? "On the list" : "Not sure", "Not a listed post", st, why);
      return c;
    });
    var gov = posts.every(function (c) { return GOV[c]; }) && posts.some(function (c) { return c !== "no"; }), st, yours, why = "";
    if (lowO >= D.obc) { st = "no"; yours = M(lowO) + " or more, even without salary and farming"; why = "Income other than salary and farming was " + M(D.obc) + " or more in all three years."; }
    else if (low < D.obc) { st = "ok"; yours = M(low) + " in the lowest year, everything counted"; }
    else if (gov) { st = "ok"; yours = M(lowO) + " in the lowest year, leaving out salary and farming"; }
    else { st = "ask"; yours = M(low) + " with everything, " + M(lowO) + " without salary and farming"; why = "The result depends on whether salary and farm income are counted. With them, you are at or over the limit in all three years. Without them, you are not."; }
    add("inc", "Parents’ income", yours, "Below " + M(D.obc) + " in at least one of three years", st, why);
    var land = v.land || "no";
    add("land", "Parents’ land and property", land === "no" ? "Not large" : land === "ns" ? "Not sure" : "Large", "Not large", land === "no" ? "ok" : "ask",
      land === "farm" ? "A large farm holding can put you in the creamy layer. It is measured against your state’s land ceiling: from 85% of it if all the land is irrigated, or 80% by a set formula if it is mixed. The land records office can help." :
        "Vacant land, buildings and other wealth can count too. Ask the issuing office how they are measured.");
    var r = done("OBC", t, { income: all[0], low: low, other: lowO });
    if (!had[1] || !had[2]) r.notes.push("You left out " + (!had[1] && !had[2] ? "the two earlier years" : "one of the earlier years") + ", so the page used the figures you gave for the nearest later year.");
    if (gov && st === "ok" && low >= D.obc) r.notes.push("Salary and farm income are left out here because of your parents’ government posts. The officer may read the rule differently, so carry proof of their groups.");
    if (posts.indexOf("pvt") >= 0) r.notes.push("A senior private job that matches a Group A post can also count as creamy layer. If that may be your parent, ask.");
    return r;
  }

  function done(kind, t, n) {
    var pick = function (s) { return t.filter(function (x) { return x.st === s; }); }, no = pick("no"), ask = pick("ask");
    var what = kind === "EWS" ? "EWS" : "OBC non-creamy layer", st = no.length ? "no" : ask.length ? "ask" : "ok";
    n.status = st; n.fails = no.map(function (x) { return x.k; }).join(","); n.asks = ask.map(function (x) { return x.k; }).join(",");
    var why = no.concat(ask);
    return {
      verdict: st === "no" ? what + ": <em>likely no</em>" : st === "ask" ? what + ": <em>not clear</em>, ask first" : what + ": <em>likely yes</em>",
      sub: st === "ok" ? "You pass each test on what you entered. The officer who issues the certificate decides." :
        (st === "no" ? (no.length === 1 ? "One test is not passed" : no.length + " tests are not passed") : (ask.length === 1 ? "One point needs" : ask.length + " points need") + " an answer from the issuing office") +
        ": " + why.map(function (x) { return "“" + x.name + "”"; }).join(", ") + ". The officer decides.",
      html: "<h3>Test by test</h3>" + T.table({ cls: "eo-t", head: ["Test", "Yours", "To pass", "Result"], rows: t.map(function (x) { return [x.name, x.yours, x.limit, "<b>" + WORD[x.st] + "</b>"]; }) }) +
        (why.length ? "<h3>Why</h3><ul class=\"bullets\">" + why.map(function (x) { return "<li>" + x.why + "</li>"; }).join("") + "</ul>" : ""),
      notes: ["Central government tests only. A state can use its own list and limits."],
      n: n,
      share: what + " check: " + (st === "no" ? "likely no" : st === "ask" ? "not clear, ask first" : "likely yes") + ". Only the issuing officer can decide."
    };
  }

  function calc(v) {
    var isObc = v.mode === "obc";
    show(isObc);
    return (isObc ? obc : ews)(v, v._given || {});
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

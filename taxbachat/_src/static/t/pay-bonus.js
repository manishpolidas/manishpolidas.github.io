/* Bonus tax calculator: tax on a bonus at the rate its own slice of income is taxed, TDS in the bonus month,
   the slab, rebate and surcharge lines it crosses, and the option of taking part of it as employer NPS. */
(function () {
  var T = TB.T, P = TB.pay, M = T.money;

  // ---- BEGIN round-103 G23: a bonus paid from 1 April next year. It belongs to the next tax year (section 15(1) of the 2025
  // Act: the year it is due or paid). Three states, by themselves, as in pay-hike.js: before the February Budget; after it, while
  // the BUDGET block of static/tax.js is empty; and with that block filled, when the whole answer is worked on next year's rates.
  // With v.paid not "next" nothing below runs and the answer is this page's usual one.
  var EN = !TB.lang || TB.lang === "en", YR = TB.tax.YEAR, NY = TB.tax.BUDGET.year, APR = "April " + NY.slice(0, 4);
  function later() {
    var X = TB.tax.NEXT, prop = !!X && X.status === "proposed", s = "A bonus paid from " + APR + " counts in tax year " + NY + ". ";
    if (X) return { year: "next", rates: X.year, final: !prop, tag: prop ? "estimate on the proposed " + NY + " rates" : "on the " + NY + " rates",
      note: prop ? s + "This uses the proposed " + NY + " rates. They are not law yet: Parliament can change them, and your tax with them." : s + "This uses the " + NY + " rates." };
    return { year: YR, rates: YR, final: false, tag: "estimate on " + YR + " rates", note: s + (TB.daysLeft(NY.slice(0, 4) + "-02-01") > 0 ?
      "Its rates are not known until the Budget is law, so this uses the " + YR + " rates. Your real tax can differ." :
      "This page does not have those rates yet, so it uses the " + YR + " rates. If the February " + NY.slice(0, 4) + " Budget changed them, your tax will differ.") };
  }
  function mark(s) { return '<span lang="en-IN">' + s + "</span>"; }
  var h2 = null, h2was = "";
  function paint(r, v) {
    var L = v.paid === "next" ? later() : null, h = document.querySelector("#tout h2"), n = document.getElementById("bx27"), tip = document.getElementById("bx27t");
    if (tip) tip.hidden = !L;
    if (h) {   // the heading names the year: it must not keep this year over next year's answer
      if (h2 !== h) { h2 = h; h2was = h.innerHTML; }
      if (h.getAttribute("data-bx") && !L) { h.innerHTML = h2was; h.removeAttribute("data-bx"); }
      else if (L) {
        if (!h.getAttribute("data-bx")) h2was = h.innerHTML;
        h.setAttribute("data-bx", "1");
        h.textContent = h.textContent.replace(/20\d\d-\d\d.*$/, function (m) { return NY + m.slice(7).replace(/ \(estimate\)$/, ""); });
        if (!L.final) { var e = document.createElement("span"); e.lang = "en-IN"; e.textContent = " (estimate)"; h.appendChild(e); }
      }
    }
    var sub = document.getElementById("tsub");
    if (!n && L && sub) { n = document.createElement("p"); n.id = "bx27"; n.lang = "en-IN"; n.className = "small"; sub.parentNode.insertBefore(n, sub); }
    if (n) {
      n.hidden = !L || !!r.empty; n.textContent = "";
      if (!n.hidden) { if (!L.final) { var b = document.createElement("b"); b.textContent = "Estimate. "; n.appendChild(b); } n.appendChild(document.createTextNode(L.note)); }
    }
  }
  // ---- END round-103 G23

  TB.tool({
    render: paint,   // round-103 G23
    calc: function (v) {
      if (!v.salary) return { empty: true, emptySub: "Enter your yearly salary without the bonus, so we know which slab the bonus lands in." };
      if (!v.bonus) return { empty: true, emptySub: "Enter the bonus you expect." };
      var age = v.age || 0, B = v.bonus;
      var nx = v.paid === "next" ? later() : null, yr = nx ? nx.year : TB.year(), L = nx ? TB.tax.limitsFor(yr) : TB.tax.L;   // round-103 G23
      var basic = v.basic > 0 ? v.basic : Math.round(v.salary * 0.5);
      var existing = v.enps || 0, oldDed = v.ded || 0;

      // Tax for a year in one regime with x of bonus added, n of it taken as employer NPS.
      function tax(rg, x, n) {
        var o = { regime: rg, salary: v.salary + x, age: age };
        if (nx) o.year = yr;   // round-103 G23
        if (rg === "old") o.dedOld = oldDed + existing + n; else o.dedNew = existing + n;
        return TB.tax.compute(o);
      }
      function room(rg) { return Math.max(0, Math.round((rg === "new" || v.govt ? 0.14 : 0.1) * basic) - existing); }

      var rg = v.regime === "old" ? "old" : "new", other = rg === "new" ? "old" : "new";
      var nps = Math.min(v.nps || 0, B, room(rg));
      var base = tax(rg, 0, 0), withB = tax(rg, B, nps), noNps = tax(rg, B, 0);
      var extra = withB.total - base.total, extraNo = noNps.total - base.total;
      var inHand = B - nps - extra;
      var effective = extra / B;
      var tdsM = base.total / 12;

      var res = {};
      [rg, other].forEach(function (k) {
        var n = k === rg ? nps : Math.min(v.nps || 0, B, room(k)), a0 = tax(k, 0, 0), a1 = tax(k, B, n);
        res[k] = { extra: a1.total - a0.total, inHand: B - n - (a1.total - a0.total) };
      });
      var cmp = ["new", "old"].map(function (k) {
        return { label: k === "new" ? "New regime" : "Old regime", value: res[k].inHand, win: res[k].inHand > res[k === "new" ? "old" : "new"].inHand,
          rows: [["Tax on the bonus", res[k].extra], ["Share of the bonus", T.pct(res[k].extra / B, 1)]] };
      });

      // Where the bonus is taxed at what rate.
      var bands = P.bands(function (x) { return tax(rg, x, 0).total; }, B);
      var ti0 = base.ti;
      var rows = bands.map(function (b) {
        return { cells: [T.money(b.from) + " to " + T.money(b.to), T.lakh(ti0 + b.from) + " to " + T.lakh(ti0 + b.to), b.tax, T.pct(b.rate, 1), P.bandWhy(rg, ti0, b.from, b.to, b.rate, age, yr)] };
      });
      var top = bands.length ? Math.max.apply(null, bands.map(function (b) { return b.rate; })) : 0;

      // Lines the bonus crosses.
      var lines = [], ti1 = noNps.ti, upto = TB.tax.rebateFor(yr).upto;
      if (rg === "new") {
        if (ti0 <= upto && ti1 > upto) lines.push("the " + T.lakh(upto) + " rebate line: tax is nil up to it, and the rebate fades out over the next stretch");
        else if (ti0 > upto && ti0 <= TB.tax.reliefEnd(yr) && base.rebate) lines.push("the end of marginal relief, which is still capping your tax");
      } else if (ti0 <= L.rebateOld && ti1 > L.rebateOld) lines.push("the " + T.lakh(L.rebateOld) + " line, above which the old-regime rebate of up to " + T.money(L.rebateOldMax) + " is lost");
      TB.tax.slabsFor(rg, age, true, yr).forEach(function (s) {
        if (s.from > 0 && s.from > ti0 && s.from < ti1 && !(rg === "new" && s.from === upto)) lines.push("the " + T.pct(s.rate) + " slab, which starts at " + T.lakh(s.from));
      });
      var sur = nx && nx.year === "next" && TB.tax.BUDGET.surcharge !== "same" ? TB.tax.BUDGET.surcharge[rg].map(function (x) { return [x[0], T.pct(x[1])]; }) :   // round-103 G23
        [[5e6, "10%"], [1e7, "15%"], [2e7, "25%"]].concat(rg === "old" ? [[5e7, "37%"]] : []);
      sur.forEach(function (l) {
        if (ti0 <= l[0] && ti1 > l[0]) lines.push("the " + T.lakh(l[0]) + " surcharge line: surcharge of " + l[1] + " starts on the tax, with marginal relief so you never pay more than the extra income");
      });
      var crossHint = lines.length ? "<b>Lines this bonus crosses.</b> Your taxable income goes from " + T.lakh(ti0) + " to " + T.lakh(ti1) + ". It crosses " + lines.join("; ") + "." :
        "<b>No new line.</b> Your taxable income goes from " + T.lakh(ti0) + " to " + T.lakh(ti1) + ", all inside one tax slab, so the whole bonus is taxed at the same rate" + (top ? ": " + T.pct(top, 1) + " with cess" : "") + ".";

      // Employer NPS option.
      var rm = room(rg), tryN = Math.min(rm, B), npsHtml = "", npsSave = 0;
      if (tryN > 0) {
        var tn = tax(rg, B, tryN), exN = tn.total - base.total;
        npsSave = extraNo - exN;
        var inN = B - tryN - exN;
        npsHtml = "<h3>Taking part as employer NPS</h3>" + T.table({ head: ["", "All in cash", M(tryN) + " to NPS"],
          rows: [["Tax on the bonus", extraNo, exN], ["Cash in hand", B - extraNo, inN], ["Goes into your NPS account", 0, tryN], ["Tax saved", "", npsSave]] }) +
          '<p class="small">Employer NPS comes off your income up to ' + (rg === "new" || v.govt ? "14%" : "10% (14% for government staff)") + " of basic pay and DA, " + M(rm + existing) + " a year on a basic of " + M(basic) + ". The money is locked until 60 apart from limited withdrawals, and part of what you take out later is taxed.</p>";
      }
      var hint = crossHint;
      if (!nps && tryN > 0 && npsSave > 0) hint += " <b>Option.</b> If your employer lets you, taking " + M(tryN) + " of it as employer NPS would save " + M(npsSave) + " in tax " + (nx && EN ? "that" : "this") + " year.";
      if (v.nps > room(rg) && room(rg) >= 0) hint += " <b>NPS limit.</b> Only " + M(room(rg)) + " can go in tax-free, so that is what was used.";

      var work = [["Your salary, before the bonus", "", v.salary]];
      work.push(["Tax on your salary alone", "Taxable income " + M(base.ti) + " in the " + (rg === "new" ? "new" : "old") + " regime, with cess", base.total]);
      work.push(["Add the bonus", nps ? M(B) + " less " + M(nps) + " taken as employer NPS" : "", B - nps]);
      work.push(["Tax on salary plus bonus", "Taxable income " + M(withB.ti), withB.total]);
      work.push(["Tax on the bonus", "The two figures subtracted", extra]);
      work.push(["Bonus in hand", "Bonus" + (nps ? " − NPS" : "") + " − tax on it", inHand]);
      work.push(["TDS in the bonus month", "Usual monthly TDS " + M(tdsM) + " (a twelfth of the year’s tax before the bonus) plus the tax on the bonus", tdsM + extra]);

      return {
        ty: nx ? nx.rates : "",   // round-103 G23: the year named in copied text
        verdict: "You keep " + (nx && EN && !nx.final ? "about " : "") + "<em>" + M(inHand) + "</em> of your " + M(B) + " bonus",
        sub: "Tax on it is " + M(extra) + ", " + T.pct(effective, 1) + " of the bonus" + (top && Math.abs(top - effective) > 0.002 ? ", though the top slice is taxed at " + T.pct(top, 1) : "") + ". Your payslip for the bonus month should show about " + M(tdsM + extra) + " of tax cut.",
        cmp: cmp,
        rows: [nx ? [mark("Tax year"), mark(NY + ", " + nx.tag)] : null, ["Bonus", B], nps ? ["Taken as employer NPS", -nps] : null, ["Tax on the bonus, with cess", -extra], ["Bonus in your bank", inHand],
          ["Usual monthly TDS", tdsM], ["TDS in the bonus month", tdsM + extra]],
        table: { head: ["Part of the bonus", "Your taxable income there", "Tax on it", "Rate", "Why"], rows: rows },
        html: npsHtml,
        hint: hint,
        work: work,
        notes: ["Your employer may spread the extra tax over the months left in the year instead of cutting it all in the bonus month. Either way the year’s tax is the same, and any excess comes back as a refund when you file.",
          "The bonus is added to your salary and taxed in the year it is paid, not the year it is earned for."],
        n: { base: base.total, withB: withB.total, extra: extra, inHand: Math.round(inHand), tdsMonth: Math.round(tdsM + extra), tdsUsual: Math.round(tdsM),
          bands: bands.length, topRate: Math.round(top * 10000) / 10000, effective: Math.round(effective * 10000) / 10000, npsSave: npsSave, npsRoom: rm,
          extraNew: res["new"].extra, extraOld: res.old.extra, inHandNew: Math.round(res["new"].inHand), inHandOld: Math.round(res.old.inHand),
          b1to: bands[0] ? bands[0].to : 0, b1rate: bands[0] ? Math.round(bands[0].rate * 10000) / 10000 : 0, b2rate: bands[1] ? Math.round(bands[1].rate * 10000) / 10000 : 0,
          b2from: bands[1] ? bands[1].from : 0, ti0: ti0, ti1: ti1 },
        share: "On a bonus of " + M(B) + " I keep about " + M(inHand) + " after tax." + (nx ? "\nTax year " + NY + ", " + nx.tag + "." : ""),
        csv: (nx ? [["Tax year " + NY + ", " + nx.tag]] : []).concat([["Part of the bonus", "Taxable income there", "Tax", "Rate"]], rows.map(function (r) { return r.cells.slice(0, 4).map(function (c) { return typeof c === "number" ? Math.round(c) : c; }); }))
      };
    }
  });
})();

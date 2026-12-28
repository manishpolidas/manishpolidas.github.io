/* Late filing fee calculator: the fee, the interest and what else a late return loses. Sums are in ret-core.js. */
(function () {
  var R = TB.ret, money = TB.T.money;
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }

  // ---- BEGIN round-94 F18: "missed 31 July, what now": the tax, fee and interest as one amount, and the losses that are
  // lost, right under the headline. The fee and interest are TB.ret.late's own figures; nothing it returns is changed.
  // English on every language version (lang="en-IN").
  function owed(r, v) {
    if (r.empty || r.n.status !== "belated") return null;
    var on = R.pd(v.payon), filed = R.pd(v.fdate) || R.today();
    var paid = v.pay > 0 && (on == null || on <= filed) ? v.pay : 0, tax = Math.max(0, (v.unpaid || 0) - paid);
    return { tax: tax, all: tax + r.n.total };
  }
  function paint(r, o) {
    var box = document.getElementById("ret-now"), sub = document.getElementById("tsub");
    if (!box) {
      if (!o || !sub) return;
      box = el("div", null, "retnow"); box.id = "ret-now"; box.lang = "en-IN";
      sub.parentNode.insertBefore(box, sub.nextSibling);
    }
    box.textContent = "";
    box.hidden = !o;
    if (!o) return;
    var p = el("p"), q = el("p", null, "small"), a = el("a", "interest calculator");
    p.appendChild(el("b", o.all ? "To pay before you file: " + money(o.all) : "Nothing to pay before you file"));
    box.appendChild(p);
    if (o.all) box.appendChild(el("p", "Tax " + money(o.tax) + " + late fee " + money(r.n.fee) + " + interest " + money(r.n.interest) + "."));
    box.appendChild(el("p", "Lost by filing late: this year’s business or capital loss can’t be carried forward."));
    if (o.tax || r.n.interest) {
      q.appendChild(document.createTextNode("Not counted here: interest for short advance tax, if your tax after TDS was ₹10,000 or more. See the "));
      a.href = TB.base + "interest-234-calculator/";
      q.appendChild(a); q.appendChild(document.createTextNode("."));
      box.appendChild(q);
    }
  }
  // ---- END round-94 F18

  R.startOn(true);
  TB.tool({
    calc: function (v) {
      var r = R.late(v), o = owed(r, v);
      if (o) { r.owed = o; r.n.owed = o.all; }
      return r;
    },
    render: function (r) { paint(r, r.owed); }
  });
})();

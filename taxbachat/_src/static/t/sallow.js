/* Special allowances: the tax-free part of the allowances in rule 280 of the Income-tax Rules, 2026 (remote and
   tough-location, field area, counter-insurgency, high altitude, island duty, Siachen, running, underground, helper
   and research), what is taxed, and the tax effect. Old regime only (rule 280(3)). The limits come from
   tools/special_allowances.py through TB.T.data(). */
(function () {
  var T = TB.T, R = Math.round, M = T.money, YEAR = "2026-27";

  function types() {
    var d = T.data() || {}, by = {};
    (d.types || []).forEach(function (t) { by[t.k] = t; });
    return { by: by, field: d.field || [], remote: d.remote || [], share: (d.runShare || 0) / 100 };
  }

  // Show only the fields a row's allowance needs.
  function toggle() {
    var D = types();
    document.querySelectorAll('[data-rep="al"] .reprow').forEach(function (row) {
      var s = row.querySelector("select"), t = s && D.by[s.value];
      row.querySelectorAll(".sa-if").forEach(function (el) { el.hidden = !t || el.getAttribute("data-kinds") !== t.kind; });
    });
  }

  function short(t) { return t.label.replace(/:.*$/, ""); }

  // One row: { ex, taxed, got, how, err }.
  function one(t, p, basic, D) {
    var a = Math.max(0, p.am || 0), m = p.mo, got, cap, ex, how;
    if (!(m > 0) || m > 12) return { err: "Months for " + short(t) + " should be from 1 to 12." };
    got = a * m;
    if (t.kind === "spent") {
      var sp = Math.max(0, p.sp || 0);
      ex = Math.min(got, sp);
      how = "Least of the allowance " + M(R(got)) + " and what you spent " + M(R(sp));
      return { ex: R(ex), got: R(got), how: how, noSpend: !sp && got > 0 };
    }
    if (t.kind === "pct") {
      if (!basic) return { err: "Enter your basic pay a month: the " + short(t).toLowerCase() + " limit is " + t.fig + "% of it." };
      cap = basic * t.fig / 100;
      how = t.fig + "% of basic pay " + M(R(basic)) + " = " + M(R(cap)) + " a month";
    } else if (t.kind === "run") {
      if (p.da) return { ex: 0, got: R(got), how: "Nothing: you also get a daily allowance for the journeys", daily: true };
      cap = Math.min(a * D.share, t.fig);
      how = R(D.share * 100) + "% of " + M(R(a)) + ", up to " + M(t.fig) + " a month";
    } else {
      cap = t.fig;
      how = "Up to " + M(t.fig) + " a month";
    }
    ex = Math.min(a, cap) * m;
    return { ex: R(ex), got: R(got), how: how + (m !== 12 ? ", for " + (+m.toFixed(2)) + " months" : ", for 12 months") };
  }

  TB.tool({
    init: function (ctx) { ctx.form.addEventListener("change", toggle); toggle(); },
    render: function () { toggle(); },
    calc: function (v) {
      var D = types(), list = T.list(v, "al"), rows = [], basic = Math.max(0, v.basic || 0);
      for (var i = 0; i < list.length; i++) {
        var p = list[i], t = D.by[p.ty];
        if (!t) continue;
        if (!p.am && !(t.kind === "spent" && p.sp)) continue;
        if (p.am < 0) return { empty: true, emptySub: "An allowance can’t be negative." };
        var q = { am: p.am, mo: v._given["mo_" + p._i] ? p.mo : 12, sp: p.sp, da: p.da };
        var o = one(t, q, basic, D);
        if (o.err) return { empty: true, emptySub: o.err };
        o.t = t; o.n = rows.length + 1;
        rows.push(o);
      }
      if (!rows.length) return { empty: true, emptySub: "Pick an allowance and type what you get a month." };

      // Remote-area limits (Sl. Nos. 1 to 3) apply only when no field-area exemption (Sl. Nos. 4, 5, 9) is claimed:
      // keep whichever set gives more.
      var sum = function (keys) { return rows.filter(function (o) { return keys.indexOf(o.t.k) >= 0; }).reduce(function (s, o) { return s + o.ex; }, 0); };
      var fieldEx = sum(D.field), remoteEx = sum(D.remote), clash = "";
      if (fieldEx > 0 && remoteEx > 0) {
        var drop = remoteEx > fieldEx ? D.field : D.remote;
        clash = remoteEx > fieldEx ? "field" : "remote";
        rows.forEach(function (o) { if (drop.indexOf(o.t.k) >= 0) { o.ex = 0; o.how = "Not claimed: rule 280 allows remote-area or field-area, not both"; } });
      }

      var got = 0, exOld = 0;
      rows.forEach(function (o) { o.taxed = o.got - o.ex; got += o.got; exOld += o.ex; });
      var isNew = v.regime === "new", ex = isNew ? 0 : exOld, taxed = got - ex;

      if (v.salary && v.salary < got) return { empty: true, emptySub: "Your gross salary is less than these allowances. Gross salary includes them: check the figures." };

      var t = null;
      if (v.salary) {
        var base = { year: YEAR, other: v.other || 0, age: v.age };
        var oNo = TB.tax.compute(Object.assign({}, base, { regime: "old", salary: v.salary, dedOld: v.ded || 0 }));
        var oW = TB.tax.compute(Object.assign({}, base, { regime: "old", salary: v.salary - exOld, dedOld: v.ded || 0 }));
        var nw = TB.tax.compute(Object.assign({}, base, { regime: "new", salary: v.salary }));
        t = { oNo: oNo.total, oW: oW.total, nw: nw.total, saved: oNo.total - oW.total, best: oW.total < nw.total ? "old" : "new" };
      }

      var verdict = isNew ? "Tax-free in the new regime: <em>" + M(0) + "</em>" : "Tax-free: <em>" + M(ex) + "</em> a year";
      var sub;
      if (isNew) {
        sub = "Rule 280(3) taxes all " + M(got) + " of these allowances in the new regime. In the old regime " + M(exOld) + " would be tax-free.";
        if (t) sub += " Old regime with it: " + M(t.oW) + "; new regime: " + M(t.nw) + ". The " + (t.best === "old" ? "old" : "new") + " regime is cheaper" + (t.oW !== t.nw ? " by " + M(Math.abs(t.oW - t.nw)) : "") + ".";
      } else {
        sub = (taxed ? M(taxed) + " of your " + M(got) + " is taxed as salary. " : "All of it is tax-free. ") + "Old regime only.";
        if (t) sub += " It cuts your old-regime tax by " + M(t.saved) + ". Old regime with it: " + M(t.oW) + "; new regime: " + M(t.nw) +
          ". The " + (t.best === "old" ? "old" : "new") + " regime is cheaper" + (t.oW !== t.nw ? " by " + M(Math.abs(t.oW - t.nw)) : "") + ".";
        else sub += " Add your gross salary to see the tax it saves.";
      }

      var hints = [];
      if (clash) hints.push("<b>Remote area or field area, not both.</b> Rule 280 lets the remote-area limits (Sl. Nos. 1 to 3) apply only when the field area, modified field area or counter-insurgency exemption (Sl. Nos. 4, 5 or 9) is not claimed, so the " +
        (clash === "field" ? "remote-area one, which gives more, is kept" : "field-area one, which gives more, is kept") + ". If they were for different postings in different months, ask your pay office or a CA.");
      if (rows.some(function (o) { return o.daily; })) hints.push("<b>Running allowance with a daily allowance.</b> Sl. No. 6 covers only staff who get no daily allowance for the journeys, so all of it is taxed.");
      if (rows.some(function (o) { return o.noSpend; })) hints.push("<b>Enter what you spent.</b> A helper or research allowance is tax-free only to the extent you spend it on that purpose; with nothing spent, all of it is taxed.");
      if (isNew) hints.push("<b>New regime.</b> You can choose the old regime in your return, filed by the due date, even if your employer used the new one.");

      var work = rows.map(function (o) {
        return [o.n + ". " + short(o.t) + " (" + o.t.sl + ")", o.how, o.ex];
      });
      if (isNew) work.push(["New regime", "Rule 280(3): none of these allowances is tax-free", 0]);
      work.push(["Taxed as salary", "Allowances " + M(got) + " minus the tax-free part", taxed]);
      if (t) work.push(["Old regime tax without the exemption", "", t.oNo], ["Old regime tax with it", "", t.oW], ["New regime tax", "Allowances taxed in full", t.nw]);
      work.push(["Tax-free", isNew ? "New regime" : "Added up", ex]);

      return {
        verdict: verdict,
        sub: sub,
        table: { head: ["Allowance", "Received", "Tax-free (old)", "Taxed"],
          rows: rows.map(function (o) { return [short(o.t), o.got, o.ex, isNew ? o.got : o.taxed]; }),
          foot: ["Total", got, exOld, taxed] },
        rows: [["Allowances received", got], ["Tax-free", ex], ["Taxed as salary", taxed],
          t ? ["Tax saved in the old regime", isNew ? 0 : t.saved] : null, t ? ["Old regime tax with it", t.oW] : null, t ? ["New regime tax", t.nw] : null],
        hint: hints.join(" "),
        work: work,
        notes: ["Limits from rule 280(2) of the Income-tax Rules, 2026 and its Table, and rule 280(1)(e) and (f) for helper and research allowances. The place lists are long: check your posting in the rule.",
          "Only the months you were posted there count. Anything above the limit is taxed with your salary."],
        n: { got: got, ex: ex, exOld: exOld, taxed: taxed, saved: t && !isNew ? t.saved : 0, oldTax: t ? t.oW : 0, newTax: t ? t.nw : 0, oldNo: t ? t.oNo : 0, rows: rows.length },
        share: isNew ? "In the new regime none of my special allowances is tax-free; in the old regime " + M(exOld) + " would be." : "Tax-free special allowances for 2026-27: " + M(ex) + " a year.",
        csv: [["Allowance", "Rule 280", "Received", "Tax-free (old regime)", "Taxed"]].concat(rows.map(function (o) {
          return [short(o.t), o.t.sl, o.got, o.ex, isNew ? o.got : o.taxed];
        })).concat([["Total", "", got, exOld, taxed]]).concat(t ? [["Old regime tax with it", "", t.oW, "", ""], ["New regime tax", "", t.nw, "", ""]] : [])
      };
    }
  });
})();

/* LTA and salary allowances: the tax-free part of the leave travel allowance (Schedule III Sl. No. 8, rule 278),
   children's education and hostel allowances (rule 280(2) Table Sl. Nos. 7 and 8), the transport allowance for an
   employee with a disability (Sl. No. 10), the uniform allowance (rule 280(1)(g)) and the tour, transfer, daily and
   conveyance allowances (rule 280(1)(a) to (d)); what is taxed, and the tax in each regime. The new regime keeps only
   280(1)(a) to (d) and Sl. No. 10 (rule 280(3); LTA is out by section 202(2)(a)(i)). The limits come from
   tools/salary_allowances.py through TB.T.data(). */
(function () {
  var T = TB.T, R = Math.round, M = T.money, YEAR = "2026-27";

  function lim() { return (T.data() || {}).lim || {}; }

  // Show only the fields a journey's mode needs.
  function toggle() {
    document.querySelectorAll('[data-rep="tr"] .reprow').forEach(function (row) {
      var s = row.querySelector("select"), m = s ? s.value : "";
      row.querySelectorAll(".slw-if").forEach(function (el) {
        el.hidden = (el.getAttribute("data-modes") || "").split(" ").indexOf(m) < 0;
      });
    });
  }

  var MODE = { air: "Air", rail: "Rail route", pub: "Public transport", road: "Road, no transport" };

  // Months: blank is 12; otherwise 1 to 12 (decimals allowed for part months).
  function months(v, id, label) {
    if (!v._given[id]) return 12;
    var m = v[id];
    return m > 0 && m <= 12 ? m : { err: "Months for the " + label + " should be from 1 to 12." };
  }

  // LTA journeys: { ex (sum before the LTA cap), rows: [[journey, how, amount]], used, carry, hints, err }.
  function lta(v, L) {
    var prev = +v.prev || 0, done = +v.done || 0, carryLeft = prev < L.journeys, used = done, hints = [], rows = [], ex = 0, carried = false;
    // The carry-over goes to the first journey availed in calendar 2026 (rule 278(3)); journeys in January to March
    // 2026 came first, so one of them took it.
    if (done > 0 && carryLeft) { used = done - 1; carryLeft = false; carried = true; }
    var list = T.list(v, "tr").filter(function (p) { return p.co > 0; });
    list = list.filter(function (p) { return p.wh !== "y27"; }).concat(list.filter(function (p) { return p.wh === "y27"; }));
    for (var i = 0; i < list.length; i++) {
      var p = list[i], name = "Journey " + (i + 1) + " (" + (MODE[p.md] || p.md) + (p.wh === "y27" ? ", Jan-Mar 2027" : ", 2026") + ")";
      if (p.co < 0 || p.li < 0 || p.km < 0) return { err: "Fares and distances can’t be negative." };
      if (p.ab) { rows.push([name, "Not covered: the rule is for travel to a place in India", 0]); hints.push("<b>Outside India.</b> Schedule III Sl. No. 8 covers travel “to any place in India”, so a trip that includes a place abroad gets nothing here."); continue; }
      var cap, how;
      if (p.md === "road") {
        if (!(p.km > 0)) return { err: "Enter the distance by the shortest route for journey " + (i + 1) + ": the limit is ₹" + L.km + " a km." };
        cap = L.km * p.km;
        how = "₹" + L.km + " × " + (+p.km.toFixed(2)) + " km = " + M(R(cap));
      } else if (v._given["li_" + p._i] && p.li > 0) {
        cap = p.li;
        how = "Limit " + M(R(cap));
      } else {
        cap = p.co;
        how = "Limit not given: taken as what you paid";
      }
      var amt = Math.min(p.co, cap);
      how = "Lower of the fare " + M(R(p.co)) + " and the limit; " + how;
      if (carryLeft && p.wh !== "y27") {
        carryLeft = false; carried = true;
        how += "; carried over from 2022 to 2025 (rule 278(3)), not one of the two for 2026 to 2029";
      } else if (used < L.journeys) {
        used++;
        how += "; journey " + used + " of " + L.journeys + " for 2026 to 2029";
      } else {
        amt = 0;
        how = "Nothing: the two journeys for 2026 to 2029 are used (rule 278(2))";
        hints.push("<b>Two journeys a block.</b> Rule 278(2) allows two journeys in 2026 to 2029" + (prev < L.journeys ? ", plus one carried into 2026" : "") + ". You can choose which journeys to claim: the calculator takes them in the order you took them.");
      }
      amt = R(amt);
      ex += amt;
      rows.push([name, how, amt]);
    }
    return { ex: ex, rows: rows, used: used, carried: carried, hints: hints, n: list.length };
  }

  function spent(got, sp) { return Math.min(Math.max(0, got || 0), Math.max(0, sp || 0)); }

  TB.tool({
    init: function (ctx) { ctx.form.addEventListener("change", toggle); toggle(); },
    render: function () { toggle(); },
    calc: function (v) {
      var L = lim(), rows = [], hints = [], work = [], isNew = v.regime === "new";
      var neg = ["lta", "cea_m", "hs_m", "ta_m", "ta_da", "un_got", "un_sp", "tt_got", "tt_sp", "dl_got", "dl_sp", "cv_got", "cv_sp"].some(function (k) { return v[k] < 0; });
      if (neg) return { empty: true, emptySub: "An allowance or a spend can’t be negative." };

      // Leave travel allowance.
      var J = lta(v, L);
      if (J.err) return { empty: true, emptySub: J.err };
      var got = Math.max(0, v.lta || 0);
      hints = hints.concat(J.hints);
      if (got || J.n) {
        var lx = Math.min(got, J.ex);
        J.rows.forEach(function (w) { work.push(["LTA: " + w[0], w[1], w[2]]); });
        if (J.ex > got) work.push(["LTA: capped at the LTA paid", "Journeys " + M(J.ex) + ", LTA in salary " + M(got), lx]);
        if (!got) hints.push("<b>No LTA in your salary.</b> The exemption is for a travel concession your employer pays; type the LTA you got.");
        else if (!J.n) hints.push("<b>No journey yet.</b> LTA is tax-free only against travel you actually take on leave; add the journey and its fare.");
        rows.push({ k: "lta", label: "Leave travel allowance", sl: "Sl. No. 8, rule 278", got: got, exOld: lx, exNew: 0 });
      }

      // Children's education and hostel allowances: a monthly limit a child, two children at most.
      var kid = function (key, label, per, sl) {
        var a = Math.max(0, v[key + "_m"] || 0);
        if (!a) return null;
        var m = months(v, key + "_mo", label.toLowerCase());
        if (m.err) return m;
        var k = Math.min(+v[key + "_k"] || 0, L.kids), cap = per * k, ex = R(Math.min(a, cap) * m);
        if (!k) hints.push("<b>" + label + ".</b> Say how many children it is for: with none, all of it is taxed.");
        work.push([label, M(per) + " × " + k + (k === 1 ? " child" : " children") + " = " + M(cap) + " a month against " + M(R(a)) + ", for " + (+m.toFixed(2)) + " months", ex]);
        rows.push({ k: key, label: label, sl: sl, got: R(a * m), exOld: ex, exNew: 0 });
        return null;
      };
      var e1 = kid("cea", "Children’s education allowance", L.cea, "Rule 280(2) Sl. No. 7") || kid("hs", "Hostel allowance", L.hostel, "Rule 280(2) Sl. No. 8");
      if (e1 && e1.err) return { empty: true, emptySub: e1.err };

      // Transport allowance for an employee with a disability: both regimes.
      var ta = Math.max(0, v.ta_m || 0), tda = Math.max(0, v.ta_da || 0);
      if (ta || tda) {
        var tm = months(v, "ta_mo", "transport allowance");
        if (tm.err) return { empty: true, emptySub: tm.err };
        var tcap = v.ta_city === "other" ? L.taOther : L.taMetro, tex = 0, thow;
        if (v.ta_ok) {
          tex = R((Math.min(ta, tcap) + tda) * tm);
          thow = M(tcap) + " a month (" + (v.ta_city === "other" ? "elsewhere" : "metro city") + ") against " + M(R(ta)) + (tda ? ", plus the dearness allowance on it " + M(R(tda)) : "") + ", for " + (+tm.toFixed(2)) + " months";
        } else {
          thow = "Nothing: only for the disabilities Sl. No. 10 names";
          hints.push("<b>Transport allowance.</b> It is tax-free only for an employee who is blind, deaf and dumb, or orthopaedically handicapped with a disability of the lower or upper limbs. For others it is salary.");
        }
        work.push(["Transport allowance (disability)", thow, tex]);
        rows.push({ k: "ta", label: "Transport allowance (disability)", sl: "Rule 280(2) Sl. No. 10", got: R((ta + tda) * tm), exOld: tex, exNew: tex });
      }

      // Allowances tax-free up to what is spent.
      var sp = function (k, label, sl, newOk, gotK, spK, blocked) {
        var g = Math.max(0, v[gotK] || 0);
        if (!g) return;
        var ex = blocked ? 0 : spent(g, v[spK]);
        work.push([label, blocked ? "Nothing: your employer also gives free conveyance (rule 280(1)(d))" : "Lower of the allowance " + M(R(g)) + " and what you spent " + M(R(Math.max(0, v[spK] || 0))), R(ex)]);
        if (!blocked && !(v[spK] > 0)) hints.push("<b>Enter what you spent.</b> The " + label.toLowerCase() + " is tax-free only to the extent you spend it on that purpose; with nothing spent, all of it is taxed.");
        rows.push({ k: k, label: label, sl: sl, got: R(g), exOld: R(ex), exNew: newOk ? R(ex) : 0 });
      };
      sp("un", "Uniform allowance", "Rule 280(1)(g)", false, "un_got", "un_sp");
      sp("tt", "Tour and transfer allowance", "Rule 280(1)(a), (b)", true, "tt_got", "tt_sp");
      sp("dl", "Daily allowance", "Rule 280(1)(c)", true, "dl_got", "dl_sp");
      sp("cv", "Conveyance allowance", "Rule 280(1)(d)", true, "cv_got", "cv_sp", !!v.cv_free);

      if (!rows.length) return { empty: true, emptySub: "Enter your LTA and a journey, or open another allowance." };

      var tot = { got: 0, exOld: 0, exNew: 0 };
      rows.forEach(function (o) { tot.got += o.got; tot.exOld += o.exOld; tot.exNew += o.exNew; });
      var ex = isNew ? tot.exNew : tot.exOld, taxed = tot.got - ex;
      if (v.salary && v.salary < tot.got) return { empty: true, emptySub: "Your gross salary is less than these allowances. Gross salary includes them: check the figures." };

      var t = null;
      if (v.salary) {
        var base = { year: YEAR, other: v.other || 0, age: v.age };
        var c = function (regime, s) { return TB.tax.compute(Object.assign({}, base, { regime: regime, salary: s, dedOld: v.ded || 0 })).total; };
        t = { oNo: c("old", v.salary), oW: c("old", v.salary - tot.exOld), nNo: c("new", v.salary), nW: c("new", v.salary - tot.exNew) };
        t.oSaved = t.oNo - t.oW; t.nSaved = t.nNo - t.nW; t.best = t.oW < t.nW ? "old" : "new";
      }

      var verdict = "Tax-free: <em>" + M(ex) + "</em> a year";
      var sub = (taxed ? M(taxed) + " of your " + M(tot.got) + " is taxed as salary" : "All " + M(tot.got) + " is tax-free") + " in the " + (isNew ? "new" : "old") + " regime.";
      if (isNew && tot.exOld > tot.exNew) sub += " In the old regime " + M(tot.exOld) + " would be tax-free.";
      if (t) sub += " It cuts your " + (isNew ? "new" : "old") + "-regime tax by " + M(isNew ? t.nSaved : t.oSaved) + ". Old regime with it: " + M(t.oW) + "; new regime: " + M(t.nW) + ". The " + t.best + " regime is cheaper" + (t.oW !== t.nW ? " by " + M(Math.abs(t.oW - t.nW)) : "") + ".";
      else sub += " Add your gross salary to see the tax it saves.";

      if (isNew && tot.exOld > tot.exNew) hints.push("<b>New regime.</b> LTA, the education, hostel and uniform allowances are taxed in full (section 202(2)(a) and rule 280(3)). You can choose the old regime in your return, filed by the due date, even if your employer used the new one.");
      if (J.carried && J.n) hints.push("<b>Carry-over used.</b> Rule 278(3): because you got fewer than two journeys exempt in 2022 to 2025, the first journey you took in 2026 is exempt without using one of the two for 2026 to 2029.");

      if (isNew) work.push(["New regime", "Only rule 280(1)(a) to (d) and Sl. No. 10 stay tax-free (rule 280(3))", tot.exNew]);
      work.push(["Tax-free", isNew ? "New regime" : "Old regime, added up", ex], ["Taxed as salary", "Allowances " + M(tot.got) + " minus the tax-free part", taxed]);
      if (t) work.push(["Old regime tax without the exemptions", "", t.oNo], ["Old regime tax with them", "", t.oW],
        ["New regime tax without them", "", t.nNo], ["New regime tax with them", "", t.nW]);

      var uniq = [];
      hints.forEach(function (h) { if (uniq.indexOf(h) < 0) uniq.push(h); });
      return {
        verdict: verdict,
        sub: sub,
        table: { head: ["Allowance", "Received", "Tax-free (old)", "Tax-free (new)"],
          rows: rows.map(function (o) { return [o.label, o.got, o.exOld, o.exNew]; }),
          foot: ["Total", tot.got, tot.exOld, tot.exNew] },
        rows: [["Allowances received", tot.got], ["Tax-free", ex], ["Taxed as salary", taxed],
          t ? ["Tax saved in your regime", isNew ? t.nSaved : t.oSaved] : null, t ? ["Old regime tax with them", t.oW] : null, t ? ["New regime tax with them", t.nW] : null],
        hint: uniq.join(" "),
        work: work,
        notes: ["LTA from Schedule III Sl. No. 8 of the Income-tax Act, 2025 and rule 278 of the Income-tax Rules, 2026; the other limits from rule 280(1) and (2), and the new regime from section 202(2)(a) and rule 280(3).",
          "LTA counts only the fare for travel in India, for you and the family members who count. Keep tickets and boarding passes for your employer (Form 124)."],
        n: { got: tot.got, ex: ex, exOld: tot.exOld, exNew: tot.exNew, taxed: taxed, lta: rows.filter(function (o) { return o.k === "lta"; }).reduce(function (s, o) { return s + o.exOld; }, 0),
          used: J.used, carried: J.carried ? 1 : 0, saved: t ? (isNew ? t.nSaved : t.oSaved) : 0, oldNo: t ? t.oNo : 0, oldTax: t ? t.oW : 0, newNo: t ? t.nNo : 0, newTax: t ? t.nW : 0, rows: rows.length },
        share: "Tax-free salary allowances for 2026-27 in the " + (isNew ? "new" : "old") + " regime: " + M(ex) + " a year.",
        csv: [["Allowance", "Where in the law", "Received", "Tax-free (old regime)", "Tax-free (new regime)"]].concat(rows.map(function (o) {
          return [o.label, o.sl, o.got, o.exOld, o.exNew];
        })).concat([["Total", "", tot.got, tot.exOld, tot.exNew]]).concat(t ? [["Old regime tax with them", "", t.oW, "", ""], ["New regime tax with them", "", t.nW, "", ""]] : [])
      };
    }
  });
})();

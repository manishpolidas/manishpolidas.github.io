/* Parents' tax concierge (tools/parents_concierge.py has the sources, read in the Gazette text of the Income-tax Act, 2025).
   Per parent: tax in both regimes (TB.tax.compute, age for the old regime's senior slabs); section 153 interest deduction
   (TB.tax.L.ttb, seniors); section 126 own premium / medical bills of an uninsured senior (TB.tax.L.d80, d80Senior);
   Form 121 under section 393(6) (nil tax; under 60 also interest etc. within the income not taxed at all); the
   specified senior citizen test of section 402(39) and section 263(8)(b); no advance tax at 60+ (section 403(3)).
   The child's claim: section 126(2)(b) and (d), one limit for both parents. Dates: the tax calendar, via #ptc-cal. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var day = function (iso) { var p = iso.split("-"); return +p[2] + " " + MON[+p[1] - 1] + " " + p[0]; };
  var idLike = function (s) { return /[A-Z]{5}\d{4}[A-Z]/i.test(s) || /\d{4}\s?\d{4}\s?\d{4}/.test(s); };

  function calEvents() {
    var el = document.getElementById("ptc-cal");
    try { return el ? JSON.parse(el.getAttribute("data-ev") || "[]") : []; } catch (e) { return []; }
  }

  function parent(v, k, fallback) {
    var g = function (f) { return v[k + "_" + f] || 0; };
    var age = g("age"), pen = g("pen"), fd = g("fd"), oth = g("oth");
    if (!age && !pen && !fd && !oth) return null;
    var nm = String(v[k + "_nm"] || "").trim().slice(0, 30), bad = idLike(nm);
    if (!nm || bad) nm = fallback;
    var senior = age >= 60, insured = g("hi") > 0 || g("chi") > 0;
    var cap = senior ? L.d80Senior : L.d80;
    var own = Math.min(cap, g("hi") + (senior && !insured ? g("med") : 0));
    var ttb = senior ? Math.min(L.ttb, fd) : 0;
    var base = { age: age, salary: pen, other: fd + oth };
    var nw = TB.tax.compute(Object.assign({}, base, { regime: "new" }));
    var od = TB.tax.compute(Object.assign({}, base, { regime: "old", dedOld: own + ttb }));
    var best = od.total < nw.total ? "old" : "new", pick = best === "old" ? od : nw;
    var nil = pick.total === 0;
    var basic = TB.tax.slabsFor(best, age, true)[0].to;
    var f121 = nil && (senior || fd + oth <= basic);
    var sp = age >= 75 && pen > 0 && oth === 0 && !!v[k + "_same"];
    return { k: k, nm: nm, bad: bad, age: age, pen: pen, fd: fd, oth: oth, senior: senior, insured: insured, own: own, ttb: ttb,
      nw: nw, od: od, best: best, pick: pick, nil: nil, basic: basic, f121: f121, sp: sp,
      hi: g("hi"), med: g("med"), chi: g("chi"), cmed: senior && !insured ? g("cmed") : 0, cmedOff: !(senior && !insured) && g("cmed") > 0 };
  }

  function icsText(ev) {
    var raw = TB.icsText(ev).replace(/\r\n /g, "").split("\r\n"), k = 0;
    return raw.map(function (l) {
      if (l.indexOf("UID:") === 0) l = "UID:parents-" + (++k) + "-" + /\d{8}/.exec(l)[0] + "@taxbachat";
      return TB.icsFold(l.replace("SUMMARY:Last day: ", "SUMMARY:"));
    }).join("\r\n");
  }

  TB.tool({
    init: function (ctx) {
      var clr = document.getElementById("ptc-clear"), reset = document.getElementById("treset");
      if (clr && reset) clr.addEventListener("click", function () { reset.click(); });
      var b = document.createElement("button");
      b.type = "button"; b.className = "lnk"; b.id = "ptc-ics"; b.textContent = "Download reminders (.ics)";
      if (clr && clr.parentNode) clr.parentNode.appendChild(b);
      b.addEventListener("click", function () {
        var r = ctx.last;
        if (!r || r.empty || !r.ev || !r.ev.length) return;
        var el = document.createElement("a");
        el.href = URL.createObjectURL(new Blob([icsText(r.ev)], { type: "text/calendar" }));
        el.download = "parents-tax-reminders.ics"; document.body.appendChild(el); el.click(); el.remove();
      });
    },
    calc: function (v) {
      var ps = [parent(v, "p1", "First parent"), parent(v, "p2", "Second parent")].filter(Boolean);
      if (!ps.length) return { empty: true, emptySub: "Enter at least one parent’s age and income for the year." };
      for (var i = 0; i < ps.length; i++) {
        if (!ps[i].age) return { empty: true, emptySub: "Enter " + TB.esc(ps[i].nm) + "’s age on 31 March 2027." };
        if (ps[i].age > 120) return { empty: true, emptySub: "Check " + TB.esc(ps[i].nm) + "’s age: it should be in years." };
      }
      var n = {}, rows = [], hints = [], notes = [], work = [], tbl = [], csv = [["Parent", "New regime tax", "Old regime tax", "Cheaper", "Form 121", "No return at 75"]];
      ps.forEach(function (p) {
        var nm = TB.esc(p.nm), K = p.k;
        n[K + "new"] = p.nw.total; n[K + "old"] = p.od.total; n[K + "tax"] = p.pick.total;
        n[K + "f121"] = p.f121 ? 1 : 0; n[K + "sp"] = p.sp ? 1 : 0; n[K + "own"] = p.own; n[K + "ttb"] = p.ttb;
        tbl.push([nm, p.nw.total, p.od.total, (p.best === "old" ? "Old" : "New") + " regime",
          p.f121 ? "Yes" : "No", p.age < 75 ? "Under 75" : p.sp ? "May apply" : "Not met"]);
        csv.push([p.nm, p.nw.total, p.od.total, p.best, p.f121 ? "yes" : "no", p.age < 75 ? "under 75" : p.sp ? "may apply" : "not met"]);
        work.push([nm + ": new regime", "Pension less the standard deduction, plus interest and other income: " + M(R(p.nw.ti)) + " taxable", p.nw.total]);
        work.push([nm + ": old regime", "Deductions: interest " + M(p.ttb) + " (section 153), health " + M(p.own) + " (section 126); " + M(R(p.od.ti)) + " taxable" + (p.age >= 80 ? ", 80-plus slabs" : p.senior ? ", 60-plus slabs" : ""), p.od.total]);

        var line = "<b>" + nm + " (" + p.age + ")</b>: " + (p.pick.total ? M(p.pick.total) + " in the " + p.best + " regime" : "no tax in the " + p.best + " regime") + ". ";
        if (p.fd) {
          if (p.f121) line += "Can give each bank Form 121 (the old 15H) to stop TDS on the interest. ";
          else if (p.nil) line += "Tax is nil, but under 60 Form 121 also needs the interest and other income within " + M(p.basic) + ", which it is not, so TDS may be deducted and claimed back in the return. ";
          else line += "Form 121 is not for them: the tax for the year is not nil. ";
        }
        if (p.senior) line += "No advance tax (resident, 60 or more, no business income). ";
        if (p.age >= 75) {
          line += p.sp ? "Meets the no-return conditions at 75 if the pension bank is a specified bank: give it Form 125 and it deducts the tax. "
            : "The no-return rule at 75 does not fit: it needs pension" + (p.oth ? " and no income other than interest" : "") + (v[K + "_same"] ? "" : ", with all interest from the bank that pays the pension") + ". ";
        }
        hints.push(line);
        if (p.bad) notes.push("A name box looked like a PAN or Aadhaar number, so it is not used. Use initials such as Mum.");
        if (p.cmedOff) notes.push(nm + ": medical bills you pay count only for a parent of 60 or more with no health insurance, so this page leaves them out.");
        if (!p.senior && (p.hi || p.med)) notes.push(nm + " is under 60: health insurance counts up to " + M(L.d80) + "; this page does not count medical bills under 60.");
      });
      hints.push("See the " + a("senior-75-no-return-check", "no-return check at 75") + " for the full test.");

      // What the child can claim: section 126(2)(b) and (d), one limit for "the parent or parents".
      var paid = 0, anySenior = false;
      ps.forEach(function (p) { if (p.chi || p.cmed) { paid += p.chi + p.cmed; if (p.senior) anySenior = true; } });
      var ccap = anySenior ? L.d80Senior : L.d80, cded = Math.min(ccap, paid);
      n.cded = cded; n.csave = 0;
      if (paid) {
        rows.push(["Health costs you pay for them that count", paid]);
        rows.push(["Your deduction for them (old regime, limit " + M(ccap) + ")", cded]);
        if (v.creg === "new") notes.push("You are in the new regime, which has no deduction for your parents’ health costs. In the old regime your claim would be " + M(cded) + ".");
        else if (v.cinc > 0) {
          var b0 = TB.tax.compute({ regime: "old", other: v.cinc }).total, b1 = TB.tax.compute({ regime: "old", other: v.cinc, dedOld: cded }).total;
          n.csave = b0 - b1;
          rows.push(["Tax it saves you on " + M(v.cinc), b0 - b1]);
          work.push(["Your claim", "Old-regime tax on " + M(v.cinc) + ": " + M(b0) + "; after the " + M(cded) + " deduction: " + M(b1), b0 - b1]);
        }
      }
      ps.slice().reverse().forEach(function (p) { rows.unshift([TB.esc(p.nm) + ": tax for 2026-27", p.pick.total]); });

      // Yearly checklist and calendar events.
      var ev = [], list = [], nmAll = ps.map(function (p) { return p.nm; }).join(" and ");
      calEvents().forEach(function (e) {
        var who = nmAll;
        if (e.id === "apr1-forms") { who = ps.filter(function (p) { return p.f121; }).map(function (p) { return p.nm; }).join(" and "); if (!who) return; }
        if (e.id === "mar31-80c" && !ps.some(function (p) { return p.pen || p.chi || p.hi; })) return;
        if (e.id === "itr12-ty2627") { who = ps.filter(function (p) { return !p.sp; }).map(function (p) { return p.nm; }).join(" and "); if (!who) return; }
        var what = e.what + ": " + who;
        list.push([day(e.iso) + (e.usual ? " (usual date)" : ""), TB.esc(what)]);
        ev.push({ iso: e.iso, slug: "parents-tax-concierge", name: what, line: e.title + "." });
      });

      var tot = ps.reduce(function (s, p) { return s + p.pick.total; }, 0);
      n.total = tot;
      return {
        verdict: tot ? "Their tax for 2026-27: <em>" + M(tot) + "</em> in all" : "Their tax for 2026-27: <em>₹0</em>",
        sub: ps.map(function (p) { return TB.esc(p.nm) + " " + (p.pick.total ? M(p.pick.total) : "nil") + " (" + p.best + " regime)"; }).join(" · "),
        rows: rows,
        table: { head: ["Parent", "New regime", "Old regime", "Cheaper", "Form 121", "No return at 75"], rows: tbl },
        hint: hints.join("<br>"),
        html: "<h3>Yearly checklist</h3><table class=\"tbl\"><tbody>" + list.map(function (r) { return "<tr><td>" + r[0] + "</td><td>" + r[1] + "</td></tr>"; }).join("") + "</tbody></table>"
          + "<p class=\"small\">Use “Download reminders (.ics)” under the form to add these dates to your calendar, with alerts a week and a day before.</p>",
        work: work,
        notes: notes.concat(["Each parent is taken as resident with no business income. Form 121 is a declaration that the tax for the whole year will be nil; give a fresh one to each bank each year. A false declaration is the declarant’s responsibility.",
          "The deductions here are old-regime ones: section 153 (interest, seniors), section 126 (health insurance; medical bills only for a senior with no insurance). The person who pays claims; premiums must not be paid in cash."]),
        n: n, ev: ev,
        share: "My parents’ tax for 2026-27: " + (tot ? M(tot) : "nil") + ".",
        csv: csv
      };
    }
  });
})();

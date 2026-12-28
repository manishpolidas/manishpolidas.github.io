/* Presumptive tax calculator: the profit section 58 of the Income-tax Act, 2025 takes (the old 44AD, 44ADA and 44AE),
   the tax on it in both regimes through TB.tax, a check against actual profit, and the advance tax to pay. */
(function () {
  var T = TB.T, B = TB.biz;
  var pct = function (x) { return T.pct(x, Math.abs(x * 100 - Math.round(x * 100)) < 0.005 ? 0 : 2); };

  // Goods vehicles: ₹1,000 a tonne of gross vehicle weight a month for a heavy one (over 12,000 kg), ₹7,500 a month
  // for any other; a part of a month counts as a month.
  function vehicles(v) {
    var out = [], bad = "";
    T.list(v, "veh").forEach(function (x, k) {
      var mo = +x.mo || 0, wt = +x.wt || 0, picked = x.vt === "heavy";
      if (!mo && !wt) return;
      if (mo <= 0) { bad = bad || "Enter the months you owned vehicle " + (k + 1) + " in 2026-27."; return; }
      if (picked && wt <= 0) { bad = bad || "Enter the gross vehicle weight of vehicle " + (k + 1) + " in tonnes."; return; }
      var m = Math.min(12, Math.ceil(mo)), heavy = picked && wt > 12;
      out.push({ n: k + 1, heavy: heavy, picked: picked, wt: wt, mo: m, cut: mo > 12, amt: Math.round(heavy ? 1000 * wt * m : 7500 * m) });
    });
    return { list: out, bad: bad };
  }

  TB.tool({
    render: function (r, v, ctx) { B.show(ctx.form, ["biz", "prof", "veh"].indexOf(v.kind) >= 0 ? v.kind : "biz"); },
    calc: function (v) {
      var K = ["biz", "prof", "veh"].indexOf(v.kind) >= 0 ? v.kind : "biz";
      var res = v.res !== "nr", age = +v.age || 0;
      var dig = Math.max(0, v.dig || 0), cash = Math.max(0, v.cash || 0), tot = dig + cash, share = tot ? cash / tot : 0;
      var hasAct = !!(v._given && v._given.actual), act = +v.actual || 0;
      var sal = Math.max(0, v.sal || 0), oth = Math.max(0, v.oth || 0), ded = Math.max(0, v.ded || 0), paid = Math.max(0, v.tds || 0);
      var deemed = 0, limit = 0, ok = true, why = "", work = [], hints = [], vl = null, table = null;

      if (K === "veh") {
        vl = vehicles(v);
        if (vl.bad) return { empty: true, emptySub: vl.bad };
        if (!vl.list.length) return { empty: true, emptySub: "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27." };
        vl.list.forEach(function (x) {
          deemed += x.amt;
          work.push(["Vehicle " + x.n + (x.heavy ? ", heavy, " + x.wt + " tonnes" : ", not heavy"),
            x.heavy ? "₹1,000 × " + x.wt + " tonnes × " + x.mo + (x.mo === 1 ? " month" : " months") : "₹7,500 × " + x.mo + (x.mo === 1 ? " month" : " months"), x.amt]);
        });
        work.push(["Presumptive profit", "No turnover limit for goods vehicles", deemed]);
        table = { head: ["Vehicle", "Weight", "Months", "Profit taken"], rows: vl.list.map(function (x) {
          return ["Vehicle " + x.n + (x.heavy ? ", heavy" : ""), x.heavy ? x.wt + " tonnes" : "Up to 12 tonnes", String(x.mo), x.amt];
        }), foot: ["Presumptive profit", "", "", deemed] };
        if (vl.list.length > 10) { ok = false; why = "veh"; }
        else if (vl.list.length > 5) hints.push("<b>Up to 10 vehicles at any time.</b> The scheme is only for those who own 10 or fewer at every point in the year. These " + vl.list.length + " vehicles are fine if you never had more than 10 together.");
        if (vl.list.some(function (x) { return x.picked && !x.heavy; })) hints.push("<b>Not a heavy vehicle.</b> A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.");
        if (vl.list.some(function (x) { return x.cut; })) hints.push("A year has 12 months, so months above 12 are left out.");
      } else {
        if (!tot) return { empty: true, emptySub: K === "biz" ? "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash." :
          "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash." };
        var low = share <= 0.05;
        limit = K === "biz" ? (low ? 3e7 : 2e7) : (low ? 75e5 : 50e5);
        if (!res) { ok = false; why = "nr"; }
        else if (tot > limit) { ok = false; why = "limit"; }
        deemed = K === "biz" ? Math.round(0.06 * dig + 0.08 * cash) : Math.round(0.5 * tot);
        work.push([K === "biz" ? "Turnover" : "Gross receipts", "Cash is " + pct(share) + " of it, " + (low ? "5% or less" : "more than 5%") +
          ", so the limit is " + T.lakh(limit), tot]);
        if (K === "biz") work.push(["6% of what came in by bank, UPI or card", "6% × " + T.money(dig), Math.round(0.06 * dig)],
          ["8% of what came in cash", "8% × " + T.money(cash), Math.round(0.08 * cash)]);
        work.push(["Presumptive profit", K === "biz" ? "The two added together" : "50% of " + T.money(tot), deemed]);
      }

      // Tax on a profit, in both regimes. A business loss can come off other income, but not salary.
      var taxOn = function (profit) {
        return TB.tax.both({ age: age, resident: res, salary: sal, other: Math.max(0, oth + profit), dedOld: ded, dedNew: 0 });
      };
      var name = function (rg) { return rg === "new" ? "new regime" : "old regime"; };
      var use = null, pres = null, books = null;
      if (ok) pres = taxOn(deemed);
      if (hasAct) books = taxOn(act);
      use = ok ? pres : books;

      var r = { work: work, table: table, notes: [], n: { deemed: deemed, limit: limit, eligible: ok ? 1 : 0 } };
      var label = { biz: "business", prof: "profession", veh: "goods vehicles" }[K];

      if (!ok) {
        r.verdict = "Presumptive tax isn’t open to you";
        r.sub = why === "veh" ? "You listed " + vl.list.length + " goods vehicles. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together." : why === "nr" ? "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books." :
          (K === "biz" ? "Your turnover of " + B.near(tot, limit) + " is over the " + T.lakh(limit) + " limit" : "Your receipts of " + B.near(tot, limit) + " are over the " + T.lakh(limit) + " limit") +
          (share > 0.05 && tot <= (K === "biz" ? 3e7 : 75e5) ? ", which applies because more than 5% came in cash." : ".");
        hints.push(K === "veh" ? "<b>Keep books instead.</b> Your profit is what your accounts show. Check with a CA whether you also need a tax audit." : K === "biz" ? "<b>Keep books instead.</b> Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker." :
          "<b>Keep books instead.</b> Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.");
        if (!hasAct) {
          r.hint = hints.join(" ");
          r.notes.push("Enter your actual profit to see the tax on it.");
          r.n.tax = 0;
          r.share = "Presumptive tax isn’t open to me for 2026-27.";
          return r;
        }
      }

      var best = use.best, b = use[best], o = use[best === "new" ? "old" : "new"];
      var profit = ok ? deemed : act;
      r.verdict = "Your tax: <em>" + T.money(b.total) + "</em>";
      r.sub = (ok ? "On a presumptive profit of " + T.money(deemed) : "On your actual profit of " + T.money(act)) +
        (use.diff ? ", in the " + name(best) + ", which costs " + T.money(use.diff) + " less than the " + name(best === "new" ? "old" : "new") + "." :
          b.total ? ", the same in both regimes." : ". No tax in either regime.");
      r.cmp = ["new", "old"].map(function (rg) {
        var x = use[rg];
        return { label: rg === "new" ? "New regime" : "Old regime", value: x.total, win: use.diff > 0 && best === rg,
          rows: [["Total income", x.ti], x.rebate ? ["Rebate", -x.rebate] : null, ["Tax with cess", x.total]].filter(Boolean) };
      });

      var due = b.total - paid, plan = B.advance(due, K !== "veh" && ok);
      r.rows = [
        ok ? ["Presumptive profit", deemed] : null,
        hasAct ? ["Your actual profit", act] : null,
        sal ? ["Salary", sal] : null,
        ["Tax, " + name(best), b.total],
        paid ? ["TDS and advance tax paid", -paid] : null,
        due > 0 ? [due >= 10000 ? "Advance tax still to pay" : "Tax still to pay, no advance tax needed", due] : due < 0 ? ["Refund due", -due] : null,
        // round-111 I36: the profit and the tax come first, then what they were worked out from and the limit
        K === "veh" ? ["Vehicles", String(vl.list.length)] : [K === "biz" ? "Turnover" : "Gross receipts", tot],
        K === "veh" || !/^(en|hi)/i.test(document.documentElement.lang || "en") ? null : ["Limit for presumptive tax", limit]   // no other language has this label yet; the steps below give the limit
      ].filter(Boolean);

      // Steps of the tax itself, from the engine.
      work.push(["Tax in the " + name(best), "Your " + label + " profit" + (sal ? ", salary" : "") + (oth ? ", other income" : "") +
        " at slab rates", ""]);
      b.lines.forEach(function (l) { work.push([l[0], "", l[1]]); });
      if (paid) work.push(["Less TDS and advance tax paid", "", -paid]);
      if (due > 0) work.push([due >= 10000 ? "Advance tax to pay" : "Left to pay with your return", due >= 10000 ? (K !== "veh" && ok ? (B.gone("2027-03-15") ? "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest" : "All by 15 March 2027 on presumptive tax") : "15%, 45%, 75% and 100% by 15 June, September, December and March") : "Under ₹10,000, so no advance tax", due]);
      else if (due < 0) work.push(["Refund due", "TDS is more than the tax", -due]);

      if (ok && hasAct && act < deemed) {
        var save = b.total - books[books.best].total, bti = books[books.best].ti, ex = B.basic(books.best, age, res);
        var audit = bti > ex;
        r.n.saving = save;
        r.n.audit = audit ? 1 : 0;
        hints.unshift("<b>Your books show less: " + T.money(act) + ".</b> Declaring that instead of " + T.money(deemed) + " would " +
          (save > 0 ? "cut your tax by " + T.money(save) : "not change your tax") + ", but " +
          (audit ? "you would have to keep books and get a tax audit, since your total income of " + T.money(bti) + " is above the " + T.money(ex) + " basic exemption (section 58(3))" :
            "you would have to keep books; no audit, since your total income stays within the " + T.money(ex) + " basic exemption") +
          (K === "biz" ? ". If you used the scheme in any of the last five years, you also couldn’t use it for the next five." : "."));
      } else if (ok && hasAct && act > deemed) {
        hints.unshift("<b>Your books show more: " + T.money(act) + ".</b> The scheme takes " + T.money(deemed) + " as your profit whatever you actually earn; you may declare more if you choose.");
      }
      if (best === "old") hints.push("<b>The old regime costs less.</b> With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.");
      r.hint = hints.join(" ");

      if (plan.length) {
        if (r.table) r.html = "<h3 class=\"biz-h\">Advance tax</h3><ul class=\"biz-adv\">" + plan.map(function (x) { return "<li>" + x[0] + ": " + x[1] + ", " + T.money(x[2]) + "</li>"; }).join("") + "</ul>";
        else r.table = { head: ["Advance tax", "Share", "Paid by then"], rows: plan, foot: null };
      }
      if (ok) r.notes.push((K === "veh" ? "No books or audit needed. " : "No books or audit needed, as long as you declare at least " + T.money(deemed) + ". ") +
        "File ITR-4 (Sugam) if your total income is up to ₹50 lakh and you have no short-term capital gains, no more than two house properties " +
        "and no farming income over ₹5,000 (the <a href=\"" + TB.base + "which-itr-form/\">ITR form finder</a> checks the other bars); otherwise ITR-3, " + B.fileBy(false) + ".");
      var gstChk = " with the <a href=\"" + TB.base + "gst-registration-checker/\">GST registration checker</a>.";
      if (K !== "veh" && tot > 2e6) r.notes.push("Turnover over ₹20 lakh: check whether you need GST registration" + gstChk);
      else if (K !== "veh" && tot > 1e6) r.notes.push("Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check" + gstChk);
      if (due > 0 && due >= 10000 && K !== "veh" && ok) r.notes.push("Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.");

      r.n.declared = profit;
      r.n.taxNew = use["new"].total;
      r.n.taxOld = use.old.total;
      r.n.tax = b.total;
      r.n.adv = due >= 10000 ? due : 0;
      r.n.due = Math.max(0, due);
      r.n.refund = Math.max(0, -due);
      r.n.vehicles = vl ? vl.list.length : 0;
      r.share = (ok ? "My presumptive profit for 2026-27 is " + T.money(deemed) + ". " : "") + "My income tax: " + T.money(b.total) + " in the " + name(best) + ".";
      r.csv = [["Step", "How", "Amount"]].concat(work.map(function (w) { return [T.strip(w[0]), T.strip(w[1]), w[2]]; }));
      return r;
    }
  });
})();

/* Wrong order or intimation: which remedy (tools/wrong_order.py). Income-tax Act, 2025: rectification, section 287
   (four years from the end of the financial year, 287(8), counted here from the date the order reached you); appeal
   to the Commissioner (Appeals), section 358 (thirty days from service, tax on the return paid first), or to the
   Appellate Tribunal, section 362 (two months from the end of the month); revision on application, section 378
   (one year, not while an appeal is open or filed); updated return, section 263(6) (forty-eight months from the end of
   the financial year after the tax year; only to pay more). Fee slabs come from the page data, as on the appeal
   deadline calculator. Days are counted from the day after the order reached you. No figure is typed here. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, SLUG = "wrong-order-remedy-chooser", DAY = 864e5;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function pd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t : null;
  }
  function words(t) { var d = new Date(t); return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); }
  function iso(t) { return new Date(t).toISOString().slice(0, 10); }
  function num(t) { return t ? +iso(t).replace(/-/g, "") : 0; }
  function days(n) { return n + (n === 1 ? " day" : " days"); }

  var OT = { "int": 1, asmt: 1, pen: 1, rect: 1, cita: 1 }, ET = { mistake: 1, dispute: 1, missed: 1, under: 1 };
  var NAME = { rect: "Rectification", appeal: "Appeal", rev: "Revision", upd: "Updated return" };

  function calc(v) {
    if (!v.sd) return { empty: true, emptySub: "Enter the date the order reached you, then pick the order and the problem." };
    var sd = pd(v.sd), now = pd(v._today || TB.todayIST());
    if (sd === null || now === null) return { empty: true, emptySub: "Check the date." };
    if (sd > now) return { verdict: "Check the date", sub: "The date the order reached you can’t be after today." };
    if (!OT[v.ot]) return { verdict: "Pick what you got", sub: "An intimation, an assessment, a penalty, a rectification order or an appeal order." };
    if (!ET[v.et]) return { verdict: "Pick what is wrong", sub: "A plain mistake, a point to argue, a claim you left out, or income you left out." };

    var D = (T.data() || {}), F = D.fees || {}, ot = v.ot, et = v.et, cita = ot === "cita", appealed = !!v.appealed;
    var s = new Date(sd), y = s.getUTCFullYear(), m = s.getUTCMonth(), dd = s.getUTCDate();
    var fyEnd = m >= 3 ? y + 1 : y;
    var L = {
      rect: Date.UTC(fyEnd + 4, 2, 31),
      appeal: cita ? Date.UTC(y, m + 3, 0) : sd + 30 * DAY,
      rev: Date.UTC(y + 1, m, dd)
    };
    var ty = /^(\d{4})/.exec(String(v.ty || "").trim()), tyY = ty ? +ty[1] : 0;
    if (tyY) L.upd = Date.UTC(tyY + 6, 2, 31);
    var appealOpen = now <= L.appeal;

    // Each route: st = open | late | closed | na | filed; why = one line.
    var R = {};
    function put(k, st, why, sec) { R[k] = { st: st, why: why, sec: sec, last: L[k] || 0 }; }
    function timed(k) { return now <= L[k] ? "open" : "late"; }

    // Rectification
    if (et === "under") put("rect", "na", "Not for this: there is no mistake in the order to correct.", "section 287 (old 154)");
    else if (et === "dispute") put("rect", "na", "Only for a mistake apparent from the record, not a point that needs arguing.", "section 287 (old 154)");
    else if (now > L.rect) put("rect", "closed", "The four years have passed (section 287(8)); there is no late filing.", "section 287 (old 154)");
    else put("rect", "open", et === "mistake" ? "Free and online: point out the mistake with the proof." :
      "Only if the claim is plain from your return and papers; a claim that needs proving goes by appeal or revision.", "section 287 (old 154)");
    if (appealed && R.rect.st === "open") R.rect.why += " A point decided in your appeal can’t be rectified (section 287(2)).";

    // Appeal
    var fsec = cita ? "section 362 (old 253), Appellate Tribunal" : "sections 357 and 358 (old 246A and 249), Commissioner (Appeals)";
    var fee = cita ? (F.itat ? M(F.itat.slabs[0][1]) + " to " + M(F.itat.cap) : "") : (F.cit ? M(F.cit.slabs[0][1]) + " to " + M(F.cit.top) : "");
    if (et === "under") put("appeal", "na", "Not for this: an appeal is to cut a demand, not to add income.", fsec);
    else if (appealed) put("appeal", "filed", "Already filed: follow it up and keep its acknowledgement.", fsec);
    else {
      var aw = (cita ? "Form 36 / 115 to the Appellate Tribunal" : "Form 35 / 99 on the e-filing portal") + (fee ? ", fee " + fee + " by total income" : "") + ".";
      if (ot === "rect") aw += " Only if the rectification order raised the tax or refused a claim.";
      if (!cita && v.paid === "none") aw += " Pay the tax on your own return first (section 358(6)).";
      put("appeal", timed("appeal"), (appealOpen ? "" : "Late: it can still be filed with a request to admit the delay for sufficient cause. ") + aw, fsec);
    }

    // Revision
    var rsec = "section 378 (old 264)", rfee = D.revFee ? " Fee " + M(D.revFee) + "." : "";
    if (cita) put("rev", "na", "Not for an order of the Commissioner (Appeals): revision is of an order of a lower authority.", rsec);
    else if (et === "under") put("rev", "na", "Not for this: revision can’t add to your tax.", rsec);
    else if (appealed) put("rev", "closed", "Closed once the order is in appeal (section 378(5)(c)).", rsec);
    else {
      var rw = (appealOpen ? "Only if you give up the appeal, or after the appeal time ends (section 378(5))." : "The appeal time is over, so revision is available.") + rfee +
        " The Commissioner can’t make it worse for you.";
      if (ot === "int") rw += " Whether an intimation can be revised is not settled: ask first.";
      put("rev", timed("rev"), (now > L.rev ? "Late: it can be admitted for sufficient cause (section 378(4)). " : "") + rw, rsec);
    }

    // Updated return (only where it bears on the problem)
    var usec = "section 263(6) (old 139(8A))";
    if (et === "missed") put("upd", "na", "Not for this: an updated return can’t cut your tax or raise a refund (section 263(6)(c)).", usec);
    else if (et === "under") {
      if (ot === "asmt" || cita) put("upd", "closed", "Closed: an assessment for that year is done or pending (section 263(6)(c)(v)).", usec);
      else if (!tyY) put("upd", "open", "Enter the tax year to see its last date. Extra tax is payable on top of the tax and interest.", usec);
      else if (now > L.upd) put("upd", "closed", "Closed: the forty-eight months after the year ended on " + words(L.upd) + ".", usec);
      else put("upd", "open", "Add the income and pay the tax, interest and extra tax. Check no assessment of that year is pending.", usec);
    }

    var order = { mistake: ["rect", "appeal", "rev"], dispute: ["appeal", "rev", "rect"], missed: ["appeal", "rev", "rect"], under: ["upd"] }[et];
    var best = "";
    if (appealed && et !== "under") best = (et === "mistake" && R.rect.st === "open") ? "rect" : "appeal";
    else {
      order.forEach(function (k) { if (!best && R[k] && R[k].st === "open") best = k; });
      if (!best) order.forEach(function (k) { if (!best && R[k] && R[k].st === "late") best = k; });
      if (!best && et === "missed" && R.rect.st === "open") best = "rect";
    }

    var o = { n: { rect: R.rect.st === "open" ? num(L.rect) : 0, appeal: R.appeal.st === "open" ? num(L.appeal) : 0,
      rev: R.rev.st === "open" ? num(L.rev) : 0, upd: R.upd && R.upd.st === "open" && tyY ? num(L.upd) : 0, best: best,
      open: Object.keys(R).filter(function (k) { return R[k].st === "open"; }).length } };
    if (best === "appeal" && appealed) { o.verdict = "Follow your appeal"; o.sub = "Revision is closed while it runs; a plain mistake can still be rectified."; }
    else if (best && R[best].st === "open") {
      var lb = best === "upd" && !tyY ? "" : " by <em>" + words(L[best]) + "</em>";
      o.verdict = "Start with: " + (best === "appeal" ? (cita ? "appeal to the Appellate Tribunal" : "appeal to the Commissioner (Appeals)") : NAME[best].toLowerCase()) + lb;
      o.sub = R[best].why;
    } else if (best) {
      o.verdict = "Every route is past its date: " + NAME[best].toLowerCase() + " can still be tried late";
      o.sub = "Explain the delay and its cause; admitting it is the authority’s choice.";
    } else {
      o.verdict = et === "under" ? "No route is open to add the income" : "No route is open";
      o.sub = et === "under" ? "Pay the demand as raised, and keep the order." : "Talk to a chartered accountant about what is left.";
    }

    var ST = { open: "Open until ", late: "Late since ", closed: "Closed", na: "Not for this", filed: "Filed" };
    o.rows = ["rect", "appeal", "rev", "upd"].filter(function (k) { return R[k]; }).map(function (k) {
      var r = R[k], st = ST[r.st];
      if ((r.st === "open" || r.st === "late") && r.last) st += words(r.last);
      else if (r.st === "open") st = "Open";
      return [NAME[k] + (k === best ? " (start here)" : ""), st];
    });

    var h = "<ul class=\"wo-l\">", ev = [];
    ["rect", "appeal", "rev", "upd"].forEach(function (k) {
      var r = R[k]; if (!r) return;
      var live = r.st === "open" && r.last, left = live ? Math.round((r.last - now) / DAY) : 0;
      h += "<li" + (r.st === "open" || r.st === "filed" ? "" : " class=\"wo-x\"") + "><b>" + esc(NAME[k]) + ": " + esc(r.sec) + "</b>" +
        (live ? "Last date " + esc(words(r.last)) + " (" + (left ? days(left) + " left" : "today") + "). " : "") + esc(r.why);
      if (live) {
        var e = { iso: iso(r.last), slug: SLUG, name: NAME[k] + " against the " + words(sd) + " order", line: NAME[k] + " under " + r.sec + ": the last date as worked out from the date the order reached you." };
        ev.push(e);
        h += " <button type=\"button\" class=\"btn ghost small\" data-ics-one=\"" + esc(JSON.stringify(e)) + "\" data-file=\"" + k + "-last-date.ics\">Add to calendar</button>";
      }
      h += "</li>";
    });
    h += "</ul>";
    if (v.paid === "all") h += "<p>You paid the demand: if the order is corrected, the excess is due back to you as a refund.</p>";
    else if (et !== "under") h += "<p>The disputed demand stays outstanding while you pursue a route: interest can run on it, and a refund due to you can be set off against it after an intimation.</p>";
    o.html = h;
    o.ics = ev;

    var nx = [];
    if (R.rect.st === "open") nx.push("Raise a rectification request on the e-filing portal; see the <a href=\"" + TB.base + "rectification-request/\">rectification guide</a>.");
    if (R.appeal.st === "open" || R.appeal.st === "late") nx.push("Work out the exact appeal fee and the tax to pay first on the <a href=\"" + TB.base + "appeal-deadline-and-fee-calculator/\">appeal deadline and fee calculator</a>.");
    if (ot === "asmt" || ot === "pen") nx.push("Check the order was made in time on the <a href=\"" + TB.base + "tax-time-limits-checker/\">time limits checker</a>.");
    if (v.paid !== "all" && et !== "under") nx.push("Refund cut against this demand? Use <a href=\"" + TB.base + "refund-adjusted-against-demand/\">refund adjusted against an old demand</a>.");
    if (R.upd && R.upd.st === "open") nx.push("Read the <a href=\"" + TB.base + "updated-return/\">updated return guide</a> before you file.");
    o.next = nx.length ? "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"wo-n\">" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>" : "";
    o.notes = ["Information, not advice. Sections 287, 357, 358, 362, 378 and 263(6) of the Income-tax Act, 2025.",
      "An order about 2025-26 or an earlier year stays with the 1961 Act’s procedure (section 536(2)(c)): quote the old section shown in brackets, and use Form 35 or 36, not 99 or 115. We understand the time limits and fees to be the same.",
      "Rectification’s four years run from the end of the financial year the order was passed; this page counts from the year it reached you.",
      "Days are counted from the day after the order reached you. If a last day is a Sunday or holiday, file before it."];
    o.share = "My tax order was wrong: I checked which routes are still open and their last dates.";
    o.csv = [["Route", "Status"]].concat(o.rows);
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

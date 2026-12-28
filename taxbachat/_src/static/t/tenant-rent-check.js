/* Rent a tenant reported against the landlord's own figures (tools/tenant_rent_check.py quotes the sources).
     mine = month x months x share;  gap = shown - mine
     a reason fits when share-or-whole x (rent + extras) is within K.close of the figure shown; fewest reasons win, two at most.
   No PAN, name or account number is asked for: the drafts leave [blanks]. */
(function () {
  var TB = window.TB, T = TB.T, M = T.money, K = T.data(), SLUG = "tenant-reported-rent-check";
  var link = function (s, w) { return '<a href="' + TB.base + s + '/">' + w + "</a>"; };

  function calc(v) {
    var n = { state: "", mine: 0, gap: 0, msg: "", fb: "", tds: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var has = function (k) { var e = document.getElementById(k); return !!(v._given || {})[k] && !(e && e.getAttribute("aria-invalid") === "true"); };   // a typed 0 counts; a blank or unreadable box does not
    var num = function (k) { var x = +v[k]; return isFinite(x) && x > 0 ? x : 0; };
    if (!has("tra")) return no("Enter the rent shown against you. Type 0 if no rent shows.");
    if (!num("trm")) return no("Enter the rent a month, for the whole home.");
    var mon = has("trn") ? +v.trn : 12, sh = has("trp") ? +v.trp : 100;
    if (!(mon > 0 && mon <= 12)) return no("Enter months between 1 and 12. A tax year is April to March.");
    if (!(sh > 0 && sh <= 100)) return no("Enter your share as a number from 1 to 100.");

    var amt = num("tra"), whole = num("trm") * mon, s = sh / 100, mine = Math.round(whole * s), tShow = num("trt"), tCut = num("trc");
    var dep = num("trd"), adv = num("trv"), old = num("tro"), due = num("tru"), bills = num("trb");
    if (due > whole + 0.5) return no("Check the unpaid rent. It is more than the rent for this year.");
    var gap = Math.round(amt - mine), told = v.trs === "told", in26 = v.trs === "26";
    n.mine = mine; n.gap = gap;

    // every reading with at most two reasons
    var ex = [["dep", dep], ["adv", adv], ["old", old], ["bills", bills], ["due", -due], ["net", -tCut]].filter(function (e) { return e[1]; });
    var sets = [[]];
    ex.forEach(function (e, i) { sets.push([e]); ex.slice(i + 1).forEach(function (f) { sets.push([e, f]); }); });
    var fits = [];
    if (amt) [[s, []]].concat(s < 1 ? [[1, ["whole"]]] : []).forEach(function (b) {
      [1, 2].forEach(function (x) {
        if (x === 2 && s === 0.5 && !b[1].length) return;   // twice a half share is the whole rent: read it as that
        sets.forEach(function (set) {
          var why = b[1].concat(x === 2 ? ["dup"] : [], set.map(function (e) { return e[0]; }));
          if (why.length > 2) return;
          var tot = x * b[0] * set.reduce(function (a, e) { return a + e[1]; }, whole), off = Math.abs(tot - amt);
          if (off <= K.close) fits.push({ why: why, off: off });
        });
      });
    });
    fits.sort(function (a, b) { return a.why.length - b.why.length || a.off - b.off; });
    var best = fits[0], why = best ? best.why : [], is = function (k) { return why.indexOf(k) >= 0; };
    var twin = best && why.length && fits[1] && fits[1].why.length === why.length;
    n.state = !amt ? "none" : best ? (why.length ? why.join("+") : "ok") : gap > 0 ? "high" : "low";

    var NAME = { whole: "the whole rent is on you, not just your share", dup: "the rent was counted twice", dep: "the deposit was counted as rent", adv: "next year’s rent, paid early, is in it", old: "old rent from an earlier year is in it",
      bills: "the bills were added to the rent", due: "the unpaid rent was left out", net: "the tenant showed the rent after TDS" };
    var SAY = { whole: "The full rent is reported against me. I own " + sh + "% of the home, so my share is " + M(mine) + ". Please report each owner’s share against that owner.",
      dup: "The rent seems to be reported twice. Please check, and remove the extra entry.",
      dep: "The figure seems to include my refundable deposit of " + M(dep) + ". I have to give it back, so please report the rent without it.",
      adv: "The figure seems to include " + M(adv) + " of rent for the next tax year, paid early. Please confirm this, and the months it is for.",
      old: "The figure seems to include " + M(old) + " of rent for an earlier year. Please confirm this, and the months it is for.",
      bills: "The figure seems to include " + M(bills) + " for electricity, water or society bills. Please tell me how much is rent and how much is bills.",
      due: "The figure leaves out rent of " + M(due) + " that is still due. Please tell me when you will pay it.",
      net: "The figure seems to be the rent after TDS of " + M(tCut) + ". Please report the full rent, before TDS." };
    var FB = { whole: "This is the rent for the whole home. I own " + sh + "%. The rest belongs to [co-owner].", dup: "The same rent is reported twice.", dep: "It includes a refundable deposit of " + M(dep) + ", which I must give back.",
      adv: "It includes " + M(adv) + " of advance rent for [months] of the next tax year.", old: "It includes " + M(old) + " of old rent for [months] of an earlier year.", bills: "It includes " + M(bills) + " for [electricity / water / society bills].",
      due: "It leaves out rent of " + M(due) + " which was not yet paid.", net: "It is the amount after TDS of " + M(tCut) + "." };

    var verdict, sub, steps = [], notes = [], hint = "", say = why.map(function (k) { return SAY[k]; });
    if (n.state === "ok") {
      verdict = "It <em>matches</em> your rent";
      sub = "The figure shown is " + (Math.abs(gap) < 1 ? "the same as" : "within " + M(K.close) + " of") + " your " + (s < 1 ? "share of the " : "") + "rent for the year.";
      steps.push("Nothing to correct. " + (told ? "Keep the rent agreement and bank statement." : "You can leave the entry as it is, or mark “Information is correct” in the AIS."), "Declare " + M(mine) + " as your rent, before deductions.");
    } else if (n.state === "none") {
      verdict = "<em>No rent</em> shows, but it is still your income";
      sub = "Your " + (s < 1 ? "share of the " : "") + "rent for the year is " + M(mine) + ". The AIS may not have everything.";
      steps.push("Declare your rent even though it does not show.", tCut ? "The tenant kept back TDS and it does not show? " + link("missing-tds-chaser", "Ask them for it") + "." : "Keep the agreement and bank statement in case you are asked.");
      if (tCut) say.push("You kept back TDS of " + M(tCut) + ", but I cannot see the rent or the TDS against me. Please check that you deposited and reported it.");
    } else if (best) {
      verdict = "The gap of <em>" + M(Math.abs(gap)) + "</em> has a likely reason";
      sub = why.map(function (k, i) { return i ? NAME[k] : NAME[k].charAt(0).toUpperCase() + NAME[k].slice(1); }).join(", and ") + ". " + (gap > 0 ? "The tenant shows more than your " : "The tenant shows less than your ") + (s < 1 ? "share" : "rent") + ".";
      if (Math.abs(gap) < 1) { verdict = "The totals match, but <em>two things may cancel out</em>"; }
    } else {
      verdict = "The tenant shows <em>" + M(Math.abs(gap)) + (gap > 0 ? " more" : " less") + "</em> than your " + (s < 1 ? "share" : "rent");
      sub = "None of the figures you gave explains it.";
      steps.push("Check the months, and any rent rise during the year.", "Ask the tenant how they got the figure. The message on this page does that.");
      if (!ex.length) hint = "Was there a deposit, advance or unpaid rent? Add it above and check again.";
      say.push("Please send me the months and amounts you added up, so we can find the difference.");
    }
    if (twin) notes.push("Another reason also fits these figures. Ask the tenant before you say which one it is.");

    var wrong = why.some(function (k) { return k !== "adv" && k !== "old" && k !== "due"; });
    if (best && why.length) {
      steps.push(wrong ? "Send the tenant the message on this page and ask for a correction." : "The tenant may be right. Confirm it with the message on this page.");
      if (is("whole")) steps.push("Declare only your share. The other owners declare theirs." + (tShow ? " To move their part of the TDS, see " + link("tds-credit-in-other-name-helper", "TDS in another name") + "." : ""));
      if (is("dep")) steps.push("Keep the agreement page that says the deposit will be returned.");
      if (is("adv")) steps.push("Ask a tax adviser which year to declare the advance in. The sections we read do not say it in clear words." + (tShow ? " The TDS on it may need " + link("tds-credit-year-mismatch-helper", "splitting between years") + "." : ""));
      if (is("old")) steps.push("Not declared that old rent before? It is taxed in the year you got it. See " + link("rent-arrears-calculator", "tax on rent arrears") + ".");
      if (is("due")) steps.push("Do not just drop the unpaid rent. It can still count. See " + link("vacancy-and-unpaid-rent-checker", "the unpaid rent checker") + ".");
      if (is("bills")) steps.push("Check the agreement: are the bills separate from the rent? If they are part of the rent, the tenant may be right.");
      if (is("net")) steps.push("Declare the full rent, and claim the TDS that shows in Form 26AS.");
    }
    if (!told && n.state !== "ok" && n.state !== "none") steps.push(in26 ? "Form 26AS has no feedback button. Find the same entry in your AIS and give feedback there." : "Give feedback on the entry in your AIS, and save the receipt.");
    if (told && n.state !== "ok") steps.push("Look in your AIS too. What the tenant told you may not be what was filed.");

    var rows = [["Rent shown against you", amt], [s < 1 ? "Your " + sh + "% share of the rent" : "Your rent for the year", mine], [gap < 0 ? "Shown too little" : "Shown too much", Math.abs(gap)]];
    if (!gap) rows[2] = ["Gap", "None"];
    if (s < 1) rows.splice(1, 0, ["Rent for the whole home", Math.round(whole)]);
    if (has("trt") || tCut) {
      rows.push(["TDS shown", tShow], [s < 1 ? "TDS the tenant kept back, whole home" : "TDS the tenant kept back", tCut]);
      if (n.state !== "none") {
        if (Math.abs(tShow - tCut) <= 1) n.tds = "same";
        else if (s < 1 && Math.abs(tShow - tCut * s) <= 1) n.tds = "share";
        else if (tShow < tCut) {
          n.tds = "short";
          if (s < 1) notes.push("The TDS shown is not the whole amount, and not your share of it. Part may be on another owner.");
          else { steps.push("TDS of " + M(tCut - tShow) + " is missing. See " + link("missing-tds-chaser", "how to chase it") + "."); say.push("You kept back TDS of " + M(tCut) + ", but only " + M(tShow) + " shows. Please check that the rest was deposited and reported."); }
        } else { n.tds = "more"; notes.push("More TDS shows than you say the tenant kept back. Check your bank statement: did they pay you less rent than agreed?"); }
      }
    }
    if (bills && !is("bills")) notes.push("The bills are not counted as rent here. If your agreement makes them part of the rent, add them to the monthly rent.");
    if (n.state === "ok" && old) notes.push("The old rent of " + M(old) + " is not in the figure shown. If you never declared it, it is taxed in the year you got it.");
    notes.push("“Rent for the year” here is monthly rent times months. Your taxable figure can be different if the home could fetch more, or if some rent can never be recovered.");

    if (say.length) n.msg = ["Hello [tenant’s name],", "", "I am checking the rent reported against me for tax year [year].", "Shown: " + M(amt) + ". " + (s < 1 ? "My share of the rent" : "Rent as per our agreement") + ": " + M(mine) + ".", ""]
      .concat(say, "", (wrong || n.tds === "short" ? "If you filed a TDS statement or gave this figure to your office, please correct it and tell me when it is done." : "Please reply in writing, so that we both have it."), "", "Thank you,", "[Your name]").join("\n");
    if (!told && n.state !== "ok" && n.state !== "none")
      n.fb = ["The rent shown is " + M(amt) + ". My " + (s < 1 ? "share of the " : "") + "rent for the year is " + M(mine) + "."].concat(why.map(function (k) { return FB[k]; }), best ? [] : ["The difference is because [reason]."], "I have [rent agreement / bank statement] to show this.").join(" ");
    var box = function (id, h, p, s2) {
      return "<h3>" + h + "</h3><p>" + p + '</p><div class="tr-s" id="' + id + '">' + TB.esc(s2) + '</div><p><button type="button" class="btn ghost small" data-copy-from="' + id + '">Copy</button></p>';
    };
    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: (n.msg ? box("tr-msg", "A message to the tenant", "Your own words. Fill the blanks, and keep only what is true.", n.msg) : "") + (n.fb ? box("tr-fb", "Words for the AIS feedback", "Use these if the screen gives you room to write. Change anything that is not right.", n.fb) : ""),
      next: '<p><b>What to do</b></p><ul class="tr-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();

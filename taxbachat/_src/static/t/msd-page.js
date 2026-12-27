/* My saved data. Lists every localStorage key TaxBachat uses (names starting "tb-", TB.my.isOurs), its size and what
   it is; exports them all to a JSON file (TB.my.backup, the My TaxBachat backup format), imports one (TB.my.readBackup)
   and erases one or all after confirm(). Nothing is sent anywhere. calc() is pure: it reads the hidden "snap" field
   ([[key, characters], ...], filled by setup()) so tests/my_saved_data.json can check it. */
(function () {
  var T = TB.T, D = (T.data && T.data()) || {}, TOOLS = D.tools || {};
  var KNOWN = {
    "tb-profile": ["Profile", "Salary, rent, home loan and the other figures calculators fill in from"],
    "tb-profiles": ["Profiles", "Each profile you keep (for example you, a spouse, a parent) and its figures"],
    "tb-profile-active": ["Profile in use", "Which profile the calculators fill in from"],
    "tb-scenarios": ["Saved scenarios", "What-if versions of your figures saved on My TaxBachat"],
    "tb-audit": ["Tax-break audit marks", "Breaks you marked Applied, Interested or Not applicable"],
    "tb-list": ["My list", "Tax breaks you saved to your list"],
    "tb-fav": ["Favourite calculators", "Calculators you starred"],
    "tb-tracker": ["Savings tracker", "What you have put into each break, by tax year"],
    "tb-t-index": ["Recent calculators", "The order of the calculators you used last"],
    "tb-calc": ["Old vs new regime calculator", "Your figures on that calculator"],
    "tb-sim": ["Salary tax-saving simulator", "Your figures on that simulator"],
    "tb-f": ["Home page choices", "State, who you are and regime picked on the home page"],
    "tb-year": ["Tax year", "The tax year you picked"],
    "tb-skin": ["Look of the site", "The colours you picked"],
    "tb-theme": ["Light or dark", "The light or dark setting you picked"],
    "tb-lang": ["Language", "The language you picked"],
    "tb-lang-off": ["Language offer", "That you turned off the offer to switch language"],
    "tb-lang-offer": ["Language offer", "Whether the offer to switch language was shown"],
    "tb-langs": ["Languages", "Languages offered to you"],
    "tb-quiz-v1": ["Quiz progress", "Your answers on the tax quiz"],
    "tb-ask-chat": ["Ask: your chat", "Questions you asked on Ask and the answers shown"],
    "tb-ask-voice-ok": ["Ask: voice", "That you allowed voice input on Ask"],
    "tb-doc-ticks": ["Documents checklist", "Documents you ticked as ready"],
    "tb-fguide-ticks": ["Filing guide", "Steps you ticked on the filing guide"],
    "tb-itrg-ticks": ["Which ITR: ticks", "Steps you ticked on the ITR guide"],
    "tb-itrg-pre": ["Which ITR: answers", "Answers carried in from other calculators"],
    "tb-doc-f16": ["Form 16 reader", "The Form 16 result you chose to keep"],
    "tb-ais-keep": ["AIS check", "The AIS result you chose to keep"],
    "tb-pd-proofs": ["Proof declaration", "Proofs you ticked as ready"],
    "tb-fef": ["Family emergency tax file", "Names, banks and where papers are kept, as you typed them"],
    "tb-chit-safety": ["Chit fund check", "Your ticks on the chit fund safety check"],
    "tb-cgi-maps": ["Capital gains import", "Column mappings for broker files you imported"],
    "tb-pro": ["Pro planner", "Your figures on the Pro planning pages"]
  };

  // What a key is: [label, what it holds]. Pure, for tests.
  function about(k) {
    k = String(k);
    if (KNOWN[k]) return KNOWN[k];
    if (k.indexOf("tb-t-") === 0) { var s = k.slice(5); return ["Saved figures: " + (TOOLS[s] || s), "What you typed into that calculator, with the date"]; }
    if (k.indexOf("tb-pro-") === 0) return ["Pro planner: " + k.slice(7).replace(/-/g, " "), "Figures from that Pro planning page"];
    return ["Other TaxBachat item", "Saved by a TaxBachat page"];
  }
  function size(chars) { var b = (Math.max(0, +chars || 0)) * 2; return b < 1024 ? b + " bytes" : (b / 1024).toFixed(1) + " KB"; }
  function parse(s) {
    var a; try { a = JSON.parse(String(s || "") || "[]"); } catch (e) { a = []; }
    return (Array.isArray(a) ? a : []).filter(function (x) { return Array.isArray(x) && TB.my.isOurs(x[0]); });
  }

  function calc(v) {
    var list = parse(v.snap), tot = 0;
    if (!list.length) return { empty: true, emptySub: "Start by using any calculator: nothing is saved in this browser yet." };
    list.sort(function (a, b) { return (+b[1] || 0) - (+a[1] || 0) || (a[0] < b[0] ? -1 : 1); });
    var rows = list.map(function (x) {
      var a = about(x[0]); tot += (+x[1] || 0);
      return "<tr><td><b>" + TB.esc(a[0]) + "</b><br><span class=\"small\">" + TB.esc(a[1]) + "</span><br><span class=\"msd-k\">" +
        TB.esc(x[0]) + "</span></td><td class=\"msd-n\">" + size(x[1]) + "</td><td><button type=\"button\" class=\"btn ghost small msd-del\" data-k=\"" +
        TB.esc(x[0]) + "\" aria-label=\"Erase " + TB.esc(a[0]) + "\">Erase</button></td></tr>";
    });
    var calcs = list.filter(function (x) { return x[0].indexOf("tb-t-") === 0 && x[0] !== "tb-t-index"; }).length;
    return {
      n: { items: list.length, chars: tot, calcs: calcs },
      verdict: "<em>" + list.length + " item" + (list.length === 1 ? "" : "s") + "</em> saved, about " + size(tot),
      sub: "All of it is in this browser only. Export it before you erase anything you may want back.",
      rows: [["Items", String(list.length)], ["Calculators with saved figures", String(calcs)], ["Total size", size(tot)]],
      html: "<table class=\"msd-t\"><thead><tr><th>What it is</th><th>Size</th><th><span class=\"vh\">Erase</span></th></tr></thead><tbody>" +
        rows.join("") + "</tbody></table>",
      notes: ["Nothing here is sent anywhere. Other websites’ data is not shown and not touched."]
    };
  }

  function setup(ctx) {
    var f = document.getElementById("tf"), q = function (c) { return f.querySelector(c); };
    var snap = document.getElementById("snap"), st = q(".msd-st"), inp = q(".msd-in");
    function store() {
      var o = {};
      try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (TB.my.isOurs(k)) o[k] = localStorage.getItem(k); } } catch (e) {}
      return o;
    }
    function read() {
      var s = store();
      snap.value = JSON.stringify(Object.keys(s).map(function (k) { return [k, k.length + String(s[k]).length]; }));
      ctx.update();
    }
    function say(t) { st.textContent = t; }
    q(".msd-re").addEventListener("click", function () { read(); say("Read again."); });
    q(".msd-exp").addEventListener("click", function () {
      var s = store(), n = Object.keys(s).length;
      if (!n) { say("Nothing to export: this browser holds no TaxBachat data."); return; }
      var b = new Blob([JSON.stringify(TB.my.backup(s), null, 1)], { type: "application/json" });
      var a = document.createElement("a"), d = new Date().toISOString().slice(0, 10);
      a.href = URL.createObjectURL(b); a.download = "taxbachat-data-" + d + ".json";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
      say("Exported " + n + " item" + (n === 1 ? "" : "s") + " to " + a.download + ". It was made on this device; nothing was sent.");
    });
    inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; inp.value = "";
      if (!file) return;
      if (file.size > 5e6) { say("That file is too big to be a TaxBachat export."); return; }
      var r = new FileReader();
      r.onload = function () {
        var b = TB.my.readBackup(r.result);
        if (b.error) { say(b.error); return; }
        var cur = store(), clash = Object.keys(b.keys).filter(function (k) { return cur[k] != null && cur[k] !== b.keys[k]; }).length;
        if (!window.confirm("Import " + b.n + " item" + (b.n === 1 ? "" : "s") + " from " + file.name + "?" +
          (clash ? " " + clash + " item" + (clash === 1 ? "" : "s") + " here will be replaced by the file’s copy." : ""))) { say("Import cancelled. Nothing changed."); return; }
        var done = 0;
        try { Object.keys(b.keys).forEach(function (k) { localStorage.setItem(k, b.keys[k]); done++; }); }
        catch (e) { say("This browser ran out of room after " + done + " items."); read(); return; }
        say("Imported " + done + " item" + (done === 1 ? "" : "s") + (b.skipped ? "; skipped " + b.skipped + " that were not TaxBachat data." : "."));
        read();
      };
      r.onerror = function () { say("This browser couldn’t read that file."); };
      r.readAsText(file);
    });
    q(".msd-all").addEventListener("click", function () {
      var ks = Object.keys(store());
      if (!ks.length) { say("There is nothing to erase."); return; }
      if (!window.confirm("Erase all " + ks.length + " TaxBachat items in this browser? This cannot be undone unless you exported a file.")) return;
      ks.forEach(function (k) { try { localStorage.removeItem(k); } catch (e) {} });
      say("Erased " + ks.length + " item" + (ks.length === 1 ? "" : "s") + ". This browser now holds no TaxBachat data.");
      read();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".msd-del") : null;
      if (!b) return;
      var k = b.getAttribute("data-k");
      if (!TB.my.isOurs(k) || !window.confirm("Erase “" + about(k)[0] + "”? This cannot be undone unless you exported a file.")) return;
      try { localStorage.removeItem(k); } catch (x) {}
      say("Erased " + about(k)[0] + ".");
      read();
    });
    window.addEventListener("storage", read);
    read();
  }

  TB.calc["my-saved-data"] = calc;
  TB.msd = { about: about, size: size };
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "my-saved-data") {
    var bound = false;
    TB.tool({ calc: calc, render: function (r, v, ctx) { if (!bound) { bound = true; setup(ctx); } } });
  }
})();

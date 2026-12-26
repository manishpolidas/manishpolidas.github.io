/* After-filing second look: compares what a filed return shows with what is true for the person, and lists red flags,
   things to ask, the fix and a message to the filer. Labels come from tools/after_filing.py through TB.T.data(). No
   figures of the law; nothing is saved (data-nosave) and typed names are escaped. */
(function () {
  var T = TB.T, D = T.data(), esc = TB.esc;
  var R = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };

  var cfg = {
    calc: function (v) {
      var red = [], amb = [], ask = [], n = { red: 0, amber: 0 }, any = false;
      var num = function (k) { var x = +v[k]; return isFinite(x) && x > 0 ? x : 0; };
      var claimedOld = 0;
      D.ded.forEach(function (d) {
        var c = num(d[0] + "_c"), p = num(d[0] + "_p");
        if (c || p) any = true;
        if (c && d[0] !== "d_hl") claimedOld += c;
        if (c && !p) {
          red.push(d[1] + ": the return claims " + R(c) + " but you paid nothing for it.");
          ask.push(d[1] + ": " + R(c) + " claimed, which I did not pay");
          n[d[0]] = "none";
        } else if (c > p) {
          red.push(d[1] + ": the return claims " + R(c) + ", " + R(c - p) + " more than the " + R(p) + " you paid.");
          ask.push(d[1] + ": " + R(c) + " claimed, when I paid " + R(p));
          n[d[0]] = "more";
        } else if (p > c && v.regime !== "new") {
          amb.push(d[1] + ": you paid " + R(p) + " but the return claims " + R(c) + ". You may have missed it, or the limit may cap it.");
          n[d[0]] = "less";
        }
      });
      if (v.regime === "new" && claimedOld) {
        amb.push("The return uses the new regime but claims deductions most of which the new regime does not allow. Ask the filer which regime was really used.");
        n.regimeMix = 1;
      }
      var refund = num("refund"), paid = num("paid");
      if (refund || paid) any = true;
      if (refund && refund > paid) {
        red.push("The refund claimed (" + R(refund) + ") is more than all the tax you paid (" + R(paid) + "). A refund can only give back tax that was paid.");
        ask.push("a refund of " + R(refund) + " when my taxes paid were " + R(paid));
        n.refundHigh = 1;
      }
      var a1 = String(v.acc_ret || "").replace(/\D/g, ""), a2 = String(v.acc_mine || "").replace(/\D/g, "");
      if (a1 || a2) any = true;
      if (a1 && a2 && a1.slice(-4) !== a2.slice(-4)) {
        red.push("The refund bank account in the return (ending " + esc(a1.slice(-4)) + ") is not your account (ending " + esc(a2.slice(-4)) + ").");
        ask.push("the refund bank account ending " + esc(a1.slice(-4)) + ", which is not mine");
        n.account = 1;
      } else if (a1 && !a2) amb.push("Check that the refund account ending " + esc(a1.slice(-4)) + " is yours and pre-validated in My Profile on the portal.");
      [["mob", "mobile number"], ["mail", "email address"]].forEach(function (c) {
        if (v[c[0]] === "filer") {
          red.push("The " + c[1] + " in the return is not yours, so the department’s messages and OTPs go to someone else.");
          ask.push("the " + c[1] + ", which is not mine");
          n[c[0]] = 1;
        } else if (v[c[0]] === "ns") amb.push("Check the " + c[1] + " on your portal profile and in the return.");
      });
      if (v.ver === "no") { red.push("The return is not e-verified. Until it is verified it is not complete; e-verify it on the portal (e-Verify return) or ask the filer why not."); n.unverified = 1; }
      else if (v.ver === "ns") amb.push("Check on the portal that the return is verified (filed returns show the status).");
      D.inc.forEach(function (i) {
        var s = v[i[0]];
        if (s && s !== "none") any = true;
        if (s === "missing") { red.push(i[1] + ": you had this income but the return leaves it out."); ask.push(i[1] + ": I had this income but the return leaves it out"); n[i[0]] = "missing"; }
        else if (s === "extra") { amb.push(i[1] + ": the return shows income you say you did not have. Ask where the figure came from (it may come from the AIS)."); n[i[0]] = "extra"; }
        else if (s === "ns") amb.push(i[1] + ": check the AIS on the portal to see what was reported under your PAN.");
      });
      if (!any && v.ver !== "no") return { empty: true, emptySub: "Enter what the filed return shows." };
      n.red = red.length; n.amber = amb.length;
      var o = { n: n };
      o.rows = [["Red flags", String(red.length)], ["Things to check", String(amb.length)]];
      if (red.length) {
        o.verdict = "<em>" + red.length + " red flag" + (red.length > 1 ? "s" : "") + "</em> in the filed return";
        o.sub = "Fix them through a revised return while you can, before a notice does. Send the filer the message below.";
      } else if (amb.length) {
        o.verdict = "No red flags, but <em>" + amb.length + " thing" + (amb.length > 1 ? "s" : "") + " to check</em>";
        o.sub = "Nothing you typed is clearly wrong; check the points below.";
      } else {
        o.verdict = "No red flags in what you typed";
        o.sub = "That covers only what you entered. Keep the return copy and your proofs.";
      }
      var li = function (a, c) { return '<ul class="af-l">' + a.map(function (x) { return '<li class="' + c + '">' + x + "</li>"; }).join("") + "</ul>"; };
      var h = "";
      if (red.length) h += "<p><b>Red flags</b></p>" + li(red, "af-r");
      if (amb.length) h += "<p><b>Check these</b></p>" + li(amb, "af-a");
      if (red.length) {
        h += '<p><b>How to fix it</b></p><ul class="af-l">' +
          (n.account || n.mob || n.mail ? "<li>Log in to the portal yourself, change your password, add and pre-validate your own bank account and correct your mobile and email in My Profile.</li>" : "") +
          (ask.length ? '<li>Wrong deductions or a wrong refund: file a revised return with the correct figures. See the <a href="' + TB.base + 'revised-return-checker/">revised return checker</a> for your route and the <a href="' + TB.base + 'return-routes-2026-27/">2026-27</a> or <a href="' + TB.base + 'return-routes-2025-26/">2025-26</a> dates.</li>' : "") +
          (D.inc.some(function (i) { return n[i[0]] === "missing"; }) ? '<li>Income left out: a revised return while the year is open, or an <a href="' + TB.base + 'updated-return-calculator/">updated return</a> later (with extra tax).</li>' : "") +
          "<li>Keep proof of every deduction you keep in the return.</li></ul>";
      }
      if (ask.length) {
        var who = String(v.filer || "").trim() || "there";
        var msg = "Hello " + who + ",\n\nThank you for filing my income tax return. I have looked at the filed return and found some things that do not match my records:\n\n" +
          ask.map(function (x) { return "- " + x; }).join("\n") +
          "\n\nPlease send me the computation and the proofs used for these, or file a revised return with the correct figures. I would like the refund, if any, paid only to my own bank account and my own mobile number and email on the return.\n\nThank you.";
        h += '<p><b>Message to the filer</b> (edit before you send)</p><textarea id="af-msg" class="af-m" readonly>' + esc(msg) + "</textarea>" +
          '<p><button type="button" class="btn ghost small" data-copy-from="af-msg">Copy the message</button></p>';
        o.share = "My filed return had " + red.length + " red flags";
      }
      o.html = h;
      o.notes = ["A flag is a question to ask, not proof of a mistake: a deduction can be right if it was paid another way, and limits are not applied here."];
      return o;
    }
  };
  TB.calc["after-filing-second-look"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "after-filing-second-look") TB.tool(cfg);
})();

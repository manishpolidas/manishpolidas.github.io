// Family emergency tax file (tools/family_emergency_file.py). Fields are data-nosave: the framework never stores them.
// A copy is kept in localStorage "tb-fef" only while "Keep in this browser" is ticked; Clear removes it.
(function () {
  var T = TB.T, D = document, KEY = "tb-fef";
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var SECRET = /\b(password|passwd|pwd|m?pin|cvv|otp)\s*(is|:|=|-)\s*\S/i, PAN = /\b[A-Z]{5}[0-9]{4}[A-Z]\b/i;
  var LONGNUM = /\d{9,}/;   // a full bank, card, policy, PF or Aadhaar number (spaces and hyphens taken out first)

  function ids(form) { return Array.prototype.map.call(form.querySelectorAll("input[id],textarea[id]"), function (e) { return e.id; }); }
  function save(form) {
    var o = {};
    ids(form).forEach(function (id) { var e = D.getElementById(id); if (id !== "fe_keep" && e.value) o[id] = e.value; });
    try { localStorage.setItem(KEY, JSON.stringify({ v: 1, f: o })); } catch (e) { if (TB.fullNotice) TB.fullNotice(e); }
  }
  function drop() { try { localStorage.removeItem(KEY); } catch (e) {} }

  TB.tool({
    calc: function (v) {
      var dat = T.data(), n = dat.n, L = dat.labels, keys = Object.keys(L), warn = [], people = [], filled = 0;
      for (var i = 1; i <= n; i++) {
        var nm = String(v["m" + i + "_name"] || "").trim(), rows = [];
        keys.forEach(function (k) {
          var x = String(v["m" + i + "_" + k] || "").trim();
          if (!x) return;
          rows.push([L[k], x]); filled++;
          var flat = x.replace(/[\s-]/g, "");
          if (SECRET.test(x)) warn.push(L[k] + (nm ? " (" + nm + ")" : "") + ": this looks like a password, PIN or OTP. Delete it.");
          else if (PAN.test(x)) warn.push(L[k] + (nm ? " (" + nm + ")" : "") + ": this looks like a PAN. Write where the card is, not the number.");
          else if (k !== "ca" && LONGNUM.test(flat)) warn.push(L[k] + (nm ? " (" + nm + ")" : "") + ": this has a long number. Keep only the last 4 digits.");
        });
        if (nm || rows.length) people.push({ name: nm || "Family member " + i, rows: rows });
      }
      ["h_will", "h_who"].forEach(function (k) { if (SECRET.test(String(v[k] || ""))) warn.push("This looks like a password, PIN or OTP. Delete it."); });
      if (!people.length || !String(v.m1_name || "").trim()) return { empty: true, emptySub: "Enter at least the first family member’s name." };

      var h = '<div class="fe-doc">';
      var will = String(v.h_will || "").trim(), who = String(v.h_who || "").trim();
      if (will || who) {
        h += "<h3>For the whole family</h3><table><tbody>";
        if (will) h += "<tr><th scope=\"row\">Will and property papers</th><td>" + TB.esc(will) + "</td></tr>";
        if (who) h += "<tr><th scope=\"row\">Call first</th><td>" + TB.esc(who) + "</td></tr>";
        h += "</tbody></table>";
      }
      people.forEach(function (p) {
        h += "<h3>" + TB.esc(p.name) + "</h3>";
        h += p.rows.length ? "<table><tbody>" + p.rows.map(function (r) {
          return '<tr><th scope="row">' + TB.esc(r[0]) + "</th><td>" + TB.esc(r[1]) + "</td></tr>";
        }).join("") + "</tbody></table>" : "<p>Nothing written yet.</p>";
      });
      h += "<h3>If one of us dies: the tax steps</h3><ol>"
        + "<li>Collect the PAN card, the death certificate and the latest bank and investment statements, using the list above.</li>"
        + "<li>The legal heir registers on the e-filing portal from their own account: Authorised Partners, then Register as representative assessee.</li>"
        + "<li>The legal heir files the final return for income up to the date of death, and claims any refund.</li>"
        + "<li>Tell each bank, insurer, PF and NPS office, with the nominee’s papers.</li></ol>"
        + "<p>Full steps and documents: " + link("tax-after-a-death", "tax after a death") + ".</p></div>";

      return {
        verdict: "Your file covers <em>" + people.length + "</em> " + (people.length === 1 ? "person" : "people") + ", " + filled + " entries",
        sub: "Print it or save it as PDF and keep it with your important papers.",
        hint: warn.length ? "<strong>Check before you print:</strong><br>" + warn.map(TB.esc).join("<br>") : "",
        html: h,
        notes: ["Nothing here leaves this browser. It is saved only if you tick Keep in this browser, until you press Clear."],
        share: "I made a family where-everything-is file on TaxBachat. Nothing leaves the browser.",
        n: { people: people.length, entries: filled, warnings: warn.length }
      };
    },
    init: function (ctx) {
      var form = ctx.form, keep = D.getElementById("fe_keep"), rec = null;
      try { rec = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {}
      if (rec && rec.f && typeof rec.f === "object") {
        Object.keys(rec.f).forEach(function (id) {
          var e = D.getElementById(id);
          if (e && form.contains(e) && typeof rec.f[id] === "string") e.value = rec.f[id];
        });
        keep.checked = true;
        Array.prototype.forEach.call(form.querySelectorAll("details"), function (d) {
          if (d.querySelector("input,textarea") && Array.prototype.some.call(d.querySelectorAll("input,textarea"), function (x) { return x.value; })) d.open = true;
        });
      }
      keep.addEventListener("change", function () { if (keep.checked) save(form); else drop(); });
      D.getElementById("fe_clear").addEventListener("click", function () {
        drop();
        ids(form).forEach(function (id) { var e = D.getElementById(id); if (e.type === "checkbox") e.checked = false; else e.value = ""; });
        ctx.update();
      });
    },
    render: function (r, v, ctx) { if (D.getElementById("fe_keep").checked) save(ctx.form); },
    reset: function () { drop(); }
  });
})();

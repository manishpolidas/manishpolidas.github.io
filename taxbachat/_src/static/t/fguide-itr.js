/* Which ITR form: the questionnaire's logic is TB.fguide.itr in fguide-lib.js.
   Quick-start presets fill the form for a common case; any manual change clears the pressed preset. */
(function () {
  var BASE = "/taxbachat/";
  var link = function (slug, text) { return '<a href="' + BASE + slug + '/">' + text + "</a>"; };
  var PRESETS = {
    sal: { sal: true },
    shares: { sal: true, st: true, lt: "s" },
    free: { biz: "pres" },
    shop: { biz: "pres" }
  };
  TB.tool({
    calc: function (v) {
      var r = TB.fguide.itr(v);
      if (r && !r.empty) {
        r.next = '<p class="nx fguide-next"><b>Next:</b> ' + link("itr-filing-guide", "how to file it, step by step") +
          (v.biz === "pres" ? " · " + link("presumptive-tax-calculator", "work out your presumptive income") : "") + "</p>";
      }
      return r;
    }
  });
  var form = document.getElementById("tf") || document.querySelector("form"), row = document.getElementById("fgq");
  if (!row || !form) return;
  var applying = false;
  var press = function (k) { row.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-preset") === k)); }); };
  var setSeg = function (name, val) {
    var g = form.querySelector('.seg[data-seg="' + name + '"]'); if (!g) return;
    g.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-v") === val)); });
  };
  row.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-preset]"); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    var p = PRESETS[b.getAttribute("data-preset")] || {};
    applying = true;
    form.querySelectorAll("input[type=checkbox]").forEach(function (c) { c.checked = !!p[c.id]; });
    form.querySelectorAll("select").forEach(function (s) {
      var d = s.querySelector("option[selected]") || s.options[0];
      s.value = p[s.id] != null ? p[s.id] : d ? d.value : "";
    });
    form.querySelectorAll(".seg[data-seg]").forEach(function (g) {
      var d = g.querySelector("button[data-default]") || g.querySelector("button");
      if (d) setSeg(g.getAttribute("data-seg"), d.getAttribute("data-v"));
    });
    document.getElementById("rs").value = "res";
    setSeg("who", "ind");
    setSeg("hp", "0");
    form.dispatchEvent(new Event("change", { bubbles: true }));
    applying = false;
    press(b.getAttribute("data-preset"));
  });
  var clear = function (e) { if (!applying && !row.contains(e.target)) press(""); };
  form.addEventListener("change", clear);
  form.addEventListener("input", clear);
  form.addEventListener("click", function (e) { if (!applying && e.target.closest(".seg[data-seg] button")) press(""); });
})();

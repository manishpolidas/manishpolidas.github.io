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
  // ---- BEGIN round-103 G12: English pages open on the quick start alone. The rest shows once one is picked, "None of these" is
  // pressed, or a box already holds something (a link, a saved visit). The answer is repeated right under the quick start.
  // No rule here: the form, the date and the words on the forms not being out all come from F.itr's own result.
  var EN = !TB.lang || TB.lang === "en", opened = false, last = null, $ = function (id) { return document.getElementById(id); };
  var IF = ["You are resident in India in the usual way (not an NRI or RNOR).", "Your total income is ₹50 lakh or less, and you own two houses or fewer.",
    "You did not sell shares, funds, property, gold or crypto in the year.", "You have no business or freelance income, lottery or game prize, or farming income above ₹5,000.",
    "You have no money, shares or property abroad.", "You are not a company director and hold no unlisted shares.",
    "You have no loss to carry forward, no delayed tax on startup shares, and no TDS on cash you took out."];
  function typed(el) {
    if (el.type === "checkbox") return el.checked !== el.defaultChecked;
    if (el.tagName === "SELECT") { var o = el.querySelector("option[selected]") || el.options[0]; return !!o && el.value !== o.value; }
    if (el.classList.contains("seg")) { var d = el.querySelector("[data-default]") || el.querySelector("button"); return !!d && d.getAttribute("aria-pressed") !== "true"; }
    return el.value !== el.defaultValue;
  }
  function add(box, tag, text) { var e = document.createElement(tag); e.textContent = text; box.appendChild(e); return e; }
  function quick(r) {
    if (r) last = r; else r = last;
    var rest = document.querySelector(".fgq-rest"), box = $("fgq-a");
    if (!EN || !rest || !box || !r) return;
    var show = opened || [].some.call(rest.querySelectorAll("input,select,.seg[data-seg]"), typed);
    if (show) opened = true;   // once open it stays open, so unticking a box never takes the questions away
    rest.classList.toggle("on", show);
    $("fgq-n").hidden = show;
    if (!show) { $("tv").textContent = "Choose one to start"; $("tsub").textContent = "Choose what fits you. “Salaried only” gives the answer at once, if you were in India for 182 days or more in the year."; }
    box.hidden = !!r.empty; box.textContent = "";
    if (r.empty) return;
    var on = document.querySelector('#fgq button[aria-pressed="true"]'), sal = on && on.getAttribute("data-preset") === "sal";
    var p = add(box, "p", ""); add(p, "b", TB.T.strip(r.verdict) + ", by " + r.rows[1][1] + ".");
    if (sal) {
      add(box, "p", "This is right if all of these are true:");
      var ul = add(box, "ul", ""); IF.forEach(function (t) { add(ul, "li", t); });
      add(box, "p", "Is one not true? Change it below. Open the closed lines for the less common ones.");
    } else add(box, "p", "This goes by the boxes below. Change any that is wrong, and open the closed lines if one fits you.");
    add(box, "p", r.notes[0]).className = "small";
  }
  // ---- END round-103 G12

  TB.tool({
    render: quick,   // round-103 G12
    reset: function () { opened = false; press(""); },   // round-103 G12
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
    quick();   // round-103 G12
  });
  var clear = function (e) { if (!applying && !row.contains(e.target)) { press(""); quick(); } };
  form.addEventListener("change", clear);
  form.addEventListener("input", clear);
  form.addEventListener("click", function (e) { if (!applying && e.target.closest(".seg[data-seg] button")) { press(""); quick(); } });
  // ---- BEGIN round-103 G12
  var all = $("fgq-all");
  if (all) all.addEventListener("click", function () { opened = true; quick(); var f1 = $("sal"); if (f1) f1.focus(); var c = new Event("change", { bubbles: true }); form.dispatchEvent(c); });
  // ---- END round-103 G12
})();

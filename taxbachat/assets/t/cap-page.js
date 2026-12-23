/* CA hand-off pack: reads this browser's saved data, builds the pack with TB.cap and shows it. Nothing leaves the browser. */
(function () {
  var T = TB.T, D = T.data() || {};
  function store() {
    var s = {};
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k && k.indexOf("tb-") === 0) s[k] = localStorage.getItem(k); } } catch (e) {}
    return s;
  }
  function model(v) {
    var on = {}; TB.cap.SECTIONS.forEach(function (x) { on[x[0]] = !!v["s_" + x[0]]; });
    return TB.cap.assemble(store(), { name: v.cap_name, pan: v.cap_pan, maskPan: v.cap_mask, anon: v.cap_anon, questions: v.cap_q, on: on },
      { now: Date.now(), off: -new Date().getTimezoneOffset(), year: TB.year(), tools: D.tools || {}, breaks: D.breaks || {} });
  }
  TB.tool({
    calc: function (v) {
      var m = model(v);
      if (!m.sections.length) return { empty: true, emptySub: "Choose at least one section to turn on." };
      return { verdict: "Your pack has " + m.sections.length + (m.sections.length === 1 ? " section" : " sections"),
        sub: "Preview below. Print or save as PDF, or download the Excel file.", html: TB.cap.html(m), csv: TB.cap.rows(m),
        notes: m.panBad ? ["The PAN you typed is not in the usual form (five letters, four digits, one letter), so it is left out of the pack. Check it and type it again."] : undefined,
        text: "I put together a tax pack for my CA with TaxBachat, in my browser. Nothing was uploaded." };
    }
  });
})();

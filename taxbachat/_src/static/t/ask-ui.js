/* Ask TaxBachat, the page: the form, the answers, the chips, the conversation in sessionStorage and the optional microphone.
   The matching is in ask-core.js (TB.ask). Everything shown that came from the question goes through TB.esc. */
(function () {
  var TB = window.TB, A = TB && TB.ask, D = document;
  var $ = function (id) { return D.getElementById(id); };
  if (!A || !$("ask-form")) return;
  var esc = TB.esc, inr = function (n) { return TB.inr(Math.round(n), true); };
  var KEY = "tb-ask-chat", VKEY = "tb-ask-voice-ok", MAXCHAT = 30;
  var form = $("ask-form"), input = $("ask-q"), log = $("ask-log"), clearBtn = $("ask-clear");

  function store(get, v) {
    try {
      if (v === undefined) return JSON.parse(sessionStorage.getItem(get) || "null");
      if (v === null) sessionStorage.removeItem(get); else sessionStorage.setItem(get, JSON.stringify(v));
    } catch (e) {}
    return null;
  }
  var chat = store(KEY);
  if (!Array.isArray(chat)) chat = [];

  var REG = { both: "Both regimes", old: "Old regime only", "new": "New regime only" };
  function short(s, n) {
    s = String(s || "");
    if (s.length <= n) return s;
    var cut = s.slice(0, n), p = Math.max(cut.lastIndexOf(". "), cut.lastIndexOf("; "));
    return (p > n * 0.5 ? cut.slice(0, p + 1) : cut.replace(/\s+\S*$/, "") + "…");
  }
  var url = function (rel) { return TB.base + rel; };

  function brRow(slug) {
    var b = A.brk(slug);
    if (!b) return "";
    var meta = [REG[b.r] || ""];
    if (b.u) meta.push("worth up to " + TB.inr(b.u) + " a year " + b.b);
    if (b.d) meta.push(b.d === "Sale or exit" ? "timing: at a sale, job change or retirement" : "by " + b.d);
    if (b.e) meta.push("ended");
    return '<li><a class="ask-t" href="' + url(slug + "/") + '">' + esc(b.n) + "</a><span>" + esc(short(b.l, 190)) + "</span><span>" + esc(meta.filter(Boolean).join(" · ")) + "</span></li>";
  }
  function toolRow(slug) {
    var t = A.tool(slug);
    return t ? '<li><a class="ask-t" href="' + url(slug + "/") + '">' + esc(t.n) + "</a><span>" + esc(short(t.b, 150)) + "</span></li>" : "";
  }
  function handoff(res) {
    var p = encodeURIComponent(res.handoff);
    return '<div><h3>Not what you needed?</h3><p class="ask-small">Hand your question to an assistant, with this site as context. Nothing is sent until you click.</p>' +
      '<div class="ask-go" style="margin-top:8px"><a class="btn ghost small" target="_blank" rel="noopener" href="https://claude.ai/new?q=' + p + '">Ask Claude</a>' +
      '<a class="btn ghost small" target="_blank" rel="noopener" href="https://chatgpt.com/?q=' + p + '">Ask ChatGPT</a></div>' +
      '<p class="ask-small" style="margin-top:6px">These open claude.ai and chatgpt.com in a new tab with your question and a link to <a href="' + esc(TB.site) + '/breaks.md">breaks.md</a>. They are separate services with their own privacy terms.</p></div>';
  }
  function taxBlock(t) {
    if (t.kind === "salary" || t.kind === "income") {
      var n = t["new"], o = t.old, win = t.best;
      var box = function (k, label, r) {
        return '<div' + (win === k && t.diff ? ' class="win"' : "") + "><small>" + label + (win === k && t.diff ? ", the cheaper" : "") + "</small><b>" + inr(r.total) + "</b>" +
          '<span class="ask-small">Taxable income ' + inr(r.ti) + ", " + (r.rebate ? "rebate " + inr(r.rebate) + ", " : "") + "cess " + inr(r.cess) + "</span></div>";
      };
      var st = t.stated ? t[t.stated] : null;
      var head = (st ? "You asked about the " + t.stated + " regime: " + inr(st.total) + " a year. " : "") + (t.diff ? "The " + (win === "new" ? "new" : "old") + " regime costs " + inr(t.diff) + " a year less." : "Both regimes cost the same.");
      var on = t.lumps && t.lumps.length ? (t.income ? inr(t.income) + " salary plus " : "") + t.lumps.map(function (l) { return inr(l.amt) + " " + l.name; }).join(" and ") : inr(t.income) + " a year";
      return "<h2>On " + esc(on) + ": " + inr(n.total) + " new regime, " + inr(o.total) + " old regime</h2><p>" + esc(head) +
        (t.diff ? " That is about " + inr(t.diff / 12) + " a month." : "") + '</p><div class="ask-tax">' + box("new", "New regime", n) + box("old", "Old regime", o) + "</div>" +
        '<ul class="ask-assume bullets">' + t.assume.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" +
        '<p><a class="btn small" href="' + url(t.link) + '">Open the full calculator</a> <a class="lnk" href="' + url(t.slabLink) + '">slab by slab</a>' +
        (t.lumps || []).map(function (l) { return ' <a class="lnk" href="' + url(l.link) + '">exact tax-free ' + esc(l.name) + "</a>"; }).join("") + "</p>";
    }
    if (t.kind === "crypto") {
      return "<h2>Tax on " + inr(t.gain) + " of crypto gains: " + inr(t.total) + "</h2><p>30% flat plus 4% cess, with no deduction except what you paid and no set-off of losses.</p>" +
        '<ul class="ask-assume bullets">' + t.assume.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
    }
    var lt = t.ltcg, st = t.stcg, rows = [], w = t.otherInc ? " with your " + inr(t.otherInc) + (t.salaried ? " salary" : " of other income") : "";
    var reb = function (k) { return k.lost ? "; the gain takes your income past " + inr(TB.tax.L.rebateNew) + ", so slab tax the rebate covered is payable too." : "."; };
    var mo = t.months || 12;
    if (t.kind !== "gains-stcg") rows.push("Long-term (held over " + mo + " months): " + inr(lt.alone) + " if you have no other income, " + inr(lt.other) + (w || " if your other income already fills the ₹4 lakh basic exemption") + reb(lt));
    if (t.kind !== "gains-ltcg") rows.push("Short-term (" + mo + " months or less): " + inr(st.alone) + " with no other income, " + inr(st.other) + (w || " otherwise") + reb(st));
    return "<h2>Tax on " + inr(t.gain) + (t.foreign ? " of gains on foreign or unlisted shares" : " of gains on shares or equity funds") + "</h2><ul class=\"bullets\">" + rows.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" +
      (t.kind === "gains-both" ? '<p class="ask-small">You didn’t say how long you held them, so both are shown.</p>' : "") +
      '<ul class="ask-assume bullets">' + t.assume.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
  }
  function srcLine(q) {
    // the day this answer was last checked: its own ck, else the page's (tools/assistant.py CHECKED)
    var ck = esc(q.ck || A.data.ck || A.data.updated);
    if (!q.s || !q.s.length) return '<p class="ask-src">Checked ' + ck + ".</p>";
    return '<p class="ask-src">Source: ' + q.s.map(function (s) { return '<a href="' + esc(s[1]) + '" rel="noopener">' + esc(s[0]) + "</a>"; }).join("; ") +
      ". Figures are for tax year " + esc(A.data.year) + ", checked " + ck + ".</p>";
  }

  function render(res) {
    var h = "", qa = res.qa && A.qa(res.qa.id), html = [];
    if (res.intent === "smalltalk" || (res.intent === "qa" && qa)) {
      h += "<h2>" + esc(qa.q) + "</h2><p>" + esc(qa.a) + "</p>" + srcLine(qa);
    } else if (res.intent === "tax-calc") {
      h += taxBlock(res.tax);
      if (qa && res.qa.sure) h += "<h3>Related</h3><p><b>" + esc(qa.q) + "</b> " + esc(qa.a) + "</p>" + srcLine(qa);
    } else if (res.intent === "closest") {
      h += "<h2>I don’t have a ready answer to that. Here is the closest.</h2>" +
        (qa && !res.qa.sure ? "<p>The nearest question I do answer is “" + esc(qa.q) + "”.</p>" : "") +
        "<p>These pages come nearest to your words. They may not cover your case.</p>";
    } else if (res.intent === "broad") {
      h += "<h2>That is a broad question.</h2><p>Add what you want to know, for example “how much tax on 18 lakh salary”, “is HRA tax-free” or “tax on selling shares”. Or pick one of these.</p>";
    } else if (res.intent === "empty") {
      h += "<h2>Type a question first</h2><p>For example: how much tax on 18 lakh salary?</p>";
    } else {
      h += "<h2>I don’t have that.</h2><p>Nothing on this site matches your words closely. Try other words, or hand it to Claude or ChatGPT below.</p>";
    }
    if (res.breaks.length) h += "<h3>Tax breaks that cover it</h3><ul class=\"ask-list\">" + res.breaks.slice(0, res.intent === "closest" ? 3 : 4).map(function (b) { return brRow(b.slug); }).join("") + "</ul>";
    var tr = res.tools.map(function (t) { return toolRow(t.slug); }).filter(Boolean);
    if (tr.length) h += "<h3>Calculators</h3><ul class=\"ask-list\">" + tr.join("") + "</ul>";
    if (qa && res.qa.sure) {
      (qa.pg || []).forEach(function (p) { html.push('<a href="' + url(p) + '">' + esc(A.data.pages[p] || p) + "</a>"); });
      if (html.length) h += '<p class="ask-small">Also: ' + html.join(" · ") + "</p>";
    }
    if (res.intent !== "empty" && res.intent !== "broad") h += handoff(res);
    if (res.followups.length && res.intent !== "empty") {
      h += '<div><h3>You might also ask</h3><div class="ask-fu" style="margin-top:8px">' + res.followups.map(function (id) {
        var x = A.qa(id);
        return x ? '<button type="button" class="ask-chip" data-q="' + esc(x.q) + '">' + esc(x.q) + "</button>" : "";
      }).join("") + "</div></div>";
    }
    return h;
  }

  // An answer worked out before the calculator list arrived is worked out again once it does, so its calculator links appear.
  var early = [];
  if (!A.toolsReady) D.addEventListener("tb-ask-tools", function () {
    early.forEach(function (x) { if (x.sec.isConnected) x.sec.querySelector(".ask-a").innerHTML = render(A.answer(x.q)); });
    early = [];
  });
  function turn(q, animate) {
    var res = A.answer(q), sec = D.createElement("section");
    if (!A.toolsReady) early.push({ q: q, sec: sec });
    sec.className = "ask-turn";
    sec.innerHTML = '<p class="ask-q"><span class="ask-sr">You asked: </span>' + esc(q) + '</p><div class="plate ask-a">' + render(res) + "</div>";
    log.appendChild(sec);
    clearBtn.hidden = false;
    if (animate) {
      var calm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
      try { sec.scrollIntoView({ block: "start", behavior: calm ? "auto" : "smooth" }); } catch (e) { sec.scrollIntoView(); }
    }
    return res;
  }
  function ask(q, fromChip) {
    q = String(q || "").replace(/\s+/g, " ").trim();
    if (!q) { input.focus(); return null; }
    var res = turn(q, true);
    chat.push(q);
    if (chat.length > MAXCHAT) chat = chat.slice(-MAXCHAT);
    store(KEY, chat);
    input.value = "";
    if (!fromChip) input.focus();
    return res;
  }
  form.addEventListener("submit", function (e) { e.preventDefault(); ask(input.value); });
  D.addEventListener("click", function (e) {
    var c = e.target.closest && e.target.closest(".ask-chip");
    if (!c) return;
    input.value = c.getAttribute("data-q");
    ask(input.value, true);
  });
  clearBtn.addEventListener("click", function () {
    chat = []; store(KEY, null); log.innerHTML = ""; clearBtn.hidden = true; input.focus();
  });

  // Suggested questions
  var chips = $("ask-chips");
  chips.innerHTML = A.data.chips.map(function (id) {
    var x = A.qa(id);
    return x ? '<li><button type="button" class="ask-chip" data-q="' + esc(x.q) + '">' + esc(x.q) + "</button></li>" : "";
  }).join("");

  // Build the search index when the visitor starts on a question (focus, a key, a tap), so the first answer is not slow
  // and the page's load is not held up by it (seo-perf PX6).
  if (A.warm) {
    var warmed = false, warm = function () { if (warmed) return; warmed = true; setTimeout(A.warm, 0); };
    ["focusin", "keydown", "pointerdown"].forEach(function (ev) { form.addEventListener(ev, warm); chips.addEventListener(ev, warm); });
    if (D.activeElement === input) warm();
  }

  // The conversation so far, kept in this tab only: only the questions are stored, the answers are worked out again.
  chat.forEach(function (q) { turn(q, false); });
  var pre = /[?&]q=([^&]*)/.exec(location.search);
  if (pre) {
    try { var v = decodeURIComponent(pre[1].replace(/\+/g, " ")); if (v.trim()) ask(v); } catch (e) {}
  }

  // ---------------------------------------------------------------- the microphone, opt in
  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  var mic = $("ask-mic"), note = $("ask-voice"), langBox = $("ask-lang"), stat = $("ask-vstat"), rec = null, on = false;
  function say(t) { stat.textContent = t || ""; }
  function stop() {
    on = false; mic.setAttribute("aria-pressed", "false"); mic.textContent = "Speak";
    if (rec) { try { rec.stop(); } catch (e) {} }
  }
  function start() {
    if (on) { stop(); say(""); return; }
    rec = new SR();
    rec.lang = $("ask-lng").value;
    rec.interimResults = true; rec.continuous = false; rec.maxAlternatives = 1;
    var heard = "";
    rec.onresult = function (e) {
      var t = "";
      for (var i = 0; i < e.results.length; i++) t += e.results[i][0].transcript;
      heard = t.trim(); input.value = heard;
      if (e.results[e.results.length - 1].isFinal) { stop(); say("Heard: " + heard); if (heard) ask(heard); }
    };
    rec.onerror = function (e) {
      stop();
      var m = { "not-allowed": "The microphone is blocked for this page. Allow it in your browser, or type instead.",
        "service-not-allowed": "Your browser doesn’t allow speech recognition here. Type your question instead.",
        "no-speech": "I didn’t hear anything. Press Speak and try again, or type.",
        "network": "The browser’s speech service couldn’t be reached. Type your question instead.",
        "audio-capture": "No microphone was found. Type your question instead." };
      say(m[e.error] || "Speech recognition stopped (" + e.error + "). Type your question instead.");
    };
    rec.onend = function () { if (on) stop(); };
    try { rec.start(); on = true; mic.setAttribute("aria-pressed", "true"); mic.textContent = "Stop"; say("Listening… speak your question."); }
    catch (e) { stop(); say("Couldn’t start the microphone. Type your question instead."); }
  }
  if (SR) {
    mic.hidden = false; langBox.hidden = false;
    mic.addEventListener("click", function () {
      if (store(VKEY) === "1" || on) start();
      else { note.hidden = false; $("ask-voice-ok").focus(); }
    });
    $("ask-voice-ok").addEventListener("click", function () { store(VKEY, "1"); note.hidden = true; start(); });
    $("ask-voice-no").addEventListener("click", function () { note.hidden = true; input.focus(); });
  }
})();

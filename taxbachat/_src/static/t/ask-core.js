/* Ask TaxBachat, the matcher. No model and no server: a small keyword search over the site's own content.

   TB.ask.answer(text)   -> { intent, text, tokens, qa, breaks, tools, nums, tax, followups, handoff }
       intent: "empty" | "smalltalk" | "tax-calc" | "qa" | "closest" | "none"
       qa:     { id, score, cover, sure } or null          the curated answer that matched best
       breaks: [{ slug, score, via }]                      via is "qa" (the answer links it) or "search"
       tools:  [{ slug, score }]                           calculators, only ones that exist on the site
       nums:   { amounts: [...], salary, age, rent, ... }  figures found in the question
       tax:    null or the sum worked out with TB.tax in both regimes (see taxFor)
   TB.ask.normalise(text), TB.ask.terms(text), TB.ask.extract(text), TB.ask.prompt(text, result)

   Reads the questions and answers from the page's HTML, a few settings from its JSON data and the rest from ask-index.js (all built by tools/assistant.py). The only network request is for the site's own tools.json. */
(function () {
  var TB = window.TB;
  if (!TB) return;
  var DATA = null;
  try { DATA = JSON.parse(document.getElementById("tb-data").textContent); } catch (e) { DATA = null; }
  if (!DATA) return;

  // ------------------------------------------------------------------ cleaning

  var STOP = {};
  ("a an the is are was were be am been being i my me we our you your it its of in on at to for from by with and or but if as " +
    "that this these those do does did can could should would will shall may might have has had how what when where which who whom why " +
    "about into than then there their they them he she his her so not no yes very just also any some more most other such only own same " +
    "too s t don now please plz pls sir bhai yaar tell explain want know need get me hi hello hey ok okay like thing things etc " +
    "hai hain ka ki ke mein me mujhe mera meri mere kya kaise kab kyun kyu lagta lagega lagti lagte hoga hogi karna kare kar karu karein " +
    "ko se par pe aur ya bhi nahi nahin toh to ek wala wali liye ho tha thi abhi sakte sakta sakti chahiye hota hoti hote do de dena lena " +
    "le lo kuch koi ap aap hum hume humein ye yeh woh wo iss is uss us tak kaun kaunsa hu hun hoon raha rahi rahe ja jaye jana").split(" ")
    .forEach(function (w) { if (w) STOP[w] = 1; });
  // "much" and "tax" etc. stay out of this list on purpose.

  // Hinglish and other phrasings, rewritten to plain English before matching. Longest phrases first.
  var PHRASES = [
    [/\bkitn[aie] tax\b|\btax kitn[aie]\b|\bkitna lagega\b|\bkitni tax\b/g, " how much tax "],
    [/\bnaukri (?:badli|badal|badalna|change|badalne)\b|\bjob badli\b|\bjob badal/g, " job change "],
    [/\bnaukri\b|\bnokri\b/g, " job "],
    [/\bbachat\b|\bbachana\b|\bbachayein\b|\bbachane\b|\bbachao\b/g, " save saving "],
    [/\bkiray[ae]\b|\bkiraya\b/g, " rent "],
    [/\bghar ka loan\b|\bghar ke loan\b|\bhousing loan\b/g, " home loan "],
    [/\bghar\b|\bmakaan\b|\bmakan\b/g, " house home "],
    [/\bbyaj\b|\bvyaj\b|\bsood\b/g, " interest "],
    [/\bvetan\b|\btankhwah\b|\btankha\b|\bpagar\b|\btanakhwah\b/g, " salary "],
    [/\bbima\b/g, " insurance "],
    [/\bnivesh\b/g, " investment "],
    [/\bchh?oo?t\b|\bchhoot\b/g, " deduction exemption "],
    [/\bwapas\b|\bvapas\b|\bwapsi\b/g, " refund "],
    [/\bbharn[ae]\b|\bbharein\b|\bbhare\b|\bbharni\b|\bbharen\b|\bbharna\b/g, " file "],
    [/\bkab tak\b|\bkab\b/g, " when deadline "],
    [/\bbechn[ae]\b|\bbechne\b|\bbech\b|\bbikri\b|\bbeche\b/g, " sell sale "],
    [/\bkharidn[ae]\b|\bkharid\b|\bkharidne\b/g, " buy purchase "],
    [/\bsampatti\b|\bjaidad\b|\bzameen\b|\bjameen\b/g, " property land "],
    [/\bmunafa\b|\blabh\b|\bfayda\b|\bfaida\b/g, " profit gain "],
    [/\bnuksan\b|\bnuksaan\b|\bghata\b/g, " loss "],
    [/\bbachch[ae]\b|\bbacch[ae]\b|\bbachcha\b|\bbeta\b|\bbeti\b/g, " child children "],
    [/\bpatni\b|\bbiwi\b|\bpati\b|\bwife\b|\bhusband\b/g, " spouse "],
    [/\bmaa\b|\bbaap\b|\bpitaji\b|\bmata\b|\bpita\b|\bmummy\b|\bpapa\b|\bmother\b|\bfather\b|\bmom\b|\bdad\b/g, " parents "],
    [/\bbujurg\b|\bbuzurg\b|\bbuzurgon\b|\belderly\b|\bpensioner\b|\bretired\b/g, " senior citizen "],
    [/\bsarkari\b/g, " government "],
    [/\bdukaan\b|\bdukan\b/g, " shop business "],
    [/\bvyapar\b|\bvyavsay\b|\bdhandha\b|\bdhanda\b/g, " business "],
    [/\bkisan\b|\bkheti\b|\bkrishi\b/g, " farmer agriculture "],
    [/\bdastavez\b|\bkagaz\b|\bkagzat\b/g, " documents "],
    [/\bsaal\b|\bvarsh\b|\bsaalon\b/g, " year "],
    [/\bmahin[ae]\b/g, " month "],
    [/\bkaun sa\b|\bkaunsa\b|\bkaun si\b/g, " which "],
    [/\bkitn[aie]\b/g, " how much "],
    [/\bkaise\b|\bkaisey\b/g, " how "],
    [/\bsamjha[oa]\b|\bbatao\b|\bbataiye\b|\bbataye\b|\bbataiyen\b/g, " "],
    [/\btax mukt\b|\btax[- ]?free\b|\bno tax\b|\bnil tax\b|\bzero tax\b/g, " exempt exemption "],
    [/\bfixed deposits?\b/g, " fd deposit "],
    [/\b(?:income )?tax returns?\b|\bincome tax return\b/g, " itr return "],
    [/\bmutual funds?\b|\bmfs?\b/g, " mutual fund "],
    [/\bnon[- ]?residents?\b/g, " nri "],
    [/\blast date\b|\bdue date\b|\bdeadline\b/g, " deadline due "],
    [/\bsenior citizens?\b|\bsuper senior\b/g, " senior citizen "],
    [/\bcapital gains?\b/g, " capital gain "],
    [/\bform[- ]?16\b/g, " form16 form130 "],
    [/\bform[- ]?130\b/g, " form130 form16 "],
    [/\b15 ?g\b|\b15 ?h\b|\bform[- ]?121\b/g, " form121 15g 15h "],
    [/\bu\/s\b|\bsection\b|\bsec\b/g, " section "]
  ];
  var IRREGULAR = { bought: "buy", paid: "pay", sold: "sell", gave: "give", got: "get", earned: "earn", made: "make", paying: "pay", buying: "buy" };
  var SECNUM = /^(?:10|24|35|43|44|54|56|64|80|87|89|111|112|115|139|143|154|194|195|197|206|234)$/;
  var NOTSEC = /^(?:lakh|lakhs|lac|lacs|cr|crore|k|l|year|years|yr|yrs|day|days|month|months|percent|pc|lpa|th|st|nd|rd|pm|pa|am|of|in|on|to|is|at|as|or|a|per|saal|sal|old|time|times|per)$/;

  // 1,50,000 | 1.5 lakh | 12 lakh | 75k | 1.2 cr  ->  plain digits, so a question and an answer spell an amount the same way.
  function canonAmounts(s) {
    s = s.replace(/(\d+(?:\.\d+)?)\s*(crores?|cr|lakhs?|lacs?|lpa|l|thousand|hazaa?r|k)\b(?!\s*[a-z])/g, function (m, n, u) {
      var f = u[0] === "c" ? 1e7 : u[0] === "l" ? 1e5 : u === "k" || u[0] === "t" || u[0] === "h" ? 1e3 : 1;
      return " " + String(Math.round(parseFloat(n) * f)) + " ";
    });
    s = s.replace(/(\d{1,3}(?:,\d{2,3})+)(?:\.\d+)?/g, function (m) { return m.replace(/,/g, "").replace(/\.\d+$/, ""); });
    return s;
  }
  function canonSections(s) {
    s = s.replace(/\b80\s*ccd\s*\(?\s*(\d[a-z]?)\s*\)?/g, "80ccd$1");
    s = s.replace(/\b(\d{2,3}[a-z]{0,5})\s*\(\s*(\w{1,4})\s*\)/g, "$1$2");
    s = s.replace(/\b(\d{2,3})\s+([a-z]{1,5})\b(?:\s*\(\s*(\w{1,3})\s*\))?/g, function (m, n, l, t) {
      if (!SECNUM.test(n) || NOTSEC.test(l)) return m;
      return n + l + (t || "");
    });
    return s;
  }
  function clean(text) {
    var s = " " + String(text == null ? "" : text).toLowerCase().replace(/[’‘`´]/g, "'") + " ";
    s = s.replace(/₹|\brs\.?(?=\s*\d)|\binr\b/g, " ");
    s = s.replace(/(\d)\s*%/g, "$1 percent ").replace(/%/g, " percent ");
    s = canonAmounts(s);
    s = canonSections(s);
    PHRASES.forEach(function (p) { s = s.replace(p[0], p[1]); });
    s = s.replace(/&/g, " and ").replace(/[^a-z0-9.\s]/g, " ");
    s = s.replace(/(\d)\.(?=\d)/g, "$1\u0001").replace(/\./g, " ").replace(/\u0001/g, ".");
    return s.replace(/\s+/g, " ").trim();
  }
  function stem(w) {
    if (IRREGULAR[w]) return IRREGULAR[w];
    if (w.length < 4 || /\d/.test(w)) return w;
    if (/ies$/.test(w) && w.length > 4) w = w.slice(0, -3) + "y";
    else if (/(sses|xes|ches|shes)$/.test(w)) w = w.slice(0, -2);
    else if (/[^su]s$/.test(w)) w = w.slice(0, -1);
    if (/ing$/.test(w) && w.length > 5) w = w.slice(0, -3);
    else if (/ed$/.test(w) && w.length > 4) w = w.slice(0, -2);
    if (/e$/.test(w) && w.length > 3) w = w.slice(0, -1);
    return w;
  }
  function terms(text) {
    var out = [];
    clean(text).split(" ").forEach(function (w) {
      if (!w || STOP[w]) return;
      out.push(stem(w));
    });
    return out;
  }

  // Words that mean about the same, used on a question only (at half weight).
  var GROUPS = [
    "salary ctc package pay wage", "house home flat apartment property", "profit gain", "share stock equity demat",
    "late belated delay overdue missed", "notice intimation", "child children kid son daughter minor", "spouse wife husband",
    "parent parents", "loan emi mortgage", "donation donate charity", "crypto bitcoin cryptocurrency vda nft ethereum",
    "freelancer freelance consultant gig", "save saving reduce lower", "limit cap maximum ceiling", "exempt exemption deduction claim benefit relief",
    "deadline due", "nri abroad overseas foreign", "senior elderly", "return itr filing", "refund reimbursement"
  ].map(function (g) { return g.split(" ").map(stem); });

  // ------------------------------------------------------------------ search

  var K1 = 1.2, B = 0.75;
  function addAll(tf, toks, times) {
    toks.forEach(function (t) { tf[t] = (tf[t] || 0) + times; });
  }
  function index(docs) {
    var df = {}, tot = 0;
    docs.forEach(function (d) {
      var len = 0;
      Object.keys(d.tf).forEach(function (t) { df[t] = (df[t] || 0) + 1; len += d.tf[t]; });
      d.len = len; tot += len;
    });
    return { docs: docs, df: df, avg: tot / Math.max(1, docs.length), n: docs.length };
  }
  function idf(ix, t) {
    var n = ix.df[t] || 0;
    return Math.log(1 + (ix.n - n + 0.5) / (n + 0.5));
  }
  // qw: { term: weight }
  function bm25(ix, qw) {
    var out = [];
    ix.docs.forEach(function (d, i) {
      var s = 0;
      Object.keys(qw).forEach(function (t) {
        var f = d.tf[t];
        if (!f) return;
        s += qw[t] * idf(ix, t) * (f * (K1 + 1)) / (f + K1 * (1 - B + B * d.len / ix.avg));
      });
      if (s > 0) out.push({ i: i, score: s });
    });
    return out.sort(function (a, b) { return b.score - a.score; });
  }

  var vocab = {};
  function doc(parts) {
    var tf = {}, keys = {};
    parts.forEach(function (p) {
      var toks = terms(p[0]);
      if (p[3]) toks.slice().forEach(function (t) { var m = /^(\d+[a-z]+)\d/.exec(t); if (m) toks.push(m[1]); });
      addAll(tf, toks, p[1]);
      if (p[2]) toks.forEach(function (t) { keys[t] = 1; });
      toks.forEach(function (t) { vocab[t] = (vocab[t] || 0) + 1; });
    });
    return { tf: tf, keys: keys };
  }

  // The break index comes from static/t/ask-index.js (window.TB_ASK_INDEX), loaded just before this file.
  var IX = window.TB_ASK_INDEX || {};
  DATA.breaks = DATA.breaks || IX.breaks || [];
  var BR = DATA.breaks, TL = DATA.tools || [], QA = IX.qa || [], LK = IX.lk || DATA.lk || { t: [], d: [], h: [] };
  // ask-index.js gives each break's topic (t), deadline (d) and who-for (h) as indices into DATA.lk, and
  // leaves out regime (r) when it is "both"; put them back.
  BR.forEach(function (b) {
    if (typeof b.t === "number") b.t = LK.t[b.t] || "";
    b.r = b.r || "both";
    b.d = b.d == null ? "" : typeof b.d === "number" ? LK.d[b.d] || "" : b.d;
    if (Array.isArray(b.h)) b.h = b.h.map(function (i) { return LK.h[i]; }).filter(Boolean).join(" ");
  });
  // The questions: each one's text and answer are in the page's HTML (<dt id="a-<id>"> and its <dd>), the rest in ask-index.js,
  // where empty br, tl and pg lists are left out and links and sources are indices into breaks, tls and src. One that is not
  // in the page (a saved page with a newer script) is dropped.
  QA = DATA.qa = QA.filter(function (q) {
    var dt = document.getElementById("a-" + q.id);
    if (!dt) return false;
    q.q = dt.textContent; q.a = dt.nextElementSibling.textContent;
    q.br = (q.br || []).map(function (i) { return BR[i].s; });
    q.tl = (q.tl || []).map(function (i) { return IX.tls[i]; });
    q.pg = q.pg || [];
    q.s = (q.s || []).map(function (i) { return IX.src[i]; });
    return true;
  });
  // Calculators: tools.json, fetched once (same site; the service worker keeps it for offline use). Until it arrives, answers
  // come from the breaks and questions only, and a "tb-ask-tools" event on document says when calculators can be linked.
  var toolsReady = false;
  function toolsDone() { toolsReady = true; if (TB.ask) TB.ask.toolsReady = true; try { document.dispatchEvent(new Event("tb-ask-tools")); } catch (e) {} }
  // seo-perf PX6: fetched once the page has loaded and the browser is idle (or at the first question), not while it loads.
  var toolsAsked = false;
  function getTools() {
    if (toolsAsked) return;
    toolsAsked = true;
    fetch(DATA.tj, { headers: { Accept: "application/json" } }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j || !Array.isArray(j.tools)) return toolsDone();
      var have = {}, list = [];
      j.tools.forEach(function (t) {
        if (!t || typeof t.slug !== "string" || have[t.slug]) return;
        have[t.slug] = 1;
        list.push({ s: t.slug, n: String(t.name || ""), b: String(t.blurb || ""), k: (Array.isArray(t.keywords) ? t.keywords : []).join(" "), g: String(t.group || "") });
      });
      TL.forEach(function (t) { if (!have[t.s]) list.push(t); });
      TL = list; built = false; vocab = {}; fixCache = {}; BYSLUG = {}; TLSLUG = {};
      toolsDone();
    }).catch(function () { toolsDone(); });
  }
  if (DATA.tj && window.fetch) {
    var idle = function () { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(getTools, { timeout: 2000 }); };
    if (document.readyState === "complete") idle(); else addEventListener("load", idle);
  } else toolsReady = true;
  // The search index is built the first time it is needed (a question, or the idle warm-up), not while the page loads.
  var brIx, tlIx, qaIx, BYSLUG = {}, TLSLUG = {}, vocabList = [], built = false;
  function ready() {
    if (built) return;
    if (DATA.tj && window.fetch) getTools();
    built = true;
    brIx = index(BR.map(function (b) {
    var d = doc([[b.n, 3], [b.x || "", 2], [(b.o || "") + " " + (b.w || ""), 3, 0, 1], [b.l, 1], [b.h || "", 1], [b.t, 1], [b.c || "", 1]]);
    d.item = b; return d;
  }));
    tlIx = index(TL.map(function (t) {
    var d = doc([[t.n, 3], [t.k, 3], [t.b, 1]]);
    d.item = t; return d;
  }));
    qaIx = index(QA.map(function (q) {
    var d = doc([[q.q, 3, 1], [(q.alt || []).join(" . "), 3, 1], [q.kw, 2, 1], [q.a, 1]]);
    d.item = q; d.qtext = [q.q].concat(q.alt || []).map(function (x) { return terms(x).join(" "); });
    return d;
  }));
    BR.forEach(function (b) { BYSLUG[b.s] = b; });
    TL.forEach(function (t) { TLSLUG[t.s] = t; });
    vocabList = Object.keys(vocab);
  }

  // Spelling: a word we have never seen becomes the nearest word we have, if it is one or two letters away.
  function dist(a, b, max) {
    var la = a.length, lb = b.length;
    if (Math.abs(la - lb) > max) return max + 1;
    var prev2 = null, prev = [], cur, i, j;
    for (j = 0; j <= lb; j++) prev[j] = j;
    for (i = 1; i <= la; i++) {
      cur = [i];
      var best = i;
      for (j = 1; j <= lb; j++) {
        var c = a[i - 1] === b[j - 1] ? 0 : 1;
        var v = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + c);
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, prev2[j - 2] + 1);
        cur[j] = v;
        if (v < best) best = v;
      }
      if (best > max) return max + 1;
      prev2 = prev; prev = cur;
    }
    return prev[lb];
  }
  var fixCache = {};
  function fix(t) {
    if (vocab[t] || t.length < 4 || /\d/.test(t)) return t;
    if (fixCache[t] != null) return fixCache[t];
    var max = t.length >= 8 ? 2 : 1, best = t, bd = max + 1, bf = 0;
    for (var i = 0; i < vocabList.length; i++) {
      var v = vocabList[i];
      if (v[0] !== t[0] || /\d/.test(v) || Math.abs(v.length - t.length) > max) continue;
      var d = dist(t, v, max);
      if (d < bd || (d === bd && d <= max && vocab[v] > bf)) { bd = d; best = v; bf = vocab[v]; }
    }
    return (fixCache[t] = bd <= max ? best : t);
  }

  function queryTerms(text, extra) {
    ready();
    var toks = terms(text).concat(extra || []).map(fix);
    var uniq = [], seen = {};
    toks.forEach(function (t) { if (!seen[t]) { seen[t] = 1; uniq.push(t); } });
    var qw = {};
    uniq.forEach(function (t) { qw[t] = 1; });
    GROUPS.forEach(function (g) {
      var hit = g.some(function (t) { return seen[t]; });
      if (hit) g.forEach(function (t) { if (!qw[t] && vocab[t]) qw[t] = 0.45; });
    });
    return { toks: uniq, qw: qw };
  }

  // ------------------------------------------------------------------ figures in a question

  var MULT = { cr: 1e7, crore: 1e7, crores: 1e7, lakh: 1e5, lakhs: 1e5, lac: 1e5, lacs: 1e5, l: 1e5, lpa: 1e5, k: 1e3, thousand: 1e3, hazar: 1e3, hazaar: 1e3 };
  var ROLES = [
    ["bonus", /\b(?:bonus|hike|increment|raise|variable pay)\b/],
    ["rent", /\b(?:rent|kiraya|kiraye|rented)\b/],
    ["hra", /\bhra\b/],
    // eduint before homeint, and with its own "interest": on a tie the earlier role wins, so "education loan interest"
    // is 80E (no cap), not the "loan interest" of a home loan (capped at TB.tax.L.home24b).
    ["eduint", /\b(?:education(?:al)?|study|student) loan(?: interest)?\b|\binterest on (?:my |an? )?(?:education(?:al)?|study|student) loan\b/],
    ["homeint", /\b(?:home|housing|house) loan(?: interest)?\b|\bloan interest\b|\binterest on (?:my )?(?:home|housing)\b/],
    ["nps", /\bnps\b|\b80ccd/],
    ["d80", /\b80d\b|\bmediclaim\b|\bhealth insurance\b|\bmedical insurance\b|\binsurance premium\b/],
    ["c80", /\b80c\b|\bppf\b|\belss\b|\blic\b|\bepf\b|\bnsc\b|\btuition\b|\btax saving invest/],
    ["ded", /\bdeductions?\b/],
    ["grat", /\bgratuity\b/],
    ["leaveenc", /\bleave encash\w*|\bencash\w*/],
    ["gain", /\b(?:gain|gains|profit|profits|sold|sale|munafa|redeem|redeemed|redemption|booked|ltcg|stcg)\b/],
    ["salary", /\b(?:salary|ctc|package|income|earn|earns|earning|earnings|earned|kamata|kamate|kamati|tankhwah|vetan|pay|lpa|wages|pension|taxable)\b/]
  ];

  function extract(text) {
    var raw = " " + String(text == null ? "" : text).toLowerCase().replace(/[’‘`´]/g, "'") + " ";
    var re = /(₹|rs\.?|inr)?\s*(\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+(?:\.\d+)?)\s*(crores?|cr|lakhs?|lacs?|lpa|l|thousand|hazaa?r|k)?(?![a-z0-9.]*[a-z0-9])(?!\s*%)/g;
    var m, amounts = [];
    while ((m = re.exec(raw))) {
      var numTxt = m[2], unit = (m[3] || "").toLowerCase();
      var after = raw.slice(re.lastIndex, re.lastIndex + 22), before = raw.slice(Math.max(0, m.index - 24), m.index);
      var v = parseFloat(numTxt.replace(/,/g, ""));
      if (isNaN(v)) continue;
      // ages, days, months, counts and years are not amounts
      if (!unit && !m[1] && /^\s*(?:years?|yrs?|yo|y\/o|saal|sal|varsh|days?|months?|mahin|children|child|kids?|houses?|homes?|properties|flats?|times|%|percent|people|persons?|members?|employers?|jobs?|crore)/.test(after) && v < 1000) continue;
      if (/\bage(?: is| of)?\s*$/.test(before) || /\b(?:i am|i'm|im|aged)\s*$/.test(before) && !unit && v < 130) continue;
      if (/\b(?:section|sec|u\/s)\s*$/.test(before) && !unit) continue;
      if (!unit && !m[1] && v < 1000) continue;
      // a bare year (2026, FY 2026-27, AY 2026-27) is not an amount
      if (!unit && !m[1] && v >= 2020 && v <= 2035 && numTxt.indexOf(",") < 0 && /^\d{4}$/.test(numTxt)) continue;
      if (!unit && /^\s*(?:th|st|nd|rd)\b/.test(after)) continue;
      var val = v * (MULT[unit] || 1);
      var per = "";
      if (/^\s*(?:a|per|every|each|ek)?\s*(?:month|mon|mth|mahina|mahine|pm|p\.m|monthly)\b|^\s*\/\s*m/.test(after) || /(?:monthly|per month|every month|a month|each month)\s*(?:\w+\s+){0,2}$/.test(before)) per = "month";
      else if (unit === "lpa" || /^\s*(?:a|per|every|each)?\s*(?:year|yr|annum|yearly|annually|pa|p\.a|saal|varsh)\b/.test(after) || /(?:annual|yearly|per year|per annum)\s*(?:\w+\s+){0,2}$/.test(before)) per = "year";
      amounts.push({ v: val, perMonth: per === "month", yearly: per === "month" ? val * 12 : val, start: m.index, end: re.lastIndex, unit: unit });
    }
    // What each amount is for: the nearest keyword, counted in words (₹, rs and punctuation don't count), looking no
    // further than the next amount either side. On a tie the first amount takes the keyword before it, the last amount
    // the one after it (the one before is its neighbour's), and amounts between go the way the first one went:
    // "salary is ₹15,00,000 and home loan interest is ₹2,00,000", "15 lakh salary and 2 lakh home loan interest".
    var nw = function (t) { return (t.replace(/₹|\b(?:rs|inr)\b/g, " ").match(/[a-z0-9]+/g) || []).length; }, last = amounts.length - 1, back = true;
    amounts.forEach(function (a, i) {
      var bef = raw.slice(Math.max(i ? amounts[i - 1].end : 0, a.start - 28), a.start), aft = raw.slice(a.end, Math.min(i < last ? amounts[i + 1].start : raw.length, a.end + 26)), pre = null, post = null;
      ROLES.forEach(function (r) {
        var rx = new RegExp(r[1].source, "g"), mm, d;
        while ((mm = rx.exec(bef))) { d = nw(bef.slice(mm.index + mm[0].length)); if (!pre || d < pre.d) pre = { r: r[0], d: d }; }
        rx.lastIndex = 0;
        while ((mm = rx.exec(aft))) { d = nw(aft.slice(0, mm.index)); if (!post || d < post.d) post = { r: r[0], d: d }; }
      });
      var usePre = pre && (!post || pre.d < post.d || pre.d === post.d && (i === 0 || (i < last ? back : false)));
      var k = usePre ? pre : post;
      if (i === 0 && k) back = usePre;
      a.role = k ? k.r : ""; a.rd = k ? k.d : 1e9;
    });
    // "deductions" labels only the figure nearest to it
    var dn = null;
    amounts.forEach(function (a) { if (a.role === "ded" && (!dn || a.rd < dn.rd)) dn = a; });
    amounts.forEach(function (a) { if (a.role === "ded" && a !== dn) a.role = ""; });
    var out = { amounts: amounts, text: raw.trim() };
    var by = function (role) {
      for (var i = 0; i < amounts.length; i++) if (amounts[i].role === role) return amounts[i];
      return null;
    };
    var sal = by("salary");
    if (sal) { out.salary = sal.yearly; out.salaryRaw = sal; }
    var wsec = /(\d[\d,.]*\s*(?:crores?|cr|lakhs?|lacs?|lpa|l|k)?)\s*(?:salary\s+|income\s+|ctc\s+|package\s+)?(?:with|and|plus|\+|claiming|having)\s+(?:full\s+|max(?:imum)?\s+)?(80c|80d|nps|80ccd)\b/.exec(raw);
    if (wsec && !out.salary) {
      var wa = null;
      amounts.forEach(function (a) { if (!wa && a.start <= wsec.index + wsec[0].indexOf(wsec[1]) + 1 && a.end >= wsec.index + wsec[0].indexOf(wsec[1]) + wsec[1].trim().length) wa = a; });
      if (wa) { wa.role = "salary"; out.salary = wa.yearly; out.salaryRaw = wa; out.fullSec = wsec[2]; }
    }
    ["rent", "hra", "homeint", "eduint", "nps", "d80", "c80", "ded", "gain", "bonus", "grat", "leaveenc"].forEach(function (k) {
      var a = by(k);
      if (a) out[k] = a.yearly;
    });
    var age = /\b(?:age(?: is| of)?|aged|i am|i'm|im|main)\s*(\d{2,3})\b(?!\s*(?:lakh|l|k|cr|%))/.exec(raw) ||
      /\b(\d{2,3})\s*(?:years?|yrs?|yo|y\/o|saal|sal|varsh)(?:\s*old)?\b(?!\s*(?:of service|service|experience|loan|policy))/.exec(raw) ||
      /\b(\d{2,3})\s*(?:ka|ki|ke)\s*hu/.exec(raw);
    if (age && +age[1] >= 18 && +age[1] <= 110) out.age = +age[1];
    if (!out.age && /\b(?:super senior|very senior|80\+|above 80|over 80)\b/.test(raw)) out.age = 80;
    else if (!out.age && /\b(?:senior citizen|senior|pensioner|retired|buzurg|bujurg)\b/.test(raw)) out.age = 60;
    var oldR = /\bold (?:tax )?regime\b/.test(raw), newR = /\bnew (?:tax )?regime\b/.test(raw);
    if (oldR !== newR && !/\b(?:vs|versus|or|better|best|which|compare|comparison|cheaper|choose)\b/.test(raw)) out.stated = oldR ? "old" : "new";
    out.nri = /\b(?:nri|non[- ]?resident|abroad|overseas)\b/.test(raw);
    out.business = /\b(?:business|freelanc|self[- ]?employed|consultant|profession|shop|trader|trading|dukaan|dhandha|vyapar|gig)\w*/.test(raw);
    out.taxable = /\btaxable income\b|\bincome after\b|\bnet taxable\b/.test(raw);
    return out;
  }

  // ------------------------------------------------------------------ the sum

  var inr = function (n) { return TB.inr(Math.round(n), true); };
  var TRIGGER = /\bhow much (?:income )?tax\b|\btax (?:on|for|payable|liability|will i pay|do i pay|would i pay|comes?|due|if|bill|kitna|lagega|kitni)\b|\bcalculate (?:my |the )?(?:income )?tax\b|\bincome tax (?:on|for)\b|\bmy (?:income )?tax\b|\bwill i pay\b|\bis (?:my )?[\d ]+(?:lakh|l|cr)? (?:salary|income|ctc)? ?taxable\b|\bwhat(?:'s| is) (?:the |my )?tax\b|\btax liability\b|\bhow much (?:will|do|would) i (?:pay|owe)\b|\btakes? how much\b|\btax .{0,12}(?:lagega|lagta|kitna|kitni)\b|\bpay(?:able)? tax\b|\btaxable\b|\bwhich regime\b|\bold (?:or|vs|versus) new\b|\bnew (?:or|vs|versus) old\b|\bregime (?:is )?(?:better|cheaper)\b|\bbetter regime\b/;

  function taxFor(n, text) {
    var low = " " + String(text).toLowerCase() + " ";
    var resident = !n.nri, age = n.age || 0;
    var g = n.gain;
    if (g && !/\b(?:crypto|bitcoin|btc|ethereum|vda|nft)\b/.test(low) && !/\b(?:debt fund|property|house|flat|land|plot|intraday|f&o|futures|options|gold)\b/.test(low)) {
      var hold = /(\d+(?:\.\d+)?)\s*(years?|yrs?|saal|months?|mahin\w*|days?)\b/.exec(low), months = null;
      if (hold) months = parseFloat(hold[1]) * (/^(?:y|s)/.test(hold[2]) ? 12 : /^d/.test(hold[2]) ? 1 / 30 : 1);
      // RSUs, US or other foreign shares and unlisted shares: long-term only after 24 months, 12.5% on the whole gain
      // (no ₹1.25 lakh exemption) and slab rates if sooner, as foreign-shares-tax-calculator works it.
      var foreign = /\b(?:rsus?|foreign (?:shares?|stocks?|equit\w*|compan\w*)|overseas|abroad|international (?:shares?|stocks?)|nasdaq|nyse|unlisted|u\.?s\.? (?:listed |tech )?(?:shares?|stocks?|equit\w*|compan\w*|etfs?)|american (?:shares?|stocks?)|us-listed|listed (?:abroad|in the us|outside india))\b/.test(low);
      var line = foreign ? 24 : 12, yr = foreign ? "" : "(?:a |1 |one )?";
      var lt = /long[- ]?term|ltcg/.test(low) || (!foreign && /\b(?:more|over|after|above) (?:than )?(?:a |1 |one )?year/.test(low)) || (foreign && /\b(?:more|over|after|above) (?:than )?(?:2|two) years/.test(low)) || (months !== null && months > line);
      var st = /short[- ]?term|stcg/.test(low) || (!foreign && /\bwithin (?:a |1 |one )?year|\b(?:less|under) than (?:a |1 |one )?year/.test(low)) || (foreign && /\bwithin (?:a |1 |one |2 |two )?years?|\b(?:less|under) than (?:a |1 |one |2 |two )?years?/.test(low)) || (months !== null && months <= line);
      var kind = lt && !st ? "ltcg" : st && !lt ? "stcg" : "both";
      // What the gain adds to the year's tax (new regime, the site's engine): alone, and on top of the other income
      // named (salary, or slab income for business or "taxable"), else other income that just fills the basic exemption.
      var oi = n.other || n.salary || 0, sal = oi && !n.other && !n.business && !n.taxable;
      var b0 = { regime: "new", resident: resident, age: age }, bo = Object.assign({}, b0, oi ? (sal ? { salary: oi } : { other: oi }) : { other: TB.tax.slabsFor("new")[0].to });
      var add = function (b, k) { var o = {}; o[k] = (+b[k] || 0) + g; var w = TB.tax.compute(Object.assign({}, b, o)), w0 = TB.tax.compute(b); return { t: w.total - w0.total, lost: w.rebate < w0.rebate }; };
      var kL = foreign ? "ltcg112" : "ltcg112a", kS = foreign ? "other" : "stcg111a";
      var lo = add(bo, kL), so = add(bo, kS);
      var res0 = {
        kind: "gains-" + kind, gain: g, regime: "both", resident: resident, otherInc: oi, salaried: !!sal, foreign: foreign, months: line,
        ltcg: { alone: add(b0, kL).t, other: lo.t, lost: lo.lost }, stcg: { alone: add(b0, kS).t, other: so.t, lost: so.lost }
      };
      if (foreign) {
        var r112 = TB.tax.SPECIAL.filter(function (x) { return x.key === "ltcg112"; })[0].rate;
        return Object.assign(res0, {
          assume: ["A gain of " + inr(g) + " on foreign or unlisted shares (RSUs, US stocks). Long-term (held over 24 months): " + (r112 * 100) + "% on the whole gain, with no ₹1.25 lakh exemption (that is only for listed Indian shares and equity funds). Short-term (24 months or less): added to your income at your slab rates. Plus 4% cess. The cost of RSU shares is their value at vest, in rupees.",
            oi ? "“Alone” means no other income. “With other income” is what the gain adds to the tax on your " + inr(oi) + (sal ? " salary" : " of other income") + ", new regime." : "“Alone” means you have no other income, so the basic exemption (₹4 lakh) is first used up by the gain. “With other income” means your other income already fills it, which is the usual case."],
          link: "foreign-shares-tax-calculator/", fallbackLink: "all/"
        });
      }
      return Object.assign(res0, {
        assume: [(/\b(?:share|shares|stock|stocks|equity|mutual fund|mf|nifty|sip|etf|demat|ltcg|stcg)\b/.test(low) ? "" : "You didn’t say what the gain is on, so listed shares or an equity fund are assumed; property, gold and debt funds follow other rules, so check before relying on this. ") + "A listed-share or equity-fund gain of " + inr(g) + ". Long-term (held over 12 months): 12.5% above ₹1.25 lakh, tax-free below. Short-term: 20%. Plus 4% cess.",
          oi ? "“Alone” means no other income. “With other income” is what the gain adds to the tax on your " + inr(oi) + (sal ? " salary" : " of other income") + ", new regime." : "“Alone” means you have no other income, so the basic exemption (₹4 lakh) is first used up by the gain. “With other income” means your other income already fills it, which is the usual case."],
        link: "share-capital-gains-calculator/", fallbackLink: "all/"
      });
    }
    if (g && /\b(?:crypto|bitcoin|btc|ethereum|vda|nft)\b/.test(low)) {
      var c = TB.tax.compute({ regime: "new", resident: resident, vda: g });
      return { kind: "crypto", gain: g, total: c.total, regime: "new", resident: resident,
        assume: ["Crypto and other virtual digital assets: 30% flat on the gain with no deduction except cost, plus 4% cess; losses can’t be set off."], link: "crypto-tax-calculator/" };
    }
    if (/\b(?:rental|rent income|dividend|interest income|gift|lottery|agricultur\w*)\b/.test(low) && !/\b(?:salary|ctc|package|pension)\b/.test(low)) return null;
    var limitQ = /\b(?:tak|up ?to|upto|limit|free|exempt|nahi|nil|zero|below|under|upar|above|over|rental|rent income|rent received|dividend|interest|gift|lottery|agricultur\w*)\b/.test(low);
    var unroled = n.amounts.filter(function (a) { return !a.role; });
    var inc = n.salary || (unroled.length === 1 && !n.gain && !limitQ ? unroled[0].yearly : 0) || (n.amounts.length === 1 && !n.gain && !limitQ && !n.c80 && !n.d80 && !n.nps && !n.homeint && !n.eduint && !n.grat && !n.leaveenc ? n.amounts[0].yearly : 0);
    // Gratuity and leave encashment paid on leaving a job (assumed, from a private employer): tax-free up to the career
    // limits the gratuity and leave encashment calculators use (TB.leave.CAP); the rest is taxed as salary. The exact
    // tax-free part also depends on pay and years of service, so it can only be smaller: the calculators work it out.
    var lumps = [], lumpTax = 0, working = /\bstill (?:working|employed|in (?:the |my )?(?:job|service))\b|\bwhile (?:working|employed|in (?:the |my )?(?:job|service))\b|\bduring (?:service|employment|the job)\b/.test(low),
      govt = /\b(?:govt|government|sarkari)\b/.test(low);
    if (!limitQ || inc) [["grat", "gratuity", "gratuity-calculator/", "gratuity"], ["leaveenc", "leave encashment", "leave-encashment-calculator/", "leave"]].forEach(function (x) {
      var a = n[x[0]], cap = TB.leave && TB.leave.CAP[x[3]];
      if (!a || !cap) return;
      var free = working ? 0 : govt ? a : Math.min(a, cap);
      lumpTax += a - free;
      lumps.push({ name: x[1], link: x[2], amt: a, free: free });
      var Nm = x[1].charAt(0).toUpperCase() + x[1].slice(1);
      lumps.assume = (lumps.assume || []).concat(working ? Nm + " of " + inr(a) + " paid while you are still in the job: all of it is taxed as salary." :
        govt ? Nm + " of " + inr(a) + " from a government employer on leaving or retiring: all of it is tax-free." :
        Nm + " of " + inr(a) + " on leaving or retiring from a private employer: at most " + inr(cap) + " of it is tax-free over your career, the most the law allows; " +
        "the exact part depends on your pay and years of service and can be less (the " + x[1] + " calculator works it out). This sum takes off " + inr(free) + (a > free ? ", so " + inr(a - free) + " is taxed as salary." : ", so none of it is taxed.") +
        " Paid while still in the job, all of it is taxed; government staff pay none.");
    });
    if (!inc && !lumps.length) return null;
    var isOther = n.business || n.taxable;
    var ded = 0, used = [], d80note = "";
    // A section named without an amount ("18 lakh with 80c", "salary 18 lakh with 80c and 80d 25000") counts at its full limit.
    var FULL = { "80c": ["c80", "c80"], "80d": ["d80", "d80"], nps: ["nps", "nps1b"], "80ccd": ["nps", "nps1b"] }, full = [];
    (n.fullSec ? [n.fullSec] : []).concat((low.match(/\b80 ?[cd]\b/g) || []).map(function (x) { return x.replace(" ", ""); })).forEach(function (sec) {
      var f = FULL[sec];
      if (!f || n[f[0]] || new RegExp("\\b(?:without|no|not|bina|except|excluding) (?:any )?" + sec.replace("80", "80 ?") + "\\b").test(low)) return;
      n[f[0]] = TB.tax.L[f[1]]; full.push(sec.toUpperCase());
    });
    if (n.ded) { ded += n.ded; used.push("deductions of " + inr(n.ded)); }
    if (n.c80) { ded += Math.min(n.c80, TB.tax.L.c80); used.push("80C " + inr(Math.min(n.c80, TB.tax.L.c80))); }
    if (n.nps) { ded += Math.min(n.nps, TB.tax.L.nps1b); used.push("NPS " + inr(Math.min(n.nps, TB.tax.L.nps1b))); }
    if (n.d80) {
      var d80lo = TB.tax.L.d80, d80hi = TB.tax.L.d80Senior;
      var d80cap = age >= 60 ? d80hi : d80lo, parentsQ = /\bparents?\b|\bmother\b|\bfather\b|\bmaa\b|\bpapa\b/.test(low);
      if (parentsQ) d80cap += /\bsenior|\b(?:6\d|7\d|8\d) ?(?:years?|yrs?)\b/.test(low) ? d80hi : d80lo;
      ded += Math.min(n.d80, d80cap); used.push("80D " + inr(Math.min(n.d80, d80cap)));
      d80note = age ? "" : " No age was given, so the 80D limit for you and your family is taken as " + inr(d80lo) + " (" + inr(d80hi) + " from age 60" + (parentsQ ? "; parents have a separate limit, " + inr(d80lo) + " or " + inr(d80hi) + " if senior" : "") + ").";
    }
    if (n.homeint) { ded += Math.min(n.homeint, TB.tax.L.home24b); used.push("home-loan interest " + inr(Math.min(n.homeint, TB.tax.L.home24b))); }
    if (n.eduint) { ded += n.eduint; used.push("education-loan interest " + inr(n.eduint)); }
    var o = { resident: resident, age: age, dedOld: ded, dedNew: 0 };
    if (isOther) o.other = inc; else o.salary = inc;
    if (lumpTax) o.salary = (o.salary || 0) + lumpTax;
    var both = TB.tax.both(o);
    var assume = [];
    if (lumps.length) assume = lumps.assume.slice();
    if (!inc && lumps.length) assume.push(lumpTax ? "No other income named, so the taxable part is taxed as your only salary, with the standard deduction." : "No other income named.");
    else assume.push((isOther ? "Taxable income of " : "Salary of ") + inr(inc) + " a year" + (n.salaryRaw && n.salaryRaw.perMonth ? " (" + inr(n.salaryRaw.v) + " a month)" : "") +
      (isOther && !n.taxable ? ", treated as business or professional income: no standard deduction is taken off and no presumptive scheme is applied." : isOther ? ", already after deductions." : ", with the standard deduction (₹75,000 new regime, ₹50,000 old)."));
    assume.push((resident ? "Resident individual" : "Non-resident (no rebate)") + (age >= 80 ? ", age 80 or more" : age >= 60 ? ", age 60 or more" : ", under 60") + ", tax year 2026-27, 4% cess and surcharge included.");
    assume.push(used.length ? "Old regime also takes off what you named: " + used.join(", ") + "." + d80note : (isOther && !n.taxable ? "The old regime is shown with no deductions at all; add 80C, 80D and the rest in the calculator to see it at its best." : "The old regime is shown with only the standard deduction; add 80C, HRA and the rest in the calculator to see it at its best."));
    if (full.length) assume.push("You named " + full.join(" and ") + " without an amount, so " + (full.length > 1 ? "their" : "its") + " full limit is assumed.");
    var yr = /\b(20[12]\d)\s*[-\/]\s*(\d{2,4})\b/.exec(low);
    if (yr && !/^2026\s*[-\/]\s*(?:20)?27$/.test(yr[0].replace(/\s+/g, ""))) assume.push("You named " + yr[0] + ", but this sum uses the tax year 2026-27 rules.");
    if (n.rent || n.hra) assume.push("HRA isn’t included: it needs your basic pay and city; the calculator does it.");
    return { kind: isOther ? "income" : "salary", income: inc, regime: both.best, best: both.best, diff: both.diff,
      stated: n.stated || "", "new": both["new"], old: both.old, resident: resident, age: age, ded: ded, assume: assume,
      lumps: lumps.map(function (l) { return { name: l.name, link: l.link, amt: l.amt, free: l.free }; }),
      link: "old-vs-new/?salary=" + Math.round(inc + lumpTax), slabLink: "income-tax-slab-calculator/?inc=" + Math.round(inc + lumpTax) };
  }

  // ------------------------------------------------------------------ the answer

  var SMALL = /^(?:hi|hello|hey|namaste|namaskar|hii+|help|thanks|thank you|thankyou|ok|okay|dhanyavad|shukriya)\b[\s!.?]*$/;
  var MIN_QA = 3.2;   // a curated answer needs at least this score and enough of the question covered
  var MIN_BR = 2.2;

  // Words that may surround a lone figure ("15 lakh salary", "50k per month") without being a different question.
  var BAREW = {}; ("rs inr lakh lakhs lac lacs lpa crore crores cr k l thousand hazaar per a in for fy ay on my is the if i am have has earn earns earning earned salary income ctc package tax month monthly year yearly annum annual pm pa mine of what whats kitna kitni lagega hoga hai kya mera meri se ka ki ke me mein ho to toh get getting make making how much will do pay payable liability calculate and with").split(" ").forEach(function (w) { BAREW[w] = 1; });
  function bareFigure(low) {
    var s = low.replace(/(?:fy|ay|f\.y\.|a\.y\.)?\s*20[1-3]\d\s*[-\/]\s*\d{2,4}/g, " ").replace(/[₹,.\d]+/g, " ").replace(/[^a-z\s]/g, " ");
    return s.split(/\s+/).filter(Boolean).every(function (w) { return BAREW[w]; });
  }

  // Questions that the word-match scorer gets wrong in a known way go straight to the right curated answer.
  var YEARQ = /\b(?:(fy|ay|a\.y\.|f\.y\.|assessment year|financial year|tax year)\s*)?(20[12]\d)\s*[-\/]\s*(\d{2,4})\b/;
  var ROUTES = [
    [/\b(?:80d|mediclaim|health insurance|medical insurance)\b.*\b(?:limit|senior|parents?|kitna|how much|maximum|max)\b|\b(?:limit|senior|parents?|kitna|maximum|max)\b.*\b(?:80d|mediclaim|health insurance|medical insurance)\b/, "80d"],
    [/\b87a\b|\brebate\b/, "rebate"],
    [/\b(?:fd|fixed deposit|bank|deposit|savings)\b.*\btds\b|\btds\b.*\b(?:fd|fixed deposit|bank interest|deposit)\b/, "fd-tds", /\b(?:nri|nre|nro|senior|lottery|salary|rent|commission|freelanc|professional|property)\b/],
    [/\brent(?:al)? income\b|\bkiraye? (?:ki |se )?(?:income|aay|kamai)\b|\bincome from rent\b/, "rental", /\bhra\b|\bpay(?:ing)? rent\b/],
    [/\b(?:tax[- ]?free|tax[- ]?exempt|no tax|nil tax|zero tax)\b.*\b(?:up ?to|upto|till|tak)\b.*\d|\b(?:up ?to|upto)\b.*\d.*\btax[- ]?free\b/, "tax-free-12-lakh", /\b(?:hra|gratuity|leave|nps|epf|ppf|sukanya|gift|allowance|insurance|agri\w*|dividend|scss|interest|lta|bonus|perquisite|encash\w*|pension|donation|scholarship|capital|share|gain|crypto|property|gold)\b/],
    [/\bcess\b/, "cess", /\b(?:gst|property|cess on)\b/],
    [/\bgifts?\b.*\b(?:tax|rules?)\b|\bgift tax\b/, "gifts", /\b(?:employer|company|nri|parents?|crypto)\b/],
    [/\b(?:both|old and new|old & new)\b.*\bregimes?\b.*|\bregimes?\b.*\bboth\b/, "regime-switch", /\b(?:hra|80c|deduction|late|belated)\b/],
    [/\b(?:foreign|overseas|global|abroad) income\b|\bincome (?:from|earned) (?:abroad|overseas|outside india)\b/, "dtaa", /\b(?:nri|nre|nro|rnor)\b/],
    [/\bcar loan\b|\bvehicle loan\b|\bauto loan\b/, "car-loan"],
    [/\brefund\b.*\b(?:nahi|not|kyu|kyun|why|delay\w*|aaya|aya|received|stuck|pending|kab|status)\b|\b(?:nahi|not|kyu|kyun|why|delay\w*)\b.*\brefund\b/, "refund"],
    [/\bnps\b.*\b(?:deduction|kitna|limit|milta|benefit)\b|\b(?:deduction|kitna|limit)\b.*\bnps\b/, "nps-extra", /\b(?:new regime|employer|withdraw\w*|maturity|tax on|vatsalya|company)\b/]
  ];
  function route(low, nums, best) {
    if (best && best.exact) return null;
    var ym = YEARQ.exec(low);
    if (ym && /\b(?:slabs?|rates?)\b/.test(low) && !/\b(?:gst|tds|tcs|stamp|ltcg|stcg|capital|gains?)\b/.test(low) &&
      (/^(?:ay|a\.y\.|assessment year)$/.test(ym[1] || "") || +ym[2] !== 2026)) return qaPick("slabs-other-year");
    if (ym && !ym[1] || ym && /^(?:fy|f\.y\.|financial year|tax year)$/.test(ym[1])) {
      if (/\b(?:slabs?|rates?)\b/.test(low) && +ym[2] === 2026 && !/\b(?:gst|tds|tcs|stamp)\b/.test(low)) return qaPick("slabs");
    }
    for (var i = 0; i < ROUTES.length; i++) {
      var r = ROUTES[i];
      if (!r[0].test(low) || (r[2] && r[2].test(low))) continue;
      if (r[1] === "rebate") {
        if (/\b(?:nri|non[- ]?resident|abroad|marginal|relief|surcharge|section|cess)\b/.test(low)) continue;
        return qaPick(/\bold\b/.test(low) ? "rebate-old" : "tax-free-12-lakh");
      }
      var p = qaPick(r[1]);
      if (p) return p;
    }
    if (/\b(?:in ?hand|take ?home|inhand)\b/.test(low) && nums.amounts.length) return qaPick("take-home");
    return null;
  }
  function qaPick(id) {
    for (var i = 0; i < qaIx.docs.length; i++) if (qaIx.docs[i].item.id === id) return { d: qaIx.docs[i], s: 99, cover: 1, raw: 99, exact: true };
    return null;
  }

  var TAXISH = /tax|itr|incom|deduct|exempt|salar|hra|gst|tds|tcs|\bpan\b|refund|return|regime|slab|invest|loan|nps|ppf|elss|\b\d{2,3}[a-z]{1,4}\b|section|rent|gift|capital|gain|share|stock|fund|\bfd\b|deposit|pension|gratuity|bonus|ctc|nri|rebate|cess|filing|\bfile\b|notice|audit|crypto|bitcoin|property|insurance|gold|dividend|esop|rsu|epf|\bpf\b|lakh|crore|₹|\brs\b|bank|interest|payment|donat|business|freelanc|startup|msme|chit|aadhaar|\bform\b|deadline|due date|penalty|\bfee\b|house|home|flat|land|\bsold\b|child|parent|spouse|wife|husband|senior|saving|bachat|paisa|rupee|money|\bais\b|26as|\bhuf\b|trust|lottery|agri|foreign|abroad|dtaa|ltcg|stcg|\bvda\b|\bmf\b|\bsip\b|etf|demat|\blic\b|ulip|\bnsc\b|scss|sukanya|salary|ask|help|what can/;
  function haveTool(s) { ready(); return !!TLSLUG[s]; }

  function answer(text) {
    ready();
    text = String(text == null ? "" : text).replace(/\s+/g, " ").trim().slice(0, 300);
    text = text.replace(/\btaxx+\b|\btxa\b|\btaxe\b/gi, "tax").replace(/\brebat\b/gi, "rebate");
    var res = { text: text, intent: "none", tokens: [], qa: null, breaks: [], tools: [], nums: null, tax: null, followups: [], handoff: "" };
    if (text.length < 2) { res.intent = "empty"; return res; }
    var low = text.toLowerCase();
    if (SMALL.test(low)) { res.intent = "smalltalk"; res.qa = { id: "what-is-this", score: 99, cover: 1, sure: true }; res.followups = DATA.chips.slice(0, 3); return res; }

    var nums = extract(text);
    res.nums = nums;
    var extra = [];
    if (nums.age >= 60) extra.push("senior", "citizen");
    var q = queryTerms(text, extra);
    res.tokens = q.toks;

    // curated answers: BM25 plus how much of the question they cover
    var qaHits = bm25(qaIx, q.qw), total = 0;
    var content = q.toks.filter(function (t) { return !/^[\d.]+$/.test(t); }), unknown = content.filter(function (t) { return !vocab[t]; });
    q.toks.forEach(function (t) { if (vocab[t]) total += idf(qaIx, t); });
    var best = null;
    qaHits.slice(0, 6).forEach(function (h) {
      var d = qaIx.docs[h.i], cov = 0;
      q.toks.forEach(function (t) { if (d.keys[t]) cov += idf(qaIx, t); });
      var cover = total ? cov / total : 0, norm = terms(text).map(fix).join(" "), exact = d.qtext.indexOf(norm) >= 0;
      var s = h.score * (0.5 + cover);
      if (exact) s += 20;
      if (!best || s > best.s) best = { d: d, s: s, cover: cover, raw: h.score, exact: exact };
    });
    var routed = route(low, nums, best);
    if (routed) best = routed;
    var bare = nums.amounts.length >= 1 && bareFigure(low) && !/\b(?:in|take) ?home\b|\bin hand\b|\binhand\b/.test(low);
    var regimeQ = nums.amounts.length && /\bwhich regime\b|\bregime (?:is )?(?:better|best|cheaper)\b|\b(?:old|new) regime (?:is )?(?:better|best|cheaper)\b|\bold or new\b|\bold vs new\b|\bnew vs old\b|\bold regime\b|\bnew regime\b/.test(low) && (nums.salary || nums.amounts.length >= 1);
    var numeric = (bare || regimeQ || nums.fullSec || TRIGGER.test(" " + low + " ") || (nums.gain && /\btax\b/.test(low)) || (nums.salary && /\btax(?:able)?\b/.test(low) && !/\b(?:free|exempt|up ?to|upto|tak|nahi|limit)\b/.test(low))) && (nums.salary || nums.gain || nums.amounts.length);
    if (numeric) {
      var t = taxFor(nums, text);
      if (t) { res.tax = t; res.intent = "tax-calc"; if ((bare || nums.fullSec) && !routed) best = null; }
    }
    if (numeric && bare && best && best.exact && /\b(?:limit|free|exempt|nil|upto|up ?to)\b/.test(low)) numeric = false;
    var lost = content.length > 0 && unknown.length / content.length >= 0.5 && res.intent !== "tax-calc";
    if (lost && !routed) best = null;
    if (best && (best.exact || (best.raw >= MIN_QA && best.cover >= 0.45))) {
      res.qa = { id: best.d.item.id, score: Math.round(best.s * 100) / 100, cover: Math.round(best.cover * 100) / 100, sure: true };
      if (res.intent !== "tax-calc") res.intent = "qa";
    } else if (best && best.raw >= MIN_QA * 0.7) {
      res.qa = { id: best.d.item.id, score: Math.round(best.s * 100) / 100, cover: Math.round(best.cover * 100) / 100, sure: false };
    }

    // breaks, then calculators
    var seen = {}, brHits = bm25(brIx, q.qw), top = brHits.length ? brHits[0].score : 0;
    var BROAD = { tax: 1, incom: 1, india: 1, indian: 1, question: 1, ask: 1, rule: 1, info: 1, information: 1, query: 1 };
    var broad = content.length > 0 && content.every(function (t) { return BROAD[t]; }) && res.intent !== "tax-calc" && !(res.qa && res.qa.sure);
    if (lost || broad) { brHits = []; top = 0; }
    if (res.intent === "tax-calc") {
      var pick = { salary: ["choose-the-cheaper-regime", "rebate-87a-new-regime", "standard-deduction"], income: ["choose-the-cheaper-regime", "rebate-87a-new-regime"],
        "gains-ltcg": ["ltcg-exemption-on-shares", "long-term-holding-periods"], "gains-stcg": ["long-term-holding-periods", "ltcg-exemption-on-shares"],
        "gains-both": ["ltcg-exemption-on-shares", "long-term-holding-periods"], crypto: [] }[res.tax.kind] || [];
      if (res.tax.foreign) pick = ["long-term-holding-periods"];
      if (res.tax.age >= 60) pick = ["higher-basic-exemption-for-seniors"].concat(pick);
      pick.forEach(function (s) { if (BYSLUG[s] && !seen[s]) { seen[s] = 1; res.breaks.push({ slug: s, score: 0, via: "tax" }); } });
      brHits = [];
    }
    if (res.qa && res.qa.sure) {
      QA.filter(function (x) { return x.id === res.qa.id; })[0].br.forEach(function (s) {
        if (BYSLUG[s] && !seen[s]) { seen[s] = 1; res.breaks.push({ slug: s, score: 0, via: "qa" }); }
      });
    }
    brHits.forEach(function (h) {
      var b = brIx.docs[h.i].item;
      if (seen[b.s] || res.breaks.length >= 5) return;
      if (h.score < MIN_BR || h.score < top * 0.45) return;
      if (b.e && h.score < top * 0.9) return;
      seen[b.s] = 1;
      res.breaks.push({ slug: b.s, score: Math.round(h.score * 100) / 100, via: "search" });
    });
    var tlSeen = {};
    if (res.qa && res.qa.sure) {
      QA.filter(function (x) { return x.id === res.qa.id; })[0].tl.forEach(function (s) {
        if (haveTool(s) && !tlSeen[s]) { tlSeen[s] = 1; res.tools.push({ slug: s, score: 0 }); }
      });
    }
    var tlHits = (lost || broad) ? [] : bm25(tlIx, q.qw), ttop = tlHits.length ? tlHits[0].score : 0;
    tlHits.forEach(function (h) {
      var t = tlIx.docs[h.i].item;
      if (tlSeen[t.s] || res.tools.length >= 3 || h.score < 2.6 || h.score < ttop * 0.5) return;
      tlSeen[t.s] = 1;
      res.tools.push({ slug: t.s, score: Math.round(h.score * 100) / 100 });
    });
    if (res.tax && res.intent === "tax-calc") {
      var want = res.tax.kind === "salary" || res.tax.kind === "income" ? ["old-vs-new", "income-tax-slab-calculator"] : res.tax.link ? [res.tax.link.split("/")[0]] : [];
      want.concat(res.tax.kind === "salary" ? ["salary-simulator"] : [], (res.tax.lumps || []).map(function (l) { return l.link.replace("/", ""); })).forEach(function (s) {
        if (haveTool(s) && !tlSeen[s]) { tlSeen[s] = 1; res.tools.unshift({ slug: s, score: 0 }); }
      });
    }

    if (res.intent === "none") {
      if (res.breaks.length || res.tools.length) res.intent = "closest";
    }
    if ((lost || broad) && !res.breaks.length) res.tools = [];
    if (broad) { res.intent = "broad"; res.breaks = []; res.tools = []; }
    if (res.intent === "closest" && !res.breaks.length && !res.tools.length) res.intent = "none";
    // a question with no tax or money word in it (who is the prime minister, how to lose weight) gets no "closest" cards
    if (!(res.qa && res.qa.sure) && res.intent !== "tax-calc" && !TAXISH.test(low)) { res.qa = null; res.breaks = []; res.tools = []; res.intent = "none"; }
    res.followups = followups(res);
    res.handoff = prompt(text, res);
    return res;
  }

  function followups(res) {
    var out = [], used = {};
    if (res.qa) used[res.qa.id] = 1;
    var cat = null;
    if (res.qa) QA.forEach(function (x) { if (x.id === res.qa.id) cat = x.c; });
    if (!cat && res.breaks.length) {
      // the category of the first curated answer that links the top break
      QA.forEach(function (x) { if (!cat && x.br.indexOf(res.breaks[0].slug) >= 0) cat = x.c; });
    }
    var pool = QA.filter(function (x) { return x.c === cat && !used[x.id]; });
    var i0 = 0;
    if (res.qa) QA.forEach(function (x) { if (x.id === res.qa.id) i0 = pool.findIndex(function (p) { return QA.indexOf(p) > QA.indexOf(x); }); });
    if (i0 < 0) i0 = 0;
    for (var k = 0; k < pool.length && out.length < 3; k++) out.push(pool[(i0 + k) % pool.length].id);
    DATA.chips.forEach(function (c) { if (out.length < 3 && !used[c] && out.indexOf(c) < 0) out.push(c); });
    return out;
  }

  // The text sent to Claude or ChatGPT, with the question and what was found.
  function prompt(text, res) {
    var p = "I have a question about income tax in India for tax year 2026-27: “" + text + "”. " +
      "Read " + TB.site + "/breaks.md first. It lists every income-tax break with its section in the 1961 and 2025 Acts, who it is for, " +
      "what it is worth, its deadline and a .md link for its steps. Use those pages to answer, say which ones you used, and say what you would " +
      "need to know about me to be sure. If I haven’t given a figure you need, ask me for it before you answer. ";
    if (res && res.tax && res.tax.kind === "salary") p += "For reference, a quick sum for a resident salaried person on " + inr(res.tax.income) + " a year gave " + inr(res.tax["new"].total) + " in the new regime and " + inr(res.tax.old.total) + " in the old with only the standard deduction. ";
    return p + "Information, not advice.";
  }

  TB.ask = {
    data: DATA, answer: answer, extract: extract, normalise: clean, terms: terms, prompt: prompt, taxFor: taxFor,
    qa: function (id) { for (var i = 0; i < QA.length; i++) if (QA[i].id === id) return QA[i]; return null; },
    brk: function (slug) { ready(); return BYSLUG[slug] || null; },
    tool: function (slug) { ready(); return TLSLUG[slug] || null; },
    toolsReady: toolsReady,
    warm: ready
  };
})();

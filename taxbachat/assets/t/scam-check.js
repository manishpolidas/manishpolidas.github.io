/* Tax message scam checker: looks for common scam signs in a pasted message, offline. The official sites and the
   signs' weights and words come from tools/scam_check.py through TB.T.data(). No network calls; the message is not
   saved (data-nosave) and only escaped host names from it are shown back. */
(function () {
  var T = TB.T, D = T.data(), OFF = D.official, W = {}, SAY = {};
  D.signs.forEach(function (s) { W[s.k] = s.w; SAY[s.k] = s.say; });
  var esc = TB.esc;

  var SHORT = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "cutt.ly", "rb.gy", "ow.ly", "shorturl.at", "tiny.cc",
    "rebrand.ly", "s.id", "t.ly", "bitly.ws", "v.gd", "shrtco.de", "wa.link", "surl.li"];
  var FREEMAIL = /@(gmail|googlemail|yahoo|ymail|rediffmail|outlook|hotmail|live|aol|proton(mail)?|icloud|zoho|gmx|mail)\.[a-z.]+$/i;
  // Words that make a host look like a tax site.
  var TAXY = /(income-?tax|incometx|itr|itd|tax-?refund|refund|e-?filing|efiling|tds|pan-?card|nsdl|protean|traces|gst|cbdt|aaykar)/i;
  var RX = {
    apk: /\.apk\b|install (the |this |our )?app|download (the |this |our )?app|app link|play ?store link/i,
    otp: /\botp\b|one[ -]time password|\bcvv\b|\bm?pin\b|password|net ?banking (id|login)|card number/i,
    upi: /upi (pin|id|request|collect)|collect request|approve (the )?(request|payment)|scan (the )?qr|qr code|enter (your )?pin to receive/i,
    remote: /anydesk|teamviewer|quick ?support|screen ?shar|rustdesk|airdroid/i,
    paypriv: /gift ?card|google play card|amazon pay card|bitcoin|crypto|usdt|wallet|pay (to|into|in) (this|the following|below) (account|number|upi)|personal account/i,
    bank: /(update|verify|confirm|validate|submit|re-?enter|share|send)\b.{0,40}\b(bank|account|a\/c|ifsc|card|kyc)|(bank|account|a\/c|kyc) (details|number|no\.?)\b.{0,30}\b(update|verify|confirm|link|click)/i,
    refund: /refund.{0,80}(click|verify|validate|claim|link|update|tap|approved|sanctioned|pending|credited|ready)|(click|tap).{0,40}refund/i,
    urgent: /within \d+ ?(hours?|hrs?|minutes?|mins?)|\btoday\b|immediately|urgent|last (chance|warning|reminder)|arrest|police|legal action|will be (blocked|suspended|frozen|deactivated|cancell?ed|seized)|account (blocked|suspended|frozen)|warrant|act now|final notice/i,
    ids: /(send|share|reply|whatsapp|provide|forward)\b.{0,30}\b(pan|aadhaa?r|date of birth|dob)\b/i,
    dear: /^\s*(dear (customer|taxpayer|tax payer|user|sir|madam|sir\/madam|account holder|valued)|hello (customer|user))/i
  };

  function hostOf(u) {
    var s = u.replace(/^[a-z][a-z0-9+.-]*:\/\//i, ""), cut = s.search(/[\/?#]/);
    var auth = cut < 0 ? s : s.slice(0, cut), trick = false;
    if (auth.indexOf("@") >= 0) { trick = true; auth = auth.slice(auth.lastIndexOf("@") + 1); }
    auth = auth.replace(/:\d+$/, "").replace(/\.+$/, "").toLowerCase();
    if (/^\d{1,3}(\.\d{1,3}){3}$/.test(auth) || /(^|\.)xn--/.test(auth)) trick = true;
    return { host: auth, trick: trick };
  }
  function official(h) {
    return OFF.some(function (d) { return h === d || h.slice(-(d.length + 1)) === "." + d; });
  }
  var TLD = /^(?:[a-z0-9-]+\.)+(?:in|com|net|org|co|info|xyz|top|online|site|live|link|club|app|me|ly|gl|at|id|li|ws|de|cc|io|biz|ru|cn|tk|ml|ga|cf|gq|pw|icu|vip|shop|click)(?:[\/?#:].*)?$/i;
  function links(text) {
    var out = [], seen = {};
    text.split(/[\s<>"'()\[\]]+/).forEach(function (tok) {
      tok = tok.replace(/[.,;:!?]+$/, "");
      if (!tok) return;
      var isUrl = /^(?:https?|hxxps?):\/\//i.test(tok) || /^www\./i.test(tok);
      if (!isUrl) {
        if (tok.indexOf("@") >= 0) return;   // an email address, not a link
        if (!TLD.test(tok) || /^\d+(\.\d+)+$/.test(tok) && !/^\d{1,3}(\.\d{1,3}){3}$/.test(tok)) return;
      }
      var h = hostOf(tok);
      if (!h.host || h.host.indexOf(".") < 0 || seen[h.host + h.trick]) return;
      seen[h.host + h.trick] = 1;
      out.push(h);
    });
    return out;
  }

  var cfg = {
    calc: function (v) {
      var msg = String(v.msg || ""), from = String(v.from || "").trim(), chan = v.chan || "sms";
      if (!msg.trim()) return { empty: true, emptySub: "Enter or paste the message to check it." };
      var hit = {}, L = links(msg), off = [], other = [];
      Object.keys(RX).forEach(function (k) { if (RX[k].test(msg)) hit[k] = 1; });
      L.forEach(function (l) {
        var isOff = official(l.host) && !l.trick;
        if (l.trick) hit.trick = 1;
        if (isOff) { off.push(l.host); return; }
        other.push(l.host);
        if (SHORT.indexOf(l.host) >= 0) hit.short = 1;
        else if (TAXY.test(l.host)) hit.fakehost = 1;
        else hit.otherlink = 1;
      });
      if (from) {
        var digits = from.replace(/[^\d]/g, "");
        if (/@/.test(from)) { if (FREEMAIL.test(from)) hit.freemail = 1; }
        else if (/^(\+?91)?[6-9]\d{9}$/.test(digits) || (digits.length >= 10 && /^\+?\d[\d\s-]+$/.test(from))) hit.mobile = 1;
      }
      if (hit.fakehost || hit.short || hit.trick) delete hit.otherlink;
      var keys = Object.keys(hit), score = 0, strong = 0;
      keys.forEach(function (k) { score += W[k] || 0; if ((W[k] || 0) >= 4) strong++; });
      keys.sort(function (a, b) { return (W[b] || 0) - (W[a] || 0); });
      var level = strong || score >= 5 ? 2 : score >= 2 ? 1 : 0;
      var o = { n: { score: score, level: level, links: L.length, official: off.length, other: other.length, signs: keys.length } };
      keys.forEach(function (k) { o.n[k] = 1; });
      o.rows = [["Signs of a scam found", String(keys.length)], ["Links", String(L.length)],
        ["Links to official sites we know", String(off.length)]];
      if (level === 2) {
        o.verdict = "This looks like a <em>scam</em>";
        o.sub = "It has " + (strong ? "a sign" + (strong > 1 ? "s" : "") + " that genuine tax messages do not have" : "several signs of a scam") + ". Do not tap the link, reply or pay.";
      } else if (level === 1) {
        o.verdict = "<em>Suspicious</em>: treat it with care";
        o.sub = "It has some signs of a scam. Do not use the link; log in to the e-filing portal yourself to check.";
      } else {
        o.verdict = "No common scam signs found";
        o.sub = "That does not prove it is genuine. Check it by logging in to the e-filing portal yourself, not through the message.";
      }
      var h = "";
      if (keys.length) h += '<p><b>What we found</b></p><ul class="sc-l">' + keys.map(function (k) { return "<li>" + SAY[k] + "</li>"; }).join("") + "</ul>";
      if (L.length) {
        h += '<p><b>Links in the message</b> (the site each one really goes to)</p><ul class="sc-l">' + L.map(function (l) {
          var ok = official(l.host) && !l.trick;
          return '<li><span class="sc-h">' + esc(l.host) + "</span>: " + (ok ? "an official site we know of. Even so, type the address yourself rather than tap it."
            : SHORT.indexOf(l.host) >= 0 ? "a link shortener; the real site is hidden."
            : l.trick ? "the address is disguised." : "not an official site we know of.") + "</li>";
        }).join("") + "</ul>";
      }
      h += '<p><b>What to do</b></p><ul class="sc-l"><li>Do not tap the link, reply, call a number in the message or install anything.</li>' +
        '<li>Log in at <b>incometax.gov.in</b> by typing the address, and look under Pending Actions and e-Proceedings.</li>' +
        '<li>A notice? Check its DIN with <a href="' + D.auth + '" rel="noopener">Authenticate notice/order issued by ITD</a>.</li>' +
        (level ? "<li>If you already paid or shared details, call your bank now and report it on cybercrime.gov.in or helpline 1930 (see below).</li>" : "") + "</ul>";
      o.html = h;
      o.notes = ["This is a check of the words and links only. It cannot prove a message is genuine, and a new kind of scam can pass it."];
      if (off.length && level) o.notes.push("A message can mix a real link with a fake one, so a link to an official site does not make it genuine.");
      if (chan === "call") o.notes.push("The department does not ask for OTPs, PINs or payment over the phone.");
      if (from && !/@/.test(from) && !hit.mobile && chan !== "call") o.notes.push("Sender names on SMS and email can be faked, so an official-looking sender is not proof.");
      return o;
    }
  };
  TB.calc["tax-message-scam-checker"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "tax-message-scam-checker") TB.tool(cfg);
})();

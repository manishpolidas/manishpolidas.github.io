/* TaxBachat: the parts of site.js not needed to show a page (seo-perf PX9). Loaded by TB.extra() in site.js on first
   use of the menu, the look picker or the theme switch, or once the page is idle: the look and theme actions, the
   save-refused notice, the "Available offline" note, the "Install app" button and drawing the share card. */
(function () {
  var TB = window.TB, C = TB && TB._xc;
  if (!C || TB.x) return;
  var root = C.root;
  TB.setTheme = function (t) {
    root.setAttribute("data-theme", t);
    try { localStorage.setItem("tb-theme", t); } catch (e) { TB.fullNotice(e); }
    C.paintTheme();
  };
  TB.setSkin = function (k) {
    if (C.skins.indexOf(k) < 0) k = "classic";
    if (k === "classic") root.removeAttribute("data-skin"); else { C.skinCss(k); root.setAttribute("data-skin", k); }
    C.mem(k);
    try {
      if (k === "classic") localStorage.removeItem("tb-skin"); else localStorage.setItem("tb-skin", k);
    } catch (e) { TB.fullNotice(e); }
    C.paintSkin();
  };
  // One small, non-blocking notice (used when the browser refuses to save).
  TB.notice = function (msg) {
    if (document.getElementById("tb-notice") || !document.body) return;
    var n = document.createElement("div");
    n.id = "tb-notice"; n.setAttribute("role", "status");
    n.style.cssText = "position:fixed;left:12px;bottom:12px;max-width:min(92vw,360px);z-index:60;padding:8px 12px;font-size:.85rem;line-height:1.4;background:var(--face);color:var(--ink);border:1px solid var(--rule);border-radius:6px;box-shadow:0 2px 8px rgba(0,0,0,.2)";
    n.textContent = msg + " ";
    var b = document.createElement("button");
    b.type = "button"; b.textContent = "Dismiss"; b.style.cssText = "margin-left:6px;font:inherit;cursor:pointer;background:none;border:0;color:inherit;text-decoration:underline";
    b.onclick = function () { if (n.parentNode) n.parentNode.removeChild(n); };
    n.appendChild(b); document.body.appendChild(n);
  };
  TB.fullNotice = function (e) {
    TB.notice(TB.whyNoSave(e) === "full" ? "Your browser storage is full: changes on this page won't be saved."
      : "This browser can't save anything here (storage is switched off or blocked), so changes on this page won't be saved.");
  };
  // ---- Share card (site.js keeps TB.card(o), CARD.sizes, CARD.regimeName, CARD.text and CARD.saving): drawing it,
  // the preview with its buttons, and the dialog. Drawn in the site's light colours whatever theme is on.
  var CARD = TB.card;
  var CK = { bg: "#E4E6E9", face: "#F4F5F6", ink: "#000000", muted: "#585D65", rule: "#C3C8CE", acc: "#FF4A00", accText: "#C93A00", green: "#0B7A3E" };
  var FONT = "Barlow, Arial, system-ui, sans-serif";
  function cardWrap(ctx, text, max, maxLines) {
    var words = String(text).split(/\s+/), out = [], cur = "";
    words.forEach(function (w) {
      var t = cur ? cur + " " + w : w;
      if (cur && ctx.measureText(t).width > max) { out.push(cur); cur = w; } else cur = t;
    });
    if (cur) out.push(cur);
    if (maxLines && out.length > maxLines) { out = out.slice(0, maxLines); out[maxLines - 1] = out[maxLines - 1].replace(/[\s.,;:]*$/, "") + "…"; }
    return out;
  }
  CARD.draw = function (o, size) {
    o = o || {};
    var d = CARD.sizes[size] || CARD.sizes.sq, W = d[0], H = d[1], wide = W > H;
    var c = document.createElement("canvas");
    c.width = W; c.height = H;
    var x = c.getContext("2d");
    var pad = wide ? 56 : 72, s = wide ? 0.62 : 1, y;
    x.fillStyle = CK.bg; x.fillRect(0, 0, W, H);
    x.fillStyle = CK.face; x.fillRect(pad / 2, pad / 2, W - pad, H - pad);
    x.strokeStyle = CK.rule; x.lineWidth = 2; x.strokeRect(pad / 2, pad / 2, W - pad, H - pad);
    x.fillStyle = CK.acc; x.fillRect(pad / 2, pad / 2, W - pad, wide ? 7 : 10);
    var L = pad + (wide ? 10 : 20), R = W - L, mw = R - L;
    x.textBaseline = "alphabetic"; x.textAlign = "left";
    // Wordmark, and the regime chip when there is one
    y = pad / 2 + (wide ? 70 : 100);
    x.fillStyle = CK.acc; x.fillRect(L, y - 34 * s - 8, 20 * s + 6, 20 * s + 6);
    x.fillStyle = CK.ink; x.font = "700 " + Math.round(50 * s) + "px " + FONT;
    x.fillText("TaxBachat", L + 36 * s + 10, y - 8);
    var chip = CARD.regimeName(o.regime);
    if (chip) {
      x.font = "600 " + Math.round(34 * s) + "px " + FONT;
      var cw = x.measureText(chip).width + 44 * s, ch = 58 * s;
      x.fillStyle = CK.ink; x.fillRect(R - cw, y - ch + 6, cw, ch);
      x.fillStyle = "#FFFFFF"; x.textAlign = "center"; x.fillText(chip, R - cw / 2, y - ch / 2 + 6 + 12 * s); x.textAlign = "left";
    }
    y += wide ? 56 : 92;
    if (o.title) {
      x.fillStyle = CK.ink; x.font = "600 " + Math.round(56 * s) + "px " + FONT;
      cardWrap(x, o.title, mw, 2).forEach(function (t) { x.fillText(t, L, y); y += 66 * s; });
    }
    // The big figure shrinks to fit the width.
    if (o.big) {
      var fs = wide ? 150 : 210, big = String(o.big);
      for (; fs > 40; fs -= 6) { x.font = "700 " + fs + "px " + FONT; if (x.measureText(big).width <= mw) break; }
      y += fs * 0.86 + (wide ? 2 : 10);
      x.fillStyle = CK.accText; x.fillText(big, L, y);
      y += wide ? 14 : 22;
    }
    if (o.sub) {
      x.fillStyle = CK.ink; x.font = "400 " + Math.round(42 * s) + "px " + FONT;
      y += 46 * s;
      cardWrap(x, o.sub, mw, 2).forEach(function (t) { x.fillText(t, L, y); y += 54 * s; });
    }
    var lines = (o.lines || []).filter(Boolean).slice(0, wide ? 2 : 5);
    if (lines.length) {
      y += wide ? 8 : 26;
      x.font = "400 " + Math.round(36 * s) + "px " + FONT;
      lines.forEach(function (t) {
        x.fillStyle = CK.green; x.fillRect(L, y - 20 * s, 14 * s, 14 * s);
        x.fillStyle = CK.ink;
        cardWrap(x, t, mw - 40 * s, 1).forEach(function (u) { x.fillText(u, L + 34 * s, y); });
        y += 56 * s;
      });
    }
    var fy = H - pad / 2 - (wide ? 34 : 52);
    x.fillStyle = CK.rule; x.fillRect(L, fy - (wide ? 34 : 50), mw, 2);
    x.fillStyle = CK.ink; x.font = "600 " + Math.round(34 * s) + "px " + FONT;
    x.fillText(String(TB.site).replace(/^https?:\/\//, "") + "/", L, fy);
    x.fillStyle = CK.muted; x.font = "400 " + Math.round(28 * s) + "px " + FONT; x.textAlign = "right";
    x.fillText("Free. Runs in your browser.", R, fy);
    x.textAlign = "left";
    return c;
  };
  CARD.mount = function (el, o) {
    var size = "sq", cv = null;
    el.innerHTML = '<div class="eg-cardw"><div class="seg eg-sz" role="group" aria-label="Card shape"><button type="button" data-sz="sq" aria-pressed="true">Square, 1080 × 1080</button>' +
      '<button type="button" data-sz="wide" aria-pressed="false">Wide, 1200 × 630</button></div>' +
      '<div class="eg-prev"></div><div class="acts2"><button type="button" class="btn" data-eg="share">Download PNG</button></div>' +
      '<p class="tacts"><button type="button" class="lnk" data-eg="wa">Copy text for WhatsApp</button>' +
      '<button type="button" class="lnk" data-eg="li">Copy text for LinkedIn</button><button type="button" class="lnk" data-eg="x">Copy text for X</button></p>' +
      '<p class="small">The card shows only what is written on it. It is made in your browser and is not uploaded.</p></div>';
    var prev = el.querySelector(".eg-prev"), share = el.querySelector('[data-eg="share"]');
    var canShare = function (f) { try { return !!(navigator.canShare && navigator.share && navigator.canShare({ files: [f] })); } catch (e) { return false; } };
    function paint() {
      cv = CARD.draw(o, size);
      cv.className = "eg-cv"; cv.setAttribute("role", "img");
      cv.setAttribute("aria-label", "Share card: " + [o.title, o.big, o.sub].filter(Boolean).join(" "));
      prev.innerHTML = ""; prev.appendChild(cv);
      var f = null;
      try { f = new File([new Blob([""], { type: "image/png" })], "x.png", { type: "image/png" }); } catch (e) {}
      share.textContent = f && canShare(f) ? "Share" : "Download PNG";
    }
    function blob(cb) { if (cv.toBlob) cv.toBlob(cb, "image/png"); else cb(null); }
    function file() { return "taxbachat-card-" + size + ".png"; }
    function save() {
      blob(function (b) {
        var a = document.createElement("a");
        a.download = file();
        a.href = b ? URL.createObjectURL(b) : cv.toDataURL("image/png");
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { if (b) URL.revokeObjectURL(a.href); }, 5000);
      });
    }
    paint();
    if (document.fonts && document.fonts.load) {
      Promise.all([document.fonts.load("700 60px Barlow"), document.fonts.load("600 60px Barlow"), document.fonts.load("400 60px Barlow")]).then(paint, function () {});
    }
    el.addEventListener("click", function (e) {
      var b = e.target.closest("button");
      if (!b || !el.contains(b)) return;
      if (b.hasAttribute("data-sz")) {
        size = b.getAttribute("data-sz");
        el.querySelectorAll("[data-sz]").forEach(function (z) { z.setAttribute("aria-pressed", z === b); });
        paint();
      } else if (b.getAttribute("data-eg") === "share") {
        blob(function (bl) {
          var f = bl && new File([bl], file(), { type: "image/png" });
          if (f && canShare(f)) navigator.share({ files: [f], text: CARD.text(o, "wa"), title: "TaxBachat" }).catch(function () {});
          else save();
        });
      } else if (b.hasAttribute("data-eg")) TB.copyText(CARD.text(o, b.getAttribute("data-eg")), b);
    });
    return { redraw: paint, set: function (n) { o = n; paint(); }, canvas: function () { return cv; } };
  };
  CARD.open = function (o) {
    var old = document.getElementById("eg-modal");
    if (old) old.remove();
    var from = document.activeElement;
    var m = document.createElement("div");
    m.id = "eg-modal"; m.className = "eg-modal"; m.setAttribute("role", "dialog"); m.setAttribute("aria-modal", "true"); m.setAttribute("aria-label", "Share card");
    m.innerHTML = '<div class="eg-box"><p class="eg-top"><b>Your share card</b><button type="button" class="lnk" data-eg="close">Close</button></p><div class="eg-host"></div></div>';
    document.body.appendChild(m);
    var api = CARD.mount(m.querySelector(".eg-host"), o);
    var inert = [];
    Array.prototype.forEach.call(document.body.children, function (n) { if (n !== m) { n.inert = true; n.setAttribute("aria-hidden", "true"); inert.push(n); } });
    var key = function (e) {
      if (e.key === "Escape") return close();
      if (e.key !== "Tab") return;
      var f = Array.prototype.filter.call(m.querySelectorAll("button,a[href],input,select,textarea,[tabindex]"), function (x) { return !x.disabled && x.tabIndex >= 0 && x.offsetParent !== null; });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (!m.contains(document.activeElement)) { e.preventDefault(); first.focus(); }
      else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    };
    var close = function () { inert.forEach(function (n) { n.inert = false; n.removeAttribute("aria-hidden"); }); m.remove(); document.removeEventListener("keydown", key); if (from && from.focus) from.focus(); };
    document.addEventListener("keydown", key);
    m.addEventListener("click", function (e) { if (e.target === m || e.target.closest('[data-eg="close"]')) close(); });
    var f = m.querySelector("button[data-sz]"); if (f) f.focus();
    return api;
  };
  TB._xready({
    // the look picker's radios (header menu and the dashboard's list) show the look in use
    tick: function (k) {
      document.querySelectorAll('input[name^="tb-look"]').forEach(function (r) { r.checked = r.value === k; });
    },
    offlineNote: function () {
      var f = document.querySelector("footer .tb-priv");
      if (!f || document.getElementById("tb-offline")) return;
      var n = document.createElement("span"); n.id = "tb-offline"; n.className = "tb-off";
      n.innerHTML = ' <span aria-hidden="true">&middot;</span> Available offline: this page is saved on this device. <a href="' + TB.base + 'offline/">About offline use</a>';
      f.appendChild(n);
    },
    installButton: function () {
      var f = document.querySelector("footer .tb-priv");
      if (!f || !TB.pwa.prompt || document.getElementById("tb-install")) return;
      var b = document.createElement("button"); b.type = "button"; b.id = "tb-install"; b.className = "btn ghost small tb-inst";
      b.textContent = "Install app";
      b.addEventListener("click", function () {
        var e = TB.pwa.prompt; if (!e) return; TB.pwa.prompt = null; b.hidden = true; e.prompt();
      });
      f.parentNode.insertBefore(b, f.nextSibling);
    }
  });
})();

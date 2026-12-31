// "Use it like an app" on the page How it works: the install button where the browser offers it, else the steps for this browser, what then works, and how to remove it. Nothing here opens by itself. The plain words for every browser stand in _src/build.mjs. way() is a plain function, checked by _src/test-share.mjs.
// Read on 31 December 2026: the browser data of MDN (which version can do what) and the help pages of the browsers (the steps). An unknown browser gets general words, never a guess.

/** n: {ua, brands: [names], brave, touch: number of fingers}. -> {on: "android" | "ios" | "windows" | "mac" | "chromeos" | "linux" | "", b: the browser or "", v: its version} */
export function who({ ua = "", brands = [], brave = false, touch = 0 }) {
  const on = /Android/.test(ua) ? "android" : /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && touch > 1) ? "ios" : /Windows/.test(ua) ? "windows" : /CrOS/.test(ua) ? "chromeos" : /Macintosh/.test(ua) ? "mac" : /Linux|X11/.test(ua) ? "linux" : "";
  const inside = /; wv\)|FBAN|FBAV|Instagram|Line\/|WhatsApp|GSA\//.test(ua), ver = (re) => +(re.exec(ua)?.[1] || 0); if (inside) return { on, b: "inside", v: 0 };
  if (/Edg\//.test(ua)) return { on, b: "edge", v: ver(/Edg\/(\d+)/) }; if (/EdgA|EdgiOS|OPR\/|OPT\/|OPiOS|Vivaldi|YaBrowser|DuckDuckGo|UCBrowser|MiuiBrowser|HuaweiBrowser/.test(ua) || brave) return { on, b: "", v: 0 };
  if (/SamsungBrowser/.test(ua)) return { on, b: "samsung", v: ver(/SamsungBrowser\/(\d+)/) }; if (/Firefox\//.test(ua)) return { on, b: "firefox", v: ver(/Firefox\/(\d+)/) };
  if (/Chrome\//.test(ua)) return brands.length && !brands.includes("Google Chrome") ? { on, b: "", v: 0 } : { on, b: "chrome", v: ver(/Chrome\/(\d+)/) };
  if (/Version\/[\d.]+.*Safari\//.test(ua) && !/CriOS|FxiOS/.test(ua) && (on === "mac" || on === "ios")) return { on, b: "safari", v: ver(/Version\/(\d+)/) }; return { on, b: "", v: 0 };
}
const ANY = { name: "", steps: ["Open the menu of your browser.", "Look for “Install”, “Add to Home screen” or “Add to Dock”. If there is nothing like it, this browser cannot do it, and the site works as before."], off: "Remove it like any other app of this device: from its icon, or in the list of apps in the settings." };
const HOLD = "Press and hold the icon, and choose to remove or uninstall it.";
/** The steps for one browser, and what then works. open, share, short: true, false, or null when we do not know. no: this browser cannot do it here. */
export function way({ on, b, v }) {
  const desk = /^(windows|mac|linux|chromeos)$/.test(on), full = desk && v >= 102;
  if (b === "inside") return { ...ANY, name: "a page inside another app", steps: ["Open this page in your browser first. The menu of this app often has “Open in browser”.", "Then come back to this part of the page."], open: null, share: null, short: null };
  if (b === "chrome" && desk) return { name: "Chrome on a computer", steps: ["Open the menu of Chrome, the three dots at the top.", "Choose “Cast, save, and share”, then “Install page as app”. Some versions show an install sign in the address bar too."], off: "Open the app, open its menu with the three dots, and choose Uninstall.", open: full, share: /windows|chromeos/.test(on) && v >= 89, short: v >= 96 };
  if (b === "edge" && desk) return { name: "Edge on a computer", steps: ["Open the menu of Edge, the three dots at the top.", "Choose “More tools”, then “Apps”, then “Install this site as an app”."], off: "Type edge://apps in the address bar of Edge, choose Details beside PDFBachat, then Uninstall.", open: full, share: /windows|chromeos/.test(on) && v >= 89, short: v >= 96 };
  if (b === "chrome" && on === "android") return { name: "Chrome on Android", steps: ["Open the menu of Chrome, the three dots at the top.", "Choose “Install app” or “Add to Home screen”, then Install."], off: "Open the settings of the phone, then Apps. Choose PDFBachat, then Uninstall.", open: false, share: v >= 76, short: v >= 84 };
  if (b === "samsung" && on === "android") return { name: "Samsung Internet", steps: ["Tap the install sign in the address bar, if you see one.", "If not, open the menu, choose “Add page to”, then “Home screen”."], off: HOLD, open: false, share: v >= 12, short: v >= 14 };
  if (b === "firefox" && on === "android") return { name: "Firefox on Android", steps: ["Open the menu of Firefox.", "Choose “Install” or “Add to Home screen”, then Add."], off: HOLD, open: false, share: false, short: false };
  if (b === "firefox" && on === "windows") return v >= 143 ? { name: "Firefox on Windows", steps: ["Click the web apps button in the address bar.", "PDFBachat then has a window and a place in the taskbar of its own."], off: "Open the app and click the web apps button in its address bar. The window goes back into Firefox, and the app is gone.", open: false, share: false, short: false } : { name: "Firefox on Windows", no: "This version of Firefox cannot do it. Version 143 and later can." };
  if (b === "firefox" && desk) return { name: "Firefox on this computer", no: "Firefox can do this only on Windows. Another browser on this computer may be able to." };
  if (b === "safari" && on === "mac") return v >= 17 ? { name: "Safari on a Mac", steps: ["Open the File menu, or press the Share button.", "Choose “Add to Dock”. This needs macOS Sonoma 14 or later."], off: "In the Finder, open the Applications folder inside your home folder, and drag PDFBachat to the Trash.", open: false, share: false, short: v >= 18 ? true : null } : { name: "Safari on a Mac", no: "This version of Safari cannot do it. Safari on macOS Sonoma 14 and later can." };
  if (on === "ios" && b === "safari") return { name: "Safari on an iPhone or iPad", steps: ["Tap the Share button. In some layouts it is in the page menu.", "Choose “Add to Home Screen”. If it is not there, scroll down to “Edit Actions” and add it.", "Leave “Open as Web App” on, if you see it, and tap Add."], off: "Press and hold the icon on the Home Screen, and choose to remove it.", open: false, share: false, short: false };
  if (on === "ios") return { ...ANY, name: "this browser on an iPhone or iPad", steps: ["Open the Share menu of the browser.", "Choose “Add to Home Screen”. If it is not there, open this page in Safari and do it there."], open: false, share: false, short: false };
  return { ...ANY, open: null, share: null, short: null };
}
/** What works then, in words: [[yes, no or a question mark, text]]. */
export function able(w) {
  const m = (v) => (v == null ? "?" : v ? "Yes" : "No"), l = [[w.name ? "Yes" : "?", "An icon and a window of its own."], ["Yes", "Every tool, the same as in the browser. Without internet, the tools you made ready before."],
    [m(w.open), "Open files from your computer: right click on a file, “Open with”, PDFBachat."], [m(w.share), "Send files here with the share menu of other apps."], [m(w.short), "Sign, Merge, Compress, Scan and My papers from the icon: right click or press long. Some phones show only the first three."]]; return l;
}

if (typeof document !== "undefined" && document.getElementById("app-box")) {
  let offer = null, offered = () => {}; addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); offer = e; offered(); }); // at once: the browser says it early
  const { el } = await import("./core.js"), box = document.getElementById("app-box"), n = navigator, app = matchMedia("(display-mode:standalone),(display-mode:window-controls-overlay),(display-mode:minimal-ui)");
  const w = way(who({ ua: n.userAgent, brands: (n.userAgentData?.brands || []).map((b) => b.brand), brave: !!n.brave, touch: n.maxTouchPoints || 0 })), say = el("p", { role: "status" }), top = el("div.app-do", { tabindex: "-1" }); let ask = null, done = false;
  const list = el("ul.app-l", {}, able(w).map(([k, t]) => el("li", {}, el("b", {}, k === "?" ? el("span", {}, el("span", { "aria-hidden": "true" }, "?"), el("span.vh", {}, "Not known: ")) : k), el("span", {}, t))));
  const steps = () => (w.no ? el("p", {}, w.no) : el("ol", {}, w.steps.map((t) => el("li", {}, t))));
  const draw = () => {
    if (app.matches || n.standalone) return top.replaceChildren(el("p", {}, el("b", {}, "You are using it as an app now.")));
    if (done) return top.replaceChildren(el("p", {}, el("b", {}, "It is installed."), " Look for the PDFBachat icon among your apps."));
    top.replaceChildren(el("p", {}, el("b", {}, w.name ? `Your browser: ${w.name}` : ask ? "Your browser can install it" : "We do not know this browser, so these are general steps")), ask ? el("p", {}, el("button.btn", { type: "button", onclick: put }, "Install PDFBachat")) : steps());
  };
  const put = async (e) => { const b = e.currentTarget, a = ask; b.disabled = true; try { await a.prompt(); const r = await a.userChoice; done = r?.outcome === "accepted"; } catch (x) { console.warn(x?.message || x); } ask = null; draw(); top.focus(); say.textContent = done ? "Your browser is installing it." : "It was not installed. The steps above work at any time."; };
  // The worker has to be in charge first: only then does the browser learn of the share menu (sw.js).
  const ready = () => n.serviceWorker?.controller || !n.serviceWorker ? Promise.resolve() : new Promise((r) => { n.serviceWorker.addEventListener("controllerchange", () => setTimeout(r, 500), { once: true }); setTimeout(r, 8000); });
  offered = () => ready().then(() => { ask = offer; if (!top.contains(document.activeElement)) draw(); }); if (offer) offered(); addEventListener("appinstalled", () => { done = true; ask = null; draw(); });
  draw(); box.replaceChildren(top, say, ...(w.no ? [] : [el("h3", {}, "What works then"), list, el("h3", {}, "How to remove it"), el("p", {}, w.off, " What this site keeps here can stay in the browser. ", el("a", { href: document.documentElement.dataset.base + "clear-browser/" }, "Clear it"), " before you remove the app, if you want it gone.")]));
}

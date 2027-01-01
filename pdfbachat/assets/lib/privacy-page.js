// The live parts of the Privacy page: what is kept here (read by clean.js), if a Gemini key is saved, and which permissions stand. It only looks: nothing is written, and no question of the browser is set off. The words around it are in _src/privacy.mjs. Look: privacy-page.css.
import { el, $, $$ } from "./core.js";
import { kept, rows } from "./clean.js";

const small = (t) => t[0].toLowerCase() + t.slice(1), or = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " or " + l.at(-1) : l[0]);
const stay = (l) => { const s = l.map(small), long = s.indexOf("until you remove it"); return !s.length ? "" : s.length === 1 ? `Kept ${s[0]}.` : long < 0 ? `Kept ${or(s)}.` : `Part of it is kept ${or(s.filter((x, i) => i !== long))}, the rest until you remove it.`; };
let turn = 0; const SW = navigator.serviceWorker, copies = !!SW && location.protocol === "https:";
async function list() {
  const box = $("#pn-kept"), me = ++turn; let k; try { k = await kept(); } catch (e) { console.error(e); k = { kinds: [], bad: "What is kept here could not be read." }; } if (me !== turn) return;
  const open = k.kinds.some((g) => g.lock === false && !g.site), sure = k.kinds.every((g) => g.site || g.lock != null); // said once above the rows when it is known for all of them
  const now = [k.bad && el("p.bad", {}, k.bad), !k.kinds.length && !k.bad && el("p", {}, el("b", {}, "Nothing. "), "This site has kept nothing here.", copies && " In a moment it saves a copy of itself, so that it opens without internet. None of your files is in that copy."),
    k.kinds.length > 0 && !k.bad && k.kinds.every((g) => g.site) && el("p", {}, el("b", {}, "Nothing of yours. "), "Only parts of the site itself."),
    k.sum && el("p", {}, el("b", {}, k.sum), " Only in this browser. This site cannot see it from anywhere else.", open && sure && (k.kinds.some((g) => g.lock) ? " Not protected with a password, except where it says so." : " Not protected with a password.")),
    k.kinds.length > 0 && el("ul.pn-l", {}, k.kinds.map((g) => el("li", {}, el("h3", {}, el("span", {}, g.name), g.size && el("em", {}, g.size)), el("p", {}, g.what), el("p.small", {}, [stay(g.stays), g.site ? "Part of the site itself. None of your files is in it." : g.lock ? "Protected with your password." : !sure && g.lock === false && "Not protected with a password."].filter(Boolean).join(" ")))))].filter(Boolean);
  if (box.textContent !== now.map((n) => n.textContent).join("")) box.replaceChildren(...now);
}
const say = (n, t) => { n.hidden = false; if (n.textContent !== t) n.textContent = t; };
function key() {
  let l = false, s = false; const n = $("#pn-key"); try { l = !!localStorage.getItem("pb-gemini-key"); s = !!sessionStorage.getItem("pb-gemini-key"); } catch { return say(n, "This browser does not let this page look if a key is saved."); }
  say(n, l ? "Now: a Gemini key is saved in this browser, until you remove it." : s ? "Now: a Gemini key is saved in this tab, until you close it." : "Now: no Gemini key is saved in this browser or this tab.");
}
/* ---------- Permissions: query() and queryPermission() answer without asking the person ---------- */
const WORDS = { granted: "Now: allowed.", denied: "Now: blocked.", prompt: "Now: not allowed yet. Your browser asks when you start it." }, MUTE = "Now: not known. Your browser does not say.";
const seen = new Map();
async function perm(n) {
  const k = n.dataset.perm;
  if (k === "folder") {
    if (!window.showDirectoryPicker) return say(n, "Now: this browser cannot do it."); let h; try { h = (await rows(["pdfbachat-folder", "kv"])).find(([k]) => k === "folder")?.[1]; } catch { return say(n, MUTE); }
    if (!h) return say(n, "Now: no folder is remembered."); try { return say(n, (WORDS[await h.queryPermission({ mode: "readwrite" })] || MUTE)); } catch { return say(n, MUTE); }
  }
  if (k === "persist") { const y = await navigator.storage?.persisted?.().catch(() => null); return say(n, y == null ? MUTE : y ? "Now: your browser says it will not delete them by itself." : "Now: your browser may delete kept things by itself."); }
  try { let s = seen.get(k); if (!s) { s = await navigator.permissions.query({ name: k }); seen.set(k, s); s.onchange = () => perm(n); } say(n, (s.state === "prompt" && !/^(camera|microphone)$/.test(k) ? "Now: your browser decides when it is used." : WORDS[s.state]) || MUTE); } catch { say(n, MUTE); }
}
const look = () => { list(); key(); $$("[data-perm]").forEach(perm); };
look(); addEventListener("pageshow", (e) => e.persisted && look()); document.addEventListener("visibilitychange", () => { if (!document.hidden) look(); });
// On a first visit the copy of the site is saved a little later than this page looks, and grows for a moment.
SW?.ready.then(() => { list(); for (const s of [2, 6]) setTimeout(list, s * 1000); }).catch(() => {});
let soon; addEventListener("storage", () => { clearTimeout(soon); soon = setTimeout(look, 300); });

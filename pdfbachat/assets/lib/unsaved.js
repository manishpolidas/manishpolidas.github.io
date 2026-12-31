// A finished result that was not taken from the page yet. ui.js loads this with the first result and tells it of each one. Look: unsaved.css.
// A link asks once, in our own window. Closing or reloading asks through the browser, whose words we cannot choose. A result that has to make room for a new file can be brought back.
// "Saved" means that the file was handed over: download, share, folder, desk or the next tool. Whether it arrived, no browser tells.
import { $, el, plural } from "./core.js";
import { dialog, filesOpen, results, toast, took } from "./ui.js";

/** Pages that keep their form and make the file again in a moment. A link does not ask there, only closing does. */
const KEPT = new Set("gst-invoice pos-billing dues-book certificates form-letters price-list price-labels practice-paper answer-sheet resume-builder receipt-book medicine-chart household-papers upi-card emergency-card".split(" "));
const MOST = 200 * 1048576, live = new Map(), asked = new WeakSet(), wait = (ms) => new Promise((r) => setTimeout(r, ms));
let going = 0; // until when the page may be left without a question, because it was answered or is not needed

const left = (e) => e.outs.filter((o) => !took.has(o.blob)), old = (e) => !e.quick && !e.o.name && e.v?.classList.contains("old"), // a paper with a number of its own is still wanted when the next one is typed
  stands = (e) => e.box.isConnected && !e.box.hidden && e.dl.isConnected;
const due = () => [...live.values()].filter((e) => stands(e) && !old(e) && left(e).some((o) => !asked.has(o.blob)));
const noted = (l) => l.forEach((e) => left(e).forEach((o) => asked.add(o.blob)));
const running = () => !!$("#tool .meter:not([hidden]):not(.bad):not(.st-end)");

/* ---------- A result comes, and goes ---------- */
const eyes = new MutationObserver(() => { for (const e of [...live.values()]) if (!stands(e)) went(e); });
took.watch = ({ box, outs, o, dl }) => {
  const files = filesOpen(), was = live.get(box); live.delete(box);
  if (was && !was.quick && !old(was) && left(was).length && other(was.files, files) && !left(was).every((o) => outs.some((x) => x.blob === o.blob))) lose(was, true); // the same files once more: a newer try takes the place of the last one
  const e = { box, outs, o, dl, files, v: box.querySelector(".verdict"), quick: !files.length && !o.again && (!!o.name || KEPT.has($("#tool")?.dataset.tool)) }; live.set(box, e);
  eyes.observe(box, { attributes: true, attributeFilter: ["hidden"], childList: true }); if (box.parentNode) eyes.observe(box.parentNode, { childList: true });
  if (!left(e).length && /^Download/.test(dl.textContent)) dl.textContent = dl.again = again(dl.textContent);
};
took.drop = (box) => live.delete(box);
const other = (a, b) => a.length !== b.length || a.some((f) => !b.includes(f));
function went(e) {
  if (e.held) return; if (e.quick || old(e) || !left(e).length) return void live.delete(e.box);
  if (!running()) return lose(e, other(e.files, filesOpen()));
  // A new run hides the last result. If it ends without one of its own, the last one is still wanted.
  let idle = 0; e.held = setInterval(() => { if (live.get(e.box) !== e) return clearInterval(e.held); idle = running() ? 0 : idle + 1; if (idle > 1) { clearInterval(e.held); lose(e, false); } }, 400);
}
/** Keeps one result, the last, with a line that stays until it is used. loud: also says it at the bottom of the screen, where it is seen at once. */
let line = null;
function lose(e, loud) {
  if (live.get(e.box) === e) live.delete(e.box); line?.remove(); const outs = [...e.outs], some = left(e).length < outs.length, big = outs.reduce((a, o) => a + o.blob.size, 0) > MOST;
  const say = big ? "The last result was too large to keep." : some ? "The last result was only partly downloaded." : "The last result was not downloaded.", act = { label: "Bring it back", run: back };
  const mine = (line = el("div.plate.un-last", {}, el("p", {}, el("b", {}, say), " ", el("bdi", {}, outs.length > 1 ? plural(outs.length, "file") : outs[0].name)), !big && el("button.btn.ghost.small", { type: "button", onclick: back }, act.label)));
  e.box.isConnected ? e.box.before(mine) : $("#tool")?.append(mine); if (loud) toast(say, big ? undefined : act);
  function back() {
    if (!mine.isConnected) return; const box = el("div.plate.out", { hidden: true }); mine.replaceWith(box); if (line === mine) line = null;
    results(box, outs, { again: "The last result", note: e.o.note, zip: e.o.zip, before: e.o.before, did: e.o.did }); const h = box.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true });
  }
}
/** Files that go along to another page of this site. What came with them counts too: the next tool takes what it can. */
took.gone = (outs) => { for (const e of live.values()) if (e.outs.some((o) => outs.some((x) => x.blob === o.blob || (x.name === o.name && x.blob.size === o.blob.size)))) e.outs.forEach((o) => took.add(o.blob)); };

/* ---------- The button after a download ---------- */
const again = (t) => (/\ball\b/.test(t) ? "Download all again" : "Download again");
took.say = (b) => {
  if (!b.un) { b.un = { text: b.textContent, name: b.getAttribute("aria-label") }; b.style.minWidth = b.offsetWidth + "px"; } clearTimeout(b.un.t); const { text, name } = b.un;
  b.textContent = "Downloaded"; b.classList.add("un-ok"); if (name) b.setAttribute("aria-label", name.replace(/^Download\b/, "Downloaded"));
  b.un.t = setTimeout(() => {
    b.un = null; b.style.minWidth = ""; b.classList.remove("un-ok"); if (/^Download( |$)/.test(text) && !/earlier/.test(text)) b.again = again(text); if (name) b.setAttribute("aria-label", name), b.setAttribute("aria-description", "Downloaded before"); // the name stays as it was: tools find a row by it
    if (b.textContent === "Downloaded") b.textContent = /^Download( |$)/.test(text) && !/earlier/.test(text) ? b.again : text; // else the page has put other words there meanwhile
  }, 2500);
};

/* ---------- Leaving ---------- */
addEventListener("beforeunload", (e) => { if (!e.isTrusted || Date.now() < going) return; const l = due(); if (!l.length) return; e.preventDefault(); e.returnValue = ""; if (navigator.userActivation?.hasBeenActive !== false) noted(l); });
addEventListener("pageshow", () => { going = 0; });
addEventListener("click", (e) => {
  const a = e.target.closest?.("a[href]"); if (!a || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || a.hasAttribute("download") || (a.target && a.target !== "_self")) return;
  if (a.origin === location.origin && a.pathname === location.pathname && a.search === location.search && a.href.includes("#")) return; const all = due(); if (!all.length) return;
  if (!/^https?:$/.test(a.protocol)) return void (going = Date.now() + 1500); // mail or a phone number: the page stays
  if (a.origin !== location.origin) return; const l = all.filter((x) => !x.quick); if (!l.length) return void (going = Date.now() + 1500);
  // Changes that are not in any file yet: the browser asks about those, and one question is enough.
  const p = new Event("beforeunload", { cancelable: true }); dispatchEvent(p); if (p.defaultPrevented) return;
  e.preventDefault(); ask(l, a.href);
});
async function ask(l, href) {
  const outs = l.flatMap((e) => e.outs), no = l.flatMap(left), one = no.length === 1; noted(l);
  const body = el("div", {}, no.length < outs.length && el("p", {}, `${(outs.length - no.length).toLocaleString()} of ${plural(outs.length, "file")} are downloaded.`.replace(/^1 (.*) are/, "1 $1 is")), el("ul.un-names", {}, no.slice(0, 3).map((o) => el("li", {}, el("bdi", {}, o.name))), no.length > 3 && el("li", {}, `and ${(no.length - 3).toLocaleString()} more`)));
  const p = dialog(one ? "You have not downloaded this file yet" : "You have not downloaded these files yet", body, [{ label: "Download and go", value: () => 1 }, { label: "Go without " + (one ? "it" : "them"), ghost: true, value: () => 2 }, { label: "Stay", ghost: true, value: () => 3 }]); body.closest("dialog").classList.add("un-dlg");
  const v = await p; if (v !== 1 && v !== 2) return;
  if (v === 1) { for (const e of l) if (!(await take(e))) { no.forEach((o) => asked.delete(o.blob)); return toast("The file was not downloaded, so this page stays open."); } await wait(800); } // the browser needs a moment to take the file over
  going = Date.now() + 5000; location.href = href;
}
/** Presses the page's own button, so that what a tool checks before a save is checked here too. True once all files were handed over. */
async function take(e) {
  const l = left(e), b = (l.length === 1 && e.outs.length > 1 && e.box.querySelectorAll(".outs li")[e.outs.indexOf(l[0])]?.querySelector("button")) || e.dl; b.click();
  for (let n = 0; n < 25; ) { if (!left(e).length) return true; if (!stands(e)) return false; await wait(100); if (!b.disabled && !$("dialog[open]")) n++; } return false;
}

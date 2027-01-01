// "Copy what happened": a short text about a fault, for the person to send themselves. Nothing is sent or kept from here. Used under a message of ui.js, when a tool does not load, and on the About page.
import { $, el, size } from "./core.js";
import { copy } from "./kit.js";
import { dayWay } from "./langs.js";

/** What stands in quotes may be a file name or words of the file, so it goes. */
const bare = (t) => String(t || "").replace(/“[^”]*”|"[^"]*"|‘[^’]*’|'[^'\n]{2,}'|`[^`]*`/g, "“…”").replace(/\S+@\S+|\bdata:\S+|\bblob:\S+/g, "…").replace(/\s+/g, " ").trim().slice(0, 220);
/** Only the part of our own code the fault came from. */
const where = (e) => [...String(e?.stack || "").matchAll(/\/assets\/([\w./-]+?\.m?js)(?:\?[^:)\s]*)?:(\d+):(\d+)/g)].slice(0, 4).map((m) => `${m[1]}:${m[2]}:${m[3]}`).join(", ");
const kind = (f) => { const x = /\.(\w{1,5})$/.exec(f?.name || "")?.[1]; return f && [x ? x.toLowerCase() + " file" : "a file", f.size ? size(f.size) : "", f.pages ? f.pages + (f.pages === 1 ? " page" : " pages") : ""].filter(Boolean).join(", "); };
/** e: the error, said: what the page told the person, file: what was open. */
export function text({ e, said, file } = {}) {
  const ver = $("#ver")?.textContent || "", day = (d) => d.toLocaleString(dayWay, { day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit" }), at = where(e);
  return ["PDFBachat, what happened", `Page: ${location.pathname}`, `Site: ${ver}`, `When: ${day(new Date())}`,
    ...(e ? [said && `The page said: ${bare(said)}`, `Error: ${bare(`${e.name || "Error"}: ${e.message || ""}`)}`, at && `In: ${at}`, file && `File: ${kind(file)}`] : ["What I did: ", "What went wrong: ", "What I expected: "]),
    `Browser: ${navigator.userAgent}`, `Window: ${innerWidth} by ${innerHeight}`].filter(Boolean).join("\n");
}
/** The text, to read first, and the button. open: shown at once, as on the About page, where the person can write in it. */
export function box(x = {}, { open = false } = {}) {
  const t = el("textarea", { rows: "8", dir: "auto", spellcheck: "false", readOnly: !open, "aria-label": "What happened", style: { width: "100%", fontSize: "15px", color: "var(--ink)" } }), said = el("span.small", { role: "status" }); t.value = text(x);
  const b = el("button.btn.ghost.small.fx-b", { type: "button", onclick: async () => { said.textContent = (await copy(t.value)) ? "Copied. It was not sent anywhere." : "This browser did not copy it. Select the text and copy it yourself."; } }, "Copy what happened");
  const note = el("p.small", {}, open ? "Fill in the three lines, then copy the text." : "File names are taken out. Read it before you send it to anyone."), all = [note, t, el("p.acts", {}, b, said)];
  return open ? el("div", {}, all) : el("details.plus", {}, el("summary", {}, "What happened"), ...all);
}

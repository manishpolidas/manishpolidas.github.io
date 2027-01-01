// Send files straight from one browser to another.
import { el, size, plural, download, uid } from "./core.js";
import { toast, dropzone } from "./ui.js";
import { button } from "./kit.js";
import { connector, talker, room } from "./rtc.js";

/** SHA-256 that can be fed piece by piece, so large files never have to be held whole. */
const KC = (() => { const k = [], pr = (n) => { for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }; for (let n = 2; k.length < 64; n++) if (pr(n)) k.push(((Math.cbrt(n) % 1) * 4294967296) | 0); return k; })();
export class Sha {
  h = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19].map((x) => x | 0); b = new Uint8Array(64); n = 0; t = 0; w = new Int32Array(64);
  block(d, p) {
    const w = this.w, h = this.h; for (let i = 0; i < 16; i++, p += 4) w[i] = (d[p] << 24) | (d[p + 1] << 16) | (d[p + 2] << 8) | d[p + 3];
    for (let i = 16; i < 64; i++) { const a = w[i - 15], b = w[i - 2]; w[i] = (w[i - 16] + w[i - 7] + (((a >>> 7) | (a << 25)) ^ ((a >>> 18) | (a << 14)) ^ (a >>> 3)) + (((b >>> 17) | (b << 15)) ^ ((b >>> 19) | (b << 13)) ^ (b >>> 10))) | 0; }
    let [a, b, c, e, f, g, i, j] = h;
    for (let k = 0; k < 64; k++) { const x = (j + (((f >>> 6) | (f << 26)) ^ ((f >>> 11) | (f << 21)) ^ ((f >>> 25) | (f << 7))) + ((f & g) ^ (~f & i)) + KC[k] + w[k]) | 0, y = ((((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10))) + ((a & b) ^ (a & c) ^ (b & c))) | 0; j = i; i = g; g = f; f = (e + x) | 0; e = c; c = b; b = a; a = (x + y) | 0; }
    [a, b, c, e, f, g, i, j].forEach((v, k) => (h[k] = (h[k] + v) | 0));
  }
  add(d) { this.t += d.length; let p = 0; if (this.n) { const k = Math.min(64 - this.n, d.length); this.b.set(d.subarray(0, k), this.n); this.n += k; p = k; if (this.n < 64) return this; this.block(this.b, 0); this.n = 0; } for (; p + 64 <= d.length; p += 64) this.block(d, p); this.b.set(d.subarray(p)); this.n = d.length - p; return this; }
  hex() { const z = new Uint8Array(((this.n + 72) >> 6) * 64); z.set(this.b.subarray(0, this.n)); z[this.n] = 128; const v = new DataView(z.buffer); v.setUint32(z.length - 8, Math.floor(this.t / 536870912)); v.setUint32(z.length - 4, (this.t * 8) >>> 0); for (let i = 0; i < z.length; i += 64) this.block(z, i); return this.h.map((x) => (x >>> 0).toString(16).padStart(8, "0")).join(""); }
}
const PIECE = 65536;
const share = { mount(root) {
  let link = null, say = null, out = new Map(), inn = new Map(), cur = null, q = Promise.resolve();
  const auto = el("input", { type: "checkbox" }), sent = el("ul.files"), got = el("ul.files"), state = el("p", { role: "status" }), none = el("p.small", {}, "Files the other person offers appear here.");
  const dz = dropzone({ accept: "*", multi: true, label: "Choose files to send", onfiles: () => {} }); // its own reading is replaced: files are streamed, not opened
  dz.box.querySelector("p").textContent = "or drop them here. They go only to the person you connect to.";
  const take = (l) => { for (const f of l) offer(f); }; const inp = dz.inp; inp.onchange = () => { take([...inp.files]); inp.value = ""; };
  for (const [n, t] of [["drop", dz.box], ["paste", document], ["drop", document]]) t.addEventListener(n, (e) => { const d = e.dataTransfer || e.clipboardData; if (!dz.box.isConnected || !d?.files.length || /TEXTAREA|INPUT/.test(e.target.tagName)) return; e.preventDefault(); e.stopImmediatePropagation(); dz.box.classList.remove("over"); take([...d.files]); }, true);
  const wire = el("section.step", {}, el("h2", {}, "1. Connect"), state), con = connector({ what: "your files", onopen: (ch, o) => {
    link = { ch, ...o }; say = talker(ch, hear); ch.addEventListener("message", (e) => typeof e.data !== "string" && piece(e.data));
    con.box.hidden = true; state.replaceChildren(el("b.good", {}, "Connected. "), "Both of you can send files now. ", button("Disconnect", () => link?.close())); for (const f of out.values()) if (f.st === "wait") tell(f); draw();
  }, onclose: () => { link = null; say = null; cur = null; for (const m of [out, inn]) for (const f of m.values()) if (!/^(done|bad|stop)$/.test(f.st)) { f.st = m === out ? "wait" : "lost"; if (m === inn) f.parts = f.few = null; } con.box.hidden = false; con.idle(); state.textContent = "Disconnected. Files that arrived are still here. To go on, connect again."; draw(); } });
  wire.append(con.box);
  root.append(el("div.plate.work", {}, wire, el("section.step", {}, el("h2", {}, "2. Send"), dz.box, sent), el("section.step", {}, el("h2", {}, "3. Receive"), el("div.fld.ck", {}, el("label", { for: (auto.id = "a" + uid()) }, "Accept every file from this person", el("small", {}, "Off: you choose for each file.")), auto), none, got),
    el("p.small", {}, "Both pages must stay open and awake until a file is finished. Received files are kept by the browser until you save them, so very large files need free memory or disk space. Each file is checked with SHA-256 after it arrives.")));
  auto.onchange = () => { if (auto.checked) for (const f of inn.values()) if (f.st === "ask") accept(f); };
  const tell = (f) => say?.({ t: "offer", id: f.id, name: f.file.name, size: f.file.size, type: f.file.type });
  function offer(file) { const f = { id: uid() + uid(), file, name: file.name, size: file.size, st: "wait", p: 0 }; out.set(f.id, f); if (say) tell(f); draw(); }
  function hear(m) {
    if (!m || typeof m !== "object") return; const o = out.get(m.id), i = inn.get(m.id);
    if (m.t === "offer" && typeof m.id === "string" && m.size >= 0 && inn.size < 2000) { const f = { id: m.id, name: String(m.name || "file").replace(/[\\/\u0000-\u001f\u202a-\u202e\u2066-\u2069]/g, "_").replace(/^(.{170}).*(.{30})$/su, "$1$2"), size: +m.size, type: String(m.type || ""), st: "ask", p: 0 }; if (i?.st === "done") return void say({ t: "have", id: m.id }); inn.set(m.id, f); if (auto.checked) accept(f); else toast(`“${f.name}” is waiting for you.`); draw(); }
    else if (m.t === "get" && o && o.st === "wait") { o.st = "queue"; q = q.then(() => send(o)); draw(); }
    else if (m.t === "no" && o) { o.st = "stop"; o.why = "They did not want this file"; draw(); }
    else if (m.t === "stop") { for (const f of [o, i]) if (f && f.st !== "done") { f.st = "stop"; f.parts = null; if (cur === f) cur = null; } draw(); }
    else if (m.t === "start" && i?.st === "get") { cur = i; i.st = "run"; i.p = 0; i.parts = []; i.few = []; i.fewN = 0; i.sha = new Sha(); i.at = performance.now(); draw(); }
    else if (m.t === "end" && i && i === cur) { cur = null; const h = i.sha.hex(); i.parts.push(new Blob(i.few)); const ok = i.p === i.size && h === m.sha; i.few = i.sha = null; if (ok) { i.blob = new Blob(i.parts, { type: /^(text\/html|image\/svg|application\/xhtml)/.test(i.type) ? "application/octet-stream" : i.type }); i.st = "done"; } else i.st = "bad"; i.parts = null; say({ t: ok ? "have" : "bad", id: i.id }); draw(); }
    else if (m.t === "have" && o) { o.st = "done"; draw(); } else if (m.t === "bad" && o) { o.st = "bad"; draw(); }
  }
  function piece(b) { const f = cur; if (!f) return; const d = new Uint8Array(b); if (f.p + d.length > f.size) { f.st = "bad"; cur = null; say?.({ t: "bad", id: f.id }); return draw(); } f.sha.add(d); f.few.push(d); f.fewN += d.length; f.p += d.length; if (f.fewN > 8388608) { f.parts.push(new Blob(f.few)); f.few = []; f.fewN = 0; } soon(); }
  async function send(f) {
    const L = link; if (!L || f.st !== "queue") return; f.st = "run"; f.p = 0; f.at = performance.now(); await say({ t: "start", id: f.id }); L.ch.bufferedAmountLowThreshold = 1048576; const sha = new Sha(), max = Math.min(PIECE, L.pc.sctp?.maxMessageSize || PIECE);
    try {
      for (let p = 0; p < f.size; ) { const b = new Uint8Array(await f.file.slice(p, p + 2097152).arrayBuffer()); sha.add(b); for (let k = 0; k < b.length; k += max) { await room(L.ch, 4194304); if (L.ch.readyState !== "open" || f.st !== "run") return; L.ch.send(b.subarray(k, k + max)); f.p += Math.min(max, b.length - k); soon(); } p += b.length; }
      f.st = "check"; say?.({ t: "end", id: f.id, sha: sha.hex() });
    } catch (e) { console.warn(e); f.st = "stop"; f.why = "The file did not open"; say?.({ t: "stop", id: f.id }); }
    draw();
  }
  const accept = (f) => { f.st = "get"; say?.({ t: "get", id: f.id }); draw(); };
  const stop = (f) => { f.st = "stop"; f.parts = f.few = null; if (cur === f) cur = null; say?.({ t: "stop", id: f.id }); draw(); };
  let tm; const soon = () => { tm ||= setTimeout(() => { tm = 0; draw(); }, 150); };
  const speed = (f) => { const s = (performance.now() - f.at) / 1000, v = f.p / Math.max(s, 0.2), left = (f.size - f.p) / v; return `${size(Math.round(v))} a second${left > 2 && left < 1e6 ? `, ${left < 90 ? Math.ceil(left) + " seconds" : Math.ceil(left / 60) + " minutes"} left` : ""}`; };
  function row(f, mine) {
    const t = { wait: link ? "Waiting for them to accept" : "Sent once you are connected", queue: "In line", run: `${Math.floor((f.p / (f.size || 1)) * 100)}% · ${speed(f)}`, check: "Checking…", done: mine ? "Arrived and checked" : "Complete, checked with SHA-256", bad: "Damaged on the way. Send it again", stop: f.why || "Stopped", ask: "Do you want this file?", get: "In line", lost: "Connection lost before it finished" }[f.st];
    return el("li", {}, el("span", {}, el("b", {}, f.name), el("i", {}, `${size(f.size)} · ${t}`), f.st === "run" && el("s.shbar", {}, el("i", { style: { width: (f.p / (f.size || 1)) * 100 + "%" } }))),
      f.st === "ask" && [button("Accept", () => accept(f), ".small"), button("No", () => { f.st = "stop"; f.why = "You said no"; say?.({ t: "no", id: f.id }); draw(); })], !mine && f.blob && button("Save", () => download(f.blob, f.name), ".small"), mine && /bad|stop/.test(f.st) && button("Send again", () => { f.st = "wait"; f.why = ""; tell(f); draw(); }), /^(run|queue|get)$/.test(f.st) && button("Stop", () => stop(f)), !/^(run|queue|get|ask|check)$/.test(f.st) && el("button.ib", { type: "button", "aria-label": "Remove " + f.name, onclick: () => { if (mine && f.st === "wait") say?.({ t: "stop", id: f.id }); (mine ? out : inn).delete(f.id); draw(); } }, "×"));
  }
  function draw() { const keep = document.activeElement?.closest?.(".files li button")?.textContent; sent.replaceChildren(...[...out.values()].map((f) => row(f, true))); got.replaceChildren(...[...inn.values()].map((f) => row(f, false))); none.hidden = !!inn.size; if (keep) [...sent.querySelectorAll("button"), ...got.querySelectorAll("button")].find((b) => b.textContent === keep)?.focus(); }
  addEventListener("beforeunload", (e) => { if ([...out.values(), ...inn.values()].some((f) => f.st === "run")) e.preventDefault(); });
  return { take: async (l) => take([...l]) };
} };
export default { "p2p-share": share };

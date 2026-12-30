// Two browsers, connected directly. There is no server: people pass an invite code and a reply code to each other.
import { L, el, uid, UserError } from "./core.js";
import { toast, errorText } from "./ui.js";
import { button, copy } from "./kit.js";

const STUN = [{ urls: "stun:stun.l.google.com:19302" }];
const pipe = async (b, s) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(s)).arrayBuffer());
export async function pack(o) { const b = await pipe(new TextEncoder().encode(JSON.stringify(o)), new CompressionStream("deflate-raw")); let s = ""; for (const x of b) s += String.fromCharCode(x); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
export async function unpack(t) {
  t = t.trim().replace(/^.*#join=/s, "").replace(/\s+/g, "");
  try { const s = atob(t.replace(/-/g, "+").replace(/_/g, "/")), o = JSON.parse(new TextDecoder().decode(await pipe(Uint8Array.from(s, (c) => c.charCodeAt(0)), new DecompressionStream("deflate-raw")))); if (typeof o.s === "string" && typeof o.i === "string" && /^[oa]$/.test(o.k)) return o; } catch {}
  throw new UserError("That code is not complete. Copy all of it and paste it again.");
}
const gathered = (pc) => new Promise((r) => { if (pc.iceGatheringState === "complete") return r(); const t = setTimeout(r, 5000); pc.addEventListener("icegatheringstatechange", () => pc.iceGatheringState === "complete" && (clearTimeout(t), r())); });
export async function qrOf(text) { try { const Q = await L.qr(), q = Q(0, "L"); q.addData(text); q.make(); const n = q.getModuleCount(), c = el("canvas.p2qr", { role: "img", "aria-label": "QR code of the invite link" }), k = Math.max(3, Math.floor(420 / (n + 8))); c.width = c.height = (n + 8) * k; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.fillStyle = "#000"; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (q.isDark(y, x)) g.fillRect((x + 4) * k, (y + 4) * k, k, k); return c; } catch { return null; } }
/** Send objects of any size over a channel, in small frames, without filling its buffer. */
export function talker(ch, on) {
  const parts = new Map(); let q = Promise.resolve();
  ch.bufferedAmountLowThreshold = 262144;
  ch.addEventListener("message", (e) => { if (typeof e.data !== "string") return; const m = e.data.match(/^(\w+):(\d+)\/(\d+):/); if (!m || +m[3] > 20000) return; const k = m[1], a = parts.get(k) || []; a[+m[2]] = e.data.slice(m[0].length); parts.set(k, a); if (+m[2] === m[3] - 1) { parts.delete(k); let o; try { o = JSON.parse(a.join("")); } catch { return; } on(o); } });
  return (o) => { const s = JSON.stringify(o).replace(/[\ud800-\udfff]/g, (c) => "\\u" + c.charCodeAt(0).toString(16)), id = uid(), n = Math.ceil(s.length / 12000) || 1; q = q.then(async () => { for (let i = 0; i < n; i++) { await room(ch, 1048576); if (ch.readyState !== "open") return; ch.send(`${id}:${i}/${n}:` + s.slice(i * 12000, (i + 1) * 12000)); } }).catch(() => {}); return q; };
}
export const room = (ch, max) => (ch.bufferedAmount <= max || ch.readyState !== "open" ? null : new Promise((r) => { const f = () => { ch.removeEventListener("bufferedamountlow", f); ch.removeEventListener("close", f); r(); }; ch.addEventListener("bufferedamountlow", f); ch.addEventListener("close", f); }));

/** The connect panel. onopen(channel, {host, pc}) runs for every person who connects; onclose(channel) when they leave. */
export function connector({ what = "this page", many = false, onopen, onclose }) {
  const stun = el("input", { type: "checkbox", id: "stun-" + uid() }), box = el("div.p2"), err = el("p.bad", { role: "alert", hidden: true }), status = el("p.small", { role: "status" }), area = el("div");
  const say = (e) => { err.hidden = !e; err.textContent = e ? errorText(e) : ""; };
  const act = (f) => async (e) => { const b = e?.currentTarget; say(); if (b) b.disabled = true; try { await f(); } catch (x) { say(x); } if (b) b.disabled = false; };
  let pending = null;
  const drop = () => { pending?.pc.close(); pending = null; };
  function peer(host) {
    if (!window.RTCPeerConnection || !window.CompressionStream) throw new UserError("This browser cannot connect to another one directly. Update it, or try Chrome, Edge, Firefox or Safari.");
    drop(); const pc = new RTCPeerConnection({ iceServers: stun.checked ? STUN : [] }), me = (pending = { pc, id: uid(), open: false });
    const use = (ch) => { ch.binaryType = "arraybuffer"; let gone = false; const bye = () => { if (gone) return; gone = true; onclose?.(ch); pc.close(); }; const up = () => { if (me.open) return; me.open = true; if (pending === me) pending = null; clearTimeout(me.t); area.replaceChildren(); status.textContent = ""; toast("Connected."); draw(); onopen(ch, { host, pc, close: () => { ch.close(); bye(); } }); }; ch.addEventListener("open", up); ch.addEventListener("close", bye); pc.addEventListener("connectionstatechange", () => { if (/failed|closed/.test(pc.connectionState)) me.open ? bye() : me.fail?.(); }); if (ch.readyState === "open") up(); };
    me.fail = () => { if (me.open || me.dead) return; me.dead = true; clearTimeout(me.t); pc.close(); status.textContent = ""; say(new UserError(stun.checked ? "The two devices could not reach each other. Some mobile and office networks block direct connections. Putting both on the same Wi-Fi usually works." : "The two devices could not reach each other. Without the outside helper this works on the same network only: use the same Wi-Fi, or tick the box above on both devices and start again.")); };
    if (host) use(pc.createDataChannel("pdfbachat", { ordered: true })); else pc.addEventListener("datachannel", (e) => use(e.channel));
    return me;
  }
  const codeBox = (code, link, label) => { const t = el("textarea.p2code", { readonly: true, rows: "3", "aria-label": label, onfocus: () => t.select() }); t.value = code; return el("div", {}, t, el("p.acts", {}, link && button("Copy link", async () => toast((await copy(link)) ? "Link copied." : "Select the code and copy it."), ""), button("Copy code", async () => toast((await copy(code)) ? "Code copied." : "Select the code and copy it."), link ? ".ghost" : ""), navigator.share && button("Send", () => navigator.share(link ? { url: link } : { text: code }).catch(() => {}), ".ghost"))); };
  const invite = act(async () => {
    status.textContent = "Making the invite…"; const p = peer(true); await p.pc.setLocalDescription(await p.pc.createOffer()); await gathered(p.pc);
    const code = await pack({ k: "o", i: p.id, s: p.pc.localDescription.sdp, h: stun.checked ? 1 : 0 }), link = location.origin + location.pathname + "#join=" + code; status.textContent = "Keep this page open until they connect.";
    const qr = link.length < 1900 ? await qrOf(link) : null, ans = el("textarea.p2code", { rows: "3", placeholder: "Paste their reply code here", "aria-label": "Reply code" });
    const go = act(async () => {
      if (!ans.value.trim()) throw new UserError("Paste the reply code first."); const o = await unpack(ans.value); if (o.k !== "a") throw new UserError("That is an invite code. Paste the reply code the other person gets after opening your invite."); if (o.i !== p.id) throw new UserError("This reply belongs to an older invite. Send the new invite again.");
      if (p.pc.signalingState !== "have-local-offer") throw new UserError("This reply was already used. Make a new invite."); try { await p.pc.setRemoteDescription({ type: "answer", sdp: o.s }); } catch { throw new UserError("That reply code is damaged. Copy it again."); } status.textContent = "Connecting…"; p.t = setTimeout(p.fail, 30000);
    });
    area.replaceChildren(el("ol.p2steps", {}, el("li", {}, el("b", {}, "Send this invite to the other person"), qr && el("p.small", {}, "They can point a phone camera at the square, or open the link."), qr, codeBox(code, link, "Invite code")), el("li", {}, el("b", {}, "Paste the reply they send back"), ans, el("p.acts", {}, button("Connect", go, "")))));
  });
  const answer = (text) => act(async () => {
    const o = await unpack(text); if (o.k !== "o") throw new UserError("That is a reply code. Paste it on the device that made the invite."); if (o.h) stun.checked = true;
    status.textContent = "Making the reply…"; const p = peer(false); try { await p.pc.setRemoteDescription({ type: "offer", sdp: o.s }); } catch { throw new UserError("That invite code is damaged. Copy it again."); } await p.pc.setLocalDescription(await p.pc.createAnswer()); await gathered(p.pc);
    const code = await pack({ k: "a", i: o.i, s: p.pc.localDescription.sdp }); status.textContent = "Waiting for them to paste your reply. Keep this page open.";
    area.replaceChildren(el("ol.p2steps", {}, el("li", {}, el("b", {}, "Send this reply back to the person who invited you"), codeBox(code, null, "Reply code"))));
  })();
  function join() { const t = el("textarea.p2code", { rows: "3", placeholder: "Paste the invite code or link", "aria-label": "Invite code" }); area.replaceChildren(t, el("p.acts", {}, button("Make my reply", () => answer(t.value), ""))); t.focus(); }
  function draw() { area.replaceChildren(el("p.acts", {}, button("Invite someone", invite, ""), button("I have an invite", join, ".ghost"))); }
  box.append(el("p", {}, `Connect two browsers directly. No server passes on ${what}: you send each other a code by chat, mail or QR. The connection is encrypted. Send the codes only to people you trust.`),
    el("div.fld.ck", {}, el("label", { for: stun.id }, "Connect across different networks", el("small", {}, "Off: works when both are on the same Wi-Fi or office network, and nobody else is contacted. On: each browser asks a public helper run by Google (a STUN server) for its internet address. Google then sees both IP addresses, and each person's code holds their own. It never sees what you share.")), stun), status, err, area);
  draw();
  const h = location.hash.match(/^#join=([\w-]+)/); if (h) { history.replaceState(null, "", location.pathname + location.search);
    // Nothing is sent before the invited person agrees: with a helper the invite asks a server run by Google.
    area.replaceChildren(el("p", {}, "You have an invite."), el("p.acts", {}, button("Make my reply", () => answer(h[1]), "")));
    unpack(h[1]).then((o) => { if (o.h) area.firstChild.textContent = "You have an invite. The other person chose to connect across different networks, so your reply asks the helper run by Google for your internet address. Go on only if you know them."; }).catch(() => {}); }
  return { box, idle: () => { drop(); draw(); status.textContent = ""; }, invited: !!h };
}

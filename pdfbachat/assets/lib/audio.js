// PDF to audio file: Kokoro voices run on this device. The voice model comes from Hugging Face once; the text is never sent.
import { until } from "./stop.js";
import { el, out, stem, size, allText, LANGS, UserError, plural } from "./core.js";
const ID = "onnx-community/Kokoro-82M-v1.0-ONNX";
let ready;
/** Loads the voices in a worker once; returns say(text, voice, speed) -> samples at 24 kHz. */
async function voice(onp) {
  if (ready) return ready;
  const w = new Worker(new URL("./own/voice-worker.js", import.meta.url), { type: "module" }), ask = (m) => until(new Promise((ok, no) => { w.onmessage = ({ data: d }) => (d.total ? onp(d.loaded / d.total, `Getting the voices, ${size(d.loaded)} of ${size(d.total)}. This happens once.`) : d.error ? no(new Error(d.error)) : ok(d.audio)); w.onerror = (e) => no(new Error(e.message || "The voice stopped")); w.postMessage(m); }), () => { w.terminate(); ready = null; }); // a stop ends the voice in the middle of a sentence
  try { await ask({ load: ID }); } catch (e) { w.terminate(); if (e?.name === "Stopped") throw e; console.error(e); throw new UserError("The voice model could not be downloaded from huggingface.co. Check your connection, or use Read aloud, which uses your device's own voices."); }
  return (ready = (text, voice, speed) => ask({ text, voice, speed }));
}
/** Sentences of at most ~300 letters: longer ones are cut off by the model. */
export const chunks = (t) => { const r = []; for (const p of t.split(/\n{2,}/)) { let b = ""; for (let s of p.replace(/\s+/g, " ").match(/[^.!?]+[.!?]*["')\]]*\s*/g) || []) { while (s.length > 300) { let k = s.lastIndexOf(",", 300); if (k < 80) k = s.lastIndexOf(" ", 300); if (k < 80) k = 299; if (b && b.length + k + 1 > 300) { r.push(b.trim()); b = ""; } r.push((b + s.slice(0, k + 1)).trim()); b = ""; s = s.slice(k + 1); } if ((b + s).length > 300) { r.push(b.trim()); b = ""; } b += s; } if (b.trim()) r.push(b.trim()); if (r.length) r[r.length - 1] += "\n"; } return r.filter((x) => /[\p{L}\p{N}]/u.test(x)); };
const def = {
  accept: ".pdf,.txt,.md", multi: false, action: "Make the audio",
  opts: [{ id: "voice", label: "Voice", type: "select", wide: true, options: [["af_heart", "Heart, US woman"], ["af_bella", "Bella, US woman"], ["am_michael", "Michael, US man"], ["am_fenrir", "Fenrir, US man"], ["bf_emma", "Emma, UK woman"], ["bm_george", "George, UK man"]] }, { id: "speed", label: "Speed", type: "range", min: 0.5, max: 2, step: 0.1, def: 1, unit: "×" }, { id: "from", label: "From page", type: "number", min: 1, def: 1 }, { id: "to", label: "To page", hint: "Leave empty for the last page", type: "number", min: 1 }, { id: "split", label: "One file for each page", type: "check" }, { id: "fmt", label: "Format", type: "select", options: [["small", "Small file (M4A or Ogg)"], ["wav", "WAV, large"]], hint: "Small files are M4A where your browser can make them, otherwise Ogg." }, { id: "ocr", label: "Read scanned pages (OCR)", type: "select", options: [["eng", "Automatic"], ["off", "Off"]] }],
  async run({ file, opts: o, progress }) {
    let ps = file.pdf ? await allText(file.bytes, (p, t) => progress(p * 0.1, t), { ocr: o.ocr === "off" ? "off" : "auto", langs: "eng" }) : [new TextDecoder().decode(file.bytes)]; const from = Math.max(1, o.from || 1), to = Math.min(ps.length, o.to || ps.length); ps = ps.slice(from - 1, to);
    const all = ps.join(" "), latin = (all.match(/[A-Za-z]/g) || []).length, letters = (all.match(/\p{L}/gu) || []).length; if (!letters) throw new UserError("There is no text to read on these pages."); if (latin < letters * 0.6) throw new UserError("These voices speak English only. For Hindi and other languages, use Read aloud.");
    const v = await voice((p, t) => progress(0.1 + p * 0.2, t)), work = ps.map(chunks), total = work.flat().length, at0 = Date.now(), parts = []; let n = 0;
    for (let i = 0; i < work.length; i++) { const seg = []; for (const c of work[i]) { const a = { audio: await v(c.trim(), o.voice, o.speed) }, gap = c.endsWith("\n") ? 9000 : 2400, x = new Int16Array(a.audio.length + gap); for (let k = 0; k < a.audio.length; k++) x[k] = Math.max(-1, Math.min(1, a.audio[k])) * 32767; seg.push(x); n++; const left = Math.round((((Date.now() - at0) / n) * (total - n)) / 60000); progress(0.3 + (0.65 * n) / total, `Speaking page ${from + i}. About ${left < 1 ? "a minute" : plural(left, "minute")} left. Keep this tab open.`); await new Promise((r) => setTimeout(r)); } if (seg.length) parts.push([from + i, seg]); }
    const join = (s) => { const x = new Int16Array(s.reduce((a, b) => a + b.length, 0)); let k = 0; for (const b of s) { x.set(b, k); k += b.length; } return x; }, base = stem(file.name), groups = o.split ? parts.map(([p, s]) => [`${base}-page-${p}`, s]) : [[base, parts.flatMap((p) => p[1])]], outs = [];
    const S = await import("./own/sound.js"); for (const [name, s] of groups) { const x = join(s), sec = Math.round(x.length / 24000); const r = o.fmt === "wav" ? { blob: S.wav(x, 24000), ext: "wav" } : await S.small(x, 24000); outs.push(out(`${name}.${r.ext}`, r.blob, { note: `${Math.floor(sec / 60)} min ${sec % 60} s` })); }
    return { outs, html: el("audio", { controls: true, src: URL.createObjectURL(outs[0].blob), style: { width: "100%", marginTop: "12px" } }), note: "The voice was made on this device." };
  },
};
export default { "pdf-to-audio": def };

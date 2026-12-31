// Speech to text on this device: Whisper through transformers.js. The model comes from Hugging Face once; the sound is never sent.
import { el, out, stem, UserError, size, esc, fetchPart } from "./core.js";
import { dropzone, fields, results, meter, toast } from "./ui.js";
const D = new URL("../vendor/speech/", import.meta.url).href;
const MODELS = [["Xenova/whisper-tiny", "Tiny: fastest, about 45 MB"], ["Xenova/whisper-base", "Base: better, about 80 MB"], ["Xenova/whisper-small", "Small: best, about 250 MB, slow"]];
const LANG = [...["english", "hindi", "bengali", "marathi", "gujarati", "tamil", "telugu", "kannada", "malayalam", "punjabi", "urdu", "nepali", "spanish", "french", "german", "portuguese", "arabic", "chinese", "japanese", "korean", "russian"].map((x) => [x, x[0].toUpperCase() + x.slice(1)])];
let pipe, cur;
async function model(id, onp) {
  if (cur === id) return pipe;
  await Promise.all(["speech.js", "ort-wasm-simd-threaded.mjs", "ort-wasm-simd-threaded.wasm"].map((f) => fetchPart(D + f, "the speech engine")));
  const { pipeline, env } = await import("../vendor/speech/speech.js");
  env.allowLocalModels = false;
  env.backends.onnx.wasm.wasmPaths = { mjs: D + "ort-wasm-simd-threaded.mjs", wasm: D + "ort-wasm-simd-threaded.wasm" };
  const got = {};
  try {
    pipe = await pipeline("automatic-speech-recognition", id, { dtype: "q8", device: "wasm", progress_callback: (p) => { if (p.status === "progress" && p.total) { got[p.file] = [p.loaded, p.total]; const v = Object.values(got), a = v.reduce((s, x) => s + x[0], 0), b = v.reduce((s, x) => s + x[1], 0); onp(a / b, `Getting the speech model, ${(a / 1048576).toFixed(1)} of ${(b / 1048576).toFixed(1)} MB. Only this first time.`); } } });
  } catch (e) { console.error(e); throw new UserError("The speech model could not be downloaded from huggingface.co. Check your connection or whether your network blocks that site."); }
  cur = id; return pipe;
}
async function pcm(bytes) {
  const a = new AudioContext({ sampleRate: 16000 });
  let b; try { b = await a.decodeAudioData(bytes.slice().buffer); } catch { throw new UserError("This browser cannot read that recording. Try MP3, WAV or M4A."); } finally { a.close(); }
  const x = b.getChannelData(0).slice(); for (let c = 1; c < b.numberOfChannels; c++) { const y = b.getChannelData(c); for (let i = 0; i < x.length; i++) x[i] += y[i]; } if (b.numberOfChannels > 1) for (let i = 0; i < x.length; i++) x[i] /= b.numberOfChannels;
  return x;
}
const ts = (s, c = ",") => { const t = Math.max(0, s || 0), p = (n, l = 2) => String(Math.floor(n)).padStart(l, "0"); return `${p(t / 3600)}:${p((t / 60) % 60)}:${p(t % 60)}${c}${p((t % 1) * 1000, 3)}`; };

function mount(root, tool) {
  let held, rec;
  const f = fields([{ id: "model", label: "Model", type: "select", options: MODELS, wide: true }, { id: "lang", label: "Language spoken", type: "select", options: LANG }, { id: "task", label: "Write in English", hint: "Translate the speech to English", type: "check" }, { id: "times", label: "Show times", type: "check", def: true }]);
  const m = meter({ stop: "Stopping after this part." }), res = el("div.plate.out", { hidden: true }), name = el("p.small"), play = el("audio", { controls: true, hidden: true, style: { width: "100%" } });
  const have = (x) => { held = x; URL.revokeObjectURL(play.src); name.textContent = `${x.name}, ${size(x.size)}`; play.src = URL.createObjectURL(new Blob([x.bytes], { type: x.type })); play.hidden = false; go.disabled = busy; res.hidden = true; };
  const dz = dropzone({ accept: "audio/*,video/mp4,video/webm,.mp3,.wav,.m4a,.ogg,.opus,.flac,.aac", label: "Choose a recording", onfiles: ([x]) => have(x) });
  const mic = el("button.btn.ghost", { type: "button", onclick: async () => {
    if (rec) return rec.stop();
    try {
      const st = await navigator.mediaDevices.getUserMedia({ audio: true }), parts = []; rec = new MediaRecorder(st);
      rec.ondataavailable = (e) => parts.push(e.data);
      rec.onstop = async () => { st.getTracks().forEach((t) => t.stop()); const b = new Blob(parts, { type: rec.mimeType }); rec = null; mic.textContent = "Record now"; have({ name: "recording.webm", type: b.type, size: b.size, bytes: new Uint8Array(await b.arrayBuffer()) }); };
      rec.start(); mic.textContent = "Stop recording";
    } catch { toast("The microphone is not available. Allow it in your browser, or choose a file."); }
  } }, "Record now");
  const go = el("button.btn", { type: "button", disabled: true, onclick: run }, "Write it down");
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your recording"), dz.box, el("p.acts", {}, mic), name, play), el("section.step", {}, el("h2", {}, "2. Options"), f.box, el("p.note", {}, "The recording stays on this device. The speech model is downloaded from huggingface.co the first time and kept by your browser. Long recordings take a while, so keep this tab open.")), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  let busy = false;
  async function run() {
    busy = go.disabled = true; res.hidden = true;
    try {
      const o = { ...f.val }, file = held; m.set(0.02, "Reading the recording…");
      const x = await pcm(file.bytes), secs = x.length / 16000, p = await model(o.model, (a, t) => m.set(a * 0.4, t));
      const parts = [], step = 28 * 16000;
      // One window at a time, cut at the quietest moment near the end, so progress is real and the page stays alive.
      for (let a = 0; a < x.length;) {
        let b = Math.min(x.length, a + step);
        if (b < x.length) { let best = Infinity, at = b; for (let i = b - 6 * 16000; i < b; i += 800) { let e = 0; for (let k = i; k < i + 1600 && k < x.length; k++) e += x[k] * x[k]; if (e < best) { best = e; at = i + 800; } } b = at; }
        m.set(0.4 + (0.6 * a) / x.length, `Listening: ${ts(a / 16000, ".").slice(0, 8)} of ${ts(secs, ".").slice(0, 8)}`);
        const w = x.subarray(a, b); let e = 0; for (let i = 0; i < w.length; i += 16) e += w[i] * w[i];
        if (Math.sqrt(e / (w.length / 16)) > 0.0015) { const r = await p(w, { return_timestamps: true, task: o.task ? "translate" : "transcribe", ...(o.lang && { language: o.lang }) }); for (const c of r.chunks || [{ text: r.text, timestamp: [0, w.length / 16000] }]) if (c.text.trim()) parts.push({ t: a / 16000 + (c.timestamp[0] || 0), e: Math.min(b, a + 16000 * (c.timestamp[1] ?? w.length / 16000)) / 16000, s: c.text.trim() }); }
        a = b; await new Promise((r) => setTimeout(r));
      }
      if (!parts.length) throw new UserError("No speech was found in this recording.");
      const n = stem(file.name), text = parts.map((q) => (o.times ? `[${ts(q.t, ".").slice(0, 8)}] ` : "") + q.s).join(o.times ? "\n" : " ");
      const { htmlToPdf } = await import("./html2pdf.js");
      const pdf = await htmlToPdf(`<h1>${esc(n)}</h1>` + (o.times ? parts.map((q) => `<p><b>${ts(q.t, ".").slice(0, 8)}</b> ${esc(q.s)}</p>`).join("") : `<p>${esc(text)}</p>`), { size: [595.28, 841.89], margin: 54, title: n });
      const srt = parts.map((q, i) => `${i + 1}\n${ts(q.t)} --> ${ts(q.e)}\n${q.s}\n`).join("\n");
      m.done(); results(res, [out(n + ".pdf", pdf), out(n + ".txt", text), out(n + ".srt", srt, { note: "subtitles" })], { note: "Check names, numbers and anything important: speech models make mistakes.", html: el("textarea", { rows: "10", readonly: true, "aria-label": "Transcript" }, text) });
    } catch (e) { m.fail(e); }
    busy = go.disabled = false;
  }
  return { take: dz.take };
}
export default { "transcribe-audio": { mount } };

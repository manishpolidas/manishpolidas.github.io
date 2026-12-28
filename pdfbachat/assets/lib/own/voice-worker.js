// Runs the voice model away from the page, so the page stays usable while it speaks.
const D = new URL("../../vendor/speech/", import.meta.url).href; let tts;
self.onmessage = async ({ data: m }) => {
  try {
    if (m.load) {
      const { KokoroTTS, env } = await import("../../vendor/speech/speech.js"); env.allowLocalModels = false; env.backends.onnx.wasm.wasmPaths = { mjs: D + "ort-wasm-simd-threaded.mjs", wasm: D + "ort-wasm-simd-threaded.wasm" };
      tts = await KokoroTTS.from_pretrained(m.load, { dtype: "q8", device: "wasm", progress_callback: (p) => p.status === "progress" && p.total > 1e6 && self.postMessage({ loaded: p.loaded, total: p.total }) }); self.postMessage({ ready: true });
    } else { const a = await tts.generate(m.text, { voice: m.voice, speed: m.speed }); self.postMessage({ audio: a.audio }, [a.audio.buffer]); }
  } catch (e) { self.postMessage({ error: String(e?.message || e) }); }
};

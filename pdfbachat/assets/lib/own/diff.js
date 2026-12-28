// Text compare: the Myers "middle snake" method, so memory stays small however different the files are.
/** Marks what to delete from a and insert from b. Returns null when it runs out of time. */
async function marks(a, b, ms) {
  const del = new Uint8Array(a.length), ins = new Uint8Array(b.length), end = performance.now() + ms, size = a.length + b.length + 3, F = new Int32Array(2 * size + 1), B = new Int32Array(2 * size + 1), jobs = [[0, a.length, 0, b.length]];
  let rest = performance.now();
  while (jobs.length) {
    let [a0, a1, b0, b1] = jobs.pop();
    while (a0 < a1 && b0 < b1 && a[a0] === b[b0]) { a0++; b0++; }
    while (a0 < a1 && b0 < b1 && a[a1 - 1] === b[b1 - 1]) { a1--; b1--; }
    if (a0 === a1) { ins.fill(1, b0, b1); continue; }
    if (b0 === b1) { del.fill(1, a0, a1); continue; }
    const N = a1 - a0, M = b1 - b0, gap = N - M, odd = gap & 1, O = size; let cut = null;
    F[O + 1] = 0; B[O + 1] = 0;
    for (let d = 0; !cut; d++) {
      if (!(d & 63)) { const t = performance.now(); if (t > end) return null; if (t - rest > 40) { await new Promise((r) => setTimeout(r)); rest = performance.now(); } }
      for (let k = -d + 2 * Math.max(0, d - M); k <= d - 2 * Math.max(0, d - N); k += 2) {
        let x = k === -d || (k !== d && F[O + k - 1] < F[O + k + 1]) ? F[O + k + 1] : F[O + k - 1] + 1, y = x - k; const x0 = x, y0 = y;
        while (x < N && y < M && a[a0 + x] === b[b0 + y]) { x++; y++; }
        F[O + k] = x; const c = gap - k;
        if (odd && c >= -(d - 1) && c <= d - 1 && x + B[O + c] >= N) { cut = [x0, y0, x, y]; break; }
      }
      if (cut) break;
      for (let k = -d + 2 * Math.max(0, d - M); k <= d - 2 * Math.max(0, d - N); k += 2) {
        let x = k === -d || (k !== d && B[O + k - 1] < B[O + k + 1]) ? B[O + k + 1] : B[O + k - 1] + 1, y = x - k; const x0 = x, y0 = y;
        while (x < N && y < M && a[a1 - 1 - x] === b[b1 - 1 - y]) { x++; y++; }
        B[O + k] = x; const c = gap - k;
        if (!odd && c >= -d && c <= d && x + F[O + c] >= N) { cut = [N - x, M - y, N - x0, M - y0]; break; }
      }
    }
    const [x0, y0, x1, y1] = cut;
    // a cut that does not shrink the job would loop for ever
    if ((x0 === 0 && y0 === 0 && x1 === 0 && y1 === 0) || (x0 === N && y0 === M)) { del.fill(1, a0, a1); ins.fill(1, b0, b1); continue; }
    jobs.push([a0 + x1, a1, b0 + y1, b1], [a0, a0 + x0, b0, b0 + y0]);
  }
  return { del, ins };
}
/** Same shape of answer for any two lists: [{count, value, removed, added}] with removals before additions. */
export async function diffArrays(a, b, { timeout = 1e9, callback } = {}) {
  const ids = new Map(), num = (s) => { let n = ids.get(s); if (n === undefined) ids.set(s, (n = ids.size)); return n; }, m = await marks(Int32Array.from(a, num), Int32Array.from(b, num), timeout);
  let r;
  if (m) {
    r = []; let i = 0, j = 0;
    while (i < a.length || j < b.length) {
      let k = i; while (k < a.length && m.del[k]) k++; if (k > i) r.push({ count: k - i, value: a.slice(i, k), removed: true, added: false }); i = k;
      k = j; while (k < b.length && m.ins[k]) k++; if (k > j) r.push({ count: k - j, value: b.slice(j, k), removed: false, added: true }); j = k;
      k = 0; while (i + k < a.length && j + k < b.length && !m.del[i + k] && !m.ins[j + k]) k++; if (k) r.push({ count: k, value: b.slice(j, j + k), removed: false, added: false }); i += k; j += k;
    }
  }
  callback?.(r); return r;
}

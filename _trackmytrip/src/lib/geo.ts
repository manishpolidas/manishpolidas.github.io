const R = 6371008.8; // mean Earth radius, metres
const toRad = (d: number) => (d * Math.PI) / 180;

/** Great-circle distance in metres between two coordinates (Haversine formula). */
export function haversine(lat1: number, lng1: number, lat2: number, lng2: number): number {
  const dLat = toRad(lat2 - lat1);
  const dLng = toRad(lng2 - lng1);
  const a =
    Math.sin(dLat / 2) ** 2 + Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.min(1, Math.sqrt(a)));
}

export const msToKmh = (ms: number) => ms * 3.6;
export const kmhToMs = (kmh: number) => kmh / 3.6;

export function median(values: number[]): number {
  if (!values.length) return NaN;
  const s = [...values].sort((a, b) => a - b);
  const m = s.length >> 1;
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

/** Interpolated positions every `step` metres along a route (for distance markers). */
export function pointsEvery<T extends { lat: number; lng: number; seg?: number }>(
  pts: T[],
  step: number,
): { lat: number; lng: number; km: number }[] {
  const out: { lat: number; lng: number; km: number }[] = [];
  let acc = 0;
  let next = step;
  for (let i = 1; i < pts.length; i++) {
    const a = pts[i - 1];
    const b = pts[i];
    const d = haversine(a.lat, a.lng, b.lat, b.lng);
    if (d <= 0) continue;
    while (acc + d >= next) {
      const f = (next - acc) / d;
      out.push({ lat: a.lat + (b.lat - a.lat) * f, lng: a.lng + (b.lng - a.lng) * f, km: next / 1000 });
      next += step;
    }
    acc += d;
  }
  return out;
}

/** Douglas–Peucker style simplification used only for drawing very long routes. */
export function simplify<T extends { lat: number; lng: number }>(pts: T[], toleranceM: number): T[] {
  if (pts.length <= 2) return pts;
  const keep = new Uint8Array(pts.length);
  keep[0] = keep[pts.length - 1] = 1;
  const stack: [number, number][] = [[0, pts.length - 1]];
  const mPerDegLat = 111320;
  while (stack.length) {
    const [s, e] = stack.pop()!;
    const A = pts[s];
    const B = pts[e];
    const mPerDegLng = mPerDegLat * Math.cos(toRad(A.lat));
    const bx = (B.lng - A.lng) * mPerDegLng;
    const by = (B.lat - A.lat) * mPerDegLat;
    const len2 = bx * bx + by * by;
    let maxD = -1;
    let idx = -1;
    for (let i = s + 1; i < e; i++) {
      const px = (pts[i].lng - A.lng) * mPerDegLng;
      const py = (pts[i].lat - A.lat) * mPerDegLat;
      let d: number;
      if (len2 === 0) d = Math.hypot(px, py);
      else {
        const t = Math.max(0, Math.min(1, (px * bx + py * by) / len2));
        d = Math.hypot(px - t * bx, py - t * by);
      }
      if (d > maxD) {
        maxD = d;
        idx = i;
      }
    }
    if (maxD > toleranceM && idx > 0) {
      keep[idx] = 1;
      stack.push([s, idx], [idx, e]);
    }
  }
  return pts.filter((_, i) => keep[i]);
}

import { msToKmh } from './geo';

export const fmtKm = (m: number, digits = m < 10000 ? 2 : 1) => (m / 1000).toFixed(digits);
export const fmtKmh = (ms: number | null | undefined, digits = 0) =>
  ms == null || !isFinite(ms) ? '—' : msToKmh(ms).toFixed(digits);

/** 3725000 -> "1:02:05"; under an hour -> "02:05". */
export function fmtClock(ms: number): string {
  const t = Math.max(0, Math.floor(ms / 1000));
  const h = Math.floor(t / 3600);
  const m = Math.floor((t % 3600) / 60);
  const s = t % 60;
  const mm = String(m).padStart(2, '0');
  const ss = String(s).padStart(2, '0');
  return h ? `${h}:${mm}:${ss}` : `${mm}:${ss}`;
}

/** 3725000 -> "1h 2m"; 65000 -> "1m 5s". */
export function fmtDuration(ms: number): string {
  const t = Math.max(0, Math.round(ms / 1000));
  const h = Math.floor(t / 3600);
  const m = Math.floor((t % 3600) / 60);
  const s = t % 60;
  if (h) return `${h}h ${m}m`;
  if (m) return `${m}m ${s}s`;
  return `${s}s`;
}

export const fmtDate = (t: number) =>
  new Date(t).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' });
export const fmtTime = (t: number) =>
  new Date(t).toLocaleTimeString(undefined, { hour: '2-digit', minute: '2-digit' });
export const fmtDateTime = (t: number) => `${fmtDate(t)}, ${fmtTime(t)}`;
export const fmtCoord = (lat: number, lng: number) => `${lat.toFixed(5)}, ${lng.toFixed(5)}`;

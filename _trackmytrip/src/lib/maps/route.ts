/** Map-agnostic route helpers shared by the Google map and the SVG fallback. */
import { haversine, msToKmh, simplify } from '../geo';
import type { TrackPoint } from '../types';

export const ROUTE_COLOR = '#3ee0a1';
export const GAP_COLOR = '#94a3b8';
export const START_COLOR = '#22c55e';
export const END_COLOR = '#ef4444';
export const STOP_COLORS = { short: '#f59e0b', break: '#8b5cf6' } as const;
export const CURRENT_COLOR = '#3b82f6';

export interface SpeedBand {
  key: string;
  label: string;
  color: string;
  /** Upper bound in km/h (exclusive). */
  max: number;
}

export const SPEED_BANDS: SpeedBand[] = [
  { key: 'b0', label: '< 20', color: '#7c93b5', max: 20 },
  { key: 'b1', label: '20–50', color: '#3ee0a1', max: 50 },
  { key: 'b2', label: '50–80', color: '#facc15', max: 80 },
  { key: 'b3', label: '80–110', color: '#fb923c', max: 110 },
  { key: 'b4', label: '> 110', color: '#f43f5e', max: Infinity },
];
export const UNKNOWN_SPEED_COLOR = '#64748b';

/** Band index for a speed in m/s, or -1 when unknown. */
export function speedBand(ms: number | null | undefined): number {
  if (ms == null || !isFinite(ms)) return -1;
  const kmh = msToKmh(ms);
  for (let i = 0; i < SPEED_BANDS.length; i++) if (kmh < SPEED_BANDS[i].max) return i;
  return SPEED_BANDS.length - 1;
}

export const bandColor = (b: number) => (b < 0 ? UNKNOWN_SPEED_COLOR : SPEED_BANDS[b].color);

/** Splits points into arrays per contiguous `seg` value (order preserved). */
export function splitSegments<T extends { seg: number }>(pts: T[]): T[][] {
  const out: T[][] = [];
  let cur: T[] = [];
  for (const p of pts) {
    if (cur.length && cur[cur.length - 1].seg !== p.seg) {
      out.push(cur);
      cur = [];
    }
    cur.push(p);
  }
  if (cur.length) out.push(cur);
  return out;
}

/** Simplifies each segment for drawing when the route is very long. */
export function drawableSegments(pts: TrackPoint[], threshold = 5000, toleranceM = 4): TrackPoint[][] {
  const segs = splitSegments(pts);
  if (pts.length <= threshold) return segs;
  return segs.map((s) => simplify(s, toleranceM));
}

export interface ColoredRun {
  color: string;
  band: number;
  pts: { lat: number; lng: number }[];
}

/**
 * Merges consecutive edges of one segment with the same speed band into a single run.
 * Each edge (i-1 -> i) takes the band of point i. Runs share their joining point so the
 * line stays continuous.
 */
export function colorRuns(seg: TrackPoint[]): ColoredRun[] {
  if (seg.length < 2) return [];
  const runs: ColoredRun[] = [];
  let cur: ColoredRun | null = null;
  for (let i = 1; i < seg.length; i++) {
    const b = speedBand(seg[i].speed);
    if (!cur || cur.band !== b) {
      cur = { band: b, color: bandColor(b), pts: [seg[i - 1]] };
      runs.push(cur);
    }
    cur.pts.push(seg[i]);
  }
  return runs;
}

/** Distance marker step (metres) for a route of the given length (metres). */
export function distanceStep(totalM: number): number {
  if (totalM < 15000) return 1000;
  if (totalM < 80000) return 5000;
  if (totalM < 300000) return 10000;
  return 50000;
}

/**
 * Interpolated km markers along the route. Distance accumulates only along recorded
 * segments (gaps between segments are not counted or marked).
 */
export function distanceMarkers(pts: TrackPoint[]): { lat: number; lng: number; km: number }[] {
  let total = 0;
  for (let i = 1; i < pts.length; i++) {
    if (pts[i].seg === pts[i - 1].seg) total += haversine(pts[i - 1].lat, pts[i - 1].lng, pts[i].lat, pts[i].lng);
  }
  const step = distanceStep(total);
  const out: { lat: number; lng: number; km: number }[] = [];
  let acc = 0;
  let next = step;
  for (let i = 1; i < pts.length; i++) {
    const a = pts[i - 1];
    const b = pts[i];
    if (a.seg !== b.seg) continue;
    const d = haversine(a.lat, a.lng, b.lat, b.lng);
    if (d <= 0) continue;
    while (acc + d >= next) {
      const f = (next - acc) / d;
      out.push({ lat: a.lat + (b.lat - a.lat) * f, lng: a.lng + (b.lng - a.lng) * f, km: Math.round(next / 1000) });
      next += step;
    }
    acc += d;
  }
  return out;
}

/** Dark map theme for when no Map ID is configured. */
export const DARK_MAP_STYLES: google.maps.MapTypeStyle[] = [
  { elementType: 'geometry', stylers: [{ color: '#0f141c' }] },
  { elementType: 'labels.text.fill', stylers: [{ color: '#7d8aa0' }] },
  { elementType: 'labels.text.stroke', stylers: [{ color: '#0b0e14' }] },
  { elementType: 'labels.icon', stylers: [{ visibility: 'off' }] },
  { featureType: 'administrative', elementType: 'geometry', stylers: [{ color: '#2a3342' }] },
  { featureType: 'administrative.country', elementType: 'labels.text.fill', stylers: [{ color: '#94a3b8' }] },
  { featureType: 'administrative.locality', elementType: 'labels.text.fill', stylers: [{ color: '#a8b3c5' }] },
  { featureType: 'administrative.land_parcel', stylers: [{ visibility: 'off' }] },
  { featureType: 'poi', elementType: 'geometry', stylers: [{ color: '#121823' }] },
  { featureType: 'poi', elementType: 'labels.text', stylers: [{ visibility: 'off' }] },
  { featureType: 'poi.park', elementType: 'geometry', stylers: [{ color: '#0f1f1a' }] },
  { featureType: 'road', elementType: 'geometry', stylers: [{ color: '#1e2531' }] },
  { featureType: 'road', elementType: 'geometry.stroke', stylers: [{ color: '#151a24' }] },
  { featureType: 'road', elementType: 'labels.text.fill', stylers: [{ color: '#6b778a' }] },
  { featureType: 'road.arterial', elementType: 'geometry', stylers: [{ color: '#252d3b' }] },
  { featureType: 'road.highway', elementType: 'geometry', stylers: [{ color: '#2f3a4b' }] },
  { featureType: 'road.highway', elementType: 'geometry.stroke', stylers: [{ color: '#1a202b' }] },
  { featureType: 'road.highway', elementType: 'labels.text.fill', stylers: [{ color: '#8a96a8' }] },
  { featureType: 'road.local', elementType: 'labels', stylers: [{ visibility: 'simplified' }] },
  { featureType: 'transit', stylers: [{ visibility: 'off' }] },
  { featureType: 'water', elementType: 'geometry', stylers: [{ color: '#081420' }] },
  { featureType: 'water', elementType: 'labels.text.fill', stylers: [{ color: '#3a4f66' }] },
];

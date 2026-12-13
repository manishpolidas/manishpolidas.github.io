/** Pure analytics over trip summaries. Only completed trips count. */
import type { TripSummary } from './types';
import { msToKmh } from './geo';

export interface LifetimeTotals {
  trips: number;
  /** metres */
  distance: number;
  /** ms, active duration (excludes pauses) */
  duration: number;
  /** ms */
  movingTime: number;
  /** ms */
  stoppedTime: number;
  /** m/s: total distance / total duration */
  avgSpeed: number;
  /** m/s: total distance / total moving time */
  movingAvgSpeed: number;
  /** m/s */
  maxSpeed: number;
  maxSpeedTrip: TripSummary | null;
  longestTrip: TripSummary | null;
}

export interface MonthBucket {
  /** "YYYY-MM" */
  key: string;
  /** e.g. "Jan 26" */
  label: string;
  distanceKm: number;
  trips: number;
  movingH: number;
  stoppedH: number;
}

export interface TripSeriesPoint {
  id: string;
  name: string;
  date: number;
  avgKmh: number;
  maxKmh: number;
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const HOUR = 3_600_000;

export const completedTrips = (trips: TripSummary[]) => trips.filter((t) => t.status === 'completed');

const num = (v: number | null | undefined) => (typeof v === 'number' && isFinite(v) ? v : 0);

export function lifetimeTotals(trips: TripSummary[]): LifetimeTotals {
  const done = completedTrips(trips);
  let distance = 0;
  let duration = 0;
  let movingTime = 0;
  let stoppedTime = 0;
  let maxSpeed = 0;
  let maxSpeedTrip: TripSummary | null = null;
  let longestTrip: TripSummary | null = null;
  for (const t of done) {
    const s = t.stats;
    distance += num(s.distance);
    duration += num(s.duration);
    movingTime += num(s.movingTime);
    stoppedTime += num(s.stoppedTime);
    if (num(s.maxSpeed) > maxSpeed) {
      maxSpeed = num(s.maxSpeed);
      maxSpeedTrip = t;
    }
    if (!longestTrip || num(s.distance) > num(longestTrip.stats.distance)) longestTrip = t;
  }
  return {
    trips: done.length,
    distance,
    duration,
    movingTime,
    stoppedTime,
    avgSpeed: duration > 0 ? distance / (duration / 1000) : 0,
    movingAvgSpeed: movingTime > 0 ? distance / (movingTime / 1000) : 0,
    maxSpeed,
    maxSpeedTrip,
    longestTrip,
  };
}

export const monthKey = (t: number) => {
  const d = new Date(t);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}`;
};

/** Buckets for the last `count` calendar months (local time) ending with the month of `now`, oldest first. */
export function monthlyBuckets(trips: TripSummary[], now = Date.now(), count = 12): MonthBucket[] {
  const end = new Date(now);
  const buckets: MonthBucket[] = [];
  const byKey = new Map<string, MonthBucket>();
  for (let i = count - 1; i >= 0; i--) {
    const d = new Date(end.getFullYear(), end.getMonth() - i, 1);
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}`;
    const b: MonthBucket = {
      key,
      label: `${MONTHS[d.getMonth()]} ${String(d.getFullYear() % 100).padStart(2, '0')}`,
      distanceKm: 0,
      trips: 0,
      movingH: 0,
      stoppedH: 0,
    };
    buckets.push(b);
    byKey.set(key, b);
  }
  for (const t of completedTrips(trips)) {
    const b = byKey.get(monthKey(t.startTime));
    if (!b) continue;
    b.trips += 1;
    b.distanceKm += num(t.stats.distance) / 1000;
    b.movingH += num(t.stats.movingTime) / HOUR;
    b.stoppedH += num(t.stats.stoppedTime) / HOUR;
  }
  return buckets;
}

/** Per-trip speed series, chronological (oldest first), limited to the last `limit` completed trips. */
export function tripSeries(trips: TripSummary[], limit = 20): TripSeriesPoint[] {
  return completedTrips(trips)
    .slice()
    .sort((a, b) => a.startTime - b.startTime)
    .slice(-limit)
    .map((t) => ({
      id: t.id,
      name: t.name,
      date: t.startTime,
      avgKmh: msToKmh(num(t.stats.avgSpeed)),
      maxKmh: msToKmh(num(t.stats.maxSpeed)),
    }));
}

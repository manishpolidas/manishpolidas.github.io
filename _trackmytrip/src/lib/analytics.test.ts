import { describe, expect, it } from 'vitest';
import { lifetimeTotals, monthlyBuckets, tripSeries } from './analytics';
import type { TripSummary } from './types';

const H = 3_600_000;

function trip(id: string, start: Date, p: Partial<TripSummary['stats']> = {}, status: TripSummary['status'] = 'completed'): TripSummary {
  const stats = {
    distance: 10_000,
    movingTime: H / 2,
    stoppedTime: H / 4,
    pausedTime: 0,
    duration: (3 * H) / 4,
    maxSpeed: 20,
    avgSpeed: 10_000 / 2700,
    movingAvgSpeed: 10_000 / 1800,
    ...p,
  };
  return {
    id,
    name: `Trip ${id}`,
    notes: '',
    status,
    startTime: start.getTime(),
    endTime: start.getTime() + stats.duration,
    startLocation: null,
    endLocation: null,
    startLat: null,
    startLng: null,
    endLat: null,
    endLng: null,
    stats,
    stopCount: 0,
    createdAt: start.getTime(),
  };
}

describe('lifetimeTotals', () => {
  it('returns zeros for no trips', () => {
    const t = lifetimeTotals([]);
    expect(t.trips).toBe(0);
    expect(t.distance).toBe(0);
    expect(t.avgSpeed).toBe(0);
    expect(t.movingAvgSpeed).toBe(0);
    expect(t.maxSpeedTrip).toBeNull();
    expect(t.longestTrip).toBeNull();
  });

  it('sums completed trips only and derives speeds', () => {
    const a = trip('a', new Date(2026, 0, 5), { distance: 36_000, duration: H, movingTime: H / 2, stoppedTime: H / 2, maxSpeed: 30 });
    const b = trip('b', new Date(2026, 1, 5), { distance: 72_000, duration: 2 * H, movingTime: 1.5 * H, stoppedTime: H / 2, maxSpeed: 25 });
    const rec = trip('r', new Date(2026, 2, 5), { distance: 999_000, maxSpeed: 99 }, 'recording');
    const t = lifetimeTotals([a, b, rec]);
    expect(t.trips).toBe(2);
    expect(t.distance).toBe(108_000);
    expect(t.duration).toBe(3 * H);
    expect(t.movingTime).toBe(2 * H);
    expect(t.stoppedTime).toBe(H);
    expect(t.avgSpeed).toBeCloseTo(10); // 108 km / 3 h = 36 km/h = 10 m/s
    expect(t.movingAvgSpeed).toBeCloseTo(15); // 108 km / 2 h = 54 km/h
    expect(t.maxSpeed).toBe(30);
    expect(t.maxSpeedTrip?.id).toBe('a');
    expect(t.longestTrip?.id).toBe('b');
  });
});

describe('monthlyBuckets', () => {
  it('covers the last 12 months including empty ones', () => {
    const now = new Date(2026, 11, 13).getTime();
    const trips = [
      trip('a', new Date(2026, 11, 1), { distance: 5_000, movingTime: H, stoppedTime: H / 2 }),
      trip('b', new Date(2026, 11, 10), { distance: 15_000 }),
      trip('c', new Date(2026, 0, 2), { distance: 1_000 }),
      trip('old', new Date(2025, 11, 31), { distance: 1_000 }),
      trip('rec', new Date(2026, 11, 2), { distance: 1_000 }, 'recording'),
    ];
    const m = monthlyBuckets(trips, now);
    expect(m).toHaveLength(12);
    expect(m[0].key).toBe('2026-01');
    expect(m[0].label).toBe('Jan 26');
    expect(m[0].trips).toBe(1);
    expect(m[11].key).toBe('2026-12');
    expect(m[11].label).toBe('Dec 26');
    expect(m[11].trips).toBe(2);
    expect(m[11].distanceKm).toBeCloseTo(20);
    expect(m[11].movingH).toBeCloseTo(1.5);
    expect(m[11].stoppedH).toBeCloseTo(0.75);
    expect(m[5].trips).toBe(0);
    expect(m[5].distanceKm).toBe(0);
  });

  it('crosses year boundaries', () => {
    const m = monthlyBuckets([], new Date(2026, 1, 15).getTime());
    expect(m[0].key).toBe('2025-03');
    expect(m[10].label).toBe('Jan 26');
    expect(m[11].key).toBe('2026-02');
  });
});

describe('tripSeries', () => {
  it('is chronological, completed only, limited, in km/h', () => {
    const trips = Array.from({ length: 25 }, (_, i) => trip(String(i), new Date(2026, 0, i + 1), { avgSpeed: 10, maxSpeed: 20 }));
    trips.push(trip('rec', new Date(2026, 5, 1), {}, 'recording'));
    const s = tripSeries(trips.reverse(), 20);
    expect(s).toHaveLength(20);
    expect(s[0].id).toBe('5');
    expect(s[19].id).toBe('24');
    expect(s[0].avgKmh).toBeCloseTo(36);
    expect(s[0].maxKmh).toBeCloseTo(72);
  });
});

import { describe, expect, it } from 'vitest';
import { TripEngine } from './engine';
import { haversine } from './geo';
import type { RawFix } from './types';

// ------------------------------------------------------------------ helpers

/** Deterministic PRNG (mulberry32). */
function prng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const R = 6371008.8;
const M_PER_DEG_LAT = (R * Math.PI) / 180;
const T0 = Date.UTC(2026, 0, 10, 8, 0, 0);
const LAT0 = 17.385;
const LNG0 = 78.4867;

/** Offset a coordinate by metres north/east. */
function offset(lat: number, lng: number, north: number, east: number) {
  return {
    lat: lat + north / M_PER_DEG_LAT,
    lng: lng + east / (M_PER_DEG_LAT * Math.cos((lat * Math.PI) / 180)),
  };
}

interface SimOpts {
  seed?: number;
  /** Max uniform position jitter per axis while moving (m). */
  moveJitter?: number;
  /** Jitter radius range while stationary (m). */
  stopJitter?: [number, number];
  accuracy?: [number, number];
  /** Report GPS speed (Doppler) or null. */
  reportSpeed?: boolean;
  /** Max abs noise on reported speed while moving (m/s). */
  speedNoise?: number;
  /** Max reported speed while stationary (m/s). */
  stationarySpeedNoise?: number;
}

/**
 * Builds a 1 Hz fix stream for a vehicle travelling north along a straight road.
 * `truthDist` is the true distance travelled (metres along the road).
 */
class Route {
  t = T0;
  pos = 0; // metres north of start
  v = 0;
  fixes: RawFix[] = [];
  rnd: () => number;
  o: Required<SimOpts>;
  constructor(opts: SimOpts = {}) {
    this.o = {
      seed: 1,
      moveJitter: 1.5,
      stopJitter: [5, 15],
      accuracy: [5, 10],
      reportSpeed: true,
      speedNoise: 0.3,
      stationarySpeedNoise: 0.3,
      ...opts,
    };
    this.rnd = prng(this.o.seed);
  }
  private emit() {
    const { o, rnd } = this;
    let n = 0;
    let e = 0;
    if (this.v > 0) {
      n = (rnd() * 2 - 1) * o.moveJitter;
      e = (rnd() * 2 - 1) * o.moveJitter;
    } else {
      const r = o.stopJitter[0] + rnd() * (o.stopJitter[1] - o.stopJitter[0]);
      const ang = rnd() * Math.PI * 2;
      n = r * Math.cos(ang);
      e = r * Math.sin(ang);
    }
    const p = offset(LAT0, LNG0, this.pos + n, e);
    let speed: number | null = null;
    if (o.reportSpeed) {
      speed =
        this.v > 0
          ? Math.max(0, this.v + (rnd() * 2 - 1) * o.speedNoise)
          : rnd() * o.stationarySpeedNoise;
    }
    const acc = o.accuracy[0] + rnd() * (o.accuracy[1] - o.accuracy[0]);
    this.fixes.push({ lat: p.lat, lng: p.lng, accuracy: acc, speed, heading: null, altitude: null, timestamp: this.t });
  }
  /** First fix at the current time, already travelling at `v` m/s (0 = parked). */
  begin(v = 0) {
    this.v = v;
    this.emit();
    return this;
  }
  /** Constant speed for `secs` seconds (m/s). */
  cruise(v: number, secs: number) {
    for (let i = 0; i < secs; i++) {
      this.t += 1000;
      this.pos += v;
      this.v = v;
      this.emit();
    }
    return this;
  }
  /** Linear speed change to `v1` over `secs` seconds. */
  ramp(v1: number, secs: number) {
    const v0 = this.v;
    for (let i = 1; i <= secs; i++) {
      const a = v0 + ((v1 - v0) * (i - 1)) / secs;
      const b = v0 + ((v1 - v0) * i) / secs;
      this.t += 1000;
      this.pos += (a + b) / 2;
      this.v = b;
      this.emit();
    }
    return this;
  }
  /** Stationary for `secs` seconds. */
  wait(secs: number) {
    this.v = 0;
    for (let i = 0; i < secs; i++) {
      this.t += 1000;
      this.emit();
    }
    return this;
  }
  /** Moves without emitting fixes (signal loss / pause). */
  silent(v: number, secs: number) {
    this.t += secs * 1000;
    this.pos += v * secs;
    this.v = v;
    return this;
  }
}

/** Feeds fixes in order, ticking the engine once per second of wall clock like the app does. */
function feed(eng: TripEngine, fixes: RawFix[], until?: number) {
  let clock = eng.s.lastAccountAt || fixes[0]?.timestamp || T0;
  const tickTo = (t: number) => {
    while (clock + 1000 <= t) {
      clock += 1000;
      eng.tick(clock);
    }
  };
  for (const f of fixes) {
    tickTo(f.timestamp);
    const now = Math.max(clock, f.timestamp);
    eng.ingest(f, now);
    eng.tick(now);
    clock = Math.max(clock, now);
  }
  if (until != null) tickTo(until);
}

function startEngine(t = T0) {
  const eng = new TripEngine();
  eng.start(t);
  return eng;
}

const kmh = (v: number) => v / 3.6;

// ------------------------------------------------------------------ tests

describe('TripEngine', () => {
  it('reports no speed before any fix and while acquiring', () => {
    const eng = startEngine();
    const snap = eng.snapshot(T0 + 5000);
    expect(snap.gps).toBe('acquiring');
    expect(snap.currentSpeed).toBeNull();
    expect(snap.stats.distance).toBe(0);
  });

  it('steady 60 km/h for 10 minutes: distance, avg and max speed', () => {
    const v = kmh(60);
    const r = new Route({ seed: 7 }).begin(v).cruise(v, 600);
    const eng = startEngine();
    feed(eng, r.fixes);
    const snap = eng.snapshot(r.t);
    expect(snap.motion).toBe('moving');
    expect(snap.currentSpeed!).toBeGreaterThan(v * 0.95);
    eng.end(r.t);
    const st = eng.stats(r.t);
    expect(Math.abs(st.distance - 10000) / 10000).toBeLessThan(0.01);
    expect(Math.abs(st.avgSpeed - v) / v).toBeLessThan(0.01);
    expect(Math.abs(st.movingAvgSpeed - v) / v).toBeLessThan(0.01);
    expect(st.maxSpeed).toBeGreaterThan(v - 0.3);
    expect(st.maxSpeed).toBeLessThan(v + 0.3);
    expect(st.movingTime).toBeGreaterThan(598_000);
    expect(st.stoppedTime).toBeLessThan(2_000);
    expect(st.movingTime + st.stoppedTime).toBe(st.duration);
    expect(eng.s.stops).toHaveLength(0);
    // Route is thinned but complete.
    expect(eng.points.length).toBeGreaterThan(300);
    expect(new Set(eng.points.map((p) => p.seg)).size).toBe(1);
  });

  for (const reportSpeed of [true, false]) {
    it(`stationary 5 min with 5–15 m jitter (${reportSpeed ? 'noisy GPS speed' : 'derived speed'}) adds nothing`, () => {
      const r = new Route({ seed: 11, reportSpeed, stationarySpeedNoise: 2.2, accuracy: [8, 15] }).begin().wait(300);
      const eng = startEngine();
      feed(eng, r.fixes);
      const snap = eng.snapshot(r.t);
      expect(snap.stats.distance).toBe(0);
      expect(snap.motion).toBe('stopped');
      expect(snap.currentSpeed).toBe(0);
      expect(snap.stats.maxSpeed).toBe(0);
      expect(snap.ongoingStop).not.toBeNull();
      eng.end(r.t);
      const st = eng.stats(r.t);
      expect(st.stoppedTime).toBeGreaterThanOrEqual(299_000);
      expect(st.movingTime).toBe(0);
      expect(st.avgSpeed).toBe(0);
      // A stop still in progress when the trip ends is the destination, not a stop.
      expect(eng.s.stops).toHaveLength(0);
      // Jitter does not spam the route.
      expect(eng.points.length).toBeLessThan(20);
    });
  }

  it('records a 45 s traffic stop (short) and a 6 min break (break) with arrival/departure', () => {
    const v = kmh(50);
    const r = new Route({ seed: 3 }).begin().ramp(v, 6).cruise(v, 60).ramp(0, 3);
    const arrive1 = r.t;
    r.wait(45);
    const depart1 = r.t;
    r.ramp(v, 6).cruise(v, 60).ramp(0, 3);
    const arrive2 = r.t;
    r.wait(360);
    const depart2 = r.t;
    r.ramp(v, 6).cruise(v, 60);
    const eng = startEngine();
    feed(eng, r.fixes);
    eng.end(r.t);
    const stops = eng.s.stops;
    expect(stops).toHaveLength(2);
    const [a, b] = stops;
    expect(a.kind).toBe('short');
    expect(b.kind).toBe('break');
    expect(Math.abs(a.arrival - arrive1)).toBeLessThanOrEqual(3000);
    expect(Math.abs(a.departure! - depart1)).toBeLessThanOrEqual(3000);
    expect(Math.abs(a.duration - 45_000)).toBeLessThanOrEqual(5000);
    expect(Math.abs(b.arrival - arrive2)).toBeLessThanOrEqual(3000);
    expect(Math.abs(b.departure! - depart2)).toBeLessThanOrEqual(3000);
    expect(Math.abs(b.duration - 360_000)).toBeLessThanOrEqual(5000);
    const st = eng.stats(r.t);
    expect(Math.abs(st.distance - r.pos) / r.pos).toBeLessThan(0.01);
    expect(Math.abs(st.stoppedTime - 405_000)).toBeLessThanOrEqual(8000);
    expect(st.movingTime + st.stoppedTime).toBe(st.duration);
    expect(st.movingAvgSpeed).toBeGreaterThan(st.avgSpeed);
  });

  it('locates a stop at its true position', () => {
    const v = kmh(40);
    const r = new Route({ seed: 5 }).begin(v).cruise(v, 30).ramp(0, 3);
    const stopPos = r.pos;
    r.wait(120).ramp(v, 5).cruise(v, 20);
    const eng = startEngine();
    feed(eng, r.fixes);
    expect(eng.s.stops).toHaveLength(1);
    const truth = offset(LAT0, LNG0, stopPos, 0);
    expect(haversine(eng.s.stops[0].lat, eng.s.stops[0].lng, truth.lat, truth.lng)).toBeLessThan(5);
  });

  it('rejects a single-fix teleport spike', () => {
    const v = kmh(54);
    const r = new Route({ seed: 9 }).begin(v).cruise(v, 60);
    const spikeIdx = 30;
    const s = r.fixes[spikeIdx];
    const far = offset(s.lat, s.lng, 3000, 2000);
    r.fixes[spikeIdx] = { ...s, lat: far.lat, lng: far.lng, speed: 80 };
    const eng = startEngine();
    feed(eng, r.fixes);
    const st = eng.stats(r.t);
    expect(Math.abs(st.distance - r.pos) / r.pos).toBeLessThan(0.01);
    expect(st.maxSpeed).toBeLessThan(v + 0.5);
    expect(eng.points.every((p) => haversine(p.lat, p.lng, LAT0, LNG0) < r.pos + 50)).toBe(true);
    expect(eng.s.seg).toBe(0);
  });

  it('re-anchors after 3 consistent fixes following a jump, without counting the jump', () => {
    // The first fix is a bad (but accuracy-passing) fix 5 km away; the real track follows.
    const v = kmh(54);
    const r = new Route({ seed: 13 }).begin(v).cruise(v, 60);
    const wrong = offset(LAT0, LNG0, -5000, 0);
    r.fixes[0] = { ...r.fixes[0], lat: wrong.lat, lng: wrong.lng, speed: 0 };
    const eng = startEngine();
    feed(eng, r.fixes);
    const st = eng.stats(r.t);
    expect(eng.s.seg).toBe(1);
    // Fixes 1 and 2 were held as candidates, fix 3 re-anchored: distance = fixes 3..60.
    const expected = v * 57;
    expect(Math.abs(st.distance - expected) / expected).toBeLessThan(0.02);
    expect(st.distance).toBeLessThan(2000);
  });

  it('ignores low-accuracy fixes (80 m)', () => {
    const v = kmh(36);
    const r = new Route({ seed: 17 }).begin(v).cruise(v, 120);
    const rnd = prng(99);
    // Every third fix is a poor-accuracy fix 50-80 m off.
    r.fixes = r.fixes.map((f, i) => {
      if (i % 3 !== 2) return f;
      const o = offset(f.lat, f.lng, (rnd() * 2 - 1) * 80, 50 + rnd() * 30);
      return { ...f, lat: o.lat, lng: o.lng, accuracy: 80 };
    });
    const eng = startEngine();
    feed(eng, r.fixes);
    const st = eng.stats(r.t);
    expect(Math.abs(st.distance - r.pos) / r.pos).toBeLessThan(0.01);
    expect(eng.points.every((p) => p.accuracy <= 35)).toBe(true);
    expect(eng.snapshot(r.t).gps).toBe('good');
  });

  it('derives speed when fixes carry speed=null', () => {
    const v = kmh(60);
    const r = new Route({ seed: 19, reportSpeed: false, accuracy: [8, 15] }).begin(v).cruise(v, 120).ramp(0, 4);
    const driven = r.pos;
    const arrived = r.t;
    r.wait(120);
    const parkedUntil = r.t;
    r.ramp(v, 6).cruise(v, 60);
    const eng = startEngine();
    const upTo = (t: number) => r.fixes.filter((f) => f.timestamp <= t);
    feed(eng, r.fixes.slice(0, 100));
    const mid = eng.snapshot(r.fixes[99].timestamp);
    expect(mid.motion).toBe('moving');
    expect(Math.abs(mid.currentSpeed! - v) / v).toBeLessThan(0.1);
    feed(eng, upTo(parkedUntil).slice(100));
    const parked = eng.snapshot(parkedUntil);
    expect(parked.motion).toBe('stopped');
    expect(parked.currentSpeed).toBe(0);
    // While parked: straight drive, +/- the noise around the moment of stopping.
    expect(Math.abs(parked.stats.distance - driven)).toBeLessThan(40);
    expect(Math.abs(parked.stats.maxSpeed - v) / v).toBeLessThan(0.05);
    expect(Math.abs(parked.stats.stoppedTime - 120_000)).toBeLessThanOrEqual(10_000);
    expect(parked.ongoingStop).not.toBeNull();
    expect(Math.abs(parked.ongoingStop!.arrival - arrived)).toBeLessThanOrEqual(6000);
    feed(eng, r.fixes.filter((f) => f.timestamp > parkedUntil));
    eng.end(r.t);
    const st = eng.stats(r.t);
    expect(Math.abs(st.distance - r.pos) / r.pos).toBeLessThan(0.01);
    expect(eng.s.stops).toHaveLength(1);
    expect(Math.abs(eng.s.stops[0].departure! - parkedUntil)).toBeLessThanOrEqual(6000);
  });

  it('handles a 60 s signal gap while driving', () => {
    const v = kmh(60);
    const r = new Route({ seed: 23 }).begin(v).cruise(v, 60);
    const lostFrom = r.t;
    r.silent(v, 60).cruise(v, 60);
    const eng = startEngine();
    // Up to the gap
    feed(eng, r.fixes.filter((f) => f.timestamp <= lostFrom));
    // During the gap the app keeps ticking.
    for (let t = lostFrom + 1000; t <= lostFrom + 59_000; t += 1000) eng.tick(t);
    const during = eng.snapshot(lostFrom + 30_000);
    expect(during.gps).toBe('lost');
    expect(during.currentSpeed).toBeNull();
    expect(during.motion).toBe('unknown');
    feed(eng, r.fixes.filter((f) => f.timestamp > lostFrom));
    eng.end(r.t);
    const st = eng.stats(r.t);
    expect(Math.abs(st.distance - r.pos) / r.pos).toBeLessThan(0.01);
    expect(st.movingTime).toBeGreaterThan(178_000);
    expect(st.stoppedTime).toBeLessThan(2000);
    expect(eng.s.unknownTime).toBe(0);
    expect(eng.s.seg).toBe(1);
    expect(eng.s.stops).toHaveLength(0);
  });

  it('pause/resume: no distance across the pause, paused time counted, new segment', () => {
    const v = kmh(50);
    const r = new Route({ seed: 29 }).begin(v).cruise(v, 60);
    const pauseAt = r.t;
    const before = r.pos;
    r.cruise(v, 120); // the car keeps moving while paused
    const resumeAt = r.t;
    const pausedTravel = r.pos - before;
    r.cruise(v, 60);
    const eng = startEngine();
    feed(eng, r.fixes.filter((f) => f.timestamp <= pauseAt));
    eng.pause(pauseAt);
    feed(eng, r.fixes.filter((f) => f.timestamp > pauseAt && f.timestamp < resumeAt));
    expect(eng.stats(pauseAt + 60_000).pausedTime).toBe(60_000);
    eng.resume(resumeAt);
    feed(eng, r.fixes.filter((f) => f.timestamp >= resumeAt));
    eng.end(r.t);
    const st = eng.stats(r.t);
    const expected = r.pos - pausedTravel;
    expect(Math.abs(st.distance - expected) / expected).toBeLessThan(0.01);
    expect(st.pausedTime).toBe(120_000);
    expect(st.duration).toBe(r.t - T0 - 120_000);
    expect(Math.abs(st.movingTime - 120_000)).toBeLessThanOrEqual(2000);
    expect(st.movingTime + st.stoppedTime).toBe(st.duration);
    expect(eng.s.seg).toBe(1);
    expect(eng.points.some((p) => p.seg === 0) && eng.points.some((p) => p.seg === 1)).toBe(true);
    expect(eng.points.every((p) => p.t <= pauseAt || p.t >= resumeAt)).toBe(true);
  });

  it('ignores duplicate and out-of-order timestamps', () => {
    const v = kmh(45);
    const r = new Route({ seed: 31 }).begin(v).cruise(v, 120);
    const clean = startEngine();
    feed(clean, r.fixes);
    const messy: RawFix[] = [];
    r.fixes.forEach((f, i) => {
      messy.push(f);
      if (i % 5 === 0) messy.push({ ...f }); // exact duplicate
      if (i % 7 === 0 && i > 2) messy.push({ ...r.fixes[i - 2] }); // stale, late delivery
    });
    const eng = startEngine();
    for (const f of messy) {
      eng.ingest(f, f.timestamp);
      eng.tick(f.timestamp);
    }
    expect(eng.stats(r.t).distance).toBeCloseTo(clean.stats(r.t).distance, 6);
    const ts = eng.points.map((p) => p.t);
    expect(ts).toEqual([...ts].sort((a, b) => a - b));
    expect(new Set(ts).size).toBe(ts.length);
  });

  it('max speed ignores a single speed spike', () => {
    const v = kmh(60);
    const r = new Route({ seed: 37 }).begin(v).cruise(v, 120);
    r.fixes[50] = { ...r.fixes[50], speed: 60 }; // 216 km/h reading
    const eng = startEngine();
    feed(eng, r.fixes);
    expect(eng.stats(r.t).maxSpeed).toBeLessThan(v + 0.4);
  });

  it('moving + stopped equals active duration at the end of a mixed trip', () => {
    const v = kmh(40);
    const r = new Route({ seed: 41 })
      .begin()
      .wait(20)
      .ramp(v, 5)
      .cruise(v, 90)
      .ramp(0, 4)
      .wait(70)
      .ramp(v, 5)
      .silent(v, 30)
      .cruise(v, 30)
      .ramp(0, 3)
      .wait(15);
    const eng = startEngine(T0 - 3000); // started a few seconds before the first fix
    feed(eng, r.fixes);
    eng.pause(r.t);
    eng.resume(r.t + 30_000);
    eng.end(r.t + 40_000);
    const st = eng.stats(r.t + 40_000);
    expect(st.movingTime + st.stoppedTime).toBe(st.duration);
    expect(st.duration).toBe(r.t + 40_000 - (T0 - 3000) - 30_000);
    expect(st.pausedTime).toBe(30_000);
    expect(eng.s.stops.length).toBe(1);
  });

  it('can be restored from serialized state', () => {
    const v = kmh(50);
    const r = new Route({ seed: 43 }).begin(v).cruise(v, 120);
    const eng = startEngine();
    feed(eng, r.fixes.slice(0, 60));
    const saved = JSON.parse(JSON.stringify({ state: eng.s, points: eng.points }));
    const eng2 = new TripEngine({}, saved);
    feed(eng2, r.fixes.slice(60));
    expect(Math.abs(eng2.stats(r.t).distance - r.pos) / r.pos).toBeLessThan(0.01);
  });
});

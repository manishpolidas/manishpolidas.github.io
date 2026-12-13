/**
 * Developer-only GPS simulator (enable with localStorage `tmt.simulate = '1'`).
 *
 * Replays a deterministic synthetic drive around Hyderabad that exercises the engine's
 * edge cases: acceleration to 50–70 km/h, a 40 s traffic stop, cruising with gentle turns,
 * GPS jitter (accuracy 5–15 m), one bad-accuracy fix, one teleport spike, a 20 s signal gap,
 * and a 6 minute break. After the script ends it loops (without the initial warm-up).
 *
 * Timing: one fix per real second, stamped with `Date.now()`, because the tracker feeds the
 * engine with `engine.ingest(fix, Date.now())` and the engine relies on fix timestamps and
 * wall clock agreeing. Driving therefore always happens in real time at real speeds (scaling
 * movement instead would look like 300 km/h to the teleport filter). `speedup` only
 * compresses the long break: with speedup 5 the 6 min break lasts 72 s (and is then
 * recorded as a short stop, since it is under the 5 min break threshold).
 */
import type { LocationSource, LocationError } from './location';
import type { RawFix } from './types';

export interface SimOptions {
  /** Compresses the long break by this factor (default 1 = real time). */
  speedup?: number;
  /** PRNG seed for jitter and turns (default 42). */
  seed?: number;
  /** Fix interval in ms (default 1000). */
  intervalMs?: number;
  /** Start position (default Hyderabad, 17.385, 78.4867). */
  start?: { lat: number; lng: number };
}

type Phase =
  | { kind: 'wait'; secs: number; compress?: boolean }
  | { kind: 'drive'; secs: number; kmh: number; events?: boolean };

const SCRIPT: Phase[] = [
  { kind: 'wait', secs: 8 }, // warm-up (only on the first lap)
  { kind: 'drive', secs: 75, kmh: 55 },
  { kind: 'drive', secs: 8, kmh: 0 },
  { kind: 'wait', secs: 40 }, // traffic stop
  { kind: 'drive', secs: 110, kmh: 68, events: true }, // bad fix, teleport, 20 s gap
  { kind: 'drive', secs: 60, kmh: 50 },
  { kind: 'drive', secs: 8, kmh: 0 },
  { kind: 'wait', secs: 360, compress: true }, // break
  { kind: 'drive', secs: 90, kmh: 62 },
  { kind: 'drive', secs: 8, kmh: 0 },
];

const R = 6371008.8;
const M_PER_DEG = (R * Math.PI) / 180;

function mulberry32(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export class SimulatedLocationSource implements LocationSource {
  readonly kind = 'simulated' as const;
  private timer: ReturnType<typeof setInterval> | null = null;
  private readonly speedup: number;
  private readonly intervalMs: number;
  private rnd: () => number;
  private lat: number;
  private lng: number;
  private heading = 35; // degrees from north
  private turnRate = 0; // degrees per second
  private v = 0; // m/s
  private phase = 0;
  private phaseT = 0;

  constructor(opts: SimOptions = {}) {
    this.speedup = Math.max(1, opts.speedup ?? 1);
    this.intervalMs = opts.intervalMs ?? 1000;
    this.rnd = mulberry32(opts.seed ?? 42);
    this.lat = opts.start?.lat ?? 17.385;
    this.lng = opts.start?.lng ?? 78.4867;
  }

  start(onFix: (f: RawFix) => void, _onError: (e: LocationError) => void): void {
    void _onError; // the simulator never fails
    this.stop();
    const emit = () => {
      const f = this.step();
      if (f) onFix({ ...f, timestamp: Date.now() });
    };
    emit();
    this.timer = setInterval(emit, this.intervalMs);
  }

  stop(): void {
    if (this.timer) clearInterval(this.timer);
    this.timer = null;
  }

  /** Advances the simulation by one second; returns the fix to emit, or null (signal gap). */
  step(): Omit<RawFix, 'timestamp'> | null {
    const ph = SCRIPT[this.phase];
    const secs = ph.kind === 'wait' && ph.compress ? Math.max(1, Math.round(ph.secs / this.speedup)) : ph.secs;
    const t = this.phaseT;
    let special: 'bad' | 'spike' | 'gap' | null = null;

    if (ph.kind === 'drive') {
      // Accelerate at ~2 m/s², brake at ~3 m/s².
      const target = ph.kmh / 3.6;
      const dv = target - this.v;
      this.v = Math.max(0, this.v + Math.max(-3, Math.min(2, dv)));
      // Gentle turns: pick a new turn rate every 15 s, heading changes smoothly.
      if (t % 15 === 0) this.turnRate = (this.rnd() * 2 - 1) * 3;
      if (this.v > 1) this.heading = (this.heading + this.turnRate + 360) % 360;
      if (ph.events) {
        if (t === 20) special = 'bad';
        else if (t === 40) special = 'spike';
        else if (t >= 60 && t < 80) special = 'gap';
      }
    } else {
      this.v = 0;
    }

    // Move the true position.
    const h = (this.heading * Math.PI) / 180;
    this.lat += (this.v * Math.cos(h)) / M_PER_DEG;
    this.lng += (this.v * Math.sin(h)) / (M_PER_DEG * Math.cos((this.lat * Math.PI) / 180));

    // Advance the script.
    this.phaseT++;
    if (this.phaseT >= secs) {
      this.phaseT = 0;
      this.phase = this.phase + 1 >= SCRIPT.length ? 1 : this.phase + 1; // loop, skip warm-up
    }

    if (special === 'gap') return null;

    // Observation with noise.
    const accuracy = 5 + this.rnd() * 10;
    let jitter = this.rnd() * accuracy * (this.v > 0 ? 0.3 : 0.8);
    let lat = this.lat;
    let lng = this.lng;
    let acc = accuracy;
    if (special === 'bad') {
      jitter = 250;
      acc = 90;
    } else if (special === 'spike') {
      jitter = 1500;
      acc = 8;
    }
    const ang = this.rnd() * Math.PI * 2;
    lat += (jitter * Math.cos(ang)) / M_PER_DEG;
    lng += (jitter * Math.sin(ang)) / (M_PER_DEG * Math.cos((lat * Math.PI) / 180));
    const speed = this.v > 0 ? Math.max(0, this.v + (this.rnd() * 2 - 1) * 0.4) : this.rnd() * 0.3;
    return {
      lat,
      lng,
      accuracy: Math.round(acc * 10) / 10,
      speed,
      heading: this.v > 1 ? this.heading : null,
      altitude: 540,
    };
  }
}

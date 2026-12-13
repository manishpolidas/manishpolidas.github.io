/**
 * TripEngine: the GPS sampling, filtering and statistics core.
 *
 * It is deliberately free of browser APIs: it receives fixes from any location source
 * (browser Geolocation, a native wrapper such as Capacitor, or a replay/simulator) and
 * a wall clock via `tick(now)`. That keeps it unit-testable and reusable in a future
 * native app.
 *
 * Accuracy rules it implements:
 *  - Fixes with poor horizontal accuracy are not used for distance, speed or the route.
 *  - Duplicate / out-of-order fixes are dropped.
 *  - Teleports (implied speed above `maxPlausibleKmh` beyond the accuracy radius) are
 *    rejected; if several consecutive fixes agree on the new position we re-anchor there
 *    without adding the unknowable distance.
 *  - Stationary jitter does not add distance: while stopped, distance is only counted when
 *    the position has moved further than the combined accuracy of the two fixes.
 *  - Distance is counted from the last *counted* point, never twice for the same stretch.
 *  - Speed comes from the GPS chip (Doppler) when available; otherwise it is derived
 *    from net displacement over a short window. With no usable fix, speed is null (never
 *    invented).
 *  - Max speed uses the median of the last three samples so a single spike is ignored.
 *  - Moving vs stopped uses hysteresis; time during a signal loss is held as "unknown"
 *    and resolved when the signal returns (from the distance covered during the gap).
 */
import { haversine, median } from './geo';
import {
  DEFAULT_SETTINGS,
  type GpsStatus,
  type MotionState,
  type RawFix,
  type Stop,
  type TrackPoint,
  type TrackerSettings,
  type TripPhase,
  type TripStats,
} from './types';

/** GPS-reported speed, or null when absent/invalid (iOS reports -1 for "unknown"). */
function cleanSpeed(v: number | null | undefined): number | null {
  return v != null && Number.isFinite(v) && v >= 0 ? v : null;
}

interface Anchor {
  lat: number;
  lng: number;
  t: number;
  accuracy: number;
}

interface StationaryCandidate {
  since: number;
  wLat: number;
  wLng: number;
  w: number;
  recorded: boolean;
  /** Fix time at which the current run of "speed above the stopped threshold" began (departure). */
  leaving?: number | null;
}

/** Everything needed to restore an engine after a crash/reload (points are stored separately). */
export interface EngineState {
  phase: TripPhase;
  settings: TrackerSettings;
  startTime: number;
  endTime: number | null;
  seq: number;
  seg: number;
  anchor: Anchor | null;
  lastCounted: Anchor | null;
  lastStored: Anchor | null;
  lastGoodFixAt: number; // wall clock of last usable fix
  lastAnyFixAt: number; // wall clock of last fix of any quality
  lastAccuracy: number | null;
  reanchor: 'none' | 'pause' | 'start';
  distance: number;
  movingTime: number;
  stoppedTime: number;
  unknownTime: number;
  pausedTime: number;
  pauseStartedAt: number | null;
  lastAccountAt: number;
  motion: MotionState;
  speed: number | null;
  speedSamples: number[];
  recent: Anchor[];
  maxSpeed: number;
  jumpCandidates: Anchor[];
  stationary: StationaryCandidate | null;
  stops: Stop[];
  lastFix: RawFix | null;
}

export interface EngineSnapshot {
  phase: TripPhase;
  gps: GpsStatus;
  motion: MotionState;
  /** m/s; null when we do not have a trustworthy current value. */
  currentSpeed: number | null;
  accuracy: number | null;
  lastFix: RawFix | null;
  stats: TripStats;
  stops: Stop[];
  ongoingStop: Stop | null;
  startTime: number;
  endTime: number | null;
  pointCount: number;
  seg: number;
}

export class TripEngine {
  s: EngineState;
  points: TrackPoint[];
  private pending: TrackPoint[] = [];

  constructor(settings: Partial<TrackerSettings> = {}, restore?: { state: EngineState; points: TrackPoint[] }) {
    if (restore) {
      this.s = restore.state;
      this.s.settings = { ...DEFAULT_SETTINGS, ...restore.state.settings, ...settings };
      this.points = restore.points;
    } else {
      this.s = TripEngine.blank({ ...DEFAULT_SETTINGS, ...settings });
      this.points = [];
    }
  }

  static blank(settings: TrackerSettings): EngineState {
    return {
      phase: 'idle',
      settings,
      startTime: 0,
      endTime: null,
      seq: 0,
      seg: 0,
      anchor: null,
      lastCounted: null,
      lastStored: null,
      lastGoodFixAt: 0,
      lastAnyFixAt: 0,
      lastAccuracy: null,
      reanchor: 'start',
      distance: 0,
      movingTime: 0,
      stoppedTime: 0,
      unknownTime: 0,
      pausedTime: 0,
      pauseStartedAt: null,
      lastAccountAt: 0,
      motion: 'unknown',
      speed: null,
      speedSamples: [],
      recent: [],
      maxSpeed: 0,
      jumpCandidates: [],
      stationary: null,
      stops: [],
      lastFix: null,
    };
  }

  // ---------------------------------------------------------------- lifecycle

  start(now: number) {
    const s = this.s;
    Object.assign(s, TripEngine.blank(s.settings), {
      phase: 'recording' as TripPhase,
      startTime: now,
      lastAccountAt: now,
      lastFix: s.lastFix,
      lastAnyFixAt: s.lastAnyFixAt,
      lastAccuracy: s.lastAccuracy,
    });
    this.points = [];
    this.pending = [];
  }

  pause(now: number) {
    const s = this.s;
    if (s.phase !== 'recording') return;
    this.account(now);
    this.closeStationary(now, true);
    s.phase = 'paused';
    s.pauseStartedAt = now;
    s.motion = 'unknown';
    s.speed = null;
    s.reanchor = 'pause';
  }

  resume(now: number) {
    const s = this.s;
    if (s.phase !== 'paused') return;
    s.pausedTime += now - (s.pauseStartedAt ?? now);
    s.pauseStartedAt = null;
    s.phase = 'recording';
    s.lastAccountAt = now;
    s.speedSamples = [];
    s.recent = [];
  }

  end(now: number) {
    const s = this.s;
    if (s.phase === 'paused') this.resume(now);
    if (s.phase !== 'recording') return;
    this.account(now);
    // Time still unresolved at the end (signal lost before ending) counts as stopped:
    // we have no evidence of movement.
    s.stoppedTime += s.unknownTime;
    s.unknownTime = 0;
    // A stop still in progress at the end is the destination, not a stop along the way.
    s.stationary = null;
    s.phase = 'ended';
    s.endTime = now;
    s.speed = null;
  }

  // ---------------------------------------------------------------- time

  private gpsLost(now: number) {
    const s = this.s;
    return !s.lastGoodFixAt || now - s.lastGoodFixAt > s.settings.signalLostSeconds * 1000;
  }

  /** Attribute wall-clock time since the last call to moving / stopped / unknown. */
  private account(now: number) {
    const s = this.s;
    if (s.phase !== 'recording') {
      s.lastAccountAt = now;
      return;
    }
    let from = s.lastAccountAt;
    if (now <= from) return;
    // Time up to the moment the signal counted as lost belongs to the current motion state;
    // anything after that is unknown until the signal returns. Splitting here (instead of
    // judging the whole interval by its end) makes the result independent of tick frequency.
    const lostAt = s.lastGoodFixAt ? s.lastGoodFixAt + s.settings.signalLostSeconds * 1000 : -Infinity;
    if (s.motion !== 'unknown' && from < lostAt) {
      const known = Math.min(now, lostAt) - from;
      if (s.motion === 'moving') s.movingTime += known;
      else s.stoppedTime += known;
      from += known;
    }
    if (now > from) s.unknownTime += now - from;
    s.lastAccountAt = now;
  }

  tick(now: number) {
    const s = this.s;
    this.account(now);
    if (s.phase === 'recording' && this.gpsLost(now)) {
      s.speed = null;
    }
    if (s.phase === 'recording' && s.stationary && !s.stationary.recorded) {
      if (now - s.stationary.since >= s.settings.stopMinSeconds * 1000 && !this.gpsLost(now)) {
        s.stationary.recorded = true;
      }
    }
  }

  // ---------------------------------------------------------------- fixes

  /** Feed one fix. `now` is the wall clock (defaults to the fix timestamp). */
  ingest(fix: RawFix, now: number = fix.timestamp) {
    const s = this.s;
    const cfg = s.settings;
    if (!isFinite(fix.lat) || !isFinite(fix.lng) || Math.abs(fix.lat) > 90 || Math.abs(fix.lng) > 180) return;
    s.lastFix = fix;
    s.lastAnyFixAt = now;
    s.lastAccuracy = fix.accuracy;

    if (s.phase !== 'recording') return;
    if (s.anchor && fix.timestamp <= s.anchor.t) return; // duplicate / stale / out-of-order
    const lastCand = s.jumpCandidates[s.jumpCandidates.length - 1];
    if (lastCand && fix.timestamp <= lastCand.t) return;

    this.account(now);

    if (!(fix.accuracy > 0) || fix.accuracy > cfg.maxAccuracy) return; // too inaccurate to use

    const reported = cleanSpeed(fix.speed);
    const here: Anchor = { lat: fix.lat, lng: fix.lng, t: fix.timestamp, accuracy: fix.accuracy };
    const wasLost = this.gpsLost(now);

    // ---- first usable fix, or first after a pause: (re)anchor, no distance
    if (!s.anchor || s.reanchor !== 'none') {
      const afterPause = s.reanchor === 'pause';
      s.unknownTime && this.resolveUnknown(reported != null && reported * 3.6 >= cfg.movingSpeedKmh);
      if (afterPause && this.points.length) s.seg++;
      s.reanchor = 'none';
      s.anchor = s.lastCounted = here;
      s.lastGoodFixAt = now;
      s.jumpCandidates = [];
      s.recent = [here];
      s.speedSamples = [];
      s.motion = reported != null && reported * 3.6 >= cfg.movingSpeedKmh ? 'moving' : 'stopped';
      s.speed = reported == null ? null : s.motion === 'stopped' ? 0 : reported;
      s.stationary = null;
      if (s.motion === 'stopped') this.beginStationary(here);
      this.store(here, s.speed, true);
      return;
    }

    const a = s.anchor;
    const dt = (here.t - a.t) / 1000;
    const d = haversine(a.lat, a.lng, here.lat, here.lng);
    const implied = d / Math.max(dt, 0.001);
    const noise = a.accuracy + here.accuracy;
    const maxMs = cfg.maxPlausibleKmh / 3.6;

    // ---- teleport filter
    if (implied > maxMs && d > noise) {
      s.jumpCandidates.push(here);
      const c = s.jumpCandidates;
      if (c.length >= 3) {
        // The last three candidates must agree with each other (plausible speeds between them).
        let consistent = true;
        for (let i = c.length - 2; i < c.length; i++) {
          const x = c[i - 1];
          const y = c[i];
          const hop = haversine(x.lat, x.lng, y.lat, y.lng);
          if (hop / Math.max((y.t - x.t) / 1000, 0.001) > maxMs && hop > x.accuracy + y.accuracy) consistent = false;
        }
        if (consistent) {
          // The new location is real (e.g. the old anchor was the outlier): restart there,
          // as a new segment, without inventing the distance in between.
          if (s.unknownTime) this.resolveUnknown(true);
          s.seg++;
          s.anchor = s.lastCounted = here;
          s.lastGoodFixAt = now;
          s.jumpCandidates = [];
          s.recent = [here];
          s.speedSamples = [];
          this.closeStationary(here.t, false);
          s.motion = reported != null && reported * 3.6 >= cfg.movingSpeedKmh ? 'moving' : 'stopped';
          s.speed = reported == null ? null : s.motion === 'stopped' ? 0 : reported;
          if (s.motion === 'stopped') this.beginStationary(here);
          this.store(here, s.speed, true);
        } else if (c.length > 6) {
          c.splice(0, c.length - 3);
        }
      }
      return;
    }
    s.jumpCandidates = [];

    // ---- returning from a signal gap
    const gap = wasLost && dt > cfg.signalLostSeconds;
    if (gap) {
      const movedDuringGap = d > Math.max(50, noise) && implied * 3.6 >= cfg.stoppedSpeedKmh;
      this.resolveUnknown(movedDuringGap);
      if (movedDuringGap) {
        // We cannot know the road taken during the gap. Count the straight line (a lower
        // bound) and start a new segment so the map shows the gap honestly.
        s.distance += haversine(s.lastCounted!.lat, s.lastCounted!.lng, here.lat, here.lng);
        s.lastCounted = here;
        this.closeStationary(a.t, false);
        s.seg++;
        // We know we travelled; the speed of this fix (if any) decides below whether we
        // are still moving now.
        s.motion = 'moving';
      } else if (s.motion === 'moving') {
        // We were moving but are where we lost the signal: we stopped there.
        this.beginStationary(a, a.t);
        s.motion = 'stopped';
      }
      s.recent = [];
      s.speedSamples = [];
    }
    s.lastGoodFixAt = now;

    // ---- speed
    s.recent.push(here);
    while (s.recent.length > 2 && here.t - s.recent[0].t > 6000) s.recent.shift();
    let speed: number | null = reported;
    // Derived speeds over a short window are dominated by position noise: they may drive
    // the display and motion state, but only well-founded values feed the max speed.
    let trustworthy = speed != null;
    if (speed == null) {
      const r = s.recent;
      const o = r[0];
      const wdt = (here.t - o.t) / 1000;
      if (wdt >= 2) {
        const net = haversine(o.lat, o.lng, here.lat, here.lng);
        let path = 0;
        for (let i = 1; i < r.length; i++) path += haversine(r[i - 1].lat, r[i - 1].lng, r[i].lat, r[i].lng);
        // Net displacement within the position uncertainty is indistinguishable from
        // standing still, and jitter zig-zags (long path, small net) while real travel is
        // roughly straight over a few seconds.
        const moved = net > Math.max(o.accuracy, here.accuracy) && net >= 0.5 * path;
        speed = moved ? net / wdt : 0;
        trustworthy = wdt >= 5;
      } else if (!gap) {
        speed = s.speed; // not enough history yet: keep the previous value
      }
    }

    // ---- motion state with hysteresis
    const kmh = speed != null ? speed * 3.6 : null;
    const prev = s.motion;
    if (kmh != null) {
      if (prev === 'moving') {
        if (kmh < cfg.stoppedSpeedKmh) s.motion = 'stopped';
      } else {
        // Leaving a stop needs both speed and displacement from the stop's centre beyond
        // the noise radius, so jitter and Doppler-speed noise while parked are ignored.
        const st = s.stationary;
        const fromStop = st ? haversine(st.wLat / st.w, st.wLng / st.w, here.lat, here.lng) : Infinity;
        const radius = Math.max(20, 1.5 * here.accuracy);
        const leaving =
          fromStop > radius &&
          (kmh >= cfg.movingSpeedKmh || (kmh >= cfg.stoppedSpeedKmh && fromStop > 2.5 * radius)); // crawling
        s.motion = leaving ? 'moving' : 'stopped';
      }
    }

    // While stopped, show 0 instead of jitter.
    s.speed = speed == null ? null : s.motion === 'stopped' ? 0 : speed;

    if (s.motion === 'stopped') {
      if (prev !== 'stopped' || !s.stationary) this.beginStationary(here, prev === 'moving' ? this.arrivalTime(here) : here.t);
      else this.addStationary(here);
      const st = s.stationary!;
      if (kmh != null && kmh >= cfg.stoppedSpeedKmh) st.leaving = st.leaving ?? here.t;
      else if (kmh != null) st.leaving = null;
    } else if (prev === 'stopped' && s.motion === 'moving') {
      this.closeStationary(here.t, false, true);
    }

    // ---- max speed (spike-resistant)
    if (speed != null && trustworthy && s.motion === 'moving') {
      s.speedSamples.push(speed);
      if (s.speedSamples.length > 3) s.speedSamples.shift();
      if (s.speedSamples.length === 3) s.maxSpeed = Math.max(s.maxSpeed, median(s.speedSamples));
    }

    // ---- distance (never double counted: always measured from the last counted point)
    // While stopped nothing is counted; the stretch from the last counted point is picked
    // up in one piece when movement resumes, so jitter at a stop never adds distance and
    // nothing real is lost.
    if (s.motion === 'moving') {
      const lc = s.lastCounted!;
      s.distance += haversine(lc.lat, lc.lng, here.lat, here.lng);
      s.lastCounted = here;
    }

    s.anchor = here;
    this.store(here, s.speed, prev !== s.motion || gap);
  }

  private resolveUnknown(asMoving: boolean) {
    const s = this.s;
    if (asMoving) s.movingTime += s.unknownTime;
    else s.stoppedTime += s.unknownTime;
    s.unknownTime = 0;
  }

  // ---------------------------------------------------------------- stops

  private beginStationary(p: Anchor, since: number = p.t) {
    const s = this.s;
    const w = 1 / (p.accuracy * p.accuracy);
    s.stationary = { since, wLat: p.lat * w, wLng: p.lng * w, w, recorded: false, leaving: null };
    // Time between the real arrival and the detection was booked as moving: move it.
    const shift = Math.min(Math.max(0, p.t - since), s.movingTime);
    s.movingTime -= shift;
    s.stoppedTime += shift;
  }

  /**
   * When a stop is detected (possibly a few seconds late with derived speeds), the arrival
   * is the earliest recent fix that is already at the stop position.
   */
  private arrivalTime(here: Anchor): number {
    const r = this.s.recent;
    let t = here.t;
    for (let i = r.length - 2; i >= 0; i--) {
      if (haversine(r[i].lat, r[i].lng, here.lat, here.lng) > Math.max(5, here.accuracy)) break;
      t = r[i].t;
    }
    return t;
  }

  private addStationary(p: Anchor) {
    const st = this.s.stationary;
    if (!st) return this.beginStationary(p);
    const w = 1 / (p.accuracy * p.accuracy);
    st.wLat += p.lat * w;
    st.wLng += p.lng * w;
    st.w += w;
    if (!st.recorded && p.t - st.since >= this.s.settings.stopMinSeconds * 1000) st.recorded = true;
  }

  /**
   * Ends the current stationary period. With `departed`, the departure is backdated to
   * the first fix of the final run of above-threshold speeds (motion detection needs the
   * vehicle to clear the noise radius first) and that time is re-booked as moving.
   */
  private closeStationary(at: number, force: boolean, departed = false) {
    const s = this.s;
    const st = s.stationary;
    s.stationary = null;
    if (!st) return;
    let departure = at;
    if (departed && st.leaving != null && st.leaving < at && st.leaving >= st.since) {
      departure = st.leaving;
      const shift = Math.min(at - departure, s.stoppedTime);
      s.stoppedTime -= shift;
      s.movingTime += shift;
    }
    const duration = departure - st.since;
    if (duration >= s.settings.stopMinSeconds * 1000 && (st.recorded || force || departed)) {
      s.stops.push({
        lat: st.wLat / st.w,
        lng: st.wLng / st.w,
        arrival: st.since,
        departure,
        duration,
        kind: duration >= s.settings.breakMinSeconds * 1000 ? 'break' : 'short',
      });
    }
  }

  // ---------------------------------------------------------------- route

  private store(p: Anchor, speed: number | null, force: boolean) {
    const s = this.s;
    const last = s.lastStored;
    if (!force && last) {
      const d = haversine(last.lat, last.lng, p.lat, p.lng);
      const dt = p.t - last.t;
      const keep = s.motion === 'moving' ? d >= 3 && dt >= 900 : dt >= 30000 || d > Math.max(25, 2 * p.accuracy);
      if (!keep) return;
    }
    const pt: TrackPoint = {
      seq: s.seq++,
      lat: p.lat,
      lng: p.lng,
      speed,
      accuracy: Math.round(p.accuracy * 10) / 10,
      t: p.t,
      seg: s.seg,
    };
    s.lastStored = p;
    this.points.push(pt);
    this.pending.push(pt);
  }

  /** Points recorded since the last call (for incremental persistence / upload). */
  drainNewPoints(): TrackPoint[] {
    const out = this.pending;
    this.pending = [];
    return out;
  }

  // ---------------------------------------------------------------- read

  gpsStatus(now: number, permission: 'granted' | 'denied' | 'prompt' | 'unavailable' = 'granted'): GpsStatus {
    const s = this.s;
    if (permission === 'denied') return 'denied';
    if (permission === 'unavailable') return 'unavailable';
    if (!s.lastAnyFixAt) return s.phase === 'idle' ? 'off' : 'acquiring';
    if (now - s.lastAnyFixAt > s.settings.signalLostSeconds * 1000) return 'lost';
    const acc = s.lastAccuracy ?? Infinity;
    if (acc <= 12) return 'good';
    if (acc <= s.settings.maxAccuracy) return 'fair';
    return 'poor';
  }

  ongoingStop(now: number): Stop | null {
    const st = this.s.stationary;
    if (!st || !st.recorded || this.s.phase !== 'recording') return null;
    const duration = now - st.since;
    return {
      lat: st.wLat / st.w,
      lng: st.wLng / st.w,
      arrival: st.since,
      departure: null,
      duration,
      kind: duration >= this.s.settings.breakMinSeconds * 1000 ? 'break' : 'short',
    };
  }

  stats(now: number): TripStats {
    const s = this.s;
    let duration = 0;
    if (s.phase !== 'idle') {
      const end = s.phase === 'ended' ? (s.endTime ?? now) : s.phase === 'paused' ? (s.pauseStartedAt ?? now) : now;
      duration = Math.max(0, end - s.startTime - s.pausedTime);
    }
    const pausedTime = s.pausedTime + (s.phase === 'paused' && s.pauseStartedAt ? now - s.pauseStartedAt : 0);
    const moving = s.movingTime;
    return {
      distance: s.distance,
      movingTime: moving,
      stoppedTime: s.stoppedTime,
      pausedTime,
      duration,
      maxSpeed: s.maxSpeed,
      avgSpeed: duration > 0 ? s.distance / (duration / 1000) : 0,
      movingAvgSpeed: moving > 0 ? s.distance / (moving / 1000) : 0,
    };
  }

  snapshot(now: number, permission?: 'granted' | 'denied' | 'prompt' | 'unavailable'): EngineSnapshot {
    const s = this.s;
    const gps = this.gpsStatus(now, permission);
    const ongoing = this.ongoingStop(now);
    return {
      phase: s.phase,
      gps,
      motion: s.phase === 'recording' && this.gpsLost(now) ? 'unknown' : s.motion,
      currentSpeed: gps === 'lost' || gps === 'off' || gps === 'acquiring' ? null : s.phase === 'recording' ? s.speed : cleanSpeed(s.lastFix?.speed),
      accuracy: s.lastAccuracy,
      lastFix: s.lastFix,
      stats: this.stats(now),
      stops: s.stops,
      ongoingStop: ongoing,
      startTime: s.startTime,
      endTime: s.endTime,
      pointCount: this.points.length,
      seg: s.seg,
    };
  }
}

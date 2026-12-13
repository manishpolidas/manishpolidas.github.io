/**
 * Live trip runtime: owns the location source, the TripEngine, the screen wake lock and
 * persistence.
 *
 * Crash safety: every few seconds (and whenever the page is hidden) new route points are
 * appended to IndexedDB and the engine state is checkpointed, so a browser crash or reload
 * loses at most a few seconds. On reload the trip is restored and recording continues.
 * When signed in, points are also queued in an IndexedDB outbox and uploaded to Supabase
 * in batches, so the trip survives even if the phone is lost.
 */
import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { TripEngine, type EngineState } from '../lib/engine';
import { getTrackerSettings } from '../lib/config';
import { BrowserLocationSource, queryPermission, type LocationSource } from '../lib/location';
import { SimulatedLocationSource } from '../lib/sim';
import { clearActive, loadActive, loadPoints, outboxAdd, outboxRemove, outboxTake, saveActive } from '../lib/localdb';
import { reverseGeocode } from '../lib/geocode';
import { haversine } from '../lib/geo';
import type { RawFix, Stop, TripSummary } from '../lib/types';
import { useAuth } from './AuthContext';
import type { Permission, TrackerApi } from './tracker.types';

interface ActiveRecord {
  tripId: string;
  state: EngineState;
  startPlace: string | null;
  simulated: boolean;
  savedAt: number;
}

const Ctx = createContext<TrackerApi | null>(null);
const CHECKPOINT_MS = 5000;

function uuid() {
  return crypto.randomUUID?.() ?? 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, (c) => {
    const r = (Math.random() * 16) | 0;
    return (c === 'x' ? r : (r & 0x3) | 0x8).toString(16);
  });
}

export function TrackerProvider({ children }: { children: ReactNode }) {
  const { repo, localRepo, notifyChanged } = useAuth();
  const engineRef = useRef<TripEngine>(new TripEngine(getTrackerSettings()));
  const sourceRef = useRef<LocationSource | null>(null);
  const tripIdRef = useRef<string | null>(null);
  const wakeRef = useRef<WakeLockSentinel | null>(null);
  const placeRef = useRef<{ lat: number; lng: number; at: number } | null>(null);
  const startPlaceRef = useRef<string | null>(null);
  const flushing = useRef(false);
  const repoRef = useRef(repo);
  repoRef.current = repo;

  const [, setRender] = useState(0);
  const rerender = useCallback(() => setRender((n) => (n + 1) & 0xffff), []);
  const [permission, setPermission] = useState<Permission>('prompt');
  const [wakeLock, setWakeLock] = useState(false);
  const [currentPlace, setCurrentPlace] = useState<string | null>(null);
  const [startPlace, setStartPlace] = useState<string | null>(null);
  const [simulated, setSimulated] = useState(false);
  const [tripId, setTripId] = useState<string | null>(null);

  // ------------------------------------------------------------ wake lock
  const acquireWake = useCallback(async () => {
    try {
      if (!('wakeLock' in navigator) || document.visibilityState !== 'visible') return;
      if (wakeRef.current && !wakeRef.current.released) return;
      const s = await navigator.wakeLock.request('screen');
      wakeRef.current = s;
      setWakeLock(true);
      s.addEventListener('release', () => setWakeLock(false));
    } catch {
      setWakeLock(false);
    }
  }, []);
  const releaseWake = useCallback(() => {
    wakeRef.current?.release().catch(() => {});
    wakeRef.current = null;
    setWakeLock(false);
  }, []);

  // ------------------------------------------------------------ places
  const maybeGeocode = useCallback((fix: RawFix) => {
    const last = placeRef.current;
    const now = Date.now();
    if (last && now - last.at < 60000 && haversine(last.lat, last.lng, fix.lat, fix.lng) < 400) return;
    if (last && now - last.at < 15000) return;
    placeRef.current = { lat: fix.lat, lng: fix.lng, at: now };
    reverseGeocode(fix.lat, fix.lng).then((name) => {
      if (name) setCurrentPlace(name);
      if (name && !startPlaceRef.current && tripIdRef.current && engineRef.current.points.length) {
        const p0 = engineRef.current.points[0];
        if (haversine(p0.lat, p0.lng, fix.lat, fix.lng) < 500) {
          startPlaceRef.current = name;
          setStartPlace(name);
        }
      }
    });
  }, []);

  // ------------------------------------------------------------ persistence
  const checkpoint = useCallback(async () => {
    const id = tripIdRef.current;
    const eng = engineRef.current;
    if (!id || flushing.current) return;
    if (eng.s.phase !== 'recording' && eng.s.phase !== 'paused') return;
    flushing.current = true;
    try {
      const pts = eng.drainNewPoints();
      if (pts.length) {
        await localRepo.appendPoints(id, pts);
        if (repoRef.current.kind === 'cloud') await outboxAdd(id, pts);
      }
      const rec: ActiveRecord = {
        tripId: id,
        state: eng.s,
        startPlace: startPlaceRef.current,
        simulated: sourceRef.current?.kind === 'simulated',
        savedAt: Date.now(),
      };
      await saveActive(rec);
    } catch (e) {
      console.warn('checkpoint failed', e);
    } finally {
      flushing.current = false;
    }
    void uploadOutbox(id);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [localRepo]);

  const uploading = useRef(false);
  const uploadOutbox = useCallback(async (id: string) => {
    const r = repoRef.current;
    if (r.kind !== 'cloud' || uploading.current || !navigator.onLine) return;
    uploading.current = true;
    try {
      for (let i = 0; i < 20; i++) {
        const batch = await outboxTake(id, 500);
        if (!batch.length) break;
        await r.appendPoints(id, batch);
        await outboxRemove(id, batch.map((p) => p.seq));
      }
    } catch (e) {
      console.warn('upload deferred', e);
    } finally {
      uploading.current = false;
    }
  }, []);

  // ------------------------------------------------------------ location
  const onFix = useCallback(
    (fix: RawFix) => {
      engineRef.current.ingest(fix, Date.now());
      setPermission('granted');
      maybeGeocode(fix);
      rerender();
    },
    [maybeGeocode, rerender],
  );

  const startSource = useCallback(() => {
    sourceRef.current?.stop();
    const sim = localStorage.getItem('tmt.simulate') === '1';
    setSimulated(sim);
    const src: LocationSource = sim ? new SimulatedLocationSource() : new BrowserLocationSource();
    sourceRef.current = src;
    src.start(onFix, (err) => {
      if (err.code === 'denied') setPermission('denied');
      else if (err.code === 'unavailable') setPermission((p) => (p === 'granted' ? p : 'unavailable'));
      rerender();
    });
  }, [onFix, rerender]);

  const stopSource = useCallback(() => {
    sourceRef.current?.stop();
    sourceRef.current = null;
  }, []);

  // ------------------------------------------------------------ restore after crash/reload
  useEffect(() => {
    let cancelled = false;
    queryPermission().then((p) => !cancelled && setPermission(p));
    (async () => {
      const rec = (await loadActive()) as ActiveRecord | null;
      if (cancelled || !rec?.tripId || !rec.state) return;
      if (rec.state.phase !== 'recording' && rec.state.phase !== 'paused') {
        await clearActive();
        return;
      }
      const points = await loadPoints(rec.tripId);
      if (cancelled) return;
      engineRef.current = new TripEngine(getTrackerSettings(), { state: rec.state, points });
      tripIdRef.current = rec.tripId;
      setTripId(rec.tripId);
      startPlaceRef.current = rec.startPlace;
      setStartPlace(rec.startPlace);
      if (rec.simulated) localStorage.setItem('tmt.simulate', '1');
      startSource();
      void acquireWake();
      rerender();
    })();
    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // ------------------------------------------------------------ clock + checkpoint loop
  const phase = engineRef.current.s.phase;
  const active = phase === 'recording' || phase === 'paused';
  useEffect(() => {
    if (!active) return;
    const t = setInterval(() => {
      engineRef.current.tick(Date.now());
      rerender();
    }, 1000);
    const c = setInterval(() => void checkpoint(), CHECKPOINT_MS);
    const onVis = () => {
      if (document.visibilityState === 'hidden') void checkpoint();
      else {
        void acquireWake();
        engineRef.current.tick(Date.now());
        rerender();
      }
    };
    const onOnline = () => tripIdRef.current && void uploadOutbox(tripIdRef.current);
    document.addEventListener('visibilitychange', onVis);
    window.addEventListener('pagehide', checkpoint);
    window.addEventListener('online', onOnline);
    return () => {
      clearInterval(t);
      clearInterval(c);
      document.removeEventListener('visibilitychange', onVis);
      window.removeEventListener('pagehide', checkpoint);
      window.removeEventListener('online', onOnline);
    };
  }, [active, checkpoint, acquireWake, uploadOutbox, rerender]);

  // ------------------------------------------------------------ actions
  const summaryOf = useCallback((id: string, name: string, endPlace: string | null): TripSummary => {
    const eng = engineRef.current;
    const now = Date.now();
    const pts = eng.points;
    const first = pts[0];
    const last = pts[pts.length - 1];
    const done = eng.s.phase === 'ended';
    return {
      id,
      name,
      notes: '',
      status: done ? 'completed' : 'recording',
      startTime: eng.s.startTime,
      endTime: done ? eng.s.endTime : null,
      startLocation: startPlaceRef.current,
      endLocation: endPlace,
      startLat: first?.lat ?? null,
      startLng: first?.lng ?? null,
      endLat: done ? (last?.lat ?? null) : null,
      endLng: done ? (last?.lng ?? null) : null,
      stats: eng.stats(now),
      stopCount: eng.s.stops.length,
      createdAt: eng.s.startTime,
    };
  }, []);

  const start = useCallback(async () => {
    const eng = new TripEngine(getTrackerSettings());
    engineRef.current = eng;
    const id = uuid();
    tripIdRef.current = id;
    setTripId(id);
    startPlaceRef.current = null;
    setStartPlace(null);
    placeRef.current = null;
    eng.start(Date.now());
    startSource(); // the permission prompt appears here, only when the user starts a trip
    void acquireWake();
    rerender();
    const summary = summaryOf(id, 'Trip in progress', null);
    try {
      await localRepo.beginTrip(summary);
    } catch (e) {
      console.warn(e);
    }
    if (repoRef.current.kind === 'cloud') repoRef.current.beginTrip(summary).catch((e) => console.warn('cloud begin deferred', e));
    await checkpoint();
  }, [acquireWake, checkpoint, localRepo, rerender, startSource, summaryOf]);

  const pause = useCallback(() => {
    engineRef.current.pause(Date.now());
    void checkpoint();
    rerender();
  }, [checkpoint, rerender]);

  const resume = useCallback(() => {
    engineRef.current.resume(Date.now());
    void acquireWake();
    void checkpoint();
    rerender();
  }, [acquireWake, checkpoint, rerender]);

  const finish = useCallback(() => {
    stopSource();
    releaseWake();
    tripIdRef.current = null;
    setTripId(null);
    engineRef.current = new TripEngine(getTrackerSettings());
    rerender();
  }, [releaseWake, rerender, stopSource]);

  const end = useCallback(
    async (name: string) => {
      const id = tripIdRef.current;
      if (!id) throw new Error('No active trip');
      const eng = engineRef.current;
      await checkpoint(); // persist the final points first
      eng.end(Date.now());
      stopSource();
      const rest = eng.drainNewPoints();
      if (rest.length) await localRepo.appendPoints(id, rest);

      const pts = eng.points;
      const last = pts[pts.length - 1];
      const withTimeout = <T,>(p: Promise<T>, ms: number) =>
        Promise.race([p, new Promise<null>((r) => setTimeout(() => r(null), ms))]);
      const endPlace = last ? await withTimeout(reverseGeocode(last.lat, last.lng), 6000) : null;
      if (!startPlaceRef.current && pts[0]) startPlaceRef.current = await withTimeout(reverseGeocode(pts[0].lat, pts[0].lng), 6000);

      // Label the first stops (others are resolved lazily on the trip page).
      const stops: Stop[] = eng.s.stops.map((s) => ({ ...s }));
      await withTimeout(
        (async () => {
          for (const s of stops.slice(0, 10)) s.label = await reverseGeocode(s.lat, s.lng);
        })(),
        10000,
      );

      const fallbackName =
        startPlaceRef.current && endPlace && startPlaceRef.current !== endPlace
          ? `${startPlaceRef.current.split(',')[0]} to ${endPlace.split(',')[0]}`
          : `Trip on ${new Date(eng.s.startTime).toLocaleDateString(undefined, { day: 'numeric', month: 'short' })}`;
      const summary = summaryOf(id, name.trim() || fallbackName, endPlace);

      let savedTo = localRepo;
      if (repoRef.current.kind === 'cloud') {
        try {
          const cloud = repoRef.current;
          await cloud.beginTrip({ ...summary, status: 'recording' }).catch(() => {});
          await uploadOutbox(id);
          // Make sure every point is uploaded (outbox may have been partially flushed).
          await cloud.appendPoints(id, pts);
          await cloud.completeTrip(summary, stops);
          savedTo = cloud;
          await localRepo.deleteTrip(id).catch(() => {});
          await outboxRemove(id, pts.map((p) => p.seq)).catch(() => {});
        } catch (e) {
          console.warn('cloud save failed, keeping on device', e);
        }
      }
      if (savedTo === localRepo) await localRepo.completeTrip(summary, stops);
      await clearActive();
      finish();
      notifyChanged();
      return id;
    },
    [checkpoint, finish, localRepo, notifyChanged, stopSource, summaryOf, uploadOutbox],
  );

  const discard = useCallback(async () => {
    const id = tripIdRef.current;
    if (id) {
      await localRepo.deleteTrip(id).catch(() => {});
      if (repoRef.current.kind === 'cloud') await repoRef.current.deleteTrip(id).catch(() => {});
      await outboxTake(id, 100000).then((b) => outboxRemove(id, b.map((p) => p.seq))).catch(() => {});
    }
    await clearActive();
    finish();
    notifyChanged();
  }, [finish, localRepo, notifyChanged]);

  const eng = engineRef.current;
  const snapshot = eng.snapshot(Date.now(), permission);
  const api: TrackerApi = {
    snapshot,
    points: eng.points,
    tripId,
    permission,
    wakeLock,
    currentPlace,
    startPlace,
    simulated,
    start,
    pause,
    resume,
    end,
    discard,
  };
  // points array identity changes only when it grows, so maps can update cheaply
  const memoPoints = useMemo(() => eng.points.slice(), [eng.points.length, eng]); // eslint-disable-line react-hooks/exhaustive-deps
  api.points = memoPoints;
  return <Ctx.Provider value={api}>{children}</Ctx.Provider>;
}

export function useTracker(): TrackerApi {
  const v = useContext(Ctx);
  if (!v) throw new Error('useTracker outside TrackerProvider');
  return v;
}

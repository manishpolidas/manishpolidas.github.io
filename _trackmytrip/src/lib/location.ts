/**
 * Location sources. The tracker only depends on the `LocationSource` interface so a native
 * build (e.g. Capacitor background-geolocation, which keeps running with the screen off)
 * can plug in later without touching the engine or UI.
 */
import type { RawFix } from './types';

export type LocationErrorCode = 'denied' | 'unavailable' | 'timeout';
export interface LocationError {
  code: LocationErrorCode;
  message: string;
}

export interface LocationSource {
  readonly kind: 'browser' | 'simulated' | 'native';
  start(onFix: (f: RawFix) => void, onError: (e: LocationError) => void): void;
  stop(): void;
}

export type LocationPermission = 'granted' | 'denied' | 'prompt' | 'unavailable';

const finiteOrNull = (v: number | null | undefined): number | null =>
  v != null && Number.isFinite(v) ? v : null;

/** Map a browser GeolocationPosition to a RawFix. */
export function positionToFix(p: GeolocationPosition): RawFix {
  const c = p.coords;
  const speed = finiteOrNull(c.speed);
  const heading = finiteOrNull(c.heading);
  return {
    lat: c.latitude,
    lng: c.longitude,
    accuracy: c.accuracy,
    // iOS reports -1 (and some browsers NaN) when unknown.
    speed: speed != null && speed >= 0 ? speed : null,
    heading: heading != null && heading >= 0 ? heading : null,
    altitude: finiteOrNull(c.altitude),
    timestamp: Number.isFinite(p.timestamp) && p.timestamp > 0 ? p.timestamp : Date.now(),
  };
}

function mapError(e: GeolocationPositionError): LocationError {
  // Codes: 1 PERMISSION_DENIED, 2 POSITION_UNAVAILABLE, 3 TIMEOUT.
  if (e.code === 1) return { code: 'denied', message: e.message || 'Location permission denied' };
  if (e.code === 3) return { code: 'timeout', message: e.message || 'Timed out waiting for a GPS fix' };
  return { code: 'unavailable', message: e.message || 'Location unavailable' };
}

function geolocationAvailable(): boolean {
  return typeof navigator !== 'undefined' && !!navigator.geolocation;
}

const WATCH_OPTIONS: PositionOptions = { enableHighAccuracy: true, maximumAge: 0, timeout: 20000 };

/**
 * navigator.geolocation.watchPosition wrapper.
 *  - High accuracy, no cached positions.
 *  - TIMEOUT is reported but the watch keeps running (it is usually just a slow fix).
 *  - PERMISSION_DENIED is reported and the watch is stopped.
 *  - Some browsers silently stall a watch (notably after the tab was backgrounded); if no
 *    fix arrives for `stallMs` the watch is restarted.
 */
export class BrowserLocationSource implements LocationSource {
  readonly kind = 'browser' as const;
  private watchId: number | null = null;
  private watchdog: ReturnType<typeof setInterval> | null = null;
  private lastFixAt = 0;
  private running = false;
  private onFix: ((f: RawFix) => void) | null = null;
  private onError: ((e: LocationError) => void) | null = null;

  constructor(private readonly stallMs = 30000) {}

  start(onFix: (f: RawFix) => void, onError: (e: LocationError) => void): void {
    this.stop();
    this.onFix = onFix;
    this.onError = onError;
    if (!geolocationAvailable()) {
      onError({ code: 'unavailable', message: 'Geolocation is not supported by this browser' });
      return;
    }
    if (typeof window !== 'undefined' && window.isSecureContext === false) {
      onError({ code: 'unavailable', message: 'Location needs a secure (https) page' });
      return;
    }
    this.running = true;
    this.lastFixAt = Date.now();
    this.watch();
    this.watchdog = setInterval(() => {
      if (this.running && Date.now() - this.lastFixAt > this.stallMs) {
        this.lastFixAt = Date.now(); // wait another full period before the next restart
        this.clearWatch();
        this.watch();
      }
    }, 5000);
  }

  stop(): void {
    this.running = false;
    this.clearWatch();
    if (this.watchdog) clearInterval(this.watchdog);
    this.watchdog = null;
  }

  private watch() {
    this.watchId = navigator.geolocation.watchPosition(
      (p) => {
        if (!this.running) return;
        this.lastFixAt = Date.now();
        this.onFix?.(positionToFix(p));
      },
      (e) => {
        if (!this.running) return;
        const err = mapError(e);
        if (err.code === 'denied') this.stop();
        this.onError?.(err);
      },
      WATCH_OPTIONS,
    );
  }

  private clearWatch() {
    if (this.watchId != null && geolocationAvailable()) navigator.geolocation.clearWatch(this.watchId);
    this.watchId = null;
  }
}

/** Current location permission, without prompting. */
export async function queryPermission(): Promise<LocationPermission> {
  if (!geolocationAvailable()) return 'unavailable';
  if (typeof window !== 'undefined' && window.isSecureContext === false) return 'unavailable';
  try {
    if (navigator.permissions?.query) {
      const st = await navigator.permissions.query({ name: 'geolocation' as PermissionName });
      if (st.state === 'granted' || st.state === 'denied' || st.state === 'prompt') return st.state;
    }
  } catch {
    /* Permissions API missing or geolocation not queryable (older Safari) */
  }
  return 'prompt';
}

/** One high-accuracy fix (prompts for permission if needed). Rejects with a LocationError. */
export function requestOneFix(timeoutMs = 20000): Promise<RawFix> {
  return new Promise((resolve, reject) => {
    if (!geolocationAvailable()) {
      reject({ code: 'unavailable', message: 'Geolocation is not supported by this browser' } satisfies LocationError);
      return;
    }
    navigator.geolocation.getCurrentPosition(
      (p) => resolve(positionToFix(p)),
      (e) => reject(mapError(e)),
      { enableHighAccuracy: true, maximumAge: 0, timeout: timeoutMs },
    );
  });
}

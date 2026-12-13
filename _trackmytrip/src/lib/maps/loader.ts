/**
 * Loads the Google Maps JavaScript API once, without extra npm packages.
 *
 * Uses the documented script-tag bootstrap with `loading=async` and a global callback, then
 * imports the libraries we use (maps, marker, geometry, geocoding) so the classic
 * `google.maps.*` namespace (Map, Marker, Polyline, Circle, Geocoder, ...) is populated.
 *
 * Google reports invalid/restricted keys asynchronously through `window.gm_authFailure`
 * (after the script has already loaded), so consumers can subscribe via `onMapsError()` to
 * switch to a fallback view.
 */
import { getConfig } from '../config';

declare global {
  interface Window {
    gm_authFailure?: () => void;
    __tmtMapsReady?: () => void;
  }
}

const CALLBACK = '__tmtMapsReady';
const LOAD_TIMEOUT_MS = 20000;

let promise: Promise<typeof google> | null = null;
let lastError: Error | null = null;
const errorListeners = new Set<(err: Error) => void>();

/** True when a Google Maps API key is configured (build env or Settings override). */
export function hasMapsKey(): boolean {
  return !!getConfig().googleMapsKey.trim();
}

/** Configured Map ID ('' when none). With a Map ID the map uses cloud styling instead of `styles`. */
export function getMapId(): string {
  return getConfig().googleMapId.trim();
}

/** True once the API has loaded and no auth failure has been reported. */
export function isMapsReady(): boolean {
  return !lastError && typeof window !== 'undefined' && !!window.google?.maps?.Map;
}

/** The load/auth error, if any (e.g. invalid key, referrer not allowed, network failure). */
export function getMapsError(): Error | null {
  return lastError;
}

/** Subscribe to load/auth failures. Fires immediately if an error already happened. Returns unsubscribe. */
export function onMapsError(cb: (err: Error) => void): () => void {
  errorListeners.add(cb);
  if (lastError) cb(lastError);
  return () => {
    errorListeners.delete(cb);
  };
}

function fail(err: Error) {
  lastError = err;
  errorListeners.forEach((cb) => {
    try {
      cb(err);
    } catch {
      /* ignore listener errors */
    }
  });
}

/**
 * Loads the Maps JS API (once per page load). Rejects when no key is configured, the script
 * fails to load, or an auth failure is reported before it is ready.
 */
export function loadGoogleMaps(): Promise<typeof google> {
  if (lastError) return Promise.reject(lastError);
  if (promise) return promise;
  const key = getConfig().googleMapsKey.trim();
  if (!key) return Promise.reject(new Error('No Google Maps API key configured'));

  promise = new Promise<typeof google>((resolve, reject) => {
    let settled = false;
    const done = (err: Error | null) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      if (err) {
        fail(err);
        reject(err);
      } else resolve(window.google);
    };

    // Called by Google when the key is invalid / not authorised for this referrer.
    const prevAuth = window.gm_authFailure;
    window.gm_authFailure = () => {
      prevAuth?.();
      const err = new Error('Google Maps rejected the API key (check key restrictions and enabled APIs)');
      if (!settled) done(err);
      else fail(err);
    };

    window[CALLBACK] = () => {
      const g = window.google;
      if (!g?.maps?.importLibrary) {
        done(new Error('Google Maps API loaded without importLibrary'));
        return;
      }
      Promise.all([
        g.maps.importLibrary('maps'),
        g.maps.importLibrary('marker'),
        g.maps.importLibrary('geometry'),
        g.maps.importLibrary('geocoding'),
      ])
        .then(() => done(null))
        .catch((e: unknown) => done(e instanceof Error ? e : new Error(String(e))));
    };

    const timer = setTimeout(() => done(new Error('Timed out loading Google Maps')), LOAD_TIMEOUT_MS);

    const params = new URLSearchParams({
      key,
      v: 'weekly',
      loading: 'async',
      callback: CALLBACK,
      libraries: 'geometry',
    });
    const s = document.createElement('script');
    s.src = `https://maps.googleapis.com/maps/api/js?${params.toString()}`;
    s.async = true;
    s.onerror = () => done(new Error('Could not load Google Maps (offline or blocked)'));
    document.head.appendChild(s);
  });
  return promise;
}

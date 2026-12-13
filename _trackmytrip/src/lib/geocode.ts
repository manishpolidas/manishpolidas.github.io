/**
 * Reverse geocoding to a short, human-readable place name ("Banjara Hills, Hyderabad").
 * Uses the Google Geocoder when a Maps key is configured and the API loads; otherwise
 * OpenStreetMap Nominatim (rate-limited to 1 request/second per its usage policy).
 */
import { fmtCoord } from './format';
import { hasMapsKey, loadGoogleMaps } from './maps/loader';

const TIMEOUT_MS = 8000;
const cache = new Map<string, Promise<string | null>>();

const keyOf = (lat: number, lng: number) => `${lat.toFixed(3)},${lng.toFixed(3)}`;

function withTimeout<T>(p: Promise<T>, ms: number): Promise<T> {
  return new Promise<T>((resolve, reject) => {
    const t = setTimeout(() => reject(new Error('timeout')), ms);
    p.then(
      (v) => {
        clearTimeout(t);
        resolve(v);
      },
      (e) => {
        clearTimeout(t);
        reject(e);
      },
    );
  });
}

/** Joins distinct non-empty parts: ["Banjara Hills", "Hyderabad", "Hyderabad"] -> "Banjara Hills, Hyderabad". */
function joinShort(parts: (string | null | undefined)[], max = 2): string | null {
  const out: string[] = [];
  for (const p of parts) {
    const v = p?.trim();
    if (v && !out.some((o) => o.toLowerCase() === v.toLowerCase())) out.push(v);
    if (out.length >= max) break;
  }
  return out.length ? out.join(', ') : null;
}

// ---------- Google ----------

class SoftError extends Error {}

async function googleReverse(lat: number, lng: number): Promise<string | null> {
  const g = await loadGoogleMaps();
  const geocoder = new g.maps.Geocoder();
  let results: google.maps.GeocoderResult[];
  try {
    const res = await withTimeout(geocoder.geocode({ location: { lat, lng } }), TIMEOUT_MS);
    results = res.results;
  } catch (e) {
    // ZERO_RESULTS is a real answer (e.g. middle of the sea); anything else -> try Nominatim.
    const code = (e as { code?: string })?.code;
    if (code === 'ZERO_RESULTS') return null;
    throw e;
  }
  if (!results?.length) return null;

  const find = (...types: string[]) => {
    for (const t of types) {
      for (const r of results) {
        const c = r.address_components.find((ac) => ac.types.includes(t));
        if (c) return c.long_name;
      }
    }
    return null;
  };
  const sub = find('sublocality_level_1', 'sublocality', 'neighborhood');
  const locality = find('locality', 'postal_town', 'administrative_area_level_3', 'administrative_area_level_2');
  const admin = find('administrative_area_level_1');
  const name = sub ? joinShort([sub, locality ?? admin]) : joinShort([locality, admin]);
  if (name) return name;
  const r = results.find((x) => !x.types.includes('plus_code')) ?? results[0];
  return r?.formatted_address ? joinShort(r.formatted_address.split(',')) : null;
}

// ---------- Nominatim (1 req/s queue) ----------

let nominatimChain: Promise<unknown> = Promise.resolve();
let lastNominatim = 0;

function nominatimQueued<T>(fn: () => Promise<T>): Promise<T> {
  const run = nominatimChain.then(async () => {
    const wait = lastNominatim + 1100 - Date.now();
    if (wait > 0) await new Promise((r) => setTimeout(r, wait));
    lastNominatim = Date.now();
    return fn();
  });
  nominatimChain = run.catch(() => undefined);
  return run;
}

interface NominatimResponse {
  error?: string;
  name?: string;
  display_name?: string;
  address?: Record<string, string | undefined>;
}

async function nominatimReverse(lat: number, lng: number): Promise<string | null> {
  return nominatimQueued(async () => {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), TIMEOUT_MS);
    try {
      const params = new URLSearchParams({
        format: 'jsonv2',
        zoom: '14',
        lat: String(lat),
        lon: String(lng),
      });
      if (typeof navigator !== 'undefined' && navigator.language) params.set('accept-language', navigator.language);
      const res = await fetch(`https://nominatim.openstreetmap.org/reverse?${params.toString()}`, {
        signal: ctrl.signal,
        headers: { Accept: 'application/json' },
      });
      if (!res.ok) throw new Error(`Nominatim HTTP ${res.status}`);
      const j = (await res.json()) as NominatimResponse;
      if (j.error) throw new SoftError(j.error);
      const a = j.address ?? {};
      const local = a.suburb || a.neighbourhood || a.quarter || a.city_district || a.hamlet;
      const place = a.city || a.town || a.village || a.municipality || a.county;
      const name = local ? joinShort([local, place ?? a.state]) : joinShort([place, a.state]);
      if (name) return name;
      return j.display_name ? joinShort(j.display_name.split(',')) : j.name || null;
    } finally {
      clearTimeout(t);
    }
  });
}

/**
 * Short readable place name for a coordinate, or null when unavailable. Results are cached
 * in memory per ~100 m cell (coords rounded to 3 decimals); concurrent calls share a request.
 */
export async function reverseGeocode(lat: number, lng: number): Promise<string | null> {
  if (!isFinite(lat) || !isFinite(lng)) return null;
  const key = keyOf(lat, lng);
  const hit = cache.get(key);
  if (hit) return hit;

  const p = (async (): Promise<string | null> => {
    if (hasMapsKey()) {
      try {
        return await googleReverse(lat, lng);
      } catch {
        /* fall through to Nominatim */
      }
    }
    try {
      return await nominatimReverse(lat, lng);
    } catch (e) {
      // "Unable to geocode" is a definitive answer; network/timeouts may succeed later.
      if (!(e instanceof SoftError)) cache.delete(key);
      return null;
    }
  })();
  cache.set(key, p);
  return p;
}

/** The place name if known, else formatted coordinates, else "Unknown location". */
export function placeOrCoords(name: string | null, lat?: number | null, lng?: number | null): string {
  if (name && name.trim()) return name.trim();
  if (lat != null && lng != null && isFinite(lat) && isFinite(lng)) return fmtCoord(lat, lng);
  return 'Unknown location';
}

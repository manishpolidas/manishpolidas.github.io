# Architecture

```
          ┌──────────────── LocationSource ────────────────┐
          │ BrowserLocationSource (watchPosition)          │
          │ SimulatedLocationSource (dev replay)           │
          │ NativeLocationSource (future: Capacitor)       │
          └───────────────┬────────────────────────────────┘
                          │ RawFix {lat,lng,accuracy,speed,heading,timestamp}
                          ▼
   TrackerContext ──► TripEngine (pure TS: filter, speed, distance, stops, time)
   (React state,           │
    wake lock,             ├─► snapshot() ──► Live dashboard (speedometer, stats, map)
    1 s clock)             │
                           └─► drainNewPoints() every 5 s
                                   │
                ┌──────────────────┴──────────────────┐
                ▼                                     ▼
     IndexedDB (always)                      Supabase (signed in)
     points + engine checkpoint              outbox → gps_points upsert(trip_id, seq)
     = crash recovery                        completeTrip → trips + stops
```

- `src/lib/engine.ts` – GPS filtering and statistics, no browser APIs.
- `src/lib/location.ts`, `src/lib/sim.ts` – location sources.
- `src/state/TrackerContext.tsx` – runtime: source lifecycle, wake lock, checkpoints, upload.
- `src/lib/repo.ts` – `LocalRepo` (IndexedDB) and `CloudRepo` (Supabase) behind one `TripRepo`.
- `src/components/map/RouteMap.tsx` – Google Maps (with an SVG fallback when no key).
- `supabase/schema.sql` – tables, indexes, RLS policies.

## Background tracking

### What browsers do
| Situation | Android Chrome | iPhone Safari / home-screen PWA |
|---|---|---|
| Screen on, page visible | `watchPosition` ~1 Hz | ~1 Hz |
| Other tab / app in front | throttled, then stopped within ~minutes | stopped almost immediately |
| Screen locked | stopped | stopped |
| Service worker | has **no** Geolocation API | same |

There is no web API for background location (the Background Geolocation proposal was never
shipped; Periodic Background Sync is Android-only, coarse, and has no GPS access). A PWA
therefore **cannot** guarantee tracking with the screen off. What this app does instead:

1. **Screen Wake Lock** while a trip is active (re-acquired when the page becomes visible
   again); the UI shows whether it is held.
2. **Gap-aware engine** – when the page comes back, the missing period is handled exactly like
   GPS signal loss: time is resolved as moving or stopped, a straight-line lower-bound distance
   is added, and the route shows a dashed gap. Nothing is invented.
3. **Checkpoint on `visibilitychange`/`pagehide`** and every 5 s, so an OS kill loses ≤ 5 s.
4. **Automatic resume** of the trip after a reload or crash.
5. Clear guidance to keep the screen on (a phone mount + charger is the realistic setup).

### Path to a native app (reliable background tracking)
The tracking logic is already separated from the browser, so a native wrapper only needs a
new `LocationSource`:

1. Wrap the existing build with **Capacitor** (`npx cap add android ios`) – same React code.
2. Add a background location plugin (e.g. `@capacitor-community/background-geolocation` or
   Transistorsoft `background-geolocation`), which runs an Android foreground service with a
   persistent notification and uses iOS `allowsBackgroundLocationUpdates` with the *location*
   background mode.
3. Implement `NativeLocationSource implements LocationSource` mapping plugin locations to
   `RawFix`; pick it in `TrackerContext` when `Capacitor.isNativePlatform()`.
4. Because fixes keep arriving while the WebView is suspended on iOS, the plugin should buffer
   them natively (both plugins above persist to SQLite) and the app feeds the buffered fixes to
   `TripEngine.ingest` in order when it resumes – the engine is timestamp driven, so
   late-delivered fixes are processed correctly.
5. Store permissions: Android `ACCESS_FINE_LOCATION`, `ACCESS_BACKGROUND_LOCATION`,
   `FOREGROUND_SERVICE_LOCATION`; iOS `NSLocationWhenInUseUsageDescription`,
   `NSLocationAlwaysAndWhenInUseUsageDescription`, `UIBackgroundModes: location`.

Supabase storage, the schema and every page are reused unchanged.

## Data model (Supabase)
`profiles` 1─* `trips` 1─* `gps_points`, `trips` 1─* `stops`, all `on delete cascade`.
Units: metres, metres/second, milliseconds for durations, `timestamptz` for instants.
Trip ids are client-generated UUIDs so the same id is used on-device and in the cloud and
uploads are idempotent. RLS: a user can only read and write trips whose `user_id = auth.uid()`
and the points/stops of those trips.

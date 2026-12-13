# TrackMyTrip

Real-time GPS trip tracker and driving analytics. React + TypeScript + Tailwind, Google Maps,
Supabase (auth + Postgres with Row Level Security), Recharts. Installable PWA.

Live at **https://manishpolidas.github.io/trackmytrip/** (built output lives in `/trackmytrip`
at the repo root; this folder is the source. Jekyll ignores folders starting with `_`).

## Features

- **Live dashboard** – animated speedometer (km/h), trip timer, distance, overall and moving
  average speed, max speed, moving vs stopped time, current location, GPS signal/accuracy badge.
- **Google Maps** – live route polyline drawn from the recorded GPS points, follow mode with
  re-centre, start/stop markers; after the trip a speed-coloured route, numbered stop markers and
  distance markers. The route is always the recorded path, never a computed one.
- **Stop detection** – stationary ≥ 30 s (configurable) becomes a stop with location, arrival,
  departure and duration; ≥ 5 min (configurable) is classed as a break, shorter as a traffic stop.
- **Start / Pause / End** – pause stops counting distance and moving time but keeps the route;
  end asks for an optional name and saves the trip.
- **Trip history** – search, date filter, sort by recent / distance / max speed / duration; trip
  pages with full stats, map, stops, speed chart, rename, notes and delete.
- **Analytics** – lifetime totals, monthly distance and trip counts, per-trip average and max
  speed, driving vs stopped time.
- **Works without an account** – trips are stored on the device (IndexedDB). Sign in to store
  them in Supabase and import the on-device trips.

## GPS accuracy

All filtering lives in [`src/lib/engine.ts`](src/lib/engine.ts) (pure TypeScript, unit tested in
`src/lib/engine.test.ts`):

| Problem | What the engine does |
|---|---|
| Inaccurate readings | Fixes worse than *max accuracy* (default 35 m) are ignored for distance, speed and route. |
| GPS jumps | A fix implying > 250 km/h beyond the accuracy radius is rejected; if 3 consecutive fixes agree on the new place, the track restarts there without inventing distance. |
| Stationary noise | While stopped, speed shows 0 and distance only counts once the position moves beyond the combined accuracy of two fixes. Leaving a stop needs both speed ≥ 5 km/h and real displacement. |
| Double counting | Distance is always measured from the last *counted* point (Haversine). |
| No speed from GPS | Derived from net displacement over a ~5 s window; never shown when there is no usable fix. |
| Speed spikes | Max speed is the running max of the median of the last 3 samples. |
| Signal loss | After 12 s without a usable fix speed shows "—" and time is held as *unknown*. When the signal returns, the gap is classed as moving or stopped from the distance covered; a straight-line distance (a lower bound) is added and the map shows the gap as a dashed line. |
| Moving vs overall average | Moving average = distance / moving time. Overall average = distance / (trip time excluding pauses). |
| Crashes | Points and engine state are checkpointed to IndexedDB every 5 s and when the page is hidden; on reload the trip resumes. When signed in, points are also uploaded to Supabase in batches from an outbox (idempotent on `trip_id, seq`). |

## Setup

```bash
cd _trackmytrip
npm install
cp .env.example .env.local   # optional: fill in keys (see below)
npm run dev                  # http://localhost:5173/trackmytrip/
npm test                     # engine + analytics unit tests
npm run build                # type-checks and writes ../trackmytrip
```

Geolocation needs a secure context: `localhost` works for development; on a phone use the
HTTPS GitHub Pages URL (or `npm run dev -- --host` behind an HTTPS tunnel).

**Testing without driving:** Settings › Developer › *Simulate GPS* replays a synthetic drive
(with stops, jitter, a GPS spike and a signal gap). It is clearly labelled in the UI.

### Google Maps key
1. Google Cloud Console › enable **Maps JavaScript API** and **Geocoding API**.
2. Create an API key and restrict it:
   - *Application restriction*: HTTP referrers – `https://manishpolidas.github.io/trackmytrip/*`
     (and `http://localhost:5173/*` for development).
   - *API restriction*: Maps JavaScript API, Geocoding API only.
   - Set a daily quota cap.
3. Put it in `.env.local` as `VITE_GOOGLE_MAPS_API_KEY` before building, or paste it on the
   device in **Settings › API keys**.

Without a key the app still works: the route is drawn on a built-in vector preview and place
names come from OpenStreetMap Nominatim.

### Supabase
See [`supabase/README.md`](supabase/README.md). Run `supabase/schema.sql` in the SQL editor,
then set `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY` (or paste them in Settings).

### About credentials
Both keys are *browser* credentials – anything shipped to a browser can be read. They are
protected by restrictions, not secrecy: the Maps key by referrer + API restrictions and quotas,
Supabase by Row Level Security (every table only exposes rows owned by `auth.uid()`). Never put
the Supabase `service_role` key in this app. `.env*` files are git-ignored.

## Mobile background limitation

See [ARCHITECTURE.md](ARCHITECTURE.md#background-tracking). In short: a website cannot reliably
track GPS while the phone is locked or the browser is in the background. TrackMyTrip keeps the
screen awake (Screen Wake Lock API), checkpoints constantly, and treats any background period as
a signal gap. For guaranteed background tracking, wrap the same code in a native shell.

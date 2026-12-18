# Tiny HYD

A small live model of Rajiv Gandhi International Airport, Hyderabad (VOHS): real flights landing, taxiing to their
stands and leaving again, on a toy-like 3D map drawn from OpenStreetMap.

![Overview](docs/screenshots/overview.png)
![Terminal](docs/screenshots/terminal.png)

## Run it

    NODE_USE_ENV_PROXY=1 npm start    # NODE_USE_ENV_PROXY only where the network goes through an HTTPS proxy

then open http://localhost:8787. There is nothing to install: it needs only Node 20 or newer.

The first start downloads the airfield from OpenStreetMap and keeps it in `data/airport.json`. The server asks its
sources only while a page is open, and restarts itself when its code changes.

## The airport's settings

Everything particular to RGIA is in **`public/shared/site.js`**, read by the server and the page alike:

| Setting | Value |
|---|---|
| Codes | VOHS / HYD |
| Map origin, OSM box, feed centre | 17.238 N 78.433 E; 78.400–78.466 E, 17.215–17.258 N; 17.2403 N 78.4294 E |
| Field elevation | 617 m (2,024 ft) |
| Departure runway when none seen | 09R or 27L (the 4,260 m southern runway) |
| Terminal | `RGIA Terminal 1` (one integrated terminal; arrivals go to free stands near it) |
| Stand rules | `authored/stands.json`: empty until VOHS AD 2.20 is entered |
| Tower name in the map | `Air Traffic Control` |

From OpenStreetMap (17 Dec 2026): both runways, 169 taxiways, 87 stands, 46 jet bridges, 219 buildings.

## Data in place

- **Satellite ground** (`public/ground/`, from `tools/ground/`; settings in `tools/ground/ground_site.py`): Sentinel-2
  scene S2B_T44QKE_20260313 (13 Mar 2026, dry season) for the ground colour and farm plots, a year of the same tile for
  greenness, ESA WorldCover 2021 for land cover, and Meta/WRI canopy height for 26,000 trees.
- **Stand rules and docking guidance** (`authored/stands.json`): from the India eAIP, AIRAC AMDT 11/2026, VOHS AD 2.9
  and AD 2.23: 29 rules (stands 54–60 centre/L/R, cargo 200–204, 26/27 A/B) and 56 stands with visual docking guidance.
- **X-Plane layout** (fetched, not committed: GPL v2 only): `node tools/data/xplane.mjs` writes
  `data/xplane-vohs.json` from Gateway scenery 110818 (May 2026). It names 52 of OpenStreetMap's unnamed stands, adds
  34, places 75 more exactly, and names taxiways J1, J2 and B4. Run it before a deploy.

## Still to do

- **Arrivals on the hosted site:** receivers stop hearing RGIA arrivals about 12 km out, and the hosted model (the
  Cloudflare Worker) drops an aircraft that falls silent in the air instead of landing it by plan. The local server
  lands them. Until the Worker does too, the deployed page will show few aircraft at the field itself.
- **Baked map tiles** (`tools/bake/`): optional; the page paints the map itself from the data above.
- **Recorded Hyderabad traffic** for movement tests: leave the server running a few hours and keep
  `data/positions.ndjson`.

## Tests

`npm test` runs on a frozen copy of the Hyderabad map (`tools/fixtures/airport.json`) and on made-up airfields.

## Deploying on Cloudflare

The Worker is `tiny-hyd` (`worker/wrangler.toml`), at `tiny-hyd.<your account>.workers.dev`. Nothing is deployed until
you do it, with your own Cloudflare account:

1. `npx wrangler@4 login`.
2. Get a free adsb.lol API key and put it in `.env` as `ADSB_LOL_KEY=...` (never commit `.env`). Optionally
   `UA_CONTACT=you@example.com`, sent to the data sources so that they can reach you.
3. `npm start` once, so that `data/airport.json` exists, and `node tools/data/xplane.mjs` for the stand layout.
4. Dry run: `node tools/deploy/deploy.mjs`. Then, from a clean checkout of `main`: `node tools/deploy/deploy.mjs --yes`.
5. `SITE_URL=https://tiny-hyd.<your account>.workers.dev node tools/deploy/verify.mjs`.

To try the Worker on your own machine first, with live data: `node tools/deploy/local.mjs` (Miniflare, port 8790;
`NODE_USE_ENV_PROXY=1` behind an HTTPS proxy), then `node tools/deploy/verify.mjs --url http://127.0.0.1:8790
--no-wrangler`.

## Where the data comes from

| What | Source | How often |
|---|---|---|
| Aircraft positions within 40 nm | adsb.lol within its daily quota (500, or 1,000 with a free key in .env as ADSB_LOL_KEY), and adsb.fi when run on your own machine | adsb.fi every 6 s; adsb.lol about every 10–30 s while the field is busy, 1.5–3 min while it is still |
| Where each callsign flies | Virtual Radar Server standing data (CC0), via vrs-standing-data.adsb.lol | once per callsign |
| Who each aircraft is (model, operator, year built) | Virtual Radar Server standing data (CC0), on GitHub | once per transponder prefix a week |
| Weather | aviationweather.gov METAR for VOHS; Open-Meteo nowcast | every 10 and 15 min |
| Ground pictures | Sentinel-2, ESA WorldCover, Meta/WRI canopy height | made once, in `public/ground/` |
| Map | OpenStreetMap | once a month |

There is no airport flight feed (gates, off-block and on-block times): the model works from what receivers hear and
times landings, take-offs and taxiing itself, marking those times "seen".

## How it works

Position reports are sparse on the ground, often a minute or two apart, so no aircraft is drawn from
reports alone.

- `src/osm.mjs` turns the OpenStreetMap extract into a map in local metres and a taxi graph: taxiways, runways and a
  lead-in to every stand.
- `src/world.mjs` keeps a track per aircraft. Between two ground reports the aircraft is taken along the taxiways that
  join them. After the last report it follows a plan: a landing rolls out and taxis to a stand, a departure taxis to
  the runway in use and takes off. Where the airport publishes a milestone (off block, airborne, landed, on block) the
  plan is timed by it. An aircraft no receiver hears at all is moved by its milestones alone.
- Each aircraft is drawn along one continuous line that the server lays (`src/world.mjs`, `src/paths.mjs`) and the
  page follows (`public/shared/line.js`). Every point of the line carries a velocity as well as a place, so the line
  can be cut at any moment without disturbing what came before. The page draws twelve seconds in the past, and the
  server never changes the part already drawn. When a report shows the plan was wrong, the line is re-laid from just
  ahead of what is on screen:
  - on the ground, along the taxiways and a little faster than usual if the aircraft is behind; held back on its own
    road if it has run ahead; eased across over half a minute if it is only a few metres out. It never slides over
    grass, never backs up under its own power (it turns about on a tight circle, or is pushed off a stand by a tug) and
    never turns back on itself while rolling;
  - in the air, with one smooth curve onto where it now is, over long enough that it neither races nor doubles back.
  Taxi speeds come from the shape of the way: about 10 m/s on straights, slower through bends so the sideways push
  stays gentle, gathering and shedding speed gradually, and creeping the last metres onto a stand.
- Where a taxiing aircraft is going is read from the stands and runway ends it keeps getting nearer to, and from the
  runway departures were last seen to use.
- The page adds how the aircraft carries itself (`motion.js`): on the ground the nose wheel follows the line and the
  body trails behind it, so it swings through turns instead of pivoting; in the air it banks into turns, holds its
  nose up on the approach, flares, rotates on take-off, and raises and lowers its wheels.
- 3D layer (`models.js`, `aircraft3d.js`, with three.js in `public/vendor/`, MIT licence): aircraft are real 3D
  models built in code from each type's span and length (fuselage, swept wings, winglets, engines with fan faces,
  propellers, T-tails, gear that folds away). They are drawn in a WebGL layer over the map, in exactly the map's 45°
  view. They are lit in three flat tones, outlined, and cast shadows away from the sun. Liveries are painted in code
  from the airline's colours and name (no logos). The buildings are 3D too, with roof plant, skylights and solar
  panels laid out procedurally. They hide whatever passes behind them. Also in 3D: jet bridges, apron floodlight
  masts, cars in the car parks, a tug during pushback, and ground vehicles round a parked aircraft (belt loader,
  baggage tug and carts, fuel and catering trucks, power unit). `?flat=1` draws the older flat aircraft instead.
- Flat drawing (`plane.js`, used with `?flat=1` or without WebGL): pitch and bank about the main wheels, wheels, winglets, engine fronts and propeller discs,
  airline engine colours, shadows cast away from the sun (buildings too), navigation lights, a beacon whenever the
  engines run, strobes on the runway and in the air, landing and taxi lights that light the ground at night, a tug
  during pushback, tyre smoke at touchdown and contrails behind high overflights.

Stands are not published. An arrival is planned onto a free stand near the terminal and corrected as it is heard.
With the airport feed on, the model also learns which stand each gate leads to by watching arrivals park
(`data/learned.json`).

## What it cannot see

- An aircraft parked with its transponder off is not on the map until the model has followed it onto a stand itself.
  Leave the server running and the aprons fill in.
- Stands are planned, not known: an arrival is sent to a free stand near the terminal, and corrected when it is
  next heard. The flight card says whether a position was heard or is being followed by plan.
- Times marked "seen" are when a receiver heard the event, good to about half a minute.
- Restarting the server forgets what it was following. An aircraft caught mid-taxi at that moment may be taken for a
  departure until it reaches the stands.

## Useful

- `data/server.log` says what each source is doing; `data/debug-live.json` is the latest picture sent to the page;
  `data/positions.ndjson` is a rolling record of what was heard.
- `?night=1` forces night, `?labels=1` labels every aircraft. Keys: `l` labels, `r` turn the view, `+`/`-` zoom,
  `f` follow the selected aircraft (also the Follow button on its card).

## Licence and credit

Tiny HYD is adapted from [Tiny BLR](https://github.com/notacp/tiny-blr) by Pradyumn Khanchandani, under the GNU GPL
version 2 or later. See `LICENSE` and `NOTICE`. Not affiliated with the airport or any airline. Not for navigation.

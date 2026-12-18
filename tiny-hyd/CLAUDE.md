# Tiny HYD

A small live model of Rajiv Gandhi International Airport, Hyderabad (VOHS): real aircraft positions (ADS-B), planned
taxi routes, and a toy-like 45° view. Adapted from Tiny BLR (github.com/notacp/tiny-blr), GPL-2.0-or-later. Read
`README.md` first.

## Run and check

- `NODE_USE_ENV_PROXY=1 npm start`: the server at http://localhost:8787 (the variable only behind an HTTPS proxy). The
  map is built from OpenStreetMap on first run into `data/airport.json`.
- `npm test`: runs on a frozen copy of the Hyderabad map (`tools/fixtures/airport.json`) and made-up airfields;
  every test must print ok.

## Where Hyderabad lives

- `public/shared/site.js`: every airport-specific setting (codes, origin, box, elevation, runway habits, terminal,
  stand rules file, tower name, landmarks, deployed host). Add new airport-specific values there, never inline.
- `authored/stands.json`: RGIA's stand rules (empty for now).

## Rules

- Tabs, single quotes, no semicolons. Comments in plain English saying what and why, with units.
- What the page has already drawn of an aircraft's line is never changed (`src/world.mjs` `splice`); keep it so.
- No Google or other no-derivatives imagery; the airport's own flight feed stays off (no forged Origin).
- Keep the GPL notices: `LICENSE`, `NOTICE`, and the credit to Tiny BLR on the page.
- `data/`, `.env`, `worker/build/`, `worker/dist/` are never committed.

## Deploying (Cloudflare)

- The Worker is `tiny-hyd`. Deploy only with the owner's explicit yes, through `node tools/deploy/deploy.mjs --yes`
  from committed `main`, then `node tools/deploy/verify.mjs` with `SITE_URL` set.
- Keys (`ADSB_LOL_KEY`) are secrets: never printed, committed or put on the page.

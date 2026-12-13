# File ownership while building (parallel work)

Shared, already written (read, don't rewrite): src/lib/types.ts, geo.ts, format.ts, config.ts,
repo.types.ts, src/state/*.types.ts, src/components/map/RouteMap.types.ts, src/components/ui/index.tsx.

| Owner  | Files |
|--------|-------|
| engine | src/lib/engine.ts, src/lib/engine.test.ts, src/lib/location.ts, src/lib/sim.ts |
| data   | supabase/schema.sql, src/lib/supabase.ts, src/lib/repo.ts, src/lib/localdb.ts, src/state/AuthContext.tsx, src/pages/Login.tsx, src/pages/Settings.tsx |
| maps   | src/lib/maps/*, src/lib/geocode.ts, src/components/map/* |
| pages  | src/pages/Trips.tsx, src/pages/TripDetail.tsx, src/pages/Analytics.tsx, src/lib/analytics.ts |
| lead   | src/App.tsx, src/state/TrackerContext.tsx, src/pages/Dashboard.tsx, src/pages/Live.tsx, src/components/Speedometer.tsx, public/*, docs |

Routes (HashRouter): `/` Dashboard, `/live` Live tracking, `/trips` My Trips, `/trips/:id` trip detail
(also the post-trip summary), `/analytics`, `/settings`, `/login`.
Units: distances in metres, speeds in m/s, times in epoch ms / durations in ms internally;
display km, km/h via src/lib/format.ts.

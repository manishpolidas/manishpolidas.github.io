import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Button, Card, Stat } from '../components/ui';
import { useAuth } from '../state/AuthContext';
import { useTracker } from '../state/TrackerContext';
import { fmtClock, fmtDate, fmtDuration, fmtKm, fmtKmh } from '../lib/format';
import type { TripSummary } from '../lib/types';

export default function Dashboard() {
  const { repo, version, user, configured } = useAuth();
  const { snapshot: s } = useTracker();
  const [trips, setTrips] = useState<TripSummary[] | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const active = s.phase === 'recording' || s.phase === 'paused';

  useEffect(() => {
    let live = true;
    repo
      .listTrips()
      .then((t) => live && setTrips(t))
      .catch((e) => live && (setErr(e?.message ?? String(e)), setTrips([])));
    return () => {
      live = false;
    };
  }, [repo, version]);

  const done = (trips ?? []).filter((t) => t.status === 'completed');
  const total = done.reduce(
    (a, t) => ({ d: a.d + t.stats.distance, m: a.m + t.stats.movingTime, max: Math.max(a.max, t.stats.maxSpeed) }),
    { d: 0, m: 0, max: 0 },
  );
  const hour = new Date().getHours();
  const greet = hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';

  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <div>
        <p className="text-sm text-slate-400">{greet}{user?.name ? `, ${user.name}` : ''}</p>
        <h1 className="mt-1 text-3xl font-bold tracking-tight text-white">Where to today?</h1>
      </div>

      {active ? (
        <Link to="/live" className="block">
          <Card className="relative overflow-hidden p-5 ring-rose-500/30">
            <div className="absolute -right-10 -top-10 h-40 w-40 rounded-full bg-rose-500/20 blur-3xl" />
            <div className="flex items-center gap-2 text-sm font-semibold text-rose-300">
              <span className="h-2 w-2 animate-pulse rounded-full bg-rose-500" />
              {s.phase === 'paused' ? 'Trip paused' : 'Trip in progress'}
            </div>
            <div className="mt-3 grid grid-cols-3 gap-3">
              <div>
                <div className="text-2xl font-bold tabular-nums text-white">{fmtKm(s.stats.distance)}</div>
                <div className="text-xs text-slate-400">km</div>
              </div>
              <div>
                <div className="text-2xl font-bold tabular-nums text-white">{fmtClock(s.stats.duration)}</div>
                <div className="text-xs text-slate-400">elapsed</div>
              </div>
              <div>
                <div className="text-2xl font-bold tabular-nums text-white">{fmtKmh(s.currentSpeed)}</div>
                <div className="text-xs text-slate-400">km/h now</div>
              </div>
            </div>
            <div className="mt-4 text-sm font-medium text-accent">Open live tracking →</div>
          </Card>
        </Link>
      ) : (
        <Card className="relative overflow-hidden p-6">
          <div className="absolute -right-16 -top-16 h-56 w-56 rounded-full bg-accent/20 blur-3xl" />
          <h2 className="text-xl font-bold text-white">Start a new trip</h2>
          <p className="mt-1 max-w-md text-sm text-slate-400">Live speed, distance, stops and your exact route on the map — saved automatically when you finish.</p>
          <Link to="/live">
            <Button variant="primary" className="mt-5 px-6 py-3.5 text-base">
              Start tracking
            </Button>
          </Link>
        </Card>
      )}

      {configured && !user && (
        <Card className="flex items-center justify-between gap-3 p-4 text-sm">
          <span className="text-slate-400">Trips are saved on this device. Sign in to sync them across devices.</span>
          <Link to="/login" className="shrink-0 font-semibold text-accent">
            Sign in
          </Link>
        </Card>
      )}
      {err && <Card className="p-4 text-sm text-rose-300">Couldn't load trips: {err}</Card>}

      <div className="grid grid-cols-2 gap-3 md:grid-cols-4">
        <Stat label="Lifetime distance" value={fmtKm(total.d, total.d < 100000 ? 1 : 0)} unit="km" />
        <Stat label="Trips" value={done.length} />
        <Stat label="Driving time" value={fmtDuration(total.m)} />
        <Stat label="Top speed" value={fmtKmh(total.max)} unit="km/h" />
      </div>

      <div>
        <div className="mb-3 flex items-center justify-between">
          <h2 className="text-lg font-semibold text-white">Recent trips</h2>
          <Link to="/trips" className="text-sm font-medium text-accent">
            See all
          </Link>
        </div>
        {trips === null ? (
          <div className="space-y-3">
            {[0, 1].map((i) => (
              <div key={i} className="h-20 animate-pulse rounded-3xl bg-ink-850" />
            ))}
          </div>
        ) : trips.length === 0 ? (
          <Card className="p-6 text-center text-sm text-slate-400">No trips yet. Your journeys will appear here.</Card>
        ) : (
          <div className="space-y-3">
            {trips.slice(0, 4).map((t) => (
              <Link key={t.id} to={`/trips/${t.id}`} className="block">
                <Card className="flex items-center justify-between gap-4 p-4 transition hover:ring-white/10">
                  <div className="min-w-0">
                    <div className="truncate font-semibold text-white">{t.name}</div>
                    <div className="mt-0.5 truncate text-xs text-slate-400">
                      {fmtDate(t.startTime)}
                      {t.startLocation ? ` · ${t.startLocation.split(',')[0]}` : ''}
                      {t.endLocation ? ` → ${t.endLocation.split(',')[0]}` : ''}
                      {t.status === 'recording' ? ' · unfinished' : ''}
                    </div>
                  </div>
                  <div className="shrink-0 text-right">
                    <div className="font-semibold tabular-nums text-white">{fmtKm(t.stats.distance, 1)} km</div>
                    <div className="text-xs tabular-nums text-slate-400">{fmtDuration(t.stats.duration)}</div>
                  </div>
                </Card>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../state/AuthContext';
import type { TripSummary } from '../lib/types';
import { Empty, PageHeader, inputCls } from '../components/ui';
import TripCard, { TripCardSkeleton } from '../components/TripCard';

type SortKey = 'recent' | 'distance' | 'maxSpeed' | 'duration';

const SORTS: { key: SortKey; label: string; fn: (a: TripSummary, b: TripSummary) => number }[] = [
  { key: 'recent', label: 'Most recent', fn: (a, b) => b.startTime - a.startTime },
  { key: 'distance', label: 'Longest distance', fn: (a, b) => b.stats.distance - a.stats.distance },
  { key: 'maxSpeed', label: 'Highest max speed', fn: (a, b) => b.stats.maxSpeed - a.stats.maxSpeed },
  { key: 'duration', label: 'Longest duration', fn: (a, b) => b.stats.duration - a.stats.duration },
];

/** Parse an <input type="date"> value as local midnight. */
function parseDay(v: string): number | null {
  if (!v) return null;
  const [y, m, d] = v.split('-').map(Number);
  return new Date(y, m - 1, d).getTime();
}

export default function Trips() {
  const { repo, version, user, configured } = useAuth();
  const [trips, setTrips] = useState<TripSummary[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [q, setQ] = useState('');
  const [from, setFrom] = useState('');
  const [to, setTo] = useState('');
  const [sort, setSort] = useState<SortKey>('recent');

  useEffect(() => {
    let alive = true;
    setError(null);
    repo
      .listTrips()
      .then((t) => alive && setTrips(t))
      .catch((e: unknown) => {
        if (!alive) return;
        setError(e instanceof Error ? e.message : 'Could not load trips');
        setTrips([]);
      });
    return () => {
      alive = false;
    };
  }, [repo, version]);

  const filtered = useMemo(() => {
    if (!trips) return [];
    const needle = q.trim().toLowerCase();
    const fromT = parseDay(from);
    const toDay = parseDay(to);
    const toT = toDay == null ? null : toDay + 86_400_000; // inclusive end day
    const fn = SORTS.find((s) => s.key === sort)!.fn;
    return trips
      .filter((t) => {
        if (fromT != null && t.startTime < fromT) return false;
        if (toT != null && t.startTime >= toT) return false;
        if (!needle) return true;
        return [t.name, t.startLocation, t.endLocation, t.notes].some((s) => s?.toLowerCase().includes(needle));
      })
      .sort(fn);
  }, [trips, q, from, to, sort]);

  const hasFilters = !!(q || from || to);

  return (
    <div className="mx-auto max-w-3xl">
      <PageHeader
        title="My Trips"
        subtitle={trips ? `${trips.length} trip${trips.length === 1 ? '' : 's'}` : 'Loading…'}
        right={
          <Link to="/live" className="rounded-2xl bg-accent px-4 py-2.5 text-sm font-semibold text-ink-950 hover:brightness-110">
            Start trip
          </Link>
        }
      />

      {configured && !user && (
        <div className="mb-4 rounded-2xl bg-ink-850 px-4 py-3 text-sm text-slate-400 ring-1 ring-white/5">
          Trips are saved on this device.{' '}
          <Link to="/login" className="font-semibold text-accent">
            Sign in
          </Link>{' '}
          to sync them across devices.
        </div>
      )}

      <div className="mb-4 space-y-2">
        <input
          type="search"
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="Search name, place or notes"
          className={inputCls}
          aria-label="Search trips"
        />
        <div className="grid grid-cols-2 gap-2 sm:grid-cols-[1fr_1fr_1.2fr]">
          <label className="block">
            <span className="mb-1 block text-[11px] font-medium uppercase tracking-wider text-slate-500">From</span>
            <input type="date" value={from} max={to || undefined} onChange={(e) => setFrom(e.target.value)} className={inputCls} />
          </label>
          <label className="block">
            <span className="mb-1 block text-[11px] font-medium uppercase tracking-wider text-slate-500">To</span>
            <input type="date" value={to} min={from || undefined} onChange={(e) => setTo(e.target.value)} className={inputCls} />
          </label>
          <label className="col-span-2 block sm:col-span-1">
            <span className="mb-1 block text-[11px] font-medium uppercase tracking-wider text-slate-500">Sort</span>
            <select value={sort} onChange={(e) => setSort(e.target.value as SortKey)} className={inputCls}>
              {SORTS.map((s) => (
                <option key={s.key} value={s.key}>
                  {s.label}
                </option>
              ))}
            </select>
          </label>
        </div>
        {hasFilters && (
          <button
            type="button"
            onClick={() => {
              setQ('');
              setFrom('');
              setTo('');
            }}
            className="text-xs font-semibold text-accent"
          >
            Clear filters
          </button>
        )}
      </div>

      {error && <div className="mb-4 rounded-2xl bg-rose-500/10 px-4 py-3 text-sm text-rose-300 ring-1 ring-rose-500/30">{error}</div>}

      {trips == null ? (
        <div className="space-y-3">
          {[0, 1, 2].map((i) => (
            <TripCardSkeleton key={i} />
          ))}
        </div>
      ) : trips.length === 0 ? (
        <Empty title="No trips yet">
          <p>Record your first drive and it will show up here.</p>
          <Link
            to="/live"
            className="mt-4 inline-flex rounded-2xl bg-accent px-5 py-3 text-sm font-semibold text-ink-950 hover:brightness-110"
          >
            Start a trip
          </Link>
        </Empty>
      ) : filtered.length === 0 ? (
        <Empty title="No matching trips">Try a different search or date range.</Empty>
      ) : (
        <div className="space-y-3">
          {filtered.map((t) => (
            <TripCard key={t.id} trip={t} />
          ))}
        </div>
      )}
    </div>
  );
}

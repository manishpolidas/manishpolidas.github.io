import { Link } from 'react-router-dom';
import type { TripSummary } from '../lib/types';
import { fmtDate, fmtDuration, fmtKm, fmtKmh, fmtTime } from '../lib/format';
import { Card } from './ui';

function Metric({ label, value, unit }: { label: string; value: string; unit?: string }) {
  return (
    <div className="min-w-0">
      <div className="text-[10px] font-medium uppercase tracking-wider text-slate-500">{label}</div>
      <div className="mt-0.5 truncate text-sm font-semibold tabular-nums text-white">
        {value}
        {unit && <span className="ml-0.5 text-xs font-normal text-slate-400">{unit}</span>}
      </div>
    </div>
  );
}

export default function TripCard({ trip }: { trip: TripSummary }) {
  const from = trip.startLocation || 'Unknown start';
  const to = trip.endLocation || (trip.status === 'recording' ? 'In progress' : 'Unknown destination');
  return (
    <Link
      to={`/trips/${trip.id}`}
      className="block rounded-3xl transition focus:outline-none focus-visible:ring-2 focus-visible:ring-accent/60 active:scale-[0.99]"
    >
      <Card className="p-4 transition hover:bg-ink-800">
        <div className="flex items-start justify-between gap-3">
          <div className="min-w-0">
            <div className="truncate text-base font-semibold text-white">{trip.name || 'Untitled trip'}</div>
            <div className="mt-0.5 text-xs text-slate-400 tabular-nums">
              {fmtDate(trip.startTime)} · {fmtTime(trip.startTime)}
            </div>
          </div>
          {trip.status === 'recording' && (
            <span className="shrink-0 rounded-full bg-amber-400/15 px-2.5 py-1 text-[11px] font-semibold text-amber-300 ring-1 ring-amber-400/30">
              Incomplete
            </span>
          )}
        </div>
        <div className="mt-2 flex items-center gap-2 text-sm text-slate-300">
          <span className="h-2 w-2 shrink-0 rounded-full bg-accent" aria-hidden />
          <span className="min-w-0 truncate" title={`${from} → ${to}`}>
            {from} <span className="text-slate-500">→</span> {to}
          </span>
        </div>
        <div className="mt-3 grid grid-cols-4 gap-2 border-t border-white/5 pt-3">
          <Metric label="Distance" value={fmtKm(trip.stats.distance)} unit="km" />
          <Metric label="Avg" value={fmtKmh(trip.stats.avgSpeed)} unit="km/h" />
          <Metric label="Max" value={fmtKmh(trip.stats.maxSpeed)} unit="km/h" />
          <Metric label="Time" value={fmtDuration(trip.stats.duration)} />
        </div>
      </Card>
    </Link>
  );
}

export function TripCardSkeleton() {
  return (
    <Card className="animate-pulse p-4">
      <div className="h-4 w-1/2 rounded bg-ink-700" />
      <div className="mt-2 h-3 w-1/4 rounded bg-ink-700" />
      <div className="mt-3 h-3 w-3/4 rounded bg-ink-700" />
      <div className="mt-4 grid grid-cols-4 gap-2">
        {[0, 1, 2, 3].map((i) => (
          <div key={i} className="h-8 rounded bg-ink-700" />
        ))}
      </div>
    </Card>
  );
}

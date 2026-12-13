import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom';
import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { useAuth } from '../state/AuthContext';
import RouteMap from '../components/map/RouteMap';
import StopsList from '../components/StopsList';
import { Button, Card, Empty, Stat, cx, inputCls } from '../components/ui';
import { placeOrCoords } from '../lib/geocode';
import { fmtClock, fmtDateTime, fmtDuration, fmtKm, fmtKmh } from '../lib/format';
import { msToKmh } from '../lib/geo';
import type { TrackPoint, Trip } from '../lib/types';

const ACCENT = '#3ee0a1';
const STOPPED = '#f2a600';
const PAUSED = '#64748b';

function place(name: string | null, lat: number | null, lng: number | null, fallback: string) {
  if (lat == null || lng == null) return name || fallback;
  return placeOrCoords(name ?? '', lat, lng);
}

/** Downsample speed points for the chart (keeps max within each bucket so peaks survive). */
function speedSeries(points: TrackPoint[], start: number, maxPts = 400) {
  const valid = points.filter((p) => p.speed != null && isFinite(p.speed));
  if (!valid.length) return [];
  const step = Math.max(1, Math.ceil(valid.length / maxPts));
  const out: { min: number; kmh: number }[] = [];
  for (let i = 0; i < valid.length; i += step) {
    let best = valid[i];
    for (let j = i + 1; j < Math.min(valid.length, i + step); j++) if (valid[j].speed! > best.speed!) best = valid[j];
    out.push({ min: (best.t - start) / 60000, kmh: Math.round(msToKmh(best.speed!) * 10) / 10 });
  }
  return out;
}

function ChartTooltip({ active, payload }: { active?: boolean; payload?: readonly { payload: { min: number; kmh: number } }[] }) {
  if (!active || !payload?.length) return null;
  const p = payload[0].payload;
  return (
    <div className="rounded-xl bg-ink-900/95 px-3 py-2 text-xs shadow-xl ring-1 ring-white/10">
      <div className="text-slate-400 tabular-nums">{fmtClock(p.min * 60000)} in</div>
      <div className="font-semibold tabular-nums text-white">{p.kmh.toFixed(0)} km/h</div>
    </div>
  );
}

function TimeSplitBar({ moving, stopped, paused }: { moving: number; stopped: number; paused: number }) {
  const total = moving + stopped + paused;
  if (total <= 0) return null;
  const segs = [
    { label: 'Moving', v: moving, c: ACCENT },
    { label: 'Stopped', v: stopped, c: STOPPED },
    { label: 'Paused', v: paused, c: PAUSED },
  ].filter((s) => s.v > 0);
  return (
    <Card className="p-4">
      <div className="text-[11px] font-medium uppercase tracking-wider text-slate-400">Moving vs stopped</div>
      <div className="mt-3 flex h-3 gap-[2px] overflow-hidden rounded-full" role="img" aria-label="Time split">
        {segs.map((s) => (
          <div key={s.label} style={{ width: `${(s.v / total) * 100}%`, background: s.c }} className="h-full first:rounded-l-full last:rounded-r-full" />
        ))}
      </div>
      <div className="mt-3 flex flex-wrap gap-x-5 gap-y-1 text-xs">
        {segs.map((s) => (
          <div key={s.label} className="flex items-center gap-1.5 text-slate-400">
            <span className="h-2.5 w-2.5 rounded-sm" style={{ background: s.c }} />
            {s.label}
            <span className="font-semibold tabular-nums text-white">{Math.round((s.v / total) * 100)}%</span>
            <span className="tabular-nums text-slate-500">{fmtDuration(s.v)}</span>
          </div>
        ))}
      </div>
    </Card>
  );
}

export default function TripDetail() {
  const { id = '' } = useParams();
  const [params, setParams] = useSearchParams();
  const navigate = useNavigate();
  const { repo, version, notifyChanged } = useAuth();
  const [trip, setTrip] = useState<Trip | null | undefined>(undefined);
  const [error, setError] = useState<string | null>(null);

  const [editingName, setEditingName] = useState(false);
  const [name, setName] = useState('');
  const [notes, setNotes] = useState('');
  const [savingNotes, setSavingNotes] = useState(false);
  const [notesSaved, setNotesSaved] = useState(false);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const [deleting, setDeleting] = useState(false);
  const nameRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    let alive = true;
    setError(null);
    repo
      .getTrip(id)
      .then((t) => {
        if (!alive) return;
        setTrip(t);
        if (t) {
          setName(t.name);
          setNotes(t.notes ?? '');
        }
      })
      .catch((e: unknown) => {
        if (!alive) return;
        setError(e instanceof Error ? e.message : 'Could not load trip');
        setTrip(null);
      });
    return () => {
      alive = false;
    };
    // Refetch when the repo changes (sign in/out) but not on our own edits' version bumps
    // so in-progress edits are not clobbered.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [repo, id]);

  // Pick up external changes (e.g. sync) only if nothing is being edited locally.
  const lastVersion = useRef(version);
  useEffect(() => {
    if (lastVersion.current === version) return;
    lastVersion.current = version;
    if (editingName || (trip && notes !== trip.notes)) return;
    repo.getTrip(id).then((t) => t && setTrip(t)).catch(() => {});
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [version]);

  useEffect(() => {
    if (editingName) nameRef.current?.select();
  }, [editingName]);

  const points = useMemo(() => trip?.points ?? [], [trip]);
  const stops = useMemo(() => trip?.stops ?? [], [trip]);
  const series = useMemo(() => (trip ? speedSeries(points, trip.startTime) : []), [points, trip]);

  if (trip === undefined) {
    return (
      <div className="mx-auto max-w-3xl animate-pulse space-y-4">
        <div className="h-8 w-2/3 rounded-xl bg-ink-800" />
        <div className="h-4 w-1/2 rounded bg-ink-800" />
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          {Array.from({ length: 8 }, (_, i) => (
            <div key={i} className="h-20 rounded-3xl bg-ink-850" />
          ))}
        </div>
        <div className="h-[50vh] rounded-3xl bg-ink-850" />
      </div>
    );
  }

  if (trip === null) {
    return (
      <div className="mx-auto max-w-3xl">
        <Empty title="Trip not found">
          <p>{error ?? 'It may have been deleted, or it is stored on another device or account.'}</p>
          <Link to="/trips" className="mt-4 inline-flex font-semibold text-accent">
            Back to My Trips
          </Link>
        </Empty>
      </div>
    );
  }

  const s = trip.stats;
  const isNew = params.get('new') === '1';
  const from = place(trip.startLocation, trip.startLat, trip.startLng, 'Unknown start');
  const to =
    trip.status === 'recording' && !trip.endLocation
      ? 'In progress'
      : place(trip.endLocation, trip.endLat, trip.endLng, 'Unknown destination');
  const endTime = trip.endTime ?? (points.length ? points[points.length - 1].t : null);

  async function saveName() {
    const n = name.trim();
    setEditingName(false);
    if (!trip || !n || n === trip.name) {
      setName(trip?.name ?? '');
      return;
    }
    try {
      await repo.updateTrip(trip.id, { name: n });
      setTrip({ ...trip, name: n });
      notifyChanged();
    } catch (e) {
      setName(trip.name);
      setError(e instanceof Error ? e.message : 'Could not rename trip');
    }
  }

  async function saveNotes() {
    if (!trip) return;
    setSavingNotes(true);
    try {
      await repo.updateTrip(trip.id, { notes });
      setTrip({ ...trip, notes });
      setNotesSaved(true);
      setTimeout(() => setNotesSaved(false), 2000);
      notifyChanged();
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Could not save notes');
    } finally {
      setSavingNotes(false);
    }
  }

  async function doDelete() {
    if (!trip) return;
    setDeleting(true);
    try {
      await repo.deleteTrip(trip.id);
      notifyChanged();
      navigate('/trips', { replace: true });
    } catch (e) {
      setDeleting(false);
      setConfirmDelete(false);
      setError(e instanceof Error ? e.message : 'Could not delete trip');
    }
  }

  return (
    <div className="mx-auto max-w-3xl space-y-4 pb-8">
      {isNew && (
        <div className="flex items-center justify-between gap-3 rounded-2xl bg-accent/10 px-4 py-3 ring-1 ring-accent/30">
          <div className="flex items-center gap-2 text-sm font-semibold text-accent">
            <svg viewBox="0 0 20 20" className="h-5 w-5" fill="currentColor" aria-hidden>
              <path d="M10 18a8 8 0 1 0 0-16 8 8 0 0 0 0 16Zm3.7-9.3-4 4a1 1 0 0 1-1.4 0l-2-2a1 1 0 1 1 1.4-1.4L9 10.6l3.3-3.3a1 1 0 0 1 1.4 1.4Z" />
            </svg>
            Trip saved
          </div>
          <button
            type="button"
            onClick={() => {
              params.delete('new');
              setParams(params, { replace: true });
            }}
            className="text-xs font-semibold text-slate-300 hover:text-white"
          >
            Dismiss
          </button>
        </div>
      )}

      {error && <div className="rounded-2xl bg-rose-500/10 px-4 py-3 text-sm text-rose-300 ring-1 ring-rose-500/30">{error}</div>}

      {/* Header */}
      <div>
        <Link to="/trips" className="text-xs font-semibold text-slate-400 hover:text-white">
          ← My Trips
        </Link>
        <div className="mt-2 flex items-start gap-2">
          {editingName ? (
            <input
              ref={nameRef}
              value={name}
              onChange={(e) => setName(e.target.value)}
              onBlur={saveName}
              onKeyDown={(e) => {
                if (e.key === 'Enter') e.currentTarget.blur();
                if (e.key === 'Escape') {
                  setName(trip.name);
                  setEditingName(false);
                }
              }}
              maxLength={120}
              aria-label="Trip name"
              className={cx(inputCls, 'text-xl font-bold')}
            />
          ) : (
            <button
              type="button"
              onClick={() => setEditingName(true)}
              className="group flex min-w-0 items-center gap-2 text-left"
              title="Rename trip"
            >
              <h1 className="truncate text-2xl font-bold tracking-tight text-white">{trip.name || 'Untitled trip'}</h1>
              <svg viewBox="0 0 20 20" className="h-4 w-4 shrink-0 text-slate-500 group-hover:text-accent" fill="currentColor" aria-hidden>
                <path d="M13.6 3.6a2 2 0 0 1 2.8 2.8l-8.5 8.5-3.6.8.8-3.6 8.5-8.5Z" />
              </svg>
            </button>
          )}
          {trip.status === 'recording' && (
            <span className="mt-1.5 shrink-0 rounded-full bg-amber-400/15 px-2.5 py-1 text-[11px] font-semibold text-amber-300 ring-1 ring-amber-400/30">
              Incomplete
            </span>
          )}
        </div>
        <div className="mt-2 flex items-center gap-2 text-sm text-slate-300">
          <span className="h-2 w-2 shrink-0 rounded-full bg-accent" aria-hidden />
          <span className="min-w-0">
            {from} <span className="text-slate-500">→</span> {to}
          </span>
        </div>
        <div className="mt-1 text-xs tabular-nums text-slate-400">
          {fmtDateTime(trip.startTime)}
          {endTime != null && <> – {fmtDateTime(endTime)}</>}
        </div>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
        <Stat label="Distance" value={fmtKm(s.distance)} unit="km" big className="col-span-2 sm:col-span-1" />
        <Stat label="Total time" value={fmtDuration(s.duration)} />
        <Stat label="Moving avg" value={fmtKmh(s.movingAvgSpeed)} unit="km/h" />
        <Stat label="Overall avg" value={fmtKmh(s.avgSpeed)} unit="km/h" />
        <Stat label="Max speed" value={fmtKmh(s.maxSpeed)} unit="km/h" />
        <Stat label="Moving time" value={fmtDuration(s.movingTime)} />
        <Stat label="Stopped time" value={fmtDuration(s.stoppedTime)} />
        <Stat label="Stops" value={trip.stopCount ?? stops.length} />
        {s.pausedTime > 0 && <Stat label="Paused" value={fmtDuration(s.pausedTime)} />}
      </div>

      {/* Map */}
      <Card className="overflow-hidden">
        {points.length ? (
          <RouteMap
            points={points}
            stops={stops}
            colorBySpeed
            showDistanceMarkers
            showEnd={trip.status === 'completed'}
            className="h-[60vh] w-full sm:h-[480px]"
          />
        ) : (
          <div className="flex h-48 items-center justify-center text-sm text-slate-400">No route points were recorded.</div>
        )}
      </Card>

      <TimeSplitBar moving={s.movingTime} stopped={s.stoppedTime} paused={s.pausedTime} />

      {/* Speed chart */}
      {series.length > 1 && (
        <Card className="p-4">
          <div className="flex items-baseline justify-between">
            <div className="text-[11px] font-medium uppercase tracking-wider text-slate-400">Speed over time</div>
            <div className="text-xs text-slate-500">km/h</div>
          </div>
          <div className="mt-3 h-44">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={series} margin={{ top: 4, right: 4, bottom: 0, left: -20 }}>
                <defs>
                  <linearGradient id="speedFill" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor={ACCENT} stopOpacity={0.35} />
                    <stop offset="100%" stopColor={ACCENT} stopOpacity={0} />
                  </linearGradient>
                </defs>
                <CartesianGrid vertical={false} stroke="rgba(255,255,255,0.06)" />
                <XAxis
                  dataKey="min"
                  type="number"
                  domain={['dataMin', 'dataMax']}
                  tickFormatter={(m: number) => fmtClock(m * 60000)}
                  tick={{ fill: '#64748b', fontSize: 11 }}
                  axisLine={false}
                  tickLine={false}
                  minTickGap={40}
                />
                <YAxis tick={{ fill: '#64748b', fontSize: 11 }} axisLine={false} tickLine={false} width={44} allowDecimals={false} />
                <Tooltip content={<ChartTooltip />} cursor={{ stroke: 'rgba(255,255,255,0.25)', strokeWidth: 1 }} />
                <Area
                  type="monotone"
                  dataKey="kmh"
                  stroke={ACCENT}
                  strokeWidth={2}
                  fill="url(#speedFill)"
                  isAnimationActive={false}
                  activeDot={{ r: 4, fill: ACCENT, stroke: '#10141c', strokeWidth: 2 }}
                />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </Card>
      )}

      {/* Stops */}
      <Card className="overflow-hidden">
        <div className="flex items-baseline justify-between px-4 pt-4">
          <h2 className="text-base font-semibold text-white">Stops</h2>
          <span className="text-xs tabular-nums text-slate-400">
            {stops.filter((x) => x.kind === 'short').length} traffic · {stops.filter((x) => x.kind === 'break').length} breaks
          </span>
        </div>
        <div className="mt-2">
          <StopsList stops={stops} />
        </div>
      </Card>

      {/* Notes */}
      <Card className="p-4">
        <h2 className="text-base font-semibold text-white">Notes</h2>
        <textarea
          value={notes}
          onChange={(e) => setNotes(e.target.value)}
          rows={4}
          placeholder="Add notes about this trip…"
          className={cx(inputCls, 'mt-3 resize-y')}
        />
        <div className="mt-3 flex items-center justify-end gap-3">
          {notesSaved && <span className="text-xs font-semibold text-accent">Saved</span>}
          <Button variant="primary" onClick={saveNotes} disabled={savingNotes || notes === (trip.notes ?? '')} className="py-2.5">
            {savingNotes ? 'Saving…' : 'Save notes'}
          </Button>
        </div>
      </Card>

      {/* Danger zone */}
      <Card className="p-4">
        {confirmDelete ? (
          <div className="space-y-3">
            <p className="text-sm text-slate-300">Delete this trip permanently? Its route, stops and notes will be removed.</p>
            <div className="flex gap-2">
              <Button variant="danger" onClick={doDelete} disabled={deleting} className="flex-1">
                {deleting ? 'Deleting…' : 'Delete trip'}
              </Button>
              <Button variant="secondary" onClick={() => setConfirmDelete(false)} disabled={deleting} className="flex-1">
                Cancel
              </Button>
            </div>
          </div>
        ) : (
          <Button variant="ghost" onClick={() => setConfirmDelete(true)} className="w-full text-rose-400 hover:bg-rose-500/10">
            Delete trip
          </Button>
        )}
      </Card>
    </div>
  );
}

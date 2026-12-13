import { useEffect, useMemo, useState, type ReactElement, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { Bar, BarChart, CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { useAuth } from '../state/AuthContext';
import { Card, Empty, PageHeader, Stat } from '../components/ui';
import { lifetimeTotals, monthlyBuckets, tripSeries } from '../lib/analytics';
import { fmtDate, fmtDuration, fmtKm, fmtKmh } from '../lib/format';
import type { TripSummary } from '../lib/types';

const ACCENT = '#3ee0a1';
const STOPPED = '#f2a600';
const AXIS = { fill: '#64748b', fontSize: 11 };
const GRID = 'rgba(255,255,255,0.06)';
const CURSOR_FILL = 'rgba(255,255,255,0.04)';

interface TipRow {
  label: string;
  value: string;
  color?: string;
}

function TipBox({ title, rows }: { title: ReactNode; rows: TipRow[] }) {
  return (
    <div className="min-w-[120px] rounded-xl bg-ink-900/95 px-3 py-2 text-xs shadow-xl ring-1 ring-white/10">
      <div className="mb-1 max-w-[200px] truncate text-slate-400">{title}</div>
      {rows.map((r) => (
        <div key={r.label} className="flex items-center justify-between gap-3">
          <span className="flex items-center gap-1.5 text-slate-400">
            {r.color && <span className="h-2 w-2 rounded-sm" style={{ background: r.color }} />}
            {r.label}
          </span>
          <span className="font-semibold tabular-nums text-white">{r.value}</span>
        </div>
      ))}
    </div>
  );
}

/** Builds a Recharts `content` renderer from the hovered datum. */
function tip<T>(render: (d: T) => { title: ReactNode; rows: TipRow[] }) {
  return function Content({ active, payload }: { active?: boolean; payload?: readonly { payload: T }[] }) {
    if (!active || !payload?.length) return null;
    const { title, rows } = render(payload[0].payload);
    return <TipBox title={title} rows={rows} />;
  };
}

function ChartCard({ title, unit, legend, children }: { title: string; unit?: string; legend?: ReactNode; children: ReactNode }) {
  return (
    <Card className="p-4">
      <div className="flex items-baseline justify-between gap-3">
        <h2 className="text-sm font-semibold text-white">{title}</h2>
        {unit && <span className="text-xs text-slate-500">{unit}</span>}
      </div>
      {legend && <div className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-xs text-slate-400">{legend}</div>}
      <div className="mt-3 h-52">
        <ResponsiveContainer width="100%" height="100%">
          {children as ReactElement}
        </ResponsiveContainer>
      </div>
    </Card>
  );
}

function LegendItem({ color, label }: { color: string; label: string }) {
  return (
    <span className="flex items-center gap-1.5">
      <span className="h-2.5 w-2.5 rounded-sm" style={{ background: color }} />
      {label}
    </span>
  );
}

const shortDate = (t: number) => new Date(t).toLocaleDateString(undefined, { day: 'numeric', month: 'short' });
const hrs = (h: number) => fmtDuration(h * 3_600_000);

export default function Analytics() {
  const { repo, version } = useAuth();
  const [trips, setTrips] = useState<TripSummary[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let alive = true;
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

  const totals = useMemo(() => lifetimeTotals(trips ?? []), [trips]);
  const months = useMemo(() => monthlyBuckets(trips ?? []), [trips]);
  // Short histories read better in minutes than as fractions of an hour.
  const timeInMinutes = months.every((m) => m.movingH + m.stoppedH < 2);
  const timeData = useMemo(
    () => months.map((m) => ({ ...m, movingV: timeInMinutes ? m.movingH * 60 : m.movingH, stoppedV: timeInMinutes ? m.stoppedH * 60 : m.stoppedH })),
    [months, timeInMinutes],
  );
  const perTrip = useMemo(() => tripSeries(trips ?? [], 20).map((p, i) => ({ ...p, idx: i })), [trips]);

  if (trips == null) {
    return (
      <div className="mx-auto max-w-5xl animate-pulse">
        <div className="mb-5 h-8 w-40 rounded-xl bg-ink-800" />
        <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
          {Array.from({ length: 8 }, (_, i) => (
            <div key={i} className="h-24 rounded-3xl bg-ink-850" />
          ))}
        </div>
        <div className="mt-4 grid gap-4 lg:grid-cols-2">
          {[0, 1].map((i) => (
            <div key={i} className="h-72 rounded-3xl bg-ink-850" />
          ))}
        </div>
      </div>
    );
  }

  if (totals.trips === 0) {
    return (
      <div className="mx-auto max-w-5xl">
        <PageHeader title="Analytics" subtitle="Your driving, over time" />
        {error && <div className="mb-4 rounded-2xl bg-rose-500/10 px-4 py-3 text-sm text-rose-300 ring-1 ring-rose-500/30">{error}</div>}
        <Empty title="No completed trips yet">
          <p>Finish a trip and your lifetime stats and charts will appear here.</p>
          <Link
            to="/live"
            className="mt-4 inline-flex rounded-2xl bg-accent px-5 py-3 text-sm font-semibold text-ink-950 hover:brightness-110"
          >
            Start a trip
          </Link>
        </Empty>
      </div>
    );
  }

  const { longestTrip, maxSpeedTrip } = totals;

  const MonthDistanceTip = tip<(typeof months)[number]>((d) => ({
    title: d.label,
    rows: [{ label: 'Distance', value: `${d.distanceKm.toFixed(1)} km` }],
  }));
  const MonthTripsTip = tip<(typeof months)[number]>((d) => ({
    title: d.label,
    rows: [{ label: 'Trips', value: String(d.trips) }],
  }));
  const MonthTimeTip = tip<(typeof months)[number]>((d) => ({
    title: d.label,
    rows: [
      { label: 'Driving', value: hrs(d.movingH), color: ACCENT },
      { label: 'Stopped', value: hrs(d.stoppedH), color: STOPPED },
    ],
  }));
  const AvgTip = tip<(typeof perTrip)[number]>((d) => ({
    title: `${d.name} · ${shortDate(d.date)}`,
    rows: [{ label: 'Avg speed', value: `${d.avgKmh.toFixed(0)} km/h` }],
  }));
  const MaxTip = tip<(typeof perTrip)[number]>((d) => ({
    title: `${d.name} · ${shortDate(d.date)}`,
    rows: [{ label: 'Max speed', value: `${d.maxKmh.toFixed(0)} km/h` }],
  }));

  const tripTick = (i: number) => (perTrip[i] ? shortDate(perTrip[i].date) : '');
  const barRadius: [number, number, number, number] = [4, 4, 0, 0];

  return (
    <div className="mx-auto max-w-5xl space-y-4 pb-8">
      <PageHeader title="Analytics" subtitle={`${totals.trips} completed trip${totals.trips === 1 ? '' : 's'}`} />
      {error && <div className="rounded-2xl bg-rose-500/10 px-4 py-3 text-sm text-rose-300 ring-1 ring-rose-500/30">{error}</div>}

      <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
        <Stat label="Lifetime distance" value={fmtKm(totals.distance, 1)} unit="km" big className="col-span-2 lg:col-span-1" />
        <Stat label="Trips" value={totals.trips} />
        <Stat label="Driving time" value={fmtDuration(totals.movingTime)} hint={`${fmtDuration(totals.duration)} total`} />
        <Stat label="Stopped time" value={fmtDuration(totals.stoppedTime)} />
        <Stat label="Overall avg" value={fmtKmh(totals.avgSpeed)} unit="km/h" hint={`${fmtKmh(totals.movingAvgSpeed)} km/h while moving`} />
        <Stat
          label="Top speed"
          value={fmtKmh(totals.maxSpeed)}
          unit="km/h"
          hint={
            maxSpeedTrip && (
              <Link to={`/trips/${maxSpeedTrip.id}`} className="hover:text-accent">
                {maxSpeedTrip.name} · {fmtDate(maxSpeedTrip.startTime)}
              </Link>
            )
          }
        />
        <Stat
          label="Longest trip"
          value={longestTrip ? fmtKm(longestTrip.stats.distance, 1) : '—'}
          unit="km"
          className="col-span-2"
          hint={
            longestTrip && (
              <Link to={`/trips/${longestTrip.id}`} className="hover:text-accent">
                {longestTrip.name} · {fmtDate(longestTrip.startTime)}
              </Link>
            )
          }
        />
      </div>

      <div className="grid gap-4 lg:grid-cols-2">
        <ChartCard title="Distance per month" unit="km · last 12 months">
          <BarChart data={months} margin={{ top: 4, right: 4, bottom: 0, left: -16 }}>
            <CartesianGrid vertical={false} stroke={GRID} />
            <XAxis dataKey="label" tick={AXIS} axisLine={false} tickLine={false} interval="preserveStartEnd" minTickGap={8} />
            <YAxis tick={AXIS} axisLine={false} tickLine={false} width={44} allowDecimals={false} />
            <Tooltip content={<MonthDistanceTip />} cursor={{ fill: CURSOR_FILL }} />
            <Bar dataKey="distanceKm" fill={ACCENT} radius={barRadius} maxBarSize={28} isAnimationActive={false} />
          </BarChart>
        </ChartCard>

        <ChartCard title="Trips per month" unit="trips · last 12 months">
          <BarChart data={months} margin={{ top: 4, right: 4, bottom: 0, left: -16 }}>
            <CartesianGrid vertical={false} stroke={GRID} />
            <XAxis dataKey="label" tick={AXIS} axisLine={false} tickLine={false} interval="preserveStartEnd" minTickGap={8} />
            <YAxis tick={AXIS} axisLine={false} tickLine={false} width={44} allowDecimals={false} />
            <Tooltip content={<MonthTripsTip />} cursor={{ fill: CURSOR_FILL }} />
            <Bar dataKey="trips" fill={ACCENT} radius={barRadius} maxBarSize={28} isAnimationActive={false} />
          </BarChart>
        </ChartCard>

        <ChartCard title="Average speed per trip" unit={`km/h · last ${perTrip.length} trip${perTrip.length === 1 ? '' : 's'}`}>
          <LineChart data={perTrip} margin={{ top: 8, right: 8, bottom: 0, left: -16 }}>
            <CartesianGrid vertical={false} stroke={GRID} />
            <XAxis dataKey="idx" type="category" tickFormatter={tripTick} tick={AXIS} axisLine={false} tickLine={false} minTickGap={24} />
            <YAxis tick={AXIS} axisLine={false} tickLine={false} width={44} allowDecimals={false} />
            <Tooltip content={<AvgTip />} cursor={{ stroke: 'rgba(255,255,255,0.25)', strokeWidth: 1 }} />
            <Line
              type="monotone"
              dataKey="avgKmh"
              stroke={ACCENT}
              strokeWidth={2}
              dot={{ r: 3, fill: ACCENT, stroke: '#10141c', strokeWidth: 2 }}
              activeDot={{ r: 5, fill: ACCENT, stroke: '#10141c', strokeWidth: 2 }}
              isAnimationActive={false}
            />
          </LineChart>
        </ChartCard>

        <ChartCard title="Max speed per trip" unit={`km/h · last ${perTrip.length} trip${perTrip.length === 1 ? '' : 's'}`}>
          <BarChart data={perTrip} margin={{ top: 4, right: 4, bottom: 0, left: -16 }}>
            <CartesianGrid vertical={false} stroke={GRID} />
            <XAxis dataKey="idx" type="category" tickFormatter={tripTick} tick={AXIS} axisLine={false} tickLine={false} minTickGap={24} />
            <YAxis tick={AXIS} axisLine={false} tickLine={false} width={44} allowDecimals={false} />
            <Tooltip content={<MaxTip />} cursor={{ fill: CURSOR_FILL }} />
            <Bar dataKey="maxKmh" fill={ACCENT} radius={barRadius} maxBarSize={24} isAnimationActive={false} />
          </BarChart>
        </ChartCard>

        <div className="lg:col-span-2">
          <ChartCard
            title="Driving vs stopped time"
            unit={`${timeInMinutes ? 'minutes' : 'hours'} · last 12 months`}
            legend={
              <>
                <LegendItem color={ACCENT} label="Driving" />
                <LegendItem color={STOPPED} label="Stopped" />
              </>
            }
          >
            <BarChart data={timeData} margin={{ top: 4, right: 4, bottom: 0, left: -16 }}>
              <CartesianGrid vertical={false} stroke={GRID} />
              <XAxis dataKey="label" tick={AXIS} axisLine={false} tickLine={false} interval="preserveStartEnd" minTickGap={8} />
              <YAxis tick={AXIS} axisLine={false} tickLine={false} width={44} allowDecimals={!timeInMinutes} tickFormatter={(v: number) => `${+v.toFixed(1)}`} />
              <Tooltip content={<MonthTimeTip />} cursor={{ fill: CURSOR_FILL }} />
              <Bar dataKey="movingV" stackId="t" fill={ACCENT} stroke="#10141c" strokeWidth={1} maxBarSize={36} isAnimationActive={false} />
              <Bar dataKey="stoppedV" stackId="t" fill={STOPPED} stroke="#10141c" strokeWidth={1} radius={barRadius} maxBarSize={36} isAnimationActive={false} />
            </BarChart>
          </ChartCard>
        </div>
      </div>
    </div>
  );
}

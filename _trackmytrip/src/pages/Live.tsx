import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Speedometer from '../components/Speedometer';
import GpsBadge from '../components/GpsBadge';
import RouteMap from '../components/map/RouteMap';
import { Button, Card, Stat, cx, inputCls } from '../components/ui';
import { useTracker } from '../state/TrackerContext';
import { fmtClock, fmtCoord, fmtDuration, fmtKm, fmtKmh, fmtTime } from '../lib/format';
import type { Stop } from '../lib/types';

export default function Live() {
  const t = useTracker();
  const nav = useNavigate();
  const { snapshot: s } = t;
  const [ending, setEnding] = useState(false);
  const [name, setName] = useState('');
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [follow] = useState(true);
  const active = s.phase === 'recording' || s.phase === 'paused';
  const fix = s.lastFix;
  const insecure = typeof window !== 'undefined' && !window.isSecureContext;

  useEffect(() => {
    if (!ending) setName('');
  }, [ending]);

  const save = async () => {
    setSaving(true);
    setError(null);
    try {
      const id = await t.end(name);
      setEnding(false);
      nav(`/trips/${id}?new=1`);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    } finally {
      setSaving(false);
    }
  };

  const statusLine =
    s.phase === 'paused'
      ? 'Paused'
      : !active
        ? 'Ready'
        : s.gps === 'lost'
          ? 'Waiting for GPS'
          : s.motion === 'stopped'
            ? s.ongoingStop
              ? `Stopped ${fmtDuration(s.ongoingStop.duration)}`
              : 'Stationary'
            : s.motion === 'moving'
              ? 'Moving'
              : 'Acquiring';

  const allStops: Stop[] = s.ongoingStop ? [...s.stops, s.ongoingStop] : s.stops;

  return (
    <div className="mx-auto max-w-6xl pb-40 lg:pb-8">
      {/* Top bar */}
      <div className="mb-3 flex flex-wrap items-center gap-2">
        <GpsBadge status={active ? s.gps : t.permission === 'denied' ? 'denied' : 'off'} accuracy={s.accuracy} />
        {active && (
          <span className="inline-flex items-center gap-1.5 rounded-full bg-ink-800/90 px-3 py-1.5 text-xs font-medium tabular-nums text-slate-200 ring-1 ring-white/5">
            <span className={cx('h-2 w-2 rounded-full', s.phase === 'recording' ? 'animate-pulse bg-rose-500' : 'bg-amber-400')} />
            {fmtClock(s.stats.duration)}
          </span>
        )}
        {active && (
          <span
            className={cx('rounded-full px-3 py-1.5 text-xs ring-1', t.wakeLock ? 'bg-ink-800/90 text-slate-400 ring-white/5' : 'bg-amber-500/10 text-amber-300 ring-amber-500/20')}
            title="Browsers may pause GPS when the screen turns off"
          >
            {t.wakeLock ? 'Screen kept on' : 'Keep screen on'}
          </span>
        )}
        {t.simulated && active && <span className="rounded-full bg-violet-500/15 px-3 py-1.5 text-xs text-violet-300 ring-1 ring-violet-500/30">Simulated GPS</span>}
      </div>

      {/* Alerts */}
      {insecure && <Alert tone="rose">GPS needs a secure (HTTPS) connection. Open this site over https://.</Alert>}
      {t.permission === 'denied' && (
        <Alert tone="rose">
          Location access is blocked. Allow location for this site in your browser settings (iPhone: Settings › Privacy › Location Services › Safari Websites; Android: tap the lock icon in the address bar › Permissions › Location), then reload.
        </Alert>
      )}
      {active && s.gps === 'lost' && s.phase === 'recording' && (
        <Alert tone="amber">GPS signal lost. Speed is hidden until it returns; time is held and distance resumes from where the signal comes back.</Alert>
      )}
      {active && s.gps === 'poor' && s.phase === 'recording' && (
        <Alert tone="amber">GPS accuracy is low (±{Math.round(s.accuracy ?? 0)} m). Readings are being ignored until it improves.</Alert>
      )}
      {s.phase === 'paused' && <Alert tone="amber">Trip paused. Distance and moving time are not being recorded.</Alert>}

      <div className="grid gap-4 lg:grid-cols-[380px_1fr]">
        {/* Speed + stats */}
        <div className="space-y-4">
          <Card className="px-4 pb-4 pt-5">
            <Speedometer
              speed={active ? s.currentSpeed : null}
              maxSpeed={active ? s.stats.maxSpeed : undefined}
              avgSpeed={active ? s.stats.movingAvgSpeed : undefined}
              status={statusLine}
              size={300}
            />
          </Card>
          <div className="grid grid-cols-2 gap-3">
            <Stat label="Distance" value={fmtKm(s.stats.distance)} unit="km" big />
            <Stat label="Trip time" value={fmtClock(s.stats.duration)} big />
            <Stat label="Avg speed" value={fmtKmh(s.stats.avgSpeed)} unit="km/h" hint={`Moving avg ${fmtKmh(s.stats.movingAvgSpeed)} km/h`} />
            <Stat label="Max speed" value={fmtKmh(s.stats.maxSpeed)} unit="km/h" />
            <Stat label="Moving time" value={fmtClock(s.stats.movingTime)} />
            <Stat label="Stopped time" value={fmtClock(s.stats.stoppedTime)} hint={`${allStops.length} stop${allStops.length === 1 ? '' : 's'}`} />
          </div>
        </div>

        {/* Map + location */}
        <div className="space-y-4">
          <Card className="overflow-hidden">
            <RouteMap
              live
              points={t.points}
              stops={allStops}
              follow={follow}
              current={fix ? { lat: fix.lat, lng: fix.lng, accuracy: fix.accuracy, heading: fix.heading } : null}
              className="h-[46vh] min-h-[300px] w-full lg:h-[62vh]"
            />
          </Card>
          <Card className="p-4">
            <div className="text-[11px] font-medium uppercase tracking-wider text-slate-400">Current location</div>
            <div className="mt-1 text-base font-semibold text-white">{t.currentPlace ?? (fix ? 'Locating…' : active ? 'Waiting for GPS…' : 'Start a trip to see your location')}</div>
            {fix && <div className="mt-0.5 text-xs tabular-nums text-slate-500">{fmtCoord(fix.lat, fix.lng)} · ±{Math.round(fix.accuracy)} m{fix.altitude != null ? ` · ${Math.round(fix.altitude)} m alt` : ''}</div>}
            {t.startPlace && active && <div className="mt-2 text-xs text-slate-400">Started at {t.startPlace} · {fmtTime(s.startTime)}</div>}
          </Card>
          {active && (
            <Card className="p-4">
              <div className="mb-2 flex items-center justify-between">
                <div className="text-[11px] font-medium uppercase tracking-wider text-slate-400">Stops</div>
                <div className="text-xs text-slate-500">≥ 30 s stationary</div>
              </div>
              {allStops.length === 0 ? (
                <div className="text-sm text-slate-500">No stops yet.</div>
              ) : (
                <ol className="divide-y divide-white/5">
                  {allStops.map((st, i) => (
                    <li key={st.arrival} className="flex items-center justify-between gap-3 py-2 text-sm">
                      <span className="flex items-center gap-2">
                        <span className={cx('grid h-6 w-6 place-items-center rounded-full text-[11px] font-bold text-ink-950', st.kind === 'break' ? 'bg-violet-400' : 'bg-amber-400')}>{i + 1}</span>
                        <span className="text-slate-200">
                          {fmtTime(st.arrival)} – {st.departure ? fmtTime(st.departure) : 'now'}
                        </span>
                      </span>
                      <span className="tabular-nums text-slate-400">
                        {fmtDuration(st.duration)} · {st.kind === 'break' ? 'Break' : 'Traffic'}
                      </span>
                    </li>
                  ))}
                </ol>
              )}
            </Card>
          )}
          {!active && (
            <Card className="p-4 text-sm text-slate-400">
              <div className="font-semibold text-slate-200">Before you drive</div>
              <ul className="mt-2 list-disc space-y-1 pl-5">
                <li>Keep this page open and the screen on — mobile browsers pause GPS when the phone locks or the app is in the background.</li>
                <li>Mount the phone with a clear view of the sky for the best accuracy.</li>
                <li>Add TrackMyTrip to your home screen for a full-screen experience.</li>
              </ul>
            </Card>
          )}
        </div>
      </div>

      {/* Controls */}
      <div className="fixed inset-x-0 bottom-[calc(64px+env(safe-area-inset-bottom))] z-30 px-4 pb-3 md:bottom-0 md:left-60 md:pb-5">
        <div className="mx-auto flex max-w-md gap-3 rounded-3xl bg-ink-900/90 p-2 ring-1 ring-white/10 backdrop-blur-xl">
          {!active && (
            <Button variant="primary" className="flex-1 py-4 text-base" onClick={() => t.start()} disabled={insecure}>
              <PlayIcon /> START TRIP
            </Button>
          )}
          {s.phase === 'recording' && (
            <Button variant="warn" className="flex-1 py-4 text-base" onClick={t.pause}>
              <PauseIcon /> PAUSE
            </Button>
          )}
          {s.phase === 'paused' && (
            <Button variant="primary" className="flex-1 py-4 text-base" onClick={t.resume}>
              <PlayIcon /> RESUME
            </Button>
          )}
          {active && (
            <Button variant="danger" className="flex-1 py-4 text-base" onClick={() => setEnding(true)}>
              <StopIcon /> END TRIP
            </Button>
          )}
        </div>
      </div>

      {ending && (
        <div className="fixed inset-0 z-50 flex items-end justify-center bg-black/60 p-4 backdrop-blur-sm sm:items-center" role="dialog" aria-modal>
          <Card className="w-full max-w-md p-5">
            <h2 className="text-lg font-bold text-white">End trip?</h2>
            <p className="mt-1 text-sm text-slate-400">
              {fmtKm(s.stats.distance)} km in {fmtDuration(s.stats.duration)} · {allStops.length} stops
            </p>
            <label className="mt-4 block text-xs font-medium text-slate-400" htmlFor="tripname">
              Trip name (optional)
            </label>
            <input
              id="tripname"
              autoFocus
              className={cx(inputCls, 'mt-1')}
              placeholder="e.g. Hyderabad to Bangalore Road Trip"
              value={name}
              onChange={(e) => setName(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && !saving && save()}
              maxLength={120}
            />
            {error && <p className="mt-2 text-sm text-rose-400">{error}</p>}
            <div className="mt-5 grid grid-cols-2 gap-3">
              <Button onClick={() => setEnding(false)} disabled={saving}>
                Keep tracking
              </Button>
              <Button variant="primary" onClick={save} disabled={saving}>
                {saving ? 'Saving…' : 'Save trip'}
              </Button>
            </div>
            <button
              className="mt-4 w-full text-center text-xs text-slate-500 underline-offset-2 hover:text-rose-400 hover:underline"
              disabled={saving}
              onClick={async () => {
                if (confirm('Discard this trip? The recorded route will be deleted.')) {
                  await t.discard();
                  setEnding(false);
                }
              }}
            >
              Discard trip without saving
            </button>
          </Card>
        </div>
      )}
    </div>
  );
}

function Alert({ tone, children }: { tone: 'rose' | 'amber'; children: React.ReactNode }) {
  return (
    <div
      className={cx(
        'mb-3 rounded-2xl px-4 py-3 text-sm ring-1',
        tone === 'rose' ? 'bg-rose-500/10 text-rose-200 ring-rose-500/20' : 'bg-amber-500/10 text-amber-200 ring-amber-500/20',
      )}
    >
      {children}
    </div>
  );
}

const PlayIcon = () => (
  <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden>
    <path d="M8 5.14v13.72a1 1 0 0 0 1.52.85l10.6-6.86a1 1 0 0 0 0-1.7L9.52 4.29A1 1 0 0 0 8 5.14Z" />
  </svg>
);
const PauseIcon = () => (
  <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden>
    <rect x="6" y="5" width="4" height="14" rx="1" />
    <rect x="14" y="5" width="4" height="14" rx="1" />
  </svg>
);
const StopIcon = () => (
  <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden>
    <rect x="5" y="5" width="14" height="14" rx="2" />
  </svg>
);

import { useEffect, useState } from 'react';
import type { Stop } from '../lib/types';
import { fmtCoord, fmtDuration, fmtTime } from '../lib/format';
import { reverseGeocode } from '../lib/geocode';
import { cx } from './ui';

const GEOCODE_LIMIT = 20;

function KindBadge({ kind }: { kind: Stop['kind'] }) {
  return kind === 'break' ? (
    <span className="inline-flex rounded-full bg-sky-400/15 px-2 py-0.5 text-[11px] font-semibold text-sky-300 ring-1 ring-sky-400/30">
      Break
    </span>
  ) : (
    <span className="inline-flex rounded-full bg-amber-400/15 px-2 py-0.5 text-[11px] font-semibold text-amber-300 ring-1 ring-amber-400/30">
      Traffic stop
    </span>
  );
}

/** Lazily resolves place names for the first stops that have no stored label (sequentially, to respect geocoder limits). */
function useStopLabels(stops: Stop[]) {
  const [labels, setLabels] = useState<Record<number, string | null>>({});
  useEffect(() => {
    let alive = true;
    setLabels({});
    (async () => {
      for (let i = 0; i < Math.min(stops.length, GEOCODE_LIMIT); i++) {
        if (!alive) return;
        const s = stops[i];
        if (s.label) continue;
        try {
          const name = await reverseGeocode(s.lat, s.lng);
          if (!alive) return;
          setLabels((l) => ({ ...l, [i]: name }));
        } catch {
          if (alive) setLabels((l) => ({ ...l, [i]: null }));
        }
      }
    })();
    return () => {
      alive = false;
    };
  }, [stops]);
  return labels;
}

export default function StopsList({ stops }: { stops: Stop[] }) {
  const labels = useStopLabels(stops);
  if (!stops.length) {
    return <div className="px-4 py-6 text-center text-sm text-slate-400">No stops recorded on this trip.</div>;
  }
  return (
    <ol className="divide-y divide-white/5">
      {stops.map((s, i) => {
        const label = s.label || labels[i];
        const pending = !s.label && i < GEOCODE_LIMIT && !(i in labels);
        return (
          <li key={`${s.arrival}-${i}`} className="flex gap-3 px-4 py-3">
            <div
              className={cx(
                'mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full text-xs font-bold tabular-nums',
                s.kind === 'break' ? 'bg-sky-400/15 text-sky-300' : 'bg-amber-400/15 text-amber-300',
              )}
            >
              {i + 1}
            </div>
            <div className="min-w-0 flex-1">
              <div className="flex items-start justify-between gap-2">
                <div className={cx('min-w-0 text-sm', label ? 'text-white' : 'text-slate-400')}>
                  {label ? (
                    <span className="line-clamp-2">{label}</span>
                  ) : pending ? (
                    <span className="inline-block h-3.5 w-40 animate-pulse rounded bg-ink-700 align-middle" />
                  ) : (
                    <span className="tabular-nums">{fmtCoord(s.lat, s.lng)}</span>
                  )}
                </div>
                <KindBadge kind={s.kind} />
              </div>
              <div className="mt-1 flex flex-wrap gap-x-3 gap-y-0.5 text-xs tabular-nums text-slate-400">
                <span>
                  {fmtTime(s.arrival)} – {s.departure != null ? fmtTime(s.departure) : 'ongoing'}
                </span>
                <span className="font-semibold text-slate-200">{fmtDuration(s.duration)}</span>
              </div>
            </div>
          </li>
        );
      })}
    </ol>
  );
}

import type { GpsStatus } from '../lib/types';
import { cx } from './ui';

const META: Record<GpsStatus, { label: string; dot: string; text: string; bars: number }> = {
  off: { label: 'GPS off', dot: 'bg-slate-500', text: 'text-slate-400', bars: 0 },
  acquiring: { label: 'Finding GPS…', dot: 'bg-sky-400 animate-pulse', text: 'text-sky-300', bars: 0 },
  good: { label: 'GPS good', dot: 'bg-emerald-400', text: 'text-emerald-300', bars: 3 },
  fair: { label: 'GPS fair', dot: 'bg-amber-400', text: 'text-amber-300', bars: 2 },
  poor: { label: 'GPS weak', dot: 'bg-orange-500', text: 'text-orange-300', bars: 1 },
  lost: { label: 'Signal lost', dot: 'bg-rose-500 animate-pulse', text: 'text-rose-300', bars: 0 },
  denied: { label: 'Location blocked', dot: 'bg-rose-500', text: 'text-rose-300', bars: 0 },
  unavailable: { label: 'GPS unavailable', dot: 'bg-rose-500', text: 'text-rose-300', bars: 0 },
};

export default function GpsBadge({ status, accuracy }: { status: GpsStatus; accuracy: number | null }) {
  const m = META[status];
  const showAcc = accuracy != null && ['good', 'fair', 'poor'].includes(status);
  return (
    <div className="inline-flex items-center gap-2 rounded-full bg-ink-800/90 px-3 py-1.5 text-xs font-medium ring-1 ring-white/5 backdrop-blur">
      <span className="flex items-end gap-[2px]" aria-hidden>
        {[1, 2, 3].map((b) => (
          <span key={b} className={cx('w-[3px] rounded-sm', b <= m.bars ? m.dot.replace(' animate-pulse', '') : 'bg-ink-600')} style={{ height: 4 + b * 3 }} />
        ))}
      </span>
      <span className={m.text}>{m.label}</span>
      {showAcc && <span className="tabular-nums text-slate-500">±{Math.round(accuracy!)} m</span>}
    </div>
  );
}

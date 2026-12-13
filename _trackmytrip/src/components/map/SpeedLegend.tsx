import { SPEED_BANDS, UNKNOWN_SPEED_COLOR } from '../../lib/maps/route';

/** Small speed-colour legend overlay (km/h) for summary maps. */
export function SpeedLegend({ className = 'left-2 bottom-2' }: { className?: string }) {
  return (
    <div
      className={`pointer-events-none absolute z-10 rounded-xl bg-ink-950/80 px-2.5 py-1.5 text-[10px] text-slate-300 ring-1 ring-white/10 backdrop-blur ${className}`}
    >
      <div className="mb-1 font-medium uppercase tracking-wider text-slate-500">km/h</div>
      <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
        {SPEED_BANDS.map((b) => (
          <span key={b.key} className="flex items-center gap-1">
            <span className="h-1.5 w-3 rounded-full" style={{ background: b.color }} />
            {b.label}
          </span>
        ))}
        <span className="flex items-center gap-1">
          <span className="h-1.5 w-3 rounded-full" style={{ background: UNKNOWN_SPEED_COLOR }} />?
        </span>
      </div>
    </div>
  );
}

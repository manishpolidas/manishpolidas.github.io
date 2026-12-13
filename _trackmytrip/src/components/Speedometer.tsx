import { useEffect, useRef, useState } from 'react';
import { msToKmh } from '../lib/geo';

/** Tween a number toward its target so the dial and digits move smoothly between fixes. */
function useTween(target: number, ms = 700) {
  const [v, setV] = useState(target);
  const from = useRef(target);
  const cur = useRef(target);
  useEffect(() => {
    from.current = cur.current;
    const t0 = performance.now();
    let raf = 0;
    const step = (t: number) => {
      const k = Math.min(1, (t - t0) / ms);
      const e = 1 - Math.pow(1 - k, 3);
      cur.current = from.current + (target - from.current) * e;
      setV(cur.current);
      if (k < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [target, ms]);
  return v;
}

const START = 135; // degrees, measured clockwise from 3 o'clock
const SWEEP = 270;

function polar(cx: number, cy: number, r: number, deg: number) {
  const a = (deg * Math.PI) / 180;
  return [cx + r * Math.cos(a), cy + r * Math.sin(a)];
}
function arc(cx: number, cy: number, r: number, a0: number, a1: number) {
  const [x0, y0] = polar(cx, cy, r, a0);
  const [x1, y1] = polar(cx, cy, r, a1);
  const large = a1 - a0 > 180 ? 1 : 0;
  return `M ${x0} ${y0} A ${r} ${r} 0 ${large} 1 ${x1} ${y1}`;
}

export default function Speedometer({
  speed,
  maxSpeed,
  avgSpeed,
  status,
  size = 300,
}: {
  /** m/s, null when unknown (no GPS) */
  speed: number | null;
  maxSpeed?: number;
  avgSpeed?: number;
  status?: string;
  size?: number;
}) {
  const kmh = speed == null ? 0 : msToKmh(speed);
  const maxKmh = maxSpeed ? msToKmh(maxSpeed) : 0;
  const scale = Math.max(kmh, maxKmh) > 150 ? 240 : Math.max(kmh, maxKmh) > 110 ? 160 : 120;
  const shown = useTween(kmh);
  const frac = Math.min(1, shown / scale);
  const c = 150;
  const r = 128;
  const ticks = [];
  const major = scale / (scale === 240 ? 12 : 6);
  for (let v = 0; v <= scale; v += major / 2) {
    const deg = START + (v / scale) * SWEEP;
    const isMajor = Math.abs(v / major - Math.round(v / major)) < 1e-6;
    const [x0, y0] = polar(c, c, r - 16, deg);
    const [x1, y1] = polar(c, c, r - (isMajor ? 28 : 22), deg);
    ticks.push(
      <line key={v} x1={x0} y1={y0} x2={x1} y2={y1} stroke={isMajor ? '#64748b' : '#334155'} strokeWidth={isMajor ? 2 : 1.25} strokeLinecap="round" />,
    );
    if (isMajor) {
      const [tx, ty] = polar(c, c, r - 42, deg);
      ticks.push(
        <text key={`t${v}`} x={tx} y={ty} fill="#64748b" fontSize="11" textAnchor="middle" dominantBaseline="central" className="tabular-nums">
          {v}
        </text>,
      );
    }
  }
  const color = kmh >= 110 ? '#fb7185' : kmh >= 80 ? '#fbbf24' : '#3ee0a1';
  const maxDeg = START + Math.min(1, maxKmh / scale) * SWEEP;
  const [mx0, my0] = polar(c, c, r + 9, maxDeg);
  const [mx1, my1] = polar(c, c, r - 9, maxDeg);
  const unknown = speed == null;

  return (
    <div className="relative mx-auto select-none" style={{ width: size, maxWidth: '100%', aspectRatio: '1 / 0.86' }}>
      <svg viewBox="0 0 300 258" className="h-full w-full overflow-visible" role="img" aria-label={unknown ? 'Speed unavailable' : `${Math.round(kmh)} kilometres per hour`}>
        <defs>
          <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="4" result="b" />
            <feMerge>
              <feMergeNode in="b" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>
        <path d={arc(c, c, r, START, START + SWEEP)} stroke="#1e2531" strokeWidth="14" fill="none" strokeLinecap="round" />
        {!unknown && frac > 0.002 && (
          <path
            d={arc(c, c, r, START, START + frac * SWEEP)}
            stroke={color}
            strokeWidth="14"
            fill="none"
            strokeLinecap="round"
            filter="url(#glow)"
            style={{ transition: 'stroke 400ms' }}
          />
        )}
        {ticks}
        {maxKmh > 0 && <line x1={mx0} y1={my0} x2={mx1} y2={my1} stroke="#fb7185" strokeWidth="3" strokeLinecap="round" />}
      </svg>
      <div className="pointer-events-none absolute inset-0 flex flex-col items-center justify-center pt-2">
        <div className={`font-bold leading-none tracking-tighter tabular-nums ${unknown ? 'text-slate-600' : 'text-white'}`} style={{ fontSize: size * 0.27 }}>
          {unknown ? '—' : Math.round(shown)}
        </div>
        <div className="mt-1 text-sm font-medium uppercase tracking-[0.2em] text-slate-400">km/h</div>
        {status && <div className="mt-2 text-xs text-slate-500">{status}</div>}
      </div>
      {(avgSpeed != null || maxSpeed != null) && (
        <div className="absolute bottom-0 left-0 right-0 flex justify-between px-6 text-center text-xs">
          <div>
            <div className="text-slate-500">AVG</div>
            <div className="font-semibold tabular-nums text-slate-200">{avgSpeed != null ? msToKmh(avgSpeed).toFixed(0) : '—'}</div>
          </div>
          <div>
            <div className="text-rose-400/80">MAX</div>
            <div className="font-semibold tabular-nums text-slate-200">{maxSpeed != null ? msToKmh(maxSpeed).toFixed(0) : '—'}</div>
          </div>
        </div>
      )}
    </div>
  );
}

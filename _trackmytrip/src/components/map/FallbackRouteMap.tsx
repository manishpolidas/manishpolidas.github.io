/**
 * Dependency-free SVG route renderer used when no Google Maps key is configured or the
 * Maps API fails to load. Equirectangular projection fitted to the route bounds.
 */
import { useEffect, useMemo, useRef, useState } from 'react';
import { simplify } from '../../lib/geo';
import { fmtCoord, fmtDuration, fmtTime } from '../../lib/format';
import {
  CURRENT_COLOR,
  END_COLOR,
  GAP_COLOR,
  ROUTE_COLOR,
  START_COLOR,
  STOP_COLORS,
  colorRuns,
  distanceMarkers,
  splitSegments,
} from '../../lib/maps/route';
import type { TrackPoint } from '../../lib/types';
import type { RouteMapProps } from './RouteMap.types';
import { SpeedLegend } from './SpeedLegend';

export type FallbackReason = 'no-key' | 'error' | null;

const M_PER_DEG = 111320;
const PAD = 28;
const MIN_SPAN_M = 250;

function niceScale(maxM: number): number {
  const steps = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000];
  let best = steps[0];
  for (const s of steps) if (s <= maxM) best = s;
  return best;
}

export default function FallbackRouteMap({
  points,
  stops = [],
  live,
  current,
  colorBySpeed,
  showDistanceMarkers,
  showEnd,
  className,
  reason = 'no-key',
}: RouteMapProps & { reason?: FallbackReason }) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const [size, setSize] = useState({ w: 400, h: 300 });

  useEffect(() => {
    const el = wrapRef.current;
    if (!el) return;
    const update = () => {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) setSize((s) => (s.w === r.width && s.h === r.height ? s : { w: r.width, h: r.height }));
    };
    update();
    if (typeof ResizeObserver === 'undefined') return;
    const ro = new ResizeObserver(update);
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  const view = useMemo(() => {
    const { w, h } = size;
    const lats: number[] = [];
    const lngs: number[] = [];
    const add = (lat: number, lng: number) => {
      if (isFinite(lat) && isFinite(lng)) {
        lats.push(lat);
        lngs.push(lng);
      }
    };
    for (const p of points) add(p.lat, p.lng);
    for (const s of stops) add(s.lat, s.lng);
    if (live && current) add(current.lat, current.lng);
    if (!lats.length) return null;

    let minLat = Infinity, maxLat = -Infinity, minLng = Infinity, maxLng = -Infinity;
    for (let i = 0; i < lats.length; i++) {
      if (lats[i] < minLat) minLat = lats[i];
      if (lats[i] > maxLat) maxLat = lats[i];
      if (lngs[i] < minLng) minLng = lngs[i];
      if (lngs[i] > maxLng) maxLng = lngs[i];
    }
    const cLat = (minLat + maxLat) / 2;
    const cLng = (minLng + maxLng) / 2;
    const kx = M_PER_DEG * Math.cos((cLat * Math.PI) / 180);
    const spanX = Math.max((maxLng - minLng) * kx, MIN_SPAN_M);
    const spanY = Math.max((maxLat - minLat) * M_PER_DEG, MIN_SPAN_M);
    const scale = Math.min((w - 2 * PAD) / spanX, (h - 2 * PAD) / spanY); // px per metre
    const safeScale = scale > 0 && isFinite(scale) ? scale : 1;
    const project = (lat: number, lng: number): [number, number] => [
      w / 2 + (lng - cLng) * kx * safeScale,
      h / 2 - (lat - cLat) * M_PER_DEG * safeScale,
    ];
    return { project, mPerPx: 1 / safeScale };
  }, [size, points, stops, live, current]);

  const drawing = useMemo(() => {
    if (!view) return null;
    const { project, mPerPx } = view;
    const r = (n: number) => Math.round(n * 10) / 10;
    const toPath = (pts: { lat: number; lng: number }[]) =>
      pts
        .map((p, i) => {
          const [x, y] = project(p.lat, p.lng);
          return `${i ? 'L' : 'M'}${r(x)} ${r(y)}`;
        })
        .join('');
    let segs = splitSegments(points);
    if (points.length > 1500) segs = segs.map((s) => simplify(s, mPerPx * 0.6));

    const lines: { d: string; color: string }[] = [];
    for (const seg of segs) {
      if (colorBySpeed && !live) {
        for (const run of colorRuns(seg)) lines.push({ d: toPath(run.pts), color: run.color });
      } else if (seg.length > 1) lines.push({ d: toPath(seg), color: ROUTE_COLOR });
    }
    const gaps: string[] = [];
    for (let i = 1; i < segs.length; i++) {
      const a = segs[i - 1][segs[i - 1].length - 1];
      const b = segs[i][0];
      gaps.push(toPath([a, b]));
    }
    // Isolated single-point segments are drawn as dots so they don't disappear.
    const dots = segs.filter((s) => s.length === 1).map((s) => project(s[0].lat, s[0].lng));
    return { lines, gaps, dots };
  }, [view, points, colorBySpeed, live]);

  const kmMarks = useMemo(
    () => (showDistanceMarkers && !live && points.length > 1 ? distanceMarkers(points) : []),
    [showDistanceMarkers, live, points],
  );

  const first: TrackPoint | undefined = points[0];
  const last: TrackPoint | undefined = points[points.length - 1];
  const { w, h } = size;

  let scaleBar: { px: number; label: string } | null = null;
  if (view) {
    const m = niceScale(view.mPerPx * Math.min(110, w * 0.3));
    scaleBar = { px: m / view.mPerPx, label: m >= 1000 ? `${m / 1000} km` : `${m} m` };
  }

  return (
    <div ref={wrapRef} className={`relative min-h-[12rem] overflow-hidden bg-ink-900 ${className ?? ''}`}>
      <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} className="absolute inset-0 block" role="img" aria-label="Route map">
        <defs>
          <pattern id="tmt-grid" width="32" height="32" patternUnits="userSpaceOnUse">
            <path d="M32 0H0V32" fill="none" stroke="#ffffff" strokeOpacity="0.04" strokeWidth="1" />
          </pattern>
          <pattern id="tmt-checker" width="6" height="6" patternUnits="userSpaceOnUse">
            <rect width="6" height="6" fill="#ffffff" />
            <rect width="3" height="3" fill="#111827" />
            <rect x="3" y="3" width="3" height="3" fill="#111827" />
          </pattern>
        </defs>
        <rect width={w} height={h} fill="url(#tmt-grid)" />

        {view && drawing && (
          <g>
            {drawing.gaps.map((d, i) => (
              <path key={`g${i}`} d={d} fill="none" stroke={GAP_COLOR} strokeOpacity={0.7} strokeWidth={1.5} strokeDasharray="4 5" strokeLinecap="round" />
            ))}
            {drawing.lines.map((l, i) => (
              <path key={`c${i}`} d={l.d} fill="none" stroke="#07090d" strokeOpacity={0.6} strokeWidth={live ? 8 : 7} strokeLinecap="round" strokeLinejoin="round" />
            ))}
            {drawing.lines.map((l, i) => (
              <path key={`l${i}`} d={l.d} fill="none" stroke={l.color} strokeWidth={live ? 5 : 4} strokeLinecap="round" strokeLinejoin="round" />
            ))}
            {drawing.dots.map(([x, y], i) => (
              <circle key={`d${i}`} cx={x} cy={y} r={2.5} fill={ROUTE_COLOR} />
            ))}

            {kmMarks.map((m, i) => {
              const [x, y] = view.project(m.lat, m.lng);
              return (
                <g key={`k${i}`}>
                  <circle cx={x} cy={y} r={8} fill="#151a24" stroke="#ffffff" strokeOpacity={0.35} />
                  <text x={x} y={y + 3} textAnchor="middle" fontSize="8" fontWeight="600" fill="#e2e8f0">
                    {m.km}
                  </text>
                </g>
              );
            })}

            {stops.map((s, i) => {
              const [x, y] = view.project(s.lat, s.lng);
              return (
                <g key={`s${i}`}>
                  <title>
                    {`Stop #${i + 1}${s.label ? ` · ${s.label}` : ''}\n${s.kind === 'break' ? 'Break' : 'Traffic stop'} · ${fmtDuration(s.duration)}\nArrived ${fmtTime(s.arrival)}${s.departure ? ` · left ${fmtTime(s.departure)}` : ''}`}
                  </title>
                  <circle cx={x} cy={y} r={9} fill={STOP_COLORS[s.kind]} stroke="#07090d" strokeWidth={2} />
                  <text x={x} y={y + 3.5} textAnchor="middle" fontSize="10" fontWeight="700" fill="#07090d">
                    {i + 1}
                  </text>
                </g>
              );
            })}

            {first && (() => {
              const [x, y] = view.project(first.lat, first.lng);
              return (
                <g>
                  <title>{`Start · ${fmtTime(first.t)}\n${fmtCoord(first.lat, first.lng)}`}</title>
                  <circle cx={x} cy={y} r={live ? 7 : 10} fill={START_COLOR} stroke="#07090d" strokeWidth={2} />
                  {!live && (
                    <text x={x} y={y + 3.5} textAnchor="middle" fontSize="10" fontWeight="800" fill="#07090d">
                      S
                    </text>
                  )}
                </g>
              );
            })()}

            {showEnd && !live && last && points.length > 1 && (() => {
              const [x, y] = view.project(last.lat, last.lng);
              return (
                <g>
                  <title>{`Finish · ${fmtTime(last.t)}\n${fmtCoord(last.lat, last.lng)}`}</title>
                  <circle cx={x} cy={y} r={11} fill={END_COLOR} stroke="#07090d" strokeWidth={2} />
                  <circle cx={x} cy={y} r={6} fill="url(#tmt-checker)" />
                </g>
              );
            })()}

            {live && current && (() => {
              const [x, y] = view.project(current.lat, current.lng);
              const acc = Math.min(Math.max(current.accuracy / view.mPerPx, 0), Math.max(w, h));
              return (
                <g>
                  {acc > 8 && <circle cx={x} cy={y} r={acc} fill={CURRENT_COLOR} fillOpacity={0.15} stroke={CURRENT_COLOR} strokeOpacity={0.4} />}
                  {current.heading != null && isFinite(current.heading) && (
                    <path d="M0 -17 L6 -8 L-6 -8 Z" fill={CURRENT_COLOR} transform={`translate(${x} ${y}) rotate(${current.heading})`} />
                  )}
                  <circle cx={x} cy={y} r={7} fill={CURRENT_COLOR} stroke="#ffffff" strokeWidth={2.5} />
                </g>
              );
            })()}
          </g>
        )}
      </svg>

      {!view && (
        <div className="absolute inset-0 flex items-center justify-center text-sm text-slate-500">
          {live ? 'Waiting for GPS fix…' : 'No route recorded'}
        </div>
      )}

      {scaleBar && (
        <div className="pointer-events-none absolute bottom-2 right-2 flex flex-col items-end text-[10px] text-slate-400">
          <span>{scaleBar.label}</span>
          <span className="mt-0.5 h-1.5 border-x border-b border-slate-400" style={{ width: scaleBar.px }} />
        </div>
      )}

      {colorBySpeed && !live && points.length > 1 && <SpeedLegend />}

      {reason && (
        <a
          href="#/settings"
          className="absolute left-2 top-2 max-w-[calc(100%-1rem)] rounded-full bg-ink-950/80 px-3 py-1 text-[11px] text-slate-300 ring-1 ring-white/10 backdrop-blur hover:text-white"
        >
          {reason === 'error'
            ? 'Google Maps could not load — check your API key in Settings. Showing a simple route view.'
            : 'Add a Google Maps API key in Settings to see the road map'}
        </a>
      )}
    </div>
  );
}

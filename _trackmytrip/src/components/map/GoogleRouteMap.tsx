/**
 * Google Maps implementation of RouteMap. Draws only the ACTUAL recorded points (no
 * Directions API). Uses legacy google.maps.Marker with SVG Symbol icons so it works without
 * a Map ID. All overlays and listeners are removed on unmount (StrictMode safe).
 */
import { useEffect, useMemo, useRef, useState } from 'react';
import { fmtCoord, fmtDateTime, fmtDuration, fmtTime } from '../../lib/format';
import { getMapId } from '../../lib/maps/loader';
import {
  CURRENT_COLOR,
  DARK_MAP_STYLES,
  END_COLOR,
  GAP_COLOR,
  ROUTE_COLOR,
  START_COLOR,
  STOP_COLORS,
  colorRuns,
  distanceMarkers,
  drawableSegments,
} from '../../lib/maps/route';
import type { Stop, TrackPoint } from '../../lib/types';
import type { RouteMapProps } from './RouteMap.types';
import { SpeedLegend } from './SpeedLegend';

type Overlay = { setMap(map: google.maps.Map | null): void };

interface RouteState {
  mode: 'live' | 'summary';
  firstKey: string;
  count: number;
  objs: Overlay[];
  cur: google.maps.Polyline | null;
  curSeg: number | null;
  last: google.maps.LatLng | null;
  /** Summary mode: signature of what was drawn, to skip identical rebuilds. */
  sig?: string;
}

const ll = (p: { lat: number; lng: number }) => ({ lat: p.lat, lng: p.lng });
const firstKeyOf = (pts: TrackPoint[]) => (pts.length ? `${pts[0].seq}:${pts[0].t}:${pts[0].lat}:${pts[0].lng}` : '');

function clearOverlays(objs: Overlay[]) {
  for (const o of objs) {
    google.maps.event.clearInstanceListeners(o as object);
    o.setMap(null);
  }
  objs.length = 0;
}

function gapLine(map: google.maps.Map, a: google.maps.LatLngLiteral | google.maps.LatLng, b: google.maps.LatLngLiteral | google.maps.LatLng) {
  return new google.maps.Polyline({
    map,
    path: [a, b],
    clickable: false,
    strokeOpacity: 0,
    zIndex: 1,
    icons: [
      {
        icon: { path: 'M 0,-1 0,1', strokeOpacity: 0.8, strokeColor: GAP_COLOR, strokeWeight: 2, scale: 2 },
        offset: '0',
        repeat: '10px',
      },
    ],
  });
}

function circleIcon(fill: string, scale: number, strokeColor = '#07090d', strokeWeight = 2): google.maps.Symbol {
  return { path: google.maps.SymbolPath.CIRCLE, scale, fillColor: fill, fillOpacity: 1, strokeColor, strokeWeight };
}

function label(text: string, color = '#07090d', fontSize = '11px'): google.maps.MarkerLabel {
  return { text, color, fontSize, fontWeight: '700' };
}

/** Builds InfoWindow content with DOM APIs (text is never parsed as HTML). */
function infoContent(title: string, rows: [string, string][]): HTMLElement {
  const root = document.createElement('div');
  root.style.cssText = 'font:12px/1.45 Inter,system-ui,sans-serif;color:#e2e8f0;min-width:170px;padding:2px 2px 0';
  const h = document.createElement('div');
  h.style.cssText = 'font-weight:700;font-size:13px;color:#fff;margin-bottom:4px';
  h.textContent = title;
  root.appendChild(h);
  for (const [k, v] of rows) {
    const r = document.createElement('div');
    r.style.cssText = 'display:flex;justify-content:space-between;gap:12px';
    const a = document.createElement('span');
    a.style.color = '#94a3b8';
    a.textContent = k;
    const b = document.createElement('span');
    b.style.cssText = 'text-align:right;font-variant-numeric:tabular-nums';
    b.textContent = v;
    r.append(a, b);
    root.appendChild(r);
  }
  return root;
}

function stopInfo(s: Stop, i: number): HTMLElement {
  const rows: [string, string][] = [];
  if (s.label) rows.push(['Location', s.label]);
  rows.push(['Type', s.kind === 'break' ? 'Break' : 'Traffic stop']);
  rows.push(['Arrived', fmtTime(s.arrival)]);
  rows.push(['Departed', s.departure ? fmtTime(s.departure) : 'Ongoing']);
  rows.push(['Duration', fmtDuration(s.duration)]);
  rows.push(['Coords', fmtCoord(s.lat, s.lng)]);
  return infoContent(`Stop #${i + 1}`, rows);
}

export default function GoogleRouteMap({
  points,
  stops = [],
  live = false,
  current = null,
  follow = true,
  colorBySpeed = false,
  showDistanceMarkers = false,
  showEnd = false,
  className,
  onFollowChange,
}: RouteMapProps & { onFollowChange?: (following: boolean) => void }) {
  const hostRef = useRef<HTMLDivElement>(null);
  const [map, setMap] = useState<google.maps.Map | null>(null);
  const infoRef = useRef<google.maps.InfoWindow | null>(null);

  // Latest values for listeners / initial camera without re-running effects.
  const latest = useRef({ points, current, live, stops, onFollowChange });
  latest.current = { points, current, live, stops, onFollowChange };

  const [following, setFollowingState] = useState(follow);
  const setFollowing = (v: boolean) => {
    setFollowingState(v);
    latest.current.onFollowChange?.(v);
  };
  useEffect(() => {
    setFollowingState(follow);
  }, [follow]);

  // ---- Map instance (created once per mount; a fresh child div keeps StrictMode remounts clean).
  useEffect(() => {
    const container = hostRef.current;
    if (!container) return;
    const el = document.createElement('div');
    el.style.cssText = 'position:absolute;inset:0';
    container.appendChild(el);
    const { current: cur, points: pts, live: isLive } = latest.current;
    const start = cur ?? pts[pts.length - 1] ?? null;
    const mapId = getMapId();
    const m = new google.maps.Map(el, {
      center: start ? ll(start) : { lat: 20, lng: 0 },
      zoom: start ? (isLive ? 17 : 14) : 2,
      ...(mapId ? { mapId, colorScheme: 'DARK' } : { styles: DARK_MAP_STYLES }),
      backgroundColor: '#0b0e14',
      disableDefaultUI: true,
      zoomControl: true,
      fullscreenControl: true,
      streetViewControl: false,
      mapTypeControl: false,
      rotateControl: false,
      cameraControl: false,
      clickableIcons: false,
      gestureHandling: isLive ? 'greedy' : 'cooperative',
    });
    const iw = new google.maps.InfoWindow({ maxWidth: 260 });
    infoRef.current = iw;
    setMap(m);
    return () => {
      iw.close();
      google.maps.event.clearInstanceListeners(iw);
      google.maps.event.clearInstanceListeners(m);
      infoRef.current = null;
      el.remove();
      setMap(null);
    };
  }, []);

  useEffect(() => {
    map?.setOptions({ gestureHandling: live ? 'greedy' : 'cooperative' });
  }, [map, live]);

  // Stop following when the user drags the map (live mode).
  useEffect(() => {
    if (!map || !live) return;
    const l = map.addListener('dragstart', () => {
      setFollowingState(false);
      latest.current.onFollowChange?.(false);
    });
    return () => l.remove();
  }, [map, live]);

  // ---- Route polylines.
  const routeRef = useRef<RouteState | null>(null);
  useEffect(() => {
    if (!map) return;
    return () => {
      if (routeRef.current) clearOverlays(routeRef.current.objs);
      routeRef.current = null;
    };
  }, [map]);

  useEffect(() => {
    if (!map) return;
    const firstKey = firstKeyOf(points);
    let st = routeRef.current;

    if (live) {
      // Incremental: extend the current polyline's MVCArray path as points arrive.
      if (!st || st.mode !== 'live' || points.length < st.count || st.firstKey !== firstKey) {
        if (st) clearOverlays(st.objs);
        st = routeRef.current = { mode: 'live', firstKey, count: 0, objs: [], cur: null, curSeg: null, last: null };
      }
      for (let i = st.count; i < points.length; i++) {
        const p = points[i];
        const pos = new google.maps.LatLng(p.lat, p.lng);
        if (!st.cur || st.curSeg !== p.seg) {
          if (st.last) st.objs.push(gapLine(map, st.last, pos));
          st.cur = new google.maps.Polyline({
            map,
            path: [pos],
            clickable: false,
            strokeColor: ROUTE_COLOR,
            strokeOpacity: 1,
            strokeWeight: 5,
            zIndex: 2,
          });
          st.objs.push(st.cur);
          st.curSeg = p.seg;
        } else {
          st.cur.getPath().push(pos);
        }
        st.last = pos;
      }
      st.count = points.length;
      return;
    }

    // Summary: rebuild (skipped when the same route is passed again with a new array identity).
    const lastP = points[points.length - 1];
    const sig = `${firstKey}|${points.length}|${lastP ? `${lastP.lat},${lastP.lng},${lastP.seg}` : ''}|${colorBySpeed}`;
    if (st && st.mode === 'summary' && st.sig === sig) return;
    if (st) clearOverlays(st.objs);
    st = routeRef.current = { mode: 'summary', firstKey, count: points.length, objs: [], cur: null, curSeg: null, last: null, sig };
    const segs = drawableSegments(points, 5000, 4);
    segs.forEach((seg, si) => {
      if (si > 0) {
        const prev = segs[si - 1];
        st!.objs.push(gapLine(map, ll(prev[prev.length - 1]), ll(seg[0])));
      }
      if (seg.length < 2) return;
      if (colorBySpeed) {
        for (const run of colorRuns(seg)) {
          st!.objs.push(
            new google.maps.Polyline({
              map,
              path: run.pts.map(ll),
              clickable: false,
              strokeColor: run.color,
              strokeOpacity: 1,
              strokeWeight: 5,
              zIndex: 2,
            }),
          );
        }
      } else {
        st!.objs.push(
          new google.maps.Polyline({
            map,
            path: seg.map(ll),
            clickable: false,
            strokeColor: ROUTE_COLOR,
            strokeOpacity: 1,
            strokeWeight: 4,
            zIndex: 2,
          }),
        );
      }
    });
  }, [map, points, live, colorBySpeed]);

  // ---- Start marker.
  const first = points[0];
  useEffect(() => {
    if (!map || !first) return;
    const pos = ll(first);
    const mk = new google.maps.Marker({
      map,
      position: pos,
      zIndex: 50,
      title: 'Start',
      icon: circleIcon(START_COLOR, live ? 7 : 11),
      label: live ? undefined : label('S'),
      clickable: !live,
    });
    const t = first.t;
    const l = mk.addListener('click', () => {
      const iw = infoRef.current;
      if (!iw) return;
      iw.setContent(infoContent('Start', [['Time', fmtDateTime(t)], ['Coords', fmtCoord(pos.lat, pos.lng)]]));
      iw.open({ map, anchor: mk });
    });
    return () => {
      l.remove();
      mk.setMap(null);
    };
  }, [map, first?.lat, first?.lng, first?.t, live]);

  // ---- End marker.
  const last = points.length > 1 ? points[points.length - 1] : undefined;
  const drawEnd = showEnd && !live && !!last;
  useEffect(() => {
    if (!map || !drawEnd || !last) return;
    const pos = ll(last);
    const mk = new google.maps.Marker({
      map,
      position: pos,
      zIndex: 51,
      title: 'Finish',
      icon: circleIcon(END_COLOR, 11),
      label: label('E', '#ffffff'),
    });
    const t = last.t;
    const l = mk.addListener('click', () => {
      const iw = infoRef.current;
      if (!iw) return;
      iw.setContent(infoContent('Finish', [['Time', fmtDateTime(t)], ['Coords', fmtCoord(pos.lat, pos.lng)]]));
      iw.open({ map, anchor: mk });
    });
    return () => {
      l.remove();
      mk.setMap(null);
    };
  }, [map, drawEnd, last?.lat, last?.lng, last?.t]);

  // ---- Stop markers (rebuilt only when stop identity changes, not on duration ticks).
  const stopSig = useMemo(
    () => stops.map((s) => `${s.lat},${s.lng},${s.kind},${s.arrival},${s.label ?? ''}`).join('|'),
    [stops],
  );
  useEffect(() => {
    if (!map) return;
    const list = latest.current.stops;
    const objs: google.maps.Marker[] = [];
    list.forEach((s, i) => {
      const mk = new google.maps.Marker({
        map,
        position: ll(s),
        zIndex: 40 + i,
        title: `Stop #${i + 1}`,
        icon: circleIcon(STOP_COLORS[s.kind], 10),
        label: label(String(i + 1), '#07090d', '10px'),
      });
      mk.addListener('click', () => {
        const iw = infoRef.current;
        const cur = latest.current.stops[i] ?? s;
        if (!iw) return;
        iw.setContent(stopInfo(cur, i));
        iw.open({ map, anchor: mk });
      });
      objs.push(mk);
    });
    return () => clearOverlays(objs);
  }, [map, stopSig]);

  // ---- Distance markers (summary only).
  useEffect(() => {
    if (!map || !showDistanceMarkers || live || points.length < 2) return;
    const objs: google.maps.Marker[] = distanceMarkers(points).map(
      (m) =>
        new google.maps.Marker({
          map,
          position: ll(m),
          zIndex: 10,
          clickable: false,
          title: `${m.km} km`,
          icon: circleIcon('#151a24', 8, 'rgba(255,255,255,0.45)', 1),
          label: label(String(m.km), '#e2e8f0', m.km >= 100 ? '7px' : '8px'),
        }),
    );
    return () => clearOverlays(objs);
  }, [map, showDistanceMarkers, live, points]);

  // ---- Fit bounds (summary). Only re-fits when the route actually changes, so a parent
  // re-render with new array identities doesn't undo the user's zoom/pan.
  const fitSigRef = useRef('');
  useEffect(() => {
    fitSigRef.current = '';
  }, [map]);
  useEffect(() => {
    if (!map || live) return;
    const all: { lat: number; lng: number }[] = [...points, ...stops];
    if (!all.length) return;
    const lastP = points[points.length - 1];
    const sig = `${firstKeyOf(points)}|${points.length}|${lastP ? `${lastP.lat},${lastP.lng}` : ''}|${stops.length}`;
    if (sig === fitSigRef.current) return;
    fitSigRef.current = sig;
    let minLat = Infinity, maxLat = -Infinity, minLng = Infinity, maxLng = -Infinity;
    for (const p of all) {
      if (p.lat < minLat) minLat = p.lat;
      if (p.lat > maxLat) maxLat = p.lat;
      if (p.lng < minLng) minLng = p.lng;
      if (p.lng > maxLng) maxLng = p.lng;
    }
    if (maxLat - minLat < 0.0005 && maxLng - minLng < 0.0005) {
      map.setCenter({ lat: (minLat + maxLat) / 2, lng: (minLng + maxLng) / 2 });
      map.setZoom(17);
      return;
    }
    map.fitBounds({ north: maxLat, south: minLat, east: maxLng, west: minLng }, 40);
  }, [map, live, points, stops]);

  // ---- Current position (live).
  const curRef = useRef<{ dot: google.maps.Marker; arrow: google.maps.Marker; circle: google.maps.Circle } | null>(null);
  useEffect(() => {
    if (!map || !live) return;
    const dot = new google.maps.Marker({
      clickable: false,
      zIndex: 1000,
      icon: circleIcon(CURRENT_COLOR, 7, '#ffffff', 2.5),
    });
    const arrow = new google.maps.Marker({ clickable: false, zIndex: 999 });
    const circle = new google.maps.Circle({
      clickable: false,
      fillColor: CURRENT_COLOR,
      fillOpacity: 0.14,
      strokeColor: CURRENT_COLOR,
      strokeOpacity: 0.4,
      strokeWeight: 1,
      zIndex: 3,
    });
    curRef.current = { dot, arrow, circle };
    return () => {
      dot.setMap(null);
      arrow.setMap(null);
      circle.setMap(null);
      curRef.current = null;
    };
  }, [map, live]);

  const curLat = current?.lat;
  const curLng = current?.lng;
  const curAcc = current?.accuracy;
  const curHeading = current?.heading;
  useEffect(() => {
    const c = curRef.current;
    if (!map || !c) return;
    if (curLat == null || curLng == null) {
      c.dot.setMap(null);
      c.arrow.setMap(null);
      c.circle.setMap(null);
      return;
    }
    const pos = { lat: curLat, lng: curLng };
    c.dot.setPosition(pos);
    if (c.dot.getMap() !== map) c.dot.setMap(map);
    c.circle.setCenter(pos);
    c.circle.setRadius(Math.max(0, curAcc ?? 0));
    if (c.circle.getMap() !== map) c.circle.setMap(map);
    if (curHeading != null && isFinite(curHeading)) {
      c.arrow.setPosition(pos);
      c.arrow.setIcon({
        path: 'M 0,-2.7 L 1,-1.35 L -1,-1.35 Z',
        scale: 7,
        rotation: curHeading,
        fillColor: CURRENT_COLOR,
        fillOpacity: 1,
        strokeColor: '#ffffff',
        strokeWeight: 1.5,
      });
      if (c.arrow.getMap() !== map) c.arrow.setMap(map);
    } else c.arrow.setMap(null);
  }, [map, live, curLat, curLng, curAcc, curHeading]);

  // ---- Follow camera (live).
  const centeredRef = useRef(false);
  useEffect(() => {
    centeredRef.current = false;
  }, [map]);
  useEffect(() => {
    if (!map || !live || !following) return;
    const target = curLat != null && curLng != null ? { lat: curLat, lng: curLng } : null;
    const fallback = latest.current.points[latest.current.points.length - 1];
    const pos = target ?? (fallback ? ll(fallback) : null);
    if (!pos) return;
    if (!centeredRef.current) {
      map.setCenter(pos);
      if ((map.getZoom() ?? 0) < 15) map.setZoom(17);
      centeredRef.current = true;
    } else map.panTo(pos);
  }, [map, live, following, curLat, curLng]);

  const recenter = () => {
    if (map && (map.getZoom() ?? 0) < 14) map.setZoom(16);
    setFollowing(true);
  };

  return (
    <div className={`relative min-h-[12rem] overflow-hidden bg-ink-900 ${className ?? ''}`}>
      <div ref={hostRef} className="absolute inset-0" />
      {live && !following && (current || points.length > 0) && (
        <button
          type="button"
          onClick={recenter}
          className="absolute bottom-6 left-1/2 z-10 inline-flex -translate-x-1/2 items-center gap-1.5 rounded-full bg-ink-950/90 px-4 py-2 text-xs font-semibold text-white shadow-lg ring-1 ring-white/15 backdrop-blur transition hover:bg-ink-800 active:scale-95"
        >
          <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2.2" aria-hidden="true">
            <circle cx="12" cy="12" r="3.5" />
            <path d="M12 2v3M12 19v3M2 12h3M19 12h3" strokeLinecap="round" />
          </svg>
          Re-centre
        </button>
      )}
      {colorBySpeed && !live && points.length > 1 && <SpeedLegend className="left-2 top-2" />}
    </div>
  );
}

/** CONTRACT for the map component (implemented in src/components/map/RouteMap.tsx, default export). */
import type { Stop, TrackPoint } from '../../lib/types';

export interface RouteMapProps {
  points: TrackPoint[];
  stops?: Stop[];
  /** Live mode: follows `current`, draws a single-colour route, shows accuracy circle. */
  live?: boolean;
  current?: { lat: number; lng: number; accuracy: number; heading: number | null } | null;
  /** In live mode, whether the camera follows the user (a re-centre button re-enables it). */
  follow?: boolean;
  /** Summary mode extras. */
  colorBySpeed?: boolean;
  showDistanceMarkers?: boolean;
  /** Draw a "finish" marker at the last point (completed trips). */
  showEnd?: boolean;
  className?: string;
}

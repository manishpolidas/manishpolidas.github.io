/** CONTRACT for the live tracker (implemented in src/state/TrackerContext.tsx, hook `useTracker`). */
import type { EngineSnapshot } from '../lib/engine';
import type { TrackPoint } from '../lib/types';

export type Permission = 'granted' | 'denied' | 'prompt' | 'unavailable';

export interface TrackerApi {
  snapshot: EngineSnapshot; // re-rendered ~1/s and on every fix
  points: TrackPoint[]; // recorded route of the active trip
  tripId: string | null;
  permission: Permission;
  wakeLock: boolean; // screen wake lock held
  currentPlace: string | null; // reverse-geocoded current location (throttled)
  startPlace: string | null;
  simulated: boolean; // developer GPS simulation active
  start(): Promise<void>;
  pause(): void;
  resume(): void;
  /** Ends, saves through the active repo, returns the saved trip id. */
  end(name: string): Promise<string>;
  discard(): Promise<void>;
}

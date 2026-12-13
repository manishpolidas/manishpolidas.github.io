/**
 * CONTRACT for trip storage (implemented in src/lib/repo.ts).
 * Two backends: IndexedDB (signed out / no Supabase configured) and Supabase (signed in).
 */
import type { Stop, TrackPoint, Trip, TripSummary } from './types';

export interface TripRepo {
  readonly kind: 'local' | 'cloud';
  /** All trips (without points/stops), newest first. */
  listTrips(): Promise<TripSummary[]>;
  /** Full trip with points (sorted by seq) and stops (sorted by arrival); null if missing. */
  getTrip(id: string): Promise<Trip | null>;
  /** Called when a trip starts: creates the trip row with status 'recording'. */
  beginTrip(trip: TripSummary): Promise<void>;
  /** Idempotent append (upsert on trip_id+seq) during recording. */
  appendPoints(tripId: string, points: TrackPoint[]): Promise<void>;
  /** Final save: summary fields + full stop list (replaces stops). Sets status 'completed'. */
  completeTrip(trip: TripSummary, stops: Stop[]): Promise<void>;
  updateTrip(id: string, patch: { name?: string; notes?: string }): Promise<void>;
  deleteTrip(id: string): Promise<void>;
}

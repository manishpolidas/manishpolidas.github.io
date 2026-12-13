/** A raw fix as delivered by a location source (browser, native, simulator). */
export interface RawFix {
  lat: number;
  lng: number;
  /** Horizontal accuracy radius in metres (68% confidence). */
  accuracy: number;
  /** Ground speed in m/s as reported by the GPS chip, or null when not provided. */
  speed: number | null;
  heading: number | null;
  altitude: number | null;
  /** Epoch milliseconds. */
  timestamp: number;
}

/** A point kept in the recorded route. */
export interface TrackPoint {
  /** Monotonic sequence number within the trip (used for idempotent uploads). */
  seq: number;
  lat: number;
  lng: number;
  /** Speed in m/s used by the tracker (GPS-reported or derived); null if unknown. */
  speed: number | null;
  accuracy: number;
  t: number;
  /**
   * Route segment. A new segment starts after a pause or after GPS signal loss so the
   * map can draw the gap honestly instead of pretending we know the road taken.
   */
  seg: number;
}

export type StopKind = 'short' | 'break';

export interface Stop {
  lat: number;
  lng: number;
  arrival: number;
  departure: number | null;
  /** Milliseconds. For an ongoing stop this is the duration so far. */
  duration: number;
  kind: StopKind;
  label?: string | null;
}

export type GpsStatus = 'off' | 'acquiring' | 'good' | 'fair' | 'poor' | 'lost' | 'denied' | 'unavailable';
export type MotionState = 'moving' | 'stopped' | 'unknown';
export type TripPhase = 'idle' | 'recording' | 'paused' | 'ended';

export interface TrackerSettings {
  /** Fixes with accuracy worse than this (metres) are ignored for distance/route. */
  maxAccuracy: number;
  /** Speed (km/h) above which the vehicle is considered moving. */
  movingSpeedKmh: number;
  /** Speed (km/h) below which the vehicle is considered stationary. */
  stoppedSpeedKmh: number;
  /** Stationary for at least this long (seconds) = a recorded stop. */
  stopMinSeconds: number;
  /** Stops at least this long (seconds) are breaks; shorter ones are traffic stops. */
  breakMinSeconds: number;
  /** Implied speeds above this (km/h) are treated as GPS jumps. */
  maxPlausibleKmh: number;
  /** No fix for this long (seconds) = signal lost. */
  signalLostSeconds: number;
}

export const DEFAULT_SETTINGS: TrackerSettings = {
  maxAccuracy: 35,
  movingSpeedKmh: 5,
  stoppedSpeedKmh: 2.5,
  stopMinSeconds: 30,
  breakMinSeconds: 300,
  maxPlausibleKmh: 250,
  signalLostSeconds: 12,
};

export interface TripStats {
  distance: number; // metres
  movingTime: number; // ms
  stoppedTime: number; // ms
  pausedTime: number; // ms
  duration: number; // ms, active (excludes pauses)
  maxSpeed: number; // m/s
  avgSpeed: number; // m/s overall (distance / active duration)
  movingAvgSpeed: number; // m/s (distance / moving time)
}

/** A complete trip as stored. */
export interface Trip {
  id: string;
  name: string;
  notes: string;
  status: 'recording' | 'completed';
  startTime: number;
  endTime: number | null;
  startLocation: string | null;
  endLocation: string | null;
  startLat: number | null;
  startLng: number | null;
  endLat: number | null;
  endLng: number | null;
  stats: TripStats;
  stopCount: number;
  points?: TrackPoint[];
  stops?: Stop[];
  createdAt: number;
  /** Where it is stored. */
  source?: 'local' | 'cloud';
}

export type TripSummary = Omit<Trip, 'points' | 'stops'>;

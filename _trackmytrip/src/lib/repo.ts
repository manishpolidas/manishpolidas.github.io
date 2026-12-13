/** Trip storage backends: on-device (IndexedDB) and cloud (Supabase). See repo.types.ts. */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { TripRepo } from './repo.types';
import type { Stop, TrackPoint, Trip, TripSummary } from './types';
import {
  deleteTripData,
  getTripSummary,
  listTripSummaries,
  loadPoints,
  loadStops,
  putTripSummary,
  replaceStops,
  savePoints,
} from './localdb';

// ======================================================================= local

export class LocalRepo implements TripRepo {
  readonly kind = 'local' as const;

  async listTrips(): Promise<TripSummary[]> {
    const all = await listTripSummaries();
    return all.map((t) => ({ ...t, source: 'local' as const }));
  }

  async getTrip(id: string): Promise<Trip | null> {
    const t = await getTripSummary(id);
    if (!t) return null;
    const [points, stops] = await Promise.all([loadPoints(id), loadStops(id)]);
    return { ...t, points, stops, source: 'local' };
  }

  async beginTrip(trip: TripSummary): Promise<void> {
    await putTripSummary(cleanSummary({ ...trip, status: 'recording' }));
  }

  async appendPoints(tripId: string, points: TrackPoint[]): Promise<void> {
    await savePoints(tripId, points);
  }

  async completeTrip(trip: TripSummary, stops: Stop[]): Promise<void> {
    await putTripSummary(cleanSummary({ ...trip, status: 'completed', stopCount: trip.stopCount ?? stops.length }));
    await replaceStops(trip.id, stops);
  }

  async updateTrip(id: string, patch: { name?: string; notes?: string }): Promise<void> {
    const t = await getTripSummary(id);
    if (!t) throw new Error('Trip not found on this device.');
    await putTripSummary({
      ...t,
      ...(patch.name !== undefined ? { name: patch.name } : {}),
      ...(patch.notes !== undefined ? { notes: patch.notes } : {}),
    });
  }

  async deleteTrip(id: string): Promise<void> {
    await deleteTripData(id);
  }
}

/** Removes points/stops/source if a full Trip was passed where a summary is expected. */
function cleanSummary(t: TripSummary & { points?: unknown; stops?: unknown }): TripSummary {
  const { points: _p, stops: _s, source: _src, ...rest } = t;
  void _p;
  void _s;
  void _src;
  return rest;
}

// ======================================================================= cloud

const PAGE = 1000; // PostgREST default max rows
const CHUNK = 500;

const TRIP_COLS =
  'id,trip_name,notes,status,start_location,end_location,start_lat,start_lng,end_lat,end_lng,' +
  'start_time,end_time,total_distance,average_speed,moving_average_speed,maximum_speed,' +
  'moving_time,stopped_time,paused_time,total_duration,stop_count,created_at';

/* eslint-disable @typescript-eslint/no-explicit-any */
type Row = Record<string, any>;

const iso = (ms: number | null | undefined) => (ms == null ? null : new Date(ms).toISOString());
const ms = (s: string | null | undefined) => (s == null ? null : Date.parse(s));
const num = (v: unknown, d = 0) => (v == null || v === '' ? d : Number(v));
const numOrNull = (v: unknown) => (v == null ? null : Number(v));

function tripToRow(t: TripSummary): Row {
  return {
    id: t.id,
    trip_name: t.name ?? '',
    notes: t.notes ?? '',
    status: t.status,
    start_location: t.startLocation,
    end_location: t.endLocation,
    start_lat: t.startLat,
    start_lng: t.startLng,
    end_lat: t.endLat,
    end_lng: t.endLng,
    start_time: iso(t.startTime),
    end_time: iso(t.endTime),
    total_distance: t.stats.distance,
    average_speed: t.stats.avgSpeed,
    moving_average_speed: t.stats.movingAvgSpeed,
    maximum_speed: t.stats.maxSpeed,
    moving_time: Math.round(t.stats.movingTime),
    stopped_time: Math.round(t.stats.stoppedTime),
    paused_time: Math.round(t.stats.pausedTime),
    total_duration: Math.round(t.stats.duration),
    stop_count: t.stopCount ?? 0,
    created_at: iso(t.createdAt ?? Date.now()),
  };
}

function rowToTrip(r: Row): TripSummary {
  return {
    id: r.id,
    name: r.trip_name ?? '',
    notes: r.notes ?? '',
    status: r.status === 'recording' ? 'recording' : 'completed',
    startTime: ms(r.start_time) ?? 0,
    endTime: ms(r.end_time),
    startLocation: r.start_location ?? null,
    endLocation: r.end_location ?? null,
    startLat: numOrNull(r.start_lat),
    startLng: numOrNull(r.start_lng),
    endLat: numOrNull(r.end_lat),
    endLng: numOrNull(r.end_lng),
    stats: {
      distance: num(r.total_distance),
      avgSpeed: num(r.average_speed),
      movingAvgSpeed: num(r.moving_average_speed),
      maxSpeed: num(r.maximum_speed),
      movingTime: num(r.moving_time),
      stoppedTime: num(r.stopped_time),
      pausedTime: num(r.paused_time),
      duration: num(r.total_duration),
    },
    stopCount: num(r.stop_count),
    createdAt: ms(r.created_at) ?? Date.now(),
    source: 'cloud',
  };
}

function pointToRow(tripId: string, p: TrackPoint): Row {
  return {
    trip_id: tripId,
    seq: p.seq,
    seg: p.seg ?? 0,
    latitude: p.lat,
    longitude: p.lng,
    speed: p.speed,
    accuracy: p.accuracy,
    timestamp: iso(p.t),
  };
}

function rowToPoint(r: Row): TrackPoint {
  return {
    seq: Number(r.seq),
    seg: num(r.seg),
    lat: Number(r.latitude),
    lng: Number(r.longitude),
    speed: numOrNull(r.speed),
    accuracy: num(r.accuracy),
    t: ms(r.timestamp) ?? 0,
  };
}

function stopToRow(tripId: string, s: Stop): Row {
  return {
    trip_id: tripId,
    latitude: s.lat,
    longitude: s.lng,
    arrival_time: iso(s.arrival),
    departure_time: iso(s.departure),
    duration: Math.round(s.duration),
    kind: s.kind,
    label: s.label ?? null,
  };
}

function rowToStop(r: Row): Stop {
  return {
    lat: Number(r.latitude),
    lng: Number(r.longitude),
    arrival: ms(r.arrival_time) ?? 0,
    departure: ms(r.departure_time),
    duration: num(r.duration),
    kind: r.kind === 'break' ? 'break' : 'short',
    label: r.label ?? null,
  };
}

/** Turns a PostgREST / network error into an Error with a readable message. */
function fail(action: string, error: { message?: string; details?: string | null; hint?: string | null; code?: string } | null): never {
  const msg = error?.message || 'Unknown error';
  let friendly = msg;
  if (/Failed to fetch|NetworkError|Load failed/i.test(msg)) friendly = 'No connection to the server. Check your internet connection.';
  else if (error?.code === '42501' || /row-level security/i.test(msg)) friendly = 'Permission denied. Please sign in again.';
  else if (error?.code === 'PGRST301' || /JWT/i.test(msg)) friendly = 'Your session has expired. Please sign in again.';
  else if (error?.code === '42P01' || /relation .* does not exist|Could not find the table/i.test(msg))
    friendly = 'The database tables are missing. Run supabase/schema.sql in your Supabase project.';
  const e = new Error(`Could not ${action}: ${friendly}`);
  (e as Error & { cause?: unknown }).cause = error;
  throw e;
}

export class CloudRepo implements TripRepo {
  readonly kind = 'cloud' as const;
  constructor(private readonly sb: SupabaseClient) {}

  async listTrips(): Promise<TripSummary[]> {
    const out: TripSummary[] = [];
    for (let from = 0; ; from += PAGE) {
      const { data, error } = await this.sb
        .from('trips')
        .select(TRIP_COLS)
        .order('start_time', { ascending: false })
        .order('id', { ascending: true })
        .range(from, from + PAGE - 1);
      if (error) fail('load your trips', error);
      const rows = (data ?? []) as Row[];
      out.push(...rows.map(rowToTrip));
      if (rows.length < PAGE) break;
    }
    return out;
  }

  async getTrip(id: string): Promise<Trip | null> {
    const { data, error } = await this.sb.from('trips').select(TRIP_COLS).eq('id', id).maybeSingle();
    if (error) fail('load the trip', error);
    if (!data) return null;
    const summary = rowToTrip(data as Row);

    const points: TrackPoint[] = [];
    for (let from = 0; ; from += PAGE) {
      const { data: rows, error: e } = await this.sb
        .from('gps_points')
        .select('seq,seg,latitude,longitude,speed,accuracy,timestamp')
        .eq('trip_id', id)
        .order('seq', { ascending: true })
        .range(from, from + PAGE - 1);
      if (e) fail('load the route', e);
      const list = (rows ?? []) as Row[];
      points.push(...list.map(rowToPoint));
      if (list.length < PAGE) break;
    }

    const { data: stopRows, error: se } = await this.sb
      .from('stops')
      .select('latitude,longitude,arrival_time,departure_time,duration,kind,label')
      .eq('trip_id', id)
      .order('arrival_time', { ascending: true });
    if (se) fail('load the stops', se);

    return { ...summary, points, stops: ((stopRows ?? []) as Row[]).map(rowToStop), source: 'cloud' };
  }

  async beginTrip(trip: TripSummary): Promise<void> {
    const { error } = await this.sb
      .from('trips')
      .upsert(tripToRow({ ...trip, status: 'recording' }), { onConflict: 'id' });
    if (error) fail('create the trip', error);
  }

  async appendPoints(tripId: string, points: TrackPoint[]): Promise<void> {
    for (let i = 0; i < points.length; i += CHUNK) {
      const rows = points.slice(i, i + CHUNK).map((p) => pointToRow(tripId, p));
      const { error } = await this.sb
        .from('gps_points')
        .upsert(rows, { onConflict: 'trip_id,seq', ignoreDuplicates: true });
      if (error) fail('upload route points', error);
    }
  }

  async completeTrip(trip: TripSummary, stops: Stop[]): Promise<void> {
    // Upsert (not update) so a trip whose beginTrip never reached the server is still saved.
    const { error } = await this.sb
      .from('trips')
      .upsert(tripToRow({ ...trip, status: 'completed' }), { onConflict: 'id' });
    if (error) fail('save the trip', error);

    const { error: de } = await this.sb.from('stops').delete().eq('trip_id', trip.id);
    if (de) fail('save the stops', de);
    for (let i = 0; i < stops.length; i += CHUNK) {
      const rows = stops.slice(i, i + CHUNK).map((s) => stopToRow(trip.id, s));
      const { error: ie } = await this.sb.from('stops').insert(rows);
      if (ie) fail('save the stops', ie);
    }
  }

  async updateTrip(id: string, patch: { name?: string; notes?: string }): Promise<void> {
    const row: Row = {};
    if (patch.name !== undefined) row.trip_name = patch.name;
    if (patch.notes !== undefined) row.notes = patch.notes;
    if (!Object.keys(row).length) return;
    const { error } = await this.sb.from('trips').update(row).eq('id', id);
    if (error) fail('update the trip', error);
  }

  async deleteTrip(id: string): Promise<void> {
    // gps_points and stops are removed by ON DELETE CASCADE.
    const { error } = await this.sb.from('trips').delete().eq('id', id);
    if (error) fail('delete the trip', error);
  }
}

// ======================================================================= import

/**
 * Copies completed trips that exist in `local` but not in `cloud`. Idempotent (point upserts,
 * trip upserts) so it can be retried after a failure. Local copies are kept.
 * Returns the number of trips uploaded.
 */
export async function importLocalTripsToCloud(local: TripRepo, cloud: TripRepo): Promise<number> {
  const [localTrips, cloudTrips] = await Promise.all([local.listTrips(), cloud.listTrips()]);
  const inCloud = new Set(cloudTrips.map((t) => t.id));
  let count = 0;
  for (const s of localTrips) {
    if (s.status !== 'completed' || inCloud.has(s.id)) continue;
    const full = await local.getTrip(s.id);
    if (!full) continue;
    const { points = [], stops = [], ...summary } = full;
    const clean = cleanSummary(summary);
    await cloud.beginTrip(clean);
    await cloud.appendPoints(s.id, points);
    await cloud.completeTrip(clean, stops);
    count++;
  }
  return count;
}

/** Local completed trips that are not yet in the cloud (for the Settings "upload" prompt). */
export async function localTripsNotInCloud(local: TripRepo, cloud: TripRepo): Promise<TripSummary[]> {
  const [localTrips, cloudTrips] = await Promise.all([local.listTrips(), cloud.listTrips()]);
  const inCloud = new Set(cloudTrips.map((t) => t.id));
  return localTrips.filter((t) => t.status === 'completed' && !inCloud.has(t.id));
}

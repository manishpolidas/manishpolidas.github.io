/**
 * On-device storage (IndexedDB via `idb`).
 *
 * Stores:
 *  - trips   key: id               value: TripSummary
 *  - points  key: [tripId, seq]    value: PointRow (index 'byTrip' on tripId)
 *  - stops   key: [tripId, idx]    value: StopRow  (index 'byTrip' on tripId)
 *  - active  key: 'current'        value: arbitrary JSON crash-recovery state
 *  - outbox  key: [tripId, seq]    value: PointRow (points not yet uploaded to the cloud;
 *                                   index 'byTrip' on tripId)
 */
import { openDB, type DBSchema, type IDBPDatabase } from 'idb';
import type { Stop, TrackPoint, TripSummary } from './types';

export type PointRow = TrackPoint & { tripId: string };
export type StopRow = Stop & { tripId: string; idx: number };

interface TmtDB extends DBSchema {
  trips: { key: string; value: TripSummary };
  points: { key: [string, number]; value: PointRow; indexes: { byTrip: string } };
  stops: { key: [string, number]; value: StopRow; indexes: { byTrip: string } };
  active: { key: string; value: unknown };
  outbox: { key: [string, number]; value: PointRow; indexes: { byTrip: string } };
}

let dbp: Promise<IDBPDatabase<TmtDB>> | null = null;

export function getDb(): Promise<IDBPDatabase<TmtDB>> {
  if (!dbp) {
    dbp = openDB<TmtDB>('trackmytrip', 1, {
      upgrade(db) {
        if (!db.objectStoreNames.contains('trips')) db.createObjectStore('trips', { keyPath: 'id' });
        if (!db.objectStoreNames.contains('points')) {
          const s = db.createObjectStore('points', { keyPath: ['tripId', 'seq'] });
          s.createIndex('byTrip', 'tripId');
        }
        if (!db.objectStoreNames.contains('stops')) {
          const s = db.createObjectStore('stops', { keyPath: ['tripId', 'idx'] });
          s.createIndex('byTrip', 'tripId');
        }
        if (!db.objectStoreNames.contains('active')) db.createObjectStore('active');
        if (!db.objectStoreNames.contains('outbox')) {
          const s = db.createObjectStore('outbox', { keyPath: ['tripId', 'seq'] });
          s.createIndex('byTrip', 'tripId');
        }
      },
      blocking() {
        // Another tab wants a newer version: let it.
        dbp?.then((d) => d.close());
        dbp = null;
      },
    }).catch((e) => {
      dbp = null;
      throw new Error(`Could not open on-device storage: ${e instanceof Error ? e.message : String(e)}`);
    });
  }
  return dbp;
}

/** Key range covering every [tripId, n] key of one trip. */
function tripRange(tripId: string) {
  return IDBKeyRange.bound([tripId, -Infinity], [tripId, Infinity]);
}

function stripPoint(r: PointRow): TrackPoint {
  return { seq: r.seq, lat: r.lat, lng: r.lng, speed: r.speed, accuracy: r.accuracy, t: r.t, seg: r.seg };
}

function stripStop(r: StopRow): Stop {
  return {
    lat: r.lat,
    lng: r.lng,
    arrival: r.arrival,
    departure: r.departure,
    duration: r.duration,
    kind: r.kind,
    label: r.label ?? null,
  };
}

// ---------------------------------------------------------------- crash recovery

export async function saveActive<T = unknown>(obj: T): Promise<void> {
  const db = await getDb();
  await db.put('active', obj, 'current');
}

export async function loadActive<T = any>(): Promise<T | null> {
  const db = await getDb();
  const v = await db.get('active', 'current');
  return (v ?? null) as T | null;
}

export async function clearActive(): Promise<void> {
  const db = await getDb();
  await db.delete('active', 'current');
}

// ---------------------------------------------------------------- outbox (cloud upload queue)

export async function outboxAdd(tripId: string, points: TrackPoint[]): Promise<void> {
  if (!points.length) return;
  const db = await getDb();
  const tx = db.transaction('outbox', 'readwrite');
  for (const p of points) tx.store.put({ ...stripPoint(p as PointRow), tripId });
  await tx.done;
}

/** Oldest `limit` queued points of a trip, ordered by seq. */
export async function outboxTake(tripId: string, limit = 500): Promise<TrackPoint[]> {
  const db = await getDb();
  const rows = await db.getAll('outbox', tripRange(tripId), limit);
  return rows.map(stripPoint);
}

export async function outboxRemove(tripId: string, seqs: number[]): Promise<void> {
  if (!seqs.length) return;
  const db = await getDb();
  const tx = db.transaction('outbox', 'readwrite');
  for (const s of seqs) tx.store.delete([tripId, s]);
  await tx.done;
}

/** Distinct trip ids that still have queued points. */
export async function outboxTrips(): Promise<string[]> {
  const db = await getDb();
  const ids: string[] = [];
  let cur = await db.transaction('outbox').store.index('byTrip').openKeyCursor(null, 'nextunique');
  while (cur) {
    ids.push(cur.key);
    cur = await cur.continue();
  }
  return ids;
}

/** Drops all queued points of a trip (e.g. trip discarded). */
export async function outboxClear(tripId: string): Promise<void> {
  const db = await getDb();
  await db.delete('outbox', tripRange(tripId));
}

// ---------------------------------------------------------------- trips / points / stops

export async function loadPoints(tripId: string): Promise<TrackPoint[]> {
  const db = await getDb();
  const rows = await db.getAll('points', tripRange(tripId));
  return rows.map(stripPoint); // key order = seq order
}

export async function savePoints(tripId: string, points: TrackPoint[]): Promise<void> {
  if (!points.length) return;
  const db = await getDb();
  const tx = db.transaction('points', 'readwrite');
  for (const p of points) tx.store.put({ ...stripPoint(p as PointRow), tripId });
  await tx.done;
}

export async function loadStops(tripId: string): Promise<Stop[]> {
  const db = await getDb();
  const rows = await db.getAll('stops', tripRange(tripId));
  return rows.map(stripStop).sort((a, b) => a.arrival - b.arrival);
}

export async function replaceStops(tripId: string, stops: Stop[]): Promise<void> {
  const db = await getDb();
  const tx = db.transaction('stops', 'readwrite');
  await tx.store.delete(tripRange(tripId));
  stops.forEach((s, idx) => tx.store.put({ ...stripStop(s as StopRow), tripId, idx }));
  await tx.done;
}

export async function getTripSummary(id: string): Promise<TripSummary | null> {
  const db = await getDb();
  return (await db.get('trips', id)) ?? null;
}

export async function putTripSummary(t: TripSummary): Promise<void> {
  const db = await getDb();
  await db.put('trips', t);
}

export async function listTripSummaries(): Promise<TripSummary[]> {
  const db = await getDb();
  const all = await db.getAll('trips');
  return all.sort((a, b) => b.startTime - a.startTime);
}

/** Deletes a trip with its points, stops and queued uploads. */
export async function deleteTripData(id: string): Promise<void> {
  const db = await getDb();
  const tx = db.transaction(['trips', 'points', 'stops', 'outbox'], 'readwrite');
  const r = tripRange(id);
  await Promise.all([
    tx.objectStore('trips').delete(id),
    tx.objectStore('points').delete(r),
    tx.objectStore('stops').delete(r),
    tx.objectStore('outbox').delete(r),
    tx.done,
  ]);
}

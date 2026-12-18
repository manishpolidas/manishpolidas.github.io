// Hosted (the Worker), an arrival heard down final that falls silent low on the approach, as receivers lose them at
// RGIA about 12 km out, is flown in by plan: it lands on the runway it was lined up with, rolls out, taxis to a stand
// and is left standing there; heard again on the way, what the page has drawn of it is never changed.
// Run with `npm test`.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { World, STAND_RULES } from '../src/world.mjs'
import { at as on } from '../public/shared/line.js'
import { ELEV_M, FT } from '../public/shared/geo.js'

const airport = JSON.parse(readFileSync(new URL('../tools/fixtures/airport.json', import.meta.url), 'utf8'))
const runway = airport.runways.find((r) => r.ends.some((e) => e.id === '09R'))
const end = runway.ends.find((e) => e.id === '09R')
const D = Math.PI / 180
const dir = [Math.sin(end.hdg * D), Math.cos(end.hdg * D)]
const T0 = Date.UTC(2026, 11, 17, 6, 0, 0)
/** m/s down the approach, and the slope it comes down (3°). */
const V = 75
const SLOPE = Math.tan(3 * D)

/** A report `out` metres before 09R's threshold along its centreline, at `t`, on a 3° slope. */
const onFinal = (t, out) => ({
	hex: '800c4b', callsign: 'IGO6528', reg: 'VTIXK', type: 'A20N', cat: 'A3', src: 'test', t,
	x: end.pos[0] - dir[0] * out, y: end.pos[1] - dir[1] * out, altFt: (ELEV_M + out * SLOPE) / FT, ground: false,
	gs: V, trk: end.hdg, vs: -V * SLOPE,
})
/** How far `p` is off the runway's centreline, in m, and whether it is between its ends. */
const onRunway = (p) => {
	const a = runway.ends[0].pos
	const b = runway.ends[1].pos
	const L = Math.hypot(b[0] - a[0], b[1] - a[1])
	const u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
	const along = (p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1]
	const across = Math.abs((p[0] - a[0]) * u[1] - (p[1] - a[1]) * u[0])
	return across < 40 && along > -50 && along < L + 50
}

function fly({ again } = {}) {
	const world = Object.assign(new World(structuredClone(airport), {}, STAND_RULES), { hosted: true, lateMs: 45_000 })
	let now = T0
	// Heard every 30 s (adsb.lol's pace on the Worker) from 22 km out to 12 km out, then not at all.
	let out = 22_000
	let slowest = 0
	while (out >= 12_000) {
		const t0 = performance.now()
		world.ingest([onFinal(now, out)], now)
		slowest = Math.max(slowest, performance.now() - t0)
		now += 30_000
		out -= V * 30
	}
	const lastHeard = now - 30_000
	const drawn = { path: undefined, until: 0 }
	let landed
	let stood
	let parkedAt
	const end_ = T0 + 20 * 60_000
	for (; now < end_; now += 5000) {
		// Heard once more, on final 5 km out, when the plan would have it about there: it carries on from what is drawn.
		if (again && now - lastHeard >= 90_000 && !again.done) {
			again.done = true
			world.ingest([onFinal(now, 5000)], now)
		} else world.ingest([], now)
		const snap = world.snapshot(now)
		const ac = snap.aircraft.find((a) => a.id === 'VTIXK')
		const shown = (now - world.delayMs - world.lateMs) / 1000
		if (ac) {
			// What has been drawn is never changed.
			if (drawn.path)
				for (let t = Math.max(drawn.from, ac.path[0][0]); t <= drawn.until; t += 0.5) {
					const a = on(drawn.path, t, 1).p
					const b = on(ac.path, t, 1).p
					assert.ok(Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) < 0.2, `drawn at +${(t - T0 / 1000).toFixed(0)} s changed by +${((now - T0) / 1000).toFixed(0)} s`)
				}
			Object.assign(drawn, { path: ac.path, from: drawn.from ?? ac.path[0][0], until: shown })
			const q = on(ac.path, shown, 1)
			const phase = ac.phases.filter((ph) => ph[0] <= shown).at(-1)?.[1]
			if (!landed && q.p[2] < 0.5 && (phase === 'landing' || phase === 'taxi-in')) landed = { p: q.p, phase, t: shown }
			if (phase === 'parked') stood ??= shown
		}
		if (!parkedAt && snap.parked?.some((pk) => pk.reg === 'VTIXK')) parkedAt = now
	}
	return { world, landed, stood, parkedAt, slowest }
}

// Quiet from 12 km out: it lands on 09R, comes to a stand, and is kept there (the model parks it).
{
	const { landed, stood, parkedAt, slowest } = fly()
	assert.ok(landed, 'it touches down')
	assert.ok(onRunway(landed.p), `it touches down on the runway it was lined up with, not at ${landed.p.map((v) => v.toFixed(0))}`)
	assert.ok(stood || parkedAt, 'it comes to rest on a stand')
	assert.ok(parkedAt, 'and is kept parked there once its line has run out')
	console.log(`hosted final: landed on 09R/27L, ${stood ? 'drawn parked' : 'parked'}; slowest ingest ${slowest.toFixed(0)} ms`)
}

// Heard once more 5 km out while flown by plan: the drawn part stands, and it still lands and parks.
{
	const { landed, parkedAt } = fly({ again: {} })
	assert.ok(landed && onRunway(landed.p), 'heard again on final, it still lands on the runway')
	assert.ok(parkedAt, 'and is parked')
}

console.log('hosted final: ok')

// Every size of aircraft, on final to every runway end, gets a stand it can taxi to (some stands, those the X-Plane
// layout adds, have no lead-in in the taxi graph; one picked there left AIC8UU with no plan past the roll-out).
{
	const { unit } = await import('../public/shared/geo.js')
	for (const id of airport.runways.flatMap((r) => r.ends.map((e) => e.id)))
		for (const type of ['A20N', 'B738', 'B788', 'B77W', 'AT76']) {
			const w = Object.assign(new World(structuredClone(airport), {}, STAND_RULES), { hosted: true, lateMs: 45_000 })
			const e = w.ends.find((x) => x.id === id)
			const d = unit(e.hdg)
			let now = T0
			for (let out = 20_000; out >= 12_000; out -= 2250, now += 30_000) w.ingest([{ hex: 'abc123', callsign: 'AIC8UU', type, src: 'test', t: now, x: e.pos[0] - d[0] * out, y: e.pos[1] - d[1] * out, altFt: (ELEV_M + out * SLOPE) / FT, ground: false, gs: V, trk: e.hdg, vs: -V * SLOPE }], now)
			const info = w.tracks.get('abc123')?.plan?.info ?? {}
			assert.ok(info.final && info.stand, `${type} on final to ${id} is flown in to a stand (stand ${info.stand}, final ${info.final})`)
		}
	console.log('hosted final: every type on every runway end gets a reachable stand')
}

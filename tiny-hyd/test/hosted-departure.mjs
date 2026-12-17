// Hosted (the Worker), a departure first heard climbing out along a runway, as receivers first hear RGIA's departures
// several km out, is drawn from its take-off: lined up on that runway, rolling, lifting off, and through where and when
// it was heard; heard again, what the page has drawn of it is never changed. Run with `npm test`.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { World, STAND_RULES } from '../src/world.mjs'
import { at as on } from '../public/shared/line.js'
import { unit, ELEV_M, FT } from '../public/shared/geo.js'

const airport = JSON.parse(readFileSync(new URL('../tools/fixtures/airport.json', import.meta.url), 'utf8'))
const T0 = Date.UTC(2026, 11, 17, 19, 0, 0)

for (const id of airport.runways.flatMap((r) => r.ends.map((e) => e.id))) {
	const w = Object.assign(new World(structuredClone(airport), {}, STAND_RULES), { hosted: true, lateMs: 45_000 })
	w.routes.set('IGO2551', { from: { code: 'HYD' }, to: { code: 'DEL' }, src: 'vrs' })
	const e = w.ends.find((x) => x.id === id)
	const d = unit(e.hdg)
	/** Heard `out` m along the runway from its start, climbing at 9 m/s, 85 m/s over the ground. */
	const heard = (t, out, z) => ({ hex: '801927', callsign: 'IGO2551', reg: 'VTIZA', type: 'A20N', src: 'test', t, x: e.pos[0] + d[0] * out, y: e.pos[1] + d[1] * out, altFt: (ELEV_M + z) / FT, ground: false, gs: 85, trk: e.hdg, vs: 9 })
	w.ingest([heard(T0, 6000, 500)], T0)
	for (let i = 0; i < 50 && w.waiting(); i++) w.updateNext(T0)
	const ac = w.snapshot(T0).aircraft.find((a) => a.id === 'VTIZA')
	assert.ok(ac, `${id}: drawn`)
	const first = ac.path[0]
	assert.ok(Math.hypot(first[1] - e.pos[0], first[2] - e.pos[1]) < 5 && first[3] < 0.5, `${id}: starts lined up on the runway end, not at ${first.slice(1, 4).map((v) => v.toFixed(0))}`)
	assert.deepEqual(ac.phases.slice(0, 3).map((p) => p[1]), ['lined up', 'take-off', 'climb'], `${id}: lined up, take-off, climb`)
	const q = on(ac.path, T0 / 1000, 1).p
	assert.ok(Math.hypot(q[0] - (e.pos[0] + d[0] * 6000), q[1] - (e.pos[1] + d[1] * 6000)) < 30 && Math.abs(q[2] - 500) < 20, `${id}: through where it was heard, when it was heard`)
	for (let t = first[0]; t < T0 / 1000; t += 1) assert.ok(on(ac.path, t, 1).p[2] > -0.5, `${id}: never below the ground`)
	// The roll starts after the page's time once the delay is RGIA's (it is drawn rolling, not already airborne).
	const drawn = (T0 + 30_000 - w.delayMs - w.lateMs) / 1000
	const roll = ac.phases.find((p) => p[1] === 'take-off')[0]
	assert.ok(w.delayMs >= 150_000, `delay ${w.delayMs} ms`)
	// Heard again 30 s on: the part drawn by then is unchanged.
	const before = ac.path
	const t1 = T0 + 30_000
	w.ingest([heard(t1, 6000 + 85 * 30, 500 + 9 * 30)], t1)
	for (let i = 0; i < 50 && w.waiting(); i++) w.updateNext(t1)
	const after = w.snapshot(t1).aircraft.find((a) => a.id === 'VTIZA')
	for (let t = Math.max(before[0][0], after.path[0][0]); t <= drawn; t += 0.5) {
		const a = on(before, t, 1).p
		const b = on(after.path, t, 1).p
		assert.ok(Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) < 0.2, `${id}: drawn at ${t} changed`)
	}
	console.log(`hosted departure ${id}: lined up ${(roll - first[0]).toFixed(0)} s, roll from ${(roll - T0 / 1000).toFixed(0)} s, page at ${(drawn - T0 / 1000).toFixed(0)} s`)
}
// One that has already turned (ETH3695 at RGIA: first heard 11.7 km east of 09R's start, 1.7 km off its centreline,
// heading 225°, 586 m up): drawn from the runway in use, straight on ahead and round to where it was heard.
{
	const w = Object.assign(new World(structuredClone(airport), {}, STAND_RULES), { hosted: true, lateMs: 45_000 })
	w.routes.set('ETH3695', { from: { code: 'HYD' }, to: { code: 'ADD' }, src: 'vrs' })
	const e = w.ends.find((x) => x.id === '09R')
	const d = unit(e.hdg)
	const n = [d[1], -d[0]]
	const fx = e.pos[0] + d[0] * 11_750 + n[0] * 1655
	const fy = e.pos[1] + d[1] * 11_750 + n[1] * 1655
	w.ingest([{ hex: '040123', callsign: 'ETH3695', reg: 'ETAUP', type: 'B788', src: 'test', t: T0, x: fx, y: fy, altFt: (ELEV_M + 586) / FT, ground: false, gs: 110, trk: 225, vs: 6 }], T0)
	for (let i = 0; i < 50 && w.waiting(); i++) w.updateNext(T0)
	const ac = w.snapshot(T0).aircraft.find((a) => a.id === 'ETAUP')
	assert.ok(ac && Math.hypot(ac.path[0][1] - e.pos[0], ac.path[0][2] - e.pos[1]) < 5 && ac.path[0][3] < 0.5, 'turned: starts lined up on 09R, the end in use')
	const q = on(ac.path, T0 / 1000, 1).p
	assert.ok(Math.hypot(q[0] - fx, q[1] - fy) < 40 && Math.abs(q[2] - 586) < 25, 'turned: through where it was heard')
	for (let t = ac.path[0][0]; t < T0 / 1000; t += 1) assert.ok(on(ac.path, t, 1).p[2] > -0.5, 'turned: never below the ground')
	console.log('hosted departure, already turned: drawn from 09R')
}
// Not for one heard high, or far off: it appears where heard, as before.
{
	const w = Object.assign(new World(structuredClone(airport), {}, STAND_RULES), { hosted: true, lateMs: 45_000 })
	w.routes.set('IGO2551', { from: { code: 'HYD' }, to: { code: 'DEL' }, src: 'vrs' })
	const e = w.ends[0]
	const d = unit(e.hdg)
	w.ingest([{ hex: '801927', callsign: 'IGO2551', type: 'A20N', src: 'test', t: T0, x: e.pos[0] + d[0] * 30_000, y: e.pos[1] + d[1] * 30_000, altFt: 20000, ground: false, gs: 200, trk: e.hdg, vs: 5 }], T0)
	for (let i = 0; i < 50 && w.waiting(); i++) w.updateNext(T0)
	const ac = w.snapshot(T0).aircraft[0]
	assert.ok(ac && ac.path[0][3] > 1000, 'high and far out: not drawn from a take-off')
}
console.log('hosted departure: ok')

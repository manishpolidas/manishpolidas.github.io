// Landings and take-offs are counted as the page draws them, once each: arrivals flown in from final by plan and
// departures drawn from their take-off roll (hosted), and ones heard touching down; the day's counts start again at
// 00:00 IST and are kept across a restart. Run with `npm test`.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { World, STAND_RULES } from '../src/world.mjs'
import { unit, ELEV_M, FT } from '../public/shared/geo.js'
import { todayLine } from '../public/shared/cards.js'

const airport = JSON.parse(readFileSync(new URL('../tools/fixtures/airport.json', import.meta.url), 'utf8'))
const D = Math.PI / 180
/** 11:30 IST on 17 Dec 2026. */
const T0 = Date.UTC(2026, 11, 17, 6, 0, 0)
const hosted = () => Object.assign(new World(structuredClone(airport), {}, STAND_RULES), { hosted: true, lateMs: 45_000 })
const counts = (w, now) => {
	const s = w.stats(now)
	return [s.landedHour, s.departedHour, s.landedToday, s.departedToday]
}

// 1. An arrival heard down final to 12 km out, then flown in by plan: one landing, when its touchdown is drawn.
{
	const w = hosted()
	const end = w.ends.find((e) => e.id === '09R')
	const d = unit(end.hdg)
	let now = T0
	for (let out = 22_000; out >= 12_000; out -= 75 * 30, now += 30_000) {
		w.ingest([{ hex: '800c4b', callsign: 'IGO6528', reg: 'VTIXK', type: 'A20N', src: 'test', t: now, x: end.pos[0] - d[0] * out, y: end.pos[1] - d[1] * out, altFt: (ELEV_M + out * Math.tan(3 * D)) / FT, ground: false, gs: 75, trk: end.hdg, vs: -75 * Math.tan(3 * D) }], now)
	}
	assert.deepEqual(counts(w, now), [0, 0, 0, 0], 'nothing counted before its touchdown is drawn')
	const touchdown = w.tracks.get('800c4b').phases.find((p) => p[1] === 'landing')[0]
	for (; now < touchdown + w.delayMs + 120_000; now += 5000) w.ingest([], now)
	assert.deepEqual(counts(w, now), [1, 0, 1, 0], 'one landing once its touchdown is drawn')
	for (const _ of Array(60)) w.ingest([], (now += 5000))
	assert.deepEqual(counts(w, now), [1, 0, 1, 0], 'and only once')
	const e = w.events.find((x) => x.kind === 'landed')
	assert.ok(Math.abs(e.at - touchdown) < 1000 && e.rw === '09R', 'noted at its touchdown, on 09R')
}

// 2. A departure first heard climbing out, drawn from its take-off roll: one take-off, at its roll; heard again, still one.
{
	const w = hosted()
	w.routes.set('IGO2551', { from: { code: 'HYD' }, to: { code: 'DEL' }, src: 'vrs' })
	const e = w.ends.find((x) => x.id === '09R')
	const d = unit(e.hdg)
	const heard = (t, out, z) => ({ hex: '801927', callsign: 'IGO2551', reg: 'VTIZA', type: 'A20N', src: 'test', t, x: e.pos[0] + d[0] * out, y: e.pos[1] + d[1] * out, altFt: (ELEV_M + z) / FT, ground: false, gs: 85, trk: e.hdg, vs: 9 })
	let now = T0
	w.ingest([heard(now, 6000, 500)], now)
	const roll = w.tracks.get('801927').phases.find((p) => p[1] === 'take-off')[0]
	assert.deepEqual(counts(w, now), [0, 0, 0, 0], 'not before its roll is drawn')
	for (; now < roll + w.delayMs + 30_000; now += 5000) w.ingest(now - T0 < 90_000 && (now - T0) % 30_000 === 0 ? [heard(now, 6000 + 85 * ((now - T0) / 1000), 500 + 9 * ((now - T0) / 1000))] : [], now)
	assert.deepEqual(counts(w, now), [0, 1, 0, 1], 'one take-off once its roll is drawn')
	for (const _ of Array(40)) w.ingest([], (now += 5000))
	assert.deepEqual(counts(w, now).slice(1, 4), [1, 0, 1], 'and only once')
}

// 3. One heard touching down (in the air, then on the ground) whose plan also lands it: counted once.
{
	const w = new World(structuredClone(airport), {}, STAND_RULES)
	const end = w.ends.find((x) => x.id === '09R')
	const d = unit(end.hdg)
	const at = (out) => [end.pos[0] - d[0] * out, end.pos[1] - d[1] * out]
	let now = T0
	for (const [out, ground, z] of [[3000, false, 160], [1500, false, 80], [-600, true, 0], [-1200, true, 0]]) {
		const [x, y] = at(out)
		w.ingest([{ hex: '8015aa', callsign: 'IGO6035', reg: 'VTIFR', type: 'A20N', src: 'test', t: now, x, y, altFt: (ELEV_M + z) / FT, ground, gs: ground ? 60 : 72, trk: end.hdg, vs: ground ? 0 : -3.8 }], now)
		now += 20_000
	}
	for (const _ of Array(40)) w.ingest([], (now += 5000))
	assert.equal(w.stats(now).landedToday, 1, `heard and drawn, one landing (${w.events.filter((e) => e.kind === 'landed').length} noted)`)
}

// 4. The day's counts: kept across a restart the same IST day; a new IST day starts them at 0.
{
	const w = hosted()
	const v = { reg: 'VTAAA', hex: 'aaaaaa' }
	w.noteMove('landed', v, T0, '09R')
	w.noteMove('took off', { reg: 'VTBBB', hex: 'bbbbbb' }, T0 + 60_000, '09R')
	w.noteMove('landed', v, T0 + 5 * 60_000, '09R')
	assert.deepEqual(counts(w, T0 + 10 * 60_000), [1, 1, 1, 1], 'the same landing twice within 20 minutes counts once')
	const kept = JSON.parse(JSON.stringify(w.dump(T0 + 10 * 60_000)))
	const back = hosted()
	back.restore(kept, T0 + 40 * 60_000)
	assert.deepEqual(counts(back, T0 + 40 * 60_000).slice(2), [1, 1], 'kept across a restart the same day')
	// 00:00 IST on 18 Dec is 18:30 UTC on 17 Dec.
	const midnight = Date.UTC(2026, 11, 17, 18, 30)
	assert.deepEqual(counts(back, midnight + 60_000).slice(2), [0, 0], 'none today once the IST date has changed')
	const late = hosted()
	late.restore(kept, midnight + 60_000)
	assert.deepEqual(counts(late, midnight + 60_000).slice(2), [0, 0], 'counts from the day before are not restored')
	back.noteMove('landed', { reg: 'VTCCC', hex: 'cccccc' }, midnight + 120_000, '27L')
	assert.deepEqual(counts(back, midnight + 180_000).slice(2), [1, 0], 'the new day counts from 0')
	assert.equal(todayLine(back.stats(midnight + 180_000)), '1 landed, 0 took off (since midnight IST)')
}

console.log('counts: ok')

import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { convert, MAP_VERSION } from '../src/osm.mjs'
import { readXplane } from '../src/xplane.mjs'
import { inside } from '../public/shared/laws.js'
import { YARD, yardFrame, yardEquipment, boundaryRuns } from '../public/shared/layout.js'

const points = [[13.2, 77.7], [13.2, 77.71], [13.21, 77.71], [13.21, 77.7]]
const way = (id, tags) => ({ type: 'way', id, nodes: [1, 2, 3, 4, 1], tags })
const restricted = { amenity: 'parking', access: 'no' }
const sample = convert({ elements: [
	...points.map(([lat, lon], i) => ({ type: 'node', id: i + 1, lat, lon })),
	way(YARD, restricted), way(6, restricted), way(7, { ...restricted, name: 'Ground Vehicle Parking' }),
	way(8, { barrier: 'wall', aeroway: 'aerodrome' }),
] })
assert.deepEqual(sample.parking.map((lot) => lot.use), ['ground-service', 'cars', 'ground-service'])
assert.deepEqual(sample.barriers[0].line, sample.airfield[0])

const airport = JSON.parse(readFileSync(new URL('../tools/fixtures/airport.json', import.meta.url)))
assert.equal(airport.version, MAP_VERSION)
// The ground-service yard (layout.js YARD) is a lot of Tiny BLR's map; Hyderabad's map has none, so its checks run
// only where the fixture has it.
const yards = airport.parking.filter((lot) => lot.use === 'ground-service')
assert.ok(yards.every((lot) => lot.osm === YARD))
assert.ok(airport.parking.some((lot) => lot.use === 'cars'), 'the fixture has car parks')
const [yard] = yards
const frame = yard && yardFrame(yard)
if (yard) assert.ok(frame)

// Load the same vehicle pack the page would fetch in a browser.
const fetch = globalThis.fetch
globalThis.fetch = async (url) => ({ json: async () => JSON.parse(readFileSync(url)) })
const { storedVehicles } = await import('../public/aircraft3d.js')
globalThis.fetch = fetch
// The ground-service yard keeps its own layout: no parked car and no bay line in it (public/parking.js).
const { carsFor } = await import('../public/parking.js')
const cars = carsFor(airport)
assert.ok(cars.length > 1000, `${cars.length} cars parked`)
if (yard) {
	assert.deepEqual(cars.filter(({ x, y }) => inside([x, y], yard.poly)), [])
	assert.deepEqual(cars.bays.filter(([x1, y1, x2, y2]) => [[x1, y1], [x2, y2], [(x1 + x2) / 2, (y1 + y2) / 2]].some((p) => inside(p, yard.poly))), [])
}

// The installed X-Plane pack adds the roads and departure paths from the
// working bays. Check the full parked models against those paths when present.
const xp = readXplane()
let clearance = Infinity
if (yard) {
	const roads = xp?.roads ?? []
	const nodes = roads.flatMap(({ a, b }) => [a, b])
	const paths = [...roads]
	for (const { pos } of xp?.vehicleParking ?? []) {
		const distance = ([x, y]) => Math.hypot(x - pos[0], y - pos[1])
		const nearest = nodes.reduce((a, b) => distance(a) < distance(b) ? a : b)
		if (distance(nearest) <= 90) paths.push({ a: pos, b: nearest })
	}
	const nearby = paths.filter(({ a, b }) => Math.max(a[0], b[0]) >= frame.x - 10 && Math.min(a[0], b[0]) <= frame.x + 200 &&
		Math.max(a[1], b[1]) >= frame.y - 10 && Math.min(a[1], b[1]) <= frame.y + 62)
	const vertices = storedVehicles(yardEquipment(frame)).getAttribute('position')
	assert.ok(vertices.count > 0)
	for (let i = 0; i < vertices.count; i++) {
		const x = vertices.getX(i), y = -vertices.getZ(i)
		assert.ok(inside([x, y], yard.poly))
		for (const { a, b } of nearby) {
			const dx = b[0] - a[0], dy = b[1] - a[1]
			const t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1)))
			clearance = Math.min(clearance, Math.hypot(x - a[0] - t * dx, y - a[1] - t * dy))
		}
	}
	if (xp) assert.ok(Number.isFinite(clearance) && clearance >= 4, 'yard clearance ' + clearance)
}

const barriers = [{ kind: 'wall', line: [[0, 0], [100, 0]] }]
const line = [[50, -20], [50, 20]]
for (const crossing of [{ roads: [{ cls: 'primary', line }] }, { service: { roads: [{ a: line[0], b: line[1] }] } }, { rail: [line] }]) {
	const runs = boundaryRuns({ barriers, ...crossing })
	assert.equal(runs.length, 2)
	assert.ok(runs[0].len <= (crossing.roads ? 43 : 45))
	assert.ok(runs[1].x >= (crossing.roads ? 57 : 55))
	assert.equal(runs[1].x + runs[1].len, 100)
}
assert.deepEqual(boundaryRuns({}), [])
// Hyderabad's map has no fence or wall mapped as a barrier yet: where it has, its runs are laid.
if (airport.barriers.length) assert.ok(boundaryRuns(airport).length > 0)
console.log(`Layout OK, ${cars.length} cars parked, road openings clear.`, yard ? 'Yard clear.' : 'No ground-service yard in the map.', xp && yard ? 'Equipment clearance ' + clearance.toFixed(1) + ' m.' : 'No X-Plane pack.')

await import('./terminal-roads.mjs')

await import('./airfield.mjs')

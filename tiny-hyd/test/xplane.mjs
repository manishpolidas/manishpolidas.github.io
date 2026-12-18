// How the X-Plane layout's stands are matched to the map's (src/xplane.mjs applyXplane), on a made-up apron: the
// layout's own data stays in data/ (GPL v2 only) and is not in the repository. Run with `node test/xplane.mjs`.
import assert from 'node:assert/strict'
import { applyXplane } from '../src/xplane.mjs'

// Three stands in a row on the map, 90 m apart, facing north; the third not named in the map. Each is linked from a
// taxiway node 50 m south of it; the taxiway runs east-west under them.
const apron = () => ({
	stands: [
		{ ref: '56', pos: [0, 0], hdg: 0, node: 0 },
		{ ref: '57', pos: [90, 0], hdg: 0, node: 1 },
		{ ref: '#3', pos: [180, 0], hdg: 0, node: 2 },
	],
	graph: {
		nodes: [[0, 0], [90, 0], [180, 0], [0, -50], [90, -50], [180, -50], [270, -50]],
		edges: [[3, 0, 2, -1], [4, 1, 2, -1], [5, 2, 2, -1], [3, 4, 0, -1], [4, 5, 0, -1], [5, 6, 0, -1]],
	},
	taxiways: [],
})
const stand = (ref, pos, size = 'C') => ({ ref, pos, hdg: 0, kind: 'gate', size, airlines: [] })
const layout = (stands) => ({ stands, taxi: { edges: [] }, roads: [], vehicleParking: [], vehicleDestinations: [], pavements: [] })

// The layout calls two stands 56: the one by the map's 56 pairs with it, the other, by the map's 57 (which the layout
// does not name), is that stand mislabelled and pairs with 57, keeping its name. A third 56 far from both is left out.
// The layout's 58 names the map's unnamed stand; its 60, which the map lacks, is added.
{
	const airport = apron()
	const done = applyXplane(airport, layout([stand('56', [3, 18], 'E'), stand('56', [93, 17], 'F'), stand('56', [400, 0]), stand('58', [182, 16]), stand('60', [270, 0])]))
	const by = Object.fromEntries(airport.stands.map((s) => [s.ref, s]))
	assert.deepEqual(by['56'].pos, [3, 18], "the map's 56 moves to the nearer of the layout's two")
	assert.equal(by['56'].size, 'E')
	assert.deepEqual(by['57'].pos, [93, 17], "the map's 57 takes the mislabelled copy")
	assert.equal(by['57'].size, 'F')
	assert.ok(by['58'] && by['58'].pos[0] === 182, 'the unnamed stand takes the name 58')
	assert.ok(by['60'], 'the stand the map lacks is added')
	const refs = airport.stands.map((s) => s.ref)
	assert.equal(new Set(refs).size, refs.length, `no name twice: ${refs}`)
	assert.equal(done.relabelled, 1)
	assert.equal(done.skipped, 1, 'the far 56 is left out')
	assert.equal(done.added, 1)
}

// An unnamed stand never takes a name another stand already has: here the only layout stand near it is a copy of 56.
{
	const airport = apron()
	applyXplane(airport, layout([stand('56', [0, 18]), stand('57', [90, 18]), stand('56', [181, 17])]))
	const refs = airport.stands.map((s) => s.ref)
	assert.equal(new Set(refs).size, refs.length, `no name twice: ${refs}`)
	assert.ok(refs.includes('#3'), 'the unnamed stand stays unnamed')
}

// No layout: nothing changes.
{
	const airport = apron()
	const before = JSON.stringify(airport)
	assert.equal(applyXplane(airport, undefined).named, 0)
	assert.equal(JSON.stringify(airport), before)
}
console.log('xplane: ok')

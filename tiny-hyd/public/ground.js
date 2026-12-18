// Start these independently of the airport map. Missing imagery should never hide the village houses or mapped trees.
const json = async (name) => {
	try {
		const r = await fetch('/ground/' + name + '.json')
		if (r.ok) return await r.json()
	} catch {}
}

async function satellite() {
	for (const ext of ['webp', 'png']) {
		const img = new Image()
		img.src = '/ground/sentinel.' + ext
		try {
			await img.decode()
			return img
		} catch {}
	}
}

/** The wider, coarser picture of the country round the airport (tools/ground/region.py), painted under the near one. */
async function region() {
	const [meta, img] = await Promise.all([json('region'), (async () => {
		const i = new Image()
		i.src = '/ground/region.webp'
		try {
			await i.decode()
			return i
		} catch {}
	})()])
	if (!meta || !img) return undefined
	return { extent: meta.extent, img, tiles: meta.tiles && tileSet(meta.extent, meta.tiles) }
}

/**
 * The close-up tiles of the country round (tools/ground/region.py: `n` × `n` of `size` m, `i` from the west, `j` from
 * the south), each fetched the first time it is wanted. get(i, j) gives the picture once it has come, else starts it
 * and gives nothing; `onLoad`, if set, is told when one comes, so that the map is painted again with it.
 */
function tileSet(extent, { size, n }) {
	const kept = new Map()
	const set = {
		size,
		n,
		x0: extent[0],
		y0: extent[1],
		onLoad: undefined,
		get(i, j) {
			if (i < 0 || j < 0 || i >= n || j >= n) return undefined
			const key = i + '_' + j
			let t = kept.get(key)
			if (!t) {
				t = { img: new Image(), ready: false }
				kept.set(key, t)
				t.img.src = '/ground/region/' + key + '.webp'
				t.img.decode().then(
					() => ((t.ready = true), set.onLoad?.()),
					() => {},
				)
			}
			return t.ready ? t.img : undefined
		},
	}
	return set
}

export async function loadGround() {
	const [meta, img, plots, mapped, wide] = await Promise.all([json('sentinel'), satellite(), json('plots'), json('trees'), region()])
	return { ...meta, img, plots, trees: mapped?.trees, region: wide }
}

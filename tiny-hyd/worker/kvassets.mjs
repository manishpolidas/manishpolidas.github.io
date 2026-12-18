// The page's static files served from Workers KV, for a deployment made without Cloudflare's static assets (see
// wrangler.kv.toml and tools/deploy/kv.mjs). Same answer shape as env.ASSETS.fetch: the file by its path ("/" is
// index.html), with its type and caching, or 404. Each file is one KV key, its path without the leading slash.

const TYPES = { html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', json: 'application/json', png: 'image/png', webp: 'image/webp', glb: 'model/gltf-binary', txt: 'text/plain; charset=utf-8', css: 'text/css; charset=utf-8', svg: 'image/svg+xml', webmanifest: 'application/manifest+json' }

/** An object with fetch(req), as env.ASSETS has, over the KV namespace `kv`. */
export function kvAssets(kv) {
	return {
		async fetch(req) {
			let key = decodeURIComponent(new URL(req.url).pathname).replace(/^\/+/, '')
			if (key === '' || key.endsWith('/')) key += 'index.html'
			const body = await kv.get(key, 'arrayBuffer')
			if (body === null) return new Response('Not found', { status: 404, headers: { 'content-type': 'text/plain; charset=utf-8' } })
			const type = TYPES[key.split('.').pop()] ?? 'application/octet-stream'
			// The page and its code are checked each visit, so that a deploy shows at once; pictures and models may be
			// kept a day (they change rarely, and a deploy rewrites every key).
			const cache = /\.(html|js|json)$/.test(key) ? 'public, max-age=0, must-revalidate' : 'public, max-age=86400'
			return new Response(req.method === 'HEAD' ? null : body, { headers: { 'content-type': type, 'cache-control': cache } })
		},
	}
}

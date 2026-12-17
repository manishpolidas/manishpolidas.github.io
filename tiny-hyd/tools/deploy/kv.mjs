// Puts the page's static files (worker/dist, from tools/deploy/assets.mjs) into the Workers KV namespace that
// worker/wrangler.kv.toml binds as STATIC, for a deployment made without Cloudflare's static assets
// (worker/kvassets.mjs serves them). One key per file, its path; written in one bulk request through the API.
// usage: CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... node tools/deploy/kv.mjs <namespace id> [file ...]
// With files named (paths as served, e.g. index.html app.js), only those are written: KV's free plan allows 1,000
// writes a day, and the 64 region tiles need not be written again for a change to the page's code.
// Then: cd worker && npx wrangler@4 deploy -c wrangler.kv.toml
import { readdirSync, readFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..')
const dist = path.join(root, 'worker/dist')
const ns = process.argv[2]
const account = process.env.CLOUDFLARE_ACCOUNT_ID
const token = process.env.CLOUDFLARE_API_TOKEN
if (!ns || !account || !token) {
	console.error('usage: CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... node tools/deploy/kv.mjs <namespace id>')
	process.exit(1)
}
const walk = (dir) => readdirSync(dir, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(dir, e.name)) : [path.join(dir, e.name)]))
// The ground's source pictures that only tools/ground reads (the page loads sentinel.webp, else sentinel.png, and the JSON).
const unused = new Set(['ground/green.png', 'ground/green-dry.png', 'ground/green-wet.png', 'ground/green.json', 'ground/worldcover.png'])
const files = walk(dist).map((f) => path.relative(dist, f).split(path.sep).join('/')).filter((k) => !unused.has(k))
const only = process.argv.slice(3)
if (only.some((k) => !files.includes(k))) {
	console.error(`not in worker/dist: ${only.filter((k) => !files.includes(k)).join(', ')}`)
	process.exit(1)
}
if (only.length) files.splice(0, Infinity, ...files.filter((k) => only.includes(k)))
const pairs = files.map((key) => ({ key, value: readFileSync(path.join(dist, key)).toString('base64'), base64: true }))
const bytes = files.reduce((n, k) => n + readFileSync(path.join(dist, k)).length, 0)
const r = await fetch(`https://api.cloudflare.com/client/v4/accounts/${account}/storage/kv/namespaces/${ns}/bulk`, {
	method: 'PUT',
	headers: { authorization: `Bearer ${token}`, 'content-type': 'application/json' },
	body: JSON.stringify(pairs),
})
const answer = await r.json().catch(() => ({}))
if (!r.ok || answer.success === false) {
	console.error(`KV upload failed (${r.status}): ${JSON.stringify(answer.errors ?? answer).slice(0, 400)}`)
	process.exit(1)
}
console.log(`KV ${ns}: ${files.length} files, ${(bytes / 2 ** 20).toFixed(1)} MB`)

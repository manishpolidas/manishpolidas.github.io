// The Cloudflare Worker (worker/), run on this machine as Cloudflare would run it, for checking a build before it is
// deployed: the same bundle `wrangler deploy` makes, in workerd through Miniflare, with the Durable Object, the request
// limit and the static files. Every fetch the Worker makes to the outside (adsb.lol, the weather, routes) is sent on by
// this Node process, so that it goes through an HTTPS proxy where the machine has one (workerd itself ignores
// HTTPS_PROXY). No keys are needed: without ADSB_LOL_KEY, adsb.lol allows 500 asks a day.
//
// usage: NODE_USE_ENV_PROXY=1 node tools/deploy/local.mjs [--port 8790] [--no-build]
//        (NODE_USE_ENV_PROXY=1 only behind a proxy; Node 22.21 or newer.) Then open http://127.0.0.1:8790 and check it
//        with: node tools/deploy/verify.mjs --url http://127.0.0.1:8790 --no-wrangler
// Builds first (tools/deploy/map.mjs, assets.mjs, then wrangler's bundle into worker/build/local/), unless --no-build.
// The Durable Object's storage is kept in memory only, and is gone when this stops. LOCAL_LOG=1 prints each outside fetch.
import { spawnSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { Miniflare, Response, supportedCompatibilityDate } from 'miniflare'

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..')
const args = process.argv.slice(2)
const port = args.includes('--port') ? Number(args[args.indexOf('--port') + 1]) : 8790
const bundle = path.join(root, 'worker/build/local')

const run = (cmd, argv, cwd = root) => {
	const r = spawnSync(cmd, argv, { cwd, stdio: 'inherit', env: { ...process.env, WRANGLER_HIDE_BANNER: 'true' } })
	if (r.status !== 0) throw Error(`${cmd} ${argv.join(' ')} failed`)
}
if (!args.includes('--no-build')) {
	run(process.execPath, ['tools/deploy/map.mjs'])
	run(process.execPath, ['tools/deploy/assets.mjs'])
	run('npx', ['--yes', 'wrangler@4', 'deploy', '--dry-run', '--outdir', bundle], path.join(root, 'worker'))
}

// The settings worker/wrangler.toml gives (the ones this needs; kept in step by hand).
const toml = readFileSync(path.join(root, 'worker/wrangler.toml'), 'utf8')
const setting = (name) => new RegExp(`^${name}\\s*=\\s*"([^"]*)"`, 'm').exec(toml)?.[1]
const flags = JSON.parse(/^compatibility_flags\s*=\s*(\[[^\]]*\])/m.exec(toml)?.[1] ?? '[]')
// Keys, where this machine has them (.env or the environment), never printed.
const local = (() => {
	try {
		return Object.fromEntries(readFileSync(path.join(root, '.env'), 'utf8').split('\n').map((l) => /^([A-Z0-9_]+)=(.*)$/.exec(l.trim())).filter(Boolean).map((m) => [m[1], m[2]]))
	} catch {
		return {}
	}
})()
const keys = Object.fromEntries(['ADSB_LOL_KEY', 'FLYITALYADSB_KEY'].map((n) => [n, process.env[n] ?? local[n]]).filter(([, v]) => v))

// Miniflare's workerd may be older than the date wrangler.toml asks for: the date is held to what it supports.
const wanted = setting('compatibility_date')
const date = wanted > supportedCompatibilityDate ? supportedCompatibilityDate : wanted
if (date !== wanted) console.log(`compatibility date ${date} here (wrangler.toml asks for ${wanted}; Cloudflare runs that)`)
const worker = {
	name: 'tiny-hyd',
	modules: true,
	modulesRules: [{ type: 'ESModule', include: ['**/*.js'] }],
	scriptPath: path.join(bundle, 'index.js'),
	compatibilityDate: date,
	compatibilityFlags: flags,
	bindings: { UA_CONTACT: setting('UA_CONTACT') ?? '', FEEDS: process.env.FEEDS ?? setting('FEEDS') ?? 'adsbLol', IDLE_GRACE_MS: setting('IDLE_GRACE_MS') ?? '300000', ...keys },
	durableObjects: { FIELD: { className: 'Field', useSQLite: true } },
	ratelimits: { PER_ADDRESS: { namespace_id: '1001', simple: { limit: 120, period: 60 } } },
	assets: { directory: path.join(root, 'worker/dist'), binding: 'ASSETS', routerConfig: { invoke_user_worker_ahead_of_assets: false, has_user_worker: true } },
	// Every outside fetch, sent on by Node (through HTTPS_PROXY with NODE_USE_ENV_PROXY=1).
	outboundService: async (req) => {
		const body = req.method === 'GET' || req.method === 'HEAD' ? undefined : await req.arrayBuffer()
		// Asked for uncompressed, and handed back without the encoding headers: Node has the body as it is.
		const headers = new Headers(req.headers)
		headers.set('accept-encoding', 'identity')
		try {
			const r = await fetch(req.url, { method: req.method, headers, body, redirect: 'manual' })
			const back = new Headers(r.headers)
			for (const h of ['content-encoding', 'content-length', 'transfer-encoding']) back.delete(h)
			if (process.env.LOCAL_LOG) console.log('out', r.status, req.method, req.url.slice(0, 100))
			return new Response(await r.arrayBuffer(), { status: r.status, statusText: r.statusText, headers: back })
		} catch (err) {
			if (process.env.LOCAL_LOG) console.log('out failed', req.url.slice(0, 100), err.cause?.code ?? err.message)
			return new Response(`local.mjs could not reach ${new URL(req.url).host}: ${err.cause?.code ?? err.message}`, { status: 502 })
		}
	},
}
const mf = new Miniflare({ host: '127.0.0.1', port, ...worker })
await mf.ready
console.log(`Tiny HYD (Worker) is at http://127.0.0.1:${port}${Object.keys(keys).length ? ` with ${Object.keys(keys).join(', ')}` : ', no keys'}`)
const stop = async () => {
	await mf.dispose()
	process.exit(0)
}
process.on('SIGINT', stop)
process.on('SIGTERM', stop)

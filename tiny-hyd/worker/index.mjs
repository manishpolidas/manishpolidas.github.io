// Tiny HYD on Cloudflare: the page and tiles as static files, the flight API routes from the
// one Durable Object that holds the airport (field.mjs), each asker held to a limit first (api.mjs). Anonymous visit counts use a separate object.
import { insights } from './insights.mjs'
import owner from './build/owner.json'
import airport from './build/airport.json'
import { createApi } from './api.mjs'
import { kvAssets } from './kvassets.mjs'
export { Field } from './field.mjs'

const publicAirport = { ...airport }
delete publicAirport.taxiHistory

/**
 * The /api/ routes (api.mjs). The map is made into text once per Worker instance, not at each ask: about 0.5 MB, a
 * few ms of the 10 ms of CPU a request may use on the free plan. The /api/live answer is the same for every viewer
 * until the object's next poll, at most 30 s (it says until when, in the X-Until header), kept in this Worker's
 * memory: the object is asked at most once in that time by each Worker instance, however many watch
 * (docs/POSITIONS.md §3.3). (The Cache API does nothing on a workers.dev address.)
 */
const api = createApi({ airport: JSON.stringify(publicAirport) })

export default {
	async fetch(req, env) {
		const path = new URL(req.url).pathname
		if (path === '/api/visit' || path === '/api/insights') return insights(req, env, owner.verifier)
		if (path.startsWith('/api/')) return api.fetch(req, env)
		// (Only a path with no static file comes here: wrangler.toml run_worker_first is /api/* alone.)
		if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('', { status: 405 })
		// Static assets where deployed with them (wrangler.toml), else the files kept in KV (wrangler.kv.toml).
		return (env.ASSETS ?? kvAssets(env.STATIC)).fetch(req)
	},
	/**
	 * Each minute (wrangler.toml [triggers]): the airport's object is asked as a page would, so that it is awake and its
	 * alarm armed even with nobody watching and straight after a deploy (field.mjs fetch arms it).
	 */
	async scheduled(event, env, ctx) {
		ctx.waitUntil(env.FIELD.get(env.FIELD.idFromName('VOHS')).fetch('https://field/live').then((r) => r.body?.cancel()))
	},
}

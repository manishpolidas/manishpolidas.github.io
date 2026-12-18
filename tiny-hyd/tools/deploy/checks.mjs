// What a deployed Tiny HYD must have, as checks on what Cloudflare and the site say (docs/LAUNCH.md §8): the version's
// bindings by name and type (never a secret's value), /api/health, and /api/live. Pure, so that test/deploy.mjs can try
// them on made-up answers. Each check is { ok, what }.

/**
 * The feed keys the Worker cannot run without (src/config.mjs KEYS): none. ADSB_LOL_KEY is optional: without it
 * adsb.lol allows 500 asks a day, not 1,000. Set it as a secret in the Cloudflare dashboard to double that.
 */
export const REQUIRED_SECRETS = []
/** The other bindings by name and type: the airport's Durable Object, the request limit and the static files. */
export const REQUIRED_BINDINGS = { FIELD: 'durable_object_namespace', PER_ADDRESS: 'ratelimit', ASSETS: 'assets' }
/** The newest report of any aircraft must be at most this old (s) once the model has had time to ask. */
export const FRESH_S = 180

const check = (ok, what) => ({ ok: !!ok, what })

/** The deployed version's bindings (`wrangler versions view --json`, resources.bindings): names and types only. */
export function checkBindings(bindings = []) {
	const has = new Map(bindings.map((b) => [b.name, b.type]))
	return [
		...REQUIRED_SECRETS.map((n) => check(has.get(n) === 'secret_text', `secret ${n} is set`)),
		// An optional key, where given, must be a secret: a plain variable shows its value in the dashboard and API.
		...['ADSB_LOL_KEY', 'FLYITALYADSB_KEY'].filter((n) => has.has(n) && !REQUIRED_SECRETS.includes(n)).map((n) => check(has.get(n) === 'secret_text', `secret ${n} is set`)),
		...Object.entries(REQUIRED_BINDINGS).map(([n, type]) => check(has.get(n) === type, `binding ${n} (${type})`)),
	]
}

/** /api/health: the limit on and working, adsb.lol's key in use, every position source answering. */
/** `keyed`: whether the Worker was given ADSB_LOL_KEY, so that adsb.lol should allow 1,000 asks a day. */
export function checkHealth(h, { keyed = false } = {}) {
	if (!h || typeof h !== 'object') return [check(false, '/api/health answers JSON')]
	const feeds = h.feeds ?? {}
	return [
		check(true, '/api/health answers JSON'),
		check(h.worker?.limiter === 'on', `request limit on (${h.worker?.limiter ?? 'not reported'})`),
		check(!h.worker?.limiterErrors, `request limit not failing (${h.worker?.limiterErrors ?? 0} errors)`),
		keyed ? check(h.adsbLol?.of === 1000, `adsb.lol key in use (${h.adsbLol?.of ?? '?'} asks a day; 500 means no key)`) : check(h.adsbLol?.of === 500 || h.adsbLol?.of === 1000, `adsb.lol daily allowance known (${h.adsbLol?.of ?? '?'} asks a day)`),
		check(feeds.adsbLol?.ok === true, 'adsb.lol answering'),
		// FlyItalyADSB is optional for Tiny HYD (it needs a key of its own): checked only where it is asked.
		...(feeds.flyItaly && !feeds.flyItaly.off ? [check(feeds.flyItaly.ok === true, `FlyItalyADSB answering${feeds.flyItaly.why ? ` (${feeds.flyItaly.why})` : ''}`)] : []),
	]
}

/** /api/live: an answer as the page expects it, with aircraft, the newest heard at most FRESH_S ago. */
export function checkLive(d, now = Date.now()) {
	if (!d || !Array.isArray(d.aircraft) || !Number.isFinite(d.now)) return [check(false, '/api/live answers as the page expects')]
	const heard = d.aircraft.map((a) => a.heard).filter(Number.isFinite)
	const age = heard.length ? Math.ceil((now - Math.max(...heard)) / 1000) : undefined
	return [
		check(true, '/api/live answers as the page expects'),
		check(d.hosted === true && d.kept === 30_000, 'hosted mode (drawn behind, kept 30 s)'),
		check(d.aircraft.length > 0, `aircraft followed (${d.aircraft.length})`),
		check(d.now <= now + 30_000 && now - d.now <= FRESH_S * 1000, 'server timestamp is current'),
		check(age !== undefined && age >= -30 && age <= FRESH_S, `newest report ${age === undefined ? 'none' : `${age} s old`} (at most ${FRESH_S})`),
	]
}

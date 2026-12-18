// The airport this model shows, in one place: names, codes, where it is, and its habits. Read by the server (src/)
// and the page alike; anything that belongs to Hyderabad's airport goes here rather than inline.

/** Rajiv Gandhi International Airport, Hyderabad: what the page shows and the server follows. */
const HYD = {
	/** The page's name, in its title, panel and loading screen. */
	name: 'Tiny HYD',
	/** The name used where the code identifies itself to others (User-Agent, storage keys, temporary folders). */
	slug: 'tiny-hyd',
	icao: 'VOHS',
	iata: 'HYD',
	/** The city, as the flight card names it ("Delhi → Hyderabad"). */
	city: 'Hyderabad',
	airport: 'Rajiv Gandhi International Airport',
	/** The place the map's local metres are measured from (about the middle of the airfield). */
	origin: { lat: 17.238, lon: 78.433 },
	/** Field elevation, metres (2,024 ft). */
	elev: 617,
	/** The OpenStreetMap box the map is built from: west, south, east, north (both runways, the terminal, its roads). */
	bbox: [78.4, 17.215, 78.466, 17.258],
	/** Where aircraft and weather are asked for. */
	center: { lat: 17.2403, lon: 78.4294 },
	/**
	 * The runway end departures are sent to when none has been seen used lately, by direction of use. The longer,
	 * southern runway (09R/27L, 4,260 m) takes most of RGIA's traffic.
	 */
	depEnd: { '09': '09R', '27': '27L' },
	/**
	 * RGIA has one integrated terminal for domestic and international flights; its name in OpenStreetMap. Arrivals are
	 * sent to the free stands nearest it.
	 */
	terminal: 'RGIA Terminal 1',
	/** The terminal an arrival with no gate is sent towards, by its callsign and route: here, always the one. */
	terminalFor: () => 'RGIA Terminal 1',
	/** The airport's published stand rules (src/world.mjs), from the repository's root. */
	stands: 'authored/stands.json',
	/**
	 * How far round the aerodrome's fence the model reaches, in m: aircraft within it are drawn, and the view may zoom out
	 * to all of it. 20 km keeps arrivals in sight down final and departures in the climb (receivers lose RGIA's
	 * arrivals about 12 km out); Tiny BLR drew only 1.3 km round the fence.
	 */
	area: 20_000,
	/** Whether the model sits in a clearing in the clouds (Tiny BLR's look). Off: the real country round RGIA is painted instead (tools/ground/region.py). */
	clouds: false,
	/**
	 * When the field counts as busy (src/world.mjs busy), so that adsb.lol is asked at its quick pace: an aircraft below
	 * `lowM` within `nearM` of the airport. Wide at RGIA: arrivals are still above 1,000 m until about 15 km out and
	 * receivers lose them at about 12 km, so Tiny BLR's 1,000 m within 25 km came too late to catch them on final.
	 */
	busy: { lowM: 3000, nearM: 40_000 },
	/**
	 * The least the hosted page draws behind live, in s (src/world.mjs HOSTED_MIN_MS; Tiny BLR's was 45). Departures are
	 * first heard climbing out a minute or more after lift-off; 150 s keeps their take-off roll ahead of what is drawn.
	 */
	delayMinS: 150,
	/** The control tower's name in the map, and the short label drawn on it. */
	tower: 'Air Traffic Control',
	/**
	 * The address where the page counts anonymous visits (public/shared/measure.js): off (undefined) until the Worker
	 * has its insights key (tools/insights/key.mjs), as /api/visit answers 404 without it. To turn it on, set it to
	 * the deployed address, e.g. /^tiny-hyd\.manish08\.workers\.dev$/.
	 */
	host: undefined,
}

export const SITE = HYD

/** Whether a route's place `pl` ({ code }) is this airport. */
export const isHome = (pl) => pl?.code === SITE.iata

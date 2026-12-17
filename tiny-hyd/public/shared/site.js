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
	/** The control tower's name in the map, and the short label drawn on it. */
	tower: 'Air Traffic Control',
	/** The address the page is served at once deployed (tiny-hyd.<account>.workers.dev): measuring visits is only on there. */
	host: /^tiny-hyd\.[a-z0-9-]+\.workers\.dev$/,
}

export const SITE = HYD

/** Whether a route's place `pl` ({ code }) is this airport. */
export const isHome = (pl) => pl?.code === SITE.iata

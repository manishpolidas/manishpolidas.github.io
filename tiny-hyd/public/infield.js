// A painted patch of open ground, from a vegetation picture (tools/ground/green.py), for an infield the map's grass
// does not describe well. RGIA has none yet: FIELD is an empty box and loadField gives nothing, so the map paints its
// grass from OpenStreetMap alone. (Tiny BLR painted the ground before Bengaluru's Terminal 2 here.)

/** The patch's box in map metres: west, south, east, north. Empty, so nothing is drawn. */
export const FIELD = [0, 0, 0, 0]

/** The painted patch as a canvas, or undefined where there is none. */
export async function loadField() {
	return undefined
}

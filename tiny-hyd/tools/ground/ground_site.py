# The airport's settings for the ground tools, read from public/shared/site.js (the one place they are kept), and what
# follows from them: the map's origin, the ground pictures' extent in map metres, the Sentinel-2 scene to use by
# default, where a scene's files are, the ESA WorldCover tile and the canopy-height tiles that hold the map.
import math, os, re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
_js = open(os.path.join(ROOT, 'public/shared/site.js'), encoding='utf8').read()


def _num(key):
	m = re.search(key + r':\s*(-?[\d.]+)', _js)
	return float(m.group(1))


def _pair(key):
	m = re.search(key + r':\s*\{\s*lat:\s*(-?[\d.]+),\s*lon:\s*(-?[\d.]+)\s*\}', _js)
	return float(m.group(1)), float(m.group(2))


SLUG = re.search(r"slug:\s*'([^']+)'", _js).group(1)
ORIGIN = _pair('origin')  # (lat, lon), as public/shared/geo.js
BBOX = [float(v) for v in re.search(r'bbox:\s*\[([^\]]+)\]', _js).group(1).split(',')]  # west, south, east, north

KY = 6378137 * math.pi / 180
KX = KY * math.cos(ORIGIN[0] * math.pi / 180)
MARGIN_M = 1500  # round the OpenStreetMap box, as far as public/props.js places trees, rounded out to 100 m


def _xy(lat, lon):
	return (lon - ORIGIN[1]) * KX, (lat - ORIGIN[0]) * KY


_x0, _y0 = _xy(BBOX[1], BBOX[0])
_x1, _y1 = _xy(BBOX[3], BBOX[2])
# Map metres: x0, y0, x1, y1, the box with MARGIN_M round it, on a 100 m grid so that 10 m pixels fit exactly.
EXTENT = (int(math.floor((_x0 - MARGIN_M) / 100) * 100), int(math.floor((_y0 - MARGIN_M) / 100) * 100), int(math.ceil((_x1 + MARGIN_M) / 100) * 100), int(math.ceil((_y1 + MARGIN_M) / 100) * 100))

# A cloud-free dry-season Sentinel-2 L2A scene over the field (13 Mar 2026, 0.002 % cloud, MGRS tile 44QKE).
SCENE = 'S2B_T44QKE_20260313T052208_L2A'


def scene_url(scene, band='TCI'):
	# Element 84's copy of Sentinel-2 L2A (collection 1) on AWS: .../<zone>/<band letter>/<square>/<year>/<month>/<id>/.
	tile = scene.split('_')[1][1:]
	zone, letter, square = tile[:2].lstrip('0'), tile[2], tile[3:]
	date = scene.split('_')[2]
	return f'https://e84-earth-search-sentinel-data.s3.us-west-2.amazonaws.com/sentinel-2-c1-l2a/{zone}/{letter}/{square}/{date[:4]}/{int(date[4:6])}/{scene}/{band}.tif'


def worldcover_url():
	# ESA WorldCover 2021 v200 comes in 3° tiles named by their south-west corner.
	lat = int(math.floor(ORIGIN[0] / 3) * 3)
	lon = int(math.floor(ORIGIN[1] / 3) * 3)
	ns = f'N{lat:02d}' if lat >= 0 else f'S{-lat:02d}'
	ew = f'E{lon:03d}' if lon >= 0 else f'W{-lon:03d}'
	return f'https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_{ns}{ew}_Map.tif'


def quadkeys(level=9):
	# The Web Mercator quadkeys at `level` (Meta and WRI's canopy-height tiles) under the map's extent.
	def tile(lat, lon):
		n = 2 ** level
		x = int((lon + 180) / 360 * n)
		s = math.sin(lat * math.pi / 180)
		y = int((0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n)
		return x, y

	def key(x, y):
		q = ''
		for i in range(level, 0, -1):
			m = 1 << (i - 1)
			q += str((1 if x & m else 0) + (2 if y & m else 0))
		return q

	lat0, lon0 = ORIGIN[0] + EXTENT[1] / KY, ORIGIN[1] + EXTENT[0] / KX
	lat1, lon1 = ORIGIN[0] + EXTENT[3] / KY, ORIGIN[1] + EXTENT[2] / KX
	xa, ya = tile(lat1, lon0)
	xb, yb = tile(lat0, lon1)
	return [key(x, y) for x in range(xa, xb + 1) for y in range(ya, yb + 1)]


if __name__ == '__main__':
	print(SLUG, ORIGIN, EXTENT, SCENE, scene_url(SCENE), worldcover_url(), quadkeys())

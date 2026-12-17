# The ground round the airport as far as the model reaches (site.js `area`, 20 km round the fence), from the same open
# Sentinel-2 scene as sentinel.py (Copernicus Sentinel data, free and open; credit "Contains modified Copernicus
# Sentinel data 2026"), at 25 m a pixel: the true colour of the land, graded as sentinel.py grades it, onto the map's own
# frame (metres east and north of geo.js's ORIGIN, north up). public/basemap.js paints it under sentinel.png, so that the
# model sits in the real country round it instead of in clouds. Writes public/ground/region.webp and region.json.
#
# usage: python3 tools/ground/region.py [scene id]   (rasterio, pillow, numpy)
import json, math, sys
import numpy as np
import rasterio
from rasterio.warp import transform
from PIL import Image, ImageFilter
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # this folder's ground_site.py, also under python3 -I
import ground_site

SCENE = sys.argv[1] if len(sys.argv) > 1 else ground_site.SCENE
# The 30 km round RGIA reaches past tile 44QKE to the south and west: the neighbouring tiles of the same pass (13 Mar
# 2026, all under 0.002 % cloud), so that the colours match. Each fills what the ones before it did not.
SCENES = [SCENE] + [s for s in ('S2B_T44QKD_20260313T052208_L2A', 'S2B_T43QHV_20260313T052208_L2A', 'S2B_T43QHU_20260313T052208_L2A') if s != SCENE]
ORIGIN = ground_site.ORIGIN
# Map metres: x0, y0, x1, y1. The airfield and 20 km round it, with room for the view's corners turned.
REACH_M = 30_000
EXTENT = (-REACH_M, -REACH_M, REACH_M, REACH_M)
M_PER_PX = 25
# Beyond the scene's edge: a dry Deccan ground colour, not black.
FILL = (178, 160, 128)

KY = 6378137 * math.pi / 180
KX = KY * math.cos(ORIGIN[0] * math.pi / 180)
x0, y0, x1, y1 = EXTENT


def sample(m_per_px, step):
	"""The extent's true colour at `m_per_px`, graded as sentinel.py grades it, read at 1/`step` of full resolution."""
	w, h = (x1 - x0) // m_per_px, (y1 - y0) // m_per_px
	gx = x0 + (np.arange(w) + 0.5) * m_per_px
	gy = y1 - (np.arange(h) + 0.5) * m_per_px
	X, Y = np.meshgrid(gx, gy)
	lat = ORIGIN[0] + Y / KY
	lon = ORIGIN[1] + X / KX
	rgb = np.zeros((h, w, 3), np.uint8)
	empty = np.ones((h, w), bool)
	for scene in SCENES:
		if not empty.any():
			break
		url = '/vsicurl/' + ground_site.scene_url(scene)
		with rasterio.Env(AWS_NO_SIGN_REQUEST='YES', GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR'):
			with rasterio.open(url) as src:
				ux, uy = transform('EPSG:4326', src.crs, lon.ravel().tolist(), lat.ravel().tolist())
				ux, uy = np.array(ux).reshape(h, w), np.array(uy).reshape(h, w)
				cols, rows = ~src.transform * (ux, uy)
				inside = (rows >= 0) & (rows < src.height) & (cols >= 0) & (cols < src.width) & empty
				if not inside.any():
					continue
				r0, r1 = max(0, int(rows[inside].min()) - 2), min(src.height, int(rows[inside].max()) + 3)
				c0, c1 = max(0, int(cols[inside].min()) - 2), min(src.width, int(cols[inside].max()) + 3)
				shape = (3, max(1, (r1 - r0) // step), max(1, (c1 - c0) // step))
				block = src.read(window=((r0, r1), (c0, c1)), out_shape=shape)
		ri = np.clip(np.round((rows - r0) * shape[1] / (r1 - r0)).astype(int), 0, shape[1] - 1)
		ci = np.clip(np.round((cols - c0) * shape[2] / (c1 - c0)).astype(int), 0, shape[2] - 1)
		got = block[:, ri, ci].transpose(1, 2, 0)
		del block
		use = inside & (got.sum(axis=2) > 0)
		rgb[use] = got[use]
		empty &= ~use
		print(scene, m_per_px, 'm:', f'{100 * use.mean():.1f}%')
	lut = (np.clip((np.arange(256) / 255) ** 0.8 * 1.08, 0, 1) * 255).astype(np.uint8)
	rgb = lut[rgb]
	rgb[empty] = FILL
	return rgb, empty


rgb, empty = sample(M_PER_PX, 2)
img = Image.fromarray(rgb).filter(ImageFilter.MedianFilter(3))
img.save('public/ground/region.webp', quality=82, method=6)
print(img.size, f'{100 * empty.mean():.1f}% beyond every scene')

# Close up, the same country as tiles (public/ground/region/i_j.webp), from Sentinel-2's full 10 m: enlarged, smoothed
# and flattened into TILE_COLOURS flat colours as sentinel.py draws the near picture (one palette for every tile, so
# that they meet without seams), 5 m a pixel. The page loads only the tiles in view, once close enough to need them.
TILE_M = 7500
TILE_UP = 2
TILE_COLOURS = 28
PAD = 8
fine, _ = sample(10, 1)
palette = Image.fromarray(fine[::4, ::4]).quantize(colors=TILE_COLOURS, method=Image.Quantize.MEDIANCUT, kmeans=3, dither=Image.Dither.NONE)
_os.makedirs('public/ground/region', exist_ok=True)
n = (x1 - x0) // TILE_M
px = TILE_M // 10
for j in range(n):  # rows of tiles, from the south
	for i in range(n):  # columns, from the west
		r_top = (n - 1 - j) * px  # the picture's rows run north to south
		c_left = i * px
		ra, rb = max(0, r_top - PAD), min(fine.shape[0], r_top + px + PAD)
		ca, cb = max(0, c_left - PAD), min(fine.shape[1], c_left + px + PAD)
		part = Image.fromarray(fine[ra:rb, ca:cb])
		big = part.resize((part.width * TILE_UP, part.height * TILE_UP), Image.BICUBIC).filter(ImageFilter.MedianFilter(5))
		flat = big.quantize(palette=palette, dither=Image.Dither.NONE).convert('RGB').filter(ImageFilter.ModeFilter(5))
		top, left = (r_top - ra) * TILE_UP, (c_left - ca) * TILE_UP
		flat = flat.crop((left, top, left + px * TILE_UP, top + px * TILE_UP))
		flat.save(f'public/ground/region/{i}_{j}.webp', lossless=True, method=4)
json.dump({'scene': SCENES, 'credit': 'Contains modified Copernicus Sentinel data 2026', 'extent': EXTENT, 'mPerPx': M_PER_PX, 'tiles': {'size': TILE_M, 'n': n, 'mPerPx': 10 / TILE_UP}}, open('public/ground/region.json', 'w'))
print('tiles', n, 'x', n, 'of', TILE_M, 'm')

"""App icons as PNG, drawn from the same shapes as the logo in build.py (MARK), with no outside libraries.
A tiny rasteriser: the shapes are black rounded square, white strokes and orange strokes, sampled 3x3 per pixel."""
import math
import struct
import zlib

N = 3


def _bezier(p0, p1, p2, p3, steps=16):
    out = []
    for i in range(steps + 1):
        t = i / steps
        a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


# Same coordinates as MARK (a 26 x 26 box): two white bars and the rupee hook, then the orange down arrow.
WHITE = [[(6.5, 6.5), (16, 6.5)], [(6.5, 10.5), (16, 10.5)],
         _bezier((9.3, 6.5), (14, 6.5), (14, 14.5), (9.3, 14.5)) + [(7, 14.5), (13.6, 20.5)]]
ORANGE = [[(19.6, 11.5), (19.6, 19.5)], [(17, 17.4), (19.6, 20), (22.2, 17.4)]]
WIDTH = {"white": 1.8, "orange": 2.0}


def _stroke(grid, size, polys, width, colour, k, ox, oy):
    r = width * k / 2
    for pts in polys:
        P = [(ox + x * k, oy + y * k) for x, y in pts]
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            dx, dy = x1 - x0, y1 - y0
            L2 = dx * dx + dy * dy or 1.0
            xa, xb = int(max(0, min(x0, x1) - r)), int(min(size - 1, max(x0, x1) + r + 1))
            ya, yb = int(max(0, min(y0, y1) - r)), int(min(size - 1, max(y0, y1) + r + 1))
            for y in range(ya, yb + 1):
                row = grid[y]
                for x in range(xa, xb + 1):
                    px, py = x + .5, y + .5
                    t = max(0.0, min(1.0, ((px - x0) * dx + (py - y0) * dy) / L2))
                    qx, qy = x0 + t * dx - px, y0 + t * dy - py
                    if qx * qx + qy * qy <= r * r:
                        row[x] = colour


def png(px, maskable=False):
    """Square RGBA PNG bytes, px wide. maskable: the black square fills the whole icon and the mark sits in its middle 70%."""
    S = px * N
    grid = [bytearray(S) for _ in range(S)]  # 0 clear, 1 black, 2 white, 3 orange
    if maskable:
        for row in grid:
            row[:] = b"\x01" * S
        k, o = S * 0.7 / 26, S * 0.15
    else:
        k, o = S / 26.0, 0.0
        rr = 5 * k
        for y in range(S):
            row = grid[y]
            cy = min(max(y + .5, rr), S - rr)
            for x in range(S):
                cx = min(max(x + .5, rr), S - rr)
                if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= rr * rr:
                    row[x] = 1
    _stroke(grid, S, WHITE, WIDTH["white"], 2, k, o, o)
    _stroke(grid, S, ORANGE, WIDTH["orange"], 3, k, o, o)
    rgb = {1: (0, 0, 0), 2: (255, 255, 255), 3: (255, 74, 0)}
    raw = bytearray()
    for y in range(px):
        raw.append(0)
        rows = grid[y * N:(y + 1) * N]
        for x in range(px):
            r = g = b = a = 0
            for row in rows:
                for c in row[x * N:(x + 1) * N]:
                    if c:
                        cr, cg, cb = rgb[c]
                        r += cr; g += cg; b += cb; a += 1
            if a:
                raw += bytes((r // a, g // a, b // a, round(255 * a / (N * N))))
            else:
                raw += b"\0\0\0\0"

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", px, px, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))

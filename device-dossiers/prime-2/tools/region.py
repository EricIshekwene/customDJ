"""Render a region of the clean top drawing in panel mm with a labelled 10 mm grid (for reading controls by eye).

usage: python3 -I tools/region.py <clean10.png> <x0_mm> <y0_mm> <x1_mm> <y1_mm> <out.png> [scale=1.0] [grid=10] [shapes.json]
clean10.png comes from clean_render.py (10 px/mm, pixel 0,0 = panel -5,-45 mm). With shapes.json, circle centres are
marked red and rectangle outlines blue."""
import sys, json, math
from PIL import Image, ImageDraw
src, x0, y0, x1, y1, out = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
sc = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0; g = float(sys.argv[8]) if len(sys.argv) > 8 else 10.0
S = 10.0 * sc; OX, OY = -5.0, -45.0
im = Image.open(src).convert('RGB').crop((round((x0 - OX) * 10), round((y0 - OY) * 10), round((x1 - OX) * 10), round((y1 - OY) * 10)))
if sc != 1: im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
dr = ImageDraw.Draw(im, 'RGBA'); P = lambda x, y: ((x - x0) * S, (y - y0) * S)
v = math.ceil(x0 / g) * g
while v <= x1: a = P(v, y0); dr.line([a, (a[0], im.height)], fill=(0, 140, 255, 80) if v % (5 * g) else (0, 90, 255, 160)); dr.text((a[0] + 2, 2), f'{v:g}', fill=(0, 90, 255, 255)); v += g
v = math.ceil(y0 / g) * g
while v <= y1: a = P(x0, v); dr.line([a, (im.width, a[1])], fill=(0, 140, 255, 80) if v % (5 * g) else (0, 90, 255, 160)); dr.text((2, a[1] + 2), f'{v:g}', fill=(0, 90, 255, 255)); v += g
if len(sys.argv) > 9:
    s = json.load(open(sys.argv[9]))
    for c in s['circles']:
        if x0 <= c['x'] <= x1 and y0 <= c['y'] <= y1: cx, cy = P(c['x'], c['y']); dr.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 0, 0, 200))
im.save(out); print(out, im.size)

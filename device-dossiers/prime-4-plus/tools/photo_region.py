"""Crop a region of an orthographic top image by panel mm, with a 10 mm grid (to compare with region.py).

usage: python3 -I photo_region.py <image> <px_per_mm_x>,<px_per_mm_y> <origin_x_px>,<origin_y_px> <x0> <y0> <x1> <y1> <out.png> [px_per_mm_out=7] [shapes.json]
origin = image px of panel (0, 0) (rear-left corner of the top face)."""
import sys, json, math
from PIL import Image, ImageDraw
img, kk, oo = sys.argv[1], sys.argv[2], sys.argv[3]
kx, ky = map(float, kk.split(',')); ox, oy = map(float, oo.split(','))
x0, y0, x1, y1 = map(float, sys.argv[4:8]); out = sys.argv[8]; S = float(sys.argv[9]) if len(sys.argv) > 9 else 7.0
im = Image.open(img).convert('RGB')
c = im.crop((round(ox + x0 * kx), round(oy + y0 * ky), round(ox + x1 * kx), round(oy + y1 * ky))).resize((round((x1 - x0) * S), round((y1 - y0) * S)), Image.LANCZOS)
dr = ImageDraw.Draw(c, 'RGBA'); P = lambda x, y: ((x - x0) * S, (y - y0) * S)
for gx in range(int(math.ceil(x0 / 10)) * 10, int(x1) + 1, 10):
    a = P(gx, y0); dr.line([a, (a[0], c.height)], fill=(0, 200, 255, 90) if gx % 50 else (0, 120, 255, 170), width=1); dr.text((a[0] + 2, 2), str(gx), fill=(0, 220, 255, 255))
for gy in range(int(math.ceil(y0 / 10)) * 10, int(y1) + 1, 10):
    a = P(x0, gy); dr.line([a, (c.width, a[1])], fill=(0, 200, 255, 90) if gy % 50 else (0, 120, 255, 170), width=1); dr.text((2, a[1] + 2), str(gy), fill=(0, 220, 255, 255))
if len(sys.argv) > 10:
    s = json.load(open(sys.argv[10]))
    for q in s['circles']:
        if x0 <= q['x'] <= x1 and y0 <= q['y'] <= y1: cx, cy = P(q['x'], q['y']); r = q['dia'] / 2 * S; dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 0, 255, 160))
    for r in s['rects']:
        if x0 <= r['x'] <= x1 and y0 <= r['y'] <= y1 and r['w'] > 2 and r['d'] > 2:
            a = P(r['x'] - r['w'] / 2, r['y'] - r['d'] / 2); b = P(r['x'] + r['w'] / 2, r['y'] + r['d'] / 2); dr.rectangle([a, b], outline=(255, 0, 255, 140))
c.save(out); print(out, c.size)

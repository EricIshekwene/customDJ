"""Crop a straight-on face image (front, rear or end) by mm, with a 10 mm grid: u along the face from the viewer's
left, z up from the desk.

usage: python3 -I face_region.py <image> <px_per_mm> <u0_px>,<desk_px> <u0> <z0> <u1> <z1> <out.png> [px_per_mm_out=8]
<u0_px> = image x of u = 0 (the unit's left edge as seen), <desk_px> = image y of the desk (bottom of the feet)."""
import sys, math
from PIL import Image, ImageDraw
img, k = sys.argv[1], float(sys.argv[2]); ox, dz = map(float, sys.argv[3].split(','))
u0, z0, u1, z1 = map(float, sys.argv[4:8]); out = sys.argv[8]; S = float(sys.argv[9]) if len(sys.argv) > 9 else 8.0
im = Image.open(img).convert('RGB')
c = im.crop((round(ox + u0 * k), round(dz - z1 * k), round(ox + u1 * k), round(dz - z0 * k))).resize((round((u1 - u0) * S), round((z1 - z0) * S)), Image.LANCZOS)
dr = ImageDraw.Draw(c, 'RGBA'); P = lambda u, z: ((u - u0) * S, (z1 - z) * S)
for gu in range(int(math.ceil(u0 / 10)) * 10, int(u1) + 1, 10):
    a = P(gu, z1); dr.line([a, (a[0], c.height)], fill=(0, 200, 255, 110) if gu % 50 else (255, 80, 0, 170), width=1); dr.text((a[0] + 2, 2), str(gu), fill=(255, 220, 0, 255))
for gz in range(int(math.ceil(z0 / 10)) * 10, int(z1) + 1, 10):
    a = P(u0, gz); dr.line([a, (c.width, a[1])], fill=(0, 200, 255, 110) if gz % 50 else (255, 80, 0, 170), width=1); dr.text((2, a[1] + 2), str(gz), fill=(255, 220, 0, 255))
c.save(out); print(out, c.size)

"""Front or rear render crop with a mm grid scaled by the body width on the face plane: frontgrid.py img x0px x1px zbottom_px u0 u1 z0 z1 zoom out [step]"""
import sys, math
from PIL import Image, ImageDraw
f = sys.argv[1]; bx0, bx1, zb = map(float, sys.argv[2:5]); u0, u1, z0, z1, zoom = map(float, sys.argv[5:10]); out = sys.argv[10]; step = float(sys.argv[11]) if len(sys.argv) > 11 else 5
K = (bx1 - bx0) / 542.0; im = Image.open(f).convert('RGB')
X = lambda u: bx0 + u * K; Y = lambda z: zb - z * K
c = im.crop((int(X(u0)), int(Y(z1)), int(X(u1)), int(Y(z0)))); c = c.resize((int(c.width * zoom), int(c.height * zoom)), Image.LANCZOS)
M = 30; S = Image.new('RGB', (c.width + M, c.height + M), 'white'); S.paste(c, (M, M)); dr = ImageDraw.Draw(S)
P = lambda u, z: (M + (X(u) - int(X(u0))) * zoom, M + (Y(z) - int(Y(z1))) * zoom)
v = math.ceil(u0 / step) * step
while v <= u1:
    a, b = P(v, z0), P(v, z1); dr.line([a, b], fill=(255, 0, 255) if v % (2 * step) == 0 else (0, 140, 255)); dr.text((a[0] - 8, 2), f'{v:g}', fill='black'); v += step
v = math.ceil(z0 / step) * step
while v <= z1:
    a, b = P(u0, v), P(u1, v); dr.line([a, b], fill=(255, 0, 255) if v % (2 * step) == 0 else (0, 140, 255)); dr.text((1, a[1] - 5), f'{v:g}', fill='black'); v += step
S.save(out); print(S.size, 'px/mm', K)

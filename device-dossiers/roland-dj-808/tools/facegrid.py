"""Grid view of a front/rear elevation render in mm.
usage: python3 -I facegrid.py <img> <out.jpg> px_x0 px_desk scale x0 x1 z0 z1 [zoom] [step]
x = (px - px_x0)/scale (distance from the viewer's left), z = (px_desk - py)/scale (up from the desk)."""
import sys, math
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB')
px0, pd, s = map(float, a[2:5]); x0, x1, z0, z1 = map(float, a[5:9])
zm = float(a[9]) if len(a) > 9 else 2.0; st = float(a[10]) if len(a) > 10 else 10.0
c = im.crop((int(px0 + x0 * s), int(pd - z1 * s), int(px0 + x1 * s), int(pd - z0 * s)))
c = c.resize((int(c.width * zm), int(c.height * zm)), Image.LANCZOS); d = ImageDraw.Draw(c); k = s * zm
gx = math.ceil(x0 / (st / 2)) * st / 2
while gx < x1:
    X = (gx - x0) * k; major = abs(gx / st - round(gx / st)) < 1e-6
    d.line([(X, 0), (X, c.height)], fill=(255, 0, 255) if major else (0, 200, 255), width=1)
    if major: d.text((X + 2, 2), '%g' % gx, fill=(255, 255, 0))
    gx += st / 2
gz = math.ceil(z0 / (st / 2)) * st / 2
while gz < z1:
    Y = (z1 - gz) * k; major = abs(gz / st - round(gz / st)) < 1e-6
    d.line([(0, Y), (c.width, Y)], fill=(255, 0, 255) if major else (0, 200, 255), width=1)
    if major: d.text((2, Y + 2), '%g' % gz, fill=(255, 255, 0))
    gz += st / 2
c.save(a[1], quality=90)

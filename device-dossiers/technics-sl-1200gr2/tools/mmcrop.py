"""(adapted from the sl-1200mk7 helper) Crop a top image by panel mm with a labelled mm grid: python3 -I mmcrop.py <img> ox oy px_per_mm x0 y0 x1 y1 out.png [grid_mm] [zoom] [gain]
ox,oy = image px of the rear-left corner of the top face."""
import sys, numpy as np
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); ox, oy, k, x0, y0, x1, y1 = map(float, a[1:8]); out = a[8]
g = float(a[9]) if len(a) > 9 else 10; z = float(a[10]) if len(a) > 10 else 2; gain = float(a[11]) if len(a) > 11 else 1
c = im.crop((int(ox + x0 * k), int(oy + y0 * k), int(ox + x1 * k), int(oy + y1 * k)))
if gain != 1: c = Image.fromarray(np.clip(np.asarray(c).astype(float) * gain, 0, 255).astype(np.uint8))
c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS); d = ImageDraw.Draw(c)
P = lambda x, y: ((ox + x * k - int(ox + x0 * k)) * z, (oy + y * k - int(oy + y0 * k)) * z)
import math
xs = np.arange(math.ceil(x0 / g) * g, x1 + 1e-6, g); ys = np.arange(math.ceil(y0 / g) * g, y1 + 1e-6, g)
for x in xs:
    d.line([P(x, y0), P(x, y1)], fill=(0, 160, 255) if round(x) % 50 else (255, 60, 60), width=1); d.text((P(x, y0)[0] + 2, 2), f'{x:g}', fill=(255, 255, 0))
for y in ys:
    d.line([P(x0, y), P(x1, y)], fill=(0, 160, 255) if round(y) % 50 else (255, 60, 60), width=1); d.text((2, P(x0, y)[1] + 2), f'{y:g}', fill=(255, 255, 0))
c.save(out); print(out, c.size)

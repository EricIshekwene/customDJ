"""Blend the callout-free manual drawing (p.6) over the maker's orthographic top render, each scaled to mm, to check that
the drawing is to scale and to read controls the drawing leaves out (fader caps).

usage: python3 -I blend_drawing_render.py <manual.pdf> <render.jpg> <out.jpg> [px_per_mm]
Render frame (measured on zzounds X1850_Ortho_Media): body x 1.5..2409 px, y 104.5..3456 px."""
import sys
import numpy as np
import pymupdf as fitz
from PIL import Image

X0, Y0, X1 = 98.392, 88.859, 298.041
S = 310.9 / (X1 - X0); W, D = 310.9, 278.823 * S
pdf, ren, out = sys.argv[1:4]; k = float(sys.argv[4]) if len(sys.argv) > 4 else 6.0
# drawing at k px/mm, clipped to the body
pg = fitz.open(pdf)[5]
z = k * S
pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(X0, Y0, X1, Y0 + D / S), alpha=False)
dr = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
r = Image.open(ren).convert('RGB')
rx0, rx1, ry0, ry1 = 1.5, 2409.0, 104.5, 3456.0
r = r.crop((round(rx0), round(ry0), round(rx1), round(ry1))).resize(dr.size, Image.LANCZOS)
a = np.asarray(dr).astype(float); b = np.asarray(r).astype(float)
# drawing lines in red over the render
m = (a.mean(2) < 140)[..., None]
o = np.where(m, np.array([255, 40, 40.0]), b * 0.85 + 30)
Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(out, quality=90)
print(out, dr.size)

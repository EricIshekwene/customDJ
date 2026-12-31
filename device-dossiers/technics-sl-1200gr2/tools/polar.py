"""(adapted from the sl-1200mk7 helper) Unwrap a ring of a top image to a polar strip: python3 -I polar.py <img> cx cy px_per_mm r0_mm r1_mm a0 a1 out.png [px_per_deg] [px_per_mm_out]"""
import sys, math, numpy as np
from PIL import Image
a = sys.argv[1:]; im = np.asarray(Image.open(a[0]).convert('RGB')).astype(float)
cx, cy, k, r0, r1, a0, a1 = map(float, a[1:8]); out = a[8]; ppd = float(a[9]) if len(a) > 9 else 10; ppm = float(a[10]) if len(a) > 10 else 8
ts = np.arange(a0, a1, 1 / ppd); rs = np.arange(r1, r0, -1 / ppm)
T, R = np.meshgrid(np.radians(ts), rs); X = cx + R * k * np.cos(T); Y = cy + R * k * np.sin(T)
x0 = np.clip(X.astype(int), 0, im.shape[1] - 2); y0 = np.clip(Y.astype(int), 0, im.shape[0] - 2); fx = (X - x0)[..., None]; fy = (Y - y0)[..., None]
v = im[y0, x0] * (1 - fx) * (1 - fy) + im[y0, x0 + 1] * fx * (1 - fy) + im[y0 + 1, x0] * (1 - fx) * fy + im[y0 + 1, x0 + 1] * fx * fy
Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)).save(out); print(out, v.shape)

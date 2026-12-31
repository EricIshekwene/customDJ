"""Warp a top image into panel mm space (homography from the four top-face corners).
usage: python3 -I rectify.py <img> <out.png> <W_mm> <D_mm> <px_per_mm> RLx,RLy RRx,RRy FRx,FRy FLx,FLy [--pad mm]
Output pixel (u, v) = panel mm (u/k - pad, v/k - pad)."""
import sys
import numpy as np, cv2
from PIL import Image
a = sys.argv[1:]; src, out = a[0], a[1]; W, D, k = float(a[2]), float(a[3]), float(a[4]); C = [list(map(float, s.split(','))) for s in a[5:9]]
pad = float(a[a.index('--pad') + 1]) if '--pad' in a else 0.0
im = Image.open(src)
if im.mode != 'RGB':
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im.convert('RGBA')); im = bg.convert('RGB')
img = np.array(im)[:, :, ::-1]
dst = np.float32([[pad * k, pad * k], [(W + pad) * k, pad * k], [(W + pad) * k, (D + pad) * k], [pad * k, (D + pad) * k]])
H = cv2.getPerspectiveTransform(np.float32(C), dst)
o = cv2.warpPerspective(img, H, (int(round((W + 2 * pad) * k)), int(round((D + 2 * pad) * k))), flags=cv2.INTER_LANCZOS4, borderValue=(255, 255, 255))
cv2.imwrite(out, o); print('wrote', out, o.shape[1], 'x', o.shape[0])

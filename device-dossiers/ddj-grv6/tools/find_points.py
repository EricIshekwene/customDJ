"""Find round controls on a straight-on top image near their predicted place (Hough circles), for the camera fits.
usage: python3 -I find_points.py <dossier.json> <image> <out points.json> k ox oy [ids...]
k = px per mm, (ox, oy) = predicted px of the top face rear-left corner. Writes the solve_camera / ortho_fit point list."""
import sys, json
import numpy as np, cv2
from PIL import Image
d = json.load(open(sys.argv[1])); img = sys.argv[2]; out = sys.argv[3]; k, ox, oy = map(float, sys.argv[4:7]); ids = sys.argv[7:]
im = Image.open(img).convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); g = np.array(Image.alpha_composite(bg, im).convert('L'))
C = {c['id']: c for c in d['top_panel']['controls']}; pts = []
for i in ids:
    c = C[i]; px, py = ox + c['x'] * k, oy + c['y'] * k; r = (c.get('dia') or 10) / 2 * k; win = int(max(r * 0.6, 12))
    x0, y0 = int(px - r - win), int(py - r - win); crop = g[y0:int(py + r + win), x0:int(px + r + win)]
    cs = cv2.HoughCircles(cv2.GaussianBlur(crop, (5, 5), 1.5), cv2.HOUGH_GRADIENT, dp=1, minDist=4, param1=80, param2=18, minRadius=int(r * 0.8), maxRadius=int(r * 1.2))
    if cs is None: print('not found', i); continue
    best = min(cs[0], key=lambda q: (q[0] + x0 - px) ** 2 + (q[1] + y0 - py) ** 2)
    fx, fy = float(best[0] + x0), float(best[1] + y0)
    print('%-28s pred %7.1f %7.1f  found %7.1f %7.1f  r %5.1f (exp %5.1f)  d %4.1f' % (i, px, py, fx, fy, best[2], r, ((fx - px) ** 2 + (fy - py) ** 2) ** 0.5))
    pts.append({'id': i, 'px': [round(fx, 1), round(fy, 1)]})
json.dump({'image': img, 'size': list(im.size), 'points': pts}, open(out, 'w'), indent=1)

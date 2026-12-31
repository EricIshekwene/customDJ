"""Contact sheet: crops around predicted image points (from a solved camera) to read the true positions.
usage: python3 -I sheet.py <cam.json> <out.png> <half_px> <zoom> name:x,y,z [name:x,y,z ...]
Each tile is centred on the predicted point (red cross); grid lines every 5 source px, labelled offsets every 25 px."""
import sys, json
import numpy as np, cv2
from PIL import Image, ImageDraw
c = json.load(open(sys.argv[1])); out = sys.argv[2]; hp = int(sys.argv[3]); z = float(sys.argv[4])
w, h = c['size']; Kc = np.array([[c['f'], 0, c.get('cx', w / 2)], [0, c['f'], c.get('cy', h / 2)], [0, 0, 1]]); W, D = c['W'], c['D']
im = Image.open(c['image']).convert('RGB'); tiles = []
for s in sys.argv[5:]:
    name, xyz = s.split(':'); x, y, zz = map(float, xyz.split(','))
    pr, _ = cv2.projectPoints(np.array([[x - W / 2, zz, y - D / 2]]), np.array(c['rvec']), np.array(c['tvec']), Kc, None); u, v = pr.ravel()
    t = im.crop((int(u) - hp, int(v) - hp, int(u) + hp, int(v) + hp)).resize((int(2 * hp * z), int(2 * hp * z)), Image.LANCZOS); dr = ImageDraw.Draw(t)
    for k in range(-hp, hp + 1, 5):
        col = (0, 200, 200) if k % 25 == 0 else (0, 90, 90); P = (k + hp) * z
        dr.line([(P, 0), (P, t.size[1])], fill=col); dr.line([(0, P), (t.size[0], P)], fill=col)
    m = hp * z; dr.line([(m - 8, m), (m + 8, m)], fill=(255, 0, 0), width=2); dr.line([(m, m - 8), (m, m + 8)], fill=(255, 0, 0), width=2)
    dr.rectangle([0, 0, 260, 14], fill=(0, 0, 0)); dr.text((3, 2), f'{name} pred {u:.0f},{v:.0f}', fill=(255, 255, 0)); tiles.append(t)
n = len(tiles); cols = min(4, n); rows = (n + cols - 1) // cols; S = tiles[0].size[0]
sheet = Image.new('RGB', (cols * (S + 6), rows * (S + 6)), (40, 40, 40))
for i, t in enumerate(tiles): sheet.paste(t, ((i % cols) * (S + 6), (i // cols) * (S + 6)))
sheet.save(out); print(out, sheet.size)

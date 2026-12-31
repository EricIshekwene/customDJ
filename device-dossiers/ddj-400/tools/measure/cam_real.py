"""Points for a real photo: hand guesses (read off the image), then each control is re-centred on its blob
(bright keys, grey pads, grey CUE frames, chrome bezel of CUE / PLAY) inside a window round the guess.
usage: cam_real.py <dossier.json> <image> <out points.json>"""
import sys, json
import numpy as np
from PIL import Image
dossier, img, out = sys.argv[1:4]
a = np.asarray(Image.open(img).convert('RGB')).astype(int); V = a.max(2); S = V - a.min(2)
G = {'deck_left.loop_in': (149, 145, 'bright', 22), 'deck_left.loop_out': (232, 145, 'bright', 22), 'deck_right.loop_in': (1159, 150, 'bright', 22),
     'deck_right.loop_out': (1239, 150, 'bright', 22), 'mixer.fx_on': (1035, 686, 'bright', 22),
     'mixer.cue_1': (787, 557, 'frame', 26), 'mixer.cue_2': (918, 557, 'frame', 26), 'mixer.master_cue': (1027, 254, 'frame', 26),
     'deck_left.cue': (119, 710, 'ring', 46), 'deck_left.play': (114, 800, 'ring', 46), 'deck_right.cue': (1175, 712, 'ring', 46), 'deck_right.play': (1172, 802, 'ring', 46)}
for s, ys, xs in (('deck_left', (745, 822), ((213, 287, 360, 433), (212, 287, 361, 435))), ('deck_right', (750, 828), ((1268, 1343, 1415, 1489), (1268, 1343, 1417, 1492)))):
    for r in range(2):
        for k in range(4): G[f'{s}.pad{r * 4 + k + 1}'] = (xs[r][k], ys[r], 'pad', 40)
pts = []
for cid, (gx, gy, kind, rad) in G.items():
    y0, y1, x0, x1 = gy - rad, gy + rad, gx - rad, gx + rad; v = V[y0:y1, x0:x1]; s = S[y0:y1, x0:x1]
    if kind == 'pad':  # bbox centre of the light hole-edge frame (encloses the lit pad sides), component through the window
        import cv2
        m = ((v > 140) & (s < 40)).astype(np.uint8); n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
        best = max(range(1, n), key=lambda i: st[i, 4] if (st[i, 0] <= rad <= st[i, 0] + st[i, 2] and st[i, 1] <= rad <= st[i, 1] + st[i, 3]) else -1)
        bx, by, bw, bh = st[best, :4]; cx, cy = x0 + bx + (bw - 1) / 2, y0 + by + (bh - 1) / 2
        pts.append({'id': cid, 'at': 'cap', 'px': [round(float(cx), 1), round(float(cy), 1)], 'guess': [gx, gy], 'bbox': [int(bw), int(bh)]}); continue
    if kind == 'bright': m = (v > 185) & (s < 60)
    elif kind == 'pad': m = (v > 75) & (v < 200) & (s < 30)
    elif kind == 'frame': m = (v > 95) & (s < 40)
    else: m = (v > 110) & (s < 40)
    yy, xx = np.nonzero(m)
    if len(xx) < 20: print('skip', cid, len(xx)); continue
    cx, cy = x0 + xx.mean(), y0 + yy.mean()
    pts.append({'id': cid, 'at': 'cap', 'px': [round(float(cx), 1), round(float(cy), 1)], 'guess': [gx, gy], 'n': int(len(xx))})
im = Image.open(img); json.dump({'image': img, 'size': [im.width, im.height], 'points': pts}, open(out, 'w'), indent=1); print(len(pts), 'points ->', out)

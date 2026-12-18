"""Find control centres in a maker render or photo by colour blobs, to feed ../../tools/solve_camera.py.
usage: cam_points.py <dossier.json> <image> <mode: top|angle|real> <out points.json>
top:   predicted px from the orthographic scale (6.224 px/mm, origin 0,32), each control snapped to the nearest blob centroid of its colour
angle: blobs assigned by hand from the blob list (sorted by position), see ASSIGN below
real:  rough hand guesses, a first solve, then each control re-centred on the bright / grey blob around its projection, solved again"""
import sys, json, math
import numpy as np, cv2
from PIL import Image
dossier, img, mode, out = sys.argv[1:5]
d = json.load(open(dossier)); C = {c['id']: c for c in d['top_panel']['controls']}
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
im = Image.open(img)
if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
a = np.asarray(im.convert('RGB')).astype(int); R, G, B = a[..., 0], a[..., 1], a[..., 2]; V = a.max(2); Sat = V - a.min(2)
def blobs(m, minpx=60):
    n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    return [(cen[i][0], cen[i][1], st[i, 4]) for i in range(1, n) if st[i, 4] >= minpx]
amber = blobs((R > 220) & (G > 140) & (G < 215) & (B < 120)); blue = blobs((B > 200) & (R < 120)); red = blobs((R > 170) & (G < 90) & (B < 90))
deck = ['deck_left', 'deck_right']
pads = [f'{s}.pad{i}' for s in deck for i in range(1, 9)]
modes = [f'{s}.mode_{m}' for s in deck for m in ('hot_cue', 'beat_loop', 'beat_jump', 'sampler')]
pts = []
def P(cid, px): pts.append({'id': cid, 'at': 'cap', 'px': [round(float(px[0]), 1), round(float(px[1]), 1)]})
if mode == 'top':
    k, ox, oy = 3000 / 482.0, 0.0, 32.0
    groups = [(amber, [f'{s}.{c}' for s in deck for c in ('loop_in', 'loop_out')] + ['mixer.cue_1', 'mixer.cue_2', 'mixer.master_cue']), (blue, ['mixer.fx_on']),
              (red, pads + modes + [f'{s}.beat_sync' for s in deck])]
    for bl, ids in groups:
        for cid in ids:
            c = C[cid]; px, py = ox + c['x'] * k, oy + c['y'] * k
            best = min(bl, key=lambda b: (b[0] - px) ** 2 + (b[1] - py) ** 2)
            if math.hypot(best[0] - px, best[1] - py) < 25: P(cid, best[:2])
elif mode == 'angle':
    ASSIGN = {'deck_left.loop_in': (916, 88), 'deck_left.loop_out': (1011, 121), 'deck_right.loop_in': (2224, 550), 'deck_right.loop_out': (2344, 592),
              'mixer.master_cue': (1929, 588), 'mixer.cue_1': (1284, 754), 'mixer.cue_2': (1468, 828), 'mixer.fx_on': (1502, 1022),
              'deck_left.beat_sync': (1387, 260), 'deck_right.beat_sync': (2820, 768)}
    L = [(455, 569), (542, 605), (631, 642), (722, 680)]; Rm = [(1859, 1154), (1973, 1201), (2090, 1250), (2208, 1299)]
    for i, m in enumerate(('hot_cue', 'beat_loop', 'beat_jump', 'sampler')): ASSIGN[f'deck_left.mode_{m}'] = L[i]; ASSIGN[f'deck_right.mode_{m}'] = Rm[i]
    LP = [(370, 641), (457, 679), (547, 717), (638, 756), (285, 707), (373, 746), (463, 785), (556, 825)]
    RP = [(1784, 1246), (1898, 1296), (2015, 1346), (2136, 1397), (1709, 1331), (1825, 1382), (1943, 1433), (2063, 1486)]
    for i in range(8): ASSIGN[f'deck_left.pad{i + 1}'] = LP[i]; ASSIGN[f'deck_right.pad{i + 1}'] = RP[i]
    for k in [k for k in ASSIGN if 'beat_sync' in k]: del ASSIGN[k]   # the legend splits the red face into pieces: no clean centre
    masks = {'amber': (R > 220) & (G > 140) & (G < 215) & (B < 120), 'blue': (B > 200) & (R < 120), 'red': (R > 170) & (G < 90) & (B < 90)}
    labs = {k: cv2.connectedComponentsWithStats(m.astype(np.uint8), 8) for k, m in masks.items()}
    for cid, g in ASSIGN.items():
        kind = 'blue' if 'fx_on' in cid else 'amber' if ('loop_' in cid or cid.startswith('mixer.') and 'cue' in cid) else 'red'
        n, lab, st, cen = labs[kind]; i = min(range(1, n), key=lambda i: (cen[i][0] - g[0]) ** 2 + (cen[i][1] - g[1]) ** 2)
        x0, y0, w, h = st[i, :4]; comp = (lab[y0:y0 + h, x0:x0 + w] == i).astype(np.uint8)
        pad = np.zeros((h + 2, w + 2), np.uint8); pad[1:-1, 1:-1] = comp; ff = pad.copy(); m2 = np.zeros((h + 4, w + 4), np.uint8)
        cv2.floodFill(ff, m2, (0, 0), 1); hole = (ff == 0)[1:-1, 1:-1]; filled = comp.astype(bool) | hole
        use = hole if ('pad' in cid and hole.sum() > 200) else filled   # pads: the dark top inside the lit ring; others: the filled outline
        yy, xx = np.nonzero(use); P(cid, (x0 + xx.mean(), y0 + yy.mean()))
json.dump({'image': img, 'size': [im.width, im.height], 'points': pts}, open(out, 'w'), indent=1)
print(mode, len(pts), 'points ->', out)

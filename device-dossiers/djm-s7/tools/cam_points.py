"""Write the camera point files in work/cams/ (pads found as colour or brightness blobs; corners, screws and the PHONES jack picked
on zoomed crops) and the scaled reference images (<= 1000 px high).  usage: python3 -I tools/cam_points.py  (from the device folder)
Then: python3 -I ../tools/solve_camera.py dossier.json work/cams/pts_<name>.json"""
from PIL import Image
import numpy as np, cv2, json
xs = [24.32, 54.32, 84.31, 114.31]; xs2 = [152.30, 182.30, 212.28, 242.28]
ids = {}
for side, X in (('deck_left', xs), ('deck_right', xs2)):
    for r, y in enumerate((192.45, 218.25)):
        for i, x in enumerate(X): ids['%s.pad%d' % (side, r * 4 + i + 1)] = (x, y)
# 1. maker top render (crossfader copy of the press render): lit pads by colour; corners from the body extent (7.552 px/mm, origin 150.5, 208)
im = Image.open('raw/photos-other/crossfader_DJM-S7_prm_top_201214.jpg').convert('RGB'); hsv = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2HSV)
m = ((hsv[:, :, 1] > 90) & (hsv[:, :, 2] > 150)).astype(np.uint8) * 255; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m); k = 7.552; ox, oy = 150.5, 208; pts = []
for pid, (x, y) in ids.items():
    ex, ey = ox + x * k, oy + y * k; best = min(range(1, n), key=lambda j: np.hypot(cen[j][0] - ex, cen[j][1] - ey))
    if st[best][4] > 15000 and np.hypot(cen[best][0] - ex, cen[best][1] - ey) < 40: pts.append({'id': pid, 'at': 'cap', 'px': [float(cen[best][0]), float(cen[best][1])]})
s = 1000 / 3300; P = [dict(p, px=[p['px'][0] * s, p['px'][1] * s]) for p in pts]
for c, (x, y) in (('rear_left', (150.5, 208)), ('rear_right', (2166.5, 208)), ('front_right', (2166.5, 3069)), ('front_left', (150.5, 3069))): P.append({'corner': c, 'px': [x * s, y * s]})
im.resize((round(2317 * s), 1000), Image.LANCZOS).save('work/cams/ref_maker-top.jpg', quality=92)
json.dump({'image': 'work/cams/ref_maker-top.jpg', 'size': [round(2317 * s), 1000], 'points': P}, open('work/cams/pts_maker-top.json', 'w'), indent=0)
# 2. real top photo (DJ TechTools, unpowered unit): white pads by brightness; panel screws by Hough circles (see work/cams/real_top_points_2d.json)
g = np.asarray(Image.open('raw/photos-other/djtt_IMG_6018.jpeg').convert('L')); _, th = cv2.threshold(g, 175, 255, cv2.THRESH_BINARY)
n, lab, st, cen = cv2.connectedComponentsWithStats(th); pads = sorted([(cen[i][0], cen[i][1]) for i in range(1, n) if 12000 < st[i][4] < 40000], key=lambda p: (round(p[1] / 100), p[0]))
order = ['deck_left.pad1', 'deck_left.pad2', 'deck_left.pad3', 'deck_left.pad4', 'deck_right.pad1', 'deck_right.pad2', 'deck_right.pad3', 'deck_right.pad4',
         'deck_left.pad5', 'deck_left.pad6', 'deck_left.pad7', 'deck_left.pad8', 'deck_right.pad5', 'deck_right.pad6', 'deck_right.pad7', 'deck_right.pad8']
screws = [((7.2, 143.0), (46.5, 879.5)), ((259.8, 143.0), (1609.5, 874.5)), ((7.2, 287.9), (39.5, 1776.5)), ((259.8, 287.9), (1616.5, 1777.5)), ((7.2, 367.9), (33.5, 2279.5)), ((259.8, 367.9), (1616.5, 2282.5))]
s = 1000 / 2339; P = [{'id': order[i], 'at': 'cap', 'px': [p[0] * s, p[1] * s]} for i, p in enumerate(pads[:16])]
P += [{'xyz': [mmv[0], 87.34, mmv[1]], 'px': [px[0] * s, px[1] * s]} for mmv, px in screws]
Image.open('raw/photos-other/djtt_IMG_6018.jpeg').convert('RGB').resize((round(1658 * s), 1000), Image.LANCZOS).save('work/cams/ref_real-top.jpg', quality=92)
json.dump({'image': 'work/cams/ref_real-top.jpg', 'size': [round(1658 * s), 1000], 'points': P}, open('work/cams/pts_real-top.json', 'w'), indent=0)
# 3. maker 3/4 render (The DJ Hookup copy, 1820 x 1336): 12 lit pads by colour blobs (full-res px), 4 top-face corners, 2 screws, the 6.35 mm PHONES jack
s = 1000 / 1336
A = [('deck_left.pad1', 627.0, 401.6), ('deck_left.pad2', 714.8, 428.4), ('deck_left.pad3', 804.4, 455.8), ('deck_left.pad4', 895.4, 483.8), ('deck_left.pad5', 583.6, 449.4), ('deck_left.pad7', 761.4, 502.5),
     ('deck_right.pad1', 1013.2, 520.1), ('deck_right.pad2', 1108.0, 549.0), ('deck_right.pad3', 1204.6, 578.6), ('deck_right.pad4', 1303.1, 608.8), ('deck_right.pad5', 973.1, 571.3), ('deck_right.pad7', 1166.3, 629.1)]
P = [{'id': a, 'at': 'cap', 'px': [x * s, y * s]} for a, x, y in A]
for c, (x, y) in (('rear_left', (859.3, 90.7)), ('rear_right', (1618.3, 295.0)), ('front_right', (1107.5, 1045.0)), ('front_left', (201.7, 728.3))): P.append({'corner': c, 'px': [x * s, y * s]})
for xyz, (x, y) in (([7.2, 87.34, 367.9], (242.3, 720.0)), ([259.8, 87.34, 367.9], (1087.5, 1018.5)), ([216.38, 57.23, 378.95], (912.5, 1070.0))): P.append({'xyz': xyz, 'px': [x * s, y * s]})
a = Image.open('raw/photos-retailer/djhookup-shop_djm-s7_prm_angle.png').convert('RGBA'); bg = Image.new('RGBA', a.size, 'white')
Image.alpha_composite(bg, a).convert('RGB').resize((round(1820 * s), 1000), Image.LANCZOS).save('work/cams/ref_maker-angle.jpg', quality=92)
json.dump({'image': 'work/cams/ref_maker-angle.jpg', 'size': [round(1820 * s), 1000], 'points': P}, open('work/cams/pts_maker-angle.json', 'w'), indent=0)
print('wrote work/cams/pts_{maker-top,real-top,maker-angle}.json')

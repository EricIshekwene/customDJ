"""Measure the top panel on the partner's straight-down render (raw/photos-official/serato_t7-gallery-top-down-flat-xl.jpg,
1800 x 1200). Scale: body edges x 114.05..1684.5 px (sub-pixel, 50 % crossing) = published width 652 mm -> K = 2.4087 px/mm;
rear edge y 218.5, front edge 982.2 px -> top face 317.05 mm deep.
- keys: boxes read off 3x gridded crops (key faces, +-1 px) and checked against a brightness-threshold component search
  (tools/find_rects.py); pads: Otsu blob of the lit face; knobs/encoders: HoughCircles near the seed; LEDs: bright blobs.
- deck 2 = deck 1 moved by the measured deck pitch (939.5 px between key/pad faces), each part refined on its own where the
  method allows (pads, knobs), otherwise taken from the right-deck key detections.
- browse: the red light ring (panel level) read on 6x crops, centre (668.0, 273.0) px, r 36.3 px; its knob cap leans
  outward unevenly in the render, so the ring centre is used. autoloop: Hough on deck 1, deck 2 = deck 1 + 939.5 px.
- perspective: the render is a perspective camera about H mm above the top face centred on the image centre (the strobe
  rings' centres move outward with height, spindle and browse caps lean outward: H about 1.1-1.3 m); a point at height h
  is moved back toward (900, 600) by (H - h) / H before scaling. Writes work/top_px.json and work/top_mm.json.
usage: python3 -I tools/measure_top.py [H_mm]"""
import sys, os, json, math, numpy as np, cv2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REN = os.path.join(ROOT, 'raw/photos-official/serato_t7-gallery-top-down-flat-xl.jpg')
X0, X1, Y0, Y1 = 114.05, 1684.5, 218.5, 982.2
K = (X1 - X0) / 652.0
H = float(sys.argv[1]) if len(sys.argv) > 1 else 1200.0
CX, CY = 900.0, 600.0
DECK = 939.5
img = cv2.imread(REN); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
lum = cv2.GaussianBlur(np.max(img, axis=2).astype(np.float32), (3, 3), 0.8)
def blob_rect(b, pad=7):
    x0, y0, x1, y1 = [int(round(v)) for v in b]; xa, ya = x0 - pad, y0 - pad
    win = lum[ya:y1 + pad, xa:x1 + pad].astype(np.uint8)
    _, m = cv2.threshold(win, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m); k = lab[int((y0 + y1) / 2 - ya), int((x0 + x1) / 2 - xa)]
    if k == 0: return b
    x, y, w, h, a = st[k]; return [xa + x, ya + y, xa + x + w, ya + y + h]
def hough(cx, cy, r):
    m = int(r * 1.5) + 6; xa, ya = int(cx - m), int(cy - m)
    crop = cv2.GaussianBlur(g[ya:ya + 2 * m, xa:xa + 2 * m].astype(np.uint8), (5, 5), 1.2)
    c = cv2.HoughCircles(crop, cv2.HOUGH_GRADIENT, dp=1, minDist=3, param1=70, param2=14, minRadius=int(r * 0.85), maxRadius=int(r * 1.15) + 1)
    if c is None: return [cx, cy, r], False
    c = sorted(c[0], key=lambda t: (t[0] + xa - cx) ** 2 + (t[1] + ya - cy) ** 2 + 4 * (t[2] - r) ** 2)[0]
    if math.hypot(c[0] + xa - cx, c[1] + ya - cy) > 4: return [cx, cy, r], False
    return [float(c[0] + xa), float(c[1] + ya), float(c[2])], True
# (kind, px, assumed height above the top face in mm, method)
D1 = {
 'assist_prep': ('rect', [652.5, 323.5, 705, 347.5], 3), 'back': ('rect', [652.5, 356, 705, 380], 3), 'range': ('rect', [652.5, 403.5, 705, 427.5], 3),
 'shift': ('rect', [156, 793, 206, 815], 3), 'sync': ('rect', [215, 793, 237, 816], 3),
 'mode_hotcue': ('rect', [284.5, 793, 341.5, 816], 3), 'mode_loop': ('rect', [351, 793, 407.5, 816], 3),
 'mode_stems': ('rect', [417.5, 793, 473.5, 816], 3), 'mode_sampler': ('rect', [483.5, 793, 539.5, 816], 3),
 'cue': ('rect', [157.5, 835, 236.5, 881], 4), 'play': ('rect', [157.5, 892.5, 236.5, 952.5], 4),
 'loop_in': ('rect', [585, 851, 641, 874], 3), 'loop_out': ('rect', [652, 851, 708, 874], 3),
 'instrumental': ('rect', [585, 899, 641, 922], 3), 'vocal': ('rect', [652, 899, 708, 922], 3),
 'pitch_bend_minus': ('rect', [585, 930, 641, 952], 3), 'pitch_bend_plus': ('rect', [652, 930, 707.5, 952], 3),
 'browse': ('circle', [668.0, 273.0, 36.3], 2, 'read'), 'autoloop': ('circle', [641.5, 809.5, 14.1], 13, 'read'),
 'pitch_well': ('rect', [652.5, 451, 705, 731], 0), 'pitch_cap': ('rect', [657.5, 574, 701, 597], 9),
 'pitch_scale': ('rect', [664, 471.5, 692, 710.5], 0),
 'tempo_up_led': ('point', [712.4, 560.7], 0.5), 'tempo_ok_led': ('point', [713.8, 591.5], 0.5), 'tempo_down_led': ('point', [712.4, 622.5], 0.5),
 'tempo_minus_print': ('point', [712, 534], 0), 'tempo_plus_print': ('point', [712, 650.5], 0),
 'beat_align_left': ('point', [361.0, 764.4], 0.5), 'beat_align_right': ('point', [427.9, 764.3], 0.5),
 'octagon': ('rect', [165, 265, 265.5, 360], 1.5),
 'deck_strip': ('rect', [130, 751.5, 728.5, 776.5], 0),
}
for i, x in enumerate([284, 350, 416, 482]):
    D1[f'pad{i + 1}'] = ('rect', [x, 834, x + 58, 890], 3, 'blob'); D1[f'pad{i + 5}'] = ('rect', [x, 898, x + 58, 954], 3, 'blob')
MIX = {
 'mic_vol': ('circle', [767, 300, 15], 17), 'master': ('circle', [1033, 300, 16], 17),
 'cue_mix': ('circle', [767, 442, 16], 17), 'phones_vol': ('circle', [766, 517, 16], 17), 'fx_depth': ('circle', [899, 616, 14], 15),
 'master_cue': ('rect', [1006.5, 505, 1058, 527.5], 3),
 'fx_minus': ('rect', [840, 605, 863.3, 630], 3), 'fx_plus': ('rect', [936.7, 605, 960, 630], 3),
 'cue_1': ('rect', [745, 715, 795.7, 739], 3), 'beatmatch_guide': ('rect', [874.3, 715, 925.7, 739], 3), 'cue_2': ('rect', [1005, 715, 1055, 739], 3),
 'xf_curve': ('rect', [883.3, 770, 916.7, 791.7], 3),
 'fx_paddle_1': ('rect', [740, 605, 801.7, 675], 2), 'fx_paddle_2': ('rect', [998.3, 605, 1060, 675], 2),
 'channel_fader_1_slot': ('rect', [769.5, 793, 774, 893], 0), 'channel_fader_2_slot': ('rect', [1026, 793, 1030.5, 893], 0),
 'channel_fader_1_cap': ('rect', [743, 827, 795, 843], 11), 'channel_fader_2_cap': ('rect', [1005, 827, 1057, 843], 11),
 'channel_fader_1_scale': ('rect', [735, 796.7, 805, 887.7], 0), 'channel_fader_2_scale': ('rect', [995, 796.7, 1065, 887.7], 0),
 'crossfader_slot': ('rect', [865, 924.5, 950, 929], 0), 'crossfader_cap': ('rect', [845, 898, 866, 962], 11),
 'crossfader_scale': ('rect', [854.3, 893, 945, 963], 0),
 'fx_plate': ('rect', [733, 594.5, 1069, 684.5], 0),
}
for ch, x in ((1, 835), (2, 965)):
    for k, y in (('gain', 262), ('high', 333), ('mid', 404), ('low', 478)): MIX[f'{k}_{ch}'] = ('circle', [x, y, 16], 18)
    MIX[f'filter_{ch}'] = ('circle', [x - (1 if ch == 1 else 0), 552, 21], 19)
for i, (x0, x1) in enumerate([(806.7, 831), (840, 863.3), (871.7, 895.7), (905, 928.3), (936.7, 960), (969, 992.3)]):
    MIX[f'fx{1 if i < 3 else 2}_{i % 3 + 1}'] = ('rect', [x0, 647.7, x1, 672.3], 3)
VU = {'vu_1': (877.0, [335.2, 353.2, 371.3, 389.5, 407.8, 425.8, 443.8, 461.8, 480.0]), 'vu_2': (923.0, [335.1, 353.1, 371.2, 389.2, 407.6, 425.5, 443.7, 461.9, 479.9]),
      'master_vu_l': (1013.6, [372.0, 390.0, 408.1, 426.3, 444.6]), 'master_vu_r': (1050.4, [371.5, 389.6, 408.0, 426.0, 444.0])}
seeds = {}
for k, v in D1.items():
    seeds['deck_left.' + k] = v
    kind, s, h = v[:3]
    s2 = [s[0] + DECK, s[1], s[2] + DECK, s[3]] if kind == 'rect' else ([s[0] + DECK, s[1], s[2]] if kind == 'circle' else [s[0] + DECK, s[1]])
    seeds['deck_right.' + k] = (kind, s2, h) + tuple(v[3:])
for k, v in MIX.items(): seeds['mixer.' + k] = v
def to_mm(px, py, h):
    f = (H - h) / H; px = CX + (px - CX) * f; py = CY + (py - CY) * f
    return (px - X0) / K, (py - Y0) / K
out_px, out_mm = {}, {}
for cid, v in seeds.items():
    kind, s, h = v[:3]; how = v[3] if len(v) > 3 else 'read'
    if kind == 'rect':
        r = blob_rect(s) if how == 'blob' else s
        out_px[cid] = {'kind': kind, 'px': [round(float(t), 1) for t in r], 'how': how}
        x0, y0 = to_mm(r[0], r[1], h); x1, y1 = to_mm(r[2], r[3], h)
        out_mm[cid] = {'kind': kind, 'x': round((x0 + x1) / 2, 2), 'y': round((y0 + y1) / 2, 2), 'w': round(x1 - x0, 2), 'd': round(y1 - y0, 2), 'rect': [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], 'h_assumed': h, 'how': how}
    elif kind == 'circle':
        if how == 'read': c, ok = s, False
        else: c, ok = hough(*s)
        out_px[cid] = {'kind': kind, 'px': [round(t, 1) for t in c], 'how': 'hough' if ok else 'read'}
        x, y = to_mm(c[0], c[1], h); f = (H - h) / H
        out_mm[cid] = {'kind': kind, 'x': round(x, 2), 'y': round(y, 2), 'dia': round(2 * c[2] * f / K, 2), 'h_assumed': h, 'how': 'hough' if ok else 'read'}
    else:
        out_px[cid] = {'kind': kind, 'px': s, 'how': 'blob' if 'led' in cid or 'align' in cid else 'read'}
        x, y = to_mm(s[0], s[1], h); out_mm[cid] = {'kind': kind, 'x': round(x, 2), 'y': round(y, 2), 'h_assumed': h}
# deck 2 parts not measured on their own: deck 1 + the deck pitch in mm (mean of the 8 pad pairs, measured separately)
pitch = sum(out_mm[f'deck_right.pad{i}']['x'] - out_mm[f'deck_left.pad{i}']['x'] for i in range(1, 9)) / 8
out_mm['_deck_pitch_mm'] = round(float(pitch), 2)
for cid in list(out_mm):
    if not cid.startswith('deck_right.') or cid.endswith('.platter'): continue
    if out_mm[cid].get('how') in ('blob', 'hough'): continue
    L = out_mm['deck_left.' + cid.split('.', 1)[1]]; R = dict(L); R['x'] = round(L['x'] + pitch, 2)
    if 'rect' in L: R['rect'] = [round(L['rect'][0] + pitch, 2), L['rect'][1], round(L['rect'][2] + pitch, 2), L['rect'][3]]
    R['how'] = 'deck 1 + pitch'; out_mm[cid] = R
for cid, (x, ys) in VU.items():
    pts = [to_mm(x, y, 0.5) for y in ys]; out_px['mixer.' + cid] = {'kind': 'leds', 'px': [[x, y] for y in ys]}
    out_mm['mixer.' + cid] = {'kind': 'leds', 'x': round(sum(p[0] for p in pts) / len(pts), 2), 'y': [round(p[1], 2) for p in pts],
                              'pitch': round((pts[-1][1] - pts[0][1]) / (len(pts) - 1), 2)}
# platters: strobe-ring circle fits (tools/dot_rings.py) extrapolated to the top face, radii from tools/platter_fit.py rays
PL = {'deck_left': (393.5, 494.6), 'deck_right': (1333.2, 494.8)}
for d, (px, py) in PL.items():
    x, y = to_mm(px, py, 0); out_mm[d + '.platter'] = {'kind': 'circle', 'x': round(x, 2), 'y': round(y, 2), 'dia': round(2 * 244 / K, 2), 'h_assumed': 0, 'how': 'ring fit'}
    out_px[d + '.platter'] = {'kind': 'circle', 'px': [px, py, 244]}
json.dump(out_px, open(os.path.join(ROOT, 'work/top_px.json'), 'w'), indent=0)
json.dump(out_mm, open(os.path.join(ROOT, 'work/top_mm.json'), 'w'), indent=0)
print('K px/mm', round(K, 4), 'H', H, 'depth mm', round((Y1 - Y0) / K, 2))
for k, v in out_mm.items(): print(k, v)

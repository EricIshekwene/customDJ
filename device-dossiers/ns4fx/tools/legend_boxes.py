"""Find printed legend words on the manual's top drawing: small filled glyph paths clustered into word boxes.

usage: python3 -I legend_boxes.py <p4_nocall.json> <out.json>
A glyph is a filled path under 3.2 pt tall and under 6 pt wide with mostly line items (traced type). Glyphs whose boxes
are less than 0.75 pt apart on the same text line join one word box. Prints boxes in panel mm (scale and origin as in
measure_top.py) so each legend can be named by reading the drawing."""
import sys, json
P = json.load(open(sys.argv[1]))
X0, Y0, S = 32.16, 84.51, 597.0 / (366.00 - 32.16)
G = [p for p in P if p['fill'] and p['fill'][0] < 0.05 and 0.25 < p['h'] < 3.2 and p['w'] < 6.0 and len(p['types']) >= 4]
boxes = []
for p in sorted(G, key=lambda p: p['x0']):
    for b in boxes:
        same_line = abs((b[1] + b[3]) / 2 - (p['y0'] + p['y1']) / 2) < 0.9 and min(b[3], p['y1']) - max(b[1], p['y0']) > 0.2
        if same_line and p['x0'] - b[2] < 0.75 and b[0] - p['x1'] < 0.75:
            b[0] = min(b[0], p['x0']); b[1] = min(b[1], p['y0']); b[2] = max(b[2], p['x1']); b[3] = max(b[3], p['y1']); b[4] += 1; break
    else: boxes.append([p['x0'], p['y0'], p['x1'], p['y1'], 1])
out = []
for b in boxes:
    if b[4] < 2 and (b[2] - b[0]) < 0.8: continue
    r = [round((b[0] - X0) * S, 2), round((b[1] - Y0) * S, 2), round((b[2] - X0) * S, 2), round((b[3] - Y0) * S, 2)]
    out.append({'rect': r, 'glyphs': b[4], 'h_mm': round(r[3] - r[1], 2)})
out.sort(key=lambda o: (round(o['rect'][1] / 4), o['rect'][0]))
json.dump(out, open(sys.argv[2], 'w'), indent=0)
for o in out: print(o['rect'], o['glyphs'], o['h_mm'])
print(len(out), 'word boxes')

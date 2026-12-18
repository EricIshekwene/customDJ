"""Group the outlined-text glyphs (dark filled small paths) of the drawing into words/lines; print their mm boxes.
usage: python3 -I glyph_words.py work/features.json [gap_mm]"""
import json, sys
F = json.load(open(sys.argv[1])); gap = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2
G = [f for f in F if f['fill'] == 'dark' and max(f['w'], f['d']) < 6.5]
boxes = [[f['x0'], f['y0'], f['x1'], f['y1'], 1] for f in G]
changed = True
while changed:
    changed = False; out = []
    for b in boxes:
        for o in out:
            if b[0] <= o[2] + gap and b[2] >= o[0] - gap and b[1] <= o[3] + 0.2 and b[3] >= o[1] - 0.2 and abs((b[1] + b[3]) - (o[1] + o[3])) < 2.5:
                o[0] = min(o[0], b[0]); o[1] = min(o[1], b[1]); o[2] = max(o[2], b[2]); o[3] = max(o[3], b[3]); o[4] += b[4]; changed = True; break
        else: out.append(list(b))
    boxes = out
for b in sorted(boxes, key=lambda b: (round(b[1] / 3), b[0])):
    print(f"x {b[0]:7.2f}..{b[2]:7.2f}  y {b[1]:7.2f}..{b[3]:7.2f}  c=({(b[0]+b[2])/2:7.2f},{(b[1]+b[3])/2:7.2f}) h={b[3]-b[1]:4.2f} n={b[4]}")

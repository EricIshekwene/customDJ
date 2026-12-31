"""Group the filled glyph paths of the page-28 drawing (from vec_shapes.py) into text blocks (printed legends, boxes).
usage: python3 -I text_blocks.py <shapes.json> [x0 y0 x1 y1]     prints one line per block: centre, size, glyph count"""
import sys, json
s = json.load(open(sys.argv[1])); G = [g['bbox'] for g in s['glyphs']]
box = list(map(float, sys.argv[2:6])) if len(sys.argv) > 5 else None
G = [g for g in G if (g[2] - g[0]) < 40 and (g[3] - g[1]) < 12]
if box: G = [g for g in G if g[0] >= box[0] and g[2] <= box[2] and g[1] >= box[1] and g[3] <= box[3]]
blocks = []
for g in sorted(G, key=lambda g: (g[1], g[0])):
    for b in blocks:
        if g[0] <= b[2] + 1.2 and g[2] >= b[0] - 1.2 and g[1] <= b[3] - 0.3 * (g[3] - g[1]) and g[3] >= b[1] + 0.3 * (g[3] - g[1]):
            b[0], b[1], b[2], b[3] = min(b[0], g[0]), min(b[1], g[1]), max(b[2], g[2]), max(b[3], g[3]); b[4] += 1; break
    else: blocks.append(list(g) + [1])
# merge again (blocks that now overlap)
changed = True
while changed:
    changed = False
    for i in range(len(blocks)):
        for j in range(i + 1, len(blocks)):
            a, b = blocks[i], blocks[j]
            if a[0] <= b[2] + 1.2 and a[2] >= b[0] - 1.2 and a[1] <= b[3] and a[3] >= b[1]:
                a[0], a[1], a[2], a[3] = min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]); a[4] += b[4]; blocks.pop(j); changed = True; break
        if changed: break
for b in sorted(blocks, key=lambda b: (round(b[1] / 3), b[0])):
    print(f'c ({(b[0] + b[2]) / 2:7.2f}, {(b[1] + b[3]) / 2:7.2f})  w {b[2] - b[0]:5.2f} h {b[3] - b[1]:4.2f}  n {b[4]:3d}  rect [{b[0]:.1f}, {b[1]:.1f}, {b[2]:.1f}, {b[3]:.1f}]')

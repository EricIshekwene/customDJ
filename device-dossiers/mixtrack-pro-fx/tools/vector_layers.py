"""Redraw one manual page's vector paths by fill colour, then resample each layer into panel millimetres.

usage: python3 -I vector_layers.py <pdf> <page 1-based> <out_prefix> [x0,y0,x1,y1 outline pt] [px_per_mm] [margin_mm] [sy/sx]
Adapted from ../mixtrack-platinum-fx/tools/vector_layers.py (copied, not imported). The Pro FX guide (v1.2 p.3) draws the
line drawing in black (fill 0.0) rather than the Platinum guide's grey 0.21, so the layers here are split by fill value:
  k00 = fill 0.00 (line drawing and most legends), k01 = fill 0.01, k21 = fill 0.21, white = fill 1.0, all = everything
Each path is redrawn with PyMuPDF's Shape (same curves, same even-odd rule), rendered at 1163 dpi and warped into mm space
with x scale = width / outline width and y scale = x scale * sy/sx (the roundness correction of the drawn circles).
The round callout bubbles (black circles ~11 pt) go into their own layer 'callout'.
"""
import sys
import numpy as np
import cv2
import pymupdf as fitz

pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
X0, Y0, X1, Y1 = [float(v) for v in (sys.argv[4] if len(sys.argv) > 4 else '33.96,79.62,366.48,229.62').split(',')]
PX = float(sys.argv[5]) if len(sys.argv) > 5 else 10.0
M = float(sys.argv[6]) if len(sys.argv) > 6 else 10.0
RYX = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
W_MM = 536.0
SX = W_MM / (X1 - X0); SY = SX * RYX            # mm per pt
D_MM = (Y1 - Y0) * SY
src = fitz.open(pdf)[page - 1]
drs = src.get_drawings()
CLIP = (X0 - 6, Y0 - 6, X1 + 6, Y1 + 12)
DPI = 1163; K = DPI / 72.0


def kind(dr):
    f = dr.get('fill')
    if not f: return 'stroke'
    v = round(f[0], 2); r = dr['rect']
    if v <= 0.02 and 10.4 < r.width < 12.2 and 10.4 < r.height < 12.2 and all(it[0] == 'c' for it in dr['items']): return 'callout'
    if v >= 0.98:
        if 10.6 < r.width < 12.6 and 10.6 < r.height < 12.6 and dr['items'][0][0] == 'l': return 'callout'
        return 'white'
    if v == 0.0: return 'k00'
    if v <= 0.02: return 'k01'
    if abs(v - 0.21) < 0.02: return 'k21'
    return 'other'


def redraw(keep, name):
    doc = fitz.open(); pg = doc.new_page(width=src.rect.width, height=src.rect.height); sh = pg.new_shape()
    for dr in drs:
        k = kind(dr)
        if k not in keep: continue
        for it in dr['items']:
            t = it[0]
            if t == 'l': sh.draw_line(it[1], it[2])
            elif t == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
            elif t == 're': sh.draw_rect(it[1])
            elif t == 'qu': sh.draw_quad(it[1])
        fill = dr.get('fill'); col = dr.get('color')
        if k == 'white' and name != 'all': fill = (0, 0, 0)
        sh.finish(fill=fill, color=col if not fill else None, width=dr.get('width') or 0, even_odd=dr.get('even_odd', False), closePath=dr.get('closePath', False))
    sh.commit()
    pix = pg.get_pixmap(dpi=DPI, clip=fitz.Rect(*CLIP))
    img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3].copy()
    # page px -> mm px: u = (x_pt - X0) * SX * PX + M * PX, x_pt = CLIP[0] + px / K
    ax = SX * PX / K; ay = SY * PX / K
    A = np.float32([[ax, 0, (CLIP[0] - X0) * SX * PX + M * PX], [0, ay, (CLIP[1] - Y0) * SY * PX + M * PX]])
    o = cv2.warpAffine(img, A, (int((W_MM + 2 * M) * PX), int((D_MM + 2 * M) * PX)), flags=cv2.INTER_AREA, borderValue=(255, 255, 255))
    cv2.imwrite(f'{out}-{name}.png', o[:, :, ::-1]); print('wrote', f'{out}-{name}.png', o.shape[1], o.shape[0])


print(f'scale x {SX:.6f} mm/pt, y {SY:.6f} mm/pt, depth {D_MM:.2f} mm')
redraw({'k00', 'stroke', 'other'}, 'k00')
redraw({'k01'}, 'k01')
redraw({'k21'}, 'k21')
redraw({'white'}, 'white')
redraw({'callout'}, 'callout')
redraw({'k00', 'k01', 'k21', 'white', 'other', 'stroke'}, 'all')

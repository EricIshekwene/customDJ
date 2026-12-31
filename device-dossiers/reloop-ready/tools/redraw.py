"""Redraw the maker's vector panel drawing with new colours (print layer only), skipping callouts and brand marks.
usage: python3 -I redraw.py <manual.pdf> <page> <clip x0,y0,x1,y1 in pt> <out.png> <px_per_mm> <mode> [mask json]
mode: print  = black panel, printed legends in light grey/white (for the 3D top texture)
      clean  = original colours on white, callouts removed (for checking and cropping button legends)"""
import sys, os, json, fitz
BARLOW = os.environ.get('BARLOW_TTF', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'Barlow-600.ttf'))  # Barlow SemiBold (OFL), any copy
S = 220/314.14  # mm per pt (body depth 314.14 pt = 220 mm)
src, pno, clip, out, ppmm, mode = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')], sys.argv[4], float(sys.argv[5]), sys.argv[6]
masks = json.loads(open(sys.argv[7]).read()) if len(sys.argv) > 7 else []  # rects in pt to skip (brand marks)
d = fitz.open(src); p = d[pno]; R = fitz.Rect(*clip)
nd = fitz.open(); np_ = nd.new_page(width=p.rect.width, height=p.rect.height)
sh = np_.new_shape()
BG = (0.082, 0.082, 0.09) if mode == 'print' else (1, 1, 1)
sh.draw_rect(np_.rect); sh.finish(fill=BG, color=None)
def masked(r):
    c = fitz.Point((r.x0+r.x1)/2, (r.y0+r.y1)/2)
    return any(fitz.Rect(*m).contains(c) for m in masks)
def g(c): return None if c is None else round(c[0], 2)
for path in p.get_drawings():
    r = path['rect']
    if not r.intersects(R) or masked(r): continue
    f, s = g(path.get('fill')), g(path.get('color'))
    if f == 0.85: continue                      # callout boxes
    if s == 0.0 and f is None and r.width < 12: continue  # callout box borders
    if mode == 'print':
        area = r.width*r.height*S*S
        if f == 0.75: fill, col = ((0.47, 0.48, 0.5) if area > 40 and min(r.width, r.height)*S > 3.0 else (0.86, 0.86, 0.87)), None
        elif f == 1.0: fill, col = (0.95, 0.95, 0.95), None
        elif s == 0.65: fill, col = None, (0.55, 0.56, 0.58)
        elif s == 1.0: fill, col = None, (0.6, 0.61, 0.63)
        elif f == 0.0 and area < 12: fill, col = (0.05, 0.05, 0.05), None   # dark glyphs in printed boxes
        elif f == 0.75 and False: pass
        else: continue
    else:
        fill, col = path.get('fill'), path.get('color')
    for it in path['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    w = path.get('width') or 0.5
    sh.finish(fill=fill, color=col, width=w, closePath=bool(path.get('closePath')), even_odd=bool(path.get('even_odd')) or sum(1 for it in path['items'] if it[0]=='re')>1, lineCap=0)
sh.commit()
# real text spans (skip callout numbers, Roman 4.9 pt*S)
font = fitz.Font(fontfile=BARLOW); np_.insert_font(fontname='bar', fontfile=BARLOW)
for b in p.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for sp in l['spans']:
            bb = fitz.Rect(sp['bbox'])
            if not bb.intersects(R) or 'Roman' in sp['font'] or masked(bb): continue
            c = sp['color']; grey = c != 0
            colr = ((0.86, 0.86, 0.87) if grey else (0.05, 0.05, 0.05)) if mode == 'print' else ((0.75, 0.75, 0.75) if grey else (0, 0, 0))
            tw = font.text_length(sp['text'], fontsize=sp['size']); sx = (bb.width/tw) if tw else 1
            vertical = l['dir'][1] != 0
            if vertical:
                # rotated side labels on the panel edge (read bottom to top)
                np_.insert_text(fitz.Point(bb.x1-0.25*sp['size'], bb.y1), sp['text'], fontsize=sp['size'], fontname='bar', color=colr, rotate=90)
            else:
                np_.insert_text(fitz.Point(bb.x0, sp['origin'][1]), sp['text'], fontsize=sp['size'], fontname='bar', color=colr, morph=(fitz.Point(bb.x0, sp['origin'][1]), fitz.Matrix(min(sx, 1.2), 1)))
dpi = ppmm*25.4*S*72/72/ (25.4/72) / 72 * 72
zoom = ppmm*S  # px per pt
pix = np_.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=R, alpha=False); pix.save(out); print(out, pix.width, pix.height)

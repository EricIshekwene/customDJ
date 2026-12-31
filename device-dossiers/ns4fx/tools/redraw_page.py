"""Redraw one manual page's vector paths without the numbered callout bubbles, so controls under them can be read.

usage: python3 -I redraw_page.py <pdf> <page 1-based> <x0,y0,x1,y1 clip in pt> <dpi> <out.png> [--keep-callouts] [--json callouts.json]
A callout is a white-filled round path about 10 pt across (the bubble's white ring) with its black disc and white digits
inside; every path whose bbox lies inside such a circle (+0.3 pt) is dropped. Each other path is redrawn with PyMuPDF's
Shape (same curves, same fill, same even-odd rule), so the geometry is exactly the PDF's. Pixel scale = dpi / 72 px per pt.
"""
import sys, json
import pymupdf as fitz

a = sys.argv[1:]
pdf, page, clip, dpi, out = a[0], int(a[1]), [float(v) for v in a[2].split(',')], int(a[3]), a[4]
src = fitz.open(pdf)[page - 1]
drs = src.get_drawings()
callouts = []
for dr in drs:
    f = dr.get('fill'); r = dr['rect']
    if f and min(f) > 0.98 and 9.0 < r.width < 11.0 and 9.0 < r.height < 11.0 and abs(r.width - r.height) < 0.4:
        callouts.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, r.width / 2))

def in_callout(r):
    for cx, cy, rad in callouts:
        rr = rad + 0.3
        if r.x0 >= cx - rr and r.x1 <= cx + rr and r.y0 >= cy - rr and r.y1 <= cy + rr: return True
    return False

doc = fitz.open(); pg = doc.new_page(width=src.rect.width, height=src.rect.height); sh = pg.new_shape(); n = 0
for dr in drs:
    if '--keep-callouts' not in a and in_callout(dr['rect']): continue
    for it in dr['items']:
        t = it[0]
        if t == 'l': sh.draw_line(it[1], it[2])
        elif t == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif t == 're': sh.draw_rect(it[1])
        elif t == 'qu': sh.draw_quad(it[1])
    sh.finish(fill=dr.get('fill'), color=dr.get('color'), width=dr.get('width') or 0, even_odd=dr.get('even_odd', False), closePath=dr.get('closePath', False))
    n += 1
sh.commit()
pix = pg.get_pixmap(dpi=dpi, clip=fitz.Rect(*clip)); pix.save(out)
print('kept', n, 'of', len(drs), 'paths;', len(callouts), 'callouts removed ->', out, pix.width, pix.height)
if '--json' in a: json.dump([[round(v, 2) for v in c] for c in callouts], open(a[a.index('--json') + 1], 'w'))

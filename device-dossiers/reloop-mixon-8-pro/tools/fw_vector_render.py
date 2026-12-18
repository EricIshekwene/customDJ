"""Replay the vector drawing on page 1 of the firmware-update PDF onto a clean, larger page.

The page shows only the left ~60 % of the unit, but the PDF keeps every path of the whole top drawing
(paths run past the page edge and under the dark footer band). This copies every path except the page
background and the header/footer bands onto a new page and renders it.

usage: python3 -I fw_vector_render.py <pdf> <out.pdf> <out.png> [dpi]
"""
import sys
import pymupdf as fitz

src, out_pdf, out_png = sys.argv[1:4]
dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 600
doc = fitz.open(src)
pg = doc[0]
draws = pg.get_drawings()
# drawing region (pt): x 320..700, y 540..800
X0, Y0, X1, Y1 = 320, 540, 700, 800
nd = fitz.open()
np_ = nd.new_page(width=X1 - X0, height=Y1 - Y0)
sh = np_.new_shape()
mv = fitz.Matrix(1, 0, 0, 1, -X0, -Y0)
kept = 0
for d in draws:
    r = d['rect']
    if r.width > 500:  # page background, header and footer bands
        continue
    if r.x1 < X0 or r.y1 < Y0 or r.y0 > Y1:
        continue
    for it in d['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1] * mv, it[2] * mv)
        elif k == 'c': sh.draw_bezier(it[1] * mv, it[2] * mv, it[3] * mv, it[4] * mv)
        elif k == 're': sh.draw_rect(it[1] * mv)
        elif k == 'qu': sh.draw_quad(it[1] * mv)
    sh.finish(fill=d.get('fill'), color=d.get('color'), width=d.get('width') or 0.1,
              closePath=d.get('closePath', False), even_odd=d.get('even_odd', False),
              fill_opacity=d.get('fill_opacity') or 1, stroke_opacity=d.get('stroke_opacity') or 1)
    kept += 1
sh.commit()
nd.save(out_pdf)
np_.get_pixmap(dpi=dpi).save(out_png)
print('kept', kept, 'paths; offset (pt)', X0, Y0, '->', out_pdf, out_png, f'{dpi/72:.4f} px/pt')

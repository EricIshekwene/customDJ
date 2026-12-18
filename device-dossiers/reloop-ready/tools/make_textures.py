"""Make the 3D model's image textures for the Reloop Ready from the maker's vector drawing.
usage: python3 -I make_textures.py <work dir with print_top.png, clean_top.png, print_left.png, print_right.png> <manual.pdf> <dossier.json> <out assets dir>
- top.png, left.png, right.png: printed panel layers (black with legends), plus the 'PnT' tag the drawing leaves out.
- jog_top.png: the jog's top disc: satin black, white dash rings and arc ring (the centre logo is left out), light-grey ring.
- caps/<key>.png: each lit key's top: the drawing's own glyph (text or icon) recoloured to the lit colour, with a lit frame.
"""
import sys, os, json, math, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pymupdf as fitz

work, pdf, dossier, out = sys.argv[1:5]
os.makedirs(f'{out}/caps', exist_ok=True)
d = json.load(open(dossier))
FONT = f'{work}/Barlow-600.ttf'
P8 = 8  # print layers are 8 px per mm

# ---- 1. printed layers ----
top = Image.open(f'{work}/print_top.png').convert('RGB'); dr = ImageDraw.Draw(top)
f = ImageFont.truetype(FONT, 15)
for dx in (0.0, 196.49):  # 'PnT' tag after KEY SYNC, drawn like the 'PRO' tags (outlined box, light text)
    x0, x1, y0, y1 = 28.95 + dx, 31.75 + dx, 134.25, 136.25
    dr.rectangle([x0 * P8, y0 * P8, x1 * P8, y1 * P8], outline=(205, 205, 208), width=1)
    dr.text(((x0 + x1) / 2 * P8, (y0 + y1) / 2 * P8 + 0.5), 'PnT', fill=(220, 220, 222), font=f, anchor='mm')
top.save(f'{out}/top.png', optimize=True)
for face in ('left', 'right'):  # end faces: recessed I/O wells under the printed labels
    pr = Image.open(f'{work}/print_{face}.png').convert('RGB'); W8, H8 = pr.size
    bgc = (21, 21, 23); im = Image.new('RGB', (W8, H8), bgc); dr2 = ImageDraw.Draw(im)
    X = (lambda y: (220 - y) * P8) if face == 'right' else (lambda y: y * P8); Z = lambda z: (25.5 - z) * P8
    for ins in d['body']['side_insets']:
        if ins['face'] != face: continue
        xa, xb = sorted((X(ins['y0']), X(ins['y1'])))
        dr2.rounded_rectangle([xa, Z(ins['z1']), xb, Z(ins['z0']) + 20], radius=ins['r_top'] * P8, fill=(40, 40, 44))
        dr2.rounded_rectangle([xa + 3, Z(ins['z1']) + 4, xb - 3, Z(ins['z0']) + 20], radius=ins['r_top'] * P8 - 3, fill=(11, 11, 12))
    for c in d[face + '_panel']['controls']:
        if c['id'].endswith('kensington'):
            dr2.rounded_rectangle([X(c['y']) - 1.5 * P8, Z(c['z'] + 3), X(c['y']) + 1.5 * P8, Z(c['z'] - 3)], radius=4, fill=(4, 4, 5))
    arr = np.asarray(pr).astype(np.float32); lum = arr.mean(2)
    al = np.clip((lum - 40) / 140, 0, 1)[..., None]
    comp = np.asarray(im).astype(np.float32) * (1 - al) + arr * al
    Image.fromarray(comp.astype(np.uint8)).save(f'{out}/{face}.png', optimize=True)

# ---- 2. jog top disc ----
S = 220 / 314.14; X0, Y0 = 61.79, 65.95
jog = next(c for c in d['top_panel']['controls'] if c['id'] == 'deck_left.jog')
cx, cy = X0 + jog['x'] / S, Y0 + jog['y'] / S
R = jog['top_dia'] / 2; K = 14  # px per mm
src = fitz.open(pdf)[2]
nd = fitz.open(); pg = nd.new_page(width=2 * R / S, height=2 * R / S); sh = pg.new_shape()
sh.draw_rect(pg.rect); sh.finish(fill=(0, 0, 0), color=None)
ox, oy = cx - R / S, cy - R / S
for p in src.get_drawings():
    r = p['rect']; fill = p.get('fill')
    if not fill or round(fill[0], 2) != 0.1: continue
    dd = math.hypot((r.x0 + r.x1) / 2 - cx, (r.y0 + r.y1) / 2 - cy) * S
    if not (8 < dd < 20) or max(r.width, r.height) * S > 12: continue  # dash rings + arc ring; the centre logo is skipped
    T = lambda pt: fitz.Point(pt.x - ox, pt.y - oy)
    for it in p['items']:
        if it[0] == 'l': sh.draw_line(T(it[1]), T(it[2]))
        elif it[0] == 'c': sh.draw_bezier(T(it[1]), T(it[2]), T(it[3]), T(it[4]))
        elif it[0] == 're': sh.draw_rect(fitz.Rect(it[1]) + (-ox, -oy, -ox, -oy))
        elif it[0] == 'qu': q = it[1]; sh.draw_quad(fitz.Quad(T(q.ul), T(q.ur), T(q.ll), T(q.lr)))
    sh.finish(fill=(1, 1, 1), color=None, closePath=True, even_odd=bool(p.get('even_odd')))
sh.commit()
pix = pg.get_pixmap(matrix=fitz.Matrix(K * S, K * S), alpha=False)
mask = np.asarray(Image.frombytes('RGB', (pix.width, pix.height), pix.samples).convert('L')).astype(np.float32) / 255
n = mask.shape[0]; yy, xx = np.mgrid[0:n, 0:n]; rr = np.hypot(xx - n / 2 + 0.5, yy - n / 2 + 0.5) / K
base = np.full((n, n, 3), [20, 20, 22], np.float32)
base *= (1 - 0.06 * (rr / R))[..., None]
ring = np.clip(np.minimum(rr - jog['top_ring']['inner_dia'] / 2, jog['top_ring']['outer_dia'] / 2 - rr) * K + 0.5, 0, 1)
img = base * (1 - ring[..., None]) + np.array([214, 215, 218]) * ring[..., None]
img = img * (1 - mask[..., None]) + np.array([236, 236, 238]) * mask[..., None]
alpha = np.clip((R - rr) * K + 0.5, 0, 1) * 255
Image.fromarray(np.dstack([np.clip(img, 0, 255), alpha]).astype(np.uint8), 'RGBA').quantize(64, method=Image.Quantize.FASTOCTREE).save(f'{out}/jog_top.png', optimize=True)

# ---- 3. key caps from the clean drawing (16 px per mm, black faces with white glyphs) ----
clean = Image.open(f'{work}/clean_top.png').convert('L'); P = 16; KC = 24  # output px per mm
caps = {}
for c in d['top_panel']['controls']:
    if c['type'] != 'button' or c['section'] == 'deck_right': continue
    key = c['id'].split('.')[1]
    caps[key] = c
manifest = {}
for key, c in caps.items():
    col = tuple(int(c['light'][i:i + 2], 16) for i in (1, 3, 5))
    if 'dia' in c:  # round headphone cue key
        w = d_ = c['dia']; fw = fd = c['dia'] - 0.6
    else:
        w, d_ = c['w'], c['d']; fw, fd = c['face']['w'], c['face']['d']
    W, H = round(w * KC), round(d_ * KC)
    crop = clean.crop((round((c['x'] - fw / 2) * P), round((c['y'] - fd / 2) * P), round((c['x'] + fw / 2) * P), round((c['y'] + fd / 2) * P)))
    g = np.asarray(crop.resize((round(fw * KC), round(fd * KC)), Image.LANCZOS)).astype(np.float32) / 255
    inset = round(0.3 * KC)
    glyph = np.zeros_like(g); glyph[inset:-inset, inset:-inset] = np.clip((g[inset:-inset, inset:-inset] - 0.35) / 0.4, 0, 1)
    if 'dia' in c:  # keep the icon only (the drawing's ring is redrawn below)
        hh, ww = glyph.shape; yy, xx = np.mgrid[0:hh, 0:ww]; glyph[np.hypot(xx - ww / 2, yy - hh / 2) > 2.6 * KC] = 0
    if key == 'shift':  # the drawing's shift key sits under a masked zone: draw its word
        im = Image.new('L', glyph.shape[::-1], 0); ImageDraw.Draw(im).text((im.width / 2, im.height / 2), 'SHIFT', fill=255, font=ImageFont.truetype(FONT, round(3.0 * KC)), anchor='mm')
        glyph = np.asarray(im).astype(np.float32) / 255
    canvas = np.zeros((H, W), np.float32)
    oy, ox = (H - glyph.shape[0]) // 2, (W - glyph.shape[1]) // 2
    canvas[oy:oy + glyph.shape[0], ox:ox + glyph.shape[1]] = glyph
    # lit frame just inside the face edge
    fr = Image.new('L', (W, H), 0); fd_ = ImageDraw.Draw(fr); lw = max(2, round(0.32 * KC))
    if 'dia' in c: fd_.ellipse([ox, oy, ox + glyph.shape[1] - 1, oy + glyph.shape[0] - 1], outline=255, width=lw)
    else: fd_.rounded_rectangle([ox, oy, ox + glyph.shape[1] - 1, oy + glyph.shape[0] - 1], radius=round(0.5 * KC), outline=255, width=lw)
    a = np.maximum(canvas, np.asarray(fr.filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255)
    bg = np.array([17, 17, 19], np.float32)
    rgb = bg * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]
    Image.fromarray(rgb.astype(np.uint8), 'RGB').save(f'{out}/caps/{key}.png', optimize=True)
    manifest[key] = {'w': w, 'd': d_, 'color': c['light']}
json.dump(manifest, open(f'{out}/caps/manifest.json', 'w'), indent=1)
print('caps', sorted(manifest), 'jog', n, 'top', top.size)

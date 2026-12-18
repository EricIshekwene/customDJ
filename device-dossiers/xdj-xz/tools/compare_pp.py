"""Side-by-side and 50/50 comparisons that keep renders within 1600x1000 and honour an off-centre principal point.

usage: python3 -I compare_pp.py <spec.json>
spec: {"page": "model/index.html", "out_dir": "model/comparisons", "render_dir": "model/renders",
       "items": [
         {"name": "angle", "ref": "raw/...jpg", "ref_label": "...", "cam": "work/x.cam.json"},          # solved perspective camera (f, cx, cy, query)
         {"name": "top", "ref": "raw/...png", "ref_label": "...", "top": {"k": 5.1777, "x0": 0, "y0": -23.08},
          "crop": [x0, y0, x1, y1]}                                                                      # orthographic top: px = (x - x0) * k
       ]}
Perspective: the viewer centres the principal point, so we render a larger virtual frame centred on the solved (cx, cy),
scaled to fit 1600x1000, then crop the reference's own frame out of it. Top: the ortho camera is centred on the crop.
"""
import sys, os, json, math, re, subprocess
from PIL import Image, ImageDraw, ImageFont

spec = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
J = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
out = J(spec.get('out_dir', 'model/comparisons')); os.makedirs(out, exist_ok=True)
ren_dir = J(spec.get('render_dir', 'model/renders')); os.makedirs(ren_dir, exist_ok=True)
tmp = '/tmp/xdj-xz/cmp'; os.makedirs(tmp, exist_ok=True)
ENGINE = '/home/user/engine-dev/engine'
fp = next((p for p in ['/home/user/engine-dev/Barlow-600.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'] if os.path.exists(p)), None)
FONT = ImageFont.truetype(fp, 28) if fp else ImageFont.load_default()
MAXW, MAXH = 1600, 1000
W, D = spec.get('W', 878.0), spec.get('D', 443.01)  # engine world frame: x = panel x - W/2, z = panel y - D/2


def rgb(p):
    im = Image.open(p)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
    return im.convert('RGB')


def tile(label, im, w):
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); bar = Image.new('RGB', (w, 42), (20, 20, 22))
    ImageDraw.Draw(bar).text((12, 6), label, fill='white', font=FONT)
    t = Image.new('RGB', (w, 42 + im.height), 'white'); t.paste(bar, (0, 0)); t.paste(im, (0, 42)); return t


jobs, shots = [], []
for it in spec['items']:
    ref = rgb(J(it['ref'])); Wi, Hi = ref.size
    raw = os.path.join(tmp, it['name'] + '_raw.png')
    if 'cam' in it:
        c = json.load(open(J(it['cam']))); f, cx, cy = c['f'], c['cx'], c['cy']
        Wv, Hv = 2 * max(cx, Wi - cx), 2 * max(cy, Hi - cy); s = min(MAXW / Wv, MAXH / Hv)
        fov = math.degrees(2 * math.atan(Hv / 2 / f))
        q = re.sub(r'fov=[0-9.]+', 'fov=%.4f' % fov, c['query'])
        ox, oy = Wv / 2 - cx, Hv / 2 - cy
        box = [ox * s, oy * s, (ox + Wi) * s, (oy + Hi) * s]
        rw, rh = round(Wv * s), round(Hv * s)
        if it.get('crop'):
            x0, y0, x1, y1 = it['crop']; ref = ref.crop(it['crop']); box = [(ox + x0) * s, (oy + y0) * s, (ox + x1) * s, (oy + y1) * s]
    else:
        t = it['top']; k = t['k']; x0, y0, x1, y1 = it.get('crop', [0, 0, Wi, Hi])
        if it.get('crop'): ref = ref.crop(it['crop'])
        cw, ch = x1 - x0, y1 - y0; s = min(MAXW / cw, MAXH / ch); rw, rh = round(cw * s), round(ch * s)
        xc = t['x0'] + (x0 + x1) / 2 / k; yc = t['y0'] + (y0 + y1) / 2 / k
        q = 'view=top&w=%.3f&cx=%.3f&cz=%.3f' % (cw / k, xc - W / 2, yc - D / 2)
        box = [0, 0, rw, rh]
    if it.get('extra_q'): q += '&' + it['extra_q']
    shots.append({'q': q, 'w': rw, 'h': rh, 'out': raw}); jobs.append((it, ref, raw, box, q))
subprocess.run(['node', os.path.join(ENGINE, 'shoot.mjs'), J(spec['page']), json.dumps(shots)], check=True)
for it, ref, raw, box, q in jobs:
    ren = rgb(raw).crop(tuple(round(v) for v in box))
    ren.save(os.path.join(ren_dir, it['name'] + '.jpg'), quality=90)
    refs = ref.resize(ren.size, Image.LANCZOS)
    lay = it.get('layout', 'h' if refs.width < refs.height * 1.3 else 'v'); cell = MAXW // 2 if lay == 'h' else MAXW
    A, B = tile(it.get('ref_label', 'Reference'), refs, cell), tile(it.get('our_label', 'Our model, same camera'), ren, cell)
    o = Image.new('RGB', (cell * 2 + 10, max(A.height, B.height)) if lay == 'h' else (cell, A.height + B.height + 10), 'white')
    o.paste(A, (0, 0)); o.paste(B, (cell + 10, 0) if lay == 'h' else (0, A.height + 10))
    o.save(f"{out}/compare-{it['name']}.jpg", quality=88)
    if it.get('overlay', True):
        tile('Overlay 50/50: ' + it.get('ref_label', 'reference') + ' + our model', Image.blend(refs, ren, 0.5), min(MAXW, ren.width)).save(f"{out}/overlay-{it['name']}.jpg", quality=88)
    print('wrote', it['name'], ren.size, q)

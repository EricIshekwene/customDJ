"""Side-by-side and 50/50 overlay of our render against a reference image (the likeness proof).

usage: python3 -I compare.py <spec.json>
spec: {"page": "model/index.html", "out_dir": "model/comparisons", "font": "<Barlow ttf, optional>",
       "items": [{"name": "angle", "ref": "raw/photos-official/x.jpg", "ref_label": "Maker render, 3/4",
                  "query": "<viewer query from solve_camera.py, or view=top&w=...>", "crop": [x0,y0,x1,y1] (optional, ref px),
                  "layout": "h"|"v", "overlay": true}]}
Our render is shot at the reference image's own size, so with a solved camera the two line up pixel for pixel.
Writes compare-<name>.jpg (and overlay-<name>.jpg) plus our raw render to renders/<name>.jpg."""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
spec = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
J = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
out = J(spec.get('out_dir', 'model/comparisons')); os.makedirs(out, exist_ok=True); ren_dir = J(spec.get('render_dir', 'model/renders')); os.makedirs(ren_dir, exist_ok=True)
ENGINE = os.environ.get('ENGINE_DIR', '/home/user/engine-dev/engine')
fp = spec.get('font') or next((p for p in ['/home/user/engine-dev/Barlow-600.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'] if os.path.exists(p)), None)
FONT = ImageFont.truetype(fp, 30) if fp else ImageFont.load_default()
def rgb(p):
    im = Image.open(p)
    if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
    return im.convert('RGB')
def tile(label, im, w):
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); bar = Image.new('RGB', (w, 46), (20, 20, 22))
    ImageDraw.Draw(bar).text((14, 7), label, fill='white', font=FONT); t = Image.new('RGB', (w, 46 + im.height), 'white'); t.paste(bar, (0, 0)); t.paste(im, (0, 46)); return t
shots = []
for it in spec['items']:
    ref = rgb(J(it['ref'])); it['_ref'] = ref; it['_ren'] = os.path.join(ren_dir, it['name'] + '.jpg')
    shots.append({'q': it['query'], 'w': ref.width, 'h': ref.height, 'out': it['_ren']})
subprocess.run(['node', os.path.join(ENGINE, 'shoot.mjs'), J(spec['page']), json.dumps(shots)], check=True)
for it in spec['items']:
    ref, ren = it['_ref'], rgb(it['_ren']).resize(it['_ref'].size)
    if it.get('crop'): ref, ren = ref.crop(it['crop']), ren.crop(it['crop'])
    lay = it.get('layout', 'h' if ref.width < ref.height * 1.3 else 'v'); W = 1600; cell = W // 2 if lay == 'h' else W
    A, B = tile(it.get('ref_label', 'Reference'), ref, cell), tile(it.get('our_label', 'Our model, same camera'), ren, cell)
    o = Image.new('RGB', (cell * 2 + 10, max(A.height, B.height)) if lay == 'h' else (cell, A.height + B.height + 10), 'white')
    o.paste(A, (0, 0)); o.paste(B, (cell + 10, 0) if lay == 'h' else (0, A.height + 10)); o.save(f"{out}/compare-{it['name']}.jpg", quality=90)
    if it.get('overlay', True): tile('Overlay 50/50: ' + it.get('ref_label', 'reference') + ' + our model', Image.blend(ref, ren, 0.5), min(1600, ref.width)).save(f"{out}/overlay-{it['name']}.jpg", quality=90)
    print('wrote', it['name'])

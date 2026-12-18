"""Side-by-side and overlay comparisons of the Reloop Ready model against the maker renders and real photos.
usage: python3 -I make_compare.py <raw dir> <renders dir> <out dir>
The maker cameras were solved from the photos (OpenCV solvePnP on known control positions), so the 'overlay-*' images
blend our render 50/50 on top of the maker's: anything that doubles up is a real difference."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageChops
BARLOW = os.environ.get('BARLOW_TTF', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'Barlow-600.ttf'))  # Barlow SemiBold (OFL), any copy
raw, ren, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
FONT = ImageFont.truetype(BARLOW, 30)

def rgb(p):
    im = Image.open(p)
    if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
    return im.convert('RGB')
def trim(im, m=0.012):
    bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).point(lambda v: 255 if v > 14 else 0).getbbox(); k = round(im.width * m)
    return im.crop((max(0, bb[0] - k), max(0, bb[1] - k), min(im.width, bb[2] + k), min(im.height, bb[3] + k)))
def tile(label, im, w):
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); bar = Image.new('RGB', (w, 46), (20, 20, 22))
    ImageDraw.Draw(bar).text((14, 7), label, fill='white', font=FONT); t = Image.new('RGB', (w, 46 + im.height), 'white'); t.paste(bar, (0, 0)); t.paste(im, (0, 46)); return t
def pair(name, a, b, la, lb, layout='h', w=1600):
    cell = w // 2 if layout == 'h' else w; A, B = tile(la, a, cell), tile(lb, b, cell)
    o = Image.new('RGB', (cell * 2 + 10, max(A.height, B.height)) if layout == 'h' else (cell, A.height + B.height + 10), 'white')
    o.paste(A, (0, 0)); o.paste(B, (cell + 10, 0) if layout == 'h' else (0, A.height + 10)); o.save(f'{out}/{name}', quality=90); print(name, o.size)
def blend(name, a, b, label, crop=None):
    b = b.resize(a.size, Image.LANCZOS); m = Image.blend(a, b, 0.5)
    if crop: m = m.crop(crop)
    t = tile(label, m, min(1600, m.width)); t.save(f'{out}/{name}', quality=90); print(name, t.size)

R = lambda f: rgb(f'{raw}/{f}'); M = lambda f: rgb(f'{ren}/{f}')
REAL = 'Real unit (retailer photo)'; MAKER = 'Maker render'; OURS = 'Our model (procedural, from the dossier)'
# straight-down top: our camera is set to the maker render's scale (4.813 px per mm), so the two line up pixel for pixel
tp, top = R('photos-official/reloop_TP.jpg'), M('top.jpg'); box = (120, 345, 1690, 1460)
pair('compare-top-maker.jpg', tp.crop(box), top.crop(box), MAKER + ', top', OURS + ', top', 'v', 1400)
blend('overlay-top-maker.jpg', tp, top, 'Overlay, 50/50: maker top render + our top render', box)
pair('compare-top-real.jpg', R('photos-retailer/thomann_18588910_800.jpg'), top.crop(box), REAL + ', top', OURS + ', top', 'v', 1400)
ang = M('angle.jpg'); pp = R('photos-official/reloop_PP.jpg')
pair('compare-angle.jpg', trim(pp), trim(ang.resize(pp.size)), MAKER + ', 3/4 view', OURS + ', same camera')
blend('overlay-angle.jpg', pp, ang, 'Overlay, 50/50: maker 3/4 render + our render from the solved camera', (60, 260, 1740, 1560))
fr, rr = R('photos-official/reloop_FR.jpg'), M('right.jpg')
pair('compare-right.jpg', fr.crop((0, 650, 1800, 1150)), rr.resize(fr.size).crop((0, 650, 1800, 1150)), MAKER + ', right end (audio I/O)', OURS + ', same camera', 'v', 1600)
blend('overlay-right.jpg', fr, rr, 'Overlay, 50/50: maker right-end render + ours', (0, 650, 1800, 1150))
pair('compare-left.jpg', trim(R('photos-other/serato_left-side-xl.jpg')), trim(M('left.jpg')), 'Maker render (software partner site), left end (USB)', OURS + ', left end', 'v', 1600)
pd = R('photos-other/ddjt_Reloop-Ready-Pads-1.jpg'); pr = M('pads.jpg')
pair('compare-pads.jpg', pd, pr, MAKER + ' close-up (review site)', OURS + ', same camera')
blend('overlay-pads.jpg', pd, pr, 'Overlay, 50/50: pad close-up + ours')
real = R('photos-retailer/thomann_18588910_800.jpg'); mix = M('mixer.jpg')
pair('compare-mixer.jpg', real.crop((292, 34, 504, 548)), trim(mix, 0.0), 'Real unit, mixer', 'Our model, mixer', 'h', 1000)

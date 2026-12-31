"""Reference images for compare.py (at most 1600 wide), made from this unit's own images.
usage: python3 -I tools/measure/make_refs.py   (run from the device folder)"""
from PIL import Image
S = 6.224066  # px/mm of the maker top/front/rear renders (482 mm = 3000 px)
def flat(p):
    im = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); return Image.alpha_composite(bg, im).convert('RGB')
def window(im, x0, y0, x1, y1):  # crop with white padding outside the image
    out = Image.new('RGB', (x1 - x0, y1 - y0), 'white'); out.paste(im, (-x0, -y0)); return out
def fit(im, w=1600):
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
# maker top: unit x 0..2999 px, panel y 0 at row 32. Window panel y -10..277 mm, x 0..482 mm.
top = flat('raw/photos-official/pioneerdj-wayback_ddj-400_ddj-400-main.png')
t = fit(window(top, 0, round(32 - 10 * S), 3000, round(32 + 277 * S))); t.save('work/cams/ref_maker_top.jpg', quality=92)
print('top', t.size, 'mm tall', round(t.height / t.width * 482, 2), 'centre panel y', 133.5)
# maker 3/4 and real photo: uniform resize, the solved fov stays valid
for src, dst in [('raw/photos-official/pioneerdj-wayback_ddj-400_ddj-400-angle.png', 'ref_maker_34.jpg'), ('raw/photos-other/bonedo_01_Teaser.jpg', 'ref_real_bonedo01.jpg')]:
    r = fit(flat(src)); r.save('work/cams/' + dst, quality=92); print(dst, r.size)
# maker front / rear renders (labels swapped in sources.json): 3000 px = 482 mm, bottom row = desk. Pad 10 mm above and below.
for src, dst in [('raw/photos-official/pioneerdj_news2018_B6214D9E-8FF0-4349-B344-8D815EFB7B8A.png', 'ref_maker_front.jpg'), ('raw/photos-official/pioneerdj_news2018_C31BFDFC-46F2-44E6-9E0F-A9D001D77940.png', 'ref_maker_rear.jpg')]:
    im = flat(src); pad = round(10 * S); r = fit(window(im, 0, -pad, 3000, im.height + pad)); r.save('work/cams/' + dst, quality=92)
    print(dst, r.size, 'centre height mm', round(im.height / S / 2, 2))

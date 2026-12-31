"""colours.py: median colour (sRGB) of flat patches: picture, name, box in picture pixels, given on the command line as pic|name=x0,y0,x1,y1;…"""

import sys, io, glob, statistics
from PIL import Image, ImageCms, ImageOps


def load(p):
    im = ImageOps.exif_transpose(Image.open(p))
    icc = im.info.get("icc_profile")
    im = im.convert("RGB")
    if icc:
        try:
            im = ImageCms.profileToProfile(
                im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"), outputMode="RGB"
            )
        except Exception as e:
            print("  profile not used:", e)
    return im


for a in sys.argv[1:]:
    f, rest = a.split("|")
    p = glob.glob(f"/home/user/raw/akai-fire/photo/*{f}*")[0]
    im = load(p)
    print(p.split("/")[-1][:60], im.size)
    for q in rest.split(";"):
        n, b = q.split("=")
        px = list(im.crop(tuple(int(float(v)) for v in b.split(","))).getdata())
        m = [int(statistics.median(c[i] for c in px)) for i in range(3)]
        lo = [sorted(c[i] for c in px)[len(px) // 10] for i in range(3)]
        hi = [sorted(c[i] for c in px)[-len(px) // 10] for i in range(3)]
        print("  %-26s #%02x%02x%02x   10 %% #%02x%02x%02x  90 %% #%02x%02x%02x" % (n, *m, *lo, *hi))

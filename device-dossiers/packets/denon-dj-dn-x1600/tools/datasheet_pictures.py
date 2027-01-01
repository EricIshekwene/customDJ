"""Take the pictures of the DN-X1700 data sheet out of the PDF and save them in <raw>/photo with a labelled record each.

   python datasheet_pictures.py <raw folder>
The two halves of the straight-on top view stand on pages 2 and 3; they are also joined to one picture (used for the flat check of the top).
"""

import datetime, hashlib, json, os, sys
import pymupdf
from PIL import Image

URL = "https://cdn.inmusicbrands.com/denondj/legacy/dnx1700/dnx1700-datasheet.pdf"
L = [  # page, image number in the file, view, what it shows
    (1, 158, "angle", "whole mixer from the front left, all controls lit"),
    (1, 160, "detail", "large close-up of the EFX field: PARAMETERS, DRY/WET, ON/OFF, jog knobs, BEAT and TAP keys, light rings"),
    (2, 8, "top", "left half of the straight-on top view"),
    (3, 42, "top", "right half of the straight-on top view"),
    (2, 14, "front", "front left corner with the crossfader hole, a screwdriver, case paint and screws"),
    (2, 18, "inside", "FLEX FADER crossfader unit"),
    (2, 19, "inside", "power transformer"),
    (2, 20, "inside", "headphone amplifier board with its jack and pot"),
    (2, 21, "inside", "part of the main board"),
    (3, 46, "detail", "one half of the LCD picture (EFX page)"),
    (4, 75, "rear", "straight-on rear view with all sockets, vents, switch and screws"),
    (4, 78, "detail", "channel fader caps, scales and name print in the dark"),
    (4, 79, "angle", "whole mixer from the front right in the dark, lit"),
    (4, 80, "rear", "rear right corner with a USB stick, switch and digital sockets"),
]

if __name__ == "__main__":
    R = sys.argv[1]
    d = pymupdf.open(f"{R}/manual/dnx1700-datasheet.pdf")
    p = f"{R}/sources.json"
    S = json.load(open(p))
    have = {s["url"] for s in S}
    os.makedirs(f"{R}/photo", exist_ok=True)
    for page, x, view, shows in L:
        b = d.extract_image(x)
        f = f'photo/datasheet_p{page}-x{x}.{b["ext"].replace("jpeg", "jpg")}'
        open(f"{R}/{f}", "wb").write(b["image"])
        u = f"{URL}#page={page}&image={x}"
        if u not in have:
            S.append(
                dict(
                    url=u,
                    kind="photo",
                    page=URL,
                    view=view,
                    real="yes" if x != 46 else "no",
                    shows=f"data sheet page {page}: {shows}",
                    sha256=hashlib.sha256(b["image"]).hexdigest(),
                    bytes=len(b["image"]),
                    px=list(Image.open(f"{R}/{f}").size),
                    date=datetime.date.today().isoformat(),
                    file=f,
                )
            )
    a, c = Image.open(f"{R}/photo/datasheet_p2-x8.jpg").convert("RGB"), Image.open(f"{R}/photo/datasheet_p3-x42.jpg").convert(
        "RGB"
    )
    j = Image.new("RGB", (a.width + c.width, a.height))
    j.paste(a, (0, 0))
    j.paste(c, (a.width, 0))
    j.save(f"{R}/work/top-joined.png")
    json.dump(S, open(p + ".tmp", "w"), indent=1, ensure_ascii=False)
    os.replace(p + ".tmp", p)
    print(len(S), "records;", "joined", j.size)

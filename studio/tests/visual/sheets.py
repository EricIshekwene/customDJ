"""Compose mounted-part review sheets from measured Blender projections.

One plate per 12 rows, stable insertion order from visibility.json. Labelled
views can be reproduced as separate, unmarked crops with --part or --number.
"""

from pathlib import Path
import argparse, json, hashlib, math, textwrap
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

PAGE, HEAD, ROW, LABEL, CELL, PHOTO = 12, 61, 168, 252, 250, 144
WIDTH = LABEL + CELL * 3 + 8


@lru_cache(None)
def font(size, strong=False):
    path = "Arial Bold.ttf" if strong else "Arial.ttf"
    for p in [
        Path("/System/Library/Fonts/Supplemental") / path,
        Path("/usr/share/fonts/truetype/dejavu") / ("DejaVuSans-Bold.ttf" if strong else "DejaVuSans.ttf"),
    ]:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default(size=size)


def read(f):
    return json.loads(Path(f).read_text())


def save(f, obj):
    temp = f.with_suffix(".tmp")
    temp.write_text(json.dumps(obj, separators=(",", ":")))
    temp.replace(f)


def framing(image, box, density):
    x0, y0, x1, y1, px = box
    sw, sh = image.size
    # Include neighboring legends without losing the edges of larger wheels.
    w, h = x1 - x0, y1 - y0
    pad = max(7 * density, 0.085 * min(w, h))
    zoom = min((CELL - 8) / (w + pad * 2), (PHOTO - 4) / (h + pad * 2))
    cw, ch = round((CELL - 8) / zoom), round((PHOTO - 4) / zoom)
    x = max(0, min(sw - cw, round((x0 + x1 - cw) * 0.5)))
    y = max(0, min(sh - ch, round((y0 + y1 - ch) * 0.5)))
    # A wheel can fill the short axis of the original photograph. In that
    # case keep the computed aspect and centre the image in a wider matte.
    # Clamping the rectangle shrank the source but left a fixed target
    # width, turning circular jogs into ovals.
    if cw > sw:
        x = (sw - cw) // 2
    if ch > sh:
        y = (sh - ch) // 2
    return [x, y, x + cw, y + ch]


def fraction(box):
    x, y, r, b, n = box
    return n / max(1, (r - x) * (b - y))


def views(item, p):
    data = item["view"]
    face = p.get("face", "top")

    def score(k):
        return math.sqrt(fraction(data[k])) * math.log1p(data[k][-1])

    obliques = sorted((k for k in data if "-" in k), key=score, reverse=True)
    available = [k for k in data if k not in [face, "bottom", obliques[0]]]
    # Require a meaningful exposed area for side views. When a high adjacent
    # knob hides a flat pad at grazing incidence, choose another oblique.
    sides = [
        k
        for k in available
        if "-" not in k and data[k][-1] >= max(120, 0.46 * data[obliques[0]][-1]) and fraction(data[k]) > 0.28
    ]
    third = max(sides or available, key=score)
    return [face, obliques[0], third]


def write_label(draw, y, entry):
    lines = [entry["id"]]
    if len(entry["id"]) > 25:
        split = entry["id"].rfind(".", 0, 25)
        if split < 3:
            split = entry["id"].rfind("_", 0, 25)
        lines = (
            [entry["id"][: split + 1], entry["id"][split + 1 :]]
            if split > 0
            else textwrap.wrap(entry["id"], 23)
        )
    draw.text(
        (14, y + 9),
        f"{entry['number']:03d}   {entry['face'].upper()}   /   {entry['type'].replace('_', ' ')}",
        font=font(13, True),
        fill="#46607b",
    )
    for i, line in enumerate(lines[:2]):
        draw.text((14, y + 33 + i * 19), line, font=font(16 if len(line) > 23 else 18, True), fill="#131d2c")
    for i, line in enumerate(textwrap.wrap(entry["title"], 31)[:2]):
        draw.text((14, y + 79 + i * 17), line, font=font(14), fill="#334658")
    draw.text((14, y + 122), entry["dimensions"], font=font(14), fill="#334658")
    draw.text(
        (14, y + 143),
        entry["source"].split("/")[0] if entry["visible"] else "No exposed surface",
        font=font(13, True),
        fill="#38657e" if entry["visible"] else "#c13824",
    )


def sample(sheet, draw, y, j, entry, image):
    x = LABEL + j * CELL
    box = entry["box"]
    src = entry["crop"]
    tile = image.crop(src)
    tile = tile.resize((CELL - 8, PHOTO - 4), Image.Resampling.LANCZOS)
    sheet.paste(tile, (x + 4, y + 3))
    # Thin external ticks bracket the projected envelope, never drawn on the part.
    dx = (CELL - 8) / (src[2] - src[0])
    dy = (PHOTO - 4) / (src[3] - src[1])
    px = lambda k: x + 4 + round((box[k] - src[0]) * dx)
    py = lambda k: y + 3 + round((box[k] - src[1]) * dy)
    for n in [px(0), px(2)]:
        draw.line((n, y + 3, n, y + 7), fill="#65cdff", width=2)
        draw.line((n, y + PHOTO - 6, n, y + PHOTO - 2), fill="#65cdff", width=2)
    for n in [py(1), py(3)]:
        draw.line((x + 4, n, x + 8, n), fill="#65cdff", width=2)
        draw.line((x + CELL - 9, n, x + CELL - 5, n), fill="#65cdff", width=2)
    visible = box[-1]
    draw.text(
        (x + 4, y + PHOTO + 2), entry["view"].replace("-", " ").title(), font=font(14, True), fill="#182f43"
    )
    value = f"{visible:,} px" if visible else "Occluded"
    draw.text(
        (x + CELL - 6, y + PHOTO + 2),
        value,
        font=font(13),
        fill="#455467" if visible >= 5 else "#c13824",
        anchor="ra",
    )


def run(site, out, slug, parts, only=None, number=None, force=False):
    folder = site / "angles" / slug
    vis = folder / "visibility.json"
    if not vis.exists():
        return False
    directory = out / slug
    directory.mkdir(exist_ok=True, parents=True)
    index = directory / "index.json"
    meta = read(folder / "views.json")
    data = read(vis)
    if data["sha256"] != meta["source"]["sha256"] or len(meta["views"]) < 10:
        return False
    model = site / "models" / (slug + ".glb")
    if not model.exists():
        model = site / "examples" / (slug + ".glb")
    if hashlib.sha256(model.read_bytes()).hexdigest() != data["sha256"]:
        return False
    used = [parts[p["source"]] for p in data["parts"].values()]
    # A change of lighting, sample count or an individual shot can leave
    # the GLB and depth masks untouched. Invalidate the proof in that case.
    stamp = hashlib.sha256(
        vis.read_bytes() + Path(__file__).read_bytes() + json.dumps(used, sort_keys=True).encode()
    )
    stamp.update(json.dumps(meta["source"], sort_keys=True).encode())
    for camera in meta["views"]:
        stamp.update((folder / (camera + ".jpg")).read_bytes())
    fingerprint = stamp.hexdigest()
    if not force and not (only or number) and index.exists():
        current = read(index)
        if current["fingerprint"] == fingerprint and all(
            (directory / f"{n:02}.jpg").is_file() for n in range(1, current["pages"] + 1)
        ):
            return True
    cameras = meta["views"]
    images = {k: Image.open(folder / (k + ".jpg")).convert("RGB") for k in cameras}
    records = []
    for i, (key, item) in enumerate(data["parts"].items(), 1):
        if only and key != only or number and i != number:
            continue
        p = parts[item["source"]]
        title = p["name"]
        dims = f"{p['w']:g} × {p['d']:g} mm"
        if p.get("travel"):
            dims += f"  ·  {p['travel']:g} mm travel"
        row = dict(
            id=key,
            number=i,
            source=item["source"],
            face=p["face"],
            title=title,
            type=p["type"],
            dimensions=dims,
            visible=item["visible"],
            samples=[],
        )
        records.append(row)
        selected = views(item, p)
        for name in cameras if only or number else selected:
            img = images[name]
            px = max(img.size) / cameras[name]["span"] / 1000
            box = item["view"][name]
            rect = framing(img, box, px)
            row["samples"].append(dict(view=name, box=box, crop=rect))
            if only or number:
                path = directory / "crops" / f"{i:03d}"
                path.mkdir(parents=True, exist_ok=True)
                img.crop(rect).save(path / (name + ".png"))
                print(path / (name + ".png"))
    if only or number:
        if not records:
            raise ValueError("Unknown part")
        return True
    pages = math.ceil(len(records) / PAGE)
    for start in range(0, len(records), PAGE):
        group = records[start : start + PAGE]
        page = 1 + start // PAGE
        sheet = Image.new("RGB", (WIDTH, HEAD + ROW * len(group) + 4), "white")
        draw = ImageDraw.Draw(sheet)
        draw.rectangle((0, 0, WIDTH, HEAD), fill="#162a3f")
        draw.text((14, 8), slug + "   /   mounted parts", font=font(20, True), fill="white")
        draw.text(
            (14, 35),
            "Blue ticks mark part bounds. Pixel counts measure surface visible in the original render.",
            font=font(14),
            fill="#c5d6e3",
        )
        draw.text((WIDTH - 15, 19), f"{page:02} / {pages:02}", font=font(18, True), anchor="ra", fill="white")
        for k, row in enumerate(group):
            y = HEAD + k * ROW
            if k % 2 == 0:
                draw.rectangle((0, y, WIDTH, y + ROW - 1), fill="#f0f4f8")
            write_label(draw, y, row)
            for j, entry in enumerate(row["samples"]):
                sample(sheet, draw, y, j, entry, images[entry["view"]])
            row["page"] = page
        dst = directory / f"{page:02}.jpg"
        tmp = dst.with_suffix(".tmp")
        sheet.save(tmp, "JPEG", quality=94, subsampling=0)
        tmp.replace(dst)
    save(index, dict(id=slug, pages=pages, model=data["sha256"], fingerprint=fingerprint, rows=records))
    print(slug, len(records), "parts", pages, "sheets", flush=True)
    return True


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--site", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--part")
    a.add_argument("--number", type=int)
    a.add_argument("--force", action="store_true")
    a.add_argument("ids", nargs="*")
    args = a.parse_args()
    parts = {
        d["id"] + "/" + p["id"]: p for d in read(args.site / "catalog.json")["devices"] for p in d["parts"]
    }
    slugs = args.ids or sorted(p.name for p in (args.site / "angles").iterdir() if p.is_dir())
    if (args.part or args.number) and len(slugs) != 1:
        a.error("Provide one assembly ID to extract individual views")
    for slug in slugs:
        run(args.site, args.out, slug, parts, args.part, args.number, args.force)


if __name__ == "__main__":
    main()

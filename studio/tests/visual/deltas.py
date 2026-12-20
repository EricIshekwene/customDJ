"""Rank side-by-side current and prior projections, preserving identity by slot."""

import argparse
from pathlib import Path
import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw
from sheets import read, save, font, CELL, HEAD, ROW, LABEL, PHOTO, PAGE

cv.setNumThreads(1)


def read_tiles(folder, index):
    pages = {}
    for row in index["rows"]:
        key = row["page"]
        if key not in pages:
            pages[key] = Image.open(folder / f"{key:02}.jpg").convert("RGB")
        page = pages[key]
        y = HEAD + (row["number"] - 1) % PAGE * ROW + 3
        yield (
            row["id"],
            {
                sample["view"]: np.ascontiguousarray(
                    page.crop((LABEL + j * CELL + 4, y, LABEL + (j + 1) * CELL - 4, y + PHOTO - 4))
                )
                for j, sample in enumerate(row["samples"])
            },
        )


def diff(a, b):
    # Ignore border marks, registration shifts under three pixels, JPEG noise
    # and low-contrast lighting differences. Keep localized small type changes.
    blur = lambda v: cv.GaussianBlur(v, (5, 5), 0.95)
    a = blur(a)
    b = blur(b)
    best = (1e10, 0, 0)
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            aa = a[6 + dy : -6 + dy, 6 + dx : -6 + dx]
            bb = b[6:-6, 6:-6]
            error = sum(cv.mean(cv.absdiff(aa, bb))[:3])
            if error < best[0]:
                best = (error, dx, dy)
    _, dx, dy = best
    delta = np.max(cv.absdiff(np.roll(a, (-dy, -dx), axis=(0, 1)), b), axis=2)
    delta[:6] = 0
    delta[-6:] = 0
    delta[:, :6] = 0
    delta[:, -6:] = 0
    peak = cv.blur(delta, (7, 7)).max()
    area = np.mean(delta > 21) * 100
    score = round(float(peak) * 0.4 + min(area, 28) * 2 + float(delta.mean()), 2)
    return score, round(float(area), 2), delta


def sheet(folder, index, prior, rows, frames, mode, tag="delta"):
    slug = index["id"]
    current = index["model"]
    before = prior["model"]
    # Keep examples from each affected face. Repeated mirrored controls may
    # not all fit on this summary page. JSON contains the full ranking.
    ranked = sorted(rows, key=lambda row: -row["score"])
    changed = [row for row in ranked if row["score"] > 9]
    choices = []
    for row in changed:
        if all(o["view"] != row["view"] for o in choices):
            choices.append(row)
    for row in changed:
        if len(choices) >= 11:
            break
        if row not in choices:
            choices.append(row)
    choices.sort(key=lambda row: -row["score"])
    if not choices:
        choices = ranked[: min(3, len(ranked))]
    im = Image.new("RGB", (984, 94 + 145 * len(choices)), "#f2f5f7")
    c = ImageDraw.Draw(im)
    c.rectangle((0, 0, 984, 62), fill="#172b42")
    c.text(
        (12, 8),
        f"{slug}   /   {len(changed)} of {len(rows)} local differences above threshold",
        fill="white",
        font=font(19, True),
    )
    c.text(
        (12, 35),
        mode + " · Includes nearby print, lighting changes and neighboring parts.",
        fill="#c8d9ec",
        font=font(14),
    )
    for j, text in enumerate([f"Earlier  {before[:9]}", f"Current  {current[:9]}", "Difference above noise"]):
        c.text((239 + j * 247, 69), text, fill="#213147", font=font(15, True))
    for i, row in enumerate(choices):
        k = row["id"]
        y = 94 + i * 145
        if i % 2 == 0:
            c.rectangle((0, y, 984, y + 144), fill="white")
        c.text((12, y + 12), f"{row['number']:03}   /   {row['view']}", fill="#2a597d", font=font(15, True))
        tokens = k.rsplit(".", 1)
        for line, s in enumerate(tokens):
            c.text((12, y + 42 + line * 18), s[:26], fill="#192f49", font=font(14, True))
        c.text((12, y + 100), f"Area changed   {row['area']:.1f}%", fill="#40617e", font=font(13))
        a, b = frames[k]
        _, _, heat = diff(a, b)
        heat = cv.applyColorMap(
            (np.maximum(heat.astype(float) - 5, 0) * 4).clip(0, 255).astype("uint8"), cv.COLORMAP_MAGMA
        )[:, :, ::-1]
        for j, t in enumerate([a, b, heat]):
            im.paste(Image.fromarray(t), (236 + j * 247, y + 2))
    im.save(folder / (tag + ".jpg"), quality=94, subsampling=0)
    save(
        folder / (tag + ".json"),
        dict(id=slug, model=current, baseline=before, method=mode, changed=len(changed), ranking=ranked),
    )
    print(slug, len(changed), "of", len(rows), "changes", flush=True)


def compare(folder, old):
    if not (old / "index.json").exists():
        return False
    current = read(folder / "index.json")
    prior = read(old / "index.json")
    dest = folder / "delta.json"
    if dest.exists() and dest.stat().st_mtime > Path(__file__).stat().st_mtime:
        record = read(dest)
        if record["model"] == current["model"] and record["baseline"] == prior["model"]:
            return True
    a = dict(read_tiles(old, prior))
    b = dict(read_tiles(folder, current))
    frames = {}
    rows = []
    for row in current["rows"]:
        k = row["id"]
        if k not in a:
            continue
        best = None
        for view in b[k]:
            if view not in a[k]:
                continue
            before = a[k][view]
            after = b[k][view]
            score, area, _ = diff(before, after)
            # Front-on candidates take priority. Oblique views can change
            # radically if the camera fit changes with the housing.
            if view != row["face"]:
                score = round(score * 0.55, 2)
            if best is None or score > best["score"]:
                best = dict(id=k, number=row["number"], view=view, area=area, score=score)
                frames[k] = (before, after)
        if best:
            rows.append(best)
    sheet(folder, current, prior, rows, frames, "Paired Cycles crops")
    return True


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--prior", type=Path, required=True)
    p.add_argument("ids", nargs="*")
    a = p.parse_args()
    for slug in a.ids or [d.parent.name for d in a.out.glob("*/index.json")]:
        compare(a.out / slug, a.prior / slug)

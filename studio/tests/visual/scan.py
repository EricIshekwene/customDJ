"""Compare every visible rendered crop with matching mechanical peers.

This is view-level screening. Sparse glyphs or unusual paint are clues that
need checking against the device, not proof that a label or color is wrong.
"""

from pathlib import Path
import argparse, hashlib, math, os, re, sys
from collections import defaultdict, Counter
import numpy as np
import cv2 as cv
from PIL import Image, ImageDraw
from sheets import run as sheets, read, save, font

cv.setNumThreads(1)
ROOT = Path(__file__).resolve().parents[2]


def masks(raw, parts, meta, slug):
    import visibility as vis

    v, idx, owners, ids, _, _ = vis.capture(raw, list(parts) if slug in vis.catalog else [])
    assert list(ids) == list(parts)
    for name, view in meta["views"].items():
        w = view["width"]
        h = view["height"]
        px = max(w, h) / view["span"]
        a = np.array(view["worldToCamera"], float)
        a[0, :] *= px
        a[0, 3] += w / 2
        a[1, :] *= -px
        a[1, 3] += h / 2
        out = np.zeros((h, w), "i4")
        vis.raster(
            w,
            h,
            len(v),
            v.ctypes.data,
            len(idx) // 3,
            idx.ctypes.data,
            owners.ctypes.data,
            a.ctypes.data,
            out.ctypes.data,
        )
        yield name, out, px / 1000.0


def r(x):
    return round(float(x), 2)


def detail(x):
    if not len(x):
        return 0
    hi, lo = np.percentile(x, [95, 5])
    return r(hi - lo)


def measure(p, box, n, image, gray, owners, mm, main):
    l, t, end, bottom, count = box
    owner = owners[t:bottom, l:end]
    mask = owner == n
    assert mask.sum() == count, (n, count, int(mask.sum()))
    if not count:
        return None
    im = image[t:bottom, l:end]
    mono = gray[t:bottom, l:end]
    pixels = im[mask]
    color = pixels.mean(0)[::-1]
    h, w = mask.shape
    info = dict(px=count, rgb=[r(k) for k in color], coverage=r(count / (h * w)), contrast=detail(mono[mask]))
    if not main:
        return info
    yc, xc = np.nonzero(mask)
    info["bias"] = [r((xc.mean() + 0.5 - w / 2) / mm), r((yc.mean() + 0.5 - h / 2) / mm)]
    center = mask.copy()
    center[: int(0.24 * h)] = False
    center[math.ceil(0.76 * h) :] = False
    center[:, : int(0.18 * w)] = False
    center[:, math.ceil(0.82 * w) :] = False
    fg = mono[center]
    info["core"] = detail(fg)
    if len(fg):
        info["coreRange"] = r(float(fg.max()) - float(fg.min()))
    # Count high-contrast local ink around the control within 6 mm. Ignore
    # neighboring components using the true z-buffer owner, not a box mask.
    pad = max(3, round(mm * 6))
    x0 = max(0, l - pad)
    y0 = max(0, t - pad)
    x1 = min(end + pad, gray.shape[1])
    y1 = min(bottom + pad, gray.shape[0])
    ring = owners[y0:y1, x0:x1] == 0
    ring[t - y0 : bottom - y0, l - x0 : end - x0] = False
    vals = gray[y0:y1, x0:x1]
    if ring.any():
        high = np.abs(vals.astype(float) - np.median(vals[ring])) > 43
        ink = high & ring
        info["inkArea"] = r(ink.sum() / mm**2)
        info["inkSides"] = [
            r(bits.sum() / mm**2)
            for bits in (ink[: t - y0], ink[bottom - y0 :], ink[:, : l - x0], ink[:, end - x0 :])
        ]
        info["panel"] = int(np.median(vals[ring]))
    if p.get("axis"):
        # The cap spans more of the slot width than the stem. Recover its
        # center along the travel axis from the actual exposed silhouette.
        vertical = p["axis"] == "y"
        across = mask.sum(axis=1 if vertical else 0)
        wide = np.flatnonzero(across >= across.max() * 0.75)
        if wide.size:
            info["capSize"] = r((wide[-1] - wide[0] + 1) / mm)
            info["capSpan"] = r(across.max() / mm)
            info["capCenter"] = r(((wide[0] + wide[-1] + 1) / 2 - len(across) / 2) / mm)
    return info


def signature(p):
    # Match the mechanical function and appearance of left/right controls.
    ident = p["id"].lower()
    ident = re.sub(r"(^|[._])(right|left)(?=\.|_|$)", r"\1wing", ident)
    ident = re.sub(r"((?:deck|channel|ch|fader)_?)[1234]", r"\1n", ident)
    ident = re.sub(r"(_[lr])$", "_output", ident)
    return (p["type"], p["style"], ident, p.get("color"), p.get("light"))


def compare(rows, parts):
    pairs = defaultdict(list)
    for row in rows:
        p = parts[row["source"]]
        pairs[signature(p)].append(row)
        primary = row.get("primary") or {}
        flags = row["flags"]
        if not row["views"]:
            flags.append("fully occluded")
        elif not primary:
            flags.append("hidden face")
        elif primary["coverage"] < 0.09 and p["type"] in [
            "button",
            "switch",
            "socket",
            "pad",
            "performance_pad",
            "knob",
        ]:
            flags.append("little exposed area")
        if (
            p.get("capText")
            and p["type"] not in ("indicator", "led", "led_meter")
            and primary.get("px", 0) > 140
            and primary.get("coreRange", 999) < 25
        ):
            flags.append("flat printed face")
        if p.get("axis") and primary.get("capSpan", 0) < (p["w"] if p["axis"] == "y" else p["d"]) * 0.62:
            flags.append("narrow cap")
        if p["type"] in ["button", "performance_pad", "knob"] and max(
            map(abs, primary.get("bias", [0]))
        ) > max(1.35, 0.09 * max(p["w"], p["d"])):
            flags.append("off-center silhouette")
    for k, group in pairs.items():
        members = [row for row in group if row.get("primary") and row["primary"]["px"] >= 90]
        if len(members) < 2:
            continue
        for row in members:
            others = [o for o in members if o is not row]
            row["peers"] = [o["number"] for o in others]
            a = row["primary"]
            median = lambda key: np.median([o["primary"][key] for o in others if key in o["primary"]], axis=0)
            flags = row["flags"]
            rgbGap = np.linalg.norm(a["rgb"] - median("rgb"))
            row["colorGap"] = r(rgbGap)
            if rgbGap > 62:
                flags.append("color difference")
            if median("coverage") - a["coverage"] > 0.29:
                flags.append("partial obstruction")
            if (a["core"] < 14 and median("core") > 65) or (a["contrast"] < 15 and median("contrast") > 58):
                flags.append("low face contrast")
            if median("px") > 150:
                if a.get("inkArea", 999) < 0.6 and max(o["primary"].get("inkArea", 0) for o in others) > 6:
                    flags.append("sparse surrounding print")
                if "capCenter" in a and all("capCenter" in o["primary"] for o in others):
                    if abs(a["capCenter"] - median("capCenter")) > 2:
                        flags.append("different fader position")
            gaps = []
            for view, v in row["views"].items():
                if v["px"] < 160:
                    continue
                aligned = [
                    o["views"][view]["rgb"] for o in others if o["views"].get(view, {}).get("px", 0) >= 160
                ]
                if aligned:
                    gaps.append(np.linalg.norm(np.median(aligned, axis=0) - v["rgb"]))
            if gaps:
                row["angleColorGap"] = r(np.median(gaps))
            if len(gaps) > 2 and np.median(gaps) > 58 and "color difference" not in flags:
                flags.append("oblique color difference")


def proof(folder, directory, rows, records, slug):
    # Thumbnail review in stable numerical order across the entire assembly.
    # High priority cases have amber numbers. Full-size pages are kept separately.
    cols = 8
    cell = 158
    height = 99
    sheet = Image.new("RGB", (cell * cols, math.ceil(len(rows) / cols) * height + 35), "#0f1722")
    draw = ImageDraw.Draw(sheet)
    draw.text((7, 5), slug + "    /    mounted controls", fill="white", font=font(19, True))
    images = {}
    for i, (row, spec) in enumerate(zip(rows, records)):
        x = (i % cols) * cell
        y = 35 + (i // cols) * height
        frame = spec["samples"][0]
        path = folder / (frame["view"] + ".jpg")
        if path not in images:
            images[path] = Image.open(path).convert("RGB")
        tile = images[path].crop(frame["crop"])
        tile.thumbnail((cell - 3, height - 21))
        if tile.width < cell - 3 and tile.height < height - 21:
            scale = min((cell - 3) / tile.width, (height - 21) / tile.height)
            tile = tile.resize(
                (round(tile.width * scale), round(tile.height * scale)), Image.Resampling.LANCZOS
            )
        sheet.paste(tile, (x + (cell - tile.width) // 2, y))
        txt = f"{i + 1:03d}  {row['source'].split('/')[-1].split('.')[-1][:19]}"
        draw.text(
            (x + 4, y + height - 19), txt, font=font(11, True), fill="#ffb64e" if row["flags"] else "#e8f2f8"
        )
    sheet.save(directory / "digest.jpg", quality=93)


def inspect(site, out, slug, parts, devices, force):
    folder = site / "angles" / slug
    if not sheets(site, out, slug, parts):
        return False
    directory = out / slug
    index = read(directory / "index.json")
    vis = read(folder / "visibility.json")
    meta = read(folder / "views.json")
    if index["model"] != vis["sha256"] or meta["source"]["sha256"] != vis["sha256"]:
        return False
    glb = site / ("models" if (site / "models" / (slug + ".glb")).exists() else "examples") / (slug + ".glb")
    stamp = hashlib.sha256(
        (
            index["fingerprint"]
            + "".join(str((folder / (k + ".jpg")).stat().st_mtime_ns) for k in vis["views"])
        ).encode()
        + Path(__file__).read_bytes()
    ).hexdigest()
    result = directory / "measurements.json"
    if result.exists() and read(result)["stamp"] == stamp and not force:
        return True
    raw = glb.read_bytes()
    if hashlib.sha256(raw).hexdigest() != vis["sha256"]:
        return False
    rows = [
        dict(number=i, id=key, source=v["source"], views={}, flags=[])
        for i, (key, v) in enumerate(vis["parts"].items(), 1)
    ]
    for name, owners, mm in masks(raw, vis["parts"], meta, slug):
        img = cv.imread(str(folder / (name + ".jpg")))
        gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
        if gray.shape != owners.shape or np.std(gray) < 1:
            raise ValueError((slug, name, "blank or dimensions"))
        for row in rows:
            p = parts[row["source"]]
            point = vis["parts"][row["id"]]["view"][name]
            data = measure(p, point, row["number"], img, gray, owners, mm, p["face"] == name)
            if data:
                row["views"][name] = data
            if p["face"] == name:
                row["primary"] = data
    # The measured home is relative to the center of slot travel, rather
    # than to the GLB's projected part bounds. In older builds only the cap
    # is parented to the movable control. Use the orthographic transform.
    if slug in devices:
        d = devices[slug]
        m = meta["views"]["top"]
        px = max(m["width"], m["height"]) / m["span"] / 1000
        for row in rows:
            p = parts[row["source"]]
            info = row.get("primary") or {}
            if not p.get("axis") or "capCenter" not in info:
                continue
            axis = p["axis"]
            edge = vis["parts"][row["id"]]["view"]["top"]
            if axis == "x":
                center = (
                    (edge[0] + edge[2] - m["width"]) / 2 / px
                    - m["worldToCamera"][0][3] * 1000
                    + d["width"] / 2
                )
            else:
                center = (
                    (edge[1] + edge[3] - m["height"]) / 2 / px
                    + m["worldToCamera"][1][3] * 1000
                    + d["depth"] / 2
                )
            error = center + info["capCenter"] - p[axis] - (p["home"] - 0.5) * p["travel"]
            row["homeDifferenceMm"] = r(error)
            if abs(error) > max(0.85, 2 / px):
                row["flags"].append("rest pose differs from catalogue")
    compare(rows, parts)
    counts = Counter(k for row in rows for k in row["flags"])
    proof(folder, directory, rows, index["rows"], slug)
    save(
        result,
        dict(
            stamp=stamp,
            assembly=slug,
            model=vis["sha256"],
            photos=len(vis["views"]),
            parts=len(rows),
            visibleCrops=sum(len(row["views"]) for row in rows),
            counts=counts,
            rows=rows,
        ),
    )
    print(slug, len(rows), dict(counts), flush=True)
    return True


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--site", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--force", action="store_true")
    a.add_argument("ids", nargs="*")
    args = a.parse_args()
    work = args.out / "runtime"
    work.mkdir(parents=True, exist_ok=True)
    os.environ.update(OUT=str(args.site.resolve().parent), SCR=str(work.resolve()))
    sys.path.insert(0, str(ROOT / "lab"))
    devices = {d["id"]: d for d in read(args.site / "catalog.json")["devices"]}
    parts = {d["id"] + "/" + p["id"]: p for d in devices.values() for p in d["parts"]}
    slugs = args.ids or sorted(p.name for p in (args.site / "angles").iterdir() if p.is_dir())
    for slug in slugs:
        inspect(args.site, args.out, slug, parts, devices, args.force)


if __name__ == "__main__":
    main()

"""Batch connector proofs with an optional compact review sheet per assembly."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import runpy
import sys

from PIL import Image, ImageDraw, ImageFont


def font(size):
    for name in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def compact(dev, manifest, folder, target):
    cols = min(4, max(2, math.ceil(len(manifest["views"]) / 8)))
    rows = math.ceil(len(manifest["views"]) / cols)
    cw, ch = 448, 138
    page = Image.new("RGB", (cols * cw + 16, rows * ch + 56), "#e7edf1")
    draw = ImageDraw.Draw(page)
    f1, f2 = font(20), font(14)
    draw.text((14, 9), dev["id"].upper(), fill="#113044", font=f1)
    viewpoints = (
        "underside angles"
        if any(p["face"] == "underside" for p in dev["parts"])
        else "left / normal / right"
    )
    draw.text(
        (page.width - 21, 13),
        f"{len(manifest['views'])} mounted    ·    {viewpoints}    ·    {dev['sha256'][:12]}",
        fill="#325066",
        font=f2,
        anchor="ra",
    )
    part = {p["id"]: p for p in dev["parts"]}
    for i, row in enumerate(manifest["views"]):
        x, y = 13 + (i % cols) * cw, 43 + (i // cols) * ch
        key = row["id"]
        count = part[key]["hits"]
        draw.text((x, y), f"{i+1:02}   {key}", fill="#153c55", font=f2)
        draw.text(
            (x + 434, y),
            f"{count}/17",
            fill="#1f634f" if count == 17 else "#814313",
            font=f2,
            anchor="ra",
        )
        for k, (angle, _) in enumerate(manifest["angles"]):
            with Image.open(folder / f"{key}.{angle}.jpg") as crop:
                page.paste(crop.resize((144, 108), Image.Resampling.LANCZOS), (x + k * 146, y + 19))
    page.save(target, quality=95)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", type=Path)
    parser.add_argument("audit", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--ppm", type=float, default=6)
    parser.add_argument("--sheets-only", action="store_true", help="Do not render missing sources")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Discard cached settings and rerender all requested models",
    )
    parser.add_argument("--device", action="append", default=[])
    args = parser.parse_args()
    summary = []
    all_devices = json.loads(args.audit.read_text())
    if set(args.device) - {dev["id"] for dev in all_devices}:
        raise ValueError("Unknown model requested")
    for dev in all_devices:
        slug = dev["id"]
        if args.device and slug not in args.device:
            continue
        source = args.models / (slug + ".glb")
        if hashlib.sha256(source.read_bytes()).hexdigest() != dev["sha256"]:
            if args.sheets_only:
                print("Skipped changed model", slug, flush=True)
                continue
            raise ValueError(f"{slug} changed since the audit")
        folder = args.folder / slug
        index = folder / "index.json"
        records = json.loads(index.read_text()) if index.exists() else {}
        if records.get("sha256") != dev["sha256"] or args.force:
            if args.sheets_only:
                continue
            # Blender resets its scene between imports. Keep its GPU kernel cache hot.
            tool = Path(__file__).with_name("io_proof.py")
            original = sys.argv
            try:
                sys.argv = [
                    str(tool),
                    str(source),
                    str(args.audit),
                    str(folder),
                    "--ppm",
                    str(args.ppm),
                ]
                runpy.run_path(str(tool), run_name="__main__")
            finally:
                sys.argv = original
            records = json.loads(index.read_text())
        if sorted(v["id"] for v in records["views"]) != sorted(p["id"] for p in dev["parts"]):
            raise ValueError(f"Missing or duplicate part for {slug}")
        if len(records["angles"]) != 3:
            raise ValueError("Expected three mounted views per part")
        sheets = set(row["sheet"] for row in records["views"])
        for sheet in sheets:
            with Image.open(folder / sheet) as im:
                im.verify()
        target = args.folder / (slug + ".jpg")
        if not target.exists() or target.stat().st_mtime < index.stat().st_mtime:
            compact(dev, records, folder, target)
        summary.append(
            dict(id=slug, sha256=dev["sha256"], parts=len(records["views"]), sheets=len(sheets))
        )
        print("Verified", slug, flush=True)
    if not args.device:
        (args.folder / "coverage.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(
        len(summary),
        "assemblies",
        sum(v["parts"] for v in summary),
        "parts",
        sum(v["sheets"] for v in summary),
        "detailed sheets",
    )


if __name__ == "__main__":
    run()

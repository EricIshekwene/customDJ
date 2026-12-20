"""Pixel comparison of baked GLB readouts and the editor's initial readouts."""

from pathlib import Path
import argparse
import io
import json
import struct
import sys
from PIL import Image, ImageChops, ImageDraw

STUDIO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STUDIO / "factory"))
import idle_screen


def embedded(path, key):
    blob = path.read_bytes()
    end = struct.unpack_from("<I", blob, 12)[0] + 20
    doc = json.loads(blob[20:end])
    material = next(m for m in doc["materials"] if m["name"] == "Display • " + key)
    texture = material["pbrMetallicRoughness"]["baseColorTexture"]
    image = doc["images"][doc["textures"][texture["index"]]["source"]]
    view = doc["bufferViews"][image["bufferView"]]
    address = end + 8 + view.get("byteOffset", 0)
    return Image.open(io.BytesIO(blob[address : address + view["byteLength"]])).convert("RGB")


def compare(models, dest):
    sheet = Image.new("RGB", (980, ((len(idle_screen.SCREENS) + 1) // 2) * 282), "#27292d")
    draw = ImageDraw.Draw(sheet)
    failures = []
    for i, (device, key) in enumerate(idle_screen.SCREENS.items()):
        path = STUDIO.parent / "device-dossiers" / device / "dossier.json"
        q = next(part for part in json.loads(path.read_text())["top_panel"]["controls"] if part["id"] == key)
        width, depth = (
            q["screen"][dim] if q.get("screen") else q[dim] - 2 * q["bezel_mm"] for dim in ("w", "d")
        )
        im = embedded(models / (device + ".glb"), key)
        preview = idle_screen.draw(device, q, width, depth)
        if im.size != preview.size or ImageChops.difference(im, preview).getbbox():
            failures.append(device)
        x = 10 + i % 2 * 485
        y = 10 + i // 2 * 282
        print(device, key, im.size, "mismatch" if device in failures else "match")
        draw.text((x, y), device + "   /   " + key, fill="white")
        im.thumbnail((470, 244))
        sheet.paste(im, (x, y + 19))
    dest.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(dest)
    if failures:
        raise SystemExit("Idle display mismatch on " + ", ".join(failures))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    compare(args.models, args.out)

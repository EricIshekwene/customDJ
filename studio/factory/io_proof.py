"""Render assembled port banks and crop three views per control with scales and nearby legends.

The full assembly stays visible throughout. Never hide chassis faces or neighbours.
Run one process per device to free Blender data between jobs.
"""

import argparse, json, os, hashlib, math
from pathlib import Path
import bpy
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("audit", type=Path)
parser.add_argument("folder", type=Path)
parser.add_argument("--ppm", type=float, default=8)
args = parser.parse_args()
source = args.source
folder = args.folder
folder.mkdir(parents=True, exist_ok=True)
id = "rane-performer" if source.stem == "Twin" else source.stem
dev = next(v for v in json.loads(args.audit.read_text()) if v["id"] == id)
digest = hashlib.sha256(source.read_bytes()).hexdigest()
if dev.get("sha256", digest) != digest:
    raise ValueError("Mesh changed. Run the audit before rendering.")
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(source))
(bpy.data.objects.get("Instrument") or bpy.data.objects["Twin drive"]).scale = (1, 1, 1)
s = bpy.context.scene
s.world = bpy.data.worlds.new("Studio")
s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.42, 0.44, 0.49, 1)
s.render.engine = "CYCLES"
s.cycles.samples = int(os.environ.get("SAMPLES", 2))
s.cycles.max_bounces = int(os.environ.get("BOUNCES", 3))
s.cycles.use_denoising = not os.environ.get("NO_DENOISE")
if os.environ.get("METAL"):
    pref = bpy.context.preferences.addons["cycles"].preferences
    pref.compute_device_type = "METAL"
    devices = pref.get_devices_for_type("METAL")
    assert any(d.type == "METAL" for d in devices)
    for device in devices:
        device.use = device.type == "METAL"
    s.cycles.device = "GPU"
    s.cycles.denoising_use_gpu = True
if os.environ.get("PROOF_FAST"):
    s.cycles.denoising_prefilter = "FAST"
    s.cycles.denoising_quality = "BALANCED"
s.render.threads_mode = "FIXED"
s.render.threads = 6
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
s.render.image_settings.file_format = "JPEG"
s.render.image_settings.quality = 95
s.render.resolution_percentage = 100
s.render.film_transparent = False
s.render.use_persistent_data = True
cam = bpy.data.cameras.new("lens")
cam.type = "ORTHO"
cam.clip_end = 10000
o = bpy.data.objects.new("Cam", cam)
s.collection.objects.link(o)
s.camera = o
for xyz, w, d, energy in [
    ((-460, 670, 448), 490, 251, 3000000),
    ((670, 450, 122), 390, 218, 1450000),
    ((250, -699, 489), 600, 285, 4000000),
    ((-550, -128, 536), 310, 440, 1200000),
    ((-240, 579, -530), 230, 402, 1120000),
    ((130, -243, -719), 240, 338, 1250000),
]:
    a = bpy.data.lights.new("Box", "AREA")
    a.energy = energy
    a.size = w
    a.shape = "RECTANGLE"
    a.size_y = d
    e = bpy.data.objects.new("Lamp", a)
    s.collection.objects.link(e)
    e.location = xyz
    e.rotation_euler = (-e.location).to_track_quat("-Z", "Y").to_euler()


if id == "rane-twelve-mkii":
    a = bpy.data.lights.new("Service inspection strip", "AREA")
    a.energy = 168000
    a.size = 218
    a.shape = "RECTANGLE"
    a.size_y = 72
    e = bpy.data.objects.new("Underlight", a)
    s.collection.objects.link(e)
    e.location = (0, 218, -163)
    e.rotation_euler = (Vector((0, 92, -54)) - e.location).to_track_quat("-Z", "Y").to_euler()
bpy.context.view_layer.update()


def font(size):
    for name in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


t1, t2, t3 = font(24), font(17), font(14)
parts = []
eyes = ["left high", "straight on", "right low"]
angles = [(-32, 6), (0, 0), (32, -5)]
if any(spec["face"] == "underside" for spec in dev["parts"]):
    angles = [(-18, -52), (0, -35), (18, -57)]
    eyes = ["left below", "central below", "right below"]
views = []
for face, vec in [
    ("underside", (0, 1, 0)),
    ("rear", (0, 1, 0)),
    ("front", (0, -1, 0)),
    ("left", (-1, 0, 0)),
    ("right", (1, 0, 0)),
]:
    normal = Vector(vec)
    up = Vector((0, 0, 1))
    side = up.cross(normal)
    rows = []
    for spec in dev["parts"]:
        if spec["face"] != face:
            continue
        anchor = bpy.data.objects[spec["id"]].matrix_world.translation.copy()
        target = anchor + normal * max(0, spec["peak"] * 0.43)
        span = max(51, 1.52 * spec["spanX"], 1.95 * spec["spanZ"])
        if face == "underside":
            span = 74
            target -= up * (16 if spec["id"] == "under.power" else 10)
        rows.append((spec, target, span, []))
    if not rows:
        continue
    rows.sort(key=lambda row: (round(row[1].dot(side), 1), -row[1].z))
    for angle, height in angles:
        direction = (
            normal + side * math.tan(math.radians(angle)) + up * math.tan(math.radians(height))
        ).normalized()
        rotation = (-direction).to_track_quat("-Z", "Y")
        horizontal, vertical = rotation @ Vector((1, 0, 0)), rotation @ Vector((0, 1, 0))

        # Constrain frame to the photographed bank. Include enough outside for all crops.
        def fit(axis, ratio):
            lo = min(v.dot(axis) - span * ratio / 2 for spec, v, span, _ in rows)
            hi = max(v.dot(axis) + span * ratio / 2 for spec, v, span, _ in rows)
            return (lo + hi) / 2, math.ceil((hi - lo) * args.ppm) + 4

        xmid, w = fit(horizontal, 1)
        ymid, h = fit(vertical, 0.75)
        o.location = horizontal * xmid + vertical * ymid + direction * 1300
        o.rotation_euler = rotation.to_euler()
        cam.ortho_scale = max(w, h) / args.ppm
        s.render.resolution_x = w
        s.render.resolution_y = h
        s.render.filepath = str(folder / f"{face}.{angle}.jpg")
        bpy.ops.render.render(write_still=True)
        with Image.open(s.render.filepath) as frame:
            for spec, v, span, crops in rows:
                x = w / 2 + (v.dot(horizontal) - xmid) * args.ppm
                y = h / 2 - (v.dot(vertical) - ymid) * args.ppm
                dw = span * args.ppm / 2
                dh = dw * 0.75
                crop = frame.crop(tuple(round(q) for q in (x - dw, y - dh, x + dw, y + dh)))
                crop.save(folder / f"{spec['id']}.{angle}.jpg", quality=96)
                crops.append(crop)
    parts.extend(rows)
for start in range(0, len(parts), 4):
    batch = parts[start : start + 4]
    sheet = Image.new("RGB", (1264, 94 + 344 * len(batch)), "#e9edf1")
    draw = ImageDraw.Draw(sheet)
    name = f"sheet-{start//4+1:02}.jpg"
    draw.text((20, 10), dev["id"].upper(), font=t1, fill="#122432")
    draw.text(
        (1244, 14),
        f"{start+1:02}–{start+len(batch):02} / {len(parts)}    ·    {digest[:12]}",
        font=t2,
        fill="#3b5065",
        anchor="ra",
    )
    for j, label in enumerate(eyes):
        draw.text((20 + j * 412, 45), label.upper(), font=t3, fill="#49617a")
    for i, (spec, v, span, crops) in enumerate(batch):
        y = 73 + i * 344
        draw.text(
            (20, y), f"{start+i+1:02}   {spec['id']}   /   {spec['style']}", font=t2, fill="#102d45"
        )
        draw.text(
            (1244, y),
            f"{spec['spanX']:g} × {spec['spanZ']:g} mm    ·    view {span:.1f} mm    ·    {spec['hits']}/17 rays",
            font=t2,
            fill="#39546f",
            anchor="ra",
        )
        for j, crop in enumerate(crops):
            sheet.paste(crop.resize((400, 300), Image.Resampling.LANCZOS), (20 + j * 412, y + 27))
        views.append(
            dict(id=spec["id"], face=spec["face"], style=spec["style"], sheet=name, row=i + 1)
        )
    sheet.save(folder / name, quality=95)
(folder / "index.json").write_text(
    json.dumps(
        dict(
            source=source.name,
            sha256=digest,
            views=views,
            angles=angles,
            pixelsPerMillimetre=args.ppm,
            samples=s.cycles.samples,
        ),
        indent=2,
    )
    + "\n"
)

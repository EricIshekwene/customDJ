"""Render knob and switch closeups from a built GLB, never from a vendor asset."""

import argparse
import hashlib
import json
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector

HERE = Path(__file__).resolve().parent


def stage(model, args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(model))
    bpy.data.objects["Instrument"].scale = (1, 1, 1)
    scene = bpy.context.scene
    scene.world = bpy.data.worlds.new("Inspection gray")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes.get("Background").inputs["Color"].default_value = (
        0.36,
        0.39,
        0.47,
        1.0,
    )
    for i, (pos, w, h, power) in enumerate(
        [
            ((-360, -452, 728), 715, 355, 3950000),
            ((490, 130, 312), 321, 142, 1900000),
            ((-328, 697, 217), 478, 154, 2050000),
            ((243, -721, 199), 762, 198, 1800000),
        ]
    ):
        l = bpy.data.lights.new("Area", type="AREA")
        l.energy = power
        l.shape = "RECTANGLE"
        l.size = w
        l.size_y = h
        obj = bpy.data.objects.new(f"Light {i}", l)
        scene.collection.objects.link(obj)
        obj.location = pos
        obj.rotation_euler = (-obj.location).to_track_quat("-Z", "Y").to_euler()
    cam = bpy.data.cameras.new("Inspection")
    cam.type = "ORTHO"
    cam.clip_start = 0.1
    cam.clip_end = 12000
    camera = bpy.data.objects.new("Inspection", cam)
    scene.collection.objects.link(camera)
    scene.camera = camera
    scene.render.engine = "CYCLES"
    scene.cycles.samples = args.samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 2
    scene.render.use_persistent_data = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = args.threads
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 96
    scene.render.resolution_percentage = 100
    scene.render.resolution_x = args.width
    scene.render.resolution_y = round(args.width * 0.83)
    bpy.context.view_layer.update()
    return scene


def groups(dev, items, mode):
    if mode == "transport":
        single = [name for name in ("transport.cue", "transport.play", "deck.cue", "deck.play_pause") if name in items]
        if single:
            yield "transport", single, 53
        for side in ("left","right"):
            keys = [f"deck_{side}.{key}" for key in ("cue","play","play_pause") if f"deck_{side}.{key}" in items]
            if keys:
                yield "transport-" + side, keys, 53
        return
    if mode == "cluster":
        for k in items:
            if (
                dev in ("prime-2", "prime-4-plus", "denon-dj-prime-4")
                and k == "mixer.browse"
                or dev == "prime-go-plus"
                and k == "browse.encoder"
                or k in ("screen_panel.browse", "screen_pod.browse")
            ):
                yield "browse", [k], 115
        return
    if dev == "ddj-flx10":
        for face in ("deck_left", "deck_right"):
            yield face + "-browse", [face + ".browse", face + ".jog_feel"], 138
        for k in ("fx.beat_fx_select", "mixer.trim_ch1", "deck_left.jog_feel"):
            if k in items:
                yield k, [k], 78
    remain = dict(items)
    while remain:
        k = min(remain, key=lambda n: (remain[n]["y"], remain[n]["x"]))
        x, y = remain[k]["x"], remain[k]["y"]
        near = [n for n, r in remain.items() if -43 <= r["x"] - x <= 70 and abs(r["y"] - y) <= 80]
        for n in near:
            del remain[n]
        yield k + "-group", near, 98


def shoot(model, args):
    out = args.out / model.stem
    out.mkdir(parents=True, exist_ok=True)
    fingerprint = hashlib.sha256(model.read_bytes()).hexdigest()
    if (
        args.resume
        and (out / "index.json").exists()
        and json.loads((out / "index.json").read_text())["sha256"] == fingerprint
    ):
        return
    d = json.loads((HERE.parents[1] / "device-dossiers" / model.stem / "dossier.json").read_text())
    items = {
        p["id"]: p
        for p in d["top_panel"]["controls"]
        if p["type"] in (("button",) if args.mode == "transport" else ("knob", "encoder", "rotary_switch", "switch"))
    }
    if not items:
        return
    scene = stage(model, args)
    obj = scene.camera
    cam = obj.data
    metadata = []
    for j, (key, keys, span) in enumerate(groups(model.stem, items, args.mode)):
        pts = [bpy.data.objects[k].matrix_world.translation.copy() for k in keys]
        for side, vector in [
            ("top", (0, 0, 1)),
            ("angle", (0.37 if j % 2 == 0 else -0.37, -0.71, 1.32)),
        ]:
            if side == "top" and args.mode == "dials" and not args.paired:
                continue
            q = (
                Quaternion((1, 0, 0, 0))
                if side == "top"
                else (-Vector(vector)).to_track_quat("-Z", "Y")
            )
            boxes = [q.inverted() @ v for v in pts]
            lo = Vector(min(v[i] for v in boxes) for i in range(3))
            hi = Vector(max(v[i] for v in boxes) for i in range(3))
            camera_center = (lo + hi) * 0.5
            if side == "angle":
                camera_center.y += 1.0 if args.mode == "transport" else 4.0
            target = q @ camera_center
            obj.rotation_euler = q.to_euler()
            obj.location = target + Vector(vector) * 880
            mx, my = (34, 39) if args.mode == "transport" else (64, 62)
            cam.ortho_scale = max(span, hi.x - lo.x + mx, (hi.y - lo.y + my) / 0.83)
            file = out / f"{key}-{side}.jpg"
            scene.render.filepath = str(file)
            bpy.ops.render.render(write_still=True)
            metadata.append(
                dict(file=file.name, targets=keys, widthMm=round(cam.ortho_scale, 3), view=side)
            )
    (out / "index.json").write_text(json.dumps(dict(sha256=fingerprint, views=metadata), indent=2))
    print("FINISHED", model.stem, len(metadata), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--models", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--mode", default="dials", choices=["dials", "cluster", "transport"])
    p.add_argument("--paired", action="store_true")
    p.add_argument("--resume", action="store_true")
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--samples", type=int, default=4)
    p.add_argument("--width", type=int, default=1100)
    p.add_argument("ids", nargs="+")
    args = p.parse_args()
    for dev in args.ids:
        shoot(args.models / (dev + ".glb"), args)


if __name__ == "__main__":
    main()

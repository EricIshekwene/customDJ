"""Pack a 24 fps, 6.5 second editable Cycles product study from a native master.

Use the same bpy 5.3.1 environment and Node dependencies as studio/factory.
Set MOTION_OUT to an absolute output directory next to factory and inspection.
The optional FOUR and PERFORMER variables identify the native source .blend
files if they live elsewhere. Only the derived project is saved.

    "$BP" shoot.py performer --build --metal
    "$BP" shoot.py four --build --metal
    node contact.mjs
    "$BP" check.py performer four

These commands build native projects and render intermediate samples. Pass
--frames '' while building to omit test frames. In Blender, play the timeline
in camera view to follow the five cuts. The LCD frame atlas uses constant
offset keys. The emissive faces and transparent glass are separate objects.
Use rendered mode for faithful materials. All textures are packed.

    "$BP" shoot.py performer --movie --metal
    "$BP" shoot.py four --movie --metal
    "$BP" check.py performer four --video
    node contact.mjs --movie

The movie stage needs ffmpeg with libx264. Validation also needs ffprobe.
Leave out --metal for CPU rendering. The optional --resume flag continues a
stopped render of the same blend and settings. Each file has 156 actual
Cycles frames. Timing, gestures, lens thickness on the Four, the 150 ms
motor ramp and meter decay are design estimates. LCD content uses the local
demo PCM and wheel profiles. This produces silent H.264 MP4s and editable
keyframes, without a dynamic audio engine inside Blender.
"""

import argparse, hashlib, json, math, os, subprocess, time
from pathlib import Path
import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("MOTION_OUT", HERE / ".build")).resolve()
START, END, FPS = 1, 156, 24


def ease(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def pulse(f, start):
    return ease((f - start + 2) / 2) * (1 - ease((f - start - 1) / 3))


def key(o, path, idx, val, f):
    getattr(o, path)[idx] = val
    o.keyframe_insert(data_path=path, index=idx, frame=f)


def linear(action, mode="LINEAR"):
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for curve in bag.fcurves:
                    for pt in curve.keyframe_points:
                        pt.interpolation = mode


def look(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()


def link(o):
    bpy.context.scene.collection.objects.link(o)
    return o


def isolated(o, i):
    slot = o.material_slots[i]
    original = slot.material
    slot.link = "OBJECT"
    slot.material = original.copy()
    return slot.material


def glass(parent):
    # The Four includes a stationary acrylic bezel. The 0.16 mm transparent
    # top layer occupies the remaining step between its pixels and the rim.
    bpy.ops.mesh.primitive_cylinder_add(vertices=120, radius=24.941, depth=0.16)
    obj = bpy.context.object
    obj.name = "Cover glass • " + parent.name
    obj.parent = parent
    obj.location = (0, 0, 13.302)
    mat = bpy.data.materials.new("Optical cover")
    mat.use_nodes = True
    node = mat.node_tree.nodes.get("Principled BSDF")
    for param, val in [("Transmission Weight", 1), ("IOR", 1.486), ("Roughness", 0.047)]:
        node.inputs[param].default_value = val
    obj.data.materials.append(mat)
    return obj


def screen(o, path, take=None):
    mat = isolated(o, 0)
    tree = mat.node_tree
    bsdf = tree.nodes.get("Principled BSDF")
    image = next(n for n in tree.nodes if n.type == "TEX_IMAGE")
    image.image = bpy.data.images.load(str(path))
    image.image.pack()
    image.location = (-380, 340)
    image.extension = "EXTEND"
    image.interpolation = "Linear"
    tree.links.new(image.outputs[0], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = 1.52 if take else 1.0
    bsdf.inputs["Roughness"].default_value = 0.55 if take else 0.225
    for wire in list(bsdf.inputs["Base Color"].links):
        tree.links.remove(wire)
    bsdf.inputs["Base Color"].default_value = (0.002, 0.002, 0.003, 1)
    if take:
        cols, rows = take["cols"], take["rows"]
        uv = tree.nodes.new("ShaderNodeTexCoord")
        uv.location = (-973, 365)
        jump = tree.nodes.new("ShaderNodeVectorMath")
        jump.operation = "MULTIPLY_ADD"
        jump.name = "LCD Frame"
        jump.label = "One tile per frame"
        jump.location = (-680, 314)
        tree.links.new(uv.outputs["UV"], jump.inputs[0])
        tree.links.new(jump.outputs[0], image.inputs["Vector"])
        jump.inputs[1].default_value = (1 / cols, 1 / rows, 1)
        off = jump.inputs[2]
        for f in range(1, END + 1):
            i = f - 1
            off.default_value = (i % cols / cols, 1 - (i // cols + 1) / rows, 0)
            off.keyframe_insert(data_path="default_value", frame=f)
        linear(tree.animation_data.action, "CONSTANT")


def controls(take, root, motor):
    objects = bpy.data.objects
    for side, deck in [("L", "deck_left"), ("R", "deck_right")]:
        player = deck + (".platter" if motor else ".jog")
        rotor = objects["Rotor." + side if motor else "Rotor:" + player]
        if not motor:
            glass(objects[player])
        screen(objects["LCD." + side if motor else "Pixels:" + player], root / (side + ".png"), take)
        screen(
            objects["OLED." + side if motor else "Pixels:" + deck + ".pad_display"],
            root / ("pads-" + side + ".png"),
        )
        for f, transport in enumerate(take[side], 1):
            key(rotor, "rotation_euler", 2, -transport["rotor"], f)
        linear(rotor.animation_data.action)
    screen(objects["OLED.FX" if motor else "Pixels:mixer.fx_display"], root / "effect.png")
    for n, on, dz in [
        ("deck_left.start_stop" if motor else "deck_left.play", 35, 1.39),
        ("deck_left.pad_2", 48, 1.28),
    ]:
        for o in objects[n].children:
            if o.name.startswith(("Key retainer", "Key reveal", "Cap reveal")):
                continue
            z = o.location.z
            for f in range(on - 3, on + 6):
                key(o, "location", 2, z - dz * pulse(f, on), f)
            for i, slot in enumerate(o.material_slots):
                if not slot.material.name.startswith(("Diffuser", "Diode")):
                    continue
                a = isolated(o, i)
                strength = a.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
                base = strength.default_value
                for f in range(on - 4, on + 11):
                    strength.default_value = base + 2.9 * pulse(f, on)
                    strength.keyframe_insert(data_path="default_value", frame=f)
    faders = [
        objects[("" if motor else "Cap:") + "mixer." + n]
        for n in ("fader_ch1", "fader_ch2", "crossfader")
    ]
    # The V3 Performer cap references the deck datum, while the Four cap
    # is relative to its own slot midpoint. Neither translation moves a slot.
    center = -102.886 if motor else 0
    leds = []
    for o in objects:
        if not o.name.startswith("LED.mixer."):
            continue
        _, _, bank, col, index = o.name.split(".")
        mat = isolated(o, 0)
        mat.name = "Signal " + bank + " " + col + " " + index
        node = mat.node_tree.nodes.get("Principled BSDF")
        base = node.inputs["Base Color"]
        strength = node.inputs["Emission Strength"]
        tint = (
            (0.032, 0.88, 0.22, 1)
            if int(index) < 5
            else (1, 0.44, 0.028, 1)
            if int(index) < 7
            else (1, 0.031, 0.011, 1)
        )
        node.inputs["Emission Color"].default_value = tint
        leds.append((bank, int(col), int(index), base, strength, tint))
    peak = [0, 0]
    for f in range(1, END + 1):
        lift = ease((f - 96) / 12)
        drop = ease((f - 111) / 10)
        cross = ease((f - 103) / 13)
        left = 0.35 + 0.58 * lift
        right = 0.92 - 0.69 * drop
        fade = 0.89 - 0.78 * cross
        for i, t in enumerate([left, right]):
            key(faders[i], "location", 1, center + 45 * (t - 0.5), f)
        key(faders[2], "location", 0, 45 * (fade - 0.5), f)
        for side in range(2):
            peak[side] = max(peak[side] * 0.786, take["LR"[side]][f - 1]["level"])
        output = math.hypot(
            math.cos(fade * math.pi / 2) * peak[0] * left,
            math.sin(fade * math.pi / 2) * peak[1] * right,
        )
        for bank, col, idx, b, level, tint in leds:
            amplitude = {
                "ch1_meter": peak[0],
                "ch2_meter": peak[1],
                "main_meter": output * (1 - 0.048 * col),
            }.get(bank, 0)
            x = min(1, max(0, amplitude * 9.3 - idx))
            level.default_value = x * 2.1
            level.keyframe_insert(data_path="default_value", frame=f)
            b.default_value = tuple(0.009 + 0.08 * x * a for a in tint[:3]) + (1,)
            b.keyframe_insert(data_path="default_value", frame=f)


def studio(s, z, ground):
    for o in list(bpy.data.objects):
        if o.type in ("LIGHT", "CAMERA") or o.name == "Backdrop":
            bpy.data.objects.remove(o, do_unlink=True)
    world = bpy.data.worlds.new("Deep graphite")
    s.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.115, 0.14, 0.19, 1)
    bpy.ops.mesh.primitive_plane_add(size=12000, location=(0, 0, ground - 0.12))
    floor = bpy.context.object
    floor.name = "Sweep"
    mat = bpy.data.materials.new("Stage • satin graphite")
    mat.use_nodes = True
    p = mat.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.012, 0.016, 0.024, 1)
    p.inputs["Roughness"].default_value = 0.465
    p.inputs["Metallic"].default_value = 0.16
    floor.data.materials.append(mat)
    for name, xyz, w, h, power, col in [
        ("Book light", (-695, -512, 786), 772, 456, 4800000, (0.99, 0.98, 1)),
        ("Long edge", (134, 625, 257), 927, 72, 3750000, (0.56, 0.733, 1)),
        ("Kicker", (784, 93, 328), 421, 159, 2810000, (0.73, 0.87, 1)),
        ("Warm strip", (-765, 214, 177), 540, 81, 2180000, (1, 0.729, 0.49)),
        ("Fill", (241, -747, 192), 639, 369, 1250000, (0.85, 0.92, 1)),
    ]:
        data = bpy.data.lights.new(name, "AREA")
        data.shape = "RECTANGLE"
        data.size = w
        data.size_y = h
        data.energy = power
        data.color = col
        light = link(bpy.data.objects.new(name, data))
        light.location = (xyz[0], xyz[1], z + xyz[2])
        look(light, (0, 0, z))


def cameras(s, z):
    # All positions are measured in native millimeters about the deck datum.
    cuts = [
        (
            1,
            28,
            "I    Establish",
            ((-554, -1144, 862), (0, -34, -29), 52),
            ((-406, -1065, 913), (-8, -37, -24), 53),
        ),
        (
            29,
            56,
            "II   Trigger",
            ((-423, -375, 167), (-313, -139, 3), 51),
            ((-366, -350, 169), (-301, -146, 3), 52),
        ),
        (
            57,
            94,
            "III  Platter",
            ((-402, -214, 238), (-268, 42, 14), 65),
            ((-267, -165, 294), (-268, 42, 14), 72),
        ),
        (
            95,
            124,
            "IV   Transition",
            ((125, -322, 167), (-2, -119, 6), 48),
            ((21, -305, 160), (0, -128, 6), 51),
        ),
        (
            125,
            156,
            "V    Reveal",
            ((310, -970, 954), (0, -45, -21), 50),
            ((414, -1180, 1047), (0, -33, -23), 54),
        ),
    ]
    s.timeline_markers.clear()
    for first, last, name, a, b in cuts:
        lens = bpy.data.cameras.new(name)
        lens.clip_start = 1
        lens.clip_end = 10000
        lens.sensor_width = 36
        cam = link(bpy.data.objects.new(name, lens))
        for f in range(first, last + 1):
            t = (f - first) / (last - first)
            t = 0.54 * t + 0.46 * ease(t)
            xyz = Vector(a[0]).lerp(Vector(b[0]), t)
            xyz.z += z
            target = Vector(a[1]).lerp(Vector(b[1]), t)
            target.z += z
            cam.location = xyz
            look(cam, target)
            cam.keyframe_insert(data_path="location", frame=f)
            cam.keyframe_insert(data_path="rotation_euler", frame=f)
            lens.lens = a[2] + t * (b[2] - a[2])
            lens.keyframe_insert(data_path="lens", frame=f)
        marker = s.timeline_markers.new(name, frame=first)
        marker.camera = cam
        if first == 1:
            s.camera = cam


def build(variant):
    motor = variant == "performer"
    master = Path(
        os.environ.get(
            variant.upper(),
            ROOT.parent
            / (
                "inspection/performer/build/Twin.blend"
                if motor
                else "factory/build/rane-four/rane-four.blend"
            ),
        )
    ).resolve()
    root = ROOT / variant
    root.mkdir(parents=True, exist_ok=True)
    path = root / (variant + ".blend")
    assert master != path.resolve()
    subprocess.run(["node", str(HERE / "screens.mjs"), variant, str(root)], check=True)
    take = json.loads((root / "take.json").read_text())
    assert take["fps"] == FPS and take["frameCount"] == END
    bpy.ops.wm.open_mainfile(filepath=str(master))
    s = bpy.context.scene
    s.frame_start = START
    s.frame_end = END
    s.render.fps = FPS
    s["sourceSHA256"] = hashlib.sha256(master.read_bytes()).hexdigest()
    s["transport"] = "33 1/3 RPM" if motor else "Passive touch jog"
    s.frame_set(START)
    controls(take, root, motor)
    z = 90.5 if motor else 0
    studio(s, z, 0 if motor else -87.835)
    cameras(s, z)
    s.render.engine = "CYCLES"
    s.render.resolution_x = 1280
    s.render.resolution_y = 720
    s.render.resolution_percentage = 100
    s.cycles.samples = 12
    s.cycles.max_bounces = 5
    s.cycles.diffuse_bounces = 1
    s.cycles.glossy_bounces = 2
    s.cycles.transmission_bounces = 5
    s.cycles.use_denoising = True
    s.cycles.use_animated_seed = False
    s.cycles.sample_clamp_indirect = 6
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = "//frames/"
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    s.view_settings.exposure = 0.32
    s.frame_set(1)
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            v = area.spaces.active
            v.region_3d.view_perspective = "CAMERA"
            v.clip_start = 0.1
            v.clip_end = 10000
            v.shading.color_type = "TEXTURE"
            v.overlay.show_overlays = False
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
    print("SAVED", path, s["sourceSHA256"], flush=True)


def render(variant, opt):
    root = ROOT / variant
    bpy.ops.wm.open_mainfile(filepath=str(root / (variant + ".blend")))
    s = bpy.context.scene
    s.render.use_persistent_data = True
    s.render.resolution_x = opt.width
    s.render.resolution_y = round(opt.width * 9 / 16)
    s.render.threads_mode = "FIXED"
    s.render.threads = opt.threads
    s.cycles.samples = opt.samples
    if opt.metal:
        c = bpy.context.preferences.addons["cycles"].preferences
        c.compute_device_type = "METAL"
        devices = c.get_devices_for_type("METAL")
        assert any(d.type == "METAL" for d in devices)
        for d in devices:
            d.use = d.type == "METAL"
    s.cycles.device = "GPU" if opt.metal else "CPU"
    path = root / ("frames" if opt.movie else "checks")
    path.mkdir(exist_ok=True)
    s.render.image_settings.file_format = "JPEG"
    s.render.image_settings.quality = 96
    frames = list(range(1, END + 1)) if opt.movie else [int(i) for i in opt.frames.split(",")]
    for f in frames:
        image = path / ("%04d.jpg" % f)
        if opt.resume and image.exists():
            continue
        t = time.monotonic()
        s.frame_set(f)
        s.camera = max((m for m in s.timeline_markers if m.frame <= f), key=lambda m: m.frame).camera
        s.render.filepath = str(image)
        bpy.ops.render.render(write_still=True)
        print("FRAME", variant, f, round(time.monotonic() - t, 3), flush=True)
    if opt.movie:
        # Cycles JPEGs are full-range BT.601. ffmpeg 9 can preserve their
        # full-range flag even with -pix_fmt yuv420p unless it is rescaled.
        output = root / (variant + ".mp4")
        temporary = root / (variant + ".next.mp4")
        subprocess.run(
            [
                "ffmpeg",
                "-loglevel",
                "error",
                "-y",
                "-framerate",
                str(FPS),
                "-start_number",
                "1",
                "-i",
                str(path / "%04d.jpg"),
                "-frames:v",
                str(END),
                "-an",
                "-vf",
                "scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,"
                "setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                "-color_range",
                "tv",
                "-colorspace",
                "bt709",
                "-color_primaries",
                "bt709",
                "-color_trc",
                "bt709",
                "-pix_fmt",
                "yuv420p",
                "-c:v",
                "libx264",
                "-crf",
                "16",
                "-movflags",
                "+faststart",
                str(temporary),
            ],
            check=True,
        )
        temporary.replace(output)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("variant", choices=["four", "performer"])
    p.add_argument("--build", action="store_true")
    p.add_argument("--metal", action="store_true")
    p.add_argument("--samples", type=int, default=16)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--threads", type=int, default=7)
    p.add_argument("--frames", default="1,28,35,48,70,78,108,125,156")
    p.add_argument("--movie", action="store_true")
    p.add_argument("--resume", action="store_true")
    opt = p.parse_args()
    if opt.width <= 0 or opt.samples < 1 or (opt.movie and opt.width % 32):
        p.error(
            "Provide positive samples and width. Movie width must be a multiple of 32 for 16:9 YUV420."
        )
    if opt.build:
        build(opt.variant)
    if opt.movie or opt.frames:
        render(opt.variant, opt)

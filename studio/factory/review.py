"""Render intermediate Cycles proofs with repeatable views from the same assembly."""

import bpy, sys, os
from datum import Device, OUT, PRIMARY
from mathutils import Vector


def look(o, at):
    o.rotation_euler = (Vector(at) - o.location).to_track_quat("-Z", "Y").to_euler()


def stage(d, view):
    source = d.home / (d.id + ".blend")
    if source.exists() and not os.getenv("FROM_GLB"):
        bpy.ops.wm.open_mainfile(filepath=str(source))
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.gltf(filepath=str(OUT / "dist" / (d.id + ".glb")))
        bpy.data.objects["Instrument"].scale = (1, 1, 1)
    s = bpy.context.scene
    s.world = bpy.data.worlds.new("Studio")
    s.world.use_nodes = True
    s.world.node_tree.nodes.get("Background").inputs["Color"].default_value = (0.32, 0.34, 0.41, 1)
    for i, (xyz, w, h, power, col) in enumerate(
        [
            ((-382, -423, 790), 730, 401, 5700000, (1, 0.97, 0.95)),
            ((700, 280, 438), 480, 172, 2600000, (0.88, 0.91, 1)),
            ((-430, 789, 235), 517, 242, 2600000, (0.93, 0.97, 1)),
            ((210, -769, 201), 815, 267, 1700000, (0.98, 0.97, 1)),
        ]
    ):
        data = bpy.data.lights.new("Panel", "AREA")
        data.energy = power
        data.color = col
        data.shape = "RECTANGLE"
        data.size = w
        data.size_y = h
        o = bpy.data.objects.new("Softbox", data)
        s.collection.objects.link(o)
        o.location = xyz
        look(o, (0, 0, 0))
    bpy.ops.mesh.primitive_plane_add(size=10000, location=(0, 0, -d.H - 0.06))
    floor = bpy.context.object
    ma = bpy.data.materials.new("Studio floor")
    ma.diffuse_color = (0.66, 0.7, 0.74, 1)
    floor.data.materials.append(ma)
    cam = bpy.data.cameras.new("Review")
    cam.clip_start = 0.1
    cam.clip_end = 20000
    obj = bpy.data.objects.new("Camera", cam)
    s.collection.objects.link(obj)
    s.camera = obj
    s.render.engine = "CYCLES"
    s.cycles.samples = int(os.environ.get("SAMPLES", "6"))
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 4
    s.render.threads_mode = "FIXED"
    s.render.threads = 6
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    s.render.image_settings.file_format = "JPEG"
    s.render.image_settings.quality = 94
    s.render.resolution_percentage = 100
    path = OUT / "check"
    path.mkdir(exist_ok=True, parents=True)
    w = int(os.getenv("PIXELS", "1000"))
    y = 33.3 if d.id == "cdj-3000x" else 39 if d.id == "opus-quad" else 15 if d.id == "cdj-3000" else 0
    cam.type = "ORTHO"
    if view == "top":
        y = max(y, max((c.get("d", 0) * 0.5 - c["y"] for c in d.deck if c.get("d")), default=0) * 0.5)
    if view in ("keys", "iso", "sectors", "lip"):
        x,y,span,delta={
            "keys":(32.13,335.48,94,(-710,-1000,552)),
            "lip":(32.13,358.37,56,(0,-1200,157)),
            "iso":(339.91,226.45,44,(0,-305,1190)),
            "sectors":(449.67,181.1,63,(0,-482,1390)),
        }[view]
        target=Vector((x-d.W/2,d.D/2-y,1.4))
        obj.location=target+Vector(delta)
        look(obj,target)
        cam.ortho_scale=span
        s.render.resolution_x=w
        s.render.resolution_y=round(w*(.55 if view=="lip" else .81))
    elif view in (
        "wheel",
        "lamp",
        "bearing",
        "headshell",
        "transport",
        "jog",
        "cdj",
        "paddle",
        "meter",
        "hood",
    ):
        attr, role, span = {
            "lamp": ("id", "deck.stylus_light", 73),
            "wheel": ("type", "jog_wheel", 236),
            "cdj": ("id", "jog.wheel", 257),
            "paddle": ("id", "mixer.fx_lever_1", 135),
            "meter": ("id", "mixer.level_meter", 157),
            "hood": ("id", "hood.display", 268),
            "bearing": ("type", "tonearm", 167),
            "headshell": ("type", "headshell", 112),
            "transport": ("id", "deck_left.pad_display", 295),
            "jog": ("id", "deck_left.jog", 243),
        }[view]
        anchor = next(q for q in d.deck if q[attr] == role or view == "wheel" and q[attr] == "jog")
        target = Vector((anchor["x"] - d.W / 2, d.D / 2 - anchor["y"], 21))
        if view == "wheel":
            span = anchor["dia"] * 1.21
            target.z = anchor["h"] * 0.53
        if view == "lamp":
            target.z = 11.7
        if view == "transport":
            target.y -= 14
            target.z = 3
        obj.location = target + Vector(
            (580 if view == "bearing" else -590, -1200, 930 if view == "bearing" else 1380)
        )
        look(obj, target)
        cam.ortho_scale = span
        s.render.resolution_x = w
        s.render.resolution_y = round(w * 0.75)
    elif view == "top":
        obj.location = (0, y, 1800)
        look(obj, (0, y, 0))
        cam.ortho_scale = d.W * 1.06
        s.render.resolution_x = w
        s.render.resolution_y = int(w * (d.D + 2 * y + 36) / cam.ortho_scale)
    elif view in ("front", "rear"):
        obj.location = (0, 1600 if view == "rear" else -1600, -d.H * 0.36)
        look(obj, (0, 0, -d.H * 0.36))
        cam.ortho_scale = d.W * 1.08
        s.render.resolution_x = w
        s.render.resolution_y = int(w * (d.H + 92) / cam.ortho_scale)
    else:
        obj.location = (-800, -1750, 1690)
        look(obj, (0, y, -d.H * 0.29))
        cam.ortho_scale = d.W * 0.92 + (d.D + 2 * y) * 0.46 + 59
        s.render.resolution_x = w
        s.render.resolution_y = int(w * (d.W * 0.29 + (d.D + 2 * y) * 0.64 + 126) / cam.ortho_scale)
    if s.render.resolution_y > s.render.resolution_x:
        cam.ortho_scale *= s.render.resolution_y / s.render.resolution_x
    s.render.filepath = str(path / (d.id + "-" + view + ".jpg"))
    if view == "preview":
        path = OUT / "preview"
        path.mkdir(exist_ok=True, parents=True)
        bpy.context.view_layer.update()
        # Orthographic projection measured from object bounding boxes after importing the released GLB.
        rot = obj.matrix_world.inverted()
        pts = [
            rot @ o.matrix_world @ Vector(corner)
            for o in s.objects
            if o.type == "MESH" and o != floor
            for corner in o.bound_box
        ]
        lx = min(p.x for p in pts)
        rx = max(p.x for p in pts)
        ly = min(p.y for p in pts)
        ry = max(p.y for p in pts)
        cam.ortho_scale = max(rx - lx, (ry - ly) * 1.5) * 1.085
        obj.location += obj.rotation_euler.to_matrix() @ Vector(((lx + rx) / 2, (ly + ry) / 2, 0))
        s.render.resolution_x = w
        s.render.resolution_y = round(w / 1.5)
        s.render.filepath = str(path / (d.id + ".jpg"))
        s.render.image_settings.quality = 91
        ma.diffuse_color = (0.86, 0.91, 0.99, 1)
        s.view_settings.exposure = 0.49
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    for id in sys.argv[1:] or PRIMARY:
        for view in os.environ.get("VIEWS", "hero").split(","):
            stage(Device(id), view)

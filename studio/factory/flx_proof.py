import bpy, os, sys
from mathutils import Vector
from pathlib import Path
import argparse

parser = argparse.ArgumentParser(
    description="Render FLX10 connector and shell proofs from the assembled glTF."
)
parser.add_argument("source", type=Path)
parser.add_argument("folder", type=Path)
args = parser.parse_args()
folder = args.folder
folder.mkdir(exist_ok=True)
source = args.source
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(source))
bpy.data.objects["Instrument"].scale = (1, 1, 1)
s = bpy.context.scene
s.world = bpy.data.worlds.new("Studio")
s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.42, 0.44, 0.49, 1)
s.render.engine = "CYCLES"
s.cycles.samples = int(os.environ.get("SAMPLES", 4))
s.cycles.max_bounces = 3
s.cycles.use_denoising = True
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


def shoot(label, xyz, delta, span, w, h):
    if os.environ.get("VIEWS") and label not in os.environ["VIEWS"].split(","):
        return
    o.location = Vector(xyz) + Vector(delta)
    o.rotation_euler = (-Vector(delta)).to_track_quat("-Z", "Y").to_euler()
    cam.ortho_scale = span
    s.render.resolution_x = w
    s.render.resolution_y = h
    s.render.filepath = str(folder / (label + ".jpg"))
    bpy.ops.render.render(write_still=True)


shoot("rear", (0, 195, -15), (0, 1000, 0), 748, 2430, 314)
shoot("front", (0, -195, -15), (0, -1000, 0), 748, 1690, 225)
for x, span, label in [
    (163, 164, "master"),
    (347, 207, "inputs"),
    (479, 95, "digital"),
    (627, 174, "power"),
]:
    for n, v in [("left", (510, 1120, 182)), ("right", (-600, 1170, -138))]:
        shoot(label + "-" + n, (358 - x, 195, -26), v, span, 930, 530 if span < 104 else 371)
shoot("phones", (-83, -195, -21), (620, -1060, 172), 83, 790, 412)
shoot("phones-reverse", (-83, -195, -21), (-690, -1060, -140), 83, 790, 412)
for i, k in enumerate([-1, 1]):
    shoot(["left", "right"][i], (k * 358, 0, -13), (k * 1000, 0, 2), 417, 1240, 301)
    shoot(["grip-l", "grip-r"][i], (k * 338, 0, -42), (k * 800, 290, -769), 191, 870, 452)
shoot("bottom", (0, 0, -53), (0, -1, -1000), 757, 1190, 698)

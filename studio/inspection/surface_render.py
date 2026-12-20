"""Reproducible orthographic finish and legend probes from the actual GLB export."""

import argparse
from pathlib import Path

import bpy
from mathutils import Vector


def draw(source, output, width, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(source))
    scene = bpy.context.scene
    scene.world = bpy.data.worlds.new("Neutral")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes.get("Background").inputs["Color"].default_value = (0.34, 0.34, 0.34, 1)
    for pos, w, h, power in [
        ((-0.38, -0.42, 0.79), 0.73, 0.40, 6),
        ((0.70, 0.28, 0.44), 0.48, 0.17, 3),
        ((-0.43, 0.79, 0.24), 0.52, 0.24, 3),
        ((0.21, -0.77, 0.20), 0.82, 0.27, 2),
    ]:
        data = bpy.data.lights.new("Softbox", "AREA")
        data.energy = power
        data.shape = "RECTANGLE"
        data.size = w
        data.size_y = h
        panel = bpy.data.objects.new("Softbox", data)
        scene.collection.objects.link(panel)
        panel.location = pos
        panel.rotation_euler = (-Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    lens = bpy.data.cameras.new("Top")
    cam = bpy.data.objects.new("Top", lens)
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.location = (0, 0, 1)
    lens.type = "ORTHO"
    lens.ortho_scale = 0.8
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 5
    scene.render.resolution_x = width
    scene.render.resolution_y = width // 2
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "AgX"
    scene.render.filepath = str(output.resolve())
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("glb", type=Path)
    p.add_argument("png", type=Path)
    p.add_argument("--width", type=int, default=3200)
    p.add_argument("--samples", type=int, default=10)
    a = p.parse_args()
    draw(a.glb, a.png, a.width, a.samples)

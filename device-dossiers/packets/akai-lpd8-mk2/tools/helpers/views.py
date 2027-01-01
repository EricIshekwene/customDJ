import bpy, sys, math
from mathutils import Vector

bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
s = bpy.context.scene
ob = [o for o in s.objects if o.type == "MESH"]
P = [o.matrix_world @ Vector(c) for o in ob for c in o.bound_box]
lo = [min(p[i] for p in P) for i in range(3)]
hi = [max(p[i] for p in P) for i in range(3)]
print("BOUNDS", lo, hi, len(ob))
c = Vector([(a + b) / 2 for a, b in zip(lo, hi)])
W = hi[0] - lo[0]
cam = bpy.data.objects.new("v", bpy.data.cameras.new("v"))
s.collection.objects.link(cam)
s.camera = cam
cam.data.type = "ORTHO"
cam.data.clip_end = 1e5
for o in list(s.objects):
    if o.type == "LIGHT":
        bpy.data.objects.remove(o)
u = max(1e-6, W / 306)
for n, d, sc, w, h in (
    ("rear", (0, 1, 0), 320, 1600, 220),
    ("left", (-1, 0, 0), 90, 1350, 600),
    ("right", (1, 0, 0), 90, 1350, 600),
    ("bottom", (0, 0, -1), 320, 1600, 460),
):
    d = Vector(d)
    cam.location = c + d * 500 * u
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    if n == "bottom":
        cam.rotation_euler = (math.pi, 0, 0)
    cam.data.ortho_scale = sc * u
    s.render.resolution_x = w
    s.render.resolution_y = h
    s.render.resolution_percentage = 100
    L = bpy.data.objects.new("l", bpy.data.lights.new("l", "SUN"))
    L.data.energy = 3
    L.rotation_euler = cam.rotation_euler
    L.rotation_euler.x += 0.35
    s.collection.objects.link(L)
    s.render.filepath = sys.argv[2] + "/v_" + n + ".png"
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(L)

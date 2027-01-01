"""Put a unit together in Blender from its packet alone: parts.json says what each piece is, assembly.json where it goes.

  <python with bpy> assemble.py <packet folder> <out folder> [--camera HERO|auto] [--samples 24]
                                [--raw <private folder> --overlay <out.jpg>]
  (or: blender -b -P assemble.py -- <the same arguments>, when Blender's own Python has Pillow)

Writes <id>.blend with one object for each placed piece, named by its id and sharing one mesh for each part, and a picture. With
--camera the picture is taken with the solved camera of that source in references.json (auto: the best one), so it can be laid over
the maker's own picture; --raw and --overlay do that: our unit on top, the maker's picture below it, both mixed at the bottom.
--eye=x,y,z [--at=x,y,z] [--lens=mm] with --camera none: a view from any place, mm from the middle of the unit, y toward the rear, z from the desk.
--picture <file> takes that file instead of the original, for a camera that was solved on a lens-corrected copy.
Every size, outline, hole and place comes from the packet; a piece that cannot be made from it is reported. This is the test that a
packet is complete and right, and a starting scene with the right sizes. The fine shapes are still to be modelled.
"""

import hashlib
import json
import math
import re
import struct
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slope import Top

import bpy
import bmesh  # only there once bpy is loaded
import numpy as np
from mathutils import Matrix, Vector
from mathutils.geometry import delaunay_2d_cdt
from PIL import Image, ImageChops, ImageDraw, ImageFile, ImageFont

ImageFile.LOAD_TRUNCATED_IMAGES = True  # some shops send pictures whose last bytes are missing; they still show everything

WORDS = dict(
    black="#101012",
    white="#e8e8e8",
    silver="#b8babd",
    grey="#77787b",
    gray="#77787b",
    red="#d4202c",
    amber="#f59a1c",
    orange="#f07a1c",
    gold="#c9a14a",
    blue="#2a6fdb",
    green="#58c43c",
    nickel="#a9abae",
    steel="#9b9da1",
    chrome="#c4c6c9",
    brass="#b8923a",
    clear="#d8dade",
    yellow="#e8d22c",
    purple="#7a3fc0",
    pink="#e65a9a",
)
FONTS = (
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
)
SYMBOLS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Apple Symbols.ttf",
    "C:/Windows/Fonts/seguisym.ttf",
)
PX = 10  # printed artwork, pixels for each mm


def number(value):
    while isinstance(value, dict):
        value = value.get("v")
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def hexes(text):
    text = str(text or "")
    found = re.findall(r"#[0-9a-fA-F]{6}", text)
    return found or [WORDS[w] for w in re.findall(r"[a-z]+", text.lower()) if w in WORDS] or ["#1a1a1c"]


def linear(code):
    channel = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(channel(int(code[i : i + 2], 16) / 255) for i in (1, 3, 5)) + (1.0,)


# ---- shapes: each returns vertices and faces in mm, standing on z = 0, centred on x = y = 0 -----------------------------------
def rounded(w, d, r, steps=6, full=False):
    """full: always the same number of points, also where the corner has no radius left"""
    r = max(0.0, min(r, w / 2 - 1e-3, d / 2 - 1e-3))
    if full:
        r = max(r, 0.004)
    elif r < 0.02:
        return [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]
    corners = (
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
        (-w / 2 + r, -d / 2 + r, 180),
        (w / 2 - r, -d / 2 + r, 270),
    )
    return [
        (x + r * math.cos(math.radians(a + 90 * i / steps)), y + r * math.sin(math.radians(a + 90 * i / steps)))
        for x, y, a in corners
        for i in range(steps + 1)
    ]


def stack(rings, loop=False):
    """rings: lists of (x, y, z) with the same count, from the bottom to the top, closed at both ends; loop: the last one
    joins the first again (a ring with a hole)"""
    n = len(rings[0])
    if loop:
        m = len(rings)
        return [p for ring in rings for p in ring], [
            (k * n + i, k * n + (i + 1) % n, (k + 1) % m * n + (i + 1) % n, (k + 1) % m * n + i)
            for k in range(m)
            for i in range(n)
        ]
    faces = [tuple(range(n - 1, -1, -1))]
    for k in range(len(rings) - 1):
        faces += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    faces.append(tuple((len(rings) - 1) * n + i for i in range(n)))
    return [p for ring in rings for p in ring], faces


def box(w, d, h, r=0.0, bevel=0.0, z0=0.0):
    bevel = max(0.0, min(bevel, 0.45 * h, 0.2 * min(w, d)))
    level = lambda inset, z: [(x, y, z) for x, y in rounded(w - 2 * inset, d - 2 * inset, r - inset, full=r >= 0.02)]
    rings = [level(0, z0), level(0, z0 + h - bevel)]
    if bevel:
        rings.append(level(bevel, z0 + h))
    return stack(rings)


def shifted(shape, y):
    return [(a, b + y, c) for a, b, c in shape[0]], shape[1]


def lathe(outline, steps=96):
    """turned shape; an outline that ends where it began is a ring with a hole"""
    outline = [(max(r, 1e-3), z) for r, z in outline]
    loop = len(outline) > 3 and math.dist(outline[0], outline[-1]) < 1e-6
    outline = outline[:-1] if loop else outline
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(outline, outline[1:] + outline[:1])) < 0:
        outline = outline[::-1]
    return stack(
        [
            [(r * math.cos(2 * math.pi * i / steps), r * math.sin(2 * math.pi * i / steps), z) for i in range(steps)]
            for r, z in outline
        ],
        loop,
    )


def cylinder(dia, h, bevel=0.0, z0=0.0):
    bevel = max(0.0, min(bevel, 0.45 * h, 0.2 * dia))
    outline = [(dia / 2, z0), (dia / 2, z0 + h - bevel)] + ([(dia / 2 - bevel, z0 + h)] if bevel else [])
    return lathe(outline, 64)


def shrunk(points, levels):
    """an outline seen from above with stepped or leaning sides: every point moves in by the inset of its level"""
    if points[0] == points[-1]:
        points = points[:-1]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1])) > 0:
        points = points[::-1]  # clockwise with y toward the player, as stack() wants it after the flip below
    n, ways = len(points), []
    for i, (x, y) in enumerate(points):
        (ax, ay), (bx, by) = points[i - 1], points[(i + 1) % n]
        u, v = (x - ax, y - ay), (bx - x, by - y)
        a, b = math.hypot(*u) or 1.0, math.hypot(*v) or 1.0
        m = (u[1] / a + v[1] / b, -u[0] / a - v[0] / b)
        q = max(0.3, 1 + (u[0] * v[0] + u[1] * v[1]) / (a * b))
        ways.append((m[0] / q, m[1] / q))
    return stack([[(x + e * dx, -(y + e * dy), z) for (x, y), (dx, dy) in zip(points, ways)] for e, z in levels])


def prism(points, depth, across):
    """an outline in x and z (or y and z) pulled along the other direction"""
    if points[0] == points[-1]:
        points = points[:-1]
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1]))
    if (area > 0) == across:
        points = points[::-1]
    rings = [[(u, s * depth / 2, z) if across else (s * depth / 2, u, z) for u, z in points] for s in ((-1, 1))]
    return stack(rings)


def case(front, side, width, depth):
    """front [x, z] pulled along the depth, side [y, z] (y toward the player) pulled along the width; None = that outline is not given"""
    centred = lambda line: [(u - (max(q[0] for q in line) + min(q[0] for q in line)) / 2, z) for u, z in line]
    one = prism(centred(front), depth + (2 if side else 0), True) if front else None
    two = prism([(-u, z) for u, z in centred(side)], width + (2 if front else 0), False) if side else None
    return one, two


def flipped(shape):
    """from the packet's plan (y toward the player) to Blender's (y to the rear)"""
    return [(x, -y, z) for x, y, z in shape[0]], [f[::-1] for f in shape[1]]


def aimed(shape, at, axis=None, turn=0.0):
    """stand a shape on a point of the piece; axis = where its height points, turn = clockwise seen against it (packet axes)"""
    m = aim(axis or (0, 0, 1), turn)
    return [tuple(m @ Vector(v) + Vector((at[0], -at[1], at[2]))) for v in shape[0]], shape[1]


def aim(axis, turn=0.0):
    """rotation for a piece whose height runs along axis; seen from outside its up is up, as in FACES"""
    out = Vector((axis[0], -axis[1], axis[2])).normalized()
    up = Vector((0, 0, 1)) if abs(out.z) < 0.999 else Vector((0, 1 if out.z > 0 else -1, 0))
    up = (up - up.dot(out) * out).normalized()
    m = Matrix((up.cross(out), up, out)).transposed()
    return m @ Matrix.Rotation(math.radians(-(turn or 0.0)), 3, "Z")


def tube(path, dia, steps=20):
    """a round tube along points; the ring is carried along without twisting"""
    pts = [Vector(p) for p in path]
    way = [(pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized() for i in range(len(pts))]
    side = way[0].orthogonal().normalized()
    rings = []
    for p, w in zip(pts, way):
        side = (side - side.dot(w) * w).normalized()
        other = w.cross(side)
        rings.append(
            [
                tuple(p + dia / 2 * (math.cos(2 * math.pi * i / steps) * side + math.sin(2 * math.pi * i / steps) * other))
                for i in range(steps)
            ]
        )
    return stack(rings)


def stepped(w, d, r, inset):
    """a rounded box whose sides move in by [inset, height]"""
    return stack([[(x, y, z) for x, y in rounded(w - 2 * i, d - 2 * i, r - i, full=True)] for i, z in inset])


def filled(name, outline, holes, h, data, islands=False):
    """data, or when Blender's own filling of the outline lost or added a field, the same plate from a triangulation: what lies
    inside the outline and in none of the holes, from -h / 2 to h / 2. islands: a ring outside of the outline, or inside of a
    hole, is a field of its own, as in Blender"""
    points, edges = [], []
    for ring in [outline] + list(holes):
        ring = [tuple(q[:2]) for q in ring]
        ring = ring[:-1] if ring[0] == ring[-1] else ring
        edges += [(len(points) + k, len(points) + (k + 1) % len(ring)) for k in range(len(ring))]
        points += [Vector(q) for q in ring]
    spots, _, faces = delaunay_2d_cdt(points, edges, [], 0, 1e-5)[:3]

    def within(x, y, ring):
        odd, (a, b) = False, ring[-1][:2]
        for c, d in (q[:2] for q in ring):
            if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a:
                odd = not odd
            a, b = c, d
        return odd

    spans = [(min(q[0] for q in r), min(q[1] for q in r), max(q[0] for q in r), max(q[1] for q in r), r) for r in holes]
    keep, area = [], 0.0
    for face in faces:
        a, b, c = (spots[k] for k in face)
        x, y = (a.x + b.x + c.x) / 3, (a.y + b.y + c.y) / 3
        hits = sum(x0 < x < x1 and y0 < y < y1 and within(x, y, r) for x0, y0, x1, y1, r in spans)
        if (within(x, y, outline) + hits) % 2 if islands else within(x, y, outline) and not hits:
            twice = (b - a).cross(c - a)
            keep.append(tuple(face) if twice > 0 else tuple(reversed(face)))
            area += abs(twice) / 2
    now = sum(q.area for q in data.polygons if q.normal.z > 0.9)
    if abs(now - area) < 0.002 * area:
        return data
    print(f"filled again {name}: {now:.0f} instead of {area:.0f} mm2")
    n, sides = len(spots), {(q[k], q[(k + 1) % 3]) for q in keep for k in range(3)}
    solid_faces = [tuple(k + n for k in q) for q in keep] + [tuple(reversed(q)) for q in keep]
    solid_faces += [(a, b, b + n, a + n) for a, b in sides if (b, a) not in sides]
    plate = bpy.data.meshes.new(name)
    plate.from_pydata([(q.x, q.y, z) for z in (-h / 2, h / 2) for q in spots], [], solid_faces)
    form = bmesh.new()
    form.from_mesh(plate)
    bmesh.ops.delete(form, geom=[v for v in form.verts if not v.link_faces], context="VERTS")
    form.to_mesh(plate)
    form.free()
    return plate


def plan(outline, holes, h, z0=0.0):
    """an outline seen from above (x right, y toward the player), pulled up, with holes"""
    curve = bpy.data.curves.new("plan", "CURVE")
    curve.dimensions, curve.fill_mode, curve.extrude = "2D", "BOTH", h / 2
    for points in [outline] + list(holes or []):
        points = points[:-1] if tuple(points[0]) == tuple(points[-1]) else points
        line = curve.splines.new("POLY")
        line.points.add(len(points) - 1)
        for point, (x, y) in zip(line.points, points):
            point.co = (x, -y, 0, 1)
        line.use_cyclic_u = True
    o = bpy.data.objects.new("plan", curve)
    bpy.context.collection.objects.link(o)
    bpy.context.view_layer.update()
    data = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    data = filled("plan", [(x, -y) for x, y in outline], [[(q[0], -q[1]) for q in ring] for ring in holes or []], h, data, True)
    whole = bmesh.new()
    whole.from_mesh(data)
    bmesh.ops.remove_doubles(whole, verts=whole.verts, dist=1e-4)
    whole.to_mesh(data)
    whole.free()
    shape = [(v.co.x, v.co.y, v.co.z + h / 2 + z0) for v in data.vertices], [tuple(q.vertices) for q in data.polygons]
    bpy.data.meshes.remove(data)
    return shape


def solid(q):
    """one entry of profile.solids as a shape in the piece's own place"""
    at, turn = q.get("at") or (0, 0, 0), q.get("turn") or 0.0
    if q.get("box"):
        w, d, h = q["box"]
        return aimed(box(w, d, h, q.get("r") or 0.0, q.get("bevel") or 0.0), at, q.get("axis"), turn)
    if q.get("cyl"):
        return aimed(cylinder(*q["cyl"], q.get("bevel") or 0.0), at, q.get("axis"), turn)
    if q.get("rz"):
        return aimed(lathe(q["rz"]), at, q.get("axis"), turn)
    if q.get("levels") and q.get("xy"):  # an outline seen from above that grows or shrinks toward the middle: [[part of the width, part of the depth, height], ...]
        line = q["xy"][:-1] if q["xy"][0] == q["xy"][-1] else q["xy"]
        if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(line, line[1:] + line[:1])) > 0:
            line = line[::-1]
        return aimed(stack([[(x * a, -y * b, z) for x, y in line] for a, b, z in q["levels"]]), at, q.get("axis"), turn)
    if q.get("inset") and q.get("xy"):
        return aimed(shrunk(q["xy"], q["inset"]), at, q.get("axis"), turn)
    if q.get("inset"):
        return aimed(stepped(q["w"], q["d"], q.get("r") or 0.0, q["inset"]), at, q.get("axis"), turn)
    if q.get("xy"):
        return aimed(plan(q["xy"], q.get("holes"), q["h"]), at, None, turn)
    if q.get("pts"):
        return aimed(prism([tuple(v) for v in q["pts"]], q["d"], True), at, q.get("axis"), turn)
    if q.get("side"):
        return aimed(prism([(-y, z) for y, z in q["side"]], q["w"], False), at, q.get("axis"), turn)
    if q.get("path"):
        return aimed(tube([(x, -y, z) for x, y, z in q["path"]], q["dia"]), at)
    r = q["ball"] / 2
    return aimed(lathe([(r * math.cos(a * math.pi / 24), r + r * math.sin(a * math.pi / 24)) for a in range(-12, 13)]), at)


def dots(rows):
    """rows of raised round dots on a cone or a plate (the strobe dots of a platter)"""
    points, faces = [], []
    for row in rows:
        lean = math.radians(row.get("lean_deg") or 0.0)
        for k in range(int(row["count"])):
            a = math.radians((row.get("first_deg") or 0.0) + 360 * k / row["count"])
            out, along = Vector((math.sin(a), math.cos(a), 0)), Vector((math.cos(a), -math.sin(a), 0))
            normal = out * math.sin(lean) + Vector((0, 0, 1)) * math.cos(lean)
            down = normal.cross(along)
            foot, n = len(points), 14
            for rise, dia in ((-0.05, row["dia"]), (row.get("rise") or 0.1, row.get("top_dia") or row["dia"])):
                mid = out * row["r"] + Vector((0, 0, row["z"])) + normal * rise
                points += [
                    tuple(mid + dia / 2 * (math.cos(2 * math.pi * i / n) * along + math.sin(2 * math.pi * i / n) * down))
                    for i in range(n)
                ]
            faces += [(foot + i, foot + (i + 1) % n, foot + n + (i + 1) % n, foot + n + i) for i in range(n)]
            faces.append(tuple(foot + n + i for i in range(n)))
    return points, faces


# ---- Blender helpers ----------------------------------------------------------------------------------------------------------
def material(code, glow=0.0, rough=0.42, metal=0.0, image=None, alpha=1.0):
    name = f"{code} {glow:g} {rough:g} {metal:g} {alpha:g} {Path(image).stem if image else ''}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    shader = m.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = linear(code)
    shader.inputs["Roughness"].default_value = rough
    shader.inputs["Metallic"].default_value = metal
    shader.inputs["Alpha"].default_value = alpha
    if image:
        tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(str(image))
        m.node_tree.links.new(tex.outputs["Color"], shader.inputs["Base Color"])
        m.node_tree.links.new(tex.outputs["Alpha"], shader.inputs["Alpha"])
    if glow:
        shader.inputs["Emission Color"].default_value = linear(code)
        shader.inputs["Emission Strength"].default_value = glow
    return m


def mesh(name, shape, mat):
    m = bpy.data.meshes.new(name)
    m.from_pydata([Vector(v) for v in shape[0]], [], shape[1])
    m.materials.append(mat)
    m.validate()
    m.update()
    return m


def softened(data, radius):
    """the same piece with every sharp edge rounded"""
    o = add("soft", data)
    soft = o.modifiers.new("round", "BEVEL")
    soft.width, soft.segments, soft.limit_method, soft.angle_limit = radius, 3, "ANGLE", math.radians(35)
    bpy.context.view_layer.update()
    result = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    return result


def add(name, data, matrix=None, parent=None):
    o = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(o)
    if parent:
        o.parent = parent
    if matrix is not None:
        o.matrix_basis = matrix
    return o


def both(name, one, two, mat, base=None, how="INTERSECT"):
    """INTERSECT: the body two outlines share, a cap seen from the front and the side. DIFFERENCE: base without two.
    Faces that lie exactly in each other can make Blender leave the cutter in the result: then it is bigger than the body, and
    the cutter is moved by a few micrometres and used again. The same when more is gone than the cutter could take."""
    base, reach = base or mesh(name, one, mat), lambda m: [f(v.co[k] for v in m.vertices) for k in range(3) for f in (min, max)]
    whole = reach(base) if base.vertices else []

    def volume(m):
        form = bmesh.new()
        form.from_mesh(m)
        form.normal_update()
        v = abs(form.calc_volume(signed=True))
        form.free()
        return v

    body, most = (volume(base), volume(mesh(name + " size", two, mat))) if how == "DIFFERENCE" and whole else (0, 0)
    best, least = None, None
    for nudge, closed, solver in (
        (0.0, False, 0),
        (0.0, True, 0),
        (0.002, True, 0),
        (-0.003, True, 0),
        (0.0, True, 1),
        (0.0, True, 2),
    ):
        a, b = add(name + " a", base.copy()), add(name + " b", mesh(name + " b", two, mat))
        b.location = (nudge, 0.7 * nudge, -0.4 * nudge)
        if closed:  # points that lie on each other become one, so that the body has no open seam
            for o in (a, b):
                form = bmesh.new()
                form.from_mesh(o.data)
                bmesh.ops.remove_doubles(form, verts=form.verts, dist=0.0005)
                bmesh.ops.recalc_face_normals(form, faces=form.faces)
                form.to_mesh(o.data)
                form.free()
        cut = a.modifiers.new("cut", "BOOLEAN")
        cut.operation, cut.object = how, b
        kinds = [q.identifier for q in cut.bl_rna.properties["solver"].enum_items]
        cut.solver = ["EXACT", *[q for q in ("MANIFOLD", "FLOAT", "FAST") if q in kinds], "EXACT"][solver]
        bpy.context.view_layer.update()
        result = bpy.data.meshes.new_from_object(a.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        for o in (a, b):
            bpy.data.objects.remove(o)
        gone = how == "DIFFERENCE" and whole and not result.vertices
        grown = (
            gone or result.vertices and whole and any((q - p) * s > 0.01 for p, q, s in zip(whole, reach(result), (-1, 1) * 3))
        )
        # a cut takes away no more than the cutter and adds nothing: how far the result is outside of that
        now = volume(result) if body else 0
        off = max(now - body, body - most - now, 0) if body else 0
        score = (bool(grown), off if off > 0.002 * body + 0.01 else 0)
        if best is None or score < least:
            best, least = result, score
        if score == (False, 0):
            break
    result = best
    if least != (False, 0):
        print(f"UNSURE CUT {name}: {least}")
    result.name = name
    return result


# ---- the printed artwork, drawn at its measured places -------------------------------------------------------------------------
class Artwork:
    def __init__(self, w, d, ground, flip, back=False):
        self.back = back  # a wall that is looked at against x (rear) or against y (right end): its letters run the other way
        self.image = Image.new("RGBA", (round(w * PX), round(d * PX)), ground or (0, 0, 0, 0))
        self.draw, self.flip, self.d = ImageDraw.Draw(self.image), flip, d

    def at(self, x, y):
        return (x * PX, ((self.d - y) if self.flip else y) * PX)

    def rect(self, r):
        (x0, y0), (x1, y1) = self.at(r[0], r[1]), self.at(r[2], r[3])
        return [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)]

    def text(self, words, r, color, turn=0.0):
        """turn: degrees clockwise as you read the face. r is then the box round the turned word, or the box of the straight word
        that is turned round its middle: the letters' own shape tells which"""
        words, (x0, y0, x1, y1) = str(words), self.rect(r)
        path = next((f for f in (FONTS if words.isascii() else SYMBOLS) if Path(f).exists()), None)
        if not path or not words.strip() or x1 - x0 < 1 or y1 - y0 < 1:
            return
        font = ImageFont.truetype(path, 160)
        a, b, c, e = font.getbbox(words)
        mask = Image.new("L", (c - a, e - b))
        ImageDraw.Draw(mask).text((-a, -b), words, 255, font=font)
        if turn:
            s, k, w, h = abs(math.sin(math.radians(turn))), abs(math.cos(math.radians(turn))), x1 - x0, y1 - y0
            shape, (tw, th) = math.log(w / h), (mask.width * k + mask.height * s, mask.width * s + mask.height * k)
            if abs(shape - math.log(tw / th)) < abs(shape - math.log(mask.width / mask.height)):
                size = min(w / tw, h / th)
                w, h = (h, w) if k < 0.02 else (mask.width * size, mask.height * size)
            mask = mask.resize((max(1, round(w)), max(1, round(h))), Image.LANCZOS)
            mask = mask.rotate(-turn, expand=True, resample=Image.BICUBIC)
            x0, y0 = (x0 + x1 - mask.width) / 2, (y0 + y1 - mask.height) / 2
        else:
            mask = mask.resize((max(1, round(x1 - x0)), max(1, round(y1 - y0))), Image.LANCZOS)
        mask = mask.transpose(Image.FLIP_LEFT_RIGHT) if self.back else mask
        self.image.paste(Image.new("RGBA", mask.size, color), (round(x0), round(y0)), mask)

    def round_text(self, f, color):
        """letters that stand on a circle: their foot lies at r_mm; reads "from outside" turns their tops to the middle;
        reads "upright at 270" is for the figures of a dial: middle at r_mm, each upright once it is turned to that place"""
        words, tall, r = str(f["text"]), f["size_mm"], f["r_mm"]
        path = next((q for q in FONTS if Path(q).exists()), None)
        if not path or not words.strip():
            return
        font, out = ImageFont.truetype(path, 160), 0 if "outside" in str(f.get("reads")) else 1
        upright = re.search(r"upright at (-?\d+)", str(f.get("reads")))
        cap = font.getbbox("H")
        wide = [font.getlength(c) * tall / (cap[3] - cap[1]) for c in words]
        a0, a1, mid = f["from_deg"], f["to_deg"], r if upright else r + tall / 2 * (1 if out else -1)
        room = math.radians(abs(a1 - a0)) * mid
        squeeze, at = min(1.0, room / sum(wide)), 0.0
        for c, w in zip(words, wide):
            a = a0 + (a1 - a0) * (at + w / 2) / sum(wide)
            at += w
            box, size = font.getbbox(c), 160 / (cap[3] - cap[1]) * tall * PX / 160
            if box[2] <= box[0]:
                continue
            glyph = Image.new("L", (box[2] - box[0] + 8, cap[3] - cap[1] + 80))
            ImageDraw.Draw(glyph).text((4 - box[0], 40 - cap[1]), c, 255, font=font)
            glyph = glyph.resize((max(1, round(glyph.width * size * squeeze)), max(1, round(glyph.height * size))), Image.LANCZOS)
            turned = a - int(upright[1]) if upright else a if out else a + 180
            glyph = glyph.rotate(-turned, expand=True, resample=Image.BICUBIC)
            u, v = self.at(f["centre"][0] + mid * math.sin(math.radians(a)), f["centre"][1] - mid * math.cos(math.radians(a)))
            self.image.paste(
                Image.new("RGBA", glyph.size, color), (round(u - glyph.width / 2), round(v - glyph.height / 2)), glyph
            )

    def ring(self, centre, r, a0, a1, w0, w1, color):
        for u in np.linspace(0, 1, max(2, round((a1 - a0) / 0.5) + 1)):
            a, w = a0 + (a1 - a0) * u, w0 + (w1 - w0) * u
            x, y = centre[0] + r * math.sin(math.radians(a)), centre[1] + (1 if self.flip else -1) * r * math.cos(math.radians(a))
            self.dot(x, y, w, color)

    def dot(self, x, y, dia, color):
        u, v = self.at(x, y)
        self.draw.ellipse([u - dia * PX / 2, v - dia * PX / 2, u + dia * PX / 2, v + dia * PX / 2], fill=color)

    def line(self, points, width, color):
        self.draw.line([self.at(*p) for p in points], fill=color, width=max(1, round(width * PX)), joint="curve")

    def add(self, f):
        kind, r, color = f["kind"], f.get("rect"), hexes(f.get("color") or "#e6e6e6")[0]
        if kind == "printed_text":
            lines = f["text"] if isinstance(f["text"], list) else [f["text"]]
            step = (r[3] - r[1]) / len(lines)
            rows = f.get("line_rects") or [
                [r[0], r[1] + (i + 0.1) * step, r[2], r[1] + (i + 0.9) * step] for i in range(len(lines))
            ]
            for word, place in zip(lines, rows if len(lines) > 1 else [r]):
                self.text(word, place, color, number(f.get("rot_deg") or f.get("rot")) or 0.0 if len(lines) == 1 else 0.0)
        elif kind in ("printed_box", "printed_fill"):
            radius = (f.get("corner_r") or 0.2) * PX
            self.draw.rounded_rectangle(self.rect(r), radius, fill=color)
            if f.get("inner"):
                self.draw.rectangle(self.rect(f["inner"]), fill="#101012")
            if f.get("text"):
                q = f["inner"][3] if f.get("inner") else r[1]
                hgt = abs(r[3] - q)
                word = min(0.8 * (r[2] - r[0]), 0.62 * hgt * 0.72 * len(str(f["text"])))
                mid = (r[0] + r[2]) / 2
                self.text(
                    f["text"],
                    [mid - word / 2, q + 0.22 * hgt, mid + word / 2, r[3] - 0.22 * hgt],
                    f.get("text_color") or "#121212",
                )
        elif kind == "printed_arc_text" and f.get("centre"):
            self.round_text(f, color)
        elif kind == "printed_icon" and (f.get("outlines") or f.get("outline")):
            for shape in f.get("outlines") or [f["outline"]]:
                shape = [tuple(p) for p in shape]
                if len(shape) > 2 and f.get("line_mm"):
                    self.line(shape + shape[:1], f["line_mm"], color)
                elif len(shape) > 2:
                    self.draw.polygon([self.at(*p) for p in shape], fill=color)
        elif kind == "printed_ticks" and f.get("centre") and f.get("marks"):
            up = 1 if self.flip else -1
            for a, wide in f["marks"]:
                s, c = math.sin(math.radians(a)), up * math.cos(math.radians(a))
                ends = [(f["centre"][0] + q * s, f["centre"][1] + q * c) for q in (f["r0"], f["r1"])]
                self.line(ends, wide, color)
        elif kind == "printed_icon" and r:  # only the place and size of a small sign: a screen on its foot
            x0, y0, x1, y1 = r
            low, up = (y0, y1) if self.flip else (y1, y0)
            foot = low + (up - low) * 0.25
            self.line([(x0, foot), (x0, up), (x1, up), (x1, foot), (x0, foot)], 0.25, color)
            self.line([(x0, low), (x1, low)], 0.25, color)
        elif kind == "printed_frame":
            wide = f.get("line_mm") or 0.4
            if f.get("corner_r") and not f.get("lower_pieces") and not f.get("gaps_top"):
                self.draw.rounded_rectangle(self.rect(r), radius=f["corner_r"] * PX, outline=color, width=max(1, round(wide * PX)))
                return
            low, high = (r[1], r[3]) if self.flip else (r[3], r[1])  # on a wall the numbers grow upward
            for a, b in f.get("lower_pieces") or [[r[0], r[2]]]:
                self.line([(a, low), (b, low)], wide, color)
            x = r[0]
            for a, b in list(f.get("gaps_top") or []) + [[r[2], r[2]]]:
                self.line([(x, high), (a, high)], wide, color)
                x = b
            for x in (r[0], r[2]):
                self.line([(x, r[1]), (x, r[3])], wide, color)
        elif kind == "printed_dots":
            points = [tuple(p) for p in f.get("points") or []]
            up = 1 if self.flip else -1
            turn = lambda a, q: (
                f["centre"][0] + q * math.sin(math.radians(a)),
                f["centre"][1] + up * q * math.cos(math.radians(a)),
            )
            points += [turn(a, f["r_mm"]) for a in f.get("angles_deg") or []]
            for x, y in points:
                self.dot(x, y, f["dot_mm"], color)
            dash = f.get("end_dashes") or {}
            for a in dash.get("angles_deg") or []:
                self.line([turn(a, dash["r0"]), turn(a, dash["r1"])], dash.get("w") or 0.5, color)
        elif kind == "printed_arc" and f.get("centre"):
            for q in f["arcs"]:
                w0, w1 = q.get("w0") or f.get("w_centre") or 0.5, q.get("w1") or f.get("w_ends") or 0.5
                if q["a1"] <= 0 and "w0" not in q:
                    w0, w1 = w1, w0
                radius = f["r_inner"] + max(w0, w1) / 2 if f.get("r_inner") else f["r_outer"] - max(w0, w1) / 2
                self.ring(f["centre"], radius, q["a0"], q["a1"], w0, w1, color)
        elif kind in ("printed_lines", "printed_line", "printed_path"):
            P = f.get("points") or []
            if P and len(P[0]) == 4:  # several separate strokes: [x0, y0, x1, y1] each
                for x0, y0, x1, y1 in P:
                    self.line([(x0, y0), (x1, y1)], f.get("line_mm") or 0.4, color)
            elif P:
                self.line(P, f.get("line_mm") or 0.4, color)
            elif r:
                self.draw.rectangle(self.rect(r), fill=color)
        elif kind == "recess" and r:
            self.draw.rounded_rectangle(self.rect(r), (f.get("corner_r") or 0.4) * PX, fill="#040404")

    def scale(self, c):
        s, slot = c.get("scale") or {}, c.get("slot") or {}
        s = s if isinstance(s, dict) else {}
        if not s.get("ticks") or "x0" not in s or not slot:
            return
        count = s["ticks"]
        for i in range(count):
            u = i / max(1, count - 1)
            major = i % (s.get("major_every") or count - 1 or 1) == 0
            wide = (s.get("major_line_mm") or 0.9) if major else (s.get("line_mm") or 0.4)
            if "y" in slot:
                x = s["x0"] + u * (s["x1"] - s["x0"])
                self.line([(x, s["y0"]), (x, s["y1"])], wide, "#d8d8d8")
            else:
                y = s["y0"] + u * (s["y1"] - s["y0"])
                self.line([(s["x0"], y), (s["x1"], y)], wide, "#d8d8d8")


def flat(f):
    """a print on a leaning plane, written in the plane's own two directions"""
    names = {"uv": "rect", "points_uv": "points", "centre_uv": "centre", "outline_uv": "outline", "outlines_uv": "outlines"}
    names["line_rects_uv"] = "line_rects"
    drop = {v for k, v in names.items() if k in f}
    return dict({k: v for k, v in f.items() if k not in drop and k not in names}, **{v: f[k] for k, v in names.items() if k in f})


# ---- one mesh for each part ------------------------------------------------------------------------------------------------------
def part_mesh(p, dossier):
    size = {k: v for k, v in (p.get("size") or {}).items() if k != "cap"}
    size.update((p.get("size") or {}).get("cap") or {})
    get = lambda *names: next((number(size[n]) for n in names if n in size and number(size[n]) is not None), None)
    dims = lambda *names: next((number(p["dims"][n]) for n in names if n in (p.get("dims") or {})), None)
    w, d, dia = get("w"), get("d", "hgt"), get("skirt_dia", "dia")
    h = get("h", "protrude") or 0.6
    f, colors, look = p.get("profile") or {}, hexes(p.get("colour")), p.get("look") or {}
    metal = 0.8 if re.search(r"metal|steel|nickel|chrome|alumin|spun", f"{p.get('material')} {p.get('finish')}".lower()) else 0.0
    sign = str((p.get("light") or {}).get("where") or "").endswith(" only")  # only the lettering or the sign lights, the piece keeps its colour
    glow = 0.35 if p.get("light") and not sign else 0.0
    if p["kind"] in ("lens", "display", "screen"):
        glow = 0.0
    elif p.get("light") and not sign:
        colors = hexes((p["light"] or {}).get("colour")) if hexes((p["light"] or {}).get("colour"))[0] != "#1a1a1c" else colors
    see_through = 0.35 if look.get("type") == "led_meter" else 1.0
    mat = material(colors[0], glow=glow, metal=metal, rough=0.34 if metal else 0.45, alpha=see_through)
    white = lambda *a, y=0.0: mesh("mark", shifted(box(*a), y), material("#efefef", rough=0.5))
    if f.get("solids"):
        made = []
        for q in f["solids"]:
            code = hexes(q.get("colour") or p.get("colour"))[0]
            shiny = metal if not q.get("colour") else 0.8 if q.get("metal") else 0.0
            paint = material(
                code, glow=q.get("glow") or 0.0, metal=shiny, rough=0.34 if shiny else 0.45, alpha=q.get("alpha") or 1.0
            )
            if q.get("cut"):
                made = [both(p["id"], None, solid(q), paint, m, "DIFFERENCE") for m in made]
            else:
                made.append(mesh(p["id"], solid(q), paint))
                for other in [q["within"]] if isinstance(q.get("within"), dict) else q.get("within") or []:
                    made[-1] = both(p["id"], None, solid(other), paint, made[-1], "INTERSECT")
                if q.get("round"):
                    made[-1] = softened(made[-1], q["round"])
        if f.get("dots"):
            made.append(mesh("dots", dots(f["dots"]), material(hexes(look.get("dot_color") or "#d8d8da")[0], rough=0.4)))
        whole = made[0]
        for m in made[1:]:
            whole = join(p["id"], whole, m)
        return whole
    if f.get("inset"):
        return mesh(p["id"], stepped(w, d, number(size.get("corner_r")) or dims("corner_r") or 0.0, f["inset"]), mat)
    if f.get("xy"):
        return mesh(p["id"], plan(f["xy"], f.get("holes"), h), mat)
    if f.get("path"):
        return mesh(p["id"], tube([(x, -y, z) for x, y, z in f["path"]], number(f.get("dia")) or dia), mat)
    if f.get("rz"):
        made = mesh(p["id"], lathe(f["rz"]), mat)
        if f.get("dots"):
            code = hexes(look.get("dot_color") or "#d8d8da")[0]
            made = join(p["id"], made, mesh("dots", dots(f["dots"]), material(code, rough=0.4)))
        if dims("pointer_w") and dims("pointer_len"):
            long, top = dims("pointer_len"), max(z for _, z in f["rz"])
            edge = max(r for r, z in f["rz"] if z > top - 0.1)
            made = join(
                p["id"],
                made,
                white(
                    dims("pointer_w"),
                    long,
                    0.3 + (dims("pointer_rises_above_cap") or 0.1),
                    0.1,
                    0,
                    top - 0.3,
                    y=edge + 0.4 - long / 2,
                ),
            )
        return made
    if f.get("wide") and f.get("narrow") or (f.get("pts") or f.get("side")) and p["kind"] != "chassis":
        if f.get("pts"):
            made = mesh(p["id"], prism(f["pts"], d, True), mat)
        elif f.get("side"):
            made = mesh(p["id"], prism([(-y, z) for y, z in f["side"]], w, False), mat)
        else:
            made = both(p["id"], prism(f["wide"], 2 * d, True), prism(f["narrow"], 2 * w, False), mat)
        lines = [v for v in (dims("line_w"), dims("line_d")) if v]
        if size.get("line") and lines:
            top = max(v.co.z for v in made.vertices)
            made = join(p["id"], made, white(0.84 * w, min(lines), 0.4 + (dims("line_h") or 0.05), 0.1, 0, top - 0.4))
        return made
    if dia:
        made = mesh(p["id"], cylinder(dia, h, dims("top_bevel", "bevel") or 0.3), mat)
        disc = dims("top_print_dia") if p.get("light") else None
        if disc:
            made = join(
                p["id"], made, mesh("disc", cylinder(min(disc, dia - 1), 0.12, 0.03, h - 0.08), material("#0d0d0f", rough=0.3))
            )
        return made
    if w and d:
        shape = box(w, d, h, number(size.get("corner_r")) or dims("corner_r") or 0.5, dims("top_bevel", "bevel") or 0.3)
        made = mesh(p["id"], shape, mat)
        if "framed" in str(look.get("style")) and min(w, d) > 3:
            inset = 0.9
            extra = mesh("inset", box(w - 2 * inset, d - 2 * inset, 0.12, 0.3, 0.03, h - 0.08), material("#0d0d0f", rough=0.3))
            made = join(p["id"], made, extra)
        return made
    return None


def join(name, a, b):
    count = len(a.vertices)
    data = bpy.data.meshes.new(name)
    data.from_pydata(
        [v.co for v in a.vertices] + [v.co for v in b.vertices],
        [],
        [tuple(p.vertices) for p in a.polygons] + [tuple(i + count for i in p.vertices) for p in b.polygons],
    )
    for m in list(a.materials) + list(b.materials):
        data.materials.append(m)
    kinds = [q.material_index for q in a.polygons] + [q.material_index + len(a.materials) for q in b.polygons]
    for poly, kind in zip(data.polygons, kinds):
        poly.material_index = kind
    data.update()
    return data


def bent(data, D, at):
    """a level plate or film (its rear edge at y = D / 2) laid onto a sloping top. at(y, up) = height for a plan y, up = its own height"""
    whole = bmesh.new()
    whole.from_mesh(data)
    for y, _ in SURFACE.line[1:-1]:
        bmesh.ops.bisect_plane(
            whole,
            geom=whole.verts[:] + whole.edges[:] + whole.faces[:],
            plane_co=(0, D / 2 - y, 0),
            plane_no=(0, 1, 0),
            dist=1e-4,
        )
    for v in whole.verts:
        v.co.z = at(D / 2 - v.co.y, v.co.z)
    whole.to_mesh(data)
    whole.free()
    data.update()
    return data


SURFACE = Top(0, 1)  # the top face of the unit, set by main


def covers(item, p, W, D):
    """does this piece lie on the top face, so that the openings are cut through it and the print is on it?"""
    if p["kind"] != "plate" or (item.get("face") or "top") != "top" or item.get("axis"):
        return False
    if "cover" in (p["id"] + p.get("name", "")).lower():
        return True
    if p.get("profile"):
        return False
    w, d, h = (number(p["size"].get(n)) for n in "wdh")
    return bool(w and d and h) and w * d > 0.03 * W * D and abs(item["z"] + h - SURFACE.z(item["y"])) < 1.5


def cover(item, p, holes, dossier, art, W, D):
    """a top cover or one of several top plates: every slot and opening cut through, level or laid along the slope"""
    curve = bpy.data.curves.new(p["id"], "CURVE")
    h = number(p["size"].get("h")) or 2.0
    curve.dimensions, curve.fill_mode, curve.extrude = "2D", "BOTH", h / 2
    wide, deep = number(p["size"].get("w")) or W, number(p["size"].get("d")) or D
    whole = wide * deep > 0.8 * W * D
    corner = number((p.get("size") or {}).get("corner_r")) or number((p.get("dims") or {}).get("corner_r"))
    if whole:
        corner = corner or number((dossier["body"].get("silhouette_top") or {}).get("corner_radius_mm")) or 1.0
    cx, cy = item["x"] - W / 2, D / 2 - item["y"]
    room = lambda x, y: (
        min(max(x, cx - wide / 2 + 0.05), cx + wide / 2 - 0.05),
        min(max(y, cy - deep / 2 + 0.05), cy + deep / 2 - 0.05),
    )
    inside = [[room(*q) for q in points] for points in holes if whole or any(room(*q) == tuple(q) for q in points)]
    for points in [[(x + cx, y + cy) for x, y in rounded(wide, deep, corner or 0.5)]] + inside:
        line = curve.splines.new("POLY")
        line.points.add(len(points) - 1)
        for point, (x, y) in zip(line.points, points):
            point.co = (x, y, 0, 1)
        line.use_cyclic_u = True
    o = add("plate", curve)
    bpy.context.view_layer.update()
    data = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    data = filled(p["id"], [(x + cx, y + cy) for x, y in rounded(wide, deep, corner or 0.5)], inside, h, data)
    data.transform(Matrix.Translation((0, 0, h / 2)))
    while data.uv_layers:
        data.uv_layers.remove(data.uv_layers[0])
    uv = data.uv_layers.new(name="print")
    for loop in data.loops:
        x, y, _ = data.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = (x / W + 0.5, y / D + 0.5)
    data.materials.clear()
    data.materials.append(material("#1b1b1d", image=art, rough=0.4))
    if not SURFACE.level:
        ends = [y for y, _ in SURFACE.line]
        data = bent(data, D, lambda y, up: up + SURFACE.z(min(max(y, ends[0]), ends[-1])) - SURFACE.H)
    data.transform(Matrix.Translation((-cx, -cy, 0)))
    return data


FACES = {  # columns: right, up and outward of a piece as seen by someone who looks at that side
    "top": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "bottom": ((1, 0, 0), (0, -1, 0), (0, 0, -1)),
    "front": ((1, 0, 0), (0, 0, 1), (0, -1, 0)),
    "rear": ((-1, 0, 0), (0, 0, 1), (0, 1, 0)),
    "left": ((0, -1, 0), (0, 0, 1), (-1, 0, 0)),
    "right": ((0, 1, 0), (0, 0, 1), (1, 0, 0)),
}


def turned(face, at):
    m = Matrix([list(v) + [0] for v in FACES[face]] + [[0, 0, 0, 1]]).transposed()
    m.translation = at
    return m


def hole(item, W, D):
    """outlines cut through the cover for one placed piece"""
    s, o = item.get("slot"), item.get("opening")
    c = math.cos(math.radians(item.get("tilt_deg") or 0.0))
    place = lambda pts, x, y: [(u + x - W / 2, v * c + D / 2 - y) for u, v in pts]
    if (item.get("face") or "top") != "top" or item.get("axis"):
        return
    if s and "y0" in s:
        yield place(rounded(s["w"], s["y1"] - s["y0"], 0.3), s["x"], (s["y0"] + s["y1"]) / 2)
    elif s and "x0" in s:
        yield place(rounded(s["x1"] - s["x0"], s["w"], 0.3), (s["x0"] + s["x1"]) / 2, s["y"])
    if o and o.get("dia"):
        yield place(rounded(o["dia"], o["dia"], o["dia"] / 2 - 2e-3, 12), item["x"], item["y"])
    elif o and o.get("w") and o.get("d"):
        yield place(rounded(o["w"], o["d"], o.get("corner_r") or 0.5), item["x"], item["y"])


def buried(items, controls, catalog, W, D):
    """controls that stand proud of their face and still can not be seen from outside, because another piece covers them"""
    scene, graph = bpy.context.scene, bpy.context.evaluated_depsgraph_get()
    by, out, tried = {i["id"]: i for i in items["instances"]}, [], 0

    def belongs(name, item):
        """the piece itself, a piece that sits on it, or one with the same centre"""
        for _ in range(9):
            if name == item["id"]:
                return True
            other = by.get(name) or {}
            if other and other.get("z", 0) >= item["z"] and abs(other["x"] - item["x"]) + abs(other["y"] - item["y"]) < 1.5:
                return True
            name = other.get("parent")
        return False

    for item in items["instances"]:
        c, p = controls.get(item["id"]), catalog.get(item["part"]) or {}
        face, cap = item.get("face") or "top", (c or {}).get("cap") or {}
        if (
            not c
            or item.get("shown") is False
            or p.get("kind") in ("lens", "display", "screen", "panel", "plate", "led", "label")
        ):
            continue
        tall = [number(v) for v in (c.get("h"), c.get("protrude"), cap.get("h")) if number(v)]
        if not tall or face == "top" and item["z"] + tall[0] < SURFACE.z(item["y"]) + 0.05 or max(tall) < 0.2:
            continue
        size = [
            number(v)
            for v in (c.get("w") or c.get("dia") or cap.get("w"), c.get("d") or c.get("hgt") or c.get("dia") or cap.get("d"))
        ]
        if None in size:
            continue
        tried += 1
        x, y, z = item["x"] - W / 2, D / 2 - item["y"], item["z"]
        where, over = turned(face, (x, y, z)), {}
        if item.get("axis"):  # look at it along the way it points: on a steep panel a knob does not hide the one below it
            where = Matrix.Translation((x, y, z)) @ aim(item["axis"]).to_4x4()
        elif item.get("tilt_deg"):
            where = where @ Matrix.Rotation(math.radians(item["tilt_deg"]), 4, "X")
        away, clear = where.to_3x3() @ Vector((0, 0, 1)), False
        for u, v in ((0, 0), (0.35, 0), (-0.35, 0), (0, 0.35), (0, -0.35), (0.3, 0.3), (-0.3, -0.3)):
            at = where @ Vector((u * size[0], v * size[1], 300))
            for _ in range(8):  # printed films lie on the pieces: look through them
                hit, spot, _, _, o, _ = scene.ray_cast(graph, at, -away)
                name = o.name if hit else ""
                if hit and (name.startswith("print") or name.endswith((" text", " led"))):
                    at = spot - away * 0.02
                    continue
                break
            if not hit:
                continue
            name = o.get("id") or name
            if belongs(name, item):
                clear = True
                break
            deep = (spot - where.translation).dot(away) - max(tall)
            if deep > 0.05:
                over.setdefault(name, []).append(deep)
        if not clear and over:
            name = max(over, key=lambda n: len(over[n]))
            out.append((item["id"], name, max(over[name])))
    return out, tried


TINT = {"rca_red": "#c4202a", "rca_white": "#e8e8e4", "rca_yellow": "#e0b020", "rca_black": "#141415"}


def lights(size):
    world = bpy.data.worlds.new("World")
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.8, 0.82, 0.85, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.55
    for x, y, z, power, wide in ((-0.7, 0.9, 1.6, 6.0, 1.2), (1.1, -0.4, 1.4, 3.2, 0.9)):
        lamp = bpy.data.lights.new("Area", "AREA")
        lamp.energy, lamp.size = power * size * size, wide * size
        o = add("Area", lamp)
        o.location = (x * size, y * size, z * size)
        o.rotation_euler = (Vector((0, 0, 0)) - o.location).to_track_quat("-Z", "Y").to_euler()


def camera(rows, key, size):
    data = bpy.data.cameras.new("Camera")
    data.clip_end, data.clip_start = 1e5, 1.0
    o = add("Camera", data)
    scene = bpy.context.scene
    scene.camera = o
    row = next((r for r in rows if r["source"] == key), None) if key else None
    if row:
        wide, high = row["frame"]
        turn = np.array(row["rotation"])
        m = Matrix([[*turn[0], 0], [*(-turn[1]), 0], [*(-turn[2]), 0], [0, 0, 0, 1]]).transposed()
        m.translation = row["camera_position_mm"]
        o.matrix_world = m
        data.sensor_fit, data.sensor_width = "HORIZONTAL", 36
        data.lens = row["focal_px"] * 36 / wide
        cx, cy = row.get("centre_px") or (wide / 2, high / 2)
        data.shift_x, data.shift_y = -(cx - wide / 2) / wide, (cy - high / 2) / wide
        k = min(1, 1600 / wide)
        scene.render.resolution_x, scene.render.resolution_y = round(wide * k), round(high * k)
        return
    eye, aim_at, lens = (
        json.loads("[" + next((a.split("=", 1)[1] for a in sys.argv if a.startswith(n + "=")), v) + "]")
        for n, v in (("--eye", ""), ("--at", "0,0,0"), ("--lens", "60"))
    )
    data.lens = lens[0]
    o.location = eye or (0.55 * size, -1.75 * size, 1.45 * size)
    o.rotation_euler = (Vector(aim_at) - o.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.resolution_x, scene.render.resolution_y = 1600, 1000


def wall_levels(face, prints, W, D):
    """how far the wall stands in front of (+) or behind (-) the outline of the unit at each print that names no level, and the
    level that most of them share: looked up on the finished pieces, all round the print, so that a knob in its middle or one hole
    does not count"""
    bpy.context.view_layer.update()
    graph, found = bpy.context.evaluated_depsgraph_get(), []
    for f in prints:
        points = [tuple(p) for p in f.get("points") or f.get("outline") or [q for o in f.get("outlines") or [] for q in o]]
        if f.get("rect"):
            x0, y0, x1, y1 = f["rect"]
        elif points:
            x0, x1, y0, y1 = *[g(p[0] for p in points) for g in (min, max)], *[g(p[1] for p in points) for g in (min, max)]
        elif f.get("centre"):
            r = number(f.get("r1")) or number(f.get("r_mm")) or number(f.get("r")) or 1.0
            x, y = f["centre"]
            x0, y0, x1, y1 = x - r, y - r, x + r, y + r
        else:
            found.append(None)
            continue
        hits = Counter()
        for i in range(5):
            for u, v in ((i / 4, -0.0), (i / 4, 1.0), (0.0, i / 4), (1.0, i / 4)):
                a, z = x0 + (x1 - x0) * u, y0 + (y1 - y0) * v
                side = 1 if face in ("rear", "right") else -1
                if face in ("rear", "front"):
                    start, way = Vector((a - W / 2, side * (D / 2 + 60), z)), Vector((0, -side, 0))
                else:
                    start, way = Vector((side * (W / 2 + 60), D / 2 - a, z)), Vector((-side, 0, 0))
                hit, place, *_ = bpy.context.scene.ray_cast(graph, start, way)
                far = 60 - (place - start).length if hit else None
                if hit and far > -120:
                    hits[round(far, 1)] += 1
        best, many = hits.most_common(1)[0] if hits else (None, 0)
        found.append(best if many >= 6 else None)
    known = Counter(x for x in found if x is not None)
    found = [x if known[x] > 1 else None for x in found]  # one print alone: more likely a foot or a knob beside it
    base = known.most_common(1)[0][0] if known else 0.0
    base = 0.0 if abs(base) < 0.15 else base
    return [base if x is None or abs(x - base) < 0.3 else x for x in found], base


# ---- the maker's picture under it ------------------------------------------------------------------------------------------------
def best_camera(rows, width, folder=None):
    """a solved picture of the whole unit that is not taken from straight above: the largest one, then the one with the smaller error"""
    rows = [r for r in rows if r.get("rotation")]
    straight = lambda r: abs(r["camera_position_mm"][0]) + abs(r["camera_position_mm"][1]) < 200
    part = lambda r: r["frame"][0] * (r.get("mm_per_px") or 1) < 0.95 * width
    below = lambda r: r["camera_position_mm"][2] < 0
    rows.sort(
        key=lambda r: (
            r["focal_px"] < 0.3 * max(r["frame"]),
            "lens c" in (r.get("note") or "").lower(),
            below(r),
            part(r),
            straight(r),
            -min(r["frame"][0], 1600),
            r.get("test_mm") or r.get("solve_mm") or 9,
        )
    )
    found = next((r for r in rows if private_picture(folder, r)), None) if folder else None  # one with a photo to compare with
    return (found or rows[0])["source"] if rows else None


def unstamped(raw):
    """The file without the credentials block that shared storage adds to pictures, so that its checksum is the original's."""
    if raw[:8] == b"\x89PNG\r\n\x1a\n":
        out, i = [raw[:8]], 8
        while i + 12 <= len(raw):
            size, kind = struct.unpack(">I4s", raw[i : i + 8])
            if kind != b"caBX":
                out.append(raw[i : i + 12 + size])
            i += 12 + size
        return b"".join(out)
    if raw[:2] == b"\xff\xd8":
        out, i = [raw[:2]], 2
        while i + 4 <= len(raw) and raw[i] == 255 and raw[i + 1] != 0xDA:
            size = struct.unpack(">H", raw[i + 2 : i + 4])[0]
            if raw[i + 1] != 0xEB:
                out.append(raw[i : i + 2 + size])
            i += 2 + size
        return b"".join(out + [raw[i:]])
    return raw


def private_picture(folder, row):
    kinds = (".jpg", ".jpeg", ".png", ".webp", ".avif")
    files = [f for f in sorted(Path(folder).rglob("*")) if f.suffix.lower() in kinds and "overlays" not in f.parts]
    digest = lambda data: hashlib.sha256(data).hexdigest()
    for f in files:
        data = f.read_bytes()
        if row.get("sha256") in (digest(data), digest(unstamped(data))):
            return f
    name = Path((row.get("url") or "").split("?")[0]).stem
    return next((f for f in files if len(name) > 5 and name in f.name), None)


def overlay(render, row, folder, target, chosen=None):
    white = lambda im: Image.alpha_composite(Image.new("RGBA", im.size, "white"), im.convert("RGBA")).convert("RGB")
    ours, picture = white(Image.open(render)), chosen or private_picture(folder, row)
    if not picture:
        ours.save(target, quality=88)
        return f"the picture of {row['source']} is not in {folder}, only our side is saved"
    theirs, (wide, high) = white(Image.open(picture)), row["frame"]
    if abs(theirs.width / theirs.height - wide / high) > 0.01:
        board = Image.new("RGB", (wide, high), "white")
        board.paste(theirs, (0, 0))
        theirs = board
    theirs = theirs.resize(ours.size, Image.LANCZOS)
    sheet = Image.new("RGB", (ours.width, 3 * ours.height))
    for i, im in enumerate((ours, theirs, Image.blend(ours, theirs, 0.5))):
        sheet.paste(im, (0, i * ours.height))
    sheet.save(target, quality=88)
    return f"overlay with {row['source']}: {target}"


def main():
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    option = lambda name, default=None: args[args.index(name) + 1] if name in args else default
    folder, out, start = Path(args[0]).resolve(), Path(args[1]).resolve(), time.time()
    out.mkdir(parents=True, exist_ok=True)
    read = lambda name: json.loads((folder / name).read_text(encoding="utf-8"))
    dossier, parts, items, cameras = (
        read("dossier.json"),
        read("parts.json")["parts"],
        read("assembly.json"),
        read("references.json"),
    )
    global SURFACE
    W, D = items["size_mm"]
    H, name = items["top_face_z"], dossier["id"]
    SURFACE = Top(H, D, items.get("top_profile"))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.scale_length = 0.001
    ground = hexes(((dossier["body"].get("engine") or {}).get("top_color")) or "#1b1b1d")[0]
    art, raised, planes, sunk, loose = {}, {}, {}, {}, {}
    for key, plane in (items.get("faces") or {}).items():
        if isinstance(plane, dict) and plane.get("size_uv_mm") and plane.get("origin_mm"):
            planes[key] = dict(plane, sheet=Artwork(*plane["size_uv_mm"], None, False))
    for face, across in (("top", (W, D)), ("rear", (W, H)), ("front", (W, H)), ("left", (D, H)), ("right", (D, H))):
        panel = dossier.get(face + "_panel") or {}
        prints = panel.get("panels_and_prints") or panel.get("prints") or []
        if face in ("left", "right") and not prints:
            continue
        sheet = Artwork(*across, ground if face == "top" else None, face != "top", face in ("rear", "right"))
        for module in (dossier["body"].get("engine") or {}).get("modules") or dossier["body"].get("modules") or []:
            if face == "top" and module.get("color") and module.get("x"):
                sheet.draw.rectangle(sheet.rect([module["x"][0], 0, module["x"][1], D]), fill=module["color"])
        rise = {c["id"]: number(c.get("h")) or number((c.get("cap") or {}).get("h")) or 0 for c in panel.get("controls") or []}
        for f in prints:  # on="<id>": the print lies on the top of that key
            if face == "top" and f.get("on") in rise and f.get("level") is None and rise[f["on"]] > 0.05:
                f["level"] = rise[f["on"]]
        order = {"printed_box": 0, "printed_fill": 0, "recess": 1}
        for f in sorted(prints, key=lambda f: order.get(f["kind"], 2)):
            if f.get("on") in planes and f.get("uv"):  # printed on a leaning plane of the case
                planes[f["on"]]["sheet"].add(flat(f))
            elif face == "top" and f.get("level"):  # printed on a piece that stands above the top face
                level = round(number(f["level"]), 2)
                raised.setdefault(level, Artwork(W, D, None, False)).add(f)
            elif face != "top" and abs(number(f.get("level")) or 0) >= 0.05:  # on a plate in front of the wall or sunk in it
                level = round(number(f["level"]), 2)
                sunk.setdefault((face, level), Artwork(*across, None, True, face in ("rear", "right"))).add(f)
            elif face != "top" and f.get("level") is None:  # on the wall itself, found once the pieces stand
                loose.setdefault(face, []).append(f)
            else:
                sheet.add(f)
        if face != "top":
            art[face] = (sheet, across, panel.get("controls") or [])
            continue
        for c in panel.get("controls") or []:
            sheet.scale(c)
        art[face] = out / f"{name}-print-{face}.png"
        sheet.image.save(art[face])
    catalog, meshes, plates, faults, holes = {p["id"]: p for p in parts}, {}, {}, [], []
    for item in items["instances"]:
        if item.get("on") not in planes:  # what stands on a leaning face has its opening in that piece, not in the top cover
            holes += list(hole(item, W, D))
    for key, p in catalog.items():
        outline = (p.get("profile") or {}).get("pts")
        mine = [i for i in items["instances"] if i["part"] == key and covers(i, p, W, D)]
        if mine:
            for i in mine:
                meshes[key] = plates[i["id"]] = cover(i, p, holes, dossier, art["top"], W, D)
        elif p["kind"] == "chassis" and (outline or (p.get("profile") or {}).get("side")):
            side = (p.get("profile") or {}).get("side")
            paint = material(hexes(p.get("colour"))[0], rough=0.6)
            pocket = [number((p.get("dims") or {}).get("pocket_" + n)) for n in ("w", "d", "depth")]
            one, two = case(outline, side, number(p["size"].get("w")) or W, number(p["size"].get("d")) or D)
            meshes[key] = both(key, one, two, paint) if one and two else mesh(key, one or two, paint)
            if all(pocket) and SURFACE.level:
                room = box(pocket[0], pocket[1], 50, 0.5, 0, max(z for _, z in outline or side) - pocket[2])
            elif all(pocket):  # let in along the slope: the floor of the pocket follows the top face
                y0 = number(p["dims"].get("pocket_y0"))
                y0 = (D - pocket[1]) / 2 if y0 is None else y0
                ys = [y0] + [y for y, _ in SURFACE.line if y0 < y < y0 + pocket[1]] + [y0 + pocket[1]]
                room = [(D / 2 - y, SURFACE.z(min(y, SURFACE.line[-1][0])) - pocket[2]) for y in ys]
                room = prism(room + [(room[-1][0], H + 60), (room[0][0], H + 60)], pocket[0], False)
            if all(pocket):
                meshes[key] = both(key, None, room, paint, meshes[key], "DIFFERENCE")
            below = [number((p.get("dims") or {}).get("bottom_opening_" + n)) for n in ("w", "d")]
            if all(below):  # open below: the bottom plate is a piece of its own, let in between the walls
                floor = max(z for _, z in outline or side) - (pocket[2] or 2) - 0.6
                meshes[key] = both(key, None, box(below[0], below[1], floor + 20, 0.5, 0, -20), paint, meshes[key], "DIFFERENCE")
        else:
            meshes[key] = part_mesh(p, dossier)
        if not meshes[key]:
            faults.append(f"{key}: no shape can be made from its sizes")
    top = dossier.get("top_panel") or {}
    on_pieces = [f for f in top.get("panels_and_prints") or top.get("prints") or [] if f.get("level") and f.get("rect")]
    root = add(name, None)
    controls = {
        c["id"]: c
        for f in ("top", "front", "rear", "left", "right")
        for c in (dossier.get(f + "_panel") or {}).get("controls") or []
    }
    for item in items["instances"]:
        data, face = plates.get(item["id"]) or meshes.get(item["part"]), item.get("face") or "top"
        if not data or item.get("shown") is False and "--all" not in sys.argv:
            continue
        x, y, z = item["x"] - W / 2, D / 2 - item["y"], item["z"]
        where = turned(face, (x, y, z))
        style = str((controls.get(item["id"]) or {}).get("style"))
        code = next((v for k, v in TINT.items() if k in style), None)
        if code and len(data.materials) < 2:  # one piece, placed in two colours: the red and the white phono socket
            data = data.copy()
            data.materials[0] = material(code, rough=0.4)
        if item.get("axis"):
            where = Matrix.Translation((x, y, z)) @ aim(item["axis"]).to_4x4()
        elif item.get("tilt_deg"):  # leans toward the player with a sloping top, or a display that stands up
            where = where @ Matrix.Rotation(math.radians(item["tilt_deg"]), 4, "X")
        o = add(item["id"], data, where, root)
        o["id"], o["part"], o["known"] = item["id"], item["part"], item.get("c") or ""
        if item.get("rot_deg") is not None:
            o.matrix_basis = o.matrix_basis @ Matrix.Rotation(math.radians(-item["rot_deg"]), 4, "Z")
        if item.get("mirror"):
            o.matrix_basis = o.matrix_basis @ Matrix.Diagonal((-1, 1, 1, 1))
        c = controls.get(item["id"]) or {}
        if c.get("orientation") == "horizontal":
            o.matrix_basis = o.matrix_basis @ Matrix.Rotation(math.pi / 2, 4, "Z")
        for u in (c.get("leds") or {}).get("columns") or []:
            led = c["leds"]
            deep = number((catalog[item["part"]].get("dims") or {}).get("leds_below_window_top")) or 0.3
            for i in range(led.get("count") or 0):
                if led.get("w") and led.get("d") and led.get("pitch"):
                    code = (led.get("colors") or ["#58c43c"])[min(i, len(led.get("colors") or [1]) - 1)]
                    cell = mesh("led", box(led["w"], led["d"], 0.05), material(code, glow=1.0))
                    if SURFACE.level:
                        spot = turned("top", (u - W / 2, D / 2 - led["y0"] - i * led["pitch"], z + (c.get("h") or 0) - deep))
                    else:
                        fx, fy, fz = SURFACE.up(u, led["y0"] + i * led["pitch"], (c.get("h") or 0) - deep)
                        spot = turned("top", (fx - W / 2, D / 2 - fy, fz)) @ Matrix.Rotation(SURFACE.angle(fy), 4, "X")
                    add(f"{item['id']} led", cell, spot, root)
        if c.get("cap_icon") == "play_pause":
            c["cap_text"] = ">/II"
        printed = any(
            (f.get("text") or f["kind"] == "printed_icon")
            and abs(f["rect"][0] + f["rect"][2] - 2 * item["x"]) < 12
            and abs(f["rect"][1] + f["rect"][3] - 2 * item["y"]) < 12
            for f in on_pieces
        )
        printed = printed or any(  # the same word printed elsewhere on a key that is not symmetrical
            str(f.get("text")) == str(c.get("cap_text")) and math.dist(f["rect"][:2], (item["x"], item["y"])) < 30
            for f in on_pieces
        )
        if c.get("cap_text") and face == "top" and not printed:
            curve = bpy.data.curves.new(item["id"] + " text", "FONT")
            curve.body, curve.align_x, curve.align_y, curve.extrude = str(c["cap_text"]), "CENTER", "CENTER", 0.01
            curve.materials.append(material(hexes(c.get("light") or "#e6e6e6")[0], glow=1.0))
            t = add(item["id"] + " text", curve, None, root)
            bpy.context.view_layer.update()
            room = 0.72 * (c.get("w") or c.get("dia") or 8)
            k = min(room / max(1e-3, t.dimensions.x), 0.5 * (c.get("d") or c.get("dia") or 8) / max(1e-3, t.dimensions.y))
            lean = Matrix.Rotation(math.radians(item.get("tilt_deg") or 0.0), 4, "X")
            t.matrix_basis = (
                Matrix.Translation((x, y, z)) @ lean @ Matrix.Translation((0, 0, (c.get("h") or 1) + 0.1)) @ Matrix.Scale(k, 4)
            )
    for face, line in (  # the wall's own line from 0 to its end, as x (front, rear) or y (left, right) of the prints runs
        ("rear", ((-W / 2, D / 2 + 0.06), (W / 2, D / 2 + 0.06))),
        ("front", ((-W / 2, -D / 2 - 0.06), (W / 2, -D / 2 - 0.06))),
        ("left", ((-W / 2 - 0.06, D / 2), (-W / 2 - 0.06, -D / 2))),
        ("right", ((W / 2 + 0.06, D / 2), (W / 2 + 0.06, -D / 2))),
    ):
        pictures = []
        if face in art:
            (sheet, across, wall_controls), prints = art[face], loose.get(face) or []
            depths, base = wall_levels(face, prints, W, D)
            if base:
                blank, sheet = sheet, Artwork(*across, None, True, face in ("rear", "right"))
                fixed = [
                    f
                    for f in (dossier[face + "_panel"].get("panels_and_prints") or dossier[face + "_panel"].get("prints") or [])
                    if f.get("level") is not None and abs(number(f["level"]) or 0) < 0.05
                ]
                if fixed:
                    for f in fixed:
                        blank.add(f)
                    sunk[(face, 0.0)] = blank
            for f, level in zip(prints, depths):
                if level == base:
                    sheet.add(f)
                else:
                    sunk.setdefault((face, level), Artwork(*across, None, True, face in ("rear", "right"))).add(f)
            for c in wall_controls:
                sheet.scale(c)
            art[face] = out / f"{name}-print-{face}.png"
            sheet.image.save(art[face])
            pictures = [(base, art[face])]
        for (wall, level), sheet in sunk.items():
            if wall == face:
                pictures.append((level, out / f"{name}-print-{face}-level-{level:g}.png"))
                sheet.image.save(pictures[-1][1])
        for level, picture in pictures:
            sheet = bpy.data.meshes.new("print " + face)
            z0 = H if SURFACE.level else SURFACE.z(0 if face != "front" else SURFACE.line[-1][0])
            z1 = z0 if SURFACE.level or face in ("rear", "front") else SURFACE.z(SURFACE.line[-1][0])
            dx, dy = {"left": (-level, 0), "right": (level, 0), "rear": (0, level), "front": (0, -level)}[face]
            (xa, ya), (xb, yb) = [(x + dx, y + dy) for x, y in line]
            around = [(xa, ya, 0), (xb, yb, 0), (xb, yb, z1), (xa, ya, z0)]
            sheet.from_pydata(around, [], [(3, 2, 1, 0) if face in ("rear", "right") else (0, 1, 2, 3)])
            uv = sheet.uv_layers.new(name="print")
            for loop in sheet.loops:
                uv.data[loop.index].uv = ((0, 0), (1, 0), (1, z1 / H), (0, z0 / H))[loop.vertex_index]
            sheet.materials.append(material("#121213", image=picture, rough=0.5))
            add("print " + face + (f" {level:g}" if level else ""), sheet, None, root)
    if art.get("top") and not plates and Image.open(art["top"]).getbbox():  # no piece carries the top print: lay it on as a film
        sheet = Artwork(W, D, None, False)
        whole = Image.open(art["top"]).convert("RGBA")
        bare = ImageChops.difference(whole.convert("RGB"), Image.new("RGB", whole.size, whole.getpixel((0, 0))[:3])).convert("L")
        whole.putalpha(ImageChops.darker(whole.getchannel("A"), bare.point(lambda v: min(255, v * 3))))  # only the print, not its ground
        sheet.image = whole
        raised[-0.03] = sheet
    for level, sheet in raised.items():
        path = out / f"{name}-print-level-{level:g}.png"
        sheet.image.save(path)
        film = bpy.data.meshes.new(f"print {level:g}")
        u0, v0, u1, v1 = [q / PX for q in sheet.image.getbbox() or (0, 0, 1, 1)]
        x0, x1, y0, y1 = u0 - W / 2, u1 - W / 2, D / 2 - v1, D / 2 - v0
        film.from_pydata([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], [], [(0, 1, 2, 3)])
        uv = film.uv_layers.new(name="print")
        for loop in film.loops:
            v = film.vertices[loop.vertex_index].co
            uv.data[loop.index].uv = (v.x / W + 0.5, v.y / D + 0.5)
        film.materials.append(material("#121214", image=path, rough=0.5))
        if not SURFACE.level:
            tall = lambda y, up: SURFACE.z(y) + (level + 0.05) / math.cos(SURFACE.angle(y)) - H - level - 0.05
            film = bent(film, D, tall)
        add(film.name, film, None, root).location = (0, 0, H + level + 0.05)
    for key, plane in planes.items():
        if not plane["sheet"].image.getbbox():
            continue
        path, (u1, v1) = out / f"{name}-print-{key}.png", plane["size_uv_mm"]
        plane["sheet"].image.save(path)
        spot = lambda u, v: [
            o + u * a + v * b + 0.05 * n
            for o, a, b, n in zip(plane["origin_mm"], plane["u_axis"], plane["v_axis"], plane["normal"])
        ]
        film = bpy.data.meshes.new("print " + key)
        corners = [spot(0, v1), spot(u1, v1), spot(u1, 0), spot(0, 0)]
        film.from_pydata([(x - W / 2, D / 2 - y, z) for x, y, z in corners], [], [(0, 1, 2, 3)])
        uv = film.uv_layers.new(name="print")
        for loop in film.loops:
            uv.data[loop.index].uv = ((0, 0), (1, 0), (1, 1), (0, 1))[loop.vertex_index]
        film.materials.append(material("#121215", image=path, rough=0.5))
        add(film.name, film, None, root)
    size = max(W, D)
    lights(size)
    view = option("--camera")
    view = best_camera(cameras, W, option("--raw") if option("--overlay") else None) if view == "auto" else view
    camera(cameras, view, size)
    scene = bpy.context.scene
    scene.render.engine, scene.cycles.samples, scene.cycles.use_denoising = "CYCLES", int(option("--samples", 24)), True
    scene.render.film_transparent, scene.cycles.transparent_max_bounces = True, 32
    scene.view_settings.view_transform = "Standard"
    scene.render.filepath = str(out / f"{name}-{(view or 'view').lower()}.png")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / f"{name}.blend"))
    bpy.ops.render.render(write_still=True)
    placed = sum(1 for i in items["instances"] if meshes.get(i["part"]))
    print(
        f"{name}: {sum(1 for m in meshes.values() if m)} of {len(parts)} pieces made, {placed} of {len(items['instances'])} placed, {len(holes)} holes cut, {time.time() - start:.0f} s"
    )
    for fault in faults:
        print("  MISSING", fault)
    lost, tried = buried(items, controls, catalog, W, D)
    under = {}
    for key, over, deep in lost:
        under.setdefault(over, []).append((key, deep))
    for over, L in under.items():
        names = ", ".join(k for k, _ in L[:8]) + (f" and {len(L) - 8} more" if len(L) > 8 else "")
        print(
            f"  HIDDEN {len(L)} of {tried} controls can not be seen, {over} covers them by up to {max(d for _, d in L):.1f} mm: {names}"
        )
    row = next((r for r in cameras if r["source"] == view), None)
    if option("--overlay") and row:
        print("  " + overlay(scene.render.filepath, row, option("--raw", folder), option("--overlay"), option("--picture")))


main()

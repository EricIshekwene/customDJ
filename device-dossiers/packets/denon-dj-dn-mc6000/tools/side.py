# side cover and small places, laid flat with solved cameras (BSIDE: right end and rear, 0.15 mm; BFRONT: front, 0.25 mm)
FRONT_SCREWS = [35.2, 165.0, 295.1, 425.1]
SKIRT_Z = 45.1
REAR_SCREWS = [41.0, 176.6, 308.3, 425.3]
REAR_SWITCHES = [
    ("phono_line1", 69.57, "Phono / line, line 1"),
    ("phono_line2", 103.06, "Phono / line, line 2"),
    ("stereo_mono", 195.56, "Stereo / mono"),
    ("output_source", 309.54, "Output source"),
    ("mixing_mode", 325.54, "Mixing mode"),
    ("pc_mac", 341.54, "PC / Mac"),
]
p_ = lambda v, how, tol=0.5: photo(v, "BSIDE", how, tol)
SLOT_Y = [26.7, 50.7, 74.65]  # from the nearer end; the other three are their mirror image
SW, SH, SR, SDEEP, SIN = 14.4, 36.3, 2.7, 5.4, 2.1
COL = "#c3bdb0"


def pocket(y):
    x = r2(y - CY)
    return dict(
        inset=[[SIN, 0], [SIN - 0.3, 0.6], [0.45, SDEEP - 0.9], [0.1, SDEEP - 0.2], [0, SDEEP], [0, SDEEP + 2]],
        w=SW,
        d=SH,
        r=SR,
        at=[x, 0, r2(10.0 - SDEEP)],
        cut=True,
    )


mirror_y = [y for y in SLOT_Y] + [r2(255.05 - y) for y in SLOT_Y]
HOLES = [(r2(s * (CY - 12.0)), t * 14.7) for s in (-1, 1) for t in (-1, 1)]
INNER = [r2(s * (CY - SLOT_Y[2])) for s in (-1, 1)]
Q = P.parts["side_cover"]
Q["profile"]["solids"] = [
    dict(inset=[[0, 0], [0, 7.1], [0.25, 8.35], [0.9, 9.3], [1.8, 9.85], [2.9, 10.0]], w=255.05, d=47.98, r=2.95, colour=COL),
    *[pocket(y) for y in mirror_y],
    *[dict(cyl=[8.5, 9], at=[x, z, 2.5], cut=True) for x, z in HOLES],
    *[dict(cyl=[3.6, 12], at=[x, z, -1], cut=True) for x, z in HOLES],
    *[dict(cyl=[8.5, 4], at=[x, 0, 2.5], cut=True) for x in INNER],
    *[dict(cyl=[3.6, 12], at=[x, 0, -1], cut=True) for x in INNER],
]
Q["dims"].update(
    pocket_count=p_(6, "three at each end", 0),
    pocket_w=p_(SW, "opening of a pocket", 0.4),
    pocket_h=p_(SH, "opening, z 7.8 to 44.1", 0.5),
    pocket_corner_r=p_(SR, "corner of the opening", 0.6),
    pocket_first_from_end=p_(SLOT_Y[0], "middle of the outer pocket from the end", 0.6),
    pocket_pitch=p_(24.0, "middle to middle", 0.4),
    pocket_depth=p_(SDEEP, "shift of the floor edge and of the screw hole against the rim", 0.6),
    pocket_wall_inset=p_(SIN, "floor is narrower on each side: walls lean about 20 degrees", 0.5),
    hole_dia=p_(8.5, "corner holes and the two holes in the inner pockets", 0.4),
    hole_from_end=p_(12.0, "corner holes", 0.5),
    hole_from_middle=p_(14.7, "corner holes, up and down", 0.4),
    hole_floor_h=est(2.5, "screw head lies deep: not seen from 40 degrees aside", 1.5),
    through_hole_dia=photo(3.6, "COVERS", "white spot in the hole against its rim", 0.6),
)
Q["detail"] = [
    "The same piece on both ends: symmetric, the name reads upright on each.",
    "Pocket walls lean and meet the face with a small round edge; the pocket floor is the same silver.",
    "The six screws sit deep in 8.5 mm holes, so at a normal angle only the shaded wall of a hole is seen, not the screw.",
    "All outer edges are round, 2.9 mm.",
]
SOCKET_SCREWS = [
    (36.4, 35.8, "RFLAT", 0.6, 0),
    (16.7, 11.4, "RFLAT", 0.6, 0),
    (227.4, 34.4, "BREAR", 0.7, 0),
    (208.5, 9.7, "BREAR", 0.7, 0),
    (253.9, 34.4, "BREAR", 0.7, 0),
    (235.0, 9.7, "BREAR", 0.7, 0),
    (78.9, 22.9, "RFLAT", 0.6, 0),
    (126.3, 22.9, "RFLAT", 0.6, 0),
    (140.1, 22.9, "RFLAT", 0.6, 0),
    (168.2, 22.9, "RFLAT", 0.6, 0),
    (419.2, 14.1, "BSIDE", 0.8, 0),
    (414.5, 35.5, "BSIDE", 0.6, -1.1),
]
for side, X, sg in (("left", 7.5, -1), ("right", 452.5, 1)):
    for i, (y, z) in enumerate([(r2(CY + x), r2(26 + t)) for x, t in HOLES] + [(r2(CY + x), 26.0) for x in INNER]):
        P.place(
            "screw_side",
            f"side_{side}.screw_{i + 1}",
            est(X, "deep in its hole", 1.5),
            p_(y, "hole in the cover", 0.6),
            p_(z, "hole in the cover", 0.5),
            face=side,
            parent=f"side_{side}",
        )
LOGO_SIDE = [88.5, 17.0, 166.5, 34.6]
CURVE_L = [[[328.9, 7.75], [329.6, 7.75], [333.7, 5.8]], [[333.7, 7.75], [333.0, 7.75], [328.9, 5.8]]]
CURVE_R = [[[340.9, 7.6], [344.75, 7.6]], [[341.35, 7.4], [341.2, 5.8]], [[344.3, 7.4], [344.45, 5.8]]]

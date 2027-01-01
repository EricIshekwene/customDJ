# ---- 3. pieces of the case and of the top -----------------------------------------------------------------------------------
BLACK, SOFT, GLOSS, PRINT, ICE, SNOW, GOLD, SILVER = (
    "#151516",
    "#17181a",
    "#0a0a0b",
    "#d8c9b8",
    "#a9c0cf",
    "#eef3f5",
    "#c9b183",
    "#c3b9ab",
)
KEYBLUE, LIT_GREEN, LIT_WHITE, NICKELCAP = "#86a3ba", "#35e06a", "#fbfaf0", "#b9aa99"
METER = (
    ["#7a2226"] * 2 + ["#a49a3a"] * 2 + ["#2f7a4e"] * 8
)  # from the rear, dark: 2 red, 2 yellow, 8 green (B_TOP); lit: red, yellow #e0c040, green #4be01c (TP)
DRAWN, SEEN = "size and place in the drawing", "real look"
pol = lambda a, q: (
    q * math.sin(math.radians(a)),
    -q * math.cos(math.radians(a)),
)  # angle from the rear edge, clockwise from above
CASE_W, CASE_D, CASE_H = X1 - X0, Y1 - Y0, H - PLATE - FOOT
SKIN = f(1.0, "wall of the case, front and rear drawing", 0.05)
low = lambda L, d: [[x, round(z - d, 3)] for x, z in L]  # the same outline, standing d mm lower


def bow(cx, cy, q, a0, a1, n=8):
    "points of an arc, angles from +x toward the player"
    return [
        [
            round(cx + q * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + q * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def notch_side(y, sign):
    "outline of one rack notch, from its rear lip to its front lip; sign -1: left edge of the plate, +1: right edge. x counts from the edge inward"
    m, half, deep = 1.9, 3.2, 10.5
    L = bow(m, y - half - m, m, 180, 90) + bow(deep - half, y, half, -90, 90, 16) + bow(m, y + half + m, m, -90, -180)
    return [[round(sign * (127.0 - x), 3), round(v, 3)] for x, v in L]


def plate_outline():
    q, a, b = 3.0, 127.0, 176.5
    left = [p for y in (51.46 - b, 301.46 - b) for p in notch_side(y, -1)]
    right = [p for y in (301.46 - b, 51.46 - b) for p in reversed(notch_side(y, 1))]
    return (
        bow(-a + q, -b + q, q, 270, 180)
        + left
        + bow(-a + q, b - q, q, 180, 90)
        + bow(a - q, b - q, q, 90, 0)
        + right
        + bow(a - q, -b + q, q, 0, -90)
    )


PLATE_XY = plate_outline()

w_, d_, h_ = float(CASE_W), float(CASE_D), float(CASE_H)
FRONT_XZ = [
    [-w_ / 2, h_],
    [-w_ / 2, 1.3],
    [-w_ / 2 + 0.1, 0.8],
    [-w_ / 2 + 0.38, 0.38],
    [-w_ / 2 + 0.8, 0.1],
    [-w_ / 2 + 1.3, 0.0],
]
FRONT_XZ = [[round(x, 3), round(z, 3)] for x, z in FRONT_XZ + [[-x, z] for x, z in reversed(FRONT_XZ)]]
PLAN_XY = (
    [[-w_ / 2, -d_ / 2]]
    + bow(-w_ / 2 + 1.3, d_ / 2 - 1.3, 1.3, 180, 90)
    + bow(w_ / 2 - 1.3, d_ / 2 - 1.3, 1.3, 90, 0)
    + [[w_ / 2, -d_ / 2]]
)
P.part(
    "case_shell",
    "Case: front wall, bottom and both sides, folded from one sheet",
    "chassis",
    dict(w=CASE_W, d=CASE_D, h=CASE_H),
    look=dict(type="chassis"),
    dims=dict(
        side_screw_y_mm=[51.9, 181.7, 301.3],
        side_screw_z_mm=74.2,
        side_small_screw=[14.7, 42.49],
        dish_dia=photo(8.7, "S33_R", "round pressed dish of the three large screws in each side, sister mixer", 0.7),
        sheet=SKIN,
        edge_r=f(1.0, "outside of the lower corners", 0.3),
        front_edge_r=photo(1.3, "PP", "upright edges between front and sides", 0.5),
        notch_w=f(11.0, "two notches in the upper edge of the front wall, middles at x 52.0 and 202.0", 0.3),
        notch_h=f(1.0, "the same notches", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="lower face of the case",
        c="photo",
        src="FRONT_D+REAR_D+BA+FR",
        tol=0.3,
        solids=[
            dict(pts=FRONT_XZ, d=round(d_, 2), within=dict(xy=PLAN_XY, h=round(h_, 2)), colour=BLACK),
            dict(box=[round(w_ - 2.0, 2), round(d_ + 8.0, 2), 90.0], at=[0, -5.0, 1.0], cut=True),
            dict(box=[10.9, 4.0, 3.0], at=[round(52.0 - 126.99, 2), round(d_ / 2 - 0.5, 2), round(h_ - 1.0, 2)], cut=True),
            dict(box=[10.9, 4.0, 3.0], at=[round(202.0 - 126.99, 2), round(d_ / 2 - 0.5, 2), round(h_ - 1.0, 2)], cut=True),
        ],
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine texture, half matt",
    detail=[
        "A plain box, 214 x 334 x 76.5 mm, much smaller than the plate above it: the plate stands out 20 mm at both sides and 9 mm at the front and the rear.",
        "Upright front edges and the lower edges are bends of about 1.3 mm radius; the sheet's cut edge shows all round the rear panel.",
        "Both sides are plain: no vent, no print, no handle (PP, AB1, AB2). Three black screws sit in round pressed dishes in a row 10 mm under the plate, one small screw stands near the rear edge: seen on the sister mixer RMX-33i, whose case is the same; this mixer's own front and rear drawing show the head of the small screw at the same height, 42.5 above the desk.",
        "The bottom, seen at a flat angle on the sister mixer, shows no opening and no vent, only the feet and one screw at each rear corner.",
    ],
    refs=[
        ("PP", "front wall, right side, bends"),
        ("AB2", "left side"),
        ("BA", "cut edge round the rear panel"),
        ("FRONT_D", "front outline"),
        ("FR", "front wall straight on"),
        ("S33_R", "right side with its screws, sister mixer"),
        ("S33_L", "left side with its screws, sister mixer"),
    ],
    build=[
        "Fold front, bottom and sides from 1 mm sheet, bends 1.3 mm outside radius, close the corners.",
        "Cut two notches 10.9 x 1.0 mm into the upper edge of the front wall for the plate's tabs.",
        "Leave the rear open for the rear panel.",
    ],
    unknown=["bottom seen from straight below: more screws, label", "inside"],
)
RW, RH = 211.2, 74.7  # rear panel: x 21.4 to 232.6, height 9.4 to 84.1 above the desk
PANEL_MID = [126.99, 46.75]
back = lambda x, z: [
    round(PANEL_MID[0] - x, 3),
    round(PANEL_MID[1] - z, 3),
]  # place on the rear panel seen from behind: right, down


def oblong(x, z, wide, high, q):
    u, v = back(x, z)
    return (
        bow(u - wide / 2 + q, v - high / 2 + q, q, 180, 270)
        + bow(u + wide / 2 - q, v - high / 2 + q, q, 270, 360)
        + bow(u + wide / 2 - q, v + high / 2 - q, q, 0, 90)
        + bow(u - wide / 2 + q, v + high / 2 - q, q, 90, 180)
    )


disc = lambda x, z, dia: [
    [round(back(x, z)[0] + dia / 2 * math.cos(math.radians(a)), 3), round(back(x, z)[1] + dia / 2 * math.sin(math.radians(a)), 3)]
    for a in range(0, 360, 10)
]
PANEL_XY = (
    [[-RW / 2, -RH / 2]]
    + [
        [round(PANEL_MID[0] - 60.0, 2), -RH / 2],
        [round(PANEL_MID[0] - 60.0, 2), -RH / 2 + 1.0],
        [round(PANEL_MID[0] - 44.0, 2), -RH / 2 + 1.0],
        [round(PANEL_MID[0] - 44.0, 2), -RH / 2],
    ]
    + [
        [RW / 2, -RH / 2],
        [RW / 2, RH / 2 - 1.4],
        [RW / 2 - 1.0, RH / 2 - 1.0],
        [RW / 2 - 1.6, RH / 2],
        [-RW / 2 + 1.6, RH / 2],
        [-RW / 2 + 1.0, RH / 2 - 1.0],
        [-RW / 2, RH / 2 - 1.4],
    ]
)
PANEL_HOLES = [
    disc(180.61, 23.51, 22.8),
    disc(153.41, 23.51, 22.8),
    oblong(213.33, 24.30, 9.4, 11.4, 0.3),
    oblong(36.68, 27.24, 3.15, 7.14, 0.8),
    oblong(172.61, 44.11, 12.6, 11.1, 0.3),
] + [oblong(x, z, 5.61, 4.2, 0.2) for x, z in ((101.65, 21.63), (82.65, 21.63), (143.26, 43.61), (85.49, 43.61))]
P.part(
    "rear_panel",
    "Rear panel, let into the open rear of the case",
    "plate",
    dict(
        w=r(RW, "inside the wall lines, with a gap of 0.4 at both sides", 0.4),
        hgt=r(RH, "from the case bottom to the top plate, with its gap", 0.4),
        h=est(1.0, "taken as thick as the sheet of the case, whose cut edge shows; its own edge is hidden", 0.4),
    ),
    look=dict(type="plate"),
    dims=dict(
        gap=photo(0.4, "BA", "dark gap to the cut edge of the case, left and right", 0.2),
        gap_below=photo(0.7, "BA", "dark gap above the case bottom", 0.3),
        corner_cut=r(1.9, "both lower corners are cut away", 0.3),
        notch_w=r(16.0, "one notch in the upper edge, middle at x 52.0", 0.5),
        notch_h=r(1.0, "the same notch", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=PANEL_XY, holes=PANEL_HOLES, h=1.0, colour=BLACK)],
        base="its inner face; x to the right and y down as seen from behind",
        c="photo",
        src="BA+REAR_D",
        tol=0.3,
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine texture, champagne print",
    detail=[
        "Flush with the cut edge of the case, with a narrow dark gap all round.",
        "Two small round dimples are pressed outward near the security slot.",
        "Cut-outs for the DC socket, the XLR plugs, the USB port, four slide switches and the security slot show dark gaps.",
    ],
    refs=[("BA", "edges, gaps, cut-outs, print"), ("REAR_D", "places"), ("B_REAR", "straight on"), ("U_REAR", "used unit")],
    build=["Cut the panel with its openings, press two dimples.", "Set it into the rear of the case, flush, 0.5 mm gap."],
    unknown=["how it is fastened inside"],
)
P.part(
    "top_cover",
    "Top plate with four rack notches, half black, half bare metal",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(
        corner_r=t(3.0, "corner", 0.3),
        notch_deep=t(10.5, "rack notch, from the edge to its inner end", 0.1),
        notch_high=t(6.4, "rack notch", 0.1),
        notch_mouth_r=t(1.9, "round corners at the mouth of the notch", 0.2),
        notch_from_rear=t(51.46, "middle of the rear pair from the rear edge", 0.1),
        notch_from_front=t(51.53, "middle of the front pair from the front edge", 0.1),
        black_field_d=t(208.05, "black lacquer from the rear edge to this line, over the whole width", 0.1),
    ),
    profile=dict(
        kind="plan",
        xy=PLATE_XY,
        base="lower face; outline from above, x and y from the middle of the plate",
        c="drw",
        src="TOP_D",
        tol=0.1,
    ),
    material="sheet metal, brushed",
    colour=SILVER,
    finish="fine straight brushing that runs from the rear to the front; bare part warm silver, satin; black part covered with see-through black lacquer, the brushing shines through",
    detail=[
        "One sheet, two colours: the rear 208 mm are black, the front 145 mm are bare metal. The border is a sharp straight line over the whole width; the knob CUE VOL and the frame of the effect strip stand on it.",
        "The cut edge of the sheet is bare all round, also at the black part, and shines as a bright line (BA, FR).",
        "Four notches with a round inner end, open to the left and right edge, so that the mixer can be screwed into a rack or a coffin.",
        "Nine black cross-head screws lie sunk in it; on the bare metal a bright sunk ring shows round each.",
        "Openings are only a little larger than the pieces in them; dark gaps show round keys, slots and knobs.",
        "Bent tabs hang from it into notches of the walls: two at the front, one at the rear.",
    ],
    refs=[
        ("TOP_D", "outline, openings, printing"),
        ("TP", SEEN),
        ("B_TOP", "colours in flat light"),
        ("B_HALF", "bare metal, close"),
        ("B_TRIM", "the border between black and bare, close"),
        ("BA", "edge from behind"),
        ("FR", "edge from the front"),
    ],
    build=[
        "Cut the plate with the outline given (the notches are part of it).",
        "Cut one opening for every control.",
        "Brushed metal material with the stripes along y; black see-through layer from the rear edge to y 208.05.",
        "Print champagne on the black part, black on the bare part.",
    ],
)
NOTCH_X = 3.6  # its middle counts from the edge of the plate, so that a rectangle of 13.6 reaches out over the edge
band = bow(3.7, 0, 3.2, -90, 90, 16)
P.part(
    "rack_notch",
    "Rack notch, cut edge",
    "other",
    dict(w=t(10.5, "depth of the notch"), d=t(6.4, "height of the notch"), h=PLATE),
    look=dict(type="label"),
    dims=dict(
        opening_w=t(13.7, "10.5 inside the plate, 3.2 reach out over its edge"),
        opening_d=t(6.4, "notch"),
        opening_corner_r=t(3.19, "round inner end"),
        mouth_r=t(1.9, "round corners at the edge of the plate", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-3.6, -3.2]]
                + band
                + [[-3.6, 3.2], [-3.6, 3.1]]
                + [[round(x - 0.1, 3), round(y * 3.1 / 3.2, 3)] for x, y in reversed(band)]
                + [[-3.6, -3.1]],
                h=2.0,
                colour=SILVER,
            )
        ],
        base="lower face of the plate; its x runs from the edge of the plate inward, 0 lies 3.6 from the edge",
        c="drw",
        src="TOP_D",
        tol=0.15,
    ),
    material="the same metal as the plate",
    colour=SILVER,
    finish="bare cut edge",
    detail=[
        "Only the cut edge. It helps a builder that makes the plate from a plain rectangle: the opening cuts the notch. The true outline of the plate with its notches and their round mouth corners is in the piece top_cover."
    ],
    refs=[("TOP_D", "outline and place"), ("TP", SEEN), ("AB1", "both front notches from the side"), ("U_TOP", "used unit")],
    build=["Part of the plate's outline: nothing to add."],
)
P.part(
    "plate_tab",
    "Bent tab of the top plate",
    "other",
    dict(
        w=f(11.0, "tab in its notch", 0.3),
        hgt=est(4.0, "only its upper 1.0 mm shows in the notch, the rest is hidden behind the wall", 3),
        h=est(1.0, "sheet", 0.4),
    ),
    look=dict(type="label"),
    dims=dict(shows=f(1.0, "below the plate", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.0, 4.0, 1.0], r=0.3, at=[0, 1.5, 0], colour="#b5b0a6", metal=True)],
        base="inner side of the wall",
        c="drw",
        src="FRONT_D",
        tol=0.3,
    ),
    material="metal, not painted",
    colour="#b5b0a6",
    finish="bare",
    detail=["Shows as a strip under the plate above two front screws and above one rear screw."],
    refs=[("FRONT_D", "two tabs"), ("REAR_D", "one tab"), ("B_REAR", "one tab, bright"), ("B_FRONT", SEEN)],
    build=["Flat strip behind the notch."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=f(18.2, "at the case", 0.1), h=FOOT),
    look=dict(type="foot"),
    dims=dict(low_dia=f(16.9, "just above the rounded lower edge", 0.2), low_edge_r=f(0.9, "round lower edge", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[0.0, 0.0], [7.5, 0.0], [7.95, 0.12], [8.27, 0.45], [8.45, 0.92], [9.1, 7.62], [0.0, 7.62]],
        base="desk",
        c="drw",
        src="FRONT_D",
        tol=0.2,
    ),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    detail=["Conical: wider at the case than at the desk."],
    refs=[
        ("FRONT_D", "outline, place across"),
        ("REAR_D", "the same from behind"),
        ("S33_R", "place from front to rear, sister mixer"),
        ("S33_L", "the same from the left"),
        ("B_REAR", SEEN),
        ("B_FRONT", SEEN),
    ],
    build=["Revolve the outline."],
    unknown=["the screw in its middle"],
)

# ---- knobs: the side outlines are those of the maker's CAD in the front and rear view of this manual
DOWN_SMALL, DOWN_BIG, CAP_UP, XF_UP, KEY_UP = (
    0.2,
    0.3,
    0.0,
    0.3,
    2.5,
)  # how far the real pieces stand from the drawing's height, read from the solved photos


def flutes(r0, r1, z0, z1, deep, wide, first=30, step=30, count=11):
    "round grooves that follow the cone of the knob; none under the pointer"
    q = (wide * wide / 4 + deep * deep) / (2 * deep)
    lean = (r0 - r1) / 16.64
    out = []
    for k in range(count):
        a = first + step * k
        x, y = pol(a, r0 - deep + q - lean * z0)
        ux, uy = pol(a, -lean)
        out.append(
            dict(cyl=[round(2 * q, 3), 19.0], at=[round(x, 3), round(y, 3), z0], axis=[round(ux, 4), round(uy, 4), 1.0], cut=True)
        )
    return out


SMALL = [[0.0, 0.5], [6.9, 0.5], [5.44, 17.14], [5.29, 17.42], [4.94, 17.6], [0.0, 17.6]]
BIG = [[0.0, 1.2], [8.5, 1.2], [8.5, 3.8], [7.53, 17.14], [7.38, 17.42], [7.04, 17.6], [0.0, 17.6]]


def lowered(L, by):
    for q in L:
        if "at" in q:
            q["at"] = [q["at"][0], q["at"][1], round(q["at"][2] - by, 3)]
        else:
            q["at"] = [0, 0, -by]
    return L


def small_knob(ring, line, body, metal):
    return lowered(
        [dict(rz=SMALL, colour=body)]
        + flutes(6.9, 5.44, 1.16, 17.6, 0.5, 1.9)
        + [
            dict(rz=[[6.4, 0.05], [7.88, 0.05], [7.88, 0.16], [6.9, 0.55], [6.4, 0.55], [6.4, 0.05]], colour=ring),
            dict(
                pts=[
                    [-7.45, 0.3],
                    [-7.3, 0.6],
                    [-5.86, 17.2],
                    [-5.5, 17.85],
                    [-5.0, 18.1],
                    [-3.0, 18.1],
                    [-2.75, 17.9],
                    [-2.75, 17.2],
                    [-5.0, 17.2],
                    [-6.5, 0.3],
                ],
                d=1.6,
                turn=90,
                colour=line,
            ),
        ],
        DOWN_SMALL,
    )


def big_knob(ring, line, body, metal):
    return lowered(
        [dict(rz=BIG, colour=body, **({"metal": True} if metal else {}))]
        + flutes(8.5, 7.53, 5.1, 17.6, 1.0, 2.45)
        + [
            dict(rz=[[0.0, 0.0], [8.05, 0.0], [8.02, 1.2], [0.0, 1.2]], colour=GLOSS),
            dict(rz=[[8.0, 1.2], [9.5, 1.2], [9.46, 2.74], [8.55, 3.8], [8.0, 3.8], [8.0, 1.2]], colour=ring),
            dict(
                pts=[
                    [-9.4, 2.9],
                    [-8.75, 3.9],
                    [-7.98, 17.2],
                    [-7.6, 17.85],
                    [-7.1, 18.1],
                    [-3.2, 18.1],
                    [-3.0, 17.9],
                    [-3.0, 17.2],
                    [-7.0, 17.2],
                    [-8.0, 2.9],
                ],
                d=1.6,
                turn=90,
                colour=line,
            ),
        ],
        DOWN_BIG,
    )


def knob_part(id, name, big, ring, line, body, metal, where, refs):
    d = DOWN_BIG if big else DOWN_SMALL
    z = lambda v, how, tol=0.15: f(round(v - d, 2), how, tol)
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=f(17.0 if big else 13.8, "body at the bottom", 0.1),
            skirt_dia=f(19.0 if big else 15.76, "light ring at the foot", 0.1),
            h=z(18.1, "top of the pointer rib above the panel", 0.3),
        ),
        look=dict(
            type="knob",
            style="pointer ring " + ("white" if metal else "pale blue"),
            body_color=body,
            cap_color=body,
            ring_color=ring,
            pointer_color=line,
        ),
        dims=dict(
            top_dia=f(15.06 if big else 10.88, "body just under the upper edge", 0.1),
            flat_top_dia=f(14.08 if big else 9.88, "flat top", 0.1),
            top_h=z(17.6, "flat top above the panel", 0.3),
            flute_count=11,
            flute_w=t(2.45 if big else 1.9, "groove at the surface", 0.15),
            flute_deep=t(1.0 if big else 0.5, "groove", 0.1),
            flute_from=z(5.1 if big else 1.14, "lower end of the grooves above the panel", 0.2),
            pointer_w=t(1.6, "rib", 0.15),
            pointer_from_r=t(3.0 if big else 2.75, "inner end of the pointer on the flat top", 0.3),
            pointer_rises=f(0.5, "above the flat top", 0.1),
            ring_from=z(1.19 if big else 0.1, "lower edge of the ring" + ("" if big else "; it lies in the mouth of the hole")),
            ring_top=z(3.8 if big else 0.55, "upper edge of the ring"),
            opening_dia=t(17.0, "hole in the plate", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=(big_knob if big else small_knob)(ring, line, body, metal),
            base="top face",
            c="drw",
            src="FRONT_D+TOP_D",
            tol=0.15,
        ),
        material=(
            "plastic, coated gold, ring and pointer moulded in milky white"
            if metal
            else "plastic, soft-touch black, ring and pointer moulded in milky pale blue"
        ),
        colour=body,
        finish="satin metal" if metal else "matt",
        detail=[
            "11 round flutes, 30 degrees apart, none under the pointer; their lower ends are round.",
            "Pointer rib 1.6 wide, runs from near the middle of the flat top over the edge down to the ring.",
            where,
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "scale dots or arc from -150 to +150 degrees", 2)),
        mount="push fit on the potentiometer shaft",
        refs=refs
        + [
            ("FRONT_D", "side outline"),
            ("TOP_D", "plan"),
            ("TP", "from above, lit by the keys"),
            ("PP", "side"),
            ("AB1", "side"),
        ],
        build=[
            "Revolve the outline.",
            "Cut 11 leaning flutes with round lower ends.",
            "Add the ring and the pointer rib, round their edges by 0.3 mm.",
        ],
        unknown=["shaft"],
    )


knob_part(
    "knob_small",
    "Small knob, black, pale blue ring",
    False,
    ICE,
    "#c3d2dc",
    SOFT,
    False,
    "Used for AUX/MIC, GAIN, HIGH, MID, LOW, CUE MIX, CUE VOL and BOOTH; the equaliser knobs click in the middle.",
    [("B_TRIM", "CUE VOL from the side, close"), ("B_EQ", "CUE MIX, close")],
)
knob_part(
    "knob_master",
    "Large knob, black, pale blue ring",
    True,
    ICE,
    "#c3d2dc",
    SOFT,
    False,
    "Used once, for MASTER.",
    [("BA", "from behind, close"), ("U_ANGLE", "used unit")],
)
knob_part(
    "knob_gold",
    "Large knob, gold, white ring",
    True,
    SNOW,
    "#ffffff",
    GOLD,
    True,
    "Used for the two DYNAMIC FX knobs; clicks in the middle. The black lacquer round it carries two thick grey arcs. On the maker's photos green light of the keys mirrors in it.",
    [("B_TRIM", "from the side, close"), ("B_KEYS", "both, close")],
)
P.part(
    "trimmer",
    "Fader curve trimmer",
    "knob",
    dict(dia=t(8.0, "finely ribbed knob"), h=f(5.18, "top above the panel", 0.3)),
    look=dict(type="knob", style="smooth no_pointer", body_color=GLOSS, cap_color="#232324"),
    dims=dict(
        opening_dia=t(9.02, "hole in the plate"),
        top_dia=f(7.0, "flat top", 0.1),
        top_print_dia=t(6.27, "inner ring on the top face", 0.1),
        rib_top=f(4.8, "upper end of the ribs", 0.15),
        rib_count=est(56, "fine upright ribs, 0.45 mm apart in the front drawing", 10),
        dot_dia=photo(0.95, "TP", "white dot", 0.15),
        dot_r=photo(2.6, "TP", "dot from the middle", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.0], [3.9, -1.0], [3.9, 4.7], [3.5, 5.18], [0, 5.18]], colour="#1c1c1e")]
        + [
            dict(
                box=[0.24, 0.3, 4.9],
                at=[round(4.0 * math.sin(k * math.pi / 28), 3), round(-4.0 * math.cos(k * math.pi / 28), 3), -0.1],
                turn=round(k * 180 / 28, 2),
                colour="#55565a",
                metal=True,
            )
            for k in range(56)
        ]
        + [dict(cyl=[0.95, 0.05], at=[0, -2.6, 5.18], colour="#f4f4f4")],
        base="top face",
        c="drw",
        src="FRONT_D+TOP_D",
        tol=0.2,
    ),
    material="black plastic, top face with a fine turned grain",
    colour="#1c1c1e",
    finish="glossy; the ribs mirror light like chrome",
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "the two signs below stand for the two ends", 40)),
    refs=[("TOP_D", "plan"), ("FRONT_D", "side, ribs"), ("B_TRIM", "both, close"), ("B_HALF", "side"), ("TP", SEEN)],
    build=["Revolve the knob.", "Add fine ribs round it.", "Add the dot."],
)

# ---- faders
# the cap: plan 20.02 x 11.0 in the top view; edges measured on three solved photos (PP, AB1, AB2), both channel caps, spread 0.3. The front view draws it 22.2 wide, the photos do not show that
WIDE = [[10.01, 1.9], [9.68, 14.6], [9.42, 15.6], [8.85, 16.2], [8.0, 16.4]]
NARROW = [[5.5, 1.9], [3.3, 14.9], [2.9, 15.9], [2.3, 16.4]]
both_sides = lambda L, s=0.0, top=0.0: [[x - s, min(z, 16.4 - top)] for x, z in L] + [
    [-(x - s), min(z, 16.4 - top)] for x, z in reversed(L)
]


def cap(up):
    lift = lambda L: [[x, round(z + up, 3)] for x, z in L]
    return [
        dict(
            pts=lift(both_sides(WIDE)),
            d=11.2,
            within=dict(pts=lift(both_sides(NARROW)), d=20.4, turn=90),
            colour=NICKELCAP,
            metal=True,
        ),
        dict(box=[30, 1.0, 3.0], at=[0, 0, round(15.85 + up, 3)], cut=True),
        dict(pts=lift(both_sides(WIDE, 0.25, 0.55)), d=1.02, colour="#0d0d0e"),
        dict(box=[4.0, 1.2, 6.0], at=[0, 0, -4.0], colour=GLOSS),
    ]


CAP_REFS = [
    ("B_HALF", "both kinds, close"),
    ("FRONT_D", "both outlines"),
    ("TOP_D", "plan"),
    ("PP", "side"),
    ("FR", "from the front"),
    ("U_ANGLE", "used unit"),
]
for id, name, up, typ in (
    ("fader_cap", "Channel fader cap", CAP_UP, "channel_fader"),
    ("crossfader_cap", "Crossfader cap", XF_UP, "crossfader"),
):
    tall = round(16.4 + up, 2)
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=t(20.02, "long side at the foot; photos 20.0 to 20.2", 0.2),
                d=t(11.0, "short side at the foot", 0.3),
                h=photo(tall, "PP", "top above the panel; three solved photos, line in the groove at 15.7", 0.4),
                color=NICKELCAP,
                finish="satin metal",
                line=True,
                line_color="#0d0d0e",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            base_above_panel=photo(
                round(1.9 + up, 2), "PP", "underside above the panel, four corners in three solved photos", 0.3
            ),
            cap_h=photo(14.5, "PP", "the cap itself", 0.4),
            top_w=photo(19.0, "PP", "length of the black line on the top, three solved photos", 0.3),
            top_d=photo(4.6, "PP", "flat top, short side", 0.5),
            shoulder_d=photo(6.6, "PP", "short side where the rounding of the top begins, 14.9 above the panel", 0.5),
            corner_r=f(2.0, "upper corners seen along the slot", 0.3),
            line_w=t(1.2, "black line", 0.1),
            line_deep=est(0.5, "the line lies in a groove, seen in B_HALF", 0.2),
            stem_w=est(4.0, "hidden under the cap", 2),
        ),
        profile=dict(kind="solids", solids=cap(up), base="top face", c="photo", src="TOP_D+PP+AB1+AB2", tol=0.35),
        material="satin metal shell or metal-coated plastic, black insert",
        colour=NICKELCAP,
        finish="satin, warm silver like the plate",
        detail=[
            "A black line runs over the top and down both narrow ends in a shallow groove.",
            "Broad faces are plain and slope to the top; light breaks softly along a line in the middle of each broad face, as if it were folded by one or two degrees (PP, AB1, AB2).",
            "Short faces slope much less; upper corners are round, upright edges are rounded by about 0.4 mm.",
            "The front view of the manual draws the cap 22.2 mm wide and 0.7 mm lower; the top view and all photos say 20.0, so 20.0 is given here.",
        ],
        motion=dict(
            kind="slide",
            axis="y" if typ != "crossfader" else "x",
            travel_mm=t(44.0 if typ != "crossfader" else 41.51, "scale, first to last line", 1),
        ),
        mount="push fit on the lever",
        refs=CAP_REFS,
        build=[
            "Take the body that both outlines share.",
            "Round the edges by 0.5 mm.",
            "Cut the groove and lay in the black strip.",
        ],
        unknown=["lever of the fader"],
        same_as=None if typ != "crossfader" else "fader_cap",
    )
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(
        w=t(117.7, "plate; the drawn cut-out line less the gap", 0.2),
        d=t(29.7, "plate; the drawn cut-out line less the gap", 0.2),
        h=est(1.5, "sheet like the top plate", 0.6),
    ),
    look=dict(type="plate"),
    dims=dict(
        opening_w=t(118.0, "cut-out in the top plate"),
        opening_d=t(30.0, "cut-out in the top plate"),
        opening_corner_r=photo(2.0, "TP", "cut-out", 0.4),
        corner_r=photo(1.85, "TP", "corner", 0.4),
        slot_w=t(4.0, "slot across"),
        slot_len=t(58.0, "slot, round ends"),
        below_panel=est(0.1, "flush in B_HALF", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[117.7, 29.7, 1.5], r=1.85, bevel=0.15, colour=SILVER, metal=True),
            dict(box=[58.0, 4.01, 9.0], r=2.0, at=[0.0, -0.01, -3.0], cut=True),
            dict(cyl=[6.0, 0.6], at=[-52.49, -0.01, 1.0], cut=True),
            dict(cyl=[6.0, 0.6], at=[52.51, -0.01, 1.0], cut=True),
        ],
        base="its own underside",
        c="drw",
        src="TOP_D+TP",
        tol=0.2,
    ),
    material="the same brushed metal as the front half of the top plate",
    colour=SILVER,
    finish="brushed, the stripes run from the rear to the front like those of the plate round it; black scale lines",
    detail=[
        "Lies flush in the top plate and covers the crossfader; two screws hold it, so that the fader can be changed.",
        "A thin dark gap runs round it; its edge has a narrow bright bevel.",
    ],
    refs=[("TOP_D", "outline, slot, scale"), ("TP", SEEN), ("B_HALF", "close")],
    build=["Cut the plate and its slot.", "Place it flush with the top face, 0.15 mm gap all round."],
    unknown=["its bent edge under the plate"],
)

# ---- switches
P.part(
    "slide_frame",
    "Slide switch body in its window",
    "bezel",
    dict(w=t(11.3, "window across", 0.1), d=t(7.0, "window along", 0.1), h=est(1.0, "black body under the plate", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(11.3, "window", 0.1),
        opening_d=t(7.0, "window", 0.1),
        opening_corner_r=t(0.3, "window", 0.2),
        floor_below_panel=est(2.5, "black floor seen beside the knob in B_KEYS", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.24, 6.96, 0.8], r=0.3, colour="#060607")],
        base="floor of the window",
        c="est",
        src="B_KEYS",
        tol=1,
    ),
    material="black plastic",
    colour="#060607",
    finish="matt",
    refs=[("TOP_D", "window"), ("B_KEYS", "close"), ("B_EQ", "close")],
    build=["Cut the window, put a black floor 2.5 mm below the panel."],
)
SLIDE_H = 2.6
P.part(
    "slide_knob",
    "Slide switch knob",
    "switch",
    dict(
        w=t(5.52, "foot, along the travel", 0.1),
        d=t(6.6, "foot, across", 0.1),
        h=photo(SLIDE_H, "PP", "top above the panel", 0.5),
    ),
    look=dict(type="switch", style="slide", cap_color=SOFT),
    dims=dict(
        top_w=t(4.0, "flat top along the travel", 0.1),
        top_d=t(6.2, "flat top across", 0.1),
        mark_w=t(1.02, "pale mark", 0.1),
        mark_d=t(4.73, "pale mark", 0.1),
        shoulder_h=est(1.8, "where the sides begin to slope, B_KEYS", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-2.76, -2.0], [2.76, -2.0], [2.76, SLIDE_H - 0.8], [2.0, SLIDE_H], [-2.0, SLIDE_H], [-2.76, SLIDE_H - 0.8]],
                d=6.6,
                within=dict(
                    pts=[
                        [-3.3, -2.0],
                        [3.3, -2.0],
                        [3.3, SLIDE_H - 0.45],
                        [3.1, SLIDE_H],
                        [-3.1, SLIDE_H],
                        [-3.3, SLIDE_H - 0.45],
                    ],
                    d=6.0,
                    turn=90,
                ),
                colour=SOFT,
            ),
            dict(box=[1.02, 4.73, 0.05], at=[0, 0, SLIDE_H], colour="#e9e2d8"),
        ],
        base="top face",
        c="drw",
        src="TOP_D+B_KEYS",
        tol=0.4,
    ),
    material="plastic",
    colour=SOFT,
    finish="satin black, pale mark",
    motion=dict(kind="slide", axis="x", travel_mm=t(4.0, "two places, 2.0 to each side of the middle", 0.2)),
    refs=[("TOP_D", "plan, place and mark"), ("B_KEYS", "three facets and the mark, close"), ("B_EQ", "close"), ("TP", SEEN)],
    build=["Extrude the outline.", "Add the pale mark."],
)
P.part(
    "lever_well",
    "Black well of an input lever",
    "bezel",
    dict(w=t(20.2, "slot", 0.1), d=t(7.0, "slot", 0.1), h=est(1.0, "black floor", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(20.2, "slot", 0.1),
        opening_d=t(7.0, "slot", 0.1),
        opening_corner_r=t(3.49, "round ends", 0.1),
        floor_below_panel=est(5.0, "no floor can be seen in the pictures", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[20.1, 6.9, 1.0], r=3.4, colour="#050506")],
        base="floor of the well",
        c="est",
        src="TP",
        tol=1,
    ),
    material="black plastic",
    colour="#050506",
    finish="matt",
    refs=[("TOP_D", "slot"), ("TP", SEEN), ("B_TOP", "from above")],
    build=["Cut the slot with round ends."],
)
LEVER_UP = 10.85
P.part(
    "lever",
    "Input select lever",
    "lever",
    dict(
        dia=photo(4.5, "TP", "across the lever", 0.3),
        h=photo(
            round(9.3 + LEVER_UP, 2),
            "PP",
            "from its turning point to the end; the turning point lies about 9.3 below the top face, the rest shows",
            0.8,
        ),
    ),
    look=dict(type="switch", style="toggle", cap_color=SOFT),
    dims=dict(
        above_panel=photo(LEVER_UP, "PP", "end of an upright lever above the panel", 0.6),
        pivot_below_panel=est(9.3, "turning point as measured on the sister mixer RMX-22i with the same lever", 1.0),
        lean_deg=est(31, "from upright in both outer places, sister mixer RMX-22i", 3),
        end_bevel=est(0.5, "narrow bright line round the end face", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.25, 0], [2.25, 8.8 + LEVER_UP], [1.75, 9.3 + LEVER_UP], [0, 9.3 + LEVER_UP]], colour="#1a1a1b")
        ],
        base="turning point",
        c="photo",
        src="PP+TP",
        tol=0.4,
    ),
    material="metal lever with a black sleeve",
    colour="#1a1a1b",
    finish="satin",
    refs=[
        ("TP", "upright, from above"),
        ("PP", "upright, from the side"),
        ("AB2", "upright, from the left"),
        ("BA", "from behind"),
        ("TOP_D", "place"),
    ],
    build=["Cylinder with a small bevel at its flat end; it stands upright or leans 31 degrees to the left or right."],
    motion=dict(kind="flip", axis="y", range_deg=est(62, "three places: left, upright, right", 6)),
)


# ---- keys
def key(id, name, lit, where, refs, inks):
    P.part(
        id,
        name,
        "button",
        dict(
            w=t(14.0, "foot"),
            d=t(9.0, "foot"),
            h=photo(KEY_UP, "AB1", "top above the panel; key tops in three solved photos give 2.1 to 2.9, the drawing 2.0", 0.4),
        ),
        look=dict(type="button", style="framed", light=lit),
        dims=dict(
            corner_r=t(1.5, "foot", 0.3),
            top_print_w=photo(12.2, "TP", "black field", 0.3),
            top_print_d=photo(7.3, "TP", "black field", 0.3),
            top_print_r=photo(0.9, "TP", "black field", 0.3),
            opening_w=t(15.0, "hole in the plate"),
            opening_d=t(10.0, "hole in the plate"),
            opening_corner_r=t(2.0, "hole in the plate", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    inset=[[0, -2.0], [0, KEY_UP - 0.8], [0.12, KEY_UP - 0.4], [0.45, KEY_UP - 0.08]],
                    w=14.0,
                    d=9.0,
                    r=1.5,
                    colour=KEYBLUE,
                    glow=0.25,
                ),
                dict(box=[12.2, 7.3, 0.08], r=0.9, bevel=0.02, at=[0, 0, KEY_UP - 0.08], colour="#272c33"),
            ],
            base="top face",
            c="drw",
            src="TOP_D+FRONT_D+TP",
            tol=0.2,
        ),
        material="milky silicone rubber, top printed black",
        colour=KEYBLUE,
        finish="sides matt",
        light=dict(
            colour=lit,
            where="the frame round the black field and the word on it",
            off="milky blue-grey frame and word, dark grey field #272c33 (B_KEYS)",
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual for a rubber key", 0.4)),
        printed="black field with the word left clear, letters " + inks,
        detail=[where],
        refs=refs,
        build=["Box with upright sides, upper edge rounded by about 0.5 mm.", "Black print on top with the word left open."],
    )


key(
    "key_fx",
    "Effect key (PHASE / FLANGE, WHITE NOISE, LPF/HPF FILTER, GATE / CRUSH)",
    LIT_GREEN,
    "Two lines of words on each key; on the maker's photos all four are lit green.",
    [
        ("B_KEYS", "all four switched off, close"),
        ("TOP_D", "plan"),
        ("FRONT_D", "side"),
        ("TP", "lit, from above"),
        ("AB1", "lit, sides, height"),
    ],
    "2.3 mm high",
)
key(
    "key_cue",
    "CUE key",
    LIT_WHITE,
    "The same key as the effect keys, with white light.",
    [("B_TRIM", "switched off, close"), ("TOP_D", "plan"), ("TP", "lit, from above"), ("AB2", "lit, sides")],
    "3.1 mm high",
)

# ---- lamps, meters
P.part(
    "led_peak",
    "SG/PK lamp",
    "led",
    dict(dia=t(3.4, "lens", 0.15), h=est(0.6, "as the effect lamp", 0.3)),
    look=dict(type="lamp", style="led", light="#ff2a1c"),
    dims=dict(opening_dia=t(3.5, "hole", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.5], [1.7, -1.5], [1.7, 0.1], [1.25, 0.45], [0.6, 0.6], [0, 0.6]],
        base="top face",
        c="drw",
        src="TOP_D",
        tol=0.3,
    ),
    material="milky clear plastic",
    colour="#b8b4a8",
    finish="glossy",
    light=dict(
        colour="#ff2a1c",
        where="whole lens: the manual calls it a level lamp for signal and peak; its colours are not told",
        off="milky pale grey",
    ),
    refs=[("TOP_D", "plan"), ("TP", "off, from above"), ("USE", "level lamp of the microphone")],
    build=["Revolve the outline."],
)
P.part(
    "led_fx",
    "Effect lamp",
    "led",
    dict(dia=t(3.4, "lens", 0.15), h=photo(0.7, "B_KEYS", "dome above the panel", 0.4)),
    look=dict(type="lamp", style="led", light="#3dff6a"),
    dims=dict(opening_dia=t(3.5, "hole", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.5], [1.7, -1.5], [1.7, 0.1], [1.3, 0.5], [0.6, 0.7], [0, 0.7]],
        base="top face",
        c="drw",
        src="TOP_D+B_KEYS",
        tol=0.3,
    ),
    material="clear green plastic",
    colour="#2f9a5a",
    finish="glossy",
    light=dict(colour="#3dff6a", where="whole lens, very bright green", off="clear green"),
    refs=[("B_KEYS", "off, close, behind the gold knob"), ("TOP_D", "plan"), ("TP", "lit"), ("AB2", "lit"), ("B_TOP", "off")],
    build=["Revolve the outline."],
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(
        w=t(5.6, "window; the hole is 5.70", 0.1),
        d=t(75.6, "window; the hole is 75.72", 0.1),
        h=est(0.65, "above the panel, as on the sister mixer RMX-22i", 0.3),
    ),
    look=dict(type="led_meter", style="dark window"),
    dims=dict(
        corner_r=t(2.8, "round ends", 0.1),
        opening_w=t(5.7, "slot in the plate", 0.1),
        opening_d=t(75.72, "slot in the plate", 0.1),
        opening_corner_r=t(2.84, "slot in the plate", 0.1),
        top_edge=t(0.7, "sloping rim: the inner line is 1.4 smaller on every side, half of it is the slope", 0.4),
        leds_below_window_top=est(1.6, "lamps lie behind the window", 0.8),
        led_w=t(2.0, "field across", 0.1),
        led_d=t(5.0, "field along", 0.1),
        led_pitch=t(6.0, "field to field", 0.02),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.0], [0, 0.15], [0.6, 0.65]], w=5.6, d=75.6, r=2.79, colour="#101313", alpha=0.45)],
        base="top face",
        c="drw",
        src="TOP_D",
        tol=0.2,
    ),
    material="smoky clear plastic",
    colour="#101313",
    finish="glossy",
    light=dict(
        colour="#4be01c, #e0c040, #f0304a",
        where="twelve fields behind the window: 2 red at the rear, 2 yellow, 8 green",
        off="the fields stay coloured: dark red #7a2226, dull yellow #a49a3a, green #2f7a4e (B_TOP)",
    ),
    refs=[
        ("B_TOP", "switched off: dark red, yellow and green fields"),
        ("TOP_D", "plan, twelve fields"),
        ("TP", "green lit, yellow and red off"),
        ("AB1", SEEN),
    ],
    build=["Long window with round ends.", "Twelve lamps behind it."],
)

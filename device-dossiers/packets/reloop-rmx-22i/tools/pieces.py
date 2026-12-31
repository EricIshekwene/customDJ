# ---- 3. pieces of the case and of the top -----------------------------------------------------------------------------------
BLACK, SOFT, GLOSS, PRINT, GREY, BLUE, AMBER = "#19191a", "#17181a", "#0a0a0b", "#eeeef0", "#8b8d90", "#149fc8", "#ffb02e"
LIT_BLUE = "#35aee6"
METER = ["#f0304a"] * 2 + ["#ffd34a"] * 2 + ["#d6e01e"] * 8  # from the rear: 2 red, 2 amber, 8 yellow green (TP, TH_TOP)
DRAWN, SEEN = "size and place in the drawing", "real look"
pol = lambda a, q: (
    q * math.sin(math.radians(a)),
    -q * math.cos(math.radians(a)),
)  # angle from the rear edge, clockwise from above
CASE_W, CASE_D, CASE_H = X1 - X0, Y1 - Y0, H - PLATE - FOOT
SKIN = photo(1.0, "TH_REAR", "cut edge of the shell beside and below the rear panel", 0.15)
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
    m, half, deep = 1.9, 3.2, 10.4
    L = bow(m, y - half - m, m, 180, 90) + bow(deep - half, y, half, -90, 90, 16) + bow(m, y + half + m, m, -90, -180)
    return [[round(sign * (127.0 - x), 3), round(v, 3)] for x, v in L]


def plate_outline():
    q, a, b = 3.0, 127.0, 176.4
    left = [p for y in (51.2 - b, 301.6 - b) for p in notch_side(y, -1)]
    right = [p for y in (301.6 - b, 51.2 - b) for p in reversed(notch_side(y, 1))]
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
        side_small_screw=[14.7, 42.5],
        dish_dia=photo(8.7, "S33_R", "round pressed dish of the three large screws in each side", 0.7),
        sheet=SKIN,
        edge_r=photo(1.3, "TH_REAR", "outside of the lower corners", 0.3),
        front_edge_r=photo(1.3, "TH_LOW", "upright edges between front and sides", 0.4),
        notch_w=f(10.9, "two notches in the upper edge of the front wall, middles at x 52.4 and 202.3", 0.3),
        notch_h=f(1.0, "the same notches", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="lower face of the case",
        c="photo",
        src="TH_LOW+FRONT_D+TH_REAR",
        tol=0.3,
        solids=[
            dict(pts=FRONT_XZ, d=round(d_, 2), within=dict(xy=PLAN_XY, h=round(h_, 2)), colour=BLACK),
            dict(box=[round(w_ - 2.0, 2), round(d_ + 8.0, 2), 90.0], at=[0, -5.0, 1.0], cut=True),
            dict(box=[10.9, 4.0, 3.0], at=[round(52.4 - 126.89, 2), round(d_ / 2 - 0.5, 2), round(h_ - 1.0, 2)], cut=True),
            dict(box=[10.9, 4.0, 3.0], at=[round(202.3 - 126.89, 2), round(d_ / 2 - 0.5, 2), round(h_ - 1.0, 2)], cut=True),
        ],
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine texture, half matt",
    detail=[
        "A plain box, 214 x 334 x 76 mm, much smaller than the plate above it: the plate stands out 20 mm at both sides and 9 mm at the front and the rear.",
        "Upright front edges and the lower edges are bends of about 1.3 mm radius; the sheet's cut edge shows all round the rear panel.",
        "Both sides are plain: no vent, no print, no handle. Three black screws sit in round pressed dishes in a row 10 mm under the plate, one small screw near the rear edge; seen on the sister mixer RMX-33i, whose case is the same. On this mixer's own photos the plate hides that row, and the small screw stands at the same place.",
        "The bottom, seen at a flat angle on the sister mixer, shows no opening and no vent, only the feet and one screw at each rear corner.",
    ],
    refs=[
        ("TH_LOW", "front wall, right side, bends"),
        ("TH_REAR", "cut edge round the rear panel"),
        ("FRONT_D", "front outline"),
        ("B_FRONT", "front wall straight on"),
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
RW, RH = 210.7, 74.65  # rear panel: x 21.5 to 232.2, height 9.5 to 84.15 above the desk
PANEL_MID = [126.85, 46.83]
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
        [round(PANEL_MID[0] - 59.7, 2), -RH / 2],
        [round(PANEL_MID[0] - 59.7, 2), -RH / 2 + 1.0],
        [round(PANEL_MID[0] - 43.7, 2), -RH / 2 + 1.0],
        [round(PANEL_MID[0] - 43.7, 2), -RH / 2],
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
    disc(180.57, 23.5, 22.8),
    disc(153.37, 23.5, 22.8),
    oblong(213.25, 24.65, 9.3, 11.3, 0.3),
    oblong(36.45, 26.9, 3.1, 7.2, 0.8),
    oblong(101.95, 21.6, 5.3, 4.7, 0.2),
    oblong(82.95, 21.6, 5.3, 4.7, 0.2),
]
P.part(
    "rear_panel",
    "Rear panel, let into the open rear of the case",
    "plate",
    dict(
        w=photo(RW, "TH_REAR", "between the dark gaps at both sides", 0.4),
        hgt=photo(RH, "TH_REAR", "from the dark gap above the case bottom to the top plate", 0.4),
        h=est(1.0, "taken as thick as the sheet of the case, whose cut edge shows; its own edge is hidden", 0.4),
    ),
    look=dict(type="plate"),
    dims=dict(
        gap=photo(0.5, "TH_REAR", "dark gap to the cut edge of the case, left and right", 0.15),
        gap_below=photo(0.7, "TH_REAR", "dark gap above the case bottom", 0.2),
        corner_cut=photo(1.5, "TH_REAR", "both lower corners are cut away", 0.3),
        notch_w=r(16.0, "one notch in the upper edge, middle at x 51.7", 0.3),
        notch_h=r(1.0, "the same notch", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=PANEL_XY, holes=PANEL_HOLES, h=1.0, colour=BLACK)],
        base="its inner face; x to the right and y down as seen from behind",
        c="photo",
        src="TH_REAR+REAR_D",
        tol=0.3,
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine texture, white print",
    detail=[
        "Flush with the cut edge of the case, with a narrow dark gap all round.",
        "Two small round dimples are pressed outward near the security slot.",
        "Cut-outs for the DC socket, the XLR plugs, the slide switches and the security slot show dark gaps.",
    ],
    refs=[
        ("TH_REAR", "edges, gaps, cut-outs at 3,000 px"),
        ("REAR_D", "places"),
        ("BA", "the same with the current print"),
        ("B_REAR", "straight on"),
    ],
    build=["Cut the panel with its openings, press two dimples.", "Set it into the rear of the case, flush, 0.5 mm gap."],
    unknown=["how it is fastened inside"],
)
P.part(
    "top_cover",
    "Top plate with four rack notches",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(
        corner_r=t(3.0, "corner", 0.4),
        edge_round=photo(0.9, "TH_REAR", "both long edges of the sheet are round, with a bright line between them", 0.3),
        notch_deep=photo(10.4, "TH_TOP", "rack notch, from the edge to its inner end", 0.15),
        notch_high=photo(6.4, "TH_TOP", "rack notch", 0.15),
        notch_mouth_r=photo(1.9, "TH_TOP", "round corners at the mouth of the notch", 0.3),
        notch_from_rear=t(51.2, "middle of the rear pair from the rear edge", 0.2),
        notch_from_front=t(51.2, "middle of the front pair from the front edge", 0.2),
    ),
    profile=dict(
        kind="plan",
        xy=PLATE_XY,
        base="lower face; outline from above, x and y from the middle of the plate",
        c="drw",
        src="TOP_D+TH_TOP",
        tol=0.2,
    ),
    material="sheet steel, painted",
    colour="#121315",
    finish="black, very fine metallic grain, half gloss, silk-screened",
    detail=[
        "Four notches with a round inner end, open to the left and right edge, so that the mixer can be screwed into a rack or a coffin.",
        "Nine black cross-head screws lie sunk in it.",
        "Openings are only a little larger than the pieces in them; dark gaps show round keys, slots and knobs.",
        "Three bent tabs of bare metal hang from it into notches of the walls: two at the front, one at the rear.",
    ],
    refs=[
        ("TOP_D", "outline, openings, printing"),
        ("TH_TOP", "notches, corners, openings at 12 px per mm"),
        ("TP", SEEN),
        ("TH_REAR", "thickness and round edges"),
        ("DJT_MIC", "one notch, close"),
    ],
    build=[
        "Cut the plate with the outline given (the notches are part of it), round the edges by 0.9 mm.",
        "Cut one opening for every control.",
        "Print white, grey and light blue artwork.",
    ],
)
NOTCH_X = 3.6  # its middle counts from the edge of the plate, so that a rectangle of 13.6 reaches out over the edge
band = bow(3.6, 0, 3.2, -90, 90, 16)
P.part(
    "rack_notch",
    "Rack notch, painted cut edge",
    "other",
    dict(w=photo(10.4, "TH_TOP", "depth of the notch", 0.15), d=photo(6.4, "TH_TOP", "height of the notch", 0.15), h=PLATE),
    look=dict(type="label"),
    dims=dict(
        opening_w=photo(13.6, "TH_TOP", "10.4 inside the plate, 3.2 reach out over its edge", 0.15),
        opening_d=photo(6.4, "TH_TOP", "notch", 0.15),
        opening_corner_r=photo(3.19, "TH_TOP", "round inner end", 0.1),
        mouth_r=photo(1.9, "TH_TOP", "round corners at the edge of the plate", 0.3),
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
                colour="#121315",
            )
        ],
        base="lower face of the plate; its x runs from the edge of the plate inward, 0 lies 3.6 from the edge",
        c="photo",
        src="TH_TOP",
        tol=0.15,
    ),
    material="the same painted steel as the plate",
    colour="#121315",
    finish="black",
    detail=[
        "Only the cut edge. It helps a builder that makes the plate from a plain rectangle: the opening cuts the notch. The true outline of the plate with its notches and their round mouth corners is in the piece top_cover."
    ],
    refs=[
        ("TH_TOP", "notch at 12 px per mm"),
        ("TOP_D", "place"),
        ("DJT_MIC", "close"),
        ("U_TOP", "both right notches of a used unit"),
    ],
    build=["Part of the plate's outline: nothing to add."],
)
P.part(
    "plate_tab",
    "Bent tab of the top plate, bare metal",
    "other",
    dict(
        w=photo(10.0, "B_FRONT", "bright tab", 0.3),
        hgt=photo(4.0, "B_FRONT", "only its upper 1.0 mm shows in the notch, the rest is hidden behind the wall", 3),
        h=est(1.0, "sheet", 0.4),
    ),
    look=dict(type="label"),
    dims=dict(shows=photo(1.0, "B_FRONT", "below the plate", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[10.0, 4.0, 1.0], r=0.3, at=[0, 1.5, 0], colour="#b5b7b9", metal=True)],
        base="inner side of the wall",
        c="photo",
        src="B_FRONT",
        tol=0.4,
    ),
    material="steel, not painted",
    colour="#b5b7b9",
    finish="bare, bright",
    detail=["Shows as a bright strip under the plate above two front screws and above one rear screw."],
    refs=[
        ("B_FRONT", "two tabs"),
        ("B_REAR", "one tab"),
        ("FRONT_D", "notches in the wall"),
        ("REAR_D", "notch in the rear panel"),
    ],
    build=["Flat strip behind the notch."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=f(18.1, "at the case; the solved side photos of the sister mixer give 18.1 too", 0.3), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        low_dia=photo(16.0, "S33_R", "at the desk, eight outlines in both side photos; the front drawing has 16.9", 0.5),
        low_edge_r=est(0.8, "round lower edge in B_REAR", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0.0, 0.0], [7.2, 0.0], [7.75, 0.25], [8.0, 0.8], [9.05, 8.25], [0.0, 8.25]],
        base="desk",
        c="photo",
        src="S33_R+S33_L+FRONT_D",
        tol=0.4,
    ),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    detail=["Conical: wider at the case than at the desk."],
    refs=[
        ("FRONT_D", "width, place across"),
        ("REAR_D", "the same from behind"),
        ("S33_R", "outline and place from front to rear, sister mixer"),
        ("S33_L", "the same from the left"),
        ("B_REAR", SEEN),
        ("B_FRONT", SEEN),
    ],
    build=["Revolve the outline."],
    unknown=["the screw in its middle"],
)


# ---- knobs: the two knobs of the RMX-44 BT, whose CAD drawing gives the side outlines. Here they stand 0.7 mm lower: read from three solved photos at 14 + 3 knobs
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


def small_knob(ring, line):
    return lowered(
        [dict(rz=SMALL, colour=SOFT)]
        + flutes(6.9, 5.44, 1.16, 17.6, 0.5, 1.9)
        + [
            dict(rz=[[6.4, 0.05], [7.93, 0.05], [7.93, 0.16], [6.9, 0.55], [6.4, 0.55], [6.4, 0.05]], colour=ring),
            dict(
                pts=[
                    [-7.45, 0.3],
                    [-7.3, 0.6],
                    [-5.86, 17.2],
                    [-5.5, 17.85],
                    [-5.0, 18.1],
                    [-1.1, 18.1],
                    [-0.85, 17.9],
                    [-0.85, 17.2],
                    [-5.0, 17.2],
                    [-6.5, 0.3],
                ],
                d=1.55,
                turn=90,
                colour=line,
            ),
        ],
        0.7,
    )


def big_knob(ring, line):
    return lowered(
        [dict(rz=BIG, colour=SOFT)]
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
                d=1.55,
                turn=90,
                colour=line,
            ),
        ],
        0.65,
    )


KNOB_REFS = [
    ("U_ANGLE", "used unit, close: flutes, pointer, dusty tops"),
    ("TOP_D", "plan"),
    ("CAD44", "the same knob in the maker's CAD, true outline"),
    ("TH_3Q", "side, flutes and pointer at 3,000 px"),
    ("TH_LOW", "from the side"),
    ("TP", "from above"),
]
q3 = lambda v, how, tol=0.15: photo(v, "TH_3Q", how, tol)


def knob_part(id, name, big, ring, line, where):
    d = 0.65 if big else 0.7
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=c(17.0 if big else 13.8, "body at the bottom", 0.1),
            skirt_dia=c(19.0 if big else 15.86, "coloured ring at the foot", 0.1),
            h=q3(17.45 if big else 17.4, "top of the pointer rib, same reading from three photos"),
        ),
        look=dict(
            type="knob",
            style="pointer ring " + ("grey" if ring == GREY else "blue" if ring == BLUE else "white"),
            body_color=SOFT,
            cap_color=SOFT,
            ring_color=ring,
            pointer_color=line,
        ),
        dims=dict(
            top_dia=c(15.06 if big else 10.88, "body just under the upper edge", 0.1),
            flat_top_dia=c(14.08 if big else 9.88, "flat top", 0.1),
            top_h=q3(16.95 if big else 16.9, "flat top above the panel"),
            flute_count=11,
            flute_w=c(2.45 if big else 1.9, "groove at the surface", 0.1),
            flute_deep=c(1.0 if big else 0.5, "groove", 0.1),
            flute_from=q3(4.45 if big else 0.46, "lower end of the grooves above the panel"),
            pointer_w=c(1.55, "rib", 0.1),
            pointer_from_r=photo(3.0 if big else 0.85, "TH_TOP", "inner end of the pointer on the flat top", 0.4),
            pointer_rises=c(0.5, "above the flat top", 0.1),
            ring_from=q3(0.55 if big else -0.65, "lower edge of the ring; the small ring lies in the hole of the plate"),
            ring_top=q3(3.15 if big else -0.15, "upper edge of the ring"),
            opening_dia=photo(17.2, "TH_TOP", "hole in the plate", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=big_knob(ring, line) if big else small_knob(ring, line),
            base="top face; the outline is the one of CAD44 let down by " + f"{d} mm",
            c="drw",
            src="CAD44+TH_3Q",
            tol=0.15,
        ),
        material="plastic, soft-touch black, ring and pointer moulded in "
        + ("grey" if ring == GREY else "light blue" if ring == BLUE else "white"),
        colour=SOFT,
        finish="matt",
        detail=[
            "11 round flutes, 30 degrees apart, none under the pointer; their lower ends are round.",
            "Pointer rib 1.55 wide, runs from near the middle of the flat top over the edge down to the ring.",
            where,
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "scale dots or arc from -150 to +150 degrees", 2)),
        mount="push fit on the potentiometer shaft",
        refs=KNOB_REFS
        + (
            [("FXPIC", "close, from above"), ("DJT_FX", "close, from above")]
            if ring == BLUE
            else [("EQPIC", "close, from above"), ("DJT_MIC", "close, from above")]
        ),
        build=[
            "Revolve the outline.",
            "Cut 11 leaning flutes with round lower ends.",
            "Add the ring and the pointer rib, round their edges by 0.3 mm.",
        ],
        unknown=["shaft"],
    )


knob_part(
    "knob_white",
    "Small knob, white ring",
    False,
    PRINT,
    PRINT,
    "Used for HIGH, MID, LOW and CUE MIX; the equaliser knobs click in the middle.",
)
knob_part("knob_grey", "Small knob, grey ring", False, GREY, GREY, "Used for GAIN, MIC / AUX level, CUE LEVEL and BOOTH.")
knob_part("knob_big_grey", "Large knob, grey ring", True, GREY, GREY, "Used for MASTER.")
knob_part(
    "knob_big_blue",
    "Large knob, light blue ring",
    True,
    BLUE,
    BLUE,
    "Used for INSTANT FX; clicks in the middle. Ring and pointer are light blue plastic and do not light up; the round lamp beside the word does.",
)
P.part(
    "trimmer",
    "Fader curve trimmer",
    "knob",
    dict(dia=photo(7.9, "TH_3Q", "finely ribbed knob", 0.2), h=q3(4.95, "top above the panel")),
    look=dict(type="knob", style="smooth no_pointer", body_color=GLOSS, cap_color="#232324"),
    dims=dict(
        collar_dia=t(9.1, "ring at the foot", 0.2),
        collar_h=q3(1.5, "ring at the foot", 0.3),
        top_dia=photo(7.3, "TH_TOP", "flat turned top inside its bevel", 0.2),
        dot_dia=photo(1.1, "TH_TOP", "white dot", 0.1),
        dot_r=photo(2.6, "TH_TOP", "dot from the middle", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [4.55, 0], [4.55, 1.3], [4.35, 1.5], [0, 1.5]], colour=GLOSS),
            dict(rz=[[0, 1.4], [3.95, 1.4], [3.95, 4.6], [3.65, 4.95], [0, 4.95]], colour="#1c1c1e"),
        ]
        + [
            dict(
                box=[0.28, 0.4, 4.0],
                at=[round(3.95 * math.sin(k * math.pi / 20), 3), round(-3.95 * math.cos(k * math.pi / 20), 3), 1.5],
                turn=k * 9,
                cut=True,
            )
            for k in range(40)
        ]
        + [dict(cyl=[1.1, 0.06], at=[0, -2.6, 4.95], colour="#f4f4f4")],
        base="top face",
        c="photo",
        src="TH_3Q+TOP_D",
        tol=0.2,
    ),
    material="plastic, turned metal-like top",
    colour="#1c1c1e",
    finish="glossy; the turned top face mirrors light in two sectors",
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "the two signs below stand for the two ends", 40)),
    refs=[
        ("TOP_D", "plan"),
        ("TH_3Q", "side, ribs"),
        ("U_HALF", "used unit, both"),
        ("TH_TOP", "turned top and dot at 12 px per mm"),
        ("B_CUE", "close"),
    ],
    build=["Revolve knob and ring.", "Cut fine ribs round the knob.", "Add the dot."],
    unknown=["count of the ribs"],
)

# ---- faders
WIDE = [[11.1, 1.2], [10.53, 14.68], [10.28, 15.7], [9.6, 16.38], [8.57, 16.6]]
NARROW = [[5.0, 1.2], [3.3, 15.72], [2.95, 16.4], [2.3, 16.6]]
both_sides = lambda L, s=0.0, top=0.0: [[x - s, min(z, 16.6 - top)] for x, z in L] + [
    [-(x - s), min(z, 16.6 - top)] for x, z in reversed(L)
]


def cap(up):
    lift = lambda L: [[x, round(z + up, 3)] for x, z in L]
    lean = math.degrees(math.atan2(1.7, 14.52))
    return [
        dict(pts=lift(both_sides(WIDE)), d=10.0, within=dict(pts=lift(both_sides(NARROW)), d=22.4, turn=90), colour=SOFT),
        dict(box=[30, 1.12, 2.0], at=[0, 0, round(16.1 + up, 3)], cut=True),
        dict(pts=lift(both_sides(WIDE, -0.03, 0.5)), d=1.05, colour="#f2f2f2"),
        dict(box=[4.0, 1.2, 6.0], at=[0, 0, -4.0], colour=GLOSS),
    ]


CAP_REFS = [
    ("U_HALF", "used unit, both caps with the raised emblem"),
    ("CAD44", "the same cap in the maker's CAD, true outline"),
    ("TOP_D", "plan"),
    ("TH_3Q", "height and side"),
    ("XFCAP2", "the same cap from the side, close"),
    ("B_CUE", "on the mixer, close"),
]
for id, name, up, typ in (
    ("fader_cap", "Channel fader cap", -0.15, "channel_fader"),
    ("crossfader_cap", "Crossfader cap", 0.5, "crossfader"),
):
    tall = round(16.6 + up, 2)
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=c(22.2, "long side at the foot", 0.1),
                d=c(10.0, "short side at the foot", 0.1),
                h=q3(tall, "top above the panel", 0.3 if up < 0 else 0.4),
                color=SOFT,
                finish="satin",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            base_above_panel=q3(round(1.2 + up, 2), "underside above the panel", 0.3),
            cap_h=c(15.4, "the cap itself", 0.1),
            top_w=c(17.1, "flat top, long side", 0.1),
            top_d=c(4.6, "flat top, short side", 0.1),
            corner_r=c(2.0, "upper corners seen along the slot", 0.2),
            line_w=photo(1.05, "TH_TOP", "white line", 0.1),
            line_deep=est(0.5, "the line lies in a groove, seen in XFCAP2", 0.2),
            stem_w=est(4.0, "hidden under the cap", 2),
        ),
        profile=dict(kind="solids", solids=cap(up), base="top face", c="drw", src="CAD44+TH_3Q", tol=0.2),
        material="plastic, soft-touch black, white insert",
        colour=SOFT,
        finish="satin",
        detail=[
            "The white line runs over the top and down both narrow ends in a shallow groove.",
            "Both broad faces carry the maker's emblem, about 11 x 9 mm, turned 45 degrees, raised by a few tenths of a millimetre: leave them plain.",
        ],
        motion=dict(
            kind="slide",
            axis="y" if up < 0 else "x",
            travel_mm=t(43.96 if up < 0 else 43.0, "scale from 10 to 0" if up < 0 else "scale from A to B", 1),
        ),
        mount="push fit on the lever",
        refs=CAP_REFS,
        build=[
            "Take the body that both outlines share.",
            "Round the edges by 0.5 mm.",
            "Cut the groove and lay in the white strip.",
        ],
        unknown=["lever of the fader"],
        same_as=None if up < 0 else "fader_cap",
    )
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(
        w=photo(117.7, "TH_TOP", "plate, edge to edge", 0.15),
        d=photo(29.3, "TH_TOP", "plate, edge to edge", 0.15),
        h=est(1.5, "sheet like the top plate; the opened unit in the maker's guide shows a thin sheet", 0.6),
    ),
    look=dict(type="plate"),
    dims=dict(
        opening_w=photo(118.3, "TH_TOP", "cut-out in the top plate, outer side of the dark gap", 0.2),
        opening_d=photo(29.9, "TH_TOP", "cut-out in the top plate, outer side of the dark gap", 0.2),
        opening_corner_r=photo(2.0, "TH_TOP", "cut-out", 0.4),
        corner_r=photo(1.75, "TH_TOP", "corner", 0.3),
        slot_w=photo(3.5, "TH_3Q", "slot across; the drawing shows 4.4 with its outline", 0.3),
        slot_len=photo(57.4, "TH_TOP", "slot", 0.4),
        below_panel=photo(0.15, "TH_3Q", "flush, at most 0.3 mm lower", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[117.7, 29.3, 1.5], r=1.75, bevel=0.2, colour="#121315"),
            dict(box=[57.4, 3.5, 9.0], r=1.7, at=[0.12, -0.4, -3.0], cut=True),
            dict(cyl=[5.8, 0.5], at=[-52.85, 0.05, 1.1], cut=True),
            dict(cyl=[5.8, 0.5], at=[52.15, 0.15, 1.1], cut=True),
        ],
        base="its own underside",
        c="photo",
        src="TH_TOP+TOP_D",
        tol=0.2,
    ),
    material="sheet steel, painted",
    colour="#121315",
    finish="black, very fine metallic grain, white scale lines",
    detail=[
        "Lies flush in the top plate and covers the crossfader; two screws hold it, so that the fader can be changed.",
        "Under it: a bright metal bracket with two screws that carries the crossfader (maker's guide).",
    ],
    refs=[
        ("TOP_D", "outline, slot, scale"),
        ("TH_TOP", "edges at 12 px per mm"),
        ("XFPIC", SEEN),
        ("XFGUIDE", "the plate taken off, with the fader and its bracket under it"),
    ],
    build=["Cut the plate and its slot.", "Place it flush with the top face, 0.3 mm gap all round."],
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
        opening_corner_r=c(0.3, "window"),
        floor_below_panel=est(2.5, "black floor seen beside the knob", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.24, 6.96, 0.8], r=0.3, colour="#060607")],
        base="floor of the window",
        c="est",
        src="TH_TOP",
        tol=1,
    ),
    material="black plastic",
    colour="#060607",
    finish="matt",
    refs=[("TOP_D", "window"), ("TH_TOP", SEEN), ("CAD44", "the same window"), ("EQPIC", "close")],
    build=["Cut the window, put a black floor 2.5 mm below the panel."],
)
P.part(
    "slide_knob",
    "Slide switch knob",
    "switch",
    dict(
        w=c(5.52, "foot, along the travel", 0.1),
        d=c(6.59, "foot, across", 0.1),
        h=q3(2.75, "top above the panel: 2.5 on EQ CURVE, 2.8 to 3.3 on XFADER REVERSE", 0.4),
    ),
    look=dict(type="switch", style="slide", cap_color=SOFT),
    dims=dict(
        top_w=c(4.0, "flat top along the travel", 0.1),
        top_d=c(6.2, "flat top across", 0.1),
        mark_w=t(1.04, "white mark", 0.1),
        mark_d=t(4.6, "white mark", 0.2),
        shoulder_h=est(1.95, "where the sides begin to slope, as on the sister mixer RMX-60 Digital", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-2.76, -2.0], [2.76, -2.0], [2.76, 1.95], [2.0, 2.75], [-2.0, 2.75], [-2.76, 1.95]],
                d=6.59,
                within=dict(pts=[[-3.3, -2.0], [3.3, -2.0], [3.3, 2.3], [3.1, 2.75], [-3.1, 2.75], [-3.3, 2.3]], d=6.0, turn=90),
                colour=SOFT,
            ),
            dict(box=[1.04, 4.6, 0.05], at=[0, 0, 2.75], colour="#f4f4f4"),
        ],
        base="top face",
        c="drw",
        src="CAD44+TH_3Q",
        tol=0.3,
    ),
    material="plastic",
    colour=SOFT,
    finish="satin black, white mark",
    motion=dict(kind="slide", axis="x", travel_mm=c(4.0, "two places", 0.1)),
    refs=[("CAD44", "plan"), ("TOP_D", "place and mark"), ("TH_TOP", "three facets and white mark"), ("DJT_FX", "close")],
    build=["Extrude the outline.", "Add the white mark."],
)
P.part(
    "lever_well",
    "Black well of an input lever",
    "bezel",
    dict(w=t(20.1, "slot", 0.15), d=t(7.0, "slot", 0.15), h=est(1.0, "black floor", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(20.1, "slot", 0.15),
        opening_d=t(7.0, "slot", 0.15),
        opening_corner_r=t(3.49, "round ends", 0.1),
        floor_below_panel=est(5.0, "no floor can be seen in the pictures", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[20.0, 6.9, 1.0], r=3.4, colour="#050506")],
        base="floor of the well",
        c="est",
        src="TH_TOP",
        tol=1,
    ),
    material="black plastic",
    colour="#050506",
    finish="matt",
    refs=[("TOP_D", "slot"), ("TH_TOP", SEEN), ("DJT_MIC", "close, lever upright"), ("B_LEVERS", "from above")],
    build=["Cut the slot with round ends."],
)
P.part(
    "lever",
    "Input select lever",
    "lever",
    dict(
        dia=q3(4.47, "across the lever", 0.15),
        h=q3(
            20.15,
            "from its turning point to the end; the turning point lies 9.3 below the top face, 10.85 of an upright lever show",
            0.4,
        ),
    ),
    look=dict(type="switch", style="toggle", cap_color=SOFT),
    dims=dict(
        lean_deg=q3(31, "from upright, both outer places", 1.5),
        pivot_below_panel=q3(9.3, "turning point, from the leaning lever of three photos and upright levers of two others", 0.5),
        tip_h=q3(7.98, "middle of the end face above the panel when it leans", 0.2),
        tip_off=q3(10.4, "middle of the end face beside the middle of the slot", 0.2),
        end_bevel=est(0.5, "narrow bright line round the end face", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.235, 0], [2.235, 19.65], [1.75, 20.15], [0, 20.15]], colour="#1a1a1b")],
        base="turning point",
        c="photo",
        src="TH_3Q+TH_LOW+TP",
        tol=0.3,
    ),
    material="metal lever with a black sleeve",
    colour="#1a1a1b",
    finish="satin",
    refs=[
        ("TH_3Q", "leaning, side and end"),
        ("TH_LOW", "leaning, from the side"),
        ("U_ANGLE", "used unit, one leaning, one upright"),
        ("B_LEVERS", "upright, from above"),
        ("DJT_MIC", "upright, from above, close"),
        ("TOP_D", "place"),
    ],
    build=["Cylinder with a small bevel at its flat end; it leans 31 degrees to one side or stands upright."],
    motion=dict(kind="flip", axis="y", range_deg=q3(62, "three places: left, upright, right", 3)),
)


# ---- keys
def key(id, name, colour, dark, where, refs, inks):
    P.part(
        id,
        name,
        "button",
        dict(
            w=photo(13.95, "TH_TOP", "foot", 0.15),
            d=photo(9.0, "TH_TOP", "foot", 0.15),
            h=q3(2.1, "top above the panel; six keys give 1.6 to 2.3", 0.3),
        ),
        look=dict(type="button", style="framed", light=colour),
        dims=dict(
            corner_r=t(1.5, "foot", 0.2),
            top_print_w=photo(12.45, "TH_TOP", "black field", 0.15),
            top_print_d=photo(7.6, "TH_TOP", "black field", 0.15),
            top_print_r=photo(0.9, "TH_TOP", "black field", 0.2),
            opening_w=c(15.0, "hole in the plate", 0.2),
            opening_d=c(10.0, "hole in the plate", 0.2),
            opening_corner_r=c(2.0, "hole in the plate", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, -2.0], [0, 1.2], [0.45, 2.05]], w=13.95, d=9.0, r=1.5, colour=colour, glow=0.35),
                dict(box=[12.45, 7.6, 0.08], r=0.9, bevel=0.02, at=[0, 0, 2.02], colour=dark),
            ],
            base="top face",
            c="photo",
            src="TH_TOP+TH_3Q",
            tol=0.2,
        ),
        material="clear plastic, top printed black",
        colour=colour,
        finish="sides satin",
        light=dict(
            colour=colour,
            where="the frame round the black field and the word on it",
            off="milky blue-grey frame #a8bccb in day light (U_ANGLE), dark grey #6d7274 in the studio photo TP; pale grey word on a dark grey field",
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for a tact switch", 0.3)),
        printed="black field with the word left clear, letters " + inks,
        detail=[where],
        refs=refs,
        build=["Box with sloping sides.", "Black print on top with the word left open."],
    )


key(
    "key_fx",
    "Effect key (WHITE NOISE, FILTER, BIT CRUSH, GATE)",
    LIT_BLUE,
    "#0c1016",
    "Only one effect works at a time: the maker's picture shows FILTER lit and the other three grey; the shop's picture of the first printing shows all four lit.",
    [
        ("U_ANGLE", "all four switched off, close"),
        ("TOP_D", "plan"),
        ("TP", "one lit, three off"),
        ("TH_TOP", "all lit, at 12 px per mm"),
        ("FXPIC", "close"),
        ("B_KEYS", "from the side, close"),
    ],
    "2.3 to 2.5 mm high",
)
key(
    "key_cue",
    "CUE key",
    AMBER,
    "#141009",
    "The same key as the effect keys, with amber light.",
    [("U_HALF", "switched off"), ("TOP_D", "plan"), ("TP", "lit, from above"), ("DJT_FX", "lit, close"), ("TH_3Q", "lit, sides")],
    "3.1 mm high",
)

# ---- lamps, meters
P.part(
    "led_peak",
    "SG/PK lamp",
    "led",
    dict(dia=t(3.3, "lens", 0.15), h=est(0.6, "as the effect lamp, whose dome was measured", 0.3)),
    look=dict(type="lamp", style="led", light="#ff2a1c"),
    dims=dict(opening_dia=t(3.4, "hole", 0.15)),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.5], [1.65, -1.5], [1.65, 0.1], [1.25, 0.45], [0.6, 0.6], [0, 0.6]],
        base="top face",
        c="drw",
        src="TOP_D",
        tol=0.3,
    ),
    material="milky clear plastic",
    colour="#8d8f8c",
    finish="glossy",
    light=dict(colour="#ff2a1c", where="whole lens", off="milky grey"),
    refs=[("TOP_D", "plan"), ("DJT_MIC", "off, close"), ("TH_TOP", SEEN), ("NAMES", "level lamp of the microphone")],
    build=["Revolve the outline."],
)
P.part(
    "led_fx",
    "Effect lamp",
    "led",
    dict(dia=photo(2.9, "TP", "lens", 0.2), h=q3(0.55, "dome above the panel", 0.2)),
    look=dict(type="lamp", style="led", light="#4f6dff"),
    dims=dict(opening_dia=photo(3.0, "TP", "hole", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.5], [1.45, -1.5], [1.45, 0.1], [1.05, 0.4], [0.5, 0.55], [0, 0.55]],
        base="top face",
        c="photo",
        src="TP+TH_3Q",
        tol=0.2,
    ),
    material="clear plastic",
    colour="#b9c6dc",
    finish="glossy",
    light=dict(colour="#4f6dff", where="whole lens, very bright blue-white", off="clear, grey"),
    refs=[
        ("U_ANGLE", "off, close: clear lens with a bright inside"),
        ("TP", "off"),
        ("TOP_D", "plan"),
        ("DJT_FX", "lit, close"),
        ("FXPIC", "off, close"),
    ],
    build=["Revolve the outline."],
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(w=photo(5.65, "TH_TOP", "window", 0.1), d=photo(75.1, "TH_TOP", "window", 0.3), h=q3(0.65, "above the panel", 0.2)),
    look=dict(type="led_meter", style="dark window"),
    dims=dict(
        corner_r=photo(2.8, "TH_TOP", "round ends", 0.2),
        opening_w=t(5.8, "slot in the plate", 0.2),
        opening_d=t(75.3, "slot in the plate", 0.3),
        opening_corner_r=t(2.89, "slot in the plate", 0.2),
        top_edge=est(0.5, "slope of the rim, as on the sister mixer RMX-60 Digital", 0.2),
        leds_below_window_top=est(1.6, "lamps lie behind the window", 0.8),
        led_w=photo(2.3, "TH_TOP", "lit field across", 0.2),
        led_d=photo(5.0, "TH_TOP", "lit field along", 0.2),
        led_pitch=t(6.0, "field to field", 0.02),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.0], [0, 0.15], [0.5, 0.65]], w=5.65, d=75.1, r=2.8, colour="#17120f", alpha=0.45)],
        base="top face",
        c="photo",
        src="TH_TOP+TOP_D",
        tol=0.2,
    ),
    material="smoky clear plastic",
    colour="#17120f",
    finish="glossy",
    light=dict(
        colour="#d6e01e, #ffd34a, #f0304a",
        where="twelve fields behind the window: 2 red at the rear, 2 amber, 8 yellow green",
        off="the fields stay coloured: dark red #6d2018, dull yellow #c3b05c, green #1f8a3e (U_ANGLE)",
    ),
    refs=[
        ("U_ANGLE", "switched off: dark red, yellow and green fields"),
        ("TOP_D", "plan, twelve fields"),
        ("TH_TOP", "all lit, at 12 px per mm"),
        ("TP", "green and amber lit, red off"),
        ("B_KEYS", "close"),
    ],
    build=["Long window with round ends.", "Twelve lamps behind it."],
)

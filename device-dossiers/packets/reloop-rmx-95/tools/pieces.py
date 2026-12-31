# ---- 3. pieces -------------------------------------------------------------------------------------------------------------
BLACK, SOFT, GLOSS, PRINT, DIM, GREY, BLUE = "#1b1b1c", "#19191a", "#0b0b0c", "#f2f2f2", "#c0c0c0", "#a4a5a7", "#49b1df"
AMBER, RED, FXBLUE, GREEN, TAPBLUE, BEAT, FXON = "#ffbb38", "#ff3344", "#38a6f8", "#3bd54b", "#1790fc", "#29b6fe", "#37c6ff"
METER = ["#e8231c"] * 2 + ["#f5a51e"] * 2 + ["#2fe01c"] * 8  # from the rear: 2 red, 2 amber, 8 green
STEEL, NICKEL, GOLD = "#b9babc", "#c9cacc", "#c9a35a"
DRAWN, SEEN = "size and place in the drawing", "look of the real piece"
OFF_KEY = "clear plastic, pale grey when it is off (photos of two real units that are switched off)"
NUM_PTS = lambda L: [[round(float(a), 2), round(float(b), 2)] for a, b in L]
pol = lambda a, q: (
    q * math.sin(math.radians(a)),
    -q * math.cos(math.radians(a)),
)  # angle from the rear edge, clockwise from above
arc = lambda cx, cz, q, a0, a1, n=6: [
    (cx + q * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + q * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
    for i in range(n + 1)
]
MX, MY = 161.0, 186.1  # the case pieces are written from the middle of the plate, heights from the desk
SKIN = est(1.2, "usual sheet of a mixer case; the bends and the edges of the USB openings look like 1 to 1.5 mm", 0.4)
S_ = 1.2
E0 = MX - float(X0)  # half width over the end sheets
TOPZ = UNDER - 0.02


def ends_outline(lo):
    "half of the base sheet seen from the front: end sheet and the round bend to the bottom; mirrored by lo"
    q = [(E0, TOPZ)] + [(E0, FOOT + 3.0)] + arc(E0 - 3.0, float(FOOT) + 3.0, 3.0, 0, -90)[1:]
    i = arc(E0 - 3.0, float(FOOT) + 3.0, 1.8, -90, 0) + [(E0 - S_, TOPZ)]
    return [(lo * float(a), float(b)) for a, b in q], [(lo * float(a), float(b)) for a, b in i]


(ra, ri), (la, li) = ends_outline(1), ends_outline(-1)
U = NUM_PTS(ra + la[::-1] + li + ri)  # the whole U: right end, bottom, left end, back along the inside
u_right, u_left = NUM_PTS(ra + [(MX - 5.5, float(FOOT)), (MX - 5.5, float(FOOT) + S_)] + ri), NUM_PTS(
    la + [(-MX + 5.5, float(FOOT)), (-MX + 5.5, float(FOOT) + S_)] + li
)
Yr, Yf = float(RY) - MY, float(FY) - MY


def hole_box(x0, x1, z0, z1, y0=-1.0, y1=6.0):
    "a square opening cut through the rear wall"
    return dict(
        box=[round(x1 - x0, 2), y1 - y0, round(z1 - z0, 2)],
        at=[round((x0 + x1) / 2 - MX, 2), round((y0 + y1) / 2 - MY, 2), round(z0, 2)],
        cut=True,
    )


def hole_round(x, z, dia, y0, y1):
    return dict(cyl=[dia, y1 - y0], axis=[0, 1, 0], at=[round(x - MX, 2), y0 - MY, z], cut=True)


def notch_cuts(x0, x1, y0, y1):
    "two relief notches in the upper edge of a wall and the lower edge between them, where a tab is bent inward"
    out = []
    for x in (x0 + 0.95, x1 - 0.95):
        out += [hole_round(x, 85.82, 1.9, y0, y1), hole_box(x - 0.95, x + 0.95, 85.82, 88.0, y0, y1)]
    return out + [hole_box(x0 + 1.9, x1 - 1.9, 86.25, 88.0, y0, y1)]


REAR_L = NUM_PTS(
    [(Yr, TOPZ), (Yr, FOOT + 2.0)]
    + [(Yr + 2.0 + a, float(FOOT) + 2.0 + b) for a, b in arc(0, 0, 2.0, 180, 270)][1:]
    + [(Yr + 18, FOOT), (Yr + 18, FOOT + S_)]
    + [(Yr + 2.0 + a, float(FOOT) + 2.0 + b) for a, b in arc(0, 0, 0.8, 270, 180)]
    + [(Yr + S_, TOPZ)]
)
DISH_Y, HOLE_Y = (47.1, 185.9, 324.8), (115.6, 256.35)
USB_CUTS = [hole_box(R[k].x0, R[k].x1, R[k].y0, R[k].y1) for k in ("usb_b", "usb_a", "hub_ch2", "hub_ch3")]
LOCK = (14.9, 43.75)
base_solids = (
    [dict(pts=REAR_L, d=round(R["wall"].x1 - R["wall"].x0, 2), turn=90, colour=BLACK)]
    + [hole_box(2.6, 5.5, 5.0, 11.3), hole_box(316.5, 319.4, 5.0, 11.3)]
    + USB_CUTS
    + [hole_box(LOCK[0] - 1.72, LOCK[0] + 1.72, LOCK[1] - 3.7, LOCK[1] + 3.7)]
    + [hole_round(float(R[f"dish{n}"].x), 76.77, 10.05, -1.0, 6.0) for n in (1, 2, 3)]
    + notch_cuts(227.3, 244.7, -1.0, 6.0)
    + notch_cuts(76.6, 94.0, -1.0, 6.0)
    + [
        dict(
            pts=U,
            d=round(float(SEAM0) - float(RY) - 2.0, 2),
            at=[0, round((float(SEAM0) + float(RY) + 2.0) / 2 - MY, 2), 0],
            colour=BLACK,
        )
    ]
    + [dict(pts=q, d=2.02, at=[0, round(Yr + 1.0, 2), 0], colour=BLACK) for q in (u_right, u_left)]
    + [dict(cyl=[10.05, 340], axis=[1, 0, 0], at=[-170, round(y - MY, 2), 76.77], cut=True) for y in DISH_Y]
    + [dict(cyl=[3.2, 340], axis=[1, 0, 0], at=[-170, round(y - MY, 2), 76.7], cut=True) for y in HOLE_Y]
)
WALL_REFS = [
    ("REAR_D", "rear outline, openings"),
    ("BA", "rear wall, corners"),
    ("AB2", "one end with its screws, relief hole at the lower corner"),
    ("REAL", "left end of a real unit"),
    ("REAL_REAR", "rear wall of a real unit"),
    ("TH_FR", "right end of a real unit"),
]
P.part(
    "case_base",
    "Case: bottom, both ends and rear wall, folded from one sheet",
    "chassis",
    dict(w=X1 - X0, d=SEAM0 - RY, h=f(80.44, "underside of the case to the underside of the plate")),
    look=dict(type="chassis"),
    dims=dict(
        sheet=SKIN,
        corner_r=r(3.0, "round bend between the bottom and the ends", 0.7),
        rear_bend_r=est(2.0, "round lower edge of the rear wall in BA and AB2", 0.7),
        rear_wall_w=r(316.3, "between the two dark gaps", 0.2),
        gap_to_ends=r(0.35, "dark gap at both sides of the rear wall", 0.2),
        end_dish_y=[p(v, "AB1+PP+REAL", "dish in each end, from the rear edge of the plate", 0.4) for v in DISH_Y],
        end_dish_z=p(76.77, "AB1+PP+REAL", "middle of the dishes above the desk", 0.3),
        end_hole_dia=p(3.2, "AB1+REAL", "small empty hole", 0.4),
        end_hole_y=[p(v, "AB1+PP+REAL", "empty hole in each end", 0.4) for v in HOLE_Y],
        relief_hole=[
            r(2.9, "relief hole at the lower corners, across", 0.3),
            r(5.0, "relief hole at the lower corners, up from the bottom", 0.4),
        ],
    ),
    profile=dict(
        kind="solids",
        solids=base_solids,
        c="drw",
        src="REAR_D+FRONT_D+AB1+PP",
        tol=0.3,
        base="desk; x and y from the middle of the top plate",
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine texture",
    detail=[
        "One sheet makes the bottom, both ends and the rear wall; the front wall is a piece of its own.",
        "The end sheets stand 1.04 mm further out than the front wall and stop at y 353.2; a dark step 3 mm wide lies in front of them.",
        "Each end has three pressed dishes with a screw, two empty holes of 3.2 mm and a round-head screw near each upright edge. No vents, no rack ears.",
        "The rear wall's lower corners have a relief hole through which the dark inside shows.",
    ],
    refs=WALL_REFS + [("TH_BOTTOM", "bottom")],
    build=[
        "Lay out one sheet, 1.2 mm, fold up the ends with 3 mm outside radius and the rear wall with 2 mm.",
        "Press the dishes, cut the openings of the sockets, the relief holes and the notches at the upper edge.",
        "Paint it, then print the rear.",
    ],
    unknown=["thickness of the sheet", "inside: brackets, boards"],
)
FW = 317.8 / 2
front_u = NUM_PTS(
    [(-FW, float(SEAM1) - MY)]
    + [(-FW + 1.4 + a, Yf - 1.4 + b) for a, b in arc(0, 0, 1.4, 180, 90)]
    + [(FW - 1.4 + a, Yf - 1.4 + b) for a, b in arc(0, 0, 1.4, 90, 0)]
    + [(FW, float(SEAM1) - MY), (FW - S_, float(SEAM1) - MY)]
    + [(FW - 1.4 + a, Yf - 1.4 + b) for a, b in arc(0, 0, 0.2, 0, 90, 3)]
    + [(-FW + 1.4 + a, Yf - 1.4 + b) for a, b in arc(0, 0, 0.2, 90, 180, 3)]
    + [(-FW + S_, float(SEAM1) - MY)]
)
front_l = NUM_PTS(
    [(Yf, 7.95), (Yf, FOOT + 1.4)]
    + [(Yf - 1.4 + a, float(FOOT) + 1.4 + b) for a, b in arc(0, 0, 1.4, 0, -90)][1:]
    + [
        (float(SEAM0) + 0.3 - MY, FOOT),
        (float(SEAM0) + 0.3 - MY, FOOT + S_),
        (Yf - 1.4, FOOT + S_),
        (Yf - S_, FOOT + 1.4),
        (Yf - S_, 7.95),
    ]
)
P.part(
    "front_wall",
    "Front wall with its flanges round both corners",
    "panel",
    dict(w=f(317.8, "face"), d=FY - SEAM1, h=f(80.44, "lower edge to the underside of the plate")),
    look=dict(type="chassis"),
    dims=dict(
        sheet=SKIN,
        corner_r=p(1.4, "AB1+PP", "upright and lower bends", 0.4),
        flange_d=p(14.6, "AB1+PP+REAL", "each end: from y 356.2 to the front", 0.4),
        flange_from_z=p(7.8, "AB1", "lower edge of the flanges above the desk", 0.3),
        corner_notch=[p(1.6, "AB1", "notch at both lower corners, across", 0.3), p(1.45, "AB1", "the same, up", 0.3)],
        step_w=p(3.0, "AB1+PP+REAL", "dark step between flange and end sheet", 0.3),
        step_deep=f(1.04, "the flanges lie further in than the end sheets"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=front_u, h=round(TOPZ - 7.8, 2), at=[0, 0, 7.8], colour=BLACK),
            dict(pts=front_l, d=314.6, turn=90, colour=BLACK),
        ]
        + [hole_round(float(F[f"dish{n}"].x), 76.77, 10.05, 366.0, 374.0) for n in (1, 2, 3)]
        + notch_cuts(64.0, 81.3, 366.0, 374.0)
        + notch_cuts(240.8, 258.4, 366.0, 374.0)
        + [
            dict(
                box=[0.8, 9.0, round(TOPZ - 7.6, 2)],
                at=[s * (FW - 1.7), round(float(SEAM1) - 3.6 - MY, 2), 7.6],
                colour="#141415",
            )
            for s in (1, -1)
        ],
        c="drw",
        src="FRONT_D+AB1+PP",
        tol=0.3,
        base="desk; x and y from the middle of the top plate",
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine texture, white print",
    detail=[
        "The wall turns round both corners by 14.6 mm; each flange has one round-head screw.",
        "Its lower edge is bent under the case; both lower corners are notched.",
    ],
    refs=[
        ("FRONT_D", "outline, dishes, jacks"),
        ("AB1", "left corner, step, flange screw"),
        ("PP", "right corner"),
        ("AB4", "left part, close"),
        ("REAL", "left corner of a real unit"),
        ("TH_FRONT", "whole front of a real unit"),
    ],
    build=[
        "Bend the wall, 1.2 mm sheet, 1.4 mm outside radius.",
        "Press the dishes, cut the holes of the two jacks and the notches.",
        "Print it.",
    ],
    unknown=["how far its lower lip runs under the bottom"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(corner_r=t(3.1, "corner", 0.2), edge_round=p(0.3, "PP+AB1", "a thin bright line runs along both edges", 0.15)),
    material="metal plate, painted",
    colour="#1c1c1d",
    finish="black, very fine texture, silk-screened",
    detail=[
        "Stands out 1.06 mm over the ends, 1.4 mm over the front wall and 1.35 mm over the rear wall.",
        "All openings are cut square; twelve black countersunk Phillips screws hold it.",
        "Real photos show a slight mirror effect at a low angle.",
    ],
    refs=[
        ("TOP", "outline, openings, printing"),
        ("TP", SEEN),
        ("PP", "edge and overhang at the front"),
        ("REAL", "edge and gloss on a real unit"),
        ("REAL_TOP", "real unit switched off"),
    ],
    build=[
        "Cut the plate, 3.1 mm corner radius, break the edges by 0.3 mm.",
        "Cut one opening for every control.",
        "Print white, grey and light blue artwork.",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=f(18.92, "width"), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        edge_r=f(1.85, "lower edge", 0.2),
        recess_dia=p(8.75, "TH_BOTTOM", "hollow in the middle that takes the screw", 0.3),
        recess_deep=est(3.3, "dark ring round the screw head, about half the foot", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [4.38, 0.45],
                    [4.75, 0.0],
                    [7.6, 0.0],
                    [8.6, 0.28],
                    [9.25, 0.95],
                    [9.46, 1.85],
                    [9.46, 6.33],
                    [0.0, 6.33],
                    [0.0, 3.3],
                    [4.38, 3.3],
                    [4.38, 0.45],
                ],
                colour="#0d0d0e",
            )
        ],
        base="desk",
        c="drw",
        src="FRONT_D+TH_BOTTOM",
        tol=0.3,
    ),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[
        ("FRONT_D", "width, height, rounded lower edge"),
        ("REAR_D", "the same from behind"),
        ("TH_BOTTOM", "all four from below, with the hollow and its screw"),
        ("TH_FRONT", SEEN),
    ],
    build=["Revolve the outline with its hollow.", "Set the screw into the hollow."],
    unknown=["depth of the hollow"],
)


# ---- knobs: the same two knobs as on the RMX-44 BT, whose CAD drawing gives the side outlines; they fit my drawings and pictures within 0.1 to 0.2 mm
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


def small_knob(ring, line):
    return (
        [dict(rz=SMALL, colour=SOFT)]
        + flutes(6.9, 5.44, 1.16, 17.6, 0.5, 1.9)
        + [
            dict(rz=[[6.4, 0.05], [7.87, 0.05], [7.87, 0.16], [6.9, 0.55], [6.4, 0.55], [6.4, 0.05]], colour=ring),
            dict(
                pts=[
                    [-7.45, 0.3],
                    [-7.3, 0.6],
                    [-5.86, 17.2],
                    [-5.5, 17.85],
                    [-5.0, 18.1],
                    [-2.9, 18.1],
                    [-2.7, 17.9],
                    [-2.7, 17.2],
                    [-5.0, 17.2],
                    [-6.5, 0.3],
                ],
                d=1.5,
                turn=90,
                colour=line,
            ),
        ]
    )


def big_knob(ring, line, glow=0.0):
    return (
        [dict(rz=BIG, colour=SOFT)]
        + flutes(8.5, 7.53, 5.1, 17.6, 1.0, 2.45)
        + [
            dict(rz=[[0.0, 0.0], [8.05, 0.0], [8.02, 1.2], [0.0, 1.2]], colour=GLOSS),
            dict(rz=[[8.0, 1.2], [9.5, 1.2], [9.46, 2.74], [8.55, 3.8], [8.0, 3.8], [8.0, 1.2]], colour=ring, glow=glow),
            dict(
                pts=[
                    [-9.4, 2.9],
                    [-8.75, 3.9],
                    [-7.98, 17.2],
                    [-7.6, 17.85],
                    [-7.1, 18.1],
                    [-5.1, 18.1],
                    [-4.9, 17.9],
                    [-4.9, 17.2],
                    [-7.0, 17.2],
                    [-8.0, 2.9],
                ],
                d=1.5,
                turn=90,
                colour=line,
                glow=glow,
            ),
        ]
    )


KNOB_REFS = [
    ("TOP", "plan"),
    ("FRONT_D", "side outline"),
    ("CAD44", "the same knob in the maker's CAD, true outline"),
    ("PP", "side and top"),
    ("REAL", SEEN),
    ("KNOBS", "the caps on their own, underside with a D-shaped hole"),
]


def knob_part(id, name, big, ring, line, where, extra=(), light=None, refs=()):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=c(17.0 if big else 13.8, "body at the bottom"),
            skirt_dia=c(19.0 if big else 15.74, "coloured ring at the foot"),
            h=c(18.1, "to the top of the pointer rib"),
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
            top_dia=c(15.06 if big else 10.88, "body just under the upper edge"),
            flat_top_dia=c(14.08 if big else 9.88, "flat top"),
            top_h=c(17.6, "flat top above the panel"),
            flute_count=11,
            flute_w=c(2.45 if big else 1.9, "groove at the surface"),
            flute_deep=c(1.0 if big else 0.5, "groove"),
            flute_from=c(5.1 if big else 1.16, "lower end of the grooves"),
            pointer_w=c(1.5, "rib"),
            pointer_from_r=c(4.9 if big else 2.7, "inner end on the top"),
            pointer_rises=c(0.5, "above the flat top"),
            ring_top=c(3.8 if big else 0.5, "upper edge of the ring"),
            collar_dia=c(16.1 if big else 13.8, "under the ring"),
            collar_h=c(1.2 if big else 0.05, "free height under the ring"),
            opening_dia=c(17.0, "hole in the plate"),
        ),
        profile=dict(
            kind="solids",
            solids=big_knob(ring, line, 0.8 if light else 0.0) if big else small_knob(ring, line),
            base="top face",
            c="drw",
            src="CAD44+FRONT_D",
            tol=0.1,
        ),
        material="plastic, soft-touch black, ring and pointer in "
        + ("grey" if ring == GREY else "light blue clear plastic" if ring == BLUE else "white"),
        colour=SOFT,
        finish="matt",
        detail=[
            "11 round flutes, 30 degrees apart, none under the pointer; their lower ends are round.",
            "Pointer rib 1.5 wide, runs from the top over the edge down to the ring.",
            where,
        ]
        + list(extra),
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "ten dots from -150 to +150 degrees and one mark at 0", 2)),
        mount="push fit on a D-shaped potentiometer shaft",
        light=light,
        refs=KNOB_REFS + list(refs),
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
    "#fafafa",
    "#fafafa",
    "Used for HIGH, MID, LOW on the four channels, HIGH and LOW of the microphones, CUE EQ, CUE MIX and FILTER RESONANCE: 17 pieces.",
    refs=[("TH_KNOBS", "close")],
)
knob_part(
    "knob_grey",
    "Small knob, grey ring",
    False,
    GREY,
    GREY,
    "Used for GAIN, MIC 1 / AUX LEVEL, MIC 2 LEVEL, CUE VOL, booth LEVEL and FX ROUTING (which clicks): 9 pieces.",
    refs=[("TH_CORNER", "MIC and CUE VOL knobs, close")],
)
knob_part(
    "knob_big_grey",
    "Large knob, grey ring",
    True,
    "#b1b2b4",
    "#b1b2b4",
    "Used for MASTER LEVEL and LEVEL / DEPTH: 2 pieces.",
    refs=[("TH_DISP", "MASTER LEVEL, close"), ("TH_CAPS", "LEVEL / DEPTH, close")],
)
knob_part(
    "knob_big_blue",
    "Large knob, light blue ring that glows (SOUND FILTER)",
    True,
    BLUE,
    BLUE,
    "Used for the four SOUND FILTER knobs.",
    extra=[
        "The ring glows light blue all round, the pointer is light blue.",
        "Photos of five real units show a plain black top; the maker's renders paint a silver turned top with bright sectors, which no real unit has.",
    ],
    light=dict(colour="#2f9ff5", where="ring at the foot of the knob", off="dull light blue"),
    refs=[("TH_KNOBS", "lit ring, black top, close"), ("USED_REAR", "ring switched off")],
)
ENC = (
    [
        dict(
            rz=[
                [0, 1.2],
                [8.5, 1.2],
                [8.5, 3.8],
                [7.53, 17.14],
                [7.38, 17.42],
                [7.04, 17.6],
                [6.1, 17.6],
                [5.35, 17.2],
                [4.15, 16.5],
                [0, 16.4],
            ],
            colour=SOFT,
        )
    ]
    + flutes(8.5, 7.53, 5.1, 17.6, 1.0, 2.45, first=0, count=12)
    + [
        dict(rz=[[0.0, 0.0], [8.05, 0.0], [8.02, 1.2], [0.0, 1.2]], colour=GLOSS),
        dict(rz=[[8.0, 1.2], [9.57, 1.2], [9.53, 2.74], [8.55, 3.8], [8.0, 3.8], [8.0, 1.2]], colour=GLOSS),
    ]
)
P.part(
    "encoder",
    "Push encoder knob (FX SELECT, TIME)",
    "encoder",
    dict(dia=t(19.14, "skirt"), h=f(17.6, "rim above the panel")),
    look=dict(type="encoder", style="large no_pointer", body_color=SOFT, cap_color=SOFT),
    dims=dict(
        body_dia=c(17.0, "body at the bottom, as the large knob"),
        top_dia=c(15.06, "body under the upper edge, as the large knob"),
        hollow_dia=t(10.7, "round hollow in the top, upper edge", 0.3),
        hollow_floor_dia=t(8.3, "floor of the hollow", 0.3),
        hollow_deep=est(1.1, "light and shadow in AB3 and TH_CAPS", 0.4),
        flute_count=12,
        flute_w=c(2.45, "as the large knob"),
        flute_from=c(5.1, "as the large knob"),
        collar_h=c(1.2, "free height under the skirt"),
        opening_dia=c(17.0, "hole in the plate, as for the large knob"),
    ),
    profile=dict(kind="solids", solids=ENC, base="top face", c="drw", src="CAD44+TOP+FRONT_D", tol=0.2),
    material="plastic, soft-touch black, glossy black skirt",
    colour=SOFT,
    finish="matt, skirt glossy",
    detail=[
        "The large knob without a pointer: 12 flutes, 30 degrees apart, and a hollow in the top for the finger.",
        "Turns without end and can be pressed: FX SELECT press = select, TIME press = tempo adjust.",
    ],
    motion=dict(kind="rotate and press", axis="z", range_deg=None, travel_mm=est(0.5, "usual for a push encoder", 0.3)),
    mount="push fit on a D-shaped shaft",
    refs=[
        ("TOP", "plan, all rings"),
        ("FRONT_D", "side outline"),
        ("PP", "side and hollow"),
        ("TH_CAPS", "both, close"),
        ("AB3", "FX SELECT from above"),
    ],
    build=["Revolve the outline with its hollow.", "Cut 12 leaning flutes.", "Add the collar and the glossy skirt."],
    unknown=["shaft"],
)
P.part(
    "knob_fx_frequency",
    "Small smooth knob (FX FREQUENCY)",
    "knob",
    dict(dia=t(10.0, "body"), h=f(11.7, "flat top above the panel", 0.15)),
    look=dict(type="knob", style="smooth pointer white", body_color="#121213", cap_color="#121213", pointer_color=PRINT),
    dims=dict(
        flat_top_dia=t(8.3, "flat top", 0.15),
        bevel_from=f(10.3, "lower edge of the bevel above the panel", 0.15),
        mark_w=t(1.4, "white mark", 0.2),
        mark_len=p(3.3, "TP", "white mark on the top, from the edge inward", 0.3),
        mark_down=p(2.6, "PP+TH_CAPS", "the mark runs down the side", 0.8),
        opening_dia=t(11.4, "hole in the plate", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.0], [5.0, -1.0], [5.0, 10.3], [4.15, 11.7], [0, 11.7]], colour="#121213"),
            dict(
                pts=[
                    [-5.05, 9.1],
                    [-5.05, 10.32],
                    [-4.2, 11.75],
                    [-0.9, 11.75],
                    [-0.9, 11.6],
                    [-4.1, 11.6],
                    [-4.9, 10.3],
                    [-4.9, 9.1],
                ],
                d=1.4,
                turn=90,
                colour=PRINT,
            ),
        ],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.15,
    ),
    material="plastic",
    colour="#121213",
    finish="satin, bevelled upper edge that catches light",
    detail=["Plain cylinder without flutes; the white mark runs over the top, the bevel and a piece of the side."],
    motion=dict(kind="rotate", axis="z", range_deg=t(260, "two arcs from -127 to +130 degrees", 6)),
    mount="push fit on the shaft",
    refs=[("TOP", "plan"), ("FRONT_D", "side outline"), ("TH_CAPS", "close"), ("TP", "white mark"), ("PP", "side")],
    build=["Revolve the outline.", "Lay the white mark over top, bevel and side."],
    unknown=["shaft"],
)
P.part(
    "trimmer",
    "Fader curve trimmer",
    "knob",
    dict(dia=t(9.1, "collar", 0.15), h=f(5.0, "top above the panel", 0.15)),
    look=dict(type="knob", style="ribbed dot", body_color=GLOSS, cap_color="#1c1c1e", pointer_color=PRINT),
    dims=dict(
        knob_dia=t(7.5, "turning part", 0.15),
        collar_h=f(1.5, "collar", 0.15),
        dot_dia=p(1.0, "TP", "white dot", 0.15),
        dot_r=p(2.6, "TP", "dot from the middle", 0.2),
        top_edge=est(0.35, "soft upper edge", 0.2),
        ribs=est(24, "fine ribs round the side in TH_DISP, not countable", 10),
        opening_dia=est(9.3, "it shows no gap round the collar", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -0.5], [4.55, -0.5], [4.55, 1.3], [4.35, 1.5], [0, 1.5]], colour=GLOSS),
            dict(rz=[[0, 1.4], [3.75, 1.4], [3.75, 4.65], [3.4, 5.0], [0, 5.0]], colour="#1a1a1b"),
        ]
        + [
            dict(
                cyl=[0.45, 4.0],
                at=[
                    round(3.86 * math.sin(math.radians(15 * k + 7.5)), 3),
                    round(-3.86 * math.cos(math.radians(15 * k + 7.5)), 3),
                    1.52,
                ],
                cut=True,
            )
            for k in range(24)
        ]
        + [dict(cyl=[1.0, 0.05], at=[0, -2.6, 5.0], colour="#fafafa")],
        base="top face",
        c="drw",
        src="FRONT_D+TOP",
        tol=0.15,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin top, glossy collar",
    detail=["Two pieces, LINE FADER and X-FADER; the white dot stands at 4 degrees and at 52 degrees in the maker's picture."],
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "usual trimmer; the two curve signs stand at the ends", 40)),
    refs=[("TOP", "plan"), ("FRONT_D", "side outline"), ("TP", "white dot, top"), ("AB3", "close"), ("TH_DISP", "ribs, close")],
    build=["Revolve knob and collar.", "Add the ribs and the dot."],
    unknown=["count of the ribs"],
)

# ---- faders
WIDE = [[11.1, 1.2], [10.53, 14.68], [10.28, 15.7], [9.6, 16.38], [8.57, 16.6]]
NARROW = [[5.0, 1.2], [3.3, 15.72], [2.95, 16.4], [2.3, 16.6]]
both_sides = lambda L, s=0.0, top=0.0: [[x - s, min(z, 16.6 - top)] for x, z in L] + [
    [-(x - s), min(z, 16.6 - top)] for x, z in reversed(L)
]


def cap(low):
    up = low - 1.2
    lift = lambda L: [[x, round(z + up, 3)] for x, z in L]
    return [
        dict(pts=lift(both_sides(WIDE)), d=10.0, within=dict(pts=lift(both_sides(NARROW)), d=22.4, turn=90), colour=SOFT),
        dict(box=[30, 1.12, 2.0], at=[0, 0, round(16.1 + up, 3)], cut=True),
        dict(pts=lift(both_sides(WIDE, -0.03, 0.4)), d=1.05, colour="#fafafa"),
        dict(box=[1.0, 6.0, 12.0], at=[0, 0, -9.5], colour="#8f9092", metal=True),
    ]


CAP_REFS = [
    ("FRONT_D", "seen along the slot, height, line"),
    ("CAD44", "the same cap in the maker's CAD, true outline"),
    ("CAPS", "the caps on their own, one from below"),
    ("XFCAP", "the same cap from the side, close"),
    ("TH_CAPS", "caps of a real unit with their relief"),
    ("AB4", "close"),
]
for id, name, low, typ in (
    ("fader_cap", "Line fader cap", 1.2, "channel_fader"),
    ("crossfader_cap", "Crossfader cap", 1.4, "crossfader"),
):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=c(22.2, "long side at the foot"),
                d=c(10.0, "short side at the foot"),
                h=f(15.4 + low, "top above the panel"),
                color=SOFT,
                finish="satin",
                line=True,
                line_color="#fafafa",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            base_above_panel=f(low, "underside above the panel"),
            top_w=c(17.1, "flat top, long side"),
            top_d=c(4.6, "flat top, short side"),
            corner_r=c(2.0, "upper corners seen along the slot"),
            line_w=t(1.05, "white line", 0.1),
            line_deep=f(0.4, "the line lies in a shallow groove", 0.2),
            stem_w=p(6.0, "XFPART", "flat steel lever", 0.5),
            stem_d=p(1.0, "XFPART", "flat steel lever", 0.3),
        ),
        profile=dict(kind="solids", solids=cap(low), base="top face", c="drw", src="CAD44+FRONT_D", tol=0.1),
        material="plastic, soft-touch black, white insert",
        colour=SOFT,
        finish="satin",
        detail=[
            "The white line runs over the top and down both narrow ends.",
            "Both broad faces carry the maker's sign, sunk by a few tenths of a millimetre in a flat field: leave the field plain.",
            "Pushed on a flat steel lever.",
        ],
        motion=dict(
            kind="slide",
            axis="y" if low < 1.3 else "x",
            travel_mm=t(58.3 if low < 1.3 else 43.4, "first to last line of the scale", 1.5),
        ),
        mount="push fit on the lever of the fader",
        refs=CAP_REFS,
        maker_part="231170 (the same caps in white and other colours)",
        build=[
            "Take the body that both outlines share.",
            "Round the edges by 0.5 mm.",
            "Cut the groove and lay in the white strip.",
        ],
        same_as=None if low < 1.3 else "fader_cap",
    )
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(
        w=t(117.42, "plate, edge to edge"),
        d=t(28.87, "plate, edge to edge"),
        h=est(2.0, "the opened sister unit in the guide shows a bent sheet", 1),
    ),
    look=dict(type="plate"),
    dims=dict(
        opening_w=t(118.2, "cut-out in the top plate", 0.2),
        opening_d=t(29.65, "cut-out in the top plate", 0.2),
        opening_corner_r=t(1.6, "cut-out", 0.4),
        corner_r=t(1.2, "corner", 0.3),
        gap=t(0.4, "dark line round the plate", 0.15),
        slot_w=t(3.02, "slot across"),
        slot_len=t(57.18, "slot"),
        below_top=p(0.25, "REAL+AB4", "flush or up to half a millimetre lower", 0.25),
        screw_x=[t(-52.81, "screw from the middle"), t(52.81, "screw from the middle")],
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[117.42, 28.87, 2.0], r=1.2, bevel=0.2, colour="#1c1c1d"),
            dict(box=[57.18, 3.02, 9.0], r=1.5, at=[0, 0.015, -3.0], cut=True),
        ],
        base="its own underside",
        c="drw",
        src="TOP",
        tol=0.15,
    ),
    material="metal plate, painted",
    colour="#1c1c1d",
    finish="black, fine texture, white scale lines",
    detail=[
        "Lies in a cut-out of the top plate and carries the crossfader; two screws hold it, so that the fader can be changed for the maker's better one.",
        "The cut edge of the opening shows as a bright line on real units.",
    ],
    refs=[
        ("TOP", "outline, slot, scale"),
        ("AB4", "close"),
        ("TH_XF", "real unit, close"),
        ("XFGUIDE", "the plate taken out, with the fader under it"),
    ],
    build=["Cut the plate and its slot.", "Place it 0.25 mm below the top face with an even gap of 0.4 mm."],
    unknown=["its bent edges under the plate"],
)
for id, name, w_, d_, how in (
    ("fader_bed", "Line fader under its slot", 9.0, 88.0, "x"),
    ("crossfader_bed", "Crossfader under its slot", 88.0, 9.0, "y"),
):
    P.part(
        id,
        name,
        "other",
        dict(
            w=est(w_, "body of the maker's spare crossfader, seen in its photo", 2),
            d=est(d_, "body of the maker's spare crossfader, seen in its photo", 4),
            h=est(0.5, "only its black top shows through the slot", 0.4),
        ),
        look=dict(type="bezel"),
        dims=dict(below_panel=est(4.0, "black ground in the slot in AB4", 1.5)),
        profile=dict(
            kind="solids",
            solids=[dict(box=[w_, d_, 0.5], colour="#040404")],
            base="its own top side, 4 mm under the panel",
            c="est",
            src="XFPART",
            tol=3,
        ),
        material="black steel frame",
        colour="#040404",
        finish="dark",
        detail=["Closes the slot from below, so that nothing of the inside can be seen."],
        refs=[("AB4", "black slot"), ("XFPART", "the crossfader on its own"), ("TH_CAPS", "black slots")],
        build=["Dark plate under the slot; the lever comes out of it."],
    )

# ---- switches
P.part(
    "slide_frame",
    "Slide switch body in its window",
    "bezel",
    dict(w=t(11.39, "window along the travel"), d=t(7.03, "window across"), h=est(1.0, "black body under the plate", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(11.39, "window"),
        opening_d=t(7.03, "window"),
        opening_corner_r=t(0.3, "window", 0.2),
        floor_below_panel=p(2.5, "TH_CAPS+AB4", "black floor beside the knob", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.3, 6.95, 0.8], r=0.3, colour="#060607")],
        base="floor of the window",
        c="drw",
        src="TOP",
        tol=0.2,
    ),
    material="black plastic",
    colour="#060607",
    finish="matt",
    refs=[("TOP", "window"), ("TH_CAPS", SEEN), ("AB4", "close")],
    build=["Cut the window, put a black floor 2.5 mm below the panel."],
)
P.part(
    "slide_knob",
    "Slide switch knob",
    "switch",
    dict(w=c(5.52, "foot, along the travel"), d=c(6.59, "foot, across"), h=f(2.7, "top above the panel", 0.4)),
    look=dict(type="switch", style="slide", cap_color="#141415"),
    dims=dict(
        top_w=c(4.0, "flat top along the travel"),
        top_d=c(6.2, "flat top across"),
        mark_w=c(1.03, "white mark"),
        mark_d=c(4.73, "white mark"),
        shoulder_h=f(1.9, "where the sides begin to slope", 0.3),
        travel=t(3.7, "from the middle 1.85 to each side", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-2.76, -2.4], [2.76, -2.4], [2.76, 1.9], [2.0, 2.7], [-2.0, 2.7], [-2.76, 1.9]],
                d=6.59,
                within=dict(pts=[[-3.3, -2.4], [3.3, -2.4], [3.3, 2.3], [3.1, 2.7], [-3.1, 2.7], [-3.3, 2.3]], d=6.0, turn=90),
                colour="#141415",
            ),
            dict(box=[1.03, 4.73, 0.05], at=[0, 0, 2.7], colour="#e8e8e8"),
        ],
        base="top face",
        c="drw",
        src="CAD44+FRONT_D",
        tol=0.2,
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white mark",
    detail=["Height: 2.7 in the drawing, 2.3 on the photo of a real unit; the maker's renders draw it almost flush (0.5)."],
    motion=dict(kind="slide", axis="x", travel_mm=t(3.7, "two or three places", 0.2)),
    refs=[
        ("CAD44", "plan"),
        ("FRONT_D", "outline seen from the front"),
        ("TH_CAPS", "real unit, close"),
        ("AB4", "close"),
        ("TP", "white mark"),
    ],
    build=["Extrude the outline.", "Add the white mark."],
)
P.part(
    "lever_well",
    "Black well of an input selector",
    "bezel",
    dict(w=t(20.15, "slot"), d=t(7.09, "slot"), h=est(1.0, "black floor", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(20.15, "slot"),
        opening_d=t(7.09, "slot"),
        opening_corner_r=t(3.54, "round ends"),
        floor_below_panel=est(4.0, "no floor can be seen in the pictures", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[20.05, 7.0, 1.0], r=3.45, colour="#050506")],
        base="floor of the well",
        c="drw",
        src="TOP",
        tol=0.2,
    ),
    material="black plastic",
    colour="#050506",
    finish="matt",
    refs=[("TOP", "slot"), ("BA", "from behind"), ("USED_REAR", SEEN)],
    build=["Cut the slot with round ends."],
)
P.part(
    "lever",
    "Input selector lever",
    "lever",
    dict(
        dia=p(4.9, "REAL+TP", "round pin", 0.2),
        h=p(1.8, "REAL", "flat top above the panel: 1.6 in the largest real photo, 1.2 to 2.2 in the others", 0.4),
    ),
    look=dict(type="switch", style="toggle", cap_color="#c4c5c7"),
    dims=dict(
        place_x=[p(v, "TP+USED_REAR", "pin from the middle of the slot, four places", 0.3) for v in (-3.05, -1.1, 0.95, 2.95)],
        edge=est(0.35, "small bevel at the top", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[4.9, 5.8], bevel=0.35, at=[0, 0, -4.0], colour="#c4c5c7", metal=True)],
        base="top face",
        c="photo",
        src="REAL+BA",
        tol=0.4,
    ),
    material="metal, chrome plated",
    colour="#c4c5c7",
    finish="bright, round flat end",
    detail=[
        "Real units have a silver pin that stands upright and shows only 1.6 mm above the panel; the maker's renders paint it black; the drawing shows a longer one that leans by 30 degrees (5.2 high).",
        "Four places: USB A, CD, LINE or PHONO, USB B.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=p(6.0, "TP+USED_REAR", "first to last place", 0.5)),
    refs=[
        ("USED_REAR", "silver pins, from behind"),
        ("REAL", "from the front left"),
        ("REAL_TOP", "from above"),
        ("REAR_D", "the drawing's leaning lever"),
        ("BA", "render, black"),
    ],
    build=["Chromed cylinder with a small bevel, upright."],
)


# ---- keys
def key(id, name, light, off, where, extra=(), refs=()):
    P.part(
        id,
        name,
        "button",
        dict(w=t(15.0, "foot, fills its opening"), d=t(10.0, "foot, fills its opening"), h=f(2.0, "top above the panel", 0.25)),
        look=dict(type="button", style="framed", light=light),
        dims=dict(
            corner_r=t(2.0, "foot", 0.2),
            top_w=t(14.0, "flat top"),
            top_d=t(9.0, "flat top"),
            top_r=t(1.5, "flat top", 0.2),
            top_print_w=t(12.7, "black field"),
            top_print_d=t(7.8, "black field"),
            top_print_r=t(1.0, "black field", 0.2),
            opening_w=t(15.2, "hole in the plate", 0.2),
            opening_d=t(10.2, "hole in the plate", 0.2),
            opening_corner_r=t(2.1, "hole in the plate", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0.05, -2.0], [0.05, 0.9], [0.25, 1.6], [0.5, 2.0]], w=15.0, d=10.0, r=2.0, colour=light, glow=0.4),
                dict(box=[12.7, 7.8, 0.06], r=1.0, bevel=0.02, at=[0, 0, 1.96], colour="#101011"),
            ],
            base="top face",
            c="drw",
            src="TOP+FRONT_D",
            tol=0.2,
        ),
        material="clear plastic, top printed black",
        colour=light,
        finish="satin",
        light=dict(colour=light, where=where, off=off),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for a tact switch", 0.3)),
        printed="black field with the sign left clear",
        detail=["Rubbery clear block with sloping sides; light comes out all round the black field and through the sign."]
        + list(extra),
        refs=[
            ("TOP", "plan"),
            ("FRONT_D", "height"),
            ("TP", "lit, from above"),
            ("REAL_TOP", "switched off"),
            ("AB4", "sides, close"),
        ]
        + list(refs),
        build=["Rounded box with sloping sides.", "Black print on top with the sign left open."],
    )


key(
    "key_cue",
    "CUE key",
    AMBER,
    OFF_KEY,
    "frame and headphones sign",
    ["Five pieces: channels 1 to 4 and MASTER.", "Photos of real units show the light as a stronger orange (about #f2682c)."],
    [("TH_CAPS", "lit, real unit")],
)
key(
    "key_mic_on",
    "MIC ON key",
    RED,
    OFF_KEY,
    "frame and microphone sign",
    ["Same block as the CUE keys, red light, microphone sign (the current render shows a headphones sign by mistake)."],
    [("TH_CORNER", "microphone sign, real unit")],
)
key(
    "key_fx_cue",
    "CUE key of the effect section",
    FXBLUE,
    OFF_KEY,
    "frame and headphones sign",
    ["Same block as the CUE keys, blue light."],
    [("TH_DISP", "real unit")],
)


def round_key(id, name, light, extra, refs):
    P.part(
        id,
        name,
        "button",
        dict(dia=t(11.1, "foot, fills its opening"), h=f(1.4, "top above the panel", 0.25)),
        look=dict(type="button", style="round_icon", light=light),
        dims=dict(
            top_dia=t(9.4, "upper edge of the cone", 0.2),
            top_print_dia=t(8.55, "black disc"),
            opening_dia=t(11.3, "hole in the plate", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, -2.0], [5.55, -2.0], [5.55, 0.25], [4.7, 1.3], [4.4, 1.38], [0, 1.38]], colour=light, glow=0.4),
                dict(cyl=[8.55, 0.06], bevel=0.02, at=[0, 0, 1.34], colour="#101011"),
            ],
            base="top face",
            c="drw",
            src="TOP+FRONT_D",
            tol=0.2,
        ),
        material="clear plastic, top printed black",
        colour=light,
        finish="satin",
        light=dict(
            colour=light, where="ring round the black disc" + (" and the arrow" if id == "key_beats" else ""), off=OFF_KEY
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for a tact switch", 0.3)),
        printed="black disc" + (" with an arrow left clear" if id == "key_beats" else ""),
        detail=extra,
        refs=[("TOP", "plan"), ("FRONT_D", "height"), ("TP", "lit, from above"), ("REAL_TOP", "switched off")] + refs,
        build=["Revolve the outline.", "Add the black disc."],
    )


round_key(
    "key_auto",
    "AUTO / TAP key",
    GREEN,
    ["Green light.", "Real units have a plain black disc; the maker's renders write ON on it."],
    [("TH_DISP", "real unit, close"), ("AB3", "render, close")],
)
round_key(
    "key_tap",
    "TAP key",
    TAPBLUE,
    ["Blue light.", "Real units have a plain black disc; the maker's renders write ON on it."],
    [("TH_DISP", "real unit, close"), ("AB3", "render, close")],
)
round_key(
    "key_beats",
    "BEATS key",
    BEAT,
    [
        "Two pieces, arrow up (rear) and arrow down (front).",
        "Real units show an arrow with a shaft, the maker's renders a solid triangle.",
    ],
    [("TH_CAPS", "real unit, close")],
)
P.part(
    "fx_dish",
    "Black ring round the FX ON key",
    "bezel",
    dict(dia=t(23.6, "outer edge", 0.2), h=p(1.4, "PP+TH_CAPS", "inner edge above the panel", 0.4)),
    look=dict(type="ring"),
    dims=dict(inner_dia=t(17.6, "round the key", 0.2), opening_dia=est(20.0, "hidden under the ring", 2)),
    profile=dict(
        kind="revolve",
        rz=[[8.8, -1.0], [11.8, -1.0], [11.8, 0.2], [11.2, 0.75], [9.6, 1.35], [9.0, 1.4], [8.8, 1.2], [8.8, -1.0]],
        base="top face",
        c="photo",
        src="PP+TP",
        tol=0.3,
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, soft round slope",
    detail=["The drawing shows only the key; the ring is read from the pictures."],
    refs=[("TP", "plan"), ("PP", "slope"), ("TH_CAPS", "real unit, close"), ("USED_TOP", "real unit, off")],
    build=["Revolve the outline."],
)
P.part(
    "key_fx_on",
    "FX ON key",
    "button",
    dict(dia=t(17.35, "cap at its foot"), h=f(2.6, "middle of the slightly domed top above the panel", 0.3)),
    look=dict(type="button", style="transport", light=FXON),
    dims=dict(
        edge_dia=f(16.8, "upper edge, 2.0 above the panel", 0.2), highlight_r=p(6.6, "TP", "light ring inside the cap", 0.4)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, -2.0], [8.67, -2.0], [8.67, 1.2], [8.4, 2.0], [7.6, 2.3], [5.0, 2.52], [2.5, 2.58], [0, 2.6]],
                colour=FXON,
                glow=0.75,
            )
        ],
        base="top face",
        c="drw",
        src="FRONT_D+TOP",
        tol=0.2,
    ),
    material="milky clear plastic",
    colour=FXON,
    finish="satin",
    light=dict(colour="#31cbfe", where="the whole cap", off="milky grey-white"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual for a large key", 0.4)),
    printed="nothing",
    refs=[
        ("FRONT_D", "side outline"),
        ("TOP", "plan"),
        ("TP", "lit, from above"),
        ("TH_CAPS", "real unit, lit, close"),
        ("USED_TOP", "real unit, off"),
    ],
    build=["Revolve the outline.", "Light it from inside, brighter in the middle."],
)

# ---- lamps, meters, display
P.part(
    "led_peak",
    "PEAK lamp",
    "led",
    dict(dia=t(3.3, "lens"), h=f(0.4, "above the panel", 0.2)),
    look=dict(type="lamp", style="led", light="#ff2a1c"),
    dims=dict(opening_dia=t(3.4, "hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.5], [1.65, -1.5], [1.65, 0.0], [1.3, 0.25], [0.7, 0.38], [0, 0.4]], colour="#f40701", glow=0.8)],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.15,
    ),
    material="red clear plastic",
    colour="#f40701",
    finish="glossy",
    light=dict(colour="#f40701", where="whole lens", off="dark red"),
    refs=[("TOP", "plan"), ("TP", "lit"), ("TH_CORNER", "real unit")],
    build=["Revolve the outline."],
)
P.part(
    "led_filter",
    "SOUND FILTER lamp",
    "led",
    dict(dia=t(3.3, "lens"), h=f(0.4, "above the panel", 0.2)),
    look=dict(type="lamp", style="led", light="#3cc9f9"),
    dims=dict(opening_dia=t(3.4, "hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.5], [1.65, -1.5], [1.65, 0.0], [1.3, 0.25], [0.7, 0.38], [0, 0.4]], colour="#3cc9f9", glow=0.8)],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.15,
    ),
    material="clear plastic",
    colour="#3cc9f9",
    finish="glossy",
    light=dict(colour="#3cc9f9", where="whole lens", off="clear, milky"),
    refs=[("TOP", "plan"), ("TP", "lit"), ("TH_KNOBS", "real unit, close")],
    build=["Revolve the outline."],
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(w=t(5.02, "bar"), d=t(75.13, "bar"), h=f(0.7, "above the panel", 0.15)),
    look=dict(type="led_meter", style="dark window"),
    dims=dict(
        corner_r=t(2.51, "round ends"),
        opening_w=t(5.72, "slot in the plate"),
        opening_d=t(75.83, "slot in the plate"),
        opening_corner_r=t(2.86, "slot in the plate"),
        gap=t(0.35, "dark line round the bar", 0.1),
        leds_below_window_top=est(1.0, "the fields look flat, just under the surface", 0.6),
        led_w=t(2.05, "lit field"),
        led_d=t(4.9, "lit field"),
        led_pitch=t(6.04, "field to field", 0.01),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.0], [0, 0.45], [0.25, 0.7]], w=5.02, d=75.13, r=2.51, colour="#1a1a1a", alpha=0.45)],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.1,
    ),
    material="smoky clear plastic",
    colour="#2c2c2c",
    finish="satin",
    light=dict(
        colour="#2fe01c, #f5a51e, #e8231c",
        where="twelve fields: from the rear 2 red, 2 amber, 8 green",
        off="dark red, brown and dark green fields",
    ),
    detail=["Six pieces: four channels and two for MASTER.", "Real units show the unlit fields as dark red, amber and green."],
    refs=[
        ("TOP", "plan, twelve fields"),
        ("FRONT_D", "height"),
        ("TP", "lit"),
        ("AB3", "both master meters, close"),
        ("TH_KNOBS", "real unit, close"),
        ("USED_TOP", "real unit, off"),
    ],
    build=["Long bar with round ends, 0.7 above the panel.", "Twelve lit fields behind it."],
)
WIN1, WIN2, LX, LY = T["d_win1"], T["d_win2"], float(T["lens"].x), float(T["lens"].y)
rect_at = lambda q, k=0.0: [
    [round(float(a) - LX, 2), round(float(b) - LY, 2)]
    for a, b in ((q.x0 + k, q.y0 + k), (q.x1 - k, q.y0 + k), (q.x1 - k, q.y1 - k), (q.x0 + k, q.y1 - k))
]


def round_rect(w, d, rr, n=6):
    return [
        [round(a, 3), round(b, 3)]
        for cx, cy, s in (
            (w / 2 - rr, d / 2 - rr, 0),
            (-w / 2 + rr, d / 2 - rr, 90),
            (-w / 2 + rr, -d / 2 + rr, 180),
            (w / 2 - rr, -d / 2 + rr, 270),
        )
        for a, b in arc(cx, cy, rr, s, s + 90, n)
    ]


P.part(
    "display_lens",
    "Display window",
    "lens",
    dict(w=t(46.49, "window"), d=t(128.56, "window"), h=est(1.5, "a clear plate of usual thickness, its top almost flush", 0.5)),
    look=dict(type="bezel", style="glass"),
    dims=dict(
        corner_r=t(4.0, "corner", 0.3),
        below_panel=p(0.1, "PP+AB1+TH_DISP", "its surface against the panel: flush to 0.2 lower", 0.2),
        opening_w=t(47.1, "cut-out in the plate", 0.2),
        opening_d=t(129.15, "cut-out in the plate", 0.2),
        opening_corner_r=t(4.3, "cut-out", 0.3),
        window_1=NUM(*WIN1.rect),
        window_2=NUM(*WIN2.rect),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=round_rect(46.49, 128.56, 4.0), holes=[rect_at(WIN1), rect_at(WIN2)], h=1.4, colour="#070708"),
            dict(box=[46.49, 128.56, 0.08], r=4.0, at=[0, 0, 1.42], colour="#0c0d0e", alpha=0.18),
        ],
        base="its own underside",
        c="drw",
        src="TOP+TH_DISP",
        tol=0.2,
    ),
    material="clear plastic, printed black from behind; two clear windows",
    colour="#070708",
    finish="high gloss, mirrors the room",
    detail=[
        "The windows are only seen when the light is right: 34.35 x 18.1 in front of the two-line text display, 25.3 x 72.8 in front of the figures.",
        "Frame line, divider, FX / PARAM are printed; the maker's word between the two displays stays blank.",
    ],
    refs=[
        ("TOP", "outline and every field"),
        ("TP", "lit"),
        ("AB3", "close"),
        ("TH_DISP", "real unit, close"),
        ("REAL_TOP", "switched off: the two windows show"),
    ],
    build=["Glossy black plate with two clear windows.", "Set it flush in its cut-out, gap 0.3."],
)
P.part(
    "lcd_text",
    "Upper display: two lines of eight characters",
    "display",
    dict(w=WIN1.w, d=WIN1.h, h=est(0.5, "only its surface shows", 0.3)),
    look=dict(type="display", style="lcd"),
    dims=dict(
        char_w=t(3.05, "one character field"),
        char_h=t(5.6, "one character field"),
        char_pitch=t(3.59, "field to field", 0.03),
        line_pitch=t(6.0, "line to line", 0.1),
        below_lens=p(5.4, "TH_DISP+AB3", "it lies deep under the window", 1.0),
        dots="5 x 7 per character",
    ),
    profile=dict(
        kind="solids", solids=[dict(box=[34.35, 18.1, 0.5], colour="#1a2327")], base="its own back", c="drw", src="TOP", tol=0.2
    ),
    material="LCD, light letters on a dark blue-grey ground",
    colour="#1a2327",
    finish="glossy",
    light=dict(colour="#f4f6fa", where="letters of the effect name, 5 x 7 dots", off="light grey field"),
    refs=[("TOP", "all sixteen fields"), ("AB3", "FLANGER, close"), ("VIDEO", "real unit, lit"), ("REAL_TOP", "real unit, off")],
    build=["Dark blue-grey plane, sixteen slightly lighter fields, letters as light."],
)
P.part(
    "lcd_fx",
    "Lower display: fields and figures",
    "display",
    dict(w=WIN2.w, d=WIN2.h, h=est(0.5, "only its surface shows", 0.3)),
    look=dict(type="display", style="lcd"),
    dims=dict(digit_h=t(7.0, "figures"), digit_w=t(3.9, "figures"), below_lens=p(1.5, "TH_DISP", "under the window", 0.8)),
    profile=dict(
        kind="solids", solids=[dict(box=[25.3, 72.8, 0.5], colour="#0a0b0d")], base="its own back", c="drw", src="TOP", tol=0.2
    ),
    material="LCD, light fields on a black ground",
    colour="#0a0b0d",
    finish="glossy",
    light=dict(
        colour="#f4f6fa, #e8483a",
        where="white: four bars, effect length, words; red: both tempo figures, channel fields, MASTER, MIDI, P3",
        off="light grey field",
    ),
    refs=[
        ("TOP", "every field"),
        ("AB3", "lit, close"),
        ("TH_DISP", "real unit, close"),
        ("VIDEO", "real unit, lit"),
        ("REAL_TOP", "real unit, off"),
    ],
    build=["Black plane with the drawn fields as light."],
)

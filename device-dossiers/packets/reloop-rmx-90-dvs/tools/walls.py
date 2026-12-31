# ---- 4. the case and every piece on its walls ---------------------------------------------------------------------------------
# On a wall the own x of a piece runs to the right and its own y downward as somebody sees that wall; height = out of the wall.
# u = millimetres from the left end as seen from behind; x = 322 - u
ux, vy = (lambda x: round(float(x) - 161.0, 3)), (lambda y: round(float(y) - 186.1, 3))
CASE_W, CASE_D, CASE_H = X1 - X0, Y1 - Y0, H - PLATE - FOOT
SKIN = est(1.2, "usual sheet of a mixer case; no picture shows a cut edge", 0.4)
DISH_FRONT = [f(x, "middle of the dish", 0.1) for x in (45.28, 161.0, 276.72)]
DISH_REAR = [r(x, "middle of the dish", 0.1) for x in (58.4, 161.0, 263.6)]
DISH_SIDE = [photo(y, "PP+AB1+DSPP", "middle of the dish, the same on both ends", 1.0) for y in (47.6, 186.1, 324.7)]
HOLE_SIDE = [photo(y, "PP+AB1+DSPP", "hole, the same on both ends", 1.2) for y in (116.1, 256.3)]
NOTCH_FRONT = [f(x, "middle of the notch", 0.3) for x in (72.45, 249.35)]
NOTCH_REAR = [r(x, "middle of the notch", 0.2) for x in (85.7, 236.3)]
DISH = [[0, -1.0], [4.02, -1.0], [4.4, -0.72], [4.75, -0.28], [5.04, 0.0], [5.3, 1.0], [0, 1.0]]
U = lambda u, how, tol=0.15: 322.0 - r(u, how + ", from the left end seen from behind", tol)  # a place on the rear wall
# places on the rear wall in the maker's drawing; the photo shows the same places once it is laid on the drawing (see proof.py)
XLR_U, XLR_Z, BOOTH_U, BOOTH_Z = dict(right=143.9, left=178.1), 22.89, dict(right=202.78, left=222.85), 19.24
CONTROL_U, CONTROL_Z = {4: 135.35, 3: 178.6, 2: 221.86, 1: 265.11}, 47.84
IEC, ROCKER, USB_B, SLOT = (32.4, 28.3), (32.25, 52.65), (67.4, 18.7), (307.05, 44.05)
USB_A = dict(hub_1=(85.65, 17.5), hub_2=(104.75, 17.55), hub_3=(104.75, 26.2))
arc_ = lambda x, z, q, a0, a1: [
    (x + q * math.sin(math.radians(a)), z - q * math.cos(math.radians(a))) for a in range(a0, a1 + 1, 15)
]
OUTLINE = pts_of(arc_(-158.4, 8.1, 1.6, -90, 0) + arc_(158.4, 8.1, 1.6, 0, 90) + [(160.0, 86.95), (-160.0, 86.95)])
rear_x = lambda u: ux(322.0 - u)


def through(x, z, w, h, side=-1, r=0.3):
    return dict(box=[w, 8.0, h], r=r, at=[round(x, 3), side * 185.0, round(z - h / 2, 3)], cut=True)


def bore(x, z, dia, side=-1):
    return dict(cyl=[dia, 8.0], axis=[0, 1, 0], at=[round(x, 3), side * 185.0 - 4.0, z], cut=True)


SHELL = [
    dict(pts=OUTLINE, d=370.0, within=dict(box=[320.0, 370.0, 200.0], r=1.8, at=[0, 0, -20.0]), colour=BLACK),
    dict(box=[314.0, 364.0, 100.0], at=[0, 0, 7.7], cut=True),
]
for s in (-1, 1):
    SHELL += [
        dict(box=[3.0, 6.1, 100.0], at=[s * 160.0, 168.45, 0], cut=True),
        dict(box=[0.3, 0.6, 100.0], at=[s * 156.8, -185.0, 0], cut=True),
        dict(box=[3.4, 3.0, 4.4], at=[s * 157.7, -185.0, 6.6], cut=True),
        dict(box=[2.2, 27.0, 1.8], at=[s * 160.0, 185.0, 5.6], cut=True),
    ]
    SHELL += [dict(rz=DISH, axis=[s, 0, 0], at=[s * 160.0, vy(y), 76.75], cut=True) for y in DISH_SIDE] + [
        dict(cyl=[3.9, 6.0], axis=[s, 0, 0], at=[s * 156.5, vy(y), 76.8], cut=True) for y in HOLE_SIDE
    ]
for s, row, z in ((1, DISH_FRONT, 77.0), (-1, [322.0 - u for u in DISH_REAR], 76.73)):
    SHELL += [dict(rz=DISH, axis=[0, s, 0], at=[ux(x), s * 185.0, z], cut=True) for x in row]
for s, row in ((1, NOTCH_FRONT), (-1, [322.0 - u for u in NOTCH_REAR])):
    for x in row:
        SHELL += [dict(box=[15.1, 8.0, 4.0], at=[ux(x), s * 185.0, 86.0], cut=True)] + [
            q
            for k in (-7.55, 7.55)
            for q in (
                bore(ux(x) + k, 85.95, 2.1, s),
                dict(box=[2.1, 8.0, 4.0], at=[round(ux(x) + k, 3), s * 185.0, 85.95], cut=True),
            )
        ]
SHELL += [bore(rear_x(u), XLR_Z, 21.6) for u in XLR_U.values()] + [bore(rear_x(u), CONTROL_Z, 7.8) for u in CONTROL_U.values()]
SHELL += [
    through(rear_x(IEC[0]), IEC[1], 28.0, 19.8, r=3.0),
    through(rear_x(ROCKER[0]), ROCKER[1], 17.5, 12.6),
    through(rear_x(USB_B[0]), USB_B[1], 11.9, 10.8),
    through(rear_x(SLOT[0]), SLOT[1], 2.95, 7.2),
]
SHELL += [through(rear_x(u), z, 13.4, 5.5) for u, z in USB_A.values()] + [
    dict(cyl=[2.2, 0.6], axis=[0, 1, 0], at=[rear_x(u), -185.3, 35.85], cut=True) for u in (302.3, 310.0)
]
P.part(
    "case_shell",
    "Case: front, rear, ends and bottom, bent sheet steel",
    "chassis",
    dict(w=CASE_W, d=CASE_D, h=CASE_H),
    look=dict(type="chassis"),
    dims=dict(
        sheet=SKIN,
        lower_edge_r=f(1.6, "round lower edge at both ends", 0.3),
        corner_r=photo(1.8, "BA+PP", "bend at the four upright corners", 0.5),
        front_turn=photo(13.5, "PP+DSPP+AB1", "the front wall turns round both corners by this much", 0.5),
        groove_w=photo(6.1, "PP+DSPP+AB1", "dark groove between the front wall's flange and the end wall, y 351.5 to 357.6", 0.4),
        groove_deep=est(1.5, "dark in every picture, no floor can be seen", 0.8),
        front_step_h=photo(0.9, "FR", "the flange ends above the bottom", 0.2),
        front_step_w=photo(1.1, "FR", "step at both lower corners", 0.2),
        rear_seam=photo(3.2, "BA", "seam of the end wall's folded edge, from each end", 0.3),
        rear_relief_w=photo(3.4, "BA", "dark notch at both lower corners, x 1.6 to 5.0", 0.4),
        rear_relief_h=photo(4.4, "BA", "dark notch, z 6.6 to 11.0", 0.4),
        dish_dia=f(10.08, "dish at the surface", 0.05),
        dish_floor_dia=f(8.04, "flat floor", 0.05),
        dish_deep=photo(1.0, "BA+FR+DSPP", "floor under the wall's surface, from the shift of the floor against the rim", 0.3),
        side_hole_dia=photo(3.9, "PP+AB1", "two empty holes in each end wall", 0.3),
        notch_w=f(17.4, "notch under the edge of the plate", 0.2),
        notch_lobe_dia=f(2.1, "round ends of the notch", 0.2),
        notch_deep=f(0.95, "floor under the plate's underside", 0.15),
        notch_lobe_deep=f(2.0, "round ends under the plate's underside", 0.15),
        xlr_opening_dia=est(21.6, "hidden under the flange", 1.0),
        iec_opening_w=est(28.0, "hidden under the inlet", 1.0),
        rocker_opening_w=est(17.5, "hidden under the frame", 1.0),
    ),
    profile=dict(
        kind="solids", solids=SHELL, base="desk; its lowest point is 6.5 above it", c="drw", src="FRONT_D+REAR_D+PP", tol=0.2
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine grain, matt sheen",
    detail=[
        "The walls are modelled 3 mm thick so that the dishes can be cut into them; the real sheet is pressed.",
        "Front wall and its flanges are one bent sheet; a dark groove 6 mm wide stands between it and the end walls.",
        "Twelve dishes: three in the front, three in the rear, three in each end; a black screw lies in each.",
        "Two small pressed points right below the security slot.",
        "No vents, no rack ears.",
    ],
    refs=[
        ("FRONT_D", "front outline, dishes, notches"),
        ("REAR_D", "rear outline, dishes, notches"),
        ("PP", "right end: dishes, holes, groove, flange"),
        ("AB1", "left end"),
        ("DSPP", "real unit, front right corner"),
        ("BA", "rear corners, seam, notch"),
        ("FR", "front, stepped lower corners"),
    ],
    build=[
        "Box 320 x 370, 1.6 mm round lower edges, 1.8 mm bends at the corners, hollow.",
        "Cut the groove behind the front flange on both ends, the seams and the small corner notches.",
        "Press the twelve dishes; cut the four notches at the upper edge and the socket openings.",
        "Print front, rear and ends.",
    ],
    unknown=["thickness of the sheet", "inside", "slots or labels in the bottom"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=f(19.0, "width", 0.15), h=f(6.45, "desk to the case", 0.15)),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        rz=[[0.0, 0.0], [7.6, 0.0], [8.9, 0.35], [9.5, 1.85], [9.5, 6.45], [0.0, 6.45]],
        base="desk",
        c="drw",
        src="FRONT_D",
        tol=0.15,
    ),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[
        ("FRONT_D", "width, height, round lower edge"),
        ("REAR_D", "the same from behind"),
        ("CAD44", "the same foot, true outline"),
        ("PP", SEEN),
    ],
    build=["Revolve the outline."],
    unknown=["the screw or pin in the middle"],
)
screw(
    "dish_screw",
    "Black screw in a dish",
    photo(5.9, "BA+FR", "head", 0.3),
    photo(1.5, "BA+FR+DSPP", "head above the floor of the dish; its face stands 0.5 out of the wall", 0.4),
    "#141415",
    "black, satin",
    [
        ("BA", "head and cross recess"),
        ("FR", "head"),
        ("REAR_D", "rings"),
        ("DSPP", "in its dish on the real unit"),
        ("PP", "right end"),
    ],
    ("photo", "BA+FR"),
    0.3,
    dims=dict(cross_w=photo(2.4, "BA", "cross recess", 0.4)),
    rz=[[0, 0], [2.95, 0], [2.95, 0.9], [2.6, 1.3], [1.7, 1.48], [0, 1.5]],
    part=0.41,
)
screw(
    "screw_side",
    "Domed screw in the end walls",
    photo(6.2, "PP+AB1+DSPP", "head", 0.3),
    photo(0.75, "FRONT_D+BA", "it stands out of the end wall; also drawn in the rear view", 0.2),
    "#141415",
    "black, satin",
    [("PP", "right end"), ("AB1", "left end"), ("REAR_D", "outline at the right end"), ("DSPP", SEEN)],
    ("photo", "PP+AB1"),
    0.25,
)
P.part(
    "notch_tab",
    "Bare tab in the notch under the edge of the top plate",
    "bezel",
    dict(
        w=photo(10.1, "BA+FR", "tab", 0.4),
        hgt=photo(0.95, "BA+FR", "tab, z 86.0 to 86.95", 0.15),
        h=est(0.3, "it lies about level with the wall", 0.3),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[10.1, 0.95, 2.0], at=[0, 0, -1.8], colour="#b9b7b4", metal=True)],
        base="wall",
        c="photo",
        src="BA+FR",
        tol=0.3,
    ),
    material="bare sheet steel",
    colour="#b9b7b4",
    finish="bright cut edge",
    detail=["Edge of the bracket that holds the top plate; it shines in the middle of each of the four notches."],
    refs=[("BA", "bright tab"), ("FR", "bright tab"), ("REAR_D", "notch with round ends"), ("TOP80", "the same notches")],
    build=["Small box in the notch."],
)


# ---- sockets of the front
def jack(washer, nut, barrel, end, hole, nut_top, ring_top, barrel_top, long):
    "washer, hexagon nut, lock ring, black sleeve, bright front ring"
    q = nut / math.sqrt(3)
    hexagon = [[round(q * math.sin(math.radians(a)), 3), round(q * math.cos(math.radians(a)), 3)] for a in range(0, 360, 60)]
    b, e, o = barrel / 2, end / 2, hole / 2
    return [
        dict(cyl=[washer, 0.9], bevel=0.15, colour="#cfc8c5", metal=True),
        dict(
            xy=hexagon,
            h=round(nut_top - 0.9, 2),
            at=[0, 0, 0.9],
            within=dict(rz=[[0, 0], [8.1, 0], [8.1, nut_top - 0.45], [7.0, nut_top], [0, nut_top]]),
            colour="#c6bfbd",
            metal=True,
        ),
        dict(rz=[[b, nut_top - 0.2], [5.6, nut_top - 0.2], [5.6, ring_top], [b, ring_top], [b, nut_top - 0.2]], colour="#2c2b2e"),
        dict(
            rz=[[o, 0.5], [b, 0.5], [b, barrel_top - 0.25], [b - 0.25, barrel_top], [o, barrel_top], [o, 0.5]], colour="#242326"
        ),
        dict(
            rz=[[o, 2.0], [e, 2.0], [e, long - 0.3], [e - 0.35, long], [o + 0.25, long], [o, long - 0.3], [o, 2.0]],
            colour="#d8d3d0",
            metal=True,
        ),
        dict(cyl=[hole, 0.2], at=[0, 0, 0.6], colour="#030303"),
        dict(box=[2.6, 0.5, 1.5], at=[0, 2.6, 1.2], colour="#b98a6a", metal=True),
    ]


P.part(
    "jack_635_nut",
    "6.35 mm jack with washer and nut",
    "socket",
    dict(
        dia=f(18.14, "washer", 0.1),
        protrude=t(8.1, "end 7.0 behind the edge of the plate, the wall stands 1.1 in front of it", 0.3),
    ),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_h=est(0.9, "it does not reach the edge of the plate, which stands 1.1 out", 0.2),
        nut_af=photo(14.0, "BA", "hexagon nut, across the flats", 0.3),
        nut_top=t(2.46, "nut above the wall", 0.3),
        lock_ring_dia=t(11.2, "ring on the nut", 0.2),
        lock_ring_top=t(3.18, "ring above the wall", 0.3),
        barrel_dia=t(10.4, "threaded sleeve", 0.15),
        barrel_top=t(7.75, "sleeve above the wall", 0.3),
        end_dia=t(9.1, "bright ring at the end", 0.15),
        hole_dia=f(6.44, "hole", 0.05),
    ),
    profile=dict(
        kind="solids",
        solids=jack(18.14, 14.0, 10.4, 9.1, 6.44, 2.46, 3.18, 7.75, 8.1),
        base="wall",
        c="drw",
        src="TOP+TOP80+REAR_D",
        tol=0.3,
    ),
    material="nickel-plated steel, black threaded sleeve",
    colour="#cfc8c5",
    finish="polished washer, nut and front ring; sleeve black, satin",
    standard="jack-6-35",
    detail=[
        "The nut stands at another angle on every jack: see rot_deg.",
        "A copper-coloured contact can be seen at the bottom of the hole.",
    ],
    refs=[
        ("REAR_D", "rings"),
        ("TOP80", "side outline from above: washer, nut, ring, sleeve"),
        ("BA", "BOOTH, close"),
        ("FR", "MIC 2"),
        ("CASEPIC", "MIC 2 in the case"),
    ],
    build=["Washer, hexagon nut with bevelled corners, thin ring, black sleeve with thread, bright front ring."],
)
P.part(
    "jack_35_front",
    "HEADPHONES 2, 3.5 mm jack with slotted ring",
    "socket",
    dict(dia=f(10.1, "slotted ring", 0.1), protrude=photo(2.65, "FR+PP", "end of the black sleeve out of the wall", 0.4)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(
        ring_h=photo(1.75, "FR+PP", "slotted ring out of the wall", 0.4),
        sleeve_dia=f(8.06, "black sleeve", 0.05),
        hole_dia=f(3.54, "hole", 0.05),
        slot_w=photo(1.0, "FR", "two slots in the ring, left and right", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.03, 0], [5.05, 0], [5.05, 1.35], [4.7, 1.75], [4.03, 1.75], [4.03, 0]], colour="#c9c6c8", metal=True),
            dict(box=[14.0, 1.0, 2.0], at=[0, 0, 0.75], cut=True),
            dict(
                rz=[[1.77, 0.3], [4.02, 0.3], [4.02, 1.9], [3.4, 2.45], [2.6, 2.65], [2.1, 2.6], [1.77, 2.3], [1.77, 0.3]],
                colour="#232225",
            ),
            dict(cyl=[3.54, 0.2], at=[0, 0, 0.3], colour="#030303"),
        ],
        base="wall",
        c="photo",
        src="FR+FRONT_D",
        tol=0.4,
    ),
    material="nickel-plated ring, black plastic sleeve",
    colour="#c9c6c8",
    finish="bright ring with two slots, satin black sleeve with a round end",
    standard="jack-3-5",
    refs=[("FRONT_D", "rings"), ("FR", "slotted ring, sleeve"), ("REN_F", SEEN), ("CASEPIC", "in the transport case")],
    build=["Revolve ring and sleeve.", "Cut two slots 1 mm wide at the left and at the right."],
)

# ---- sockets of the rear
for col, code in (("white", "#ece8e4"), ("red", "#823336")):
    P.part(
        f"rca_rear_{col}",
        f"RCA socket on the rear, {col}",
        "socket",
        dict(
            dia=r(8.05, "barrel", 0.05),
            h=t(6.65, "end 5.55 behind the edge of the plate, the wall stands 1.1 in front of it", 0.3),
        ),
        look=dict(type="socket", style=f"rca_{col}", ring_color="#c9a35a", insert_color=code),
        dims=dict(
            hole_dia=r(3.0, "hole", 0.05),
            insert_dia=r(5.95, "coloured insert", 0.1),
            collar_dia=r(9.4, "black collar at the wall", 0.15),
            foot_dia=r(10.3, "foot of the collar", 0.3),
            round_end=t(1.0, "rolled front edge", 0.15),
        ),
        profile=dict(
            kind="solids", solids=rca_solids(code, 8.05, 5.95, 3.0, 6.65, 10.3), base="wall", c="drw", src="REAR_D+TOP", tol=0.2
        ),
        material="gold-plated barrel, plastic insert, black collar",
        colour="#c9a35a",
        finish="polished gold, rolled front edge",
        standard="rca-jack",
        refs=[
            ("REAR_D", "rings"),
            ("TOP80", "side outline from above"),
            ("BA", SEEN),
            ("REN_R", "from the side"),
            ("BA80", "the same sockets"),
        ],
        build=["Revolve barrel, insert and collar."],
    )
P.part(
    "gnd_post",
    "GND post",
    "terminal",
    dict(dia=r(7.47, "knurled head", 0.05), protrude=photo(8.8, "BA+REN_R", "end out of the wall", 0.5)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        teeth=photo(26, "BA", "straight knurl, counted on the visible half", 3),
        end_dia=photo(6.8, "BA", "flat end face", 0.2),
        slot_w=photo(1.6, "BA", "slot across the whole end", 0.2),
        slot_deep=est(1.2, "shaded slot in BA", 0.5),
        base_dia=photo(8.0, "BA", "thin flange at the wall", 0.4),
        long_in_drawing=t(10.8, "the drawing shows a longer post with a domed end, 9.7 behind the edge of the plate", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [4.0, 0], [4.0, 0.6], [3.73, 0.8], [3.73, 8.35], [3.4, 8.8], [0, 8.8]], colour="#c3bfc0", metal=True)
        ]
        + [
            dict(
                box=[0.42, 0.7, 8.4],
                at=[round(3.78 * math.sin(a * math.pi / 13), 3), round(-3.78 * math.cos(a * math.pi / 13), 3), 0.8],
                turn=round(a * 180 / 13, 2),
                cut=True,
            )
            for a in range(26)
        ]
        + [dict(box=[1.6, 9.0, 3.0], at=[0, 0, 7.6], cut=True)],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.4,
    ),
    material="nickel-plated steel",
    colour="#c3bfc0",
    finish="bright, straight knurl round the head, flat end with a screwdriver slot",
    detail=[
        "The slot stands as the post was left: upright at CH-3, leaning at CH-2 (see rot_deg).",
        "Only CH-3 and CH-2 have a post; the drawing from above shows one at all four channels.",
    ],
    refs=[("REAR_D", "end with slot"), ("BA", "knurl, slot, length"), ("REN_R", "from the side"), ("BA80", "the same post")],
    build=["Turned post, straight knurl of 26 teeth, slot across the end."],
    unknown=["exact count of the teeth"],
)
P.part(
    "jack_control",
    "CONTROL, 3.5 mm jack",
    "socket",
    dict(dia=r(8.04, "ring", 0.05), protrude=est(0.5, "nearly flush black ring in BA", 0.4)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=r(3.4, "hole", 0.05), funnel_dia=photo(4.6, "BA", "bevel round the hole", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [1.7, -6.0],
                    [3.85, -6.0],
                    [3.85, 0.0],
                    [4.02, 0.0],
                    [4.02, 0.3],
                    [3.8, 0.5],
                    [2.6, 0.5],
                    [2.3, 0.35],
                    [1.7, -0.5],
                    [1.7, -6.0],
                ],
                colour="#111112",
            ),
            dict(cyl=[3.4, 0.2], at=[0, 0, -6.0], colour="#020202"),
        ],
        base="wall",
        c="drw",
        src="REAR_D+BA",
        tol=0.3,
    ),
    material="black plastic",
    colour="#111112",
    finish="satin, soft light on the funnel",
    standard="jack-3-5",
    refs=[("REAR_D", "rings"), ("BA", SEEN), ("REN_R", "from the side"), ("BA80", "the same socket")],
    build=["Revolve the ring with its funnel."],
)
P.part(
    "xlr_male",
    "XLR socket, male, sunk",
    "socket",
    dict(dia=r(24.36, "flange", 0.1), protrude=est(1.0, "flange with two steps, hardly out of the wall in BA", 0.6)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        step_dia=r(23.74, "inner edge of the flange's rim", 0.1),
        mouth_dia=r(20.8, "mouth of the sunk part", 0.2),
        cup_dia=r(16.9, "cup", 0.15),
        cup_edge_deep=photo(
            5.4, "BA", "the edge of the cup lies this deep: it stands 1.5 higher than its mouth in the photo from above", 1.0
        ),
        pin_dia=r(2.33, "pins", 0.1),
        pin_circle_r=r(4.0, "pins from the middle", 0.05),
        pin_tip_deep=photo(6.9, "BA", "ends of the pins under the wall's surface, from their shift in the photo", 1.0),
        cup_deep=est(16, "usual depth of a chassis plug", 3),
        guide_w=r(5.5, "guide slot at the left, z 20 to 25.5", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [8.45, -16.0],
                    [10.6, -16.0],
                    [10.7, 0.0],
                    [12.18, 0.0],
                    [12.18, 0.75],
                    [11.87, 1.0],
                    [10.65, 1.0],
                    [10.4, 0.7],
                    [10.0, -5.0],
                    [9.7, -5.4],
                    [8.65, -5.4],
                    [8.45, -5.7],
                    [8.45, -16.0],
                ],
                colour="#151516",
            ),
            dict(box=[2.4, 5.5, 3.0], at=[-10.6, 0, 0.2], cut=True),
            dict(cyl=[16.9, 0.4], at=[0, 0, -16.0], colour="#070708"),
        ]
        + [
            dict(
                rz=[[0, -15.8], [1.165, -15.8], [1.165, -7.6], [0.8, -7.05], [0, -6.9]],
                at=[x, y, 0],
                colour="#d8d3cf",
                metal=True,
            )
            for x, y in ((0, -4.0), (0, 4.0), (4.0, 0))
        ],
        base="wall",
        c="drw",
        src="REAR_D+BA",
        tol=0.5,
    ),
    material="black plastic shell, silver-plated pins",
    colour="#151516",
    finish="satin",
    detail=[
        "Pins at the top, right and bottom; a guide slot at the left.",
        "The round mouth narrows to the cup 5 mm behind the wall: its lower half is lit in the photo.",
    ],
    standard="xlr-male",
    refs=[("REAR_D", "rings, pins, guide slot"), ("BA", "depth, look"), ("REN_R", "from the side"), ("BA80", "the same sockets")],
    build=["Revolve the flange with the sunk mouth and the cup.", "Three pins with round ends deep in the cup."],
)
ROCK = [
    (280.3, 0.9),
    (281.0, 1.87),
    (282.0, 2.93),
    (283.0, 4.06),
    (283.5, 4.61),
    (284.0, 5.12),
    (284.5, 5.13),
    (285.0, 4.86),
    (286.0, 4.13),
    (287.0, 3.5),
    (288.0, 2.92),
    (290.0, 2.16),
    (292.0, 1.56),
    (294.0, 0.95),
    (295.6, 0.7),
]  # the same rocker as on the RMX-60, read in its top view; it lies on the line of this drawing
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(
        w=r(20.8, "frame", 0.3),
        hgt=r(14.8, "frame", 0.3),
        protrude=t(6.25, "ridge 5.15 behind the edge of the plate, the wall stands 1.1 in front of it", 0.3),
    ),
    look=dict(type="switch", style="rocker", cap_color="#161617"),
    dims=dict(
        frame_h=t(2.05, "frame above the wall", 0.3),
        rocker_w=r(15.5, "opening of the frame", 0.15),
        rocker_h=r(10.9, "opening of the frame", 0.15),
        dot_dia=photo(1.75, "BA", "white dot", 0.15),
        dot_right=r(1.95, "white dot, right of the middle", 0.3),
        ridge_x=t(3.8, "ridge, right of the middle seen from behind", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[20.8, 14.8, 2.05], r=0.6, bevel=0.35, colour="#19191a"),
            dict(box=[15.5, 10.9, 6.0], at=[0, 0, 0.4], cut=True),
            dict(box=[15.4, 10.8, 0.1], at=[0, 0, 0.4], colour="#040404"),
            dict(pts=pts_of([(287.945 - x, h + 1.1) for x, h in ROCK] + [(-7.6, 0.5), (7.6, 0.5)]), d=10.6, colour="#1b1b1d"),
            dict(cyl=[1.75, 0.08], at=[1.95, 0, 5.42], axis=[-0.57, 0, 0.82], colour="#f0eff2"),
        ],
        base="wall",
        c="drw",
        src="REAR_D+TOP80",
        tol=0.3,
    ),
    material="black plastic",
    colour="#19191a",
    finish="fine texture, soft light on the ridge",
    detail=["The high ridge at the right belongs to the place shown in all photos."],
    motion=dict(kind="rocker", axis="z", range_deg=est(16, "usual rocker", 6)),
    standard="rocker-switch",
    refs=[
        ("REAR_D", "frame, opening, dot"),
        ("TOP80", "outline of the rocker from above"),
        ("BA", SEEN),
        ("BA80", "the same switch"),
    ],
    build=["Frame, opening, rocker with its ridge, white dot on the long slope."],
)
CUP = [
    [-12.3, -3.4],
    [-8.1, -8.2],
    [8.1, -8.2],
    [12.3, -3.4],
    [12.3, 5.9],
    [11.5, 7.6],
    [10.0, 8.2],
    [-10.0, 8.2],
    [-11.5, 7.6],
    [-12.3, 5.9],
]
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(
        w=r(31.0, "outer body", 0.2),
        hgt=r(22.8, "outer body", 0.2),
        protrude=t(1.8, "0.7 behind the edge of the plate, the wall stands 1.1 in front of it", 0.3),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        corner_r=r(4.4, "outer corners", 0.5),
        inner_w=r(24.6, "opening", 0.2),
        inner_h=r(16.4, "opening", 0.2),
        cut_w=r(4.2, "two upper corners cut, across", 0.3),
        cut_h=r(4.8, "two upper corners cut, down", 0.3),
        pin_w=r(2.1, "pin", 0.1),
        pin_h=r(4.1, "pin", 0.15),
        pin_pitch=r(14.1, "outer pins", 0.1),
        earth_offset=r(4.0, "middle pin above the others", 0.15),
        pin_tip_deep=photo(4.1, "BA", "ends of the pins under the wall's surface, from their shift in the photo", 1.5),
        recess=est(16, "usual depth of a C14 inlet", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[27.6, 19.4, 17.0], r=3.0, at=[0, 0, -17.0], colour="#1c1b20"),
            dict(box=[31.0, 22.8, 1.8], r=4.4, bevel=0.4, colour="#242329"),
            dict(xy=CUP, h=30.0, at=[0, 0, -15.0], cut=True),
            dict(xy=CUP, h=0.2, at=[0, 0, -15.0], colour="#060709"),
        ]
        + [
            dict(box=[2.1, 4.1, 10.9], at=[x, y, -15.0], r=0.3, bevel=0.4, colour="#cfc8c3", metal=True)
            for x, y in ((-0.1, -2.0), (-7.1, 2.0), (7.0, 2.0))
        ],
        base="wall",
        c="drw",
        src="REAR_D+BA",
        tol=0.3,
    ),
    material="black plastic, metal pins",
    colour="#242329",
    finish="satin, slightly violet dark grey in light",
    standard="iec-c14",
    refs=[("REAR_D", "outline, opening, pins"), ("BA", SEEN), ("BA80", "the same inlet"), ("TOP80", "height above the wall")],
    build=["Body with 4.4 mm corners, deep opening with two cut corners at the top, three flat pins."],
)
MOUTH = [[-4.35, -1.6], [-2.45, -4.05], [2.45, -4.05], [4.35, -1.6], [4.35, 4.05], [-4.35, 4.05]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r(11.9, "shell", 0.3), hgt=r(10.8, "shell", 0.3), protrude=est(0.4, "the shell stands just out of the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=r(8.7, "opening", 0.3),
        opening_h=r(8.1, "opening", 0.3),
        tongue_w=r(5.6, "tongue", 0.3),
        tongue_h=r(3.1, "tongue", 0.3),
        tongue_deep=est(1.0, "face of the tongue behind the rim", 0.7),
        recess=est(9, "usual depth", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[11.9, 10.8, 10.4], r=0.4, at=[0, 0, -10.0], colour="#cfc7c4", metal=True),
            dict(xy=MOUTH, h=20.0, at=[0, 0, -9.0], cut=True),
            dict(
                xy=MOUTH,
                holes=[[[round(0.93 * a, 2), round(0.92 * b, 2)] for a, b in MOUTH]],
                h=8.3,
                at=[0, 0, -9.0],
                colour="#c8482f",
            ),
            dict(xy=MOUTH, h=0.3, at=[0, 0, -9.0], colour="#7c2419"),
            dict(box=[5.6, 3.1, 8.2], at=[-0.1, 0.4, -8.8], bevel=0.3, colour="#dd7a66"),
        ],
        base="wall",
        c="drw",
        src="REAR_D+BA",
        tol=0.4,
    ),
    material="nickel-plated shell, orange-red translucent plastic inside",
    colour="#cfc7c4",
    finish="bright shell, glossy red inside",
    standard="usb-b-receptacle",
    refs=[
        ("REAR_D", "shell, opening, tongue"),
        ("USBPIC", "close, colours"),
        ("BA", "colours: shell silver, inside orange-red"),
        ("REN_R", SEEN),
    ],
    build=["Shell, opening with two cut corners at the top, orange-red lining, tongue."],
)
P.part(
    "usb_a",
    "USB type A socket of the hub",
    "socket",
    dict(
        w=photo(13.6, "BA", "shell with its bent lips", 0.3),
        hgt=photo(5.7, "BA", "shell with its bent lips", 0.3),
        protrude=est(0.6, "bright lips stand just out of the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        opening_w=est(12.5, "standard type A opening", 0.2),
        opening_h=est(5.12, "standard type A opening", 0.2),
        tongue_h=est(1.84, "standard tongue", 0.2),
        tongue_w=est(11.1, "standard tongue", 0.2),
        recess=est(9, "usual depth", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[13.2, 5.4, 9.4], r=0.3, at=[0, 0, -9.0], colour="#b7b1ae", metal=True),
            dict(box=[13.6, 5.7, 0.3], r=0.4, at=[0, 0, 0.3], colour="#d9d4d0", metal=True),
            dict(box=[12.5, 5.12, 20.0], r=0.2, at=[0, 0, -8.6], cut=True),
            dict(box=[12.5, 5.12, 0.2], at=[0, 0, -8.6], colour="#050506"),
            dict(box=[11.1, 1.84, 8.3], at=[0, -0.95, -8.4], colour="#17171a"),
        ]
        + [dict(box=[1.0, 0.08, 6.0], at=[x, 0.02, -7.0], colour="#c9a15a", metal=True) for x in (-3.5, -1.0, 1.0, 3.5)]
        + [dict(box=[1.5, 0.5, 2.0], at=[x, 2.2, -3.0], colour="#a59c98", metal=True) for x in (-3.0, 3.0)],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.4,
    ),
    material="nickel-plated shell, black plastic tongue, gold contacts",
    colour="#b7b1ae",
    finish="bright lips, dark inside",
    standard="usb-a-receptacle",
    refs=[("BA", "lips, tongue, contacts"), ("USBPIC", "close"), ("REAR_D", "place and size"), ("REN_R", SEEN)],
    build=["Thin shell with bent lips, black tongue in the upper half with four gold contacts, two springs at the bottom."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(
        w=photo(2.95, "BA", "slot", 0.15),
        hgt=photo(7.2, "BA", "slot", 0.2),
        recess=est(3.5, "the slot goes through the sheet; dark behind", 1.5),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        corner_r=r(0.7, "corner", 0.3),
        lower_than_drawing=photo(2.6, "BA", "the drawing shows the slot higher: z 43.0 to 50.2", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[5.0, 9.0, 0.3], at=[0, 0, -3.5], colour="#020202")],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.3,
    ),
    material="opening in the rear wall",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("BA", "place and size"), ("REAR_D", "size, corner"), ("BA80", "the same slot")],
    build=["Cut the slot; a dark plate stands behind it."],
)
WS = [("REAR_D", "place and size"), ("BA", SEEN), ("BA80", "the same screws")]
screw(
    "screw_wall",
    "Screw of the sockets in the rear wall",
    r(5.7, "head", 0.15),
    t(1.85, "0.6 to 0.9 behind the edge of the plate, the wall stands 1.1 in front of it", 0.3),
    "#161617",
    "black, glossy edges",
    WS + [("TOP80", "height")],
    ("drw", "REAR_D+BA"),
    rz=[[0, 0], [2.85, 0], [2.85, 0.7], [2.5, 1.35], [1.7, 1.72], [0, 1.85]],
)
screw(
    "screw_usb",
    "Small screw over the USB socket",
    photo(3.6, "BA", "head", 0.3),
    est(1.2, "as the other rear screws, smaller head", 0.5),
    "#161617",
    "black",
    [("BA", SEEN), ("REAR_D", "place"), ("USBPIC", "close")],
    ("photo", "BA+REAR_D"),
    0.3,
)
screw(
    "screw_bottom",
    "Screw under the case",
    f(6.3, "head", 0.1),
    f(1.9, "head below the case", 0.1),
    "#19191a",
    "black",
    [("FRONT_D", "outline"), ("WALL80", "outline at double resolution"), ("REAR_D", "outline")],
    ("drw", "FRONT_D+REAR_D"),
    detail=["Two heads are drawn below the case at the right half; other screws of the bottom are not known."],
    rz=[[0, 0], [3.15, 0], [3.15, 1.0], [2.9, 1.6], [2.2, 1.9], [0, 1.9]],
)
TEETH = [
    dict(
        box=[1.35, 1.5, 0.5],
        at=[round(3.5 * math.sin(math.radians(a)), 3), round(-3.5 * math.cos(math.radians(a)), 3), 0.1],
        turn=a,
        colour="#d9d2cd",
        metal=True,
        r=0.3,
    )
    for a in range(0, 360, 40)
]
screw(
    "screw_earth",
    "Earth screw with toothed washer",
    r(5.9, "head", 0.2),
    t(2.3, "1.2 behind the edge of the plate, the wall stands 1.1 in front of it", 0.3),
    "#1a1a1b",
    "black head on a bright washer",
    [("REAR_D", "head and teeth"), ("BA", SEEN), ("BA80", "the same screw")],
    ("drw", "REAR_D+BA"),
    extra=TEETH,
    dims=dict(washer_dia=r(8.45, "tips of the teeth", 0.2), teeth=9),
    detail=["Bright toothed washer, nine teeth, under a black screw."],
    rz=[[0, 0.3], [2.95, 0.3], [2.95, 1.1], [2.6, 1.75], [1.8, 2.15], [0, 2.3]],
)

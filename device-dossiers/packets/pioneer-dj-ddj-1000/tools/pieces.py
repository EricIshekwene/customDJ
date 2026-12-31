# ---- 3. pieces: what each physical piece is -----------------------------------------------------------------------------------
# heights in every profile count from the level the piece stands on; 0 = top face unless the note says otherwise
W2, D2 = 354.0, 176.64
R22 = [
    [round(0.3 + 2.2 - 2.2 * math.cos(math.radians(a)), 2), round(HF - 2.2 + 2.2 * math.sin(math.radians(a)), 2)]
    for a in range(0, 91, 15)
]  # rounded top edge
END = [[0.0, 21.86], [1.14, 19.79], [22.68, 3.72], [25.17, 2.76], [28.81, 2.23]]  # left lower corner, from the front drawing
LEFTHALF = END[::-1] + R22
OUT = [[round(x - W2, 2), z] for x, z in LEFTHALF] + [
    [round(W2 - x, 2), z] for x, z in LEFTHALF[::-1]
]  # whole front outline of the case, closed by its flat bottom
UPPER = [q for q in OUT if q[1] >= 21.8]
LOWER = [
    [round(s * (W2 - x), 2), z]
    for s, L in ((-1, END[::-1] + [[0.0, 21.8]]), (1, [[0.0, 21.8]] + END))
    for x, z in L
    if z != 21.86
]  # without the turning point just above the seam: it would fold the outline back on itself

P.part(
    "upper_case",
    "Upper case",
    "chassis",
    dict(w=W, d=D, h=H - 2.23),
    dims=dict(
        top_edge_r=fr(2.2, "corner of the outline"),
        kink_above_desk=fr(21.86, "where the ends start to slope"),
        end_slope_run=fr(28.81, "outline"),
        end_slope_deg=fr(36.7, "from (1.14, 19.79) to (22.68, 3.72)", 0.5),
        wall_strip_d=est(
            3.5,
            "the seam between the two cases runs this far in from the front and rear edge on the straight right end photo",
            0.6,
        ),
        plate_pocket_depth=est(1.0, "the face plates are thin sheets let into the case", 0.6),
        panel_step_top=fr(5.0, "line of the wall panel below the top face"),
        panel_step_ends=fr(5.18, "line of the wall panel"),
        panel_step_bottom=fr(5.0, "line of the wall panel above the case edge"),
        panel_step_w=fr(1.5, "double line of the wall panel"),
    ),
    profile=dict(
        kind="solids",
        base="desk level",
        c="drw",
        src="M11",
        tol=0.3,
        solids=[
            dict(pts=UPPER, d=353.28),
            dict(pts=OUT, d=3.5, at=[0, 174.89, 0]),
            dict(pts=OUT, d=3.5, at=[0, -174.89, 0]),
            dict(box=[701.2, 346.4, 6.0], r=1.0, at=[0, 0.16, round(HF - 1.0, 2)], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1b",
    finish="fine matt texture",
    maker_part="DNK6746",
    detail=[
        "Both ends stand upright from the top face down to 21.9 mm above the desk; from there the bottom case slopes in at 37 degrees.",
        "Front and rear wall carry a sunk panel (front_sheet, rear_sheet) with a 1.5 mm wide sloped step round it that follows the outline 5 mm in from the edge.",
        "A 1 mm wide grey rib of the case shows between the deck plates and the mixer plate (x 244.5 to 245.5 and the same on the right), with a dark gap on both sides.",
    ],
    refs=[
        ("M11", "front outline"),
        ("OWRIGHT", "right end: seam to the bottom case, rounded top edge"),
        ("OWFRONT", "front wall with its sunk panel"),
        ("SM8", "No.4, the upper case on its own"),
    ],
    build=[
        "Extrude the front outline.",
        "Round the top edge 2.2 mm.",
        "Sink the wall panels front and rear.",
        "Cut the pocket for the three face plates; leave the two grey ribs between them.",
        "Cut one opening for every control from assembly.json.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
# The underside is the one of the DDJ-1000SRT: the same bottom case (DNK6747), feet (DEC3534) and screws, read there on a straight photo.
SAME = "read on the DDJ-1000SRT, which has the same bottom case (maker part DNK6747)"
SCREWS = (
    (667.3, 343.2),
    (667.0, 233.5),
    (668.3, 119.9),
    (659.9, 9.5),
    (584.6, 341.8),
    (584.6, 277.7),
    (467.2, 321.1),
    (464.3, 274.6),
    (467.1, 115.2),
    (456.6, 17.4),
    (242.0, 321.1),
    (250.3, 247.3),
    (242.1, 115.4),
    (244.4, 16.5),
    (124.4, 341.6),
    (124.4, 277.5),
    (59.0, 255.8),
    (52.0, 342.8),
    (41.1, 119.9),
    (59.5, 9.6),
)
FEET = ((64.9, 42.9, 0.0), (644.0, 42.9, 0.0), (64.9, 309.7, 0.0), (644.0, 309.7, 0.0), (354.1, 176.4, 1.0))
GRIPXY = [
    (-354.5, -52.45),
    (-320.0, -44.5),
    (-317.5, -43.6),
    (-316.2, -41.8),
    (-316.0, -39.5),
    (-316.0, 39.5),
    (-316.2, 41.8),
    (-317.5, 43.6),
    (-320.0, 44.5),
    (-354.5, 52.45),
]
P.part(
    "bottom_case",
    "Bottom case",
    "chassis",
    dict(w=W - 0.0, d=D - 7.0, h=fr(19.6, "from the case edge to the seam")),
    dims=dict(
        seam_above_desk=fr(21.8, "seam on both ends"),
        grip_w_outside=photo(104.9, "SRTBOTTOM", "opening of the finger grip in the slope, front to rear; " + SAME, 1.5),
        grip_w_inside=photo(88.0, "SRTBOTTOM", "grip at its inner end; " + SAME, 3.0),
        grip_inner_end_x=photo(38.0, "SRTBOTTOM", "inner end of the grip from the end of the unit; " + SAME, 1.5),
        grip_ceiling_above_desk=est(14.7, "upper edge of the grip on the straight end photos; " + SAME, 0.8),
        grip_rib_pitch=photo(4.5, "SRTBOTTOM", "three thin ribs in the grip; " + SAME, 0.6),
        screw_hole_dia=photo(8.6, "SRTBOTTOM", "20 round holes; " + SAME, 0.7),
        screw_hole_depth=est(10.0, "the screws sit deep in the holes; " + SAME, 4.0),
        foot_pocket_w=photo(40.8, "SRTBOTTOM", "pocket round each foot; " + SAME, 0.7),
        foot_pocket_d=photo(20.8, "SRTBOTTOM", "pocket round each foot; " + SAME, 0.7),
    ),
    profile=dict(
        kind="solids",
        base="desk level",
        c="drw",
        src="M11",
        tol=0.3,
        solids=[
            dict(pts=LOWER, d=346.28),
            *[
                dict(xy=[[s * x, y] for x, y in (GRIPXY if s > 0 else GRIPXY[::-1])], h=15.7, at=[0, 0, -1.0], cut=True)
                for s in (1, -1)
            ],
            *[dict(cyl=[8.6, 11.0], at=[round(x - W2, 2), round(y - D2, 2), 1.0], cut=True) for x, y in SCREWS],
            *[
                dict(box=[40.8, 20.8, round(1.4 + z, 2)], r=1.9, at=[round(x - W2, 2), round(y - D2, 2), 1.0], cut=True)
                for x, y, z in FEET
            ],
            *[dict(box=[0.8, 76.0, 0.8], r=0.3, at=[s * (W2 - x), 0, 13.95]) for s in (1, -1) for x in (17.0, 21.5, 26.0)],
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="fine matt texture",
    maker_part="DNK6747",
    detail=[
        "It is seen from both ends as the sloped lower part, let in between the front and the rear wall of the upper case.",
        "Each slope has a finger grip in the middle with a flat ceiling and three thin ribs.",
        "Underside: flat, 20 round screw holes, five pockets with oblong feet, the rating label at the rear near the right-hand side of the player. No vents.",
    ],
    refs=[
        ("OWRIGHT", "right end: sloped part and grip"),
        ("SM3", "No.9, the bottom case from below with 20 screws and 5 feet"),
        ("OWANGLE", "right end at an angle"),
        ("SRTBOTTOM", "whole underside of the sister unit with the same bottom case: holes, feet, grips, label"),
    ],
    build=[
        "Extrude the lower outline between the two walls.",
        "Cut the grips, the 20 screw holes and the five foot pockets.",
        "Add the five feet, the screws and the label.",
    ],
    unknown=["depth of the screw holes"],
)
P.part(
    "deck_plate_left",
    "Face plate of the left deck",
    "plate",
    dict(
        w=pl(240.3, "x 3.4 to 243.7", "M5"),
        d=pl(346.4, "y 3.6 to 350", "M5"),
        h=est(1.0, "thin plate; its thickness is not visible anywhere", 0.5),
    ),
    dims=dict(
        x0=pl(3.4, "edge", "M5"),
        x1=pl(243.7, "edge", "M5"),
        y0=pl(3.6, "edge", "M5"),
        y1=pl(350.0, "edge", "M5"),
        corner_r=top(1.0, "corner of the plate", 0.3),
        gap_to_case=top(0.95, "dark gap round the plate", 0.2),
    ),
    look=dict(type="plate"),
    material="plate with a brushed black face (metal, or plastic with a brushed film: not known)",
    colour="#222223",
    finish="black, fine hairlines from left to right, satin; white and grey print on the surface",
    maker_part="DAH3190",
    detail=[
        "Its surface is level with the mixer sheet and the right deck plate.",
        "The round dishes round LOOP, DECK SELECT, browse dial and jog have the colour of this plate on the white and orange edition: they belong to it.",
    ],
    refs=[
        ("M5", "outline and every opening"),
        ("TOP", "brushed face, gaps"),
        ("SM8", "No.5, 6 and 8, the three plates"),
        ("OWTOP", "the same plate in white, real photo"),
    ],
    build=[
        "Flat plate with a brushed normal map along x.",
        "Cut one opening for every control of the left deck from assembly.json.",
        "Print on top from the printing list.",
    ],
    unknown=["metal or plastic", "thickness"],
)
P.part(
    "deck_plate_right",
    "Face plate of the right deck",
    "plate",
    dict(
        w=pl(240.0, "x 464.6 to 704.6", "M5"),
        d=pl(346.4, "y 3.6 to 350", "M5"),
        h=est(1.0, "thin plate; its thickness is not visible anywhere", 0.5),
    ),
    dims=dict(
        x0=pl(464.6, "edge", "M5"),
        x1=pl(704.6, "edge", "M5"),
        y0=pl(3.6, "edge", "M5"),
        y1=pl(350.0, "edge", "M5"),
        corner_r=top(1.0, "corner of the plate", 0.3),
        gap_to_case=top(0.95, "dark gap round the plate", 0.2),
    ),
    look=dict(type="plate"),
    material="plate with a brushed black face (metal, or plastic with a brushed film: not known)",
    colour="#222223",
    finish="black, fine hairlines from left to right, satin; white and grey print on the surface",
    maker_part="DAH3191",
    detail=[
        "Every opening lies 460.93 mm to the right of the same opening of the left deck.",
        "Other print than on the left: DECK SELECT 2 / 4, no WAKE UP field, partner logo zone over QUANTIZE and SLIP.",
    ],
    refs=[
        ("M5", "outline and every opening"),
        ("TOP", "brushed face, gaps"),
        ("SM8", "No.5, 6 and 8, the three plates"),
        ("OWTOP", "the same plate in orange, real photo"),
    ],
    build=["Copy of the left plate with its own print."],
    unknown=["metal or plastic", "thickness"],
)
P.part(
    "mixer_sheet",
    "Mixer sheet: the printed underside",
    "plate",
    dict(
        w=pl(214.7, "x 246.8 to 461.5", "M5"),
        d=pl(346.4, "y 3.6 to 350", "M5"),
        h=est(1.0, "black carrier behind the print; its thickness is not visible", 0.5),
    ),
    dims=dict(
        x0=pl(246.8, "edge", "M5"),
        x1=pl(461.5, "edge", "M5"),
        y0=pl(3.6, "edge", "M5"),
        y1=pl(350.0, "edge", "M5"),
        corner_r=top(1.0, "corner of the sheet", 0.3),
        print_under_surface=photo(
            1.0,
            "HERO",
            "height of 290 printed letters, dots and lines of the mixer against the deck print, both solved maker pictures together: -1.00 mm",
            0.05,
        ),
        print_seems_under_surface=photo(
            0.63,
            "OWANGLE",
            "the same in the real photos: 0.63 mm, which is what 1.0 mm of clear plastic looks like (1.0 / 1.49 = 0.67)",
            0.08,
        ),
    ),
    look=dict(type="plate"),
    material="the black and white print on the underside of the clear sheet (mixer_glass is the clear body of the same piece)",
    colour="#0a0a0b",
    finish="deep black, white print",
    maker_part="DAH3186",
    detail=[
        "The mixer is ONE clear gloss sheet, printed on its underside. In Blender it takes two bodies: this black plane with the artwork, its top 1.0 mm under the panel surface, and mixer_glass on it.",
        "All print between x 246.8 and 461.5, the level meters and the MIC lamp lie in this plane. The printing list says it with under_surface_mm = 1.0.",
    ],
    refs=[
        ("M5", "outline and every opening"),
        ("TOP", "gloss mixer, light edge line"),
        ("SM8", "No.5, 6 and 8, the three plates"),
        ("HERO", "depth of the print, solved camera"),
        ("OWANGLE", "the same depth on a real photo"),
    ],
    build=[
        "Black plane with the artwork at z 51.92.",
        "mixer_glass over it with IOR 1.49; in a render without refraction put the artwork at z 52.25.",
    ],
)
P.part(
    "mixer_glass",
    "Mixer sheet: the clear body",
    "panel",
    dict(
        w=pl(214.7, "x 246.8 to 461.5", "M5"),
        d=pl(346.4, "y 3.6 to 350", "M5"),
        h=photo(1.0, "HERO", "distance from the surface to the print, both solved maker pictures", 0.1),
    ),
    dims=dict(
        edge_chamfer=top(0.43, "light line on the right and lower edge of every opening", 0.1),
        outer_chamfer=top(0.5, "light line along the left and rear edge of the sheet", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="1.0 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.1,
        solids=[
            dict(
                xy=[[-107.35, -173.2], [107.35, -173.2], [107.35, 173.2], [-107.35, 173.2]],
                h=1.0,
                holes=[],
                alpha=0.05,
                colour="#ffffff",
            )
        ],
    ),
    look=dict(type="panel"),
    material="clear plastic (acrylic or polycarbonate, est)",
    colour="clear",
    finish="polished gloss, the knobs mirror in it",
    maker_part="DAH3186",
    detail=[
        "Clear body of the mixer sheet, 1.0 mm thick, surface level with the deck plates.",
        "Every opening has a polished chamfer of 0.4 mm that shows as a fine light line on its right and lower side.",
    ],
    refs=[
        ("TOP", "light lines along edges and openings"),
        ("HERO", "knobs mirrored in the surface, light edge lines"),
        ("OWANGLE", "real photo"),
        ("SM8", "No.5, 6 and 8"),
    ],
    build=["Same outline and openings as mixer_sheet, 1.0 mm thick, on top of it.", "0.4 mm chamfer on every edge."],
)
P.part(
    "front_sheet",
    "Front face sheet",
    "panel",
    dict(
        w=fr(694.6, "inner line of the wall panel"),
        hgt=fr(37.7, "inner line of the wall panel"),
        protrude=est(0.3, "thin sheet on the floor of the sunk panel", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="floor of the sunk wall panel",
        c="drw",
        src="M11",
        tol=0.3,
        solids=[dict(box=[694.6, 37.7, 0.3], r=2.0)],
    ),
    look=dict(type="label"),
    material="plastic sheet (est)",
    colour="#121213",
    finish="satin black",
    maker_part="DEC3763",
    detail=["Lower corners cut off along the slope of the case."],
    refs=[("M11", "outline of the sunk panel"), ("OWFRONT", "the sheet in orange and white"), ("SM8", "No.32")],
    build=["Flat sheet that fills the sunk panel, lower corners cut at 37 degrees."],
)
P.part(
    "rear_sheet",
    "Rear face sheet",
    "panel",
    dict(
        w=drw(695.0, "M10", "line round the panel"),
        hgt=drw(37.2, "M10", "line round the panel"),
        protrude=est(0.3, "thin sheet on the floor of the sunk panel", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="floor of the sunk wall panel",
        c="drw",
        src="M10",
        tol=0.3,
        solids=[dict(box=[695.0, 37.2, 0.3], r=2.0)],
    ),
    look=dict(type="label"),
    material="plastic sheet (est)",
    colour="#121213",
    finish="satin black with white print",
    maker_part="DEC3800",
    refs=[("M10", "outline, every hole and all printing"), ("OWREAR", "the sheet, real photo"), ("SM8", "No.33")],
    build=["Flat sheet that fills the sunk panel; holes for every socket."],
)
P.part(
    "foot",
    "Foot pad",
    "foot",
    dict(
        w=fr(40.0, "width of the outer feet"),
        d=photo(20.0, "SRTBOTTOM", "short side, front to rear; same foot as on the DDJ-1000SRT (maker part DEC3534)", 0.5),
        h=est(3.0, "1.9 stand out of the case, the rest sits in its pocket", 0.6),
        corner_r=photo(1.5, "SRTBOTTOM", "corners; same foot as on the DDJ-1000SRT", 0.5),
    ),
    dims=dict(stands_out=fr(1.93, "corner feet, desk to the bottom plate", 0.3)),
    look=dict(type="foot"),
    material="rubber or felt sheet (est)",
    colour="#0d0d0d",
    finish="matt",
    maker_part="DEC3534",
    detail=["Five: one near each corner and one in the middle, which ends 1 mm above the desk."],
    refs=[
        ("M11", "outer feet 40 mm wide"),
        ("REAR", "feet from behind"),
        ("SM3", "No.11, five flat sheets under the bottom case"),
        ("SRTBOTTOM", "five oblong feet of the same part number"),
    ],
    build=["Flat oblong pad with small round corners in its pocket."],
)
P.part(
    "bottom_screw",
    "Screw of the bottom case",
    "screw",
    dict(dia=est(5.5, "usual head of a 3 mm tapping screw (BPZ30P120FTB)", 0.6), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel, black",
    colour="#151516",
    finish="black",
    maker_part="BPZ30P120FTB (18), BBZ30P080FTB (2)",
    refs=[
        ("SM3", "No.35, 18 screws, and No.33, 2 screws, into the bottom case"),
        ("M11", "case above it"),
        ("SRTBOTTOM", "screws deep in their holes"),
    ],
    build=["Pan head with a cross recess at the ground of its hole."],
    unknown=["real head size"],
)
LABEL = "outer edge on the DDJ-1000SRT; the photos of this unit show a label of the same kind"
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=est(134.0, LABEL, 5.0), d=est(68.6, LABEL, 5.0), h=est(0.1, "sticker", 0.05)),
    profile=dict(
        kind="solids",
        base="underside of the bottom case",
        c="est",
        src="SRTBOTTOM",
        tol=5.0,
        solids=[dict(box=[134.0, 68.6, 0.1], r=1.0)],
    ),
    look=dict(type="label"),
    material="printed foil",
    colour="#0b0b0c",
    finish="satin black with small white print",
    refs=[("SRTBOTTOM", "place and size of the label on the sister unit")],
    detail=["Model name, DC 12 V, maker's address and approval signs in small white letters; leave them as a blank zone."],
    build=["Thin black sticker, blank."],
)

# -- jog ------------------------------------------------------------------------------------------------------------------
RIM = [
    [88.0, 0.0],
    [101.9, 0.0],
    [98.28, 3.33],
    [95.08, 6.40],
    [93.03, 8.46],
    [89.02, 12.73],
    [86.9, 15.0],
    [70.0, 15.0],
    [70.0, 13.0],
    [88.0, 0.0],
]
P.part(
    "jog_ring",
    "Ring round the jog",
    "ring",
    dict(dia=pl(218.05, "outer circle"), h=est(0.3, "it lies about flush with the plate", 0.3)),
    dims=dict(opening_dia=pl(218.05, "outer circle"), inner_dia=pl(205.76, "inner circle"), edge_dia=pl(207.96, "second circle")),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="est",
        src="M6",
        tol=1.0,
        solids=[dict(rz=[[102.9, 0.0], [109.0, 0.0], [109.0, 2.2], [108.3, 2.3], [104.0, 0.9], [102.9, 0.6], [102.9, 0.0]])],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss black, dished toward the jog",
    refs=[
        ("M6", "three circles round the jog"),
        ("TOP", "black ring with a soft light on its slope"),
        ("JOGSIDE", "ring at an angle"),
    ],
    build=["Ring with a slope that falls toward the jog."],
    unknown=["depth of the slope"],
)
P.part(
    "jog_rim",
    "Jog wheel, rim with finger dents",
    "jog",
    dict(
        dia=fr(203.8, "outline at the panel"),
        top_dia=fr(173.8, "outline at the plate"),
        h=fr(15.0, "outline"),
        recess_dia=pl(218.05, "outer circle of the ring"),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped display_centre",
        top_finish="satin",
        top_color="#141415",
        rim_color="#1c1c1d",
        hub_color="#050505",
        scallops=24,
        scallop_len_mm=16.8,
        display_dia=80.08,
    ),
    dims=dict(
        dent_count=pl(24, "dents counted, every 15 degrees", tol=0),
        dent_w=pl(16.77, "across, seen from above"),
        dent_d=pl(12.56, "along the radius, seen from above"),
        dent_centre_radius=pl(94.7, "centre of the dents", tol=0.3),
        dent_depth=est(2.2, "shading of the dents", 0.8),
        bump_rows=pl(3, "small raised dots between two dents", tol=0),
        bump_dia=top(2.6, "small dots", 0.3),
        bump_h=est(0.5, "small raised dots", 0.3),
        bump_heights_low=fr(2.1, "row of dots"),
        bump_heights_mid=fr(7.2, "row of dots"),
        bump_heights_high=fr(12.35, "row of dots"),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M11",
        tol=0.2,
        solids=[dict(rz=RIM)],
        dots=[
            dict(r=99.6, count=24, dia=2.6, top_dia=1.9, z=2.1, lean_deg=45, rise=0.5, first_deg=7.5),
            dict(r=94.3, count=24, dia=2.6, top_dia=1.9, z=7.2, lean_deg=45, rise=0.5, first_deg=7.5),
            dict(r=89.4, count=24, dia=2.6, top_dia=1.9, z=12.35, lean_deg=45, rise=0.5, first_deg=7.5),
        ],
    ),
    material="plastic",
    colour="#1c1c1d",
    finish="matt black",
    maker_part="DNK4068",
    detail=[
        "The side slopes at 45 degrees from 203.8 mm at the panel to 173.8 mm at 15 mm height.",
        "24 round finger dents, one every 15 degrees; between two dents stand three small raised dots one above the other.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("M11", "side outline with dents and dots"),
        ("M6", "24 dents from above"),
        ("JOGSIDE", "dents and dots close up"),
        ("OWFRONT", "rim from the side, real photo"),
        ("SM10", "No.13 JOG B"),
    ],
    build=["Revolve the side outline.", "Cut 24 round dents.", "Add three small dots between each pair of dents."],
    unknown=["depth of a dent"],
)
P.part(
    "jog_body",
    "Jog wheel, clear edge ring",
    "jog",
    dict(dia=fr(172.0, "edge of the plate", 0.6), h=fr(3.0, "15.0 to 18.0 above the top face")),
    dims=dict(inner_dia=top(166.1, "inner edge of the bright ring", 0.4)),
    profile=dict(
        kind="solids",
        base="15.0 above the top face",
        c="drw",
        src="M11",
        tol=0.3,
        solids=[dict(rz=[[83.05, 0.0], [85.3, 0.0], [85.17, 1.62], [84.7, 2.5], [83.7, 3.0], [83.05, 3.0], [83.05, 0.0]])],
    ),
    look=dict(type="ring"),
    material="clear plastic",
    colour="#b9bcc4",
    finish="clear, polished; looks silver from above",
    maker_part="DXA2159",
    detail=["It is the visible edge of the clear jog body: a ring 2.3 to 3 mm wide with a rounded top edge."],
    refs=[
        ("M11", "side outline above the rim"),
        ("OWFRONT", "clear lip above the rim, real photo"),
        ("JOGREAL", "clear edge ring from above"),
        ("SM10", "No.12 JOG dial A"),
    ],
    build=["Revolve the outline.", "Clear material with strong edge light."],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate",
    "jog",
    dict(dia=top(166.1, "outer edge of the grooved plate", 0.4), h=est(0.5, "thin sheet", 0.3)),
    dims=dict(
        inner_dia=photo(80.08, "TOP", "round window; the drawing on p.8 gives the same", 0.2),
        surface_above_panel=photo(
            17.5, "HERO", "height of the grooves and of the edge of the window in both solved maker pictures", 0.2
        ),
    ),
    look=dict(type="jog_plate"),
    profile=dict(
        kind="solids",
        base="17.0 above the top face",
        c="est",
        src="M11",
        tol=0.5,
        solids=[dict(rz=[[40.04, 0.0], [83.05, 0.0], [83.05, 0.5], [40.04, 0.5], [40.04, 0.0]])],
    ),
    material="plastic sheet with fine rings (est)",
    colour="#0e0e0f",
    finish="black with fine concentric grooves, fan-shaped highlights like a record",
    maker_part="DAH2679",
    detail=[
        "Its surface lies 17.5 mm above the panel, level with the display window and 0.5 mm under the top of the clear edge ring."
    ],
    refs=[
        ("TOP", "black grooved plate"),
        ("JOGREAL", "plate in coloured light"),
        ("HERO", "height"),
        ("SM10", "No.11 JOG plate"),
    ],
    build=["Flat ring.", "Fine concentric grooves about 0.5 mm apart (est) with a radial highlight."],
    unknown=["pitch of the grooves", "thickness"],
)
P.part(
    "jog_window",
    "Jog display window",
    "lens",
    dict(
        dia=photo(80.08, "TOP", "circle of the window; the drawing on p.8 gives the same", 0.2),
        h=est(
            2.7,
            "two views through the window at different angles agree for a clear disc about 2.7 mm thick with 2 mm of air under it",
            1.0,
        ),
    ),
    look=dict(type="lens"),
    material="clear plastic disc, black printed mask behind it",
    colour="#030304",
    finish="gloss",
    maker_part="DAH3189",
    dims=dict(
        screen_circle_dia=top(66.59, "edge of the visible circle", 0.4),
        mask_seems_below_surface=photo(
            3.15,
            "HERO",
            "the words of the mask (DECK, SYNC, BEAT SYNC, MASTER) sweep to 3.0 to 3.3 mm under the window surface",
            0.3,
        ),
        mask_below_surface=est(4.7, "3.15 mm seen through 2.7 mm of clear plastic", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="14.35 above the top face, where the mask seems to lie",
        c="photo",
        src="HERO",
        tol=0.4,
        solids=[
            dict(rz=[[33.3, 0.0], [40.0, 0.0], [40.0, 0.1], [33.3, 0.1], [33.3, 0.0]], colour="#050506"),
            dict(cyl=[79.9, 0.05], at=[0, 0, 3.1], alpha=0.06),
        ],
    ),
    detail=[
        "The surface is level with the jog plate, 17.5 mm above the panel.",
        "Lit words of the mask: DECK, the deck number, SYNC, BEAT SYNC and MASTER round the display.",
    ],
    refs=[("M8", "window drawing"), ("JOGREAL", "lit display"), ("SM10", "No.35 window")],
    build=[
        "Clear gloss disc level with the plate.",
        "Black mask under it with the round opening for the display and the lit words.",
    ],
    unknown=["thickness of the disc"],
)
P.part(
    "jog_display",
    "Jog display",
    "display",
    dict(
        w=pl(66.7, "side wings of the picture", "M8", 0.4),
        d=pl(50.8, "lit circle", "M8", 0.4),
        h=est(0.1, "picture seen through the window", 0.1),
    ),
    dims=dict(
        seems_below_surface=photo(4.25, "HERO", "the lit picture sweeps to 4.1 to 4.4 mm under the window surface", 0.3),
        below_surface=est(5.8, "4.25 mm seen through 2.7 mm of clear plastic", 1.0),
    ),
    look=dict(type="display", style="lcd", accent="#1e8cff"),
    material="colour LCD behind the window",
    colour="#05070c",
    finish="lit",
    maker_part="DWX4141",
    light=dict(
        colour="#ffffff", where="own generic picture: a circle 50.8 mm wide with two side wings; never the maker's screen"
    ),
    refs=[("M8", "what the display shows"), ("JOGREAL", "lit display, real photo"), ("HERO", "depth")],
    build=[
        "Emissive picture: circle and two side wings, 1.1 mm under the mask.",
        "Draw an own generic screen (needle line, time, tempo), never a copy.",
    ],
)

# -- knobs ----------------------------------------------------------------------------------------------------------------
SKIRT = [[3.0, 0.0], [3.0, 1.2], [8.0, 1.2], [8.0, 2.4]]
KN1 = SKIRT + [
    [6.9, 2.9],
    [6.79, 4.10],
    [6.66, 4.83],
    [6.50, 6.64],
    [6.36, 8.44],
    [6.24, 10.25],
    [6.12, 12.06],
    [6.02, 13.86],
    [5.93, 15.67],
    [5.4, 16.2],
]
KN2 = SKIRT + [
    [6.76, 3.0],
    [6.66, 4.14],
    [6.50, 5.22],
    [6.31, 7.58],
    [6.14, 9.93],
    [5.99, 12.29],
    [5.85, 14.65],
    [5.74, 17.01],
    [5.65, 19.38],
    [5.1, 19.9],
]
KN3 = SKIRT[:2] + [[6.9, 1.2], [6.8, 4.0], [6.40, 16.2], [6.40, 16.75], [5.45, 17.70]]


def flutes(r, z0, z1, n=12, dia=3.6, deep=0.55, first=15):
    """vertical finger flutes: n round cuts"""
    q = r + dia / 2 - deep
    return [
        dict(
            cyl=[dia, z1 - z0 + 3],
            at=[
                round(q * math.sin(math.radians(first + 360 * k / n)), 3),
                round(-q * math.cos(math.radians(first + 360 * k / n)), 3),
                z0,
            ],
            cut=True,
        )
        for k in range(n)
    ]


def knob(id, name, prof, h, body, topd, skirt, ptr, partno, count_note, refs, solids=None, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(dia=body, skirt_dia=skirt, h=h, top_dia=topd),
        look=dict(
            dict(type="knob", style="knob_pointer fluted", cap_color="#1e1e1f", body_color="#101011", ribs=12),
            **kw.pop("look", {}),
        ),
        dims=dict(
            dict(
                pointer_w=fr(2.06, "rib seen from the front"),
                pointer_len=top(7.7, "white line on the straight top picture", 0.3),
                pointer_rises_above_cap=fr(ptr, "rib above the flat top"),
                gap_under_skirt=fr(1.2, "underside of the skirt above the panel"),
            ),
            **kw.pop("dims", {}),
        ),
        profile=dict(kind="solids", base="top face", c="drw", src="M11", tol=0.2, solids=solids),
        material=kw.pop("material", "plastic"),
        colour=kw.pop("colour", "#101011"),
        finish=kw.pop("finish", "satin black, white pointer"),
        maker_part=partno,
        motion=kw.pop("motion", dict(kind="rotate", axis="z", range_deg=pl(300, "end marks at -150 and 150 degrees", "M8", 1))),
        mount="push fit on a 6 mm shaft (est)",
        refs=refs,
        detail=kw.pop("detail", []) + [count_note],
        build=kw.pop(
            "build",
            ["Revolve the side outline.", "Cut 12 shallow flutes.", "Add the white pointer rib over the top and down the side."],
        ),
        unknown=["shaft bore"],
        **kw,
    )


def pointer(h, r0, r1, w=2.06, rise=0.4, run=7.7, z0=2.6):
    """white rib: over the top from the edge inward, and down the leaning side"""
    edge = r1 + 0.35
    return [
        dict(box=[1.3, run, rise + 0.3], r=0.3, at=[0, round(-(edge - run / 2), 2), round(h - 0.3, 2)], colour="#efefef"),
        dict(
            pts=[[-w / 2 * 0.63, z0], [w / 2 * 0.63, z0], [w / 2 * 0.63, h], [-w / 2 * 0.63, h]],
            d=0.7,
            at=[0, round(-(r0 + r1) / 2 - 0.05, 2), 0],
            colour="#efefef",
        ),
    ]


knob(
    "knob_small",
    "Knob, 16 mm high (TRIM, MIC, MASTER, BOOTH, SAMPLER, HEADPHONES)",
    KN1,
    fr(16.2, "flat top"),
    fr(13.8, "body above the skirt"),
    fr(10.8, "flat top", 0.3),
    fr(16.0, "skirt"),
    0.4,
    "DAA1360",
    "13 on the unit.",
    [
        ("M11", "side outline"),
        ("M8", "plan with flutes and pointer"),
        ("OWHIGH", "knobs from the side, real photo"),
        ("SM3", "No.12"),
    ],
    [dict(rz=KN1)] + flutes(6.55, 4.83, 16.2) + pointer(16.2, 6.8, 5.7),
)
knob(
    "knob_eq",
    "Knob, 20 mm high (HI, MID, LOW)",
    KN2,
    fr(19.9, "flat top"),
    fr(13.5, "body above the skirt"),
    fr(10.2, "flat top", 0.3),
    fr(16.0, "skirt"),
    0.5,
    "DAA1361",
    "12 on the unit, 3.7 mm taller than the others.",
    [("M11", "side outline"), ("M8", "plan with flutes and pointer"), ("OWHIGH", "taller knobs, real photo"), ("SM3", "No.13")],
    [dict(rz=KN2)] + flutes(6.5, 4.14, 19.9) + pointer(19.9, 6.7, 5.4, rise=0.5),
)
knob(
    "knob_level_depth",
    "BEAT FX LEVEL/DEPTH knob",
    KN2,
    fr(19.9, "flat top"),
    fr(13.5, "body above the skirt"),
    fr(10.2, "flat top", 0.3),
    fr(16.0, "skirt"),
    0.5,
    "DAA1368",
    "One on the unit; same outline as the EQ knobs.",
    [("M11", "side outline"), ("M8", "plan"), ("SM3", "No.17")],
    [dict(rz=KN2)] + flutes(6.5, 4.14, 19.9) + pointer(19.9, 6.7, 5.4, rise=0.5),
)
knob(
    "knob_color",
    "COLOR knob",
    KN3,
    fr(17.7, "flat top"),
    fr(12.8, "body"),
    fr(10.9, "flat top"),
    fr(13.8, "widest place", 0.6),
    0.35,
    "DAA1386",
    "Four on the unit; no skirt.",
    [("M11", "side outline of the upper part"), ("M8", "plan"), ("SM3", "No.14"), ("TOP", "spun metal top")],
    [dict(rz=KN3)] + flutes(6.7, 2.0, 16.75) + pointer(17.7, 6.6, 5.6, run=7.4, z0=2.0),
    finish="black fluted body, dark spun metal top with fan highlights, white pointer",
    look=dict(style="knob_pointer fluted metal"),
    detail=["The lower part is hidden behind the faders in every elevation; its foot is taken as wide as the widest place seen."],
)
SEL = [[3.0, 0.0], [3.0, 1.2], [8.12, 1.2], [8.12, 2.34], [7.47, 3.38], [7.34, 3.70], [6.58, 18.51], [6.19, 19.46], [5.45, 19.93]]
SCOOP = [
    [2.80, 20.5],
    [2.85, 18.9],
    [2.98, 17.2],
    [3.18, 15.55],
    [3.47, 13.9],
    [3.92, 12.3],
    [4.47, 10.7],
    [5.0, 9.3],
    [5.55, 8.0],
    [6.2, 6.8],
    [6.76, 5.8],
    [7.15, 5.3],
    [7.7, 4.95],
    [9.5, 4.8],
    [9.5, 20.5],
]


def selector(id, name, partno, note, refs, step):
    """turned cone with two hollow cuts that leave a handle bar; the edge of the cuts was read at 26 points in two solved pictures (work of 24 Dec: x from the middle against height)"""
    line = [
        [-5.3, 20.4],
        [-6.15, 19.75],
        [-6.85, 18.4],
        [-7.62, 3.7],
        [-8.32, 2.4],
        [-8.32, 1.3],
        [-8.0, 1.3],
        [-7.2, 3.7],
        [-6.4, 18.4],
        [-5.2, 19.8],
        [0.0, 19.8],
        [0.0, 20.4],
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=fr(14.7, "body above the skirt"),
            skirt_dia=fr(16.24, "skirt"),
            h=fr(20.4, "top of the white line"),
            top_dia=photo(11.3, "OWTOP", "length of the flat bar on top", 0.4),
        ),
        look=dict(type="rotary_switch", style="smooth bar", cap_color="#151516", body_color="#101011"),
        dims=dict(
            bar_w=photo(5.7, "OWTOP", "handle bar seen from above", 0.2),
            bar_top_h=fr(19.93, "top of the bar; 19.7 to 19.8 in the solved pictures"),
            scoop_low_h=photo(5.1, "HERO", "lowest point of the hollow cut", 0.3),
            line_w=photo(1.1, "OWTOP", "white line", 0.15),
            gap_under_skirt=fr(1.2, "underside of the skirt above the panel"),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="M11",
            tol=0.3,
            solids=[
                dict(rz=SEL),
                dict(pts=SCOOP, d=20, cut=True),
                dict(pts=[[-x, z] for x, z in SCOOP], d=20, cut=True),
                dict(pts=line, d=1.1, turn=90, colour="#efefef"),
            ],
        ),
        material="plastic",
        colour="#101011",
        finish="satin black, white line",
        maker_part=partno,
        motion=dict(kind="rotate in steps", axis="z", steps=step),
        mount="push fit on the switch shaft (est)",
        detail=[
            "A turned cone with a round foot; two big hollow cuts leave a straight bar 5.7 mm wide on top. Seen from the side each cut is a U that ends 5 mm above the panel.",
            "White line, 0.4 mm proud: from the middle of the top to the end of the bar, down the cone and over the foot.",
            note,
        ],
        refs=refs,
        build=[
            "Revolve the cone with its foot.",
            "Cut both sides with the hollow outline (SCOOP), pulled along the bar.",
            "White line 1.1 mm wide from the middle of the top over the end and down to the foot.",
        ],
    )


selector(
    "knob_fx_select",
    "BEAT FX select switch",
    "DAA1205",
    "14 positions, 22 degrees apart (est).",
    [
        ("M11", "side outline"),
        ("M8", "plan and the 14 names"),
        ("HERO", "hollow cuts"),
        ("OWTOP", "bar from above, real photo"),
        ("SM3", "No.15"),
    ],
    14,
)
selector(
    "knob_ch_select",
    "BEAT FX channel select switch",
    "DAA1213",
    "7 positions.",
    [
        ("M11", "side outline"),
        ("M8", "plan and the 7 names"),
        ("FRONT", "hollow cuts"),
        ("OWTOP", "bar from above, real photo"),
        ("SM3", "No.16"),
    ],
    7,
)
BR = [[8.96, 0.0], [8.96, 8.59], [8.89, 11.17], [7.45, 12.70]]
P.part(
    "browse_knob",
    "Browse dial, press to load",
    "encoder",
    dict(
        dia=fr(17.92, "outline"),
        h=fr(12.7, "flat top"),
        ring_dia=top(26.7, "outer edge of the black ring", 0.3),
        top_dia=fr(14.9, "flat top"),
    ),
    look=dict(type="encoder", style="large fluted", cap_color="#1c1c1d", body_color="#0d0d0e", ribs=12),
    dims=dict(ring_inner_dia=top(20.2, "inner edge of the ring", 0.3), opening_dia=top(23.5, "opening under the ring", 0.3)),
    profile=dict(
        kind="solids", base="top face", c="drw", src="M11", tol=0.2, solids=[dict(rz=BR)] + flutes(8.96, 0.5, 12.05, 12, 4.4, 0.7)
    ),
    material="plastic",
    colour="#101011",
    finish="gloss black fluted side, dark spun metal top, no pointer",
    maker_part="DAA1246",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    refs=[("M11", "side outline"), ("M6", "plan"), ("OWRIGHT", "dial from the side, real photo"), ("SM3", "No.19")],
    build=["Revolve the outline.", "Cut 12 flutes up to 12.05 mm.", "Spun top."],
    unknown=["steps per turn"],
)
P.part(
    "browse_ring",
    "Black dish round the browse dial",
    "ring",
    dict(dia=top(26.7, "outer edge", 0.3), h=photo(0.1, "HERO", "its outer lip is level with the plate", 0.2)),
    dims=dict(
        lip_inner_dia=top(23.4, "inner edge of the flat lip", 0.2),
        inner_dia=top(20.2, "inner edge of the slope", 0.3),
        depth=photo(1.0, "OWANGLE", "inner edge of the slope under the panel", 0.4),
        opening_dia=top(26.6, "hole in the plate", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [10.1, 0.0],
                    [13.3, 0.0],
                    [13.3, 2.05],
                    [13.1, 2.1],
                    [11.9, 2.1],
                    [11.7, 2.0],
                    [10.9, 1.4],
                    [10.1, 1.0],
                    [10.1, 0.0],
                ]
            )
        ],
    ),
    look=dict(type="ring"),
    material="black plastic, the same as the deck plate",
    colour="#0b0b0c",
    finish="gloss black: a flat lip 1.6 mm wide, then a slope to the dial",
    refs=[
        ("M6", "circles round the dial"),
        ("TOP", "ring with light on its slope"),
        ("OWANGLE", "depth of the slope, real photo"),
    ],
    build=["Ring with a flat lip that slopes down to the dial."],
)
JA = [[6.44, 0.0], [6.44, 1.5], [6.27, 5.80], [5.6, 6.29]]
P.part(
    "jog_adjust_knob",
    "JOG ADJUST knob",
    "knob",
    dict(dia=fr(12.88, "outline"), h=fr(6.29, "flat top"), top_dia=fr(11.2, "flat top", 0.4)),
    look=dict(type="knob", style="knob_pointer fluted metal", cap_color="#1e1e1f", body_color="#101011", ribs=12),
    dims=dict(
        ring_dia=pl(16.0, "ring round it"),
        pointer_w=top(1.0, "white line", 0.2),
        pointer_len=top(5.9, "white line", 0.3),
        pointer_rises_above_cap=fr(0.3, "white line", 0.2),
        opening_dia=pl(16.0, "ring round it"),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M11",
        tol=0.2,
        solids=[dict(rz=JA)]
        + flutes(6.4, 0.5, 5.8, 12, 3.0, 0.5)
        + [dict(box=[1.0, 5.9, 0.6], r=0.3, at=[0, -3.4, 5.95], colour="#efefef")],
    ),
    material="plastic",
    colour="#101011",
    finish="black, spun top, white pointer",
    maker_part="DAC2528",
    motion=dict(kind="rotate", axis="z", range_deg=pl(300, "end marks", tol=2)),
    mount="push fit",
    refs=[
        ("M11", "side outline"),
        ("M6", "plan with flutes and ring"),
        ("OWRIGHT", "low knob in front of the jog, real photo"),
        ("SM3", "No.20"),
    ],
    build=["Low knob.", "12 flutes.", "White line from the middle to the edge."],
)

# -- fader caps -----------------------------------------------------------------------------------------------------------
TC = [
    [round(10.12 - 6.57 * math.cos(math.radians(a)), 2), round(6.0 - 6.57 * math.sin(math.radians(a)), 2)]
    for a in range(0, 91, 10)
]  # hollow side: part of a circle of 6.57 mm
TCH = [[0.0, 8.65], [1.8, 8.45], [3.0, 8.1], [3.45, 7.75], [3.55, 7.4]] + TC + [[10.15, -0.75], [10.15, -2.2]]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=pl(18.0, "plan; the front drawing gives the same"),
            d=top(20.3, "front to rear", 0.2),
            h=photo(8.65, "HERO", "white line on the ridge, both solved maker pictures; the front drawing gives 8.59", 0.15),
            color="#141415",
            finish="satin",
            line=True,
            line_color="#e8e8e8",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        corner_r=fr(0.5, "top corners"),
        top_w=photo(7.1, "OWRIGHT", "flat top front to rear; the same on the top picture", 0.2),
        top_edge_h=photo(7.65, "HERO", "front edge of the top", 0.15),
        hollow_r=photo(6.57, "OWRIGHT", "circle through nine points of the hollow side", 0.4),
        foot_below_panel=photo(
            2.2, "FRONT", "lower edge of the front lip; the cap hangs in the sunk panel, 1.9 mm over its floor", 0.5
        ),
        line_w=top(16.8, "white line", 0.3),
        line_d=top(0.95, "white line", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="OWRIGHT",
        tol=0.3,
        solids=[
            dict(pts=[[-x, z] for x, z in TCH[::-1]] + TCH[1:], d=18.0, turn=90),
            dict(box=[16.8, 0.95, 0.3], at=[0, 0, 8.4], colour="#efefef"),
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white line along the ridge",
    maker_part="DNK5981",
    detail=[
        "A bar 7.1 mm wide with a slightly arched top across the slider; front and rear fall in a hollow curve (part of a circle of 6.6 mm) to a thin lip.",
        "The cap reaches 2.2 mm down into the sunk tempo panel.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=pl(100.0, "first to last scale line")),
    refs=[
        ("OWRIGHT", "side outline, real photo"),
        ("HERO", "heights, solved camera"),
        ("M11", "front outline"),
        ("M6", "plan"),
        ("SM3", "No.18"),
    ],
    build=["Extrude the side outline across the width of 18 mm.", "Round the edges 0.4 mm.", "White line on the ridge."],
)


def cap(id, name, w, d, h, prof_w, prof_n, partno, refs, travel, extra):
    P.part(
        id,
        name,
        "fader_cap",
        dict(cap=dict(w=w, d=d, h=h, color="#111112", finish="satin", line=True, line_color="#f0f0f0")),
        look=dict(type=extra["type"]),
        dims=dict(
            line_w=fr(1.53, "white insert between the halves", 0.1),
            groove_w=fr(1.76, "groove between the two halves", 0.1),
            line_top_h=fr(15.8, "top of the white insert, 0.4 mm under the top of the halves", 0.15),
            base_above_panel=fr(1.2, "gap under the cap"),
        ),
        profile=dict(kind="two outlines", wide=prof_w, narrow=prof_n, c="drw", src="M11", tol=0.4),
        material="plastic in two halves with a white insert between them",
        colour="#111112",
        finish="satin black, white insert over the top and down both ends",
        maker_part=partno,
        detail=extra["detail"],
        motion=dict(kind="slide", travel_mm=travel),
        refs=refs,
        build=[
            "Body from the two outlines.",
            "Groove 1.76 mm wide along the middle; the white insert (DAC2685), 1.53 mm wide, lies in it 0.4 mm under the top of the halves and shows on both ends down to 2 mm above the panel.",
        ],
        unknown=["stem under the cap"],
    )


WIDE = [
    [-10.41, 1.2],
    [10.41, 1.2],
    [9.85, 13.91],
    [9.81, 14.76],
    [9.2, 15.7],
    [8.31, 16.2],
    [-8.31, 16.2],
    [-9.2, 15.7],
    [-9.81, 14.76],
    [-9.85, 13.91],
]
NAR = [[-4.55, 1.2], [4.55, 1.2], [3.6, 14.4], [3.1, 15.6], [2.2, 16.2], [-2.2, 16.2], [-3.1, 15.6], [-3.6, 14.4]]
cap(
    "channel_cap",
    "Channel fader cap",
    pl(20.96, "plan", "M8"),
    pl(9.10, "plan", "M8"),
    fr(16.2, "top", 0.6),
    WIDE,
    NAR,
    "DAC2684, DAC2685, DNK6009",
    [("M11", "front outline"), ("M8", "plan"), ("OWFRONT", "caps from the front, real photo"), ("SM3", "No.21, 22 and 28")],
    pl(43.99, "scale 10 to 0", "M8"),
    dict(
        type="channel_fader",
        detail=[
            "Wedge that gets narrower to the top; the white line runs left to right over the top and down both ends.",
            "Top corners rounded 1.5 mm, the front and rear faces lean in 0.95 mm over the height.",
        ],
    ),
)
WIDEX = [[-10.5, 1.2], [10.5, 1.2], [10.2, 13.9], [9.6, 15.7], [8.7, 16.2], [-8.7, 16.2], [-9.6, 15.7], [-10.2, 13.9]]
NARX = [[-5.9, 1.2], [5.9, 1.2], [4.49, 14.41], [3.6, 15.8], [2.5, 16.2], [-2.5, 16.2], [-3.6, 15.8], [-4.49, 14.41]]
cap(
    "crossfader_cap",
    "Crossfader cap",
    pl(21.0, "plan", "M8"),
    pl(11.81, "plan", "M8"),
    fr(16.2, "top", 1.0),
    WIDEX,
    NARX,
    "DAC3238, DAC2685, DNK6440",
    [("M11", "side outline"), ("M8", "plan"), ("XFADE", "cap close up"), ("SM3", "No.23, 24 and 28")],
    pl(44.0, "first to last scale line", "M8"),
    dict(type="crossfader", detail=["Wider than the channel caps; the white line runs front to rear."]),
)

# -- keys -----------------------------------------------------------------------------------------------------------------
OFF = "Off: the body is milky white and translucent, the plate on top stays black, the letters look cream white. On: body and letters glow in the light colour, the plate stays black."
MILK = "#d9d6cf"
TRAVEL = lambda why="tact switch under the key": dict(kind="press", axis="z", travel_mm=est(0.3, why, 0.2))
KEY15 = [[0, 0], [0, 1.0], [0.55, 1.0], [0.95, 1.5]]


def framed(id, name, w, d, op_w, op_d, op_r, plate_w, plate_d, light, partno, refs, h=1.5, src="M6", **kw):
    """translucent key with a dark printed plate on it; the light shows as a frame round the plate and in the letters"""
    P.part(
        id,
        name,
        "button",
        dict(
            w=pl(w, "plan", src),
            d=pl(d, "plan", src),
            h=fr(h, "side outline of the framed keys"),
            corner_r=pl(0.6, "drawn corner", src, 0.3),
        ),
        dims=dict(
            opening_w=pl(op_w, "opening", src),
            opening_d=pl(op_d, "opening", src),
            opening_corner_r=pl(op_r, "opening", src),
            plate_w=pl(plate_w, "dark plate", src),
            plate_d=pl(plate_d, "dark plate", src),
            step_h=fr(1.0, "edge below the bevel"),
            top_inset=fr(0.95, "bevel"),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="M11",
            tol=0.2,
            solids=[
                dict(inset=KEY15, w=w, d=d, r=0.6, colour=light, glow=0.9),
                dict(box=[plate_w, plate_d, 0.06], r=0.1, at=[0, 0, 1.47], colour="#17181a"),
            ],
        ),
        look=dict(type="button", style="framed", light=light, hole=dict(w=op_w, d=op_d)),
        light=dict(colour=light, where="frame round the plate and the letters"),
        colour=f"{MILK} unlit, {light} lit, #17181a plate",
        material="translucent plastic with a black printed top",
        finish="satin",
        motion=TRAVEL(),
        refs=refs,
        detail=[OFF] + kw.pop("detail", []),
        maker_part=partno,
        build=[
            "Rounded box with the stepped edge.",
            "Thin dark plate on top; letters cut out of it and lit from below.",
            "Opening in the cover about 0.55 mm larger all round.",
        ],
        **kw,
    )


RED, AMB, VIO, WHT, GRN, BLU = "#f0202a", "#ff9d0a", "#8a4dff", "#f4f4f4", "#3cff5a", "#1e8cff"
framed(
    "key_4beat",
    "4 BEAT LOOP / EXIT key",
    33.72,
    9.16,
    34.7,
    10.11,
    1.26,
    31.2,
    6.6,
    AMB,
    "DAC3356",
    [("M6", "plan"), ("TOP", "lit key"), ("M11", "side outline of the framed keys"), ("SM8", "No.10")],
)
framed(
    "key_square",
    "QUANTIZE and SLIP key",
    14.71,
    9.15,
    15.71,
    10.11,
    1.26,
    12.2,
    6.6,
    RED,
    "DAC3357",
    [("M6", "plan"), ("TOP", "lit keys"), ("M11", "side outline of the framed keys"), ("SM8", "No.11")],
)
framed(
    "key_slip_reverse",
    "SLIP REVERSE key",
    24.51,
    6.53,
    25.64,
    7.65,
    1.0,
    22.2,
    4.2,
    RED,
    "DAC3359",
    [("M6", "plan"), ("TOP", "lit key"), ("M11", "side outline of the framed keys"), ("SM8", "No.13")],
)
framed(
    "key_mode",
    "Pad mode key",
    18.54,
    6.53,
    19.68,
    7.65,
    1.0,
    16.2,
    4.2,
    VIO,
    "DAC3364, DAC3365",
    [("M6", "plan"), ("TOP", "lit keys"), ("OWPADS", "unlit keys, real photo"), ("SM8", "No.19 and 20")],
    detail=["The light can take any colour; in the maker's picture all four glow violet."],
)
framed(
    "key_page",
    "PAGE key",
    10.01,
    6.58,
    11.15,
    7.65,
    1.0,
    7.7,
    4.2,
    RED,
    "DAC3366",
    [("M6", "plan"), ("TOP", "lit keys"), ("M11", "side outline of the framed keys"), ("SM8", "No.21")],
    detail=["The two PAGE keys share one opening 25.65 mm wide; between them the dark frame of the key set shows."],
)
framed(
    "key_color_fx",
    "SOUND COLOR FX key",
    10.05,
    6.53,
    11.15,
    7.65,
    1.0,
    7.7,
    4.2,
    WHT,
    "DAC3370, DAC3371",
    [("M8", "plan"), ("TOP", "lit keys"), ("M11", "side outline of the framed keys"), ("SM8", "No.25 and 26")],
    src="M8",
)
framed(
    "key_cue",
    "Headphones CUE key",
    24.5,
    6.53,
    25.65,
    7.65,
    1.0,
    22.2,
    4.2,
    AMB,
    "DAC3219",
    [("M8", "plan"), ("TOP", "lit keys"), ("M11", "side outline of the framed keys"), ("SM8", "No.27")],
    src="M8",
)


def black_key(id, name, w, d, h, op_w, op_d, op_r, top_w, top_d, partno, refs, letters, src="M6", **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=top(w, "foot of the key", 0.3), d=top(d, "foot of the key", 0.3), h=h, corner_r=est(0.5, "small", 0.3)),
        dims=dict(
            opening_w=pl(op_w, "opening", src),
            opening_d=pl(op_d, "opening", src),
            opening_corner_r=pl(op_r, "opening", src),
            top_w=pl(top_w, "flat top", src, 0.3),
            top_d=pl(top_d, "flat top", src, 0.3),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="est",
            src="M6",
            tol=0.4,
            solids=[dict(inset=[[0, 0], [0, round(float(h) - 0.55, 2)], [round((w - top_w) / 2, 2), float(h)]], w=w, d=d, r=0.6)],
        ),
        look=dict(type="button", style="rubber unlit", cap_color="#1d1d1e", hole=dict(w=op_w, d=op_d)),
        colour="#1d1d1e",
        material="black plastic",
        finish=f"satin black, bevelled edge, {letters}; no light",
        motion=TRAVEL(),
        refs=refs,
        maker_part=partno,
        build=["Rounded box with a wide bevel.", "Printed letters."],
        **kw,
    )


H_DARK = photo(1.5, "HERO", "the white letters on the key lie 1.50 mm above the panel in both solved maker pictures", 0.1)
black_key(
    "key_back_view",
    "BACK and VIEW key",
    14.55,
    6.55,
    H_DARK,
    15.65,
    7.65,
    1.0,
    13.5,
    5.5,
    "DAC3358",
    [("M6", "plan"), ("TOP", "black keys with bevelled edges"), ("SM8", "No.12")],
    "white printed letters",
)
black_key(
    "key_memory",
    "CUE/LOOP MEMORY key",
    14.55,
    6.55,
    H_DARK,
    15.65,
    7.65,
    1.0,
    13.5,
    5.5,
    "DAC3362",
    [("M6", "plan"), ("TOP", "black key"), ("SM8", "No.16")],
    "white printed letters",
)
black_key(
    "key_beat",
    "BEAT arrow key",
    10.05,
    6.55,
    H_DARK,
    11.15,
    7.65,
    1.0,
    9.0,
    5.5,
    "DAC3372",
    [("M8", "plan"), ("TOP", "black keys"), ("SM8", "No.28")],
    "white printed arrow",
    src="M8",
)


def flat_key(id, name, light, partno, refs, op, letters, n):
    P.part(
        id,
        name,
        "button",
        dict(
            w=pl(12.8, "plan"),
            d=pl(7.9, "plan"),
            h=photo(0.5, "HERO", "the letters lie 0.49 mm above the panel in both solved maker pictures", 0.1),
            corner_r=pl(1.2, "plan", tol=0.3),
        ),
        dims=dict(op),
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="HERO",
            tol=0.15,
            solids=[dict(inset=[[0, -1.0], [0, 0.25], [0.12, 0.42], [0.3, 0.5]], w=12.8, d=7.9, r=1.2)],
        ),
        look=dict(
            dict(type="button", style="rubber" + ("" if light else " unlit"), cap_color="#2a2a2b"),
            **(dict(light=light) if light else {}),
        ),
        light=dict(colour=light, where="letters only") if light else None,
        colour="#2a2a2b",
        material="smoked translucent plastic" if light else "black plastic",
        finish="satin; " + letters,
        motion=TRAVEL(),
        refs=refs + [("HERO", "height, solved camera")],
        maker_part=partno,
        detail=["Almost flush: 0.5 mm above the plate."] + n,
        build=["Rounded box, almost flush.", "Two rows of letters."],
    )


flat_key(
    "key_master_tempo",
    "MASTER TEMPO key",
    "#ff2a2a",
    "DAC3367",
    [("M6", "plan"), ("M11", "height"), ("TOP", "red letters"), ("SM8", "No.22")],
    dict(opening_w=pl(14.5, "opening"), opening_d=pl(9.49, "opening"), opening_corner_r=pl(1.81, "opening")),
    "red letters when lit",
    ["Off, the smoked top hides the letters: they are hardly visible."],
)
flat_key(
    "key_key_sync",
    "KEY SYNC key",
    "#1e8cff",
    "DAC3367",
    [("M6", "plan"), ("M11", "height"), ("TOP", "blue letters"), ("SM8", "No.22")],
    {},
    "blue letters when lit",
    ["Off, the smoked top hides the letters.", "It shares one opening (key_well) with KEY RESET."],
)
flat_key(
    "key_key_reset",
    "KEY RESET key",
    None,
    "DAC3368",
    [("M6", "plan"), ("M11", "height"), ("TOP", "white letters"), ("SM8", "No.23")],
    {},
    "white printed letters, no light",
    ["It shares one opening (key_well) with KEY SYNC."],
)
P.part(
    "key_well",
    "Block between KEY SYNC and KEY RESET",
    "bezel",
    dict(
        w=pl(13.2, "block between the keys", tol=0.4),
        d=pl(29.55, "opening"),
        h=photo(0.1, "HERO", "the grained block lies 0.1 mm under the panel in both solved maker pictures", 0.1),
    ),
    dims=dict(
        opening_w=pl(14.53, "opening"),
        opening_d=pl(29.55, "opening"),
        opening_corner_r=pl(2.27, "opening"),
        block_d=pl(11.3, "between the two keys", tol=0.4),
    ),
    profile=dict(
        kind="solids",
        base="2.0 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.3,
        solids=[dict(box=[14.4, 29.4, 0.6], r=2.2), dict(box=[13.2, 11.3, 1.9], r=0.3)],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#141415",
    finish="fine grained black",
    refs=[("M6", "one long opening"), ("TOP", "grained block between the two keys"), ("HERO", "height")],
    build=["Dark floor in the long opening with a raised block between the two keys, level with the panel."],
    unknown=["depth of the gap round the keys"],
)
P.part(
    "page_well",
    "Bar between the PAGE keys",
    "bezel",
    dict(
        w=pl(25.65, "opening"),
        d=pl(7.65, "opening"),
        h=photo(0.2, "HERO", "the grey bar lies 0.1 to 0.25 mm under the panel in the solved maker pictures", 0.15),
    ),
    dims=dict(opening_w=pl(25.65, "opening"), opening_d=pl(7.65, "opening"), opening_corner_r=pl(1.0, "opening")),
    profile=dict(
        kind="solids",
        base="2.0 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.3,
        solids=[dict(box=[25.5, 7.5, 0.5], r=0.9), dict(box=[25.0, 1.2, 1.8], at=[0, 1.1, 0], colour="#4a4a4c")],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#060606",
    finish="matt",
    refs=[("M6", "one opening for both keys"), ("TOP", "dark gap with a grey bar between the keys"), ("HERO", "height")],
    build=["Dark floor with the grey bar of the key frame."],
    unknown=["depth of the gap round the keys"],
)
DOME = (
    lambda r, a, h: [[r, 0.0]]
    + [[round(r * math.cos(math.radians(q)), 2), round(a + (h - a) * math.sin(math.radians(q)), 2)] for q in range(0, 90, 15)]
    + [[0.4, h]]
)


def round_key(id, name, dia, h, prof, op, light, partno, refs, look, dims=None, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=op, **(dims or {})),
        profile=dict(kind="solids", base="top face", c=kw.pop("c", "drw"), src="M11", tol=0.3, solids=prof),
        look=dict(dict(type="button", hole_dia=float(op)), **look, **({"light": light} if light else {})),
        motion=TRAVEL(),
        refs=refs,
        maker_part=partno,
        light=dict(colour=light, where=kw.pop("where", "whole key")) if light else None,
        **kw,
    )


round_key(
    "key_loop",
    "LOOP IN and LOOP OUT key",
    top(13.2, "outer edge of the key", 0.2),
    fr(2.0, "top of the dome"),
    [
        dict(
            rz=[
                [6.6, -1.5],
                [6.6, 0.4],
                [6.5, 0.75],
                [6.25, 1.08],
                [5.88, 1.30],
                [4.97, 1.5],
                [4.15, 1.65],
                [3.33, 1.78],
                [2.5, 1.88],
                [1.7, 1.94],
                [0.6, 2.0],
            ],
            colour=AMB,
            glow=0.9,
        )
    ],
    pl(18.5, "outer edge of the black ring"),
    AMB,
    "DAC3074",
    [
        ("TOP", "radii of the key and of its ring"),
        ("M11", "dome, 2.0 high"),
        ("HERO", "rounded edge and upright side"),
        ("M6", "plan with its black ring"),
        ("SM8", "No.9"),
    ],
    dict(style="lit_full"),
    dims=dict(
        dome_dia=top(11.76, "where the dome meets the rounded edge", 0.2),
        dome_r=fr(24.95, "circle of the dome in the front drawing", 1.0),
        edge_h=photo(0.6, "HERO", "middle of the rounded edge", 0.2),
    ),
    colour=f"{MILK} unlit, {AMB} lit",
    material="translucent plastic",
    finish="satin dome",
    detail=[
        "Off: plain milky white dome.",
        "Upright side, edge rounded about 0.9 mm, then a flat dome.",
        "It stands in a black ring (loop_ring).",
    ],
    build=["Upright cylinder with a rounded edge and a low dome.", "Black dished ring round it."],
)
P.part(
    "loop_ring",
    "Black dish round a LOOP key",
    "ring",
    dict(dia=pl(18.5, "outer circle"), h=photo(0.1, "HERO", "its outer lip is level with the plate", 0.15)),
    dims=dict(
        lip_inner_dia=top(16.7, "inner edge of the flat lip", 0.2),
        inner_dia=top(13.8, "inner edge of the slope", 0.2),
        depth=photo(1.0, "OWANGLE", "inner edge of the slope under the panel", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[
            dict(
                rz=[[6.9, 0.0], [9.2, 0.0], [9.2, 2.05], [9.0, 2.1], [8.5, 2.1], [8.35, 2.0], [7.6, 1.35], [6.9, 1.0], [6.9, 0.0]]
            )
        ],
    ),
    look=dict(type="ring"),
    material="black plastic, the same as the deck plate",
    colour="#0b0b0c",
    finish="gloss black: a flat lip 0.9 mm wide, then a slope to the key",
    refs=[
        ("M6", "circles round the key"),
        ("TOP", "ring with light on its lower right slope"),
        ("OWANGLE", "depth of the slope, real photo"),
    ],
    build=["Ring with a flat lip that slopes down to the key."],
)
round_key(
    "key_deck",
    "DECK SELECT key",
    top(10.0, "foot of the key", 0.2),
    photo(1.5, "HERO", "the white figures lie 1.50 mm above the panel in both solved maker pictures", 0.1),
    [dict(rz=[[5.0, -1.5], [5.0, 0.5], [4.9, 1.1], [4.75, 1.35], [4.55, 1.5]])],
    pl(16.4, "outer edge of the black ring"),
    None,
    "DAC3360",
    [
        ("M6", "plan with its black ring"),
        ("TOP", "black key with white figures"),
        ("HERO", "height, solved camera"),
        ("OWTOP", "real photo"),
        ("SM8", "No.14"),
    ],
    dict(style="round_icon unlit rubber", cap_color="#2b2b2c"),
    dims=dict(top_dia=top(9.1, "flat top", 0.2)),
    colour="#2b2b2c",
    material="black plastic",
    finish="satin, white printed figures; no light seen",
    c="photo",
    build=["Low black cylinder with a rounded edge.", "White figures 3 / 1 (left) and 2 / 4 (right)."],
)
P.part(
    "deck_ring",
    "Black dish round the DECK SELECT key",
    "ring",
    dict(dia=pl(16.4, "outer circle"), h=photo(0.1, "HERO", "its outer lip is level with the plate", 0.15)),
    dims=dict(
        lip_inner_dia=top(14.9, "inner edge of the flat lip", 0.2),
        inner_dia=top(10.6, "inner edge of the slope", 0.4),
        depth=est(1.0, "the same dish as round the LOOP keys", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [5.3, 0.0],
                    [8.15, 0.0],
                    [8.15, 2.05],
                    [8.0, 2.1],
                    [7.6, 2.1],
                    [7.45, 2.0],
                    [6.4, 1.3],
                    [5.3, 1.0],
                    [5.3, 0.0],
                ]
            )
        ],
    ),
    look=dict(type="ring"),
    material="black plastic, the same as the deck plate",
    colour="#0b0b0c",
    finish="gloss black: a flat lip, then a slope to the key",
    refs=[("M6", "circles round the key"), ("TOP", "ring with a bright edge at the lower right"), ("OWTOP", "real photo")],
    build=["Ring with a flat lip that slopes down to the key."],
    unknown=["exact depth"],
)
round_key(
    "key_shift",
    "SHIFT key",
    pl(7.95, "plan"),
    fr(1.7, "top of the dome"),
    [
        dict(
            rz=[
                [3.97, -1.5],
                [3.95, 0.64],
                [3.9, 0.83],
                [3.7, 0.99],
                [3.4, 1.10],
                [2.8, 1.30],
                [2.19, 1.46],
                [1.58, 1.58],
                [0.96, 1.66],
                [0.32, 1.70],
            ]
        )
    ],
    pl(9.6, "opening"),
    None,
    "DAC3361",
    [("M6", "plan"), ("M11", "dome, 1.7 high"), ("TOP", "plain black dome"), ("SM8", "No.15")],
    dict(style="rubber unlit", cap_color="#19191a"),
    dims=dict(dome_r=fr(10.0, "circle of the dome in the front drawing", 0.5)),
    colour="#19191a",
    material="black plastic",
    finish="satin black, plain",
    build=["Upright cylinder, small rounded edge, dome of 10 mm radius, no letters."],
)
round_key(
    "key_search",
    "SEARCH key",
    top(9.6, "outer edge of the key", 0.2),
    photo(1.5, "HERO", "the white arrows lie 1.50 mm above the panel in both solved maker pictures", 0.1),
    [dict(rz=[[4.8, -1.5], [4.8, 0.9], [4.65, 1.3], [4.3, 1.5]])],
    pl(11.3, "ring in the well"),
    None,
    "DAC3363",
    [("M6", "plan"), ("TOP", "spun black faces with white arrows"), ("HERO", "height, solved camera"), ("SM8", "No.17")],
    dict(style="round_icon metal unlit", cap_color="#1a1a1b"),
    colour="#1a1a1b",
    material="black plastic with a spun metal-look face",
    finish="spun, fan highlights, white arrows",
    c="photo",
    build=["Low cylinder with a spun face."],
)
P.part(
    "search_well",
    "Oval well of the SEARCH keys",
    "bezel",
    dict(
        w=pl(30.79, "opening"),
        d=pl(14.80, "opening"),
        h=photo(0.2, "HERO", "the grained oval lies about 0.2 mm under the panel in the solved maker pictures", 0.2),
    ),
    dims=dict(
        opening_w=pl(30.79, "opening"),
        opening_d=pl(14.8, "opening"),
        opening_corner_r=pl(7.4, "opening"),
        key_hole_dia=pl(11.3, "holes for the keys"),
        key_pitch=pl(16.0, "between the keys"),
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.4,
        solids=[
            dict(box=[30.6, 14.6, 1.8], r=7.3),
            dict(cyl=[11.3, 4], at=[-8, 0, -1], cut=True),
            dict(cyl=[11.3, 4], at=[8, 0, -1], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#0f0f10",
    finish="fine grained black",
    refs=[("M6", "oval opening with two rings"), ("TOP", "grained oval"), ("HERO", "height")],
    build=["Oval field 0.2 mm below the plate with two round holes for the keys."],
)
round_key(
    "key_beat_sync",
    "BEAT SYNC key",
    fr(10.3, "side outline"),
    fr(1.5, "side outline"),
    [
        dict(rz=[[5.16, 0.0], [5.11, 1.0], [4.61, 1.5]], colour=WHT, glow=0.9),
        dict(cyl=[9.0, 0.06], at=[0, 0, 1.47], colour="#17181a"),
    ],
    pl(11.8, "opening"),
    WHT,
    "DAC3369",
    [("M6", "plan"), ("M11", "side outline"), ("TOP", "white lit ring, black face"), ("SM8", "No.24")],
    dict(style="round_icon"),
    dims=dict(top_print_dia=pl(9.0, "black face")),
    where="ring round the black face and the letters",
    colour=f"{MILK} unlit, {WHT} lit, #17181a face",
    material="translucent plastic with a black printed face",
    finish="satin",
    detail=[OFF],
    build=["Low cylinder.", "Black face with cut-out letters."],
)
round_key(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    fr(29.1, "side outline"),
    fr(1.5, "side outline"),
    [dict(rz=[[14.55, 0.0], [14.55, 0.5], [13.42, 1.5]])],
    pl(31.6, "hole"),
    None,
    "DXB2189",
    [("M6", "plan, three circles"), ("M11", "side outline"), ("TOP", "spun black faces, rings lit"), ("SM8", "No.18")],
    dict(style="transport metal_bezel"),
    dims=dict(face_dia=fr(26.84, "flat face")),
    colour="#0f0f10",
    material="plastic with a spun metal-look face",
    finish="spun black, strong fan highlights, polished bevel",
    detail=[
        "The key itself does not light; the ring round it does (ring_lens).",
        "White printed letters: CUE, and the play / pause sign.",
    ],
    build=["Low cylinder with a 1.1 mm polished bevel.", "Spun face.", "White letters."],
)
P.part(
    "ring_lens",
    "Lit ring round CUE and PLAY/PAUSE",
    "ring",
    dict(dia=pl(36.74, "outer circle"), h=est(0.2, "about flush", 0.2)),
    dims=dict(
        lit_outer_dia=top(35.47, "lit ring", 0.3), lit_inner_dia=top(30.9, "lit ring", 0.3), opening_dia=pl(36.74, "outer circle")
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="est",
        src="M6",
        tol=0.5,
        solids=[
            dict(rz=[[15.45, 0.0], [17.74, 0.0], [17.74, 2.1], [15.45, 2.1], [15.45, 0.0]], colour=GRN, glow=1.0),
            dict(rz=[[17.74, 0.0], [18.37, 0.0], [18.37, 2.0], [17.74, 2.0], [17.74, 0.0]], colour="#050505"),
        ],
    ),
    look=dict(type="ring"),
    light=dict(colour="#3cff5a for PLAY/PAUSE, #ff9d0a for CUE", where="whole ring"),
    material="milky translucent plastic",
    colour="#e6e4de unlit",
    finish="satin",
    maker_part="DNK5315",
    refs=[("M6", "circles round the keys"), ("TOP", "green and amber ring"), ("SM8", "No.31 ring lens")],
    detail=["Off: milky white."],
    build=["Flat ring that glows; thin black gap round it."],
)
round_key(
    "key_fx_on",
    "BEAT FX ON/OFF key",
    fr(17.1, "side outline at the panel", 0.2),
    fr(2.0, "top of the dome"),
    [
        dict(
            rz=[
                [8.54, -1.5],
                [8.53, 0.31],
                [8.44, 0.75],
                [8.2, 1.05],
                [7.72, 1.26],
                [6.64, 1.46],
                [5.57, 1.62],
                [4.5, 1.76],
                [3.43, 1.86],
                [2.35, 1.94],
                [1.3, 1.99],
                [0.3, 2.0],
            ],
            colour="#35b6ff",
            glow=0.9,
        )
    ],
    pl(23.7, "outer edge of the black ring", "M8"),
    "#35b6ff",
    "DAC3141",
    [
        ("M8", "plan with its ring"),
        ("M11", "side outline: upright side, rounded edge, dome 2.0 high"),
        ("TOP", "lit blue"),
        ("OWTOP", "real photo"),
        ("SM8", "No.29"),
    ],
    dict(style="lit_full"),
    dims=dict(dome_dia=fr(15.44, "where the dome meets the rounded edge")),
    colour=f"{MILK} unlit, #35b6ff lit",
    material="translucent plastic",
    finish="satin dome",
    detail=["Off: plain milky white dome.", "It stands in a black ring (fx_ring) with a polished edge."],
    build=["Upright cylinder with a rounded edge and a low dome.", "Black ring round it."],
)
P.part(
    "fx_ring",
    "Black dish round the ON/OFF key",
    "ring",
    dict(dia=pl(23.7, "outer circle", "M8"), h=photo(0.1, "HERO", "its outer lip is level with the sheet", 0.2)),
    dims=dict(inner_dia=top(18.0, "inner edge of the slope", 0.3), depth=est(1.0, "the same dish as round the LOOP keys", 0.5)),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [8.95, 0.0],
                    [11.8, 0.0],
                    [11.8, 2.05],
                    [11.6, 2.1],
                    [11.2, 2.1],
                    [11.0, 2.0],
                    [10.0, 1.4],
                    [8.95, 1.0],
                    [8.95, 0.0],
                ]
            )
        ],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss black, polished edge",
    refs=[("M8", "circles round the key"), ("TOP", "ring with bright edges"), ("OWTOP", "white dish, real photo")],
    build=["Ring with a flat lip that slopes down to the key."],
    unknown=["exact depth"],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=pl(26.61, "plan"), d=pl(26.61, "plan"), h=fr(1.99, "side outline"), corner_r=pl(1.0, "plan", tol=0.3)),
    dims=dict(
        opening_w=pl(27.7, "opening"),
        opening_d=pl(27.7, "opening"),
        opening_corner_r=pl(1.61, "opening"),
        top_bevel=fr(0.5, "corner of the outline", 0.3),
        pitch_x=top(31.96, "between pads", 0.1),
        pitch_y=top(32.09, "between the rows", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M11",
        tol=0.2,
        solids=[dict(inset=[[0, 0], [0, 1.5], [0.15, 1.8], [0.5, 1.99]], w=26.61, d=26.61, r=1.0, glow=0.9, colour="#2f9bff")],
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#2f9bff"),
    light=dict(colour="any colour (RGB), brighter in the middle", where="whole pad"),
    colour="#e4e2dd unlit, #2f9bff lit",
    material="translucent silicone rubber",
    finish="soft matt",
    maker_part="DEB2059",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft rubber pad", 0.3)),
    detail=["Off: plain milky white, no print.", "On: the whole pad glows, lighter in the middle."],
    refs=[
        ("M6", "plan"),
        ("M11", "side outline"),
        ("TOP", "eight lit colours"),
        ("OWPADS", "unlit pads, real photo"),
        ("SM6", "No.37, one rubber sheet of eight"),
    ],
    build=["Rounded box with soft edges.", "One light below the middle of each pad."],
)

# -- tempo panel, switches, meters, display ---------------------------------------------------------------------------------
P.part(
    "tempo_panel",
    "Tempo slider panel, a deep trough",
    "panel",
    dict(
        w=pl(24.8, "outer edge of the recess"),
        d=pl(128.77, "outer edge of the recess"),
        h=photo(0.1, "HERO", "its lip is level with the plate", 0.2),
    ),
    dims=dict(
        opening_w=pl(24.8, "outer edge"),
        opening_d=pl(128.77, "outer edge"),
        opening_corner_r=pl(3.8, "outer edge"),
        lip_w=top(0.8, "light lip round the trough", 0.2),
        depth=photo(
            4.15,
            "HERO",
            "all 51 scale lines, both decks: they lie 4.15 mm under the deck print in both solved maker pictures",
            0.1,
        ),
        wall_run=top(1.2, "the steep walls seen from above", 0.3),
        floor_w=pl(19.9, "flat floor"),
        floor_d=pl(123.83, "flat floor"),
        floor_corner_r=pl(1.5, "flat floor"),
        slot_w=top(1.83, "slot", 0.15),
        slot_y0=top(225.15, "slot", 0.2),
        slot_y1=top(331.28, "slot", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="4.75 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.3,
        solids=[
            dict(inset=[[0, 0], [0, 4.7], [0.3, 4.85]], w=24.6, d=128.6, r=3.7),
            dict(inset=[[1.45, 0.6], [0.55, 4.1], [0.15, 4.65], [0, 4.86], [0, 6]], w=22.9, d=126.8, r=2.9, cut=True),
            dict(box=[1.83, 106.13, 4.0], at=[0.12, -0.08, -1], cut=True),
        ],
    ),
    look=dict(type="panel"),
    material="black plastic, the scale printed on the floor",
    colour="#1a1a1b",
    finish="satin, white scale",
    maker_part="DAH2404",
    refs=[
        ("M6", "three outlines, slot and scale"),
        ("TOP", "sunk panel with white scale"),
        ("HERO", "depth, solved camera"),
        ("OWANGLE", "steep walls and depth, real photo"),
        ("SM3", "No.26 slide sheet"),
    ],
    detail=[
        "A trough 4.15 mm deep with steep walls and a flat floor 19.9 x 123.8 mm; a rounded lip 0.8 mm wide stands round it, level with the deck plate.",
        "White scale on the floor: a long line every 10 mm, four short ones between.",
        "On the white and orange edition trough and lip have the colour of the deck plate.",
    ],
    build=[
        "Trough with steep sides and a rounded lip.",
        "Slot 1.83 mm wide in the floor.",
        "Print the scale on the floor, 4.15 mm under the panel.",
    ],
)
P.part(
    "input_switch",
    "Slide switch cap (MIC, channel input)",
    "switch",
    dict(
        w=top(9.53, "cap seen from above", 0.2),
        d=top(6.07, "cap seen from above", 0.2),
        h=photo(3.65, "HERO", "flat top of the cap in both solved maker pictures", 0.15),
    ),
    dims=dict(
        foot_under_panel=est(3.0, "the cap goes down into its well as far as one can see", 0.5),
        top_w=top(3.67, "flat top", 0.15),
        top_d=top(4.56, "flat top", 0.15),
        top_slot_w=top(0.5, "narrow slot in the top", 0.15),
        top_slot_d=pl(3.6, "narrow slot in the top", "M8"),
        upright_to_h=photo(1.0, "HERO", "where the ends start to slope", 0.3),
        travel=top(5.9, "from the left to the right position; the cap stands 2.9 mm left of the middle", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="HERO",
        tol=0.25,
        solids=[
            dict(
                pts=[
                    [-4.77, -3.0],
                    [4.77, -3.0],
                    [4.77, 0.9],
                    [4.55, 1.25],
                    [1.95, 3.5],
                    [1.7, 3.65],
                    [-1.7, 3.65],
                    [-1.95, 3.5],
                    [-4.55, 1.25],
                    [-4.77, 0.9],
                ],
                d=6.07,
                within=dict(
                    pts=[
                        [-3.04, -3.1],
                        [3.04, -3.1],
                        [3.04, 0.9],
                        [2.95, 1.25],
                        [2.4, 3.5],
                        [2.2, 3.75],
                        [-2.2, 3.75],
                        [-2.4, 3.5],
                        [-2.95, 1.25],
                        [-3.04, 0.9],
                    ],
                    d=9.6,
                    turn=90,
                ),
            ),
            dict(box=[0.5, 3.6, 1.0], at=[-0.2, 0, 3.2], cut=True),
        ],
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    maker_part="DAC2753",
    motion=dict(kind="slide", axis="x", positions=3),
    refs=[
        ("M8", "opening and cap"),
        ("TOP", "caps: MIC in the middle, channels at the left"),
        ("HERO", "side outline, solved camera"),
        ("OWANGLE", "the same cap, real photo"),
        ("SM6", "No.35"),
    ],
    detail=[
        "Tall cap: it stands upright for 1 mm, then both ends slope to a small flat top 3.7 mm wide with a narrow slot from front to rear."
    ],
    build=["Rounded block with sloped ends and slightly leaning front and rear.", "Cut the narrow slot in the top."],
)
P.part(
    "switch_well",
    "Opening of a slide switch (MIC, channel input)",
    "bezel",
    dict(
        w=top(17.4, "opening without its chamfer; the drawing on p.8 has 16.4", 0.2),
        d=top(7.45, "opening without its chamfer", 0.2),
        h=est(0.0, "hole in the sheet", 0.1),
    ),
    dims=dict(
        opening_w=top(17.4, "opening without its chamfer", 0.2),
        opening_d=top(7.45, "opening without its chamfer", 0.2),
        opening_corner_r=pl(1.51, "opening", "M8"),
        chamfer=top(0.43, "light line on the right and lower side", 0.1),
        wall_h=photo(3.0, "OWANGLE", "the wall in the colour of the sheet ends 3.0 mm down; below it is black", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="3.5 mm below the top face",
        c="photo",
        src="OWANGLE",
        tol=0.5,
        solids=[dict(box=[18.6, 8.6, 3.4], r=1.9), dict(box=[17.4, 7.45, 4.0], r=1.51, at=[0, 0, 0.5], cut=True)],
    ),
    look=dict(type="bezel"),
    material="wall: the plastic of the mixer sheet; floor: black plastic",
    colour="#070708",
    finish="satin black",
    refs=[
        ("TOP", "opening with its light chamfer line"),
        ("M8", "opening"),
        ("OWANGLE", "white wall and black floor, real photo"),
    ],
    build=["Hole in the sheet with a 0.4 mm chamfer, 3 mm high walls, black floor."],
)
P.part(
    "assign_bezel",
    "Recess of a crossfader assign switch",
    "bezel",
    dict(
        w=pl(22.5, "outer edge", "M8"),
        d=pl(14.5, "outer edge", "M8"),
        h=photo(0.05, "HERO", "its lip is level with the sheet", 0.1),
    ),
    dims=dict(
        opening_w=pl(22.5, "outer edge", "M8"),
        opening_d=pl(14.5, "outer edge", "M8"),
        opening_corner_r=pl(3.42, "outer edge", "M8"),
        lip_w=pl(0.75, "from the outer edge to the wall", "M8"),
        wall_run=pl(0.6, "wall seen from above", "M8"),
        floor_w=pl(19.0, "flat floor", "M8"),
        floor_d=pl(11.0, "flat floor", "M8"),
        floor_depth=photo(
            1.4, "HERO", "edge of the slot on all four recesses, both solved maker pictures: 1.32 to 1.74 mm under the panel", 0.2
        ),
        slot_w=pl(14.0, "slot", "M8"),
        slot_d=pl(7.4, "slot", "M8"),
    ),
    profile=dict(
        kind="solids",
        base="2.5 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.25,
        solids=[
            dict(inset=[[0, 0], [0, 2.4], [0.15, 2.55]], w=22.4, d=14.4, r=3.4),
            dict(inset=[[1.0, 1.1], [0.7, 1.35], [0.3, 2.3], [0, 2.56], [0, 4]], w=21.0, d=13.0, r=2.7, cut=True),
            dict(box=[14.0, 7.4, 5.0], r=0.7, at=[0, 0, -1], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="the plastic of the mixer sheet",
    colour="#101011",
    finish="satin black floor, light line along the edge",
    refs=[
        ("M8", "outlines"),
        ("XFADE", "recess close up"),
        ("TOP", "from above"),
        ("HERO", "depth, solved camera"),
        ("OWANGLE", "real photo: recess in the colour of the sheet, black slot"),
    ],
    build=[
        "Flat floor 1.4 mm under the sheet, rounded wall, lip level with the sheet.",
        "Slot 14 x 7.4 mm in the floor, black below.",
    ],
)
P.part(
    "assign_switch",
    "Crossfader assign switch cap",
    "switch",
    dict(
        w=pl(5.7, "foot", "M8"),
        d=pl(6.7, "foot", "M8"),
        h=est(3.5, "its top is measured (0.40 mm under the panel); about 3 mm of its sides are seen in the slot", 0.8),
    ),
    dims=dict(
        top_below_panel=photo(0.40, "HERO", "white line on all four caps, both solved maker pictures", 0.1),
        top_w=top(4.9, "flat top", 0.15),
        top_d=top(5.9, "flat top", 0.15),
        travel=pl(8.0, "A, THRU, B", "M8", 0.8),
        line_w=pl(1.0, "white line", "M8"),
        line_d=pl(5.0, "white line", "M8"),
    ),
    profile=dict(
        kind="solids",
        base="3.9 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.4,
        solids=[
            dict(inset=[[0, 0], [0.05, 2.6], [0.25, 3.35], [0.4, 3.5]], w=5.7, d=6.7, r=0.6),
            dict(box=[1.0, 5.0, 0.05], at=[0, 0, 3.48], colour="#f0f0f0"),
        ],
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#1d1d1e",
    finish="satin black, white line front to rear",
    maker_part="DAC2401",
    motion=dict(kind="slide", axis="x", positions=3),
    refs=[("M8", "plan"), ("XFADE", "cap close up"), ("HERO", "height, solved camera"), ("SM6", "No.36")],
    build=["Block with rounded edges that stands in the slot and ends 0.4 mm under the panel.", "White line on top."],
)
P.part(
    "meter_strip",
    "Level meter column",
    "lens",
    dict(
        w=pl(1.4, "one lamp", "M8", 0.2),
        d=pl(67.2, "first to last lamp", "M8", 0.3),
        h=est(0.02, "windows in the printed sheet, flush", 0.02),
    ),
    look=dict(type="led_meter", style="flush windows"),
    dims=dict(
        lamp_w=pl(1.4, "one lamp", "M8", 0.2),
        lamp_d=pl(2.5, "one lamp", "M8", 0.2),
        lamp_count=pl(18, "lamps counted", "M8", 0),
        under_surface=photo(1.0, "HERO", "plane of the lit windows, solved camera", 0.15),
        pair_pitch=pl(7.7, "pairs", "M8", 0.1),
        step_in_pair=pl(3.1, "two lamps of a pair", "M8", 0.1),
    ),
    light=dict(colour="4 red, 6 amber, 8 green from the rear", count=18),
    material="translucent windows in the black sheet",
    colour="#1c1c1d unlit",
    finish="gloss like the sheet round it",
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M8",
        tol=0.2,
        solids=[
            dict(
                box=[1.4, 2.5, 0.03],
                at=[0, round(-33.6 + 1.25 + 7.7 * (i // 2) + 3.1 * (i % 2), 2), 0],
                colour=("#ff5a5f" if i < 4 else "#ffb648" if i < 10 else "#7ee04a"),
                glow=1.0,
            )
            for i in range(18)
        ],
    ),
    refs=[("M8", "lamps of one column"), ("TOP", "all lamps lit")],
    detail=[
        "18 lamps in nine pairs.",
        "The lamps lie on the underside of the clear sheet, 1.0 mm under the surface (swept in both solved maker pictures); they are drawn at the surface here so that a plain model shows them.",
        "Off: the windows are as dark as the sheet.",
    ],
    build=["18 small windows, flush, lit from below."],
)
P.part(
    "mic_lamp",
    "MIC lamp",
    "lens",
    dict(w=pl(5.0, "plan", "M8"), d=pl(1.5, "plan", "M8"), h=est(0.02, "flush window", 0.02)),
    dims=dict(under_surface=photo(1.0, "HERO", "plane of the lit window, solved camera", 0.2)),
    look=dict(type="lamp", light="#ff5a5a"),
    light=dict(colour="#ff5a5a", where="whole window"),
    material="translucent window in the black sheet",
    colour="#1c1c1d unlit, #ff5a5a lit",
    finish="gloss",
    refs=[("M8", "plan"), ("TOP", "lit red")],
    build=["Flush window."],
)
P.part(
    "fx_display",
    "BEAT FX display",
    "display",
    dict(w=pl(30.0, "screen", "M8", 0.3), d=pl(12.4, "screen", "M8", 0.3), h=est(0.05, "the lit picture is a thin layer", 0.05)),
    look=dict(type="display", style="oled", accent="#d9ecff"),
    dims=dict(
        opening_w=pl(32.49, "clear window in the print of the sheet, not a hole", "M8"),
        opening_d=pl(13.70, "clear window in the print of the sheet, not a hole", "M8"),
        opening_corner_r=est(0.6, "small", 0.3),
        picture_below_surface=photo(2.93, "HERO", "letters of the lit picture in both solved maker pictures", 0.15),
    ),
    light=dict(colour="#d9ecff", where="own generic picture: effect name, beat fraction, tempo, channel"),
    material="OLED behind the clear part of the sheet",
    colour="#101a20",
    finish="gloss",
    maker_part="DEA1084",
    profile=dict(
        kind="solids",
        base="3.4 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.3,
        solids=[
            dict(box=[34.0, 15.2, 0.4], r=0.5, colour="#050506"),
            dict(box=[30.0, 12.4, 0.07], at=[0, 0, 0.4], colour="#101a20"),
            dict(box=[13.0, 2.6, 0.03], at=[-5.5, -2.8, 0.47], colour="#d9ecff", glow=0.8),
            dict(box=[8.0, 2.0, 0.03], at=[-1.0, 1.5, 0.47], colour="#d9ecff", glow=0.8),
            dict(box=[5.0, 1.6, 0.03], at=[10.0, 1.7, 0.47], colour="#d9ecff", glow=0.8),
        ],
    ),
    refs=[("M8", "frame and screen"), ("TOP", "lit display"), ("HERO", "depth, solved camera"), ("SM6", "No.8 OLED")],
    detail=["The lit picture lies 2.9 mm under the surface; the sheet over it is clear.", "Off: black like the sheet."],
    build=["Clear window in the sheet, display 2.9 mm below, own generic text."],
)


# -- front and rear pieces ----------------------------------------------------------------------------------------------------
def bk(v, how, tol=0.3):
    return drw(v, "M10", how, tol)


P.part(
    "phones_63",
    "6.35 mm headphone jack",
    "socket",
    dict(
        dia=fr(11.8, "outer circle", 0.3), protrude=est(1.0, "the nut stands a little out of the sheet on the front photo", 0.5)
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(hole_dia=est(6.5, "hole for a 6.35 mm plug", 0.2)),
    material="black nut, gold contact ring",
    colour="#111112 nut, #c9a14a ring",
    finish="satin",
    standard="jack-6.35-panel",
    maker_part="DKN1622, DBN1018",
    refs=[("M11", "circles"), ("OWFRONT", "gold ring in a black nut, real photo"), ("SM3", "No.2 and 31")],
    build=["Black round nut, gold ring, dark hole."],
)
P.part(
    "phones_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=fr(7.4, "bush", 0.6), protrude=est(0.6, "the bush stands a little out of the sheet on the front photo", 0.4)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(recess_dia=fr(11.0, "outer circle", 0.3), hole_dia=est(3.6, "hole for a 3.5 mm plug", 0.2)),
    material="black plastic bush",
    colour="#101011",
    finish="satin",
    standard="jack-3.5-panel",
    maker_part="XKN3017",
    refs=[("M11", "circles"), ("OWFRONT", "black bush in a clear ring, real photo")],
    build=["Bush with a tapered end and a dark hole."],
)
P.part(
    "xlr_male",
    "XLR output (MASTER 1)",
    "socket",
    dict(dia=bk(22.0, "flange"), protrude=est(0.5, "flange on the sheet", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        opening_shell_dia=photo(15.5, "REAR", "inner opening", 0.3),
        top_above_centre=bk(13.5, "latch tab"),
        pins=bk(3, "counted", 0),
    ),
    material="black shell, silver pins",
    colour="#161617",
    finish="satin",
    standard="xlr-panel-male",
    maker_part="DKB1093",
    refs=[("M10", "outline"), ("OWREAR", "real photo"), ("SM5", "exploded view")],
    build=["Use the shared male XLR socket.", "Flange 22 mm with a raised tab on top."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=bk(8.3, "metal barrel"), protrude=pl(2.77, "seen from above, out of the rear wall", "M5")),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        recess_dia=bk(15.0, "hole in the sheet"),
        bush_dia=bk(11.0, "black bush"),
        bush_inner_dia=bk(10.0, "black bush"),
        insert_dia=bk(6.3, "coloured insert"),
        pin_hole_dia=bk(4.0, "hole"),
        pitch=bk(14.0, "R to L"),
    ),
    material="gold-coloured barrel, plastic insert",
    colour="red R, white L",
    finish="bright metal",
    standard="rca-panel-jack",
    refs=[("M10", "circles"), ("OWREAR", "real photo"), ("SM5", "exploded view")],
    detail=["The two holes of a pair touch and make a figure eight."],
    build=["Black bush, metal barrel, coloured insert, dark hole."],
)
P.part(
    "trs_jack",
    "6.35 mm jack (BOOTH, MIC 2)",
    "socket",
    dict(dia=bk(12.0, "nut", 0.4), protrude=pl(3.5, "seen from above, out of the rear wall", "M5", 0.3)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(recess_dia=bk(13.2, "hole in the sheet"), bush_dia=bk(9.8, "bush"), hole_dia=bk(7.03, "hole")),
    material="metal nut, gold-coloured bush",
    colour="#c9a14a bush, #9a9ca0 nut",
    finish="bright metal",
    standard="jack-6.35-panel",
    maker_part="NKX2FTC",
    refs=[("M10", "nut and circles"), ("OWREAR", "real photo"), ("SM5", "No.6 nut")],
    build=["Six-sided nut, bush, dark hole."],
)
P.part(
    "combo",
    "MIC 1 combo socket",
    "socket",
    dict(dia=bk(26.2, "outer circle"), protrude=pl(1.51, "seen from above, out of the rear wall", "M5")),
    look=dict(type="socket", style="combo"),
    dims=dict(
        ring_dia=bk(23.4, "ring"),
        inner_ring_dia=bk(21.4, "ring"),
        opening_shell_dia=bk(19.5, "opening"),
        core_dia=bk(15.8, "core"),
    ),
    material="black plastic",
    colour="#121213",
    finish="satin",
    standard="xlr-combo-female",
    refs=[("M10", "circles, three pin holes and the jack hole"), ("OWREAR", "real photo")],
    build=["Use the shared combo socket."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=bk(9.4, "shell"), hgt=bk(8.8, "shell"), recess=est(1.0, "it sits just inside the wall", 0.8)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        plate_w=bk(14.0, "hole in the sheet"),
        plate_h=bk(13.0, "hole in the sheet"),
        tongue_w=bk(5.6, "tongue"),
        tongue_h=bk(3.18, "tongue"),
    ),
    material="steel shell, black tongue",
    colour="#8f9094",
    finish="plated",
    standard="usb-b-receptacle",
    maker_part="DKN1237",
    refs=[("M10", "shell and tongue"), ("OWREAR", "real photo")],
    build=["Use the shared USB-B socket."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(dia=bk(12.4, "ring"), protrude=est(0.5, "ring on the sheet", 0.4)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        recess_w=bk(16.0, "hole in the sheet"),
        recess_h=bk(14.6, "hole in the sheet"),
        outer_dia=bk(14.4, "outer circle"),
        step_dia=bk(10.0, "circle"),
        hole_dia=bk(7.4, "hole"),
    ),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    maker_part="DKN1649",
    refs=[("M10", "circles"), ("OWREAR", "real photo")],
    build=["Round black bush with a dark hole and a centre pin."],
)
P.part(
    "power_key",
    "Power key",
    "button",
    dict(
        w=bk(14.13, "key"),
        hgt=bk(9.91, "key"),
        protrude=pl(3.16, "seen from above, out of the rear wall", "M5", 0.4),
        corner_r=bk(0.9, "key"),
    ),
    look=dict(type="switch", style="push_latching"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, no print",
    maker_part="DAC2306",
    motion=dict(kind="press, latches", axis="y", travel_mm=est(3.0, "usual latching power switch", 1.0)),
    refs=[("M10", "key and its frame"), ("OWREAR", "real photo"), ("SM3", "No.25")],
    build=["Rounded box in the frame."],
)
P.part(
    "power_bezel",
    "Frame round the power key",
    "bezel",
    dict(
        w=bk(20.8, "raised frame"),
        hgt=bk(14.6, "raised frame"),
        protrude=pl(4.11, "seen from above, out of the rear wall", "M5", 0.4),
    ),
    dims=dict(
        hole_w=bk(23.0, "hole in the sheet"),
        hole_h=bk(17.8, "hole in the sheet"),
        inner_w=bk(15.6, "opening"),
        inner_h=bk(11.2, "opening"),
    ),
    profile=dict(
        kind="solids",
        base="rear wall",
        c="drw",
        src="M10",
        tol=0.4,
        solids=[
            dict(inset=[[0, 0], [0, 3.4], [0.8, 4.11]], w=20.8, d=14.6, r=1.5),
            dict(box=[15.6, 11.2, 10], r=0.9, at=[0, 0, -1], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#141415",
    finish="satin black",
    refs=[("M10", "frame"), ("OWREAR", "real photo")],
    build=["Raised frame round the key, it guards the key."],
)
P.part(
    "ground_terminal",
    "SIGNAL GND screw",
    "terminal",
    dict(dia=bk(12.6, "knurled screw head", 0.8), protrude=est(5.0, "usual earth screw", 1.5)),
    look=dict(type="terminal", style="ground"),
    dims=dict(recess_dia=bk(14.0, "circle in the drawing")),
    material="metal",
    colour="#a9abae",
    finish="bright metal",
    maker_part="DKE1015",
    refs=[("M10", "circle"), ("OWREAR", "real photo"), ("SM5", "No.5 earth terminal")],
    build=["Knurled round screw head with a slot (est)."],
    unknown=["exact shape of the head"],
)
P.part(
    "lock_plate",
    "Security slot",
    "socket",
    dict(w=bk(3.4, "slot"), hgt=bk(7.4, "slot"), recess=est(4.0, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(ring_dia=bk(22.6, "circle round the slot")),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M10", "slot and circle"), ("OWREAR", "real photo")],
    build=["Rounded slot in the wall."],
)
P.part(
    "phono_switch",
    "LINE / PHONO switch",
    "switch",
    dict(w=bk(8.19, "opening"), hgt=bk(5.35, "opening"), protrude=est(0.4, "ribbed slider just out of the sheet", 0.4)),
    dims=dict(slider_w=bk(2.5, "slider"), slider_h=bk(3.3, "slider"), travel=bk(2.5, "two positions", 0.5)),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black",
    maker_part="DSH1025",
    refs=[("M10", "opening and ribbed slider"), ("OWREAR", "real photo")],
    build=["Rounded opening with a small ribbed slider."],
)
P.part(
    "cord_hook",
    "Cable hook",
    "other",
    dict(w=bk(17.6, "outline"), hgt=bk(18.46, "outline"), protrude=pl(8.51, "seen from above, out of the rear wall", "M5")),
    dims=dict(pocket_w=bk(20.0, "pocket in the wall")),
    look=dict(type="other"),
    material="black plastic",
    colour="#121213",
    finish="satin",
    maker_part="DNK6755",
    profile=dict(
        kind="solids",
        base="rear wall",
        c="est",
        src="M10",
        tol=1.0,
        solids=[
            dict(box=[17.6, 9.4, 3.0], r=1.0, at=[0, 4.5, 0]),
            dict(box=[4.0, 9.6, 8.5], r=0.8, at=[-6.8, -4.4, 0]),
            dict(box=[4.0, 9.6, 8.5], r=0.8, at=[6.8, -4.4, 0]),
            dict(box=[17.6, 2.5, 3.0], r=0.8, at=[0, -8.0, 5.5]),
        ],
    ),
    refs=[("M10", "outline"), ("OWREAR", "real photo"), ("SM3", "No.27 cord hook")],
    build=["Small bridge that holds the adapter cable; one screw."],
    unknown=["exact side outline"],
)
P.part(
    "rear_screw",
    "Screw at the rear",
    "screw",
    dict(dia=bk(6.3, "head"), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(recess_dia=bk(8.0, "hole in the sheet")),
    material="steel, black",
    colour="#151516",
    finish="black, slightly glossy",
    maker_part="BPZ30P080FTB",
    refs=[("M10", "head and hole"), ("OWREAR", "real photo")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)

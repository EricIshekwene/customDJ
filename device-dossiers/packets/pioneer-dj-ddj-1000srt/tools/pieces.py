# ---- 3. pieces: what each physical piece is -----------------------------------------------------------------------------------
# heights in every outline count from the level the piece stands on; that is the top face (53.0 above the desk) unless "base" says otherwise
STEP_D = est(1.0, "how deep the wall panels are sunk; shading of the step on the maker's picture from the front", 0.5)
DECKD = est(1.0, "metal sheet; its edge is hidden in the groove", 0.5)
RIBH = est(0.1, "the divider ribs look level with the plates", 0.3)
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

P.part(
    "upper_case",
    "Upper case with all four walls",
    "chassis",
    dict(w=W, d=D, h=round(HF - 2.3, 2)),
    dims=dict(
        top_edge_r=fr(2.0, "round edge between the top face and both ends"),
        edge_chamfer=fr(
            1.25,
            "front and rear edges all round: second line inside the outline; the same cut stands at the four corners in plan",
        ),
        kink_above_desk=fr(22.35, "where the upright end turns into the slope, 4 mm radius"),
        end_slope_deg=fr(35.75, "straight part from (1.64, 19.1) to (22.35, 4.19)", 0.4),
        slope_foot_x=fr(28.2, "where the slope runs out into the flat underside, 10 mm radius"),
        end_seam_above_desk=photo(19.2, "USEDR", "seam between upper and bottom case on the end wall", 0.6),
        wall_thickness=photo(2.4, "BOTTOM", "front and rear wall seen from below", 0.4),
        panel_step_top=fr(5.0, "outer line of the sunk wall panel under the top face"),
        panel_step_ends=fr(4.97, "outer line of the sunk wall panel"),
        panel_step_bottom=fr(5.0, "outer line of the sunk wall panel above the wall's edge"),
        panel_step_w=fr(1.5, "slanted step between the two lines"),
        panel_step_d=STEP_D,
        rim_w=top(2.5, "matt rim round the face plates"),
        groove_w=top(1.0, "dark groove between rim and plates"),
        rib_w=top(1.1, "grey rib between two plates"),
    ),
    profile=dict(
        kind="solids",
        base="desk level",
        c="drw",
        src="M36",
        tol=0.3,
        solids=[
            dict(pts=whole(END + EDGE), d=DF, within=[dict(xy=PLANXY, h=60.0), dict(pts=SIDEYZ, d=720.0, turn=90)]),
            dict(box=[720.0, 348.5, 20.2], at=[0, 0, -1.0], cut=True),
            *[
                dict(pts=whole(mixed(PAN0, PAN1, t)), d=round(2 * (t + 1 / 6) * float(STEP_D), 2), at=[0, y, 0], cut=True)
                for y in (-D2, D2)
                for t in (1 / 6, 0.5, 5 / 6)
            ],
            dict(box=[702.88, 348.4, 9.0], r=1.2, at=[0, 0, HF - 1.6], cut=True),
            dict(box=[699.0, 344.5, 20.0], r=1.0, at=[0, 0, HF - 14.0], cut=True),
            *[
                dict(box=[1.12, 346.6, round(14.0 + float(RIBH), 2)], at=[round(x - W2, 2), 0.1, HF - 14.0], colour="#3b3b3d")
                for x in (244.94, 463.0)
            ],
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#19191a",
    finish="fine matt grain",
    maker_part="DNK6888",
    detail=[
        "One piece: top frame, front, rear and both upright ends. The ends stand upright down to 22.4 mm above the desk, then turn into a 35.75 degree slope that belongs to the bottom case.",
        "Front and rear edges are cut at 45 degrees, 1.25 mm, all round the outline; the edge above the ends is round, 2 mm.",
        "Front and rear wall carry a sunk panel (front_sheet, rear_sheet) with a slanted step 1.5 mm wide that follows the outline 5 mm inside it.",
        "Round the face plates runs a matt rim 2.5 mm wide, then a dark groove 1 mm wide. Between the plates stands a grey rib 1.1 mm wide with a dark gap of 0.9 mm on both sides.",
    ],
    refs=[
        ("M36", "front outline, chamfer line, sunk panel"),
        ("USEDL", "left end, real photo: grain, seam, maker's word"),
        ("USEDR", "right end, real photo"),
        ("HIGH", "front wall and rim"),
        ("SV6", "No.4, the control panel on its own"),
    ],
    build=[
        "Extrude the front outline over the depth, cut the front, rear and corner edges at 45 degrees.",
        "Hollow it from below between the walls; the bottom case fills that room.",
        "Sink the wall panels front and rear.",
        "Cut the room for the three face plates; leave the two grey ribs.",
        "Openings of the cover come from the pieces in assembly.json.",
    ],
    unknown=["real wall thickness inside", "depth of the sunk wall panels (estimated)"],
)
GRIPXY = rr(
    [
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
)
P.part(
    "bottom_case",
    "Bottom case",
    "chassis",
    dict(w=round(WF - 2 * 2.36, 2), d=photo(348.5, "BOTTOM", "between the front and the rear wall", 1.0), h=round(19.2 - 2.0, 2)),
    dims=dict(
        seam_above_desk=photo(19.2, "USEDR", "seam on the end wall", 0.6),
        proud_of_walls=fr(0.3, "it stands 0.3 below and outside the edge of the walls"),
        slope_deg=fr(35.75, "same slope as the wall outline", 0.4),
        grip_w_outside=photo(104.9, "BOTTOM", "opening of the finger grip in the slope, front to rear", 1.5),
        grip_w_inside=photo(88.0, "BOTTOM", "grip at its inner end", 3.0),
        grip_inner_end_x=photo(38.0, "BOTTOM", "inner end of the grip from the end of the unit", 1.5),
        grip_ceiling_above_desk=est(14.7, "upper edge of the grip on the straight end photos", 0.8),
        grip_rib_pitch=photo(4.5, "BOTTOM", "three thin ribs in the grip", 0.6),
        screw_hole_dia=photo(8.6, "BOTTOM", "20 round holes", 0.7),
        screw_hole_depth=est(10.0, "the screws sit deep in the holes", 4.0),
        foot_pocket_w=photo(40.8, "BOTTOM", "pocket round each foot", 0.7),
        foot_pocket_d=photo(20.8, "BOTTOM", "pocket round each foot", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="desk level",
        c="drw",
        src="M36",
        tol=0.3,
        solids=[
            dict(pts=whole(BASE), d=348.4),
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
    finish="fine matt grain",
    maker_part="DNK6747",
    detail=[
        "From the ends it is seen as the sloped lower part; the walls of the upper case stand in front of it and behind it.",
        "Each slope has a finger grip in the middle with a flat ceiling and three thin ribs.",
        "Underside: flat, 20 round screw holes, five pockets with oblong feet, the rating label at the rear near the right-hand side of the player. No vents.",
    ],
    refs=[
        ("BOTTOM", "whole underside: holes, feet, grips, label"),
        ("USEDR", "right end: slope and grip"),
        ("SV1", "No.9, the bottom case"),
        ("M36", "its outline below the front wall"),
    ],
    build=[
        "Extrude the lower outline between the two walls.",
        "Cut the two grips and leave the ribs.",
        "Drill the 20 holes, sink the five foot pockets.",
        "Add the feet, the screws and the rating label.",
    ],
    unknown=["depth of the screw holes", "ribs inside"],
)
P.part(
    "top_cover",
    "Top cover: the three face plates",
    "plate",
    dict(w=pl(701.05, "x 3.5 to 704.55, outer edges of the two deck plates"), d=pl(346.5, "y 3.5 to 350.0"), h=DECKD),
    dims=dict(
        left_plate_x0=pl(3.5, "edge"),
        left_plate_x1=pl(243.5, "edge"),
        mixer_plate_x0=top(246.4, "edge"),
        mixer_plate_x1=top(461.4, "edge"),
        right_plate_x0=top(464.4, "edge"),
        right_plate_x1=pl(704.55, "edge"),
        plates_y0=pl(3.5, "edge"),
        plates_y1=pl(350.0, "edge"),
        mixer_edge_bevel=top(0.5, "light line along the left edge of the mixer plate", 0.2),
    ),
    look=dict(type="plate"),
    material="metal sheet; the mixer sheet with a gloss black print",
    colour="#1d1d1e decks, #08080a mixer",
    finish="decks black and brushed from left to right, mixer mirror-like gloss black",
    maker_part="DAH3290 left, DAH3292 mixer, DAH3291 right",
    detail=[
        "Three separate sheets: left deck, mixer, right deck; between them the ribs of the upper case show (divider_gap opens the cover there).",
        "The deck sheets show fine hairlines from left to right and turn grey where a lamp stands over them; the mixer sheet mirrors like glass.",
        "Fields of fine grey dots are printed on the mixer sheet behind the section names.",
    ],
    refs=[
        ("M1", "outlines and every opening"),
        ("TOP", "brushed decks, gloss mixer, ribs"),
        ("OFFL", "left plate, real photo in room light"),
        ("OFFM", "mixer plate, real photo"),
        ("SV6", "No.5, 6 and 8, the three sheets"),
    ],
    build=[
        "Three flat sheets.",
        "Cut one opening for every control from assembly.json.",
        "Brushed normal map along x on the decks, clear gloss on the mixer.",
        "Print everything from the printing list.",
    ],
    unknown=["thickness of the sheets"],
)
P.part(
    "divider_gap",
    "Gap between two face plates",
    "strip",
    dict(
        w=top(2.9, "from plate edge to plate edge"),
        d=pl(346.4, "whole depth of the plates"),
        h=est(0.05, "only the opening counts", 0.05),
    ),
    dims=dict(opening_w=top(2.9, "from plate edge to plate edge"), opening_d=pl(346.4, "whole depth of the plates")),
    profile=dict(
        kind="solids", base="13 mm below the top face", c="est", src="TOP", tol=0.5, solids=[dict(box=[2.6, 346.0, 0.05])]
    ),
    look=dict(type="gap"),
    material="empty room, dark floor",
    colour="#020202",
    finish="matt black",
    refs=[("TOP", "dark lines on both sides of the grey rib"), ("OFFM", "the same line, real photo")],
    build=["Leave the gap open; the grey rib of the upper case stands in its middle."],
)
P.part(
    "front_sheet",
    "Front face sheet",
    "panel",
    dict(
        w=fr(695.0, "inner line of the wall panel"),
        hgt=fr(37.7, "inner line of the wall panel"),
        protrude=est(0.3, "thin sheet on the floor of the sunk panel", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="floor of the sunk wall panel",
        c="drw",
        src="M36",
        tol=0.3,
        solids=[dict(xy=rr([(x, 27.65 - z) for x, z in whole(PAN1)][::-1]), h=0.3)],
    ),
    look=dict(type="label"),
    material="plastic sheet (est)",
    colour="#0a0a0b",
    finish="gloss black",
    maker_part="DEC3865",
    detail=["Lower corners cut off along the slope of the ends.", "Only the word PHONES and two makers' names stand on it."],
    refs=[
        ("M36", "outline of the sunk panel"),
        ("FPHONES", "gloss sheet with the sockets, real photo"),
        ("USEDFRONT", "whole front, real photo"),
        ("SV6", "No.32"),
    ],
    build=["Flat sheet with the outline of the inner panel line; two round holes for the sockets."],
)
P.part(
    "rear_sheet",
    "Rear face sheet",
    "panel",
    dict(
        w=bk(695.0, "inner line of the wall panel"),
        hgt=bk(37.7, "inner line of the wall panel"),
        protrude=est(0.3, "thin sheet on the floor of the sunk panel", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="floor of the sunk wall panel",
        c="drw",
        src="M38",
        tol=0.3,
        solids=[dict(xy=rr([(x, 27.65 - z) for x, z in whole(PAN1)][::-1]), h=0.3)],
    ),
    look=dict(type="label"),
    material="plastic sheet (est)",
    colour="#101011",
    finish="satin black with white and light grey print",
    maker_part="DEC3866",
    refs=[
        ("M38", "outline, every hole and all printing"),
        ("USEDREAR", "the sheet, real photo"),
        ("REAR", "maker picture straight on"),
        ("SV6", "No.33"),
    ],
    build=["Flat sheet that fills the sunk panel; holes for every socket; behind them the bare metal plate DNH3341 shows."],
)
P.part(
    "foot",
    "Foot pad",
    "foot",
    dict(
        w=photo(40.0, "BOTTOM", "long side, left to right; 40.0 wide in the front drawing too", 0.5),
        d=photo(20.0, "BOTTOM", "short side, front to rear", 0.5),
        h=est(3.0, "2.0 stand out of the case, the rest sits in its pocket", 0.6),
        corner_r=photo(1.5, "BOTTOM", "corners", 0.5),
    ),
    dims=dict(stands_out=fr(2.0, "corner feet, desk to the bottom case")),
    look=dict(type="foot"),
    material="rubber sheet (est)",
    colour="#0c0c0d",
    finish="matt",
    maker_part="DEC3534",
    detail=["Five: one near each corner and one in the middle, which ends 1 mm above the desk."],
    refs=[("BOTTOM", "five oblong feet"), ("M36", "corner feet 40 mm wide"), ("SV1", "No.11, flat oblong sheets")],
    build=["Flat oblong pad with small round corners in its pocket."],
)
P.part(
    "bottom_screw",
    "Screw of the bottom case",
    "screw",
    dict(dia=est(5.5, "head of a 3 mm tapping screw (BPZ30P120FTB)", 0.6), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel, black",
    colour="#141415",
    finish="black",
    maker_part="BPZ30P120FTB (18), BBZ30P080FTB (2)",
    refs=[("SV1", "No.35, 18 screws, and No.33, 2 screws"), ("BOTTOM", "screws deep in their holes")],
    build=["Pan head with a cross recess at the ground of its hole."],
    unknown=["real head size"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=photo(134.0, "BOTTOM", "outer edge", 1.0), d=photo(68.6, "BOTTOM", "outer edge", 1.0), h=est(0.1, "sticker", 0.05)),
    profile=dict(
        kind="solids",
        base="underside of the bottom case",
        c="photo",
        src="BOTTOM",
        tol=1.0,
        solids=[dict(box=[134.0, 68.6, 0.1], r=1.0)],
    ),
    look=dict(type="label"),
    material="printed foil",
    colour="#0b0b0c",
    finish="satin black with small white print",
    refs=[("BOTTOM", "place"), ("RATING", "print")],
    detail=["Model name, DC 12 V, maker's address and approval signs in small white letters; leave them as a blank zone."],
    build=["Thin black sticker, blank."],
)

# -- jog ------------------------------------------------------------------------------------------------------------------
RIM = rr([(88.0, -1.3), (102.6, -1.3), (101.5, 0.0), (86.9, 15.01), (70.0, 15.01), (70.0, 12.0), (86.0, 0.0), (88.0, -1.3)])
DENTR = 94.2  # middle of a dent on the 45 degree face


def dents():
    """24 round-bottomed dents in the 45 degree face: each a flat ball, cut square to the face"""
    out = []
    for k in range(24):
        a = 15.0 * k
        n = (0.7071 * sin(a), -0.7071 * cos(a), 0.7071)  # outward normal of the cone there
        q = 17.0  # radius of the round cut; 2.2 deep gives an opening about 16.7 across
        c = (DENTR * sin(a) + n[0] * (q - 2.2), -DENTR * cos(a) + n[1] * (q - 2.2), 7.3 + n[2] * (q - 2.2))
        out.append(dict(ball=2 * q, at=[round(c[0], 2), round(c[1], 2), round(c[2] - q, 2)], cut=True))
    return out


P.part(
    "jog_ring",
    "Silver ring round the jog",
    "ring",
    dict(dia=top(216.8, "outer edge of the silver ring", 0.3), h=est(0.3, "its outer edge lies about level with the plate", 0.3)),
    dims=dict(
        opening_dia=pl(218.06, "hole in the plate, outer circle"),
        inner_dia=pl(207.96, "inner edge of the silver ring, second circle"),
        hole_dia=pl(205.76, "third circle: edge of the dark gap to the rim"),
        slope_depth=est(
            1.6, "how far it falls toward the jog; the rear half looks wide and the front half thin on the real photo", 0.8
        ),
    ),
    profile=dict(
        kind="solids",
        base="3 mm below the top face",
        c="est",
        src="M1",
        tol=0.8,
        solids=[dict(rz=rr([(103.98, 0.0), (108.4, 0.0), (108.4, 3.0), (107.9, 3.05), (103.98, 1.4), (103.98, 0.0)]))],
    ),
    look=dict(type="ring", style="satin silver"),
    material="aluminium (est)",
    colour=SILVER,
    finish="satin silver, falls toward the jog",
    refs=[
        ("M1", "circles round the jog"),
        ("OFFL", "silver ring, real photo"),
        ("BAG", "silver ring at an angle, real photo"),
        ("TOP", "bright band between radius 104.0 and 108.4"),
    ],
    detail=["This ring is silver on the SRT. A black gap of 0.6 mm divides it from the plate, a gap of 1.4 mm from the rim."],
    build=["Turned ring with a slope that falls toward the jog.", "Dark gaps on both sides."],
    unknown=["exact slope"],
)
P.part(
    "jog_rim",
    "Jog wheel, rim with finger dents",
    "jog",
    dict(
        dia=fr(203.0, "outline at the level of the plate"),
        top_dia=fr(173.8, "upper edge of the slope"),
        h=fr(15.01, "upper edge of the slope"),
        recess_dia=pl(218.06, "outer circle of the ring"),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped display_centre",
        top_finish="satin",
        top_color="#101011",
        rim_color="#1a1a1b",
        hub_color="#050505",
        scallops=24,
        scallop_len_mm=18.0,
        display_dia=80.09,
    ),
    dims=dict(
        slope_deg=fr(45.0, "side of the rim", 0.5),
        dent_count=pl(24, "dents, one every 15 degrees", 0),
        dent_w=fr(16.65, "across the rim direction", 0.3),
        dent_len=fr(18.0, "along the slope, height 0.75 to 13.5", 0.4),
        dent_centre_radius=pl(94.7, "centre seen from above", 0.3),
        dent_depth=est(2.2, "shading of the dents on the pictures", 0.8),
        bumps_between_two_dents=pl(3, "raised dots", 0),
        bump_dia=fr(3.5, "raised dots", 0.3),
        bump_h=est(0.5, "raised dots", 0.3),
        bump_low=fr(2.12, "height of the lowest dot, 9.0 degrees behind a dent"),
        bump_mid=fr(7.25, "height of the middle dot, 7.5 degrees"),
        bump_high=fr(12.4, "height of the highest dot, 6.0 degrees"),
        gap_to_ring=pl(1.4, "radius 101.5 to 102.9"),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M36",
        tol=0.3,
        solids=[dict(rz=RIM)] + dents(),
        dots=[
            dict(r=99.8, count=24, dia=3.5, top_dia=2.7, z=2.12, lean_deg=45, rise=0.5, first_deg=9.0),
            dict(r=94.7, count=24, dia=3.5, top_dia=2.7, z=7.25, lean_deg=45, rise=0.5, first_deg=7.5),
            dict(r=89.5, count=24, dia=3.5, top_dia=2.7, z=12.4, lean_deg=45, rise=0.5, first_deg=6.0),
        ],
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="matt black",
    maker_part="DNK4068",
    detail=[
        "The side is a 45 degree cone from 203 mm at the plate to 173.8 mm at 15 mm height; it reaches 1.3 mm below the plate.",
        "24 oval dents with a round bottom; between two dents three raised dots stand in a slanting row (6.0, 7.5 and 9.0 degrees from the dent before).",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("M36", "side outline, dents and dots"),
        ("M1", "24 dents from above"),
        ("BAG", "dents and dots at an angle, real photo"),
        ("JOGCU", "dents and dots close up"),
        ("SV8", "No.13"),
    ],
    build=["Revolve the side outline.", "Cut 24 round-bottomed oval dents.", "Add the three slanting rows of dots."],
    unknown=["depth of a dent (estimated)"],
)
P.part(
    "jog_body",
    "Jog wheel, clear edge ring",
    "jog",
    dict(dia=fr(170.8, "outline above the rim"), h=fr(3.02, "15.01 to 18.03 above the top face")),
    dims=dict(
        inner_dia=pl(165.77, "inner circle: edge of the plate"),
        upright_h=fr(1.75, "upright part of the edge"),
        top_dia=fr(168.0, "top of the edge"),
    ),
    profile=dict(
        kind="solids",
        base="15.0 above the top face",
        c="drw",
        src="M36",
        tol=0.2,
        solids=[dict(rz=rr([(82.9, 0.0), (85.4, 0.0), (85.4, 1.75), (84.0, 3.02), (82.9, 3.02), (82.9, 0.0)]))],
    ),
    look=dict(type="ring", style="gloss"),
    material="clear plastic over black",
    colour="#3a3a3e",
    finish="polished; dark with bright lines of light, chrome-like on the maker's picture",
    maker_part="DXA2159",
    detail=["Only the rim of the clear jog body shows: 2.5 mm wide from above with a slanted, polished edge."],
    refs=[
        ("M36", "side outline above the rim"),
        ("BAG", "dark polished edge with a bright line, real photo"),
        ("TOP", "bright ring from above"),
        ("SV8", "No.12"),
    ],
    build=["Revolve the outline.", "Clear glossy material with strong edge light."],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate",
    "jog",
    dict(dia=pl(165.77, "inner circle of the edge ring"), h=est(0.5, "thin sheet", 0.3)),
    dims=dict(inner_dia=pl(80.09, "display window")),
    look=dict(type="jog_plate"),
    profile=dict(
        kind="solids",
        base="17.5 above the top face",
        c="est",
        src="M36",
        tol=0.4,
        solids=[dict(rz=[[40.05, 0.0], [82.88, 0.0], [82.88, 0.5], [40.05, 0.5], [40.05, 0.0]])],
    ),
    material="plastic sheet",
    colour="#101011",
    finish="black with fine concentric grooves; a soft leather-like shine in room light, fan-shaped highlights like a record on the maker's picture",
    maker_part="DAH2679",
    refs=[("TOP", "black grooved plate"), ("OFFL", "plate in room light, real photo"), ("SV8", "No.11")],
    build=["Flat ring.", "Fine concentric grooves about 0.5 mm apart (est)."],
    unknown=["pitch of the grooves", "thickness"],
)
P.part(
    "jog_window",
    "Jog display window",
    "lens",
    dict(dia=pl(80.09, "circle of the window"), h=est(0.5, "level with the plate", 0.3)),
    look=dict(type="lens"),
    material="clear acrylic, printed from behind",
    colour="#050506",
    finish="mirror gloss",
    maker_part="DAH3189",
    dims=dict(
        glass_dia=pl(66.59, "second circle: inside it the display and two dark grey fields show, outside it black"),
        field_edge_from_centre=top(14.2, "straight edges of the grey fields above and below the middle"),
        middle_opening_dia=top(49.8, "round opening between the two fields", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="17.5 above the top face",
        c="drw",
        src="M1",
        tol=0.3,
        solids=[
            dict(cyl=[80.0, 0.45]),
            dict(
                cyl=[66.59, 0.06],
                at=[0, 0, 0.42],
                colour="#2b2b2c",
            ),
            dict(cyl=[49.8, 0.08], at=[0, 0, 0.42], colour="#0a0b0d"),
            dict(box=[66.0, 28.4, 0.08], at=[0, 0, 0.42], colour="#0a0b0d", within=dict(cyl=[66.59, 1.0])),
        ],
    ),
    refs=[
        ("M1", "circles of the window"),
        ("OFFL", "window with all lights off: grey display between two dark fields, real photo"),
        ("TOP", "lit display"),
        ("SV8", "No.35"),
    ],
    detail=[
        "Printed from behind: a black rim, and inside it two dark grey fields (above and below) with straight edges 14.2 mm from the middle and a round opening 49.8 mm wide between them.",
        "The words DECK and MODE with two arcs each are white print and stay visible with the lights off; 3, 1 (2, 4), SLIP and VINYL only light up.",
    ],
    build=["Flat gloss disc.", "Dark grey fields with the two straight edges.", "Print from the printing list."],
)
P.part(
    "jog_display",
    "Jog display",
    "display",
    dict(dia=top(49.8, "round middle", 0.3), h=est(0.05, "picture seen through the window", 0.05)),
    look=dict(type="display", style="lcd", accent="#dfe3e6"),
    dims=dict(
        side_wings_to_dia=pl(66.59, "the picture runs on to both sides, 28.4 mm high"),
        ring_outer_dia=top(49.8, "position ring", 0.3),
        ring_inner_dia=top(43.2, "position ring", 0.3),
        hub_dia=top(6.3, "grey hub of the needle", 0.2),
        needle_w=top(2.9, "white needle", 0.3),
    ),
    material="colour LCD behind the window",
    colour="#050507 lit background, #77715f switched off",
    finish="lit",
    maker_part="DWX4141",
    profile=dict(
        kind="solids",
        base="18.0 above the top face",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[
            dict(cyl=[49.8, 0.03], colour="#5b5b5d", glow=0.4),
            dict(cyl=[43.2, 0.04], colour="#050507"),
            dict(box=[2.9, 21.0, 0.05], at=[8.9, -5.1, 0], turn=60, colour="#f4f4f4", glow=1.0),
            dict(cyl=[6.3, 0.06], colour="#b4b4b4", glow=0.5),
            *[
                dict(box=[7.0, 28.4, 0.03], at=[s * 29.6, 0, 0], colour="#c4c4c4", glow=0.6, within=dict(cyl=[66.59, 1.0]))
                for s in (1, -1)
            ],
        ],
    ),
    light=dict(colour="#f4f4f4", where="own generic picture: position ring, needle, tempo, time; never the maker's screen"),
    refs=[
        ("M26", "what the display shows, part by part"),
        ("TOP", "lit display from above"),
        ("BAG", "display with its start picture, real photo"),
        ("OFFL", "display switched off, real photo"),
    ],
    build=[
        "Emissive picture in the round middle and the two side wings.",
        "Draw an own generic screen (needle, ring, time, tempo), never a copy.",
    ],
)

# -- knobs ----------------------------------------------------------------------------------------------------------------
SKIRT = [[3.0, 0.0], [3.0, 1.18], [8.0, 1.18], [8.0, 2.42]]
KN1 = SKIRT + [
    [6.9, 2.92],
    [6.79, 4.10],
    [6.66, 4.83],
    [6.50, 6.64],
    [6.36, 8.44],
    [6.24, 10.25],
    [6.12, 12.06],
    [6.03, 13.86],
    [5.97, 15.72],
    [5.6, 16.22],
]
KN2 = SKIRT + [
    [6.75, 3.02],
    [6.66, 4.14],
    [6.50, 5.22],
    [6.31, 7.58],
    [6.14, 9.93],
    [5.99, 12.29],
    [5.85, 14.65],
    [5.74, 17.01],
    [5.65, 19.42],
    [5.35, 19.92],
]
KN3 = [[3.0, 0.0], [3.0, 1.2], [6.9, 1.2], [6.85, 4.0], [6.42, 16.77], [5.45, 17.74]]
PTR_W = 1.2


def pointer(prof, h, z0, w=PTR_W, rise=0.5, back=0.5):
    """white rib: from 0.5 mm behind the middle over the flat top to the edge, then down the leaning side to the flange"""
    side = [q for q in prof if q[1] >= z0]
    r1 = side[-1][0]
    out = [
        dict(
            box=[w, round(r1 + back + 0.25, 2), rise + 0.4],
            r=round(w * 0.45, 2),
            at=[0, round(-(r1 - back + 0.25) / 2, 2), round(h - 0.4, 2)],
            colour="#f2f2f2",
        )
    ]
    band = rr([(-(r + 0.3), z) for r, z in side] + [(-(r - 0.8), z) for r, z in side[::-1]])
    return out + [dict(pts=band, d=round(w * 1.12, 2), turn=90, colour="#f2f2f2")]


def knob(id, name, prof, h, body, topd, skirt, rise, partno, count_note, refs, solids, n=12, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(dia=body, skirt_dia=skirt, h=h, top_dia=topd),
        look=dict(
            dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2b", body_color="#101011", ribs=n),
            **kw.pop("look", {}),
        ),
        dims=dict(
            dict(
                pointer_w=top(PTR_W, "flat of the white rib", 0.1),
                pointer_foot_w=fr(1.39, "white rib at its foot"),
                pointer_starts_behind_centre=top(0.5, "inner end of the white rib lies on the player's side of the middle", 0.15),
                pointer_rises_above_cap=fr(rise, "rib above the flat top", 0.15),
                gap_under_skirt=fr(1.18, "underside of the flange above the plate"),
                flute_count=top(n, "dents of the edge counted", 0),
                flute_first_deg=top(0, "one flute lies under the pointer, then every 30 degrees", 2),
                flute_w=fr(2.0, "round flutes", 0.3),
                flute_depth=top(0.35, "edge of the flat top goes in and out by this much", 0.1),
            ),
            **kw.pop("dims", {}),
        ),
        profile=dict(kind="solids", base="top face", c="drw", src="M36", tol=0.2, solids=solids),
        material=kw.pop("material", "plastic"),
        colour=kw.pop("colour", "#101011"),
        finish=kw.pop("finish", "matt black, grey bloom on the flat top, glossy edge of the flange, white pointer"),
        maker_part=partno,
        motion=kw.pop("motion", dict(kind="rotate", axis="z", range_deg=pl(300, "end marks at -150 and 150 degrees", 1))),
        mount="push fit on a 6 mm shaft (est)",
        refs=refs,
        detail=kw.pop("detail", []) + [count_note],
        build=kw.pop(
            "build",
            [
                "Revolve the side outline.",
                "Cut 12 shallow round flutes, the first one under the pointer.",
                "Add the white pointer rib over the top and down the side to the flange.",
            ],
        ),
        unknown=["shaft bore"],
        **kw,
    )


knob(
    "knob_small",
    "Knob, 16 mm high (TRIM, MIC, MASTER, BOOTH, SAMPLER, HEADPHONES)",
    KN1,
    fr(16.22, "flat top"),
    fr(13.8, "body above the flange"),
    fr(11.2, "flat top at the ridges", 0.3),
    fr(16.0, "flange"),
    0.52,
    "DAA1432",
    "13 on the unit.",
    [
        ("M36", "side outline"),
        ("SV1", "No.12, 7 and 6 pieces"),
        ("TOP", "flat top, flutes, pointer"),
        ("BAG", "knobs from the side, real photo"),
        ("OFFM", "real photo from above"),
    ],
    [dict(rz=KN1)] + flutes(6.3, 3.4, 16.6) + pointer(KN1, 16.22, 2.9),
)
knob(
    "knob_eq",
    "Knob, 20 mm high (HI, MID, LOW)",
    KN2,
    fr(19.92, "flat top"),
    fr(13.5, "body above the flange"),
    fr(10.7, "flat top at the ridges", 0.3),
    fr(16.0, "flange"),
    0.48,
    "DAA1433",
    "12 on the unit, 3.7 mm taller than the others.",
    [
        ("M36", "side outline"),
        ("SV1", "No.13, 12 pieces"),
        ("TOP", "flat top, flutes, pointer"),
        ("BAG", "taller knobs, real photo"),
        ("OFFM", "real photo from above"),
    ],
    [dict(rz=KN2)] + flutes(6.05, 3.6, 20.3) + pointer(KN2, 19.92, 2.9),
)
knob(
    "knob_level_depth",
    "BEAT FX LEVEL/DEPTH knob",
    KN2,
    fr(19.92, "flat top"),
    fr(13.5, "body above the flange"),
    fr(10.7, "flat top at the ridges", 0.3),
    fr(16.0, "flange"),
    0.48,
    "DAA1434",
    "One on the unit; same outline as the EQ knobs.",
    [
        ("M36", "side outline"),
        ("SV1", "No.17"),
        ("BAG", "knob in front of the two selectors, real photo"),
        ("OFFM", "real photo from above"),
    ],
    [dict(rz=KN2)] + flutes(6.05, 3.6, 20.3) + pointer(KN2, 19.92, 2.9),
)
knob(
    "knob_color",
    "COLOR knob",
    KN3,
    fr(17.74, "flat top"),
    fr(12.84, "body under the bevel"),
    fr(10.9, "flat top"),
    fr(13.8, "widest place near the plate", 0.6),
    0.46,
    "DAA1386",
    "Four on the unit; no flange.",
    [
        ("M36", "side outline of the upper part"),
        ("SV1", "No.14"),
        ("TOP", "spun metal top"),
        ("COLCU", "knob at an angle, close up"),
        ("BAG", "real photo"),
    ],
    [dict(rz=KN3)]
    + flutes(6.75, 0.8, 16.77)
    + [dict(cyl=[10.9, 0.04], at=[0, 0, 17.72], colour="#4c4c4f", metal=True)]
    + pointer(KN3, 17.74, 1.2),
    finish="gloss black fluted body with a slanted edge, dark spun metal top with fan-shaped highlights, white pointer",
    look=dict(style="knob_pointer fluted metal"),
    detail=["The lower part is hidden behind the faders in every elevation; its foot is taken as wide as the widest place seen."],
)
SELBODY = rr([(3.0, 0.0), (3.0, 1.18), (8.05, 1.18), (8.05, 2.42), (7.4, 3.3)])
SELBAR = rr(
    [
        (-7.3, 3.2),
        (-6.0, 4.6),
        (-5.0, 6.8),
        (-4.2, 10.0),
        (-3.5, 14.5),
        (-2.9, 19.93),
        (2.9, 19.93),
        (3.5, 14.5),
        (4.2, 10.0),
        (5.0, 6.8),
        (6.0, 4.6),
        (7.3, 3.2),
    ]
)
SELROUND = rr([(7.3, 0.0), (7.3, 3.6), (7.05, 9.0), (6.7, 18.0), (6.3, 19.3), (5.4, 19.93)])


def selector(id, name, partno, note, refs, count, step, first):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=fr(14.6, "body above the flange"),
            skirt_dia=fr(16.1, "flange"),
            h=fr(19.93, "top of the bar"),
            top_dia=fr(10.8, "length of the bar's flat top", 0.4),
        ),
        look=dict(type="rotary_switch", style="smooth bar", cap_color="#151516", body_color="#0d0d0e"),
        dims=dict(
            bar_top_w=photo(5.8, "COLCU", "flat strip on the top of the bar", 0.4),
            line_w=top(1.25, "white line", 0.1),
            line_top_h=fr(20.4, "white line above the bar"),
            gap_under_skirt=fr(1.18, "underside of the flange above the plate"),
            positions=pl(count, "names round the knob counted", 0),
            step_deg=pl(step, "between two names", 1.0),
            first_position_deg=pl(first, "from the rear edge, clockwise", 1.5),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="M36",
            tol=0.4,
            solids=[
                dict(rz=SELBODY),
                dict(pts=SELBAR, d=17.0, within=dict(rz=SELROUND)),
                dict(box=[1.25, 5.9, 0.8], r=0.5, at=[0, -2.6, 19.6], colour="#f2f2f2"),
                dict(
                    pts=rr([(-(r + 0.25), z) for r, z in SELROUND[1:]] + [(-(r - 0.8), z) for r, z in SELROUND[1:][::-1]]),
                    d=1.4,
                    turn=90,
                    colour="#f2f2f2",
                ),
            ],
        ),
        material="plastic",
        colour="#0d0d0e",
        finish="satin black; white line from the middle of the top over the end and down to the flange",
        maker_part=partno,
        motion=dict(kind="rotate in steps", axis="z", steps=count, step_deg=step),
        mount="push fit on the switch shaft (est)",
        detail=[
            "A round foot with a handle bar across it: flat strip on top, the two long sides fall steeply and run out in a hollow curve on the foot.",
            note,
        ],
        refs=refs,
        build=[
            "Revolve the foot with its flange.",
            "Extrude the bar's cross-section and cut it to the round body.",
            "White line from the middle over the end and down.",
        ],
        unknown=["exact curve between bar and foot"],
    )


selector(
    "knob_fx_select",
    "BEAT FX select switch",
    "DAA1205",
    "14 positions.",
    [("M36", "side outline"), ("M28", "place and names"), ("COLCU", "selector from above, close up"), ("SV1", "No.15")],
    14,
    22.5,
    -146.25,
)
selector(
    "knob_ch_select",
    "BEAT FX channel select switch",
    "DAA1213",
    "7 positions: SP, MIC, 3, 1, 2, 4, MST.",
    [("M36", "side outline"), ("M28", "place and names"), ("MIXCU", "selector close up"), ("SV1", "No.16")],
    7,
    30,
    -105,
)
BRW = rr([(8.95, 0.0), (8.95, 8.6), (8.85, 11.5)])
P.part(
    "browse_knob",
    "Rotary selector (browse dial), press to load",
    "encoder",
    dict(dia=fr(17.9, "outline"), h=fr(12.74, "flat top"), top_dia=fr(14.7, "flat top")),
    look=dict(type="encoder", style="large fluted metal", cap_color=SILVER, body_color="#111112", ribs=12),
    dims=dict(
        flute_count=top(12, "dents counted", 0),
        flute_w=fr(2.8, "round flutes", 0.3),
        flute_top_h=fr(12.07, "round upper end of a flute"),
        flute_depth=top(0.65, "edge seen from above", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M36",
        tol=0.2,
        solids=[dict(rz=BRW), dict(rz=rr([(8.85, 11.5), (7.35, 12.74)]), colour="#d3d4d7", metal=True)][:1]
        + [dict(rz=rr([(8.93, 11.2), (8.85, 11.5), (7.35, 12.74)]), colour="#d3d4d7", metal=True)]
        + flutes(8.95, 0.5, 12.07, 12, 2.8, 0.65),
    ),
    material="plastic body with an aluminium top",
    colour="#111112 side, #d3d4d7 top",
    finish="gloss black fluted side; bright spun silver top with a silver slanted edge that follows the flutes; no pointer",
    maker_part="DAA1399",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    refs=[
        ("M36", "side outline with 12 flutes"),
        ("BAG", "dial at an angle: silver top, black side, real photo"),
        ("OFFL", "real photo from above"),
        ("TOP", "spun top"),
        ("SV1", "No.19"),
    ],
    build=["Revolve the outline.", "Cut 12 round flutes up to 12.07 mm.", "Silver top and slanted edge, spun."],
    unknown=["steps per turn"],
)
P.part(
    "browse_ring",
    "Dished ring round the browse dial",
    "ring",
    dict(dia=pl(26.7, "outer circle"), h=est(0.1, "level with the plate", 0.2)),
    dims=dict(
        opening_dia=pl(26.7, "hole in the plate"),
        dish_outer_dia=pl(23.46, "circle where the slope begins"),
        dish_inner_dia=pl(20.2, "circle where the slope ends"),
        hole_dia=pl(18.99, "hole round the dial"),
        depth=est(1.6, "shading of the slope on the pictures", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="2.5 mm below the top face",
        c="est",
        src="M1",
        tol=0.8,
        solids=[dict(rz=dish(10.1, 13.3, 9.5, 1.6, 1.57))],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss black, dished",
    refs=[
        ("M1", "circles round the dial"),
        ("BAG", "ring in front of the dial, real photo"),
        ("TOP", "ring with light on its slope"),
    ],
    build=["Ring that slopes down to the dial."],
    unknown=["depth"],
)
JA = rr([(6.3, 0.0), (6.3, 1.5), (6.15, 5.82), (5.75, 6.32)])
P.part(
    "jog_adjust_knob",
    "JOG ADJUST knob",
    "knob",
    dict(dia=fr(12.6, "outline"), h=fr(6.32, "flat top"), top_dia=top(11.5, "flat top", 0.3)),
    look=dict(type="knob", style="knob_pointer fluted metal", cap_color="#2a2a2b", body_color="#101011", ribs=12),
    dims=dict(
        opening_dia=pl(16.0, "hole round it"),
        pointer_w=fr(1.39, "white line"),
        pointer_starts_behind_centre=top(0.7, "inner end of the line", 0.15),
        pointer_rises_above_cap=est(0.3, "white line", 0.2),
        flute_count=top(12, "dents counted", 0),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M36",
        tol=0.2,
        solids=[dict(rz=JA)]
        + flutes(6.2, 0.5, 6.6, 12, 2.0, 0.35)
        + [
            dict(cyl=[11.0, 0.03], at=[0, 0, 6.3], colour="#4c4c4f", metal=True),
            dict(box=[1.3, 6.9, 0.7], r=0.55, at=[0, -2.75, 5.95], colour="#f2f2f2"),
        ],
    ),
    material="plastic",
    colour="#101011",
    finish="black, dark spun top with fan-shaped highlights, white pointer",
    maker_part="DAA1406",
    motion=dict(kind="rotate", axis="z", range_deg=pl(288, "end marks at -144 and 144 degrees", 2)),
    mount="push fit",
    refs=[
        ("M36", "side outline"),
        ("TOP", "spun top, flutes, pointer"),
        ("BAG", "low knob at an angle, real photo"),
        ("OFFL", "real photo from above"),
        ("SV1", "No.20"),
    ],
    detail=["It stands in a black hole 16 mm wide."],
    build=["Low knob.", "12 flutes.", "White line from behind the middle to the edge."],
)

# -- fader caps -----------------------------------------------------------------------------------------------------------
TCAP = rr(
    [
        (-9.9, 0.4),
        (9.9, 0.4),
        (9.9, 1.2),
        (8.2, 1.5),
        (6.4, 2.5),
        (5.0, 4.1),
        (4.1, 6.1),
        (3.6, 8.2),
        (3.3, 8.64),
        (-3.3, 8.64),
        (-3.6, 8.2),
        (-4.1, 6.1),
        (-5.0, 4.1),
        (-6.4, 2.5),
        (-8.2, 1.5),
        (-9.9, 1.2),
    ]
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=fr(18.0, "front outline"),
            d=top(19.8, "front to rear", 0.3),
            h=fr(8.64, "top"),
            color=SILVER,
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        corner_r=fr(0.5, "top corners"),
        top_d=top(7.0, "flat top, front to rear", 0.5),
        line_w=top(17.9, "white line from end to end", 0.3),
        line_d=top(1.1, "white line", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="est",
        src="M36",
        tol=0.6,
        solids=[dict(pts=TCAP, d=18.0, turn=90, round=0.4), dict(box=[17.9, 1.1, 0.35], at=[0, 0.05, 8.44], colour="#f6f6f6")],
    ),
    material="plastic",
    colour="#c4c5c8",
    finish="satin silver; a raised white line runs across the middle of the top",
    maker_part="DNK6682",
    detail=["A high flat ridge across the slider; its front and rear face fall in a hollow curve to thin lips."],
    motion=dict(kind="slide", axis="y", travel_mm=pl(100.0, "first to last long scale line, plus and minus end")),
    refs=[
        ("M36", "front outline"),
        ("TOP", "cap from above"),
        ("JOGCU", "cap at an angle, close up"),
        ("OFFL", "silver cap, real photo"),
        ("SV1", "No.18"),
    ],
    build=["Extrude the side outline across the width.", "Round the edges 0.5 mm.", "Raised white line on the ridge."],
    unknown=["exact hollow curve of the two faces"],
)


def cap(id, name, w, d, h, prof_w, prof_n, partno, refs, travel, extra):
    P.part(
        id,
        name,
        "fader_cap",
        dict(cap=dict(w=w, d=d, h=h, color="#3a3a3c", finish="satin", line=True, line_color="#f4f4f4")),
        look=dict(type=extra["type"]),
        dims=dict(
            dict(line_w=top(1.6, "white insert seen from above", 0.15), base_above_panel=fr(1.22, "gap under the cap")),
            **extra["dims"],
        ),
        profile=dict(kind="solids", base="top face", c="drw", src="M36", tol=0.4, solids=extra["solids"]),
        material="plastic in two halves with a white insert between them",
        colour="#3a3a3c",
        finish="satin dark grey, metallic; edges catch the light; white insert over the top and down both ends",
        maker_part=partno,
        detail=extra["detail"],
        motion=dict(kind="slide", travel_mm=travel),
        refs=refs,
        build=["Body from the two outlines.", "Groove along the middle of the top and both ends, filled with the white insert."],
        unknown=["stem under the cap"],
    )


CW = rr(
    [
        (-10.38, 1.22),
        (10.38, 1.22),
        (9.9, 13.9),
        (9.8, 14.9),
        (9.2, 15.72),
        (8.4, 16.22),
        (-8.4, 16.22),
        (-9.2, 15.72),
        (-9.8, 14.9),
        (-9.9, 13.9),
    ]
)
CN = rr(
    [
        (-4.55, 1.22),
        (4.55, 1.22),
        (3.6, 14.4),
        (3.1, 15.6),
        (2.2, 16.22),
        (0.95, 16.22),
        (0.8, 15.7),
        (-0.8, 15.7),
        (-0.95, 16.22),
        (-2.2, 16.22),
        (-3.1, 15.6),
        (-3.6, 14.4),
    ]
)
cap(
    "channel_cap",
    "Channel fader cap",
    fr(20.76, "front outline"),
    top(9.2, "front to rear", 0.2),
    fr(16.22, "top", 0.4),
    CW,
    CN,
    "DAC2912, DAC2685, DNK6009",
    [
        ("M36", "front outline"),
        ("TOP", "cap from above"),
        ("MIXCU", "caps close up"),
        ("BAG", "caps from the front, real photo"),
        ("OFFM", "real photo from above"),
        ("SV1", "No.21, 22 and 28"),
    ],
    pl(44.0, "scale 10 to 0"),
    dict(
        type="channel_fader",
        dims=dict(top_w=fr(16.8, "flat top"), insert_len=top(19.9, "white insert, left to right", 0.2)),
        detail=["Wedge that gets narrower to the top; the white insert runs from left to right over the top and down both ends."],
        solids=[
            dict(pts=CN, d=22.0, turn=90, within=dict(pts=CW, d=12.0)),
            dict(
                box=[19.9, 1.6, 15.0],
                at=[0, 0, 1.2],
                colour="#f4f4f4",
                within=dict(pts=rr([(x * 0.985, z - 0.12 if z > 2 else z) for x, z in CW]), d=4.0),
            ),
        ],
    ),
)
XW = rr(
    [
        (-5.92, 1.22),
        (5.92, 1.22),
        (4.52, 14.4),
        (3.9, 15.7),
        (2.6, 16.22),
        (0.95, 16.22),
        (0.6, 15.8),
        (-0.6, 15.8),
        (-0.95, 16.22),
        (-2.6, 16.22),
        (-3.9, 15.7),
        (-4.52, 14.4),
    ]
)
XN = rr([(-10.45, 1.22), (10.45, 1.22), (10.2, 13.9), (9.6, 15.7), (8.7, 16.22), (-8.7, 16.22), (-9.6, 15.7), (-10.2, 13.9)])
cap(
    "crossfader_cap",
    "Crossfader cap",
    top(20.8, "front to rear, along the white insert", 0.2),
    fr(11.83, "front outline"),
    fr(16.22, "top", 0.4),
    XN,
    XW,
    "DAC3437, DAC2685, DNK6440",
    [
        ("M36", "front outline"),
        ("TOP", "cap from above"),
        ("BAG", "cap from the front, real photo"),
        ("OFFM", "real photo from above"),
        ("SV1", "No.23, 24 and 28"),
    ],
    pl(44.0, "first to last scale line"),
    dict(
        type="crossfader",
        dims=dict(
            top_d=fr(9.05, "body at 14.4 mm height, left to right"), insert_len=top(19.9, "white insert, front to rear", 0.4)
        ),
        detail=[
            "Wider than the channel caps; the white insert runs from the rear to the front over the top and down both ends.",
            "In this packet the cap is described along its insert (w); it is placed turned by 90 degrees.",
        ],
        solids=[
            dict(pts=XW, d=22.0, turn=90, within=dict(pts=XN, d=14.0)),
            dict(
                box=[19.9, 1.6, 15.0],
                at=[0, 0, 1.2],
                colour="#f4f4f4",
                within=dict(pts=rr([(x * 0.985, z - 0.12 if z > 2 else z) for x, z in XN]), d=4.0),
            ),
        ],
    ),
)

# -- keys -----------------------------------------------------------------------------------------------------------------
OFF = "Off: the body looks milky grey and translucent, the plate on top stays black and the letters look grey. On: body and letters glow in the light colour, the plate stays black."


def press(why="tact switch under the key"):
    return dict(kind="press", axis="z", travel_mm=est(0.3, why, 0.2))


def framed(id, name, w, d, op_w, op_d, op_r, plate_w, plate_d, light, partno, refs, detail=(), op=True, tol=0.15):
    """translucent key with a dark printed plate on it; the light shows as a frame round the plate and in the letters"""
    hole = dict(opening_w=pl(op_w, "opening"), opening_d=pl(op_d, "opening"), opening_corner_r=pl(op_r, "opening")) if op else {}
    P.part(
        id,
        name,
        "button",
        dict(
            w=top(w, "outer edge of the lit body", tol),
            d=top(d, "outer edge of the lit body", tol),
            h=fr(1.52, "side outline of the framed keys"),
            corner_r=top(0.6, "corners", 0.3),
        ),
        dims=dict(
            hole,
            plate_w=pl(plate_w, "dark plate"),
            plate_d=pl(plate_d, "dark plate"),
            upright_h=fr(1.02, "edge below the slant"),
            top_slant=fr(0.5, "slant of 45 degrees"),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="M36",
            tol=0.2,
            solids=[
                dict(inset=[[0, 0], [0, 1.02], [0.5, 1.52]], w=w, d=d, r=0.6, colour=light, glow=0.9),
                dict(box=[plate_w, plate_d, 0.05], r=0.1, at=[0, 0, 1.49], colour="#121213"),
            ],
        ),
        look=dict(type="button", style="framed", light=light, hole=dict(w=op_w, d=op_d)),
        light=dict(colour=light, where="frame round the plate and the letters"),
        colour=f"#8a8a86 unlit, {light} lit, #121213 plate",
        material="translucent plastic with a black printed top",
        finish="satin",
        motion=press(),
        refs=refs,
        detail=[OFF, *detail],
        maker_part=partno,
        build=[
            "Rounded box with a 0.5 mm slanted top edge.",
            "Thin dark plate on top; letters cut out of it and lit from below.",
            "Opening in the cover 0.5 mm larger all round.",
        ],
    )


KH = ("M36", "side outline of the framed keys")
framed(
    "key_4beat",
    "4 BEAT LOOP key",
    33.74,
    9.15,
    34.70,
    10.11,
    1.26,
    31.19,
    6.60,
    "#fe8e03",
    "DAC3514",
    [
        ("M1", "plan"),
        ("TOP", "lit key"),
        ("BAG", "lit key at an angle, real photo"),
        ("OFFL", "unlit key, real photo"),
        KH,
        ("SV6", "No.10"),
    ],
)
framed(
    "key_square",
    "QUANTIZE and SLIP key",
    14.75,
    9.15,
    15.71,
    10.11,
    1.26,
    12.20,
    6.60,
    "#d52323",
    "DAC3357",
    [("M1", "plan"), ("TOP", "lit keys"), ("OFFL", "unlit keys, real photo"), KH, ("SV6", "No.11")],
)
framed(
    "key_censor",
    "CENSOR key",
    24.55,
    6.55,
    25.65,
    7.65,
    1.0,
    22.19,
    4.20,
    "#cb2121",
    "DAC3504",
    [
        ("M1", "plan"),
        ("TOP", "lit key"),
        ("BAG", "lit key at an angle, real photo"),
        ("OFFL", "unlit key, real photo"),
        KH,
        ("SV6", "No.13"),
    ],
)
framed(
    "key_mode",
    "Pad mode key",
    18.58,
    6.55,
    19.68,
    7.65,
    1.0,
    16.20,
    4.20,
    "#d8d8d8",
    "DAC3508 (HOT CUE, ROLL), DAC3509 (SLICER, SAMPLER)",
    [("M1", "plan"), ("TOP", "lit keys, four colours"), ("OFFL", "unlit keys, real photo"), KH, ("SV6", "No.19 and 20")],
    detail=[
        "Colours on the maker's picture: HOT CUE white #d8d8d8, ROLL green #148c6e, SLICER red #dd3a2e, SAMPLER violet #9857ff."
    ],
)
framed(
    "key_param",
    "PARAMETER 1 key",
    10.05,
    6.55,
    11.15,
    7.65,
    1.0,
    7.70,
    4.20,
    "#d22222",
    "DAC3366",
    [
        ("M1", "plan"),
        ("TOP", "lit keys"),
        ("OFFL", "unlit keys with a bright bar between them, real photo"),
        KH,
        ("SV6", "No.21"),
    ],
    detail=["Both keys share one opening 25.64 mm wide (param_well)."],
    op=False,
)
framed(
    "key_color_fx",
    "SOUND COLOR FX key",
    10.05,
    6.55,
    11.15,
    7.65,
    1.0,
    7.70,
    4.20,
    "#e8e8e8",
    "DAC3370 (D.ECHO, PITCH), DAC3371 (NOISE, FILTER)",
    [("M1", "plan"), ("COLCU", "lit keys close up"), ("OFFM", "unlit keys, real photo"), KH, ("SV6", "No.25 and 26")],
)
framed(
    "key_cue",
    "Headphones CUE key",
    24.55,
    6.55,
    25.65,
    7.65,
    1.0,
    22.20,
    4.20,
    "#ff8a12",
    "DAC3219",
    [
        ("M1", "plan"),
        ("BAG", "lit keys, real photo"),
        ("OFFM", "unlit keys, real photo"),
        ("COLCU", "lit keys close up"),
        KH,
        ("SV6", "No.27"),
    ],
)
H_DARK = est(1.0, "black keys beside the framed ones: a little lower on the angled pictures, front face visible", 0.4)


def black_key(id, name, w, d, op_w, op_d, top_w, top_d, partno, refs, letters, detail=()):
    hd = float(H_DARK)
    P.part(
        id,
        name,
        "button",
        dict(w=top(w, "foot of the key", 0.3), d=top(d, "foot of the key", 0.3), h=H_DARK, corner_r=est(0.5, "small", 0.3)),
        dims=dict(
            opening_w=pl(op_w, "opening"),
            opening_d=pl(op_d, "opening"),
            opening_corner_r=pl(1.0, "opening"),
            top_w=pl(top_w, "flat top", 0.2),
            top_d=pl(top_d, "flat top", 0.2),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="est",
            src="M1",
            tol=0.4,
            solids=[dict(inset=[[0, 0], [0, round(hd - 0.6, 2)], [round((w - top_w) / 2, 2), hd]], w=w, d=d, r=0.6)],
        ),
        look=dict(type="button", style="rubber unlit", cap_color="#161617", hole=dict(w=op_w, d=op_d)),
        colour="#161617",
        material="black plastic",
        finish=f"glossy black with a wide slanted edge that catches the light; {letters}; no light",
        motion=press(),
        refs=refs,
        detail=list(detail),
        maker_part=partno,
        build=["Rounded box with a wide slant.", "Black room round it in the opening."],
    )


black_key(
    "key_back",
    "BACK and LOAD PREPARE key",
    14.3,
    6.4,
    15.65,
    7.65,
    13.0,
    5.0,
    "DAC3503",
    [
        ("M1", "plan with the inner edge"),
        ("BAG", "black keys at an angle, real photo"),
        ("OFFL", "real photo from above"),
        ("TOP", "slanted edges"),
        ("SV6", "No.12"),
    ],
    "no print on the key, its name stands on the plate behind it",
)
black_key(
    "key_shift",
    "SHIFT key",
    14.3,
    6.4,
    15.65,
    7.65,
    13.0,
    5.0,
    "DAC3506",
    [
        ("M1", "plan with the inner edge"),
        ("BAG", "key at an angle, real photo"),
        ("OFFL", "real photo from above"),
        ("SV6", "No.16"),
    ],
    "light grey field with dark letters SHIFT on its top",
    ["It is not lit; the printed field is 11.4 x 3.4 mm."],
)
black_key(
    "key_beat",
    "BEAT arrow key",
    9.7,
    6.3,
    11.15,
    7.65,
    8.4,
    4.9,
    "DAC3372",
    [("M1", "plan"), ("COLCU", "keys close up"), ("OFFM", "real photo from above"), ("SV6", "No.28")],
    "white printed arrow",
)


def flat_key(id, name, light, partno, refs, op, letters, detail):
    P.part(
        id,
        name,
        "button",
        dict(w=top(12.9, "plan"), d=top(7.9, "plan"), h=fr(0.32, "side outline"), corner_r=pl(1.2, "plan", 0.3)),
        dims=dict(op),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="M36",
            tol=0.2,
            solids=[dict(inset=[[0, 0], [0, 0.12], [0.2, 0.32]], w=12.9, d=7.9, r=1.2)],
        ),
        look=dict(
            dict(type="button", style="rubber" + ("" if light else " unlit"), cap_color="#2a2a2b"),
            **(dict(light=light) if light else {}),
        ),
        light=dict(colour=light, where="letters only") if light else None,
        colour="#2a2a2b",
        material="smoked translucent plastic" if light else "black plastic",
        finish="satin; " + letters,
        motion=press(),
        refs=refs,
        maker_part=partno,
        detail=["Almost level with the plate: 0.32 mm above it."] + detail,
        build=["Rounded box, almost level.", "Two rows of letters."],
    )


KR = [
    ("M1", "plan"),
    ("M36", "height"),
    ("TOP", "letters lit"),
    ("OFFL", "real photo, lights off: grey letters stay readable"),
    ("SV6", "No.22 and 23"),
]
flat_key(
    "key_lock",
    "KEY LOCK key",
    "#ff3a3a",
    "DAC3510",
    KR,
    dict(opening_w=pl(14.49, "opening"), opening_d=pl(9.50, "opening"), opening_corner_r=pl(1.8, "opening")),
    "red letters when lit",
    ["Off, the letters are grey."],
)
flat_key(
    "key_sync_key",
    "KEY SYNC key",
    "#4a8cff",
    "DAC3510",
    KR,
    {},
    "blue letters when lit",
    ["Off, the letters are grey.", "It shares one opening (key_well) with KEY RESET."],
)
flat_key(
    "key_reset_key",
    "KEY RESET key",
    None,
    "DAC3515",
    KR,
    {},
    "grey-white printed letters, no light",
    ["It shares one opening (key_well) with KEY SYNC."],
)
P.part(
    "key_well",
    "Block between KEY SYNC and KEY RESET",
    "bezel",
    dict(w=pl(14.53, "opening"), d=pl(29.55, "opening"), h=est(0.0, "about level with the plate", 0.3)),
    dims=dict(
        opening_w=pl(14.53, "opening"),
        opening_d=pl(29.55, "opening"),
        opening_corner_r=pl(2.27, "opening"),
        block_w=pl(13.0, "block between the keys", 0.3),
        block_d=pl(11.0, "block between the keys", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="est",
        src="M1",
        tol=0.5,
        solids=[dict(box=[14.4, 29.4, 0.8], r=2.2), dict(box=[13.0, 11.0, 2.0], r=0.3, colour="#2e2e2f")],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#101011",
    finish="fine grained, a little lighter than the keys",
    refs=[("M1", "one long opening and the lines of the block"), ("OFFL", "grained block between the two keys, real photo")],
    build=["Floor in the long opening with a raised block between the two keys."],
    unknown=["exact depth"],
)
P.part(
    "param_well",
    "Floor of the PARAMETER opening",
    "bezel",
    dict(w=pl(25.64, "opening"), d=pl(7.65, "opening"), h=est(0.0, "below the plate", 0.3)),
    dims=dict(
        opening_w=pl(25.64, "opening"),
        opening_d=pl(7.65, "opening"),
        opening_corner_r=pl(1.0, "opening"),
        bar_w=pl(3.35, "bar between the keys", 0.3),
        bar_d=pl(5.0, "bar between the keys", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="est",
        src="M1",
        tol=0.5,
        solids=[dict(box=[25.5, 7.5, 0.6], r=0.9), dict(box=[3.3, 5.0, 1.7], colour="#4a4a4c")],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#060607",
    finish="matt; the bar between the keys shines",
    refs=[
        ("M1", "one opening for both keys and two lines between them"),
        ("OFFL", "bright bar between the two keys, real photo"),
        ("TOP", "dark gap with a grey bar"),
    ],
    build=["Dark floor with the bar of the key frame between both keys."],
    unknown=["exact depth"],
)


def round_key(id, name, dia, h, solids, op, light, partno, refs, look, dims=None, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=op, **(dims or {})),
        profile=dict(kind="solids", base=kw.pop("base", "top face"), c=kw.pop("c", "drw"), src="M36", tol=0.3, solids=solids),
        look=dict(dict(type="button", hole_dia=float(op)), **look, **({"light": light} if light else {})),
        motion=press(),
        refs=refs,
        maker_part=partno,
        light=dict(colour=light, where=kw.pop("where", "whole key")) if light else None,
        **kw,
    )


round_key(
    "key_loop",
    "LOOP IN and LOOP OUT key",
    pl(13.8, "outer edge of the lit key, second circle"),
    fr(2.0, "top of the dome"),
    [
        dict(
            rz=[[6.9, 0.0], [6.9, 0.9], [6.2, 1.25], [4.97, 1.5], [3.4, 1.8], [1.7, 1.96], [0.3, 2.0]], colour="#ffa41c", glow=1.0
        )
    ],
    pl(18.5, "outer edge of the black ring"),
    "#ffa41c",
    "DAC3074",
    [
        ("M1", "plan with its black ring"),
        ("M36", "dome, 2.0 high"),
        ("BAG", "lit keys at an angle, real photo"),
        ("OFFL", "milky keys, real photo"),
        ("SV6", "No.9"),
    ],
    dict(style="lit_full"),
    dims=dict(dome_edge_dia=pl(11.75, "third circle: edge of the dome")),
    colour=f"{MILK} unlit, #ffa41c lit",
    material="translucent plastic",
    finish="satin dome",
    detail=["Off: plain milky white dome.", "It stands in a black dished ring (loop_ring)."],
    build=["Low dome with a slanted shoulder.", "Black dished ring round it."],
)
P.part(
    "loop_ring",
    "Black dished ring round a LOOP key",
    "ring",
    dict(dia=pl(18.5, "outer circle"), h=est(0.1, "level with the plate", 0.2)),
    dims=dict(
        inner_dia=pl(13.8, "inner circle"),
        slope_outer_dia=top(16.6, "bright edge where the slope begins", 0.4),
        depth=est(1.3, "shading of the slope", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="2.5 mm below the top face",
        c="est",
        src="M1",
        tol=0.8,
        solids=[dict(rz=dish(7.0, 9.2, 6.95, 1.3, 0.9))],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss black, dished",
    refs=[
        ("M1", "circles round the key"),
        ("BAG", "black ring round the lit key, real photo"),
        ("TOP", "ring with light on its slope"),
    ],
    build=["Ring that slopes down to the key."],
    unknown=["depth"],
)
round_key(
    "key_deck",
    "DECK SELECT key",
    pl(9.0, "plan"),
    est(0.8, "dark key in its ring; it stands a little out of the ring on the real photo", 0.5),
    [dict(rz=[[4.5, 0.0], [4.5, 0.5], [4.2, 0.8]])],
    pl(16.4, "outer edge of the black ring"),
    None,
    "DAC3360",
    [
        ("M1", "plan with its black ring"),
        ("BAG", "black key with white figures at an angle, real photo"),
        ("OFFL", "real photo from above"),
        ("SV6", "No.14"),
    ],
    dict(style="round_icon unlit rubber", cap_color="#232324"),
    colour="#1c1c1d",
    material="black plastic",
    finish="satin, white figures; no light seen",
    c="est",
    build=["Low black cylinder.", "White figures 3/1 (left deck) and 2/4 (right deck)."],
)
P.part(
    "deck_ring",
    "Black dished ring round the DECK SELECT key",
    "ring",
    dict(dia=pl(16.4, "outer circle"), h=est(0.1, "level with the plate", 0.2)),
    dims=dict(
        slope_outer_dia=pl(13.67, "second circle: edge where the slope begins"),
        inner_dia=top(11.4, "inner edge of the slope", 0.4),
        depth=est(1.2, "shading of the slope", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="2.5 mm below the top face",
        c="est",
        src="M1",
        tol=0.8,
        solids=[dict(rz=dish(5.7, 8.15, 4.8, 1.2, 1.3))],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss black, dished",
    refs=[("M1", "circles round the key"), ("BAG", "ring with a bright edge at the front, real photo")],
    build=["Ring that slopes down to the key."],
    unknown=["depth"],
)
round_key(
    "key_grid",
    "GRID ADJ. / SLIDE key",
    pl(7.94, "plan"),
    fr(1.7, "top of the dome"),
    [dict(rz=[[3.97, 0.0], [3.97, 0.64], [3.7, 0.99], [2.6, 1.45], [1.3, 1.65], [0.3, 1.7]])],
    pl(9.6, "opening"),
    None,
    "DAC3361",
    [
        ("M1", "plan"),
        ("M36", "dome, 1.7 high"),
        ("BAG", "plain black dome, real photo"),
        ("OFFL", "real photo from above"),
        ("SV6", "No.15"),
    ],
    dict(style="rubber unlit", cap_color="#161617"),
    colour="#161617",
    material="black plastic",
    finish="satin black, plain",
    build=["Low dome without letters in a black hole."],
)
round_key(
    "key_jump",
    "BEAT JUMP key",
    top(9.3, "spun face with its edge", 0.4),
    est(0.9, "the keys stand a little out of the oval on the real photo", 0.5),
    [dict(rz=[[4.65, 0.0], [4.65, 0.4], [4.3, 0.8], [2.2, 0.9], [0.3, 0.9]])],
    pl(11.3, "hole in the oval"),
    None,
    "DAC3507",
    [
        ("M1", "plan"),
        ("BAG", "glossy black domes with white arrows, real photo"),
        ("OFFL", "real photo from above"),
        ("SV6", "No.17"),
    ],
    dict(style="round_icon metal unlit", cap_color="#1a1a1b"),
    colour="#121213",
    material="black plastic",
    finish="gloss black, slightly domed, fan-shaped highlights, white arrow",
    c="est",
    build=["Low glossy dome.", "White arrow with a small square behind it."],
)
P.part(
    "jump_well",
    "Oval well of the BEAT JUMP keys",
    "bezel",
    dict(w=pl(30.8, "opening"), d=pl(14.8, "opening"), h=est(0.0, "sunk below the plate", 0.3)),
    dims=dict(
        opening_w=pl(30.8, "opening"),
        opening_d=pl(14.8, "opening"),
        opening_corner_r=pl(7.4, "opening"),
        key_hole_dia=pl(11.3, "holes for the keys"),
        key_pitch=pl(16.0, "between the keys", 0.1),
        depth=est(1.0, "shading of the edge", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="2.5 mm below the top face",
        c="est",
        src="M1",
        tol=0.6,
        solids=[
            dict(box=[30.7, 14.7, 2.5], r=7.3),
            dict(box=[28.6, 12.6, 3.0], r=6.3, at=[0, 0, 1.5], cut=True),
            dict(cyl=[11.3, 4.0], at=[-8, 0, -1], cut=True),
            dict(cyl=[11.3, 4.0], at=[8, 0, -1], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#0f0f10",
    finish="gloss edge, fine grained floor",
    refs=[
        ("M1", "oval opening with two rings"),
        ("BAG", "sunk oval with a glossy edge, real photo"),
        ("OFFL", "real photo from above"),
    ],
    build=["Sunk oval floor with two round holes for the keys."],
    unknown=["exact depth"],
)
round_key(
    "key_sync",
    "SYNC key",
    fr(10.3, "side outline"),
    fr(1.52, "side outline"),
    [
        dict(rz=[[5.15, 0.0], [5.1, 1.02], [4.6, 1.52]], colour="#f4f4f4", glow=0.9),
        dict(cyl=[8.2, 0.05], at=[0, 0, 1.49], colour="#121213"),
    ],
    pl(11.8, "opening"),
    "#f4f4f4",
    "DAC3512",
    [
        ("M1", "plan"),
        ("M36", "side outline"),
        ("BAG", "white lit ring, black face, real photo"),
        ("OFFL", "real photo, lights off"),
        ("SV6", "No.24"),
    ],
    dict(style="round_icon"),
    dims=dict(top_print_dia=pl(8.2, "black face")),
    where="ring round the black face and the letters",
    colour="#8a8a86 unlit, #f4f4f4 lit, #121213 face",
    material="translucent plastic with a black printed face",
    finish="satin",
    detail=[OFF],
    build=["Low cylinder with a slanted edge.", "Black face with cut-out letters."],
)
round_key(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    fr(29.1, "side outline"),
    fr(1.53, "side outline"),
    [
        dict(rz=[[14.55, 0.0], [14.55, 0.53], [13.45, 1.53]], metal=True, colour="#c9cacd"),
        dict(rz=[[13.35, 1.5], [13.35, 1.55]], metal=True, colour="#b9babd"),
    ],
    pl(36.76, "outer circle round the lit ring"),
    None,
    "DXB2170",
    [
        ("M1", "plan, four circles"),
        ("M36", "side outline"),
        ("BAG", "silver keys in their lit rings, real photo"),
        ("OFFL", "silver keys, lights off, real photo"),
        ("SV6", "No.18"),
    ],
    dict(style="transport metal_bezel"),
    dims=dict(face_dia=fr(26.9, "flat face")),
    colour="#c4c5c8",
    material="aluminium face",
    finish="spun silver with fan-shaped highlights, polished slanted edge",
    detail=[
        "The key itself does not light; the ring round it does (ring_lens).",
        "Dark printed letters: CUE, and the play / pause sign.",
    ],
    build=["Low cylinder with a 1.1 mm polished slant.", "Spun face.", "Dark letters."],
)
P.part(
    "ring_lens",
    "Lit ring round CUE and PLAY/PAUSE",
    "ring",
    dict(dia=pl(36.76, "outer circle"), h=est(0.1, "about level with the plate", 0.2)),
    dims=dict(
        lit_outer_dia=top(35.4, "lit ring", 0.2),
        lit_inner_dia=top(30.9, "lit ring", 0.2),
        gap_inner_dia=pl(31.6, "circle in the drawing"),
    ),
    profile=dict(
        kind="solids",
        base="2.5 mm below the top face",
        c="est",
        src="M1",
        tol=0.5,
        solids=[
            dict(rz=[[15.45, 0.0], [17.7, 0.0], [17.7, 2.2], [15.45, 2.2], [15.45, 0.0]], colour=GRN, glow=1.0),
            dict(rz=[[17.7, 0.0], [18.3, 0.0], [18.3, 2.5], [17.8, 2.5], [17.7, 2.2], [17.7, 0.0]], colour="#050505"),
        ],
    ),
    look=dict(type="ring"),
    light=dict(colour="#46fb59 for PLAY/PAUSE, #fd9e00 for CUE", where="whole ring"),
    material="milky translucent plastic",
    colour="#5a5a55 switched off",
    finish="satin",
    maker_part="DNK5315",
    refs=[
        ("M1", "circles round the keys"),
        ("TOP", "green and amber ring"),
        ("OFFL", "dark grey ring with the lights off, real photo"),
        ("SV6", "No.31 ring lens"),
    ],
    detail=[
        "Off: it looks dark grey in the unit, although the loose lens is milky white.",
        "Black gap of 0.9 mm to the key and a black line round it.",
    ],
    build=["Flat ring that glows; thin black gap on both sides."],
)
round_key(
    "key_fx_on",
    "BEAT FX ON/OFF key",
    fr(16.24, "side outline", 0.3),
    fr(2.0, "top of the dome"),
    [dict(rz=[[8.12, 0.0], [8.12, 0.32], [7.7, 1.27], [6.4, 1.6], [4.0, 1.88], [0.4, 2.0]], colour="#5cdfff", glow=0.9)],
    pl(23.7, "outer edge of the black ring"),
    "#5cdfff",
    "DAC3141",
    [
        ("M1", "plan with its ring"),
        ("M36", "dome, 2.0 high"),
        ("BAG", "real photo"),
        ("OFFM", "milky key, real photo"),
        ("SV6", "No.29"),
    ],
    dict(style="lit_full"),
    colour=f"{MILK} unlit, #5cdfff lit",
    material="translucent plastic",
    finish="satin dome",
    detail=["Off: plain milky white dome.", "It stands in a black ring (fx_ring) with a polished edge."],
    build=["Low dome.", "Black ring round it."],
)
P.part(
    "fx_ring",
    "Black ring round the ON/OFF key",
    "ring",
    dict(dia=pl(23.7, "outer circle"), h=est(0.4, "a little above the plate", 0.3)),
    dims=dict(slope_outer_dia=top(20.5, "dark slope", 0.4), bright_edge_dia=top(22.5, "polished edge", 0.4)),
    profile=dict(
        kind="solids",
        base="2.5 mm below the top face",
        c="est",
        src="M1",
        tol=0.8,
        solids=[
            dict(rz=rr([(8.3, 0.0), (11.8, 0.0), (11.8, 2.5), (11.25, 2.9), (10.4, 2.8), (9.3, 1.3), (8.3, 1.0), (8.3, 0.0)]))
        ],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss black, polished edge",
    refs=[("M1", "circles round the key"), ("TOP", "ring with bright edges"), ("OFFM", "real photo from above")],
    build=["Ring that slopes down to the key."],
    unknown=["depth"],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=top(26.64, "edge of the lit pad", 0.15),
        d=top(26.64, "edge of the lit pad", 0.15),
        h=fr(2.0, "side outline"),
        corner_r=pl(1.1, "opening corner minus the gap", 0.3),
    ),
    dims=dict(
        opening_w=pl(27.7, "opening"),
        opening_d=pl(27.7, "opening"),
        opening_corner_r=pl(1.61, "opening"),
        top_edge_r=fr(1.0, "round top edge", 0.2),
        pitch_x=top(32.0, "between pads", 0.08),
        pitch_y=top(32.05, "between the rows", 0.08),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M36",
        tol=0.2,
        solids=[
            dict(
                inset=[[0, 0], [0, 1.02], [0.13, 1.5], [0.5, 1.87], [1.0, 2.0]],
                w=26.64,
                d=26.64,
                r=1.1,
                glow=0.9,
                colour="#66cbff",
            )
        ],
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#66cbff"),
    light=dict(colour="any colour (RGB), brighter in the middle", where="whole pad"),
    colour="#dcddd3 unlit, #66cbff lit",
    material="translucent silicone rubber",
    finish="soft matt",
    maker_part="DEB2059",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft rubber pad", 0.3)),
    detail=[
        "Off: plain milky white with a touch of green, no print.",
        "On: the whole pad glows, lighter in the middle; colours on the maker's picture, pads 1 to 8: #f98b78 #fdc895 #66cbff #dde15c #6ee987 #e8bcff #72e1ff #b1a7ff.",
    ],
    refs=[
        ("M1", "plan"),
        ("M36", "side outline"),
        ("TOP", "eight lit colours"),
        ("OFFL", "unlit pads, real photo"),
        ("BAG", "lit pads at an angle, real photo"),
        ("SV4", "No.37, one rubber sheet of eight"),
    ],
    build=["Rounded box with a soft round top edge.", "One light below the middle of each pad."],
)

# -- tempo tray, switches, meters, displays -----------------------------------------------------------------------------------
TRAY = 1.4  # depth of the tray's floor under the plate
P.part(
    "tempo_panel",
    "Tempo slider tray",
    "panel",
    dict(w=pl(24.8, "outer edge of the tray"), d=pl(128.77, "outer edge of the tray"), h=est(0.0, "sunk below the plate", 0.3)),
    dims=dict(
        opening_w=pl(24.8, "outer edge"),
        opening_d=pl(128.77, "outer edge"),
        opening_corner_r=pl(3.8, "outer edge"),
        step_w=pl(23.19, "second line"),
        step_d=pl(127.17, "second line"),
        floor_w=pl(19.9, "flat floor"),
        floor_d=pl(123.83, "flat floor"),
        floor_corner_r=pl(1.5, "flat floor"),
        depth=est(TRAY, "shading of the sides on the pictures", 0.6),
        slot_w=top(2.0, "slot; 1.7 dark on the picture", 0.3),
        slot_y0=pl(225.47, "rear end of the slot", 0.3),
        slot_y1=pl(331.84, "front end of the slot", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="3 mm below the top face",
        c="est",
        src="M1",
        tol=0.6,
        solids=[
            dict(inset=[[0, 0], [0, 3.0], [0.8, 3.0]], w=24.7, d=128.67, r=3.75),
            dict(inset=[[2.45, 3.0 - TRAY], [0.8, 2.9], [0.8, 4.0]], w=24.8, d=128.77, r=3.8, cut=True),
            dict(box=[2.0, 106.4, 6.0], at=[-0.12, 0.02, -1], cut=True),
        ],
    ),
    look=dict(type="panel"),
    material="black plastic with a printed slide sheet",
    colour="#1b1b1c",
    finish="glossy edge, satin floor, white scale",
    maker_part="DAH2404 (slide sheet)",
    refs=[
        ("M1", "three outlines, slot and scale"),
        ("JOGCU", "sunk tray close up"),
        ("OFFL", "real photo from above"),
        ("BAG", "tray at an angle, real photo"),
        ("SV1", "No.26 slide sheet"),
    ],
    detail=[
        "The tray falls in a short step and a slant to a flat floor 19.9 x 123.8 mm.",
        "White scale on the floor: a long line every 10 mm, four short ones between; the word TEMPO stands on the floor near its front end.",
    ],
    build=["Sunk tray with slanted sides.", "Slot 2 mm wide.", "Print the scale and the word on the floor."],
    unknown=["exact depth"],
)
P.part(
    "input_switch",
    "Slide switch cap (MIC, channel input)",
    "switch",
    dict(
        w=top(9.0, "cap from above", 0.5),
        d=top(6.0, "cap from above", 0.4),
        h=est(1.6, "stands a little proud of the plate on the angled pictures", 0.8),
    ),
    dims=dict(
        opening_w=pl(16.4, "opening"),
        opening_d=pl(7.2, "opening"),
        opening_corner_r=pl(1.5, "opening"),
        travel=pl(7.4, "three positions, room in the opening", 0.6),
        rib_w=top(3.2, "grey ribbed middle", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="est",
        src="M1",
        tol=0.8,
        solids=[
            dict(inset=[[0, 0], [0, 1.8], [1.2, 3.0], [1.5, 3.6]], w=9.0, d=6.0, r=0.8),
            *[dict(box=[0.45, 4.6, 0.3], at=[x, 0, 3.5], colour="#5a5a5d") for x in (-1.2, -0.4, 0.4, 1.2)],
        ],
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#131314",
    finish="satin black, grey ribbed middle",
    maker_part="DAC2753",
    motion=dict(kind="slide", axis="x", positions=3),
    refs=[
        ("M1", "openings"),
        ("TOP", "caps: MIC in the middle, channels at the left"),
        ("OFFM", "real photo from above"),
        ("SV4", "No.35, five pieces"),
    ],
    build=["Cap with slanted ends and a ribbed middle."],
    unknown=["exact height"],
)
P.part(
    "assign_bezel",
    "Recess of a crossfader assign switch",
    "bezel",
    dict(w=pl(22.5, "outer edge"), d=pl(14.5, "outer edge"), h=est(0.0, "sunk", 0.3)),
    dims=dict(
        opening_w=pl(22.5, "outer edge"),
        opening_d=pl(14.5, "outer edge"),
        opening_corner_r=pl(3.42, "outer edge"),
        slot_w=pl(14.0, "window"),
        slot_d=pl(7.4, "window"),
        floor_depth=est(1.2, "shading of the slope", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="3 mm below the top face",
        c="est",
        src="M1",
        tol=0.8,
        solids=[
            dict(inset=[[0, 0], [0, 3.0], [0.7, 3.0]], w=22.4, d=14.4, r=3.4),
            dict(inset=[[2.6, 1.8], [1.2, 2.6], [0.7, 4.0]], w=22.4, d=14.4, r=3.4, cut=True),
            dict(box=[14.0, 7.4, 1.2], r=0.5, at=[0, 0, 0.9], cut=True),
            dict(box=[14.0, 7.4, 0.2], at=[0, 0, 0.8], colour="#59595c"),
        ],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#0d0d0e",
    finish="gloss black edge that mirrors the lamps, satin floor; grey grained shutter in the window beside the cap",
    refs=[
        ("M1", "outlines"),
        ("BAG", "four recesses at an angle, real photo"),
        ("MIXCU", "close up"),
        ("OFFM", "real photo from above"),
    ],
    build=["Dished recess with a glossy edge, a flat floor and a window 14 x 7.4 mm."],
    unknown=["exact depth"],
)
P.part(
    "assign_switch",
    "Crossfader assign switch cap",
    "switch",
    dict(w=pl(5.7, "plan"), d=pl(6.7, "plan"), h=fr(1.1, "top of the caps above the plate", 0.4)),
    dims=dict(travel=pl(8.0, "A, THRU, B", 0.8), line_w=top(1.0, "white line", 0.2), corner_r=pl(1.5, "corners", 0.3)),
    profile=dict(
        kind="solids",
        base="2 mm below the top face",
        c="est",
        src="M1",
        tol=0.6,
        solids=[
            dict(inset=[[0, 0], [0, 2.4], [0.6, 3.1]], w=5.7, d=6.7, r=1.5),
            dict(box=[1.0, 5.2, 0.12], r=0.4, at=[0, 0, 3.05], colour="#f0f0f0"),
        ],
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white line front to rear",
    maker_part="DAC2401",
    motion=dict(kind="slide", axis="x", positions=3),
    refs=[
        ("M1", "plan"),
        ("BAG", "caps in three positions, real photo"),
        ("MIXCU", "cap close up"),
        ("SV4", "No.36, four pieces"),
    ],
    build=["Small cap with a white line."],
)
P.part(
    "meter_strip",
    "Level meter column",
    "lens",
    dict(
        w=pl(1.4, "one lamp", 0.1),
        d=pl(67.3, "first to last lamp", 0.2),
        h=est(0.02, "windows in the printed sheet, flush", 0.02),
    ),
    look=dict(type="led_meter", style="flush windows"),
    dims=dict(
        lamp_w=pl(1.4, "one lamp", 0.1),
        lamp_d=pl(2.6, "one lamp", 0.1),
        lamp_count=pl(18, "lamps counted", 0),
        pair_pitch=pl(7.7, "pairs", 0.05),
        step_in_pair=pl(3.1, "two lamps of a pair", 0.05),
    ),
    light=dict(colour="4 red #ff2d2d, 6 amber #f99a06, 8 green #a9ff00 from the rear", count=18),
    material="translucent windows in the black sheet",
    colour="#141415 unlit",
    finish="gloss like the sheet round it",
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M1",
        tol=0.1,
        solids=[
            dict(
                box=[1.4, 2.6, 0.03],
                at=[0, round(-33.65 + 1.3 + 7.7 * (i // 2) + 3.1 * (i % 2), 2), 0],
                colour=("#ff2d2d" if i < 4 else "#f99a06" if i < 10 else "#a9ff00"),
                glow=1.0,
            )
            for i in range(18)
        ],
    ),
    refs=[
        ("M1", "lamps of one column"),
        ("TOP", "all lamps lit"),
        ("COLCU", "lamps close up"),
        ("OFFM", "dark windows, real photo"),
    ],
    detail=[
        "18 lamps in nine pairs beside the figures 15, 12, 9, 6, 0, -6, -12, -18, -24.",
        "Off: the windows are as dark as the sheet.",
    ],
    build=["18 small windows, flush, lit from below."],
)
P.part(
    "mic_lamp",
    "Microphone lamp",
    "lens",
    dict(w=pl(5.0, "plan"), d=pl(1.5, "plan"), h=est(0.02, "flush window", 0.02)),
    look=dict(type="lamp", light="#ff5a5a"),
    light=dict(colour="#ff5a5a", where="whole window"),
    material="translucent window in the black sheet",
    colour="#1c1c1d unlit, #ff5a5a lit",
    finish="gloss",
    refs=[("M1", "plan"), ("TOP", "lit red"), ("BAG", "lit, real photo")],
    build=["Flush window."],
)
P.part(
    "fx_display",
    "BEAT FX display",
    "display",
    dict(w=pl(30.0, "screen", 0.3), d=pl(12.4, "screen", 0.3), h=est(0.05, "behind the gloss sheet, flush", 0.05)),
    look=dict(type="display", style="oled", accent="#e8f2ff"),
    dims=dict(window_w=pl(32.5, "frame"), window_d=pl(13.7, "frame")),
    light=dict(colour="#e8f2ff", where="own generic picture in white: effect name, AUTO and tempo, beat fraction, channel"),
    material="OLED behind the clear part of the sheet",
    colour="#07080a",
    finish="gloss",
    maker_part="DEA1084",
    refs=[
        ("M1", "frame and screen"),
        ("COLCU", "lit display close up"),
        ("OFFM", "dark display with a blue shine, real photo"),
        ("SV4", "No.8 OLED"),
    ],
    detail=["Off: black with a faint blue shine, a little lighter than the sheet."],
    build=["Window in the sheet, dark display below, own generic text."],
)

# -- front and rear pieces ----------------------------------------------------------------------------------------------------
SUNK = round(
    float(STEP_D) - 0.3, 2
)  # the sheet lies this far behind the outer face of the wall; heights below count from that outer face


def sunk(solids):
    """pieces on the front or rear sheet: flat discs lie on the sheet, everything else reaches down to it"""
    out = []
    for q in solids:
        q = dict(q)
        x, y, z = q.get("at") or (0, 0, 0)
        if not q.get("cut") and z == 0:
            q["at"] = [x, y, -SUNK]
            for k in ("cyl", "box"):
                if k in q and q[k][-1] > 0.2:
                    q[k] = q[k][:-1] + [round(q[k][-1] + SUNK, 2)]
            if "h" in q and q["h"] > 0.2:
                q["h"] = round(q["h"] + SUNK, 2)
            for k in ("inset", "rz"):
                if k in q:
                    q[k] = [[a, b if i == 0 else round(b + SUNK, 2)] for i, (a, b) in enumerate(q[k])]
        out.append(q)
    return out


P.part(
    "phones_63",
    "6.35 mm headphone jack",
    "socket",
    dict(
        dia=fr(11.8, "nut, across the round part"),
        protrude=est(1.0, "the nut stands a little out of the sheet on the close-up photo", 0.5),
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        flats=fr(10.7, "two flats, top and bottom", 0.2), ring_dia=fr(7.0, "gold ring"), hole_dia=fr(6.43, "hole for the plug")
    ),
    profile=dict(
        kind="solids",
        base="outer face of the front wall",
        c="drw",
        src="M36",
        tol=0.3,
        solids=sunk(
            [
                dict(cyl=[11.8, 1.0], bevel=0.3, within=dict(box=[12.0, 10.7, 3.0])),
                dict(cyl=[9.8, 1.05], colour="#1d1d1e"),
                dict(cyl=[7.6, 1.1], colour="#c9a14a", metal=True),
                dict(cyl=[6.43, 1.12], colour="#030303"),
            ]
        ),
    ),
    material="black nut, gold contact ring",
    colour="#111112 nut, #c9a14a ring",
    finish="satin",
    standard="jack-6.35-panel",
    maker_part="DKN1622, nut DBN1018",
    refs=[
        ("M36", "circles"),
        ("FPHONES", "gold ring in a black nut, real photo"),
        ("USEDFRONT", "whole front, real photo"),
        ("SV1", "No.2 and 31"),
    ],
    build=["Black round nut with two flats, gold ring, dark hole."],
)
P.part(
    "phones_35",
    "3.5 mm headphone jack",
    "socket",
    dict(
        dia=fr(7.4, "eight-sided bush", 0.3),
        protrude=est(0.6, "the bush stands a little out of the sheet on the close-up photo", 0.4),
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(recess_dia=fr(10.97, "hole in the sheet"), hole_dia=fr(3.6, "hole for the plug")),
    profile=dict(
        kind="solids",
        base="outer face of the front wall",
        c="drw",
        src="M36",
        tol=0.3,
        solids=sunk(
            [
                dict(cyl=[10.8, 0.05], colour="#040404"),
                dict(xy=rr([(3.95 * cos(22.5 + 45 * k), 3.95 * sin(22.5 + 45 * k)) for k in range(8)]), h=0.6),
                dict(cyl=[6.0, 0.7], colour="#19191a"),
                dict(cyl=[3.6, 0.72], colour="#020202"),
            ]
        ),
    ),
    material="black plastic bush",
    colour="#101011",
    finish="satin",
    standard="jack-3.5-panel",
    maker_part="XKN3017",
    refs=[("M36", "circles and the eight-sided bush"), ("FPHONES", "real photo")],
    build=["Eight-sided bush in a round hole, dark plug hole."],
)
P.part(
    "xlr_male",
    "XLR output (MASTER 1)",
    "socket",
    dict(dia=bk(22.0, "flange"), protrude=est(0.5, "flange on the sheet", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        opening_shell_dia=bk(15.0, "inner opening"),
        top_above_centre=bk(13.5, "latch tab"),
        tab_w=bk(8.0, "latch tab"),
        pins=bk(3, "counted", 0),
        pin_offset=bk(3.75, "pins left, right and below the middle"),
    ),
    profile=dict(
        kind="solids",
        base="outer face of the wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(cyl=[22.0, 0.5], bevel=0.2),
                dict(box=[8.0, 6.0, 0.5], r=0.8, at=[0, -10.5, 0]),
                dict(cyl=[15.0, 0.52], colour="#030303"),
                dict(cyl=[2.4, 0.55], at=[-3.75, 0, 0.0], colour="#c9a24d", metal=True),
                dict(cyl=[2.4, 0.55], at=[3.75, 0, 0.0], colour="#c9a24d", metal=True),
                dict(cyl=[2.4, 0.55], at=[0, 3.75, 0.0], colour="#c9a24d", metal=True),
            ]
        ),
    ),
    material="black shell, gold pins",
    colour="#161617",
    finish="satin",
    standard="xlr-panel-male",
    maker_part="DKB1093",
    refs=[("M38", "outline"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on"), ("SV3", "exploded view")],
    build=["Use the shared male XLR socket.", "Flange 22 mm with a raised tab on top."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=bk(8.3, "metal barrel"), protrude=drw(2.7, "M15", "seen from above, out of the rear wall", 0.3)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        recess_dia=bk(15.0, "hole in the sheet"),
        recess_inner_dia=bk(12.6, "inner circle of the hole"),
        bush_dia=bk(11.0, "black bush"),
        bush_inner_dia=bk(10.0, "black bush"),
        insert_dia=bk(6.3, "coloured insert"),
        pin_hole_dia=bk(4.0, "hole"),
        pitch=bk(14.0, "R to L"),
    ),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(cyl=[14.9, 0.05], colour="#040404"),
                dict(cyl=[11.0, 1.2], colour="#0e0e0f"),
                dict(cyl=[8.3, 2.7], colour="#c9a24d", metal=True),
                dict(cyl=[6.3, 2.75], colour="#e9e9e6"),
                dict(cyl=[4.0, 2.78], colour="#050505"),
            ]
        ),
    ),
    material="gold-coloured barrel, plastic insert",
    colour="#c9a24d barrel, red insert R, white insert L",
    finish="bright metal",
    standard="rca-panel-jack",
    refs=[("M38", "circles"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on"), ("SV3", "exploded view")],
    detail=[
        "The two holes of a pair touch and make a figure eight; the bare metal plate shows round the bushes.",
        "In the solids the insert is white (L); the right socket of each pair has a red one.",
    ],
    build=["Black bush, gold barrel, coloured insert, dark hole."],
)
P.part(
    "rca_red",
    "RCA socket, right channel",
    "socket",
    dict(dia=bk(8.3, "metal barrel"), protrude=drw(2.7, "M15", "seen from above, out of the rear wall", 0.3)),
    look=dict(type="socket", style="rca_red"),
    dims=dict(
        recess_dia=bk(15.0, "hole in the sheet"),
        bush_dia=bk(11.0, "black bush"),
        insert_dia=bk(6.3, "coloured insert"),
        pin_hole_dia=bk(4.0, "hole"),
    ),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(cyl=[14.9, 0.05], colour="#040404"),
                dict(cyl=[11.0, 1.2], colour="#0e0e0f"),
                dict(cyl=[8.3, 2.7], colour="#c9a24d", metal=True),
                dict(cyl=[6.3, 2.75], colour="#b3161c"),
                dict(cyl=[4.0, 2.78], colour="#050505"),
            ]
        ),
    ),
    material="gold-coloured barrel, red plastic insert",
    colour="#c9a24d barrel, #b3161c insert",
    finish="bright metal",
    standard="rca-panel-jack",
    refs=[("M38", "circles"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on")],
    build=["Same as rca with a red insert."],
)
P.part(
    "trs_jack",
    "6.35 mm jack (BOOTH, MIC 2)",
    "socket",
    dict(dia=bk(13.2, "hole in the sheet with its nut"), protrude=drw(3.55, "M15", "seen from above, out of the rear wall", 0.3)),
    look=dict(type="socket", style="jack_6_35 nickel"),
    dims=dict(nut_flats=bk(10.7, "nut, across the flats"), bush_dia=bk(9.8, "threaded bush"), hole_dia=bk(7.0, "hole")),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(cyl=[13.2, 0.05], colour="#040404"),
                dict(xy=rr([(6.18 * cos(60 * k), 6.18 * sin(60 * k)) for k in range(6)]), h=2.0, colour="#b9babd", metal=True),
                dict(cyl=[9.0, 3.55], colour="#c9a24d", metal=True),
                dict(cyl=[6.6, 3.58], colour="#050505"),
            ]
        ),
    ),
    material="nickel nut, gold-coloured bush",
    colour="#c9a24d bush, #b9babd nut",
    finish="bright metal",
    standard="jack-6.35-panel",
    maker_part="nut NKX2FTC",
    refs=[
        ("M38", "circles and the six-sided nut"),
        ("RCLOSE", "real photo close up"),
        ("REAR", "maker picture straight on"),
        ("SV3", "exploded view"),
    ],
    build=["Six-sided nut, threaded bush, dark hole."],
)
P.part(
    "combo",
    "MIC 1 socket, XLR and 6.35 mm",
    "socket",
    dict(dia=bk(26.2, "outer circle"), protrude=drw(1.41, "M15", "seen from above, out of the rear wall", 0.3)),
    look=dict(type="socket", style="combo_xlr"),
    dims=dict(
        opening_shell_dia=bk(21.4, "inner opening"),
        jack_hole_dia=bk(6.3, "middle hole"),
        pin_hole_dia=bk(2.6, "three holes"),
        pin_offset=bk(4.1, "holes left, right and 4.0 below the middle"),
    ),
    profile=dict(
        kind="solids",
        base="outer face of the wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(cyl=[26.2, 0.5], bevel=0.2),
                dict(cyl=[23.4, 1.41], bevel=0.3),
                dict(cyl=[19.5, 1.45], colour="#1c1c1d"),
                dict(cyl=[15.8, 1.47], colour="#0e0e0f"),
                dict(cyl=[6.3, 1.5], colour="#020202"),
                dict(cyl=[2.6, 1.5], at=[-4.1, 0, 0.0], colour="#020202"),
                dict(cyl=[2.6, 1.5], at=[4.1, 0, 0.0], colour="#020202"),
                dict(cyl=[2.6, 1.5], at=[0, 4.0, 0.0], colour="#020202"),
            ]
        ),
    ),
    material="black plastic",
    colour="#121213",
    finish="satin",
    standard="combo-xlr-jack",
    refs=[
        ("M38", "circles and holes"),
        ("RCLOSE", "real photo close up"),
        ("REAR", "maker picture straight on"),
        ("SV3", "exploded view"),
    ],
    build=["Use the shared combo socket."],
)
P.part(
    "usb_b",
    "USB socket, type B",
    "socket",
    dict(w=bk(9.4, "metal shell"), hgt=bk(8.8, "metal shell"), recess=est(1.0, "the shell ends behind the sheet", 0.8)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        hole_w=bk(14.0, "hole in the sheet"),
        hole_h=bk(13.0, "hole in the sheet"),
        tongue_w=bk(5.6, "tongue"),
        tongue_h=bk(3.18, "tongue"),
        shell_cut=bk(2.0, "two slanted upper corners"),
    ),
    profile=dict(
        kind="solids",
        base="outer face of the wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=[
            dict(box=[14.0, 13.0, 0.05], r=1.0, at=[0, 0, -SUNK], colour="#070707"),
            dict(
                xy=rr([(-4.7, 4.4), (4.7, 4.4), (4.7, -2.4), (2.7, -4.4), (-2.7, -4.4), (-4.7, -2.4)]),
                h=0.12,
                at=[0, 0, -SUNK],
                colour="#b9babd",
                metal=True,
            ),
            dict(
                xy=rr([(-4.1, 3.8), (4.1, 3.8), (4.1, -2.2), (2.5, -3.8), (-2.5, -3.8), (-4.1, -2.2)]),
                h=0.14,
                at=[0, 0, -SUNK],
                colour="#040404",
            ),
            dict(box=[5.6, 3.18, 0.16], at=[0, 0, -SUNK], colour="#e9e9e6"),
        ],
    ),
    material="metal shell, white tongue",
    colour="#b9babd",
    finish="bright metal",
    standard="usb-b",
    maker_part="DKN1237",
    refs=[("M38", "outline"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on")],
    build=["Use the shared USB-B socket in a rounded hole."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(dia=bk(16.0, "ring with two flats"), protrude=est(0.6, "ring on the sheet", 0.5)),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(
        flats=bk(14.6, "top and bottom"), opening_dia=bk(12.4, "inner edge"), collar_dia=bk(8.0, "collar round the pin", 0.4)
    ),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(cyl=[16.0, 0.6], bevel=0.2, within=dict(box=[17.0, 14.6, 3.0])),
                dict(cyl=[12.4, 0.62], colour="#030303"),
                dict(cyl=[10.0, 0.66], colour="#161617"),
                dict(cyl=[8.0, 0.68], colour="#020202"),
                dict(cyl=[2.0, 0.7], colour="#b9babd", metal=True),
            ]
        ),
    ),
    material="black plastic, metal pin",
    colour="#101011",
    finish="satin",
    standard="dc-barrel",
    refs=[("M38", "circles"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on")],
    build=["Black ring with two flats, dark hole, collar and pin."],
)
P.part(
    "power_key",
    "Power button",
    "button",
    dict(w=bk(16.2, "key"), d=bk(12.0, "key, upright"), protrude=drw(3.06, "M15", "seen from above, out of the rear wall", 0.3)),
    look=dict(type="button", style="rubber unlit", cap_color="#161617"),
    dims=dict(
        face_w=bk(14.1, "flat face"), face_h=bk(9.9, "flat face"), opening_w=bk(16.8, "opening"), opening_h=bk(12.6, "opening")
    ),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.3,
        solids=sunk([dict(inset=[[0, 0], [0, 2.4], [1.05, 3.06]], w=16.2, d=12.0, r=0.8)]),
    ),
    material="black plastic",
    colour="#161617",
    finish="satin black, no print",
    motion=press("latching push key"),
    maker_part="DAC2306",
    refs=[("M38", "outline"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on"), ("SV1", "No.25")],
    build=["Rounded box with a slanted edge."],
)
P.part(
    "power_bezel",
    "Frame of the power button",
    "bezel",
    dict(
        w=bk(23.0, "outer edge"),
        hgt=bk(17.8, "outer edge"),
        protrude=drw(4.0, "M15", "two guard bars beside the key, seen from above", 0.3),
    ),
    dims=dict(corner_r=bk(1.5, "corners"), bar_w=bk(1.9, "guard bar"), bar_h=bk(14.6, "guard bar")),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.3,
        solids=sunk(
            [
                dict(box=[23.0, 17.8, 0.4], r=1.5),
                dict(box=[16.8, 12.6, 3.0], r=0.8, at=[0, 0, -1], cut=True),
                dict(box=[1.9, 14.6, 4.0], r=0.7, at=[-9.6, -0.17, 0]),
                dict(box=[1.9, 14.6, 4.0], r=0.7, at=[9.6, -0.17, 0]),
            ]
        ),
    ),
    material="black plastic",
    colour="#121213",
    finish="satin",
    refs=[("M38", "frame and two bars"), ("M15", "bars from above, 4 mm out of the wall"), ("RCLOSE", "real photo close up")],
    build=["Flat frame with one upright guard bar on each side of the key."],
)
P.part(
    "ground_terminal",
    "SIGNAL GND terminal",
    "terminal",
    dict(dia=bk(9.05, "screw head"), protrude=drw(4.02, "M15", "seen from above, out of the rear wall", 0.3)),
    look=dict(type="terminal", style="ground"),
    dims=dict(recess_dia=bk(14.0, "hole in the sheet")),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(cyl=[14.0, 0.05], colour="#8c8d90", metal=True),
                dict(cyl=[9.05, 4.02], bevel=0.4, colour="#b9babd", metal=True),
                dict(box=[1.2, 9.5, 1.2], at=[0, 0, 3.2], cut=True),
            ]
        ),
    ),
    material="metal",
    colour="#b9babd",
    finish="bright metal, knurled",
    maker_part="DKE1015",
    refs=[
        ("M38", "circles"),
        ("M15", "how far it stands out"),
        ("RCLOSE", "real photo close up"),
        ("SV3", "No.5 earth terminal"),
    ],
    build=["Knurled round screw head in a round hole."],
    unknown=["exact slot of the head"],
)
P.part(
    "lock_plate",
    "Security slot",
    "socket",
    dict(w=bk(3.4, "slot"), hgt=bk(7.4, "slot"), recess=est(4.0, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(ring_dia=bk(22.6, "circle round the slot")),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [dict(cyl=[22.6, 0.1], colour="#161617"), dict(box=[3.4, 7.4, 0.03], r=1.0, at=[0, 0, 0.09], colour="#010101")]
        ),
    ),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M38", "slot and circle"), ("REAR", "maker picture straight on"), ("USEDREAR", "real photo")],
    build=["Rounded slot in the wall."],
)
P.part(
    "phono_switch",
    "LINE / PHONO switch",
    "switch",
    dict(w=bk(8.2, "opening"), hgt=bk(5.4, "opening"), protrude=est(0.4, "small lever just out of the sheet", 0.4)),
    dims=dict(
        lever_w=bk(2.5, "lever"), lever_h=bk(3.0, "lever"), corner_r=bk(1.0, "opening"), travel=bk(2.5, "two positions", 0.5)
    ),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.3,
        solids=sunk(
            [
                dict(box=[8.2, 5.4, 0.03], r=1.0, colour="#030303"),
                dict(box=[2.5, 3.0, 0.4], r=0.2, at=[-1.5, 0, 0], colour="#2a2a2b"),
            ]
        ),
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black",
    maker_part="DSH1025",
    refs=[("M38", "opening and lever"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on")],
    build=["Rounded opening with a small lever."],
)
P.part(
    "cord_hook",
    "Cord hook",
    "other",
    dict(
        w=bk(17.6, "outline"), hgt=bk(18.45, "outline"), protrude=drw(8.41, "M15", "seen from above, out of the rear wall", 0.2)
    ),
    dims=dict(pocket_w=bk(20.0, "pocket in the wall"), pocket_h=bk(11.4, "pocket in the wall"), top_w=bk(8.4, "upper end")),
    look=dict(type="other"),
    material="black plastic",
    colour="#121213",
    finish="satin",
    maker_part="DNK6755",
    profile=dict(
        kind="solids",
        base="rear wall",
        c="est",
        src="M38",
        tol=1.0,
        solids=sunk(
            [
                dict(xy=rr([(-8.8, 9.2), (8.8, 9.2), (8.8, -1.0), (4.2, -9.2), (-4.2, -9.2), (-8.8, -1.0)]), h=2.5),
                dict(box=[8.4, 2.4, 8.41], r=0.8, at=[0, -8.0, 0]),
                dict(box=[8.4, 8.0, 2.2], r=0.8, at=[0, -5.2, 6.2]),
            ]
        ),
    ),
    refs=[
        ("M38", "outline"),
        ("M15", "how far it stands out"),
        ("RCLOSE", "real photo close up"),
        ("USEDL", "hook from the side, real photo"),
        ("SV1", "No.27 cord hook"),
    ],
    build=["Hook that holds the adapter cable, one screw through its foot."],
    unknown=["exact side outline"],
)
P.part(
    "rear_screw",
    "Screw at the rear",
    "screw",
    dict(dia=bk(6.3, "head"), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(recess_dia=bk(8.0, "hole in the sheet")),
    profile=dict(
        kind="solids",
        base="outer face of the rear wall",
        c="drw",
        src="M38",
        tol=0.4,
        solids=sunk(
            [
                dict(rz=rr([(3.15, 0.0), (3.1, 0.6), (2.6, 1.3), (1.5, 1.7), (0.3, 1.8)])),
                dict(box=[4.0, 0.8, 1.2], at=[0, 0, 0.9], cut=True),
                dict(box=[0.8, 4.0, 1.2], at=[0, 0, 0.9], cut=True),
            ]
        ),
    ),
    material="steel, black",
    colour="#1a1a1b",
    finish="black, slightly glossy, cross recess",
    maker_part="BPZ30P080FTB",
    refs=[("M38", "head and hole"), ("RCLOSE", "real photo close up"), ("REAR", "maker picture straight on")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)

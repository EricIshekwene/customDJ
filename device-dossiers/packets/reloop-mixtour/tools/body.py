# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(129.0, "SPEC", "width"),
    pub(310.0, "SPEC", "depth"),
    pub(26.0, "SPEC", "desk to the top face; knobs and fader caps stand above it"),
)
FOOT, COVER = b(1.0, "case bottom to the lowest edge seen, 25.0 to 26.1 below the top face", 0.3), b(
    2.35, "upper shell, top face to the seam", 0.15
)
HV = float(H)
P.identity = dict(
    brand="Reloop",
    model="Mixtour",
    maker="Global Distribution GmbH & Co. KG (Reloop), Muenster",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(
        2016, "PRESS", "announced 20 January 2016, on sale from the end of that month; the later Mixtour Pro is another unit"
    ),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a compact 2-deck controller"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=a(3.2, "corner of the upper shell", 0.4),
    published=dict(
        width_mm=pub(129, "SPEC"),
        depth_mm=pub(310, "SPEC"),
        height_mm=pub(26, "SPEC", "without knobs"),
        weight_kg=pub(0.809, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=H + f(17.4, "top of the fader caps", 0.3),
        upper_shell_mm=COVER,
        end_walls_lean_deg=b(11, "both ends lean inward toward the desk", 1),
        front_wall_leans_deg=m(11.7, "the front wall leans inward toward the desk", 1),
    ),
    feet=dict(count=4, note="only their ends are seen, in the straight front and rear pictures"),
    engine=dict(
        body_color="#1b1b1b",
        face_color="#212020",
        top_color="#212020",
        legend_color="#c9cdcb",
        legend_dim_color="#a9adab",
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.6,
    ),
)
P.materials = [
    dict(
        part="upper and lower shell",
        material="moulded plastic",
        finish="black, fine even grain, light grey, white and light blue print",
        color="#212020",
        src="PP",
    ),
    dict(
        part="knobs",
        material="plastic with a soft matt coat; skirt glossy",
        finish="black, white or light blue pointer",
        color="#1a1a1a",
        src="PP",
    ),
    dict(
        part="keys",
        material="milky clear plastic, black field printed on top, lit from below",
        finish="satin",
        color="#c9c7d0",
        src="TEA",
    ),
    dict(
        part="TRACK SELECT knob",
        material="aluminium face, turned, on a black body",
        finish="fine rings that mirror light in sectors",
        color="#4a4846",
        src="PP",
    ),
]
P.specs = dict(
    power="DC 12 V, 1.5 A, external supply in the box (the port also charges the iOS device)",
    weight_kg=0.809,
    audio="built-in 4-channel audio interface",
    master_out="1.2 +-0.2 V, RCA",
    phones_out="550 +-100 mV, 3.5 mm",
    faders="45 mm, all three",
    connects="iOS (Lightning cable in the box), Android (OTG cable), Mac and PC by USB",
    extras="turntable spindle cavity in the underside, security slot",
)
P.io = [
    dict(panel="rear", what="POWER push button", count=1),
    dict(panel="rear", what="DC IN 12 V, barrel socket", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="iOS Connection, round 8-pin mini-DIN socket", count=1),
    dict(panel="front", what="headphones, 3.5 mm jack", count=1),
    dict(panel="front", what="LED METER slide switch, MST or PFL", count=1),
    dict(panel="left", what="security slot", count=1),
]
P.check("depth from above, scaled on the published width", 309.8, 310, "SPEC", 0.3)
P.check("height: top face to the lowest edge of the underside, rear picture", 26.1, 26, "SPEC", 2)
P.check("height again from the front picture (its camera is weaker)", 26.4, 26, "SPEC", 2.5)
P.check("fader scale 10 to 0 against the published 45 mm fader", 44.2, 45, "SPEC", 2.5)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = t(322.0, "top plate, left to right edge", 0.2), t(372.2, "top plate, rear to front edge", 0.3)
H = photo(90.0, "FR+BA+PP", "upper face of the top plate above the desk, from three solved cameras; the drawing gives 89.9", 0.15)
FOOT, PLATE = f(6.5, "underside of the case above the desk", 0.15), f(3.05, "edge of the top plate", 0.1)
X0, X1 = f(1.0, "left end of the case", 0.1), f(321.0, "right end of the case", 0.1)
Y0 = photo(1.1, "BA+PP", "rear wall behind the rear edge of the plate", 0.3)
Y1 = photo(371.1, "FR+PP+DSPP", "front wall, 1.1 behind the front edge of the plate", 0.2)
FY, RY = Y1, Y0
P.identity = dict(
    brand="Reloop",
    model="RMX-90 DVS",
    maker="Global Distribution GmbH & Co. KG (Reloop), Muenster",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2017, "NEWS", "shown at the NAMM show in January 2017"),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a 4+1 channel digital club mixer"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(3.5, "corner of the top plate", 0.3),
    published=dict(
        width_mm=pub(322, "SPEC"),
        depth_mm=pub(387, "SPEC", "from the end of the rear jacks to the end of the MIC 2 jack"),
        height_mm=pub(107.5, "SPEC", "desk to the top of the knobs"),
        weight_kg=pub(6.9, "SPEC", "the product page says 7 kg"),
    ),
    measured=dict(
        overall_height_mm=H + t(17.65, "flat top of the knobs above the plate", 0.1),
        plate_mm=PLATE,
        case_x_mm=[X0, X1],
        case_y_mm=[Y0, Y1],
        plate_overhang_mm=X0,
    ),
    feet=dict(count=4, dia_mm=19.0),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#19191a",
        top_color="#161617",
        legend_color="#ededee",
        legend_dim_color="#c8c8ca",
        top_roughness=0.45,
        top_metalness=0.15,
        body_roughness=0.5,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="metal plate, 3 mm, painted",
        finish='deep black, faintly metallic, very fine grain (maker: "deep black metallic finish"); white, light grey and light blue screen print; the effect section is printed mid grey',
        color="#161617",
        src="TP+PAGE",
    ),
    dict(
        part="case",
        material="bent sheet steel, painted",
        finish="black, fine grain, white, silver grey and light blue print",
        color="#1a1a1b",
        src="BA+FR",
    ),
    dict(
        part="knobs",
        material="plastic, soft-touch black, ring and pointer white or grey; FILTER knobs silver",
        finish="matt; the silver ones have mirror flutes and a matt top",
        color="#141415",
        src="PP+EQPIC",
    ),
]
P.specs = dict(
    power="AC 100-240 V, 50/60 Hz, 23 W, mains inlet",
    weight_kg=6.9,
    usb="USB type B to the computer, plus a powered hub with three USB type A sockets",
    line_cd="45 kohm, 0 dBV",
    phono="47 kohm, -35 dBV",
    aux="45 kohm, 0 dBV",
    mic="5 kohm, -42 dBV",
    master="1 kohm, -2.2 dBV; balanced 600 ohm, -2.2 dBV",
    booth="600 ohm, -2.2 dBV",
    rec="1 kohm, -11 dBV",
    phones="33 ohm, -13 dBV",
    frequency="20 Hz - 20 kHz",
    snr="line and phono 83 dB, microphones 70 dB",
    note="From the manual, p.42 to p.45; more values stand there.",
)
P.io = [
    dict(panel="top", what="AUX in, RCA pair", count=1),
    dict(panel="top", what="MIC 1, XLR / 6.35 mm combo socket", count=1),
    dict(panel="top", what="headphones 1, 6.35 mm jack", count=1),
    dict(panel="front", what="HEADPHONES 2, 3.5 mm jack", count=1),
    dict(panel="front", what="MIC 2, 6.35 mm jack", count=1),
    dict(panel="rear", what="channel inputs, RCA pairs (LINE and CD on 1 and 4, PHONO and CD on 2 and 3)", count=8),
    dict(panel="rear", what="MASTER and REC out, RCA pairs", count=2),
    dict(panel="rear", what="CONTROL (fader start), 3.5 mm jack", count=4),
    dict(panel="rear", what="GND post", count=2),
    dict(panel="rear", what="MASTER out balanced, XLR male", count=2),
    dict(panel="rear", what="BOOTH out, 6.35 mm jack", count=2),
    dict(panel="rear", what="USB type B, computer", count=1),
    dict(panel="rear", what="USB type A, hub", count=3),
    dict(panel="rear", what="mains inlet IEC C14", count=1),
    dict(panel="rear", what="POWER rocker switch", count=1),
    dict(panel="rear", what="security slot", count=1),
]
P.check("width of the top plate, scale of the drawing", 322.0, 322, "SPEC", 0.3)
P.check("depth: BOOTH jack 7.0 behind the plate + plate 372.2 + MIC 2 jack 6.9 before it", 7.0 + 372.2 + 6.9, 387, "SPEC", 0.5)
P.check("height: desk to the flat top of the knobs", 90.0 + 17.65, 107.5, "SPEC", 0.3)
P.check("ring of the small knob, own drawing against the maker's CAD of the same knob", 15.9, 15.86, "CAD44", 0.5)
P.check("fader cap, long side, own drawing against the maker's CAD of the same cap", 22.3, 22.2, "CAD44", 0.7)
P.check("width of the case, front drawing against rear drawing", 320.0, 320.1, "REAR_D", 0.2)
